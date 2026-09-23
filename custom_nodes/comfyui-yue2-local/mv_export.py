"""Portable MV asset bundle writer with no YuE2-specific input types."""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import unicodedata
import uuid
from datetime import datetime
from pathlib import Path

import numpy as np
import soundfile as sf


SCHEMA = "comfyui.mv_asset_bundle"
SCHEMA_VERSION = 2
_SAFE_METADATA_KEYS = (
    "workflow_version",
    "creation_mode",
    "duration_mode",
    "target_seconds",
    "postprocess",
    "settings",
)
_CHARACTER_FIELDS = ("id", "name", "appearance", "role", "dialogue", "actions")
_CHARACTER_FIELD_LIMITS = {
    "id": 64,
    "name": 160,
    "appearance": 4000,
    "role": 1000,
    "dialogue": 4000,
    "actions": 4000,
}


def _metadata(value):
    if value is None or value == "":
        return {}
    if isinstance(value, dict):
        result = value
    elif isinstance(value, str):
        try:
            result = json.loads(value)
        except json.JSONDecodeError as exc:
            raise ValueError("Metadata / メタデータ はJSONオブジェクトで指定してください。") from exc
    else:
        raise ValueError("Metadata / メタデータ はJSONオブジェクトで指定してください。")
    if not isinstance(result, dict):
        raise ValueError("Metadata / メタデータ はJSONオブジェクトで指定してください。")
    return result


def _text(explicit, metadata, *keys):
    value = str(explicit or "").strip()
    if value:
        return value
    for key in keys:
        candidate = metadata.get(key)
        if isinstance(candidate, str) and candidate.strip():
            return candidate.strip()
    return ""


def _safe_name(value):
    value = unicodedata.normalize("NFC", str(value))
    value = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", value).strip(" .")
    value = re.sub(r"\s+", " ", value)
    return value[:64] or "MV_assets"


def _sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _write_text(path, value):
    value = str(value or "").rstrip()
    Path(path).write_text(value + ("\n" if value else ""), encoding="utf-8")


def _visual_metadata(metadata):
    """Return the portable, strictly validated visual story subset."""
    story = metadata.get("visual_story")
    if story is None:
        story = {}
    if not isinstance(story, dict):
        raise ValueError("visual_story はJSONオブジェクトで指定してください。")
    characters = metadata.get("characters", story.get("characters"))
    if characters is None:
        return None
    if not isinstance(characters, list) or not 1 <= len(characters) <= 12:
        raise ValueError("characters は1～12人の配列で指定してください。")
    clean = []
    seen_ids = set()
    for index, character in enumerate(characters, 1):
        if not isinstance(character, dict):
            raise ValueError(f"characters[{index}] はJSONオブジェクトで指定してください。")
        if not set(_CHARACTER_FIELDS).issubset(character):
            raise ValueError(f"characters[{index}] の項目が不足しています。")
        item = {}
        for field in _CHARACTER_FIELDS:
            value = character.get(field, "")
            if not isinstance(value, str):
                raise ValueError(f"characters[{index}].{field} は文字列で指定してください。")
            value = " ".join(value.split())
            if len(value) > _CHARACTER_FIELD_LIMITS[field]:
                raise ValueError(f"characters[{index}].{field} が長すぎます。")
            item[field] = value
        if not item["id"]:
            raise ValueError(f"characters[{index}].id は空にできません。")
        if item["id"] in seen_ids:
            raise ValueError(f"characters のidが重複しています: {item['id']}")
        seen_ids.add(item["id"])
        clean.append(item)
    visual = {"characters": clean}
    for field in ("relationships", "story", "ending"):
        value = story.get(field, metadata.get(field, ""))
        if value is None:
            value = ""
        if not isinstance(value, str):
            raise ValueError(f"visual_story.{field} は文字列で指定してください。")
        value = " ".join(value.split())
        if len(value) > 12000:
            raise ValueError(f"visual_story.{field} が長すぎます。")
        visual[field] = value
    return visual


def export_mv_bundle(
    waveform,
    sample_rate,
    output_root,
    *,
    title="",
    display_lyrics="",
    singing_lyrics="",
    language="ja-JP",
    source_system="generic",
    style="",
    metadata=None,
    created_at=None,
    bundle_id=None,
):
    """Write an atomic, self-describing bundle for downstream MV systems.

    ``waveform`` is frames x channels. Lyrics intentionally have no inferred
    timestamps; a later aligner must populate timed lyrics from the final audio.
    """
    metadata = _metadata(metadata)
    title = _text(title, metadata, "title") or "Untitled"
    display_lyrics = _text(display_lyrics, metadata, "lyrics", "display_lyrics")
    singing_lyrics = _text(singing_lyrics, metadata, "singing_lyrics") or display_lyrics
    style = _text(style, metadata, "style")
    language = str(language or metadata.get("language") or "und").strip() or "und"
    source_system = str(source_system or metadata.get("source_system") or "generic").strip() or "generic"
    visual = _visual_metadata(metadata)

    if len(title) > 160 or len(display_lyrics) > 100000 or len(singing_lyrics) > 100000 or len(style) > 20000:
        raise ValueError("MV素材の曲名・歌詞・曲調が長すぎます。")
    if isinstance(sample_rate, bool) or not isinstance(sample_rate, (int, np.integer)) or not 8000 <= int(sample_rate) <= 384000:
        raise ValueError("Audio sample rate / サンプルレートが不正です。")

    wave = np.asarray(waveform, dtype=np.float32)
    if wave.ndim == 1:
        wave = wave[:, None]
    if wave.ndim != 2 or wave.shape[0] < 1 or not 1 <= wave.shape[1] <= 8:
        raise ValueError("Audio / 音声は1件の有効な波形で指定してください。")
    if not np.isfinite(wave).all():
        raise ValueError("Audio / 音声にNaNまたは無限値があります。")
    peak = float(np.max(np.abs(wave)))
    if peak > 1.0001:
        raise ValueError("Audio / 音声のピークが1.0を超えています。書き出し前に正規化してください。")

    output_root = Path(output_root).resolve()
    parent = output_root / "mv-assets"
    parent.mkdir(parents=True, exist_ok=True)
    created = created_at or datetime.now().astimezone()
    if not isinstance(created, datetime):
        raise ValueError("created_at must be datetime")
    identity = bundle_id or uuid.uuid4().hex[:8]
    if not re.fullmatch(r"[A-Za-z0-9_-]{4,64}", identity):
        raise ValueError("bundle_id is invalid")
    folder_name = f"{_safe_name(title)}_{created.strftime('%Y%m%d%H%M%S')}_{identity}"
    final = parent / folder_name
    temporary = parent / ("." + folder_name + ".tmp")
    if final.exists() or temporary.exists():
        raise FileExistsError("同じMV素材フォルダが既にあります。上書きしません。")

    try:
        temporary.mkdir()
        audio_path = temporary / "master.flac"
        sf.write(audio_path, wave, int(sample_rate), format="FLAC", subtype="PCM_24")
        checked = sf.info(audio_path)
        if checked.frames != wave.shape[0] or checked.samplerate != int(sample_rate) or checked.channels != wave.shape[1]:
            raise RuntimeError("MV用音声の書き出し検査に失敗しました。")

        _write_text(temporary / "lyrics_display.txt", display_lyrics)
        _write_text(temporary / "lyrics_singing.txt", singing_lyrics)
        lyrics = {
            "schema_version": 1,
            "language": language,
            "display_text": display_lyrics,
            "singing_text": singing_lyrics,
            "timing_status": "not_aligned" if display_lyrics or singing_lyrics else "not_applicable",
            "timing_basis": None,
            "segments": [],
        }
        (temporary / "lyrics.json").write_text(json.dumps(lyrics, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        _write_text(
            temporary / "README.txt",
            "MV asset bundle / MV素材バンドル\n"
            "master.flac is the authoritative final audio.\n"
            "master.flac が最終音源です。\n"
            "Lyric timing has not been inferred. Align lyrics against master.flac before subtitles or lip-sync validation.\n"
            "歌詞時刻は推測していません。字幕・リップシンク検査前に master.flac へ時間合わせしてください。",
        )

        names = ("master.flac", "lyrics_display.txt", "lyrics_singing.txt", "lyrics.json", "README.txt")
        integrity = {name: {"sha256": _sha256(temporary / name), "bytes": (temporary / name).stat().st_size} for name in names}
        safe_metadata = {key: metadata[key] for key in _SAFE_METADATA_KEYS if key in metadata}
        manifest = {
            "schema": SCHEMA,
            "schema_version": SCHEMA_VERSION,
            "bundle_id": identity,
            "created_at": created.isoformat(),
            "title": title,
            "language": language,
            "source_system": source_system,
            "style": style,
            "audio": {
                "file": "master.flac",
                "duration_seconds": wave.shape[0] / int(sample_rate),
                "sample_rate": int(sample_rate),
                "channels": int(wave.shape[1]),
                "peak": peak,
                "role": "authoritative_master",
            },
            "lyrics": {
                "file": "lyrics.json",
                "display_file": "lyrics_display.txt",
                "singing_file": "lyrics_singing.txt",
                "timing_status": lyrics["timing_status"],
            },
            "source_metadata": safe_metadata,
            "integrity": integrity,
        }
        if visual is not None:
            manifest["visual"] = visual
        (temporary / "mv_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(final)
    except BaseException:
        if temporary.exists():
            shutil.rmtree(temporary)
        raise

    return {
        "schema": SCHEMA,
        "schema_version": SCHEMA_VERSION,
        "bundle_id": identity,
        "folder": str(final),
        "manifest_path": str(final / "mv_manifest.json"),
        "audio_path": str(final / "master.flac"),
        "duration_seconds": wave.shape[0] / int(sample_rate),
        "title": title,
        "lyrics_timing_status": lyrics["timing_status"],
    }
