import hashlib
import importlib.util
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import soundfile as sf


MODULE_PATH = Path(__file__).parents[1] / "custom_nodes" / "comfyui-yue2-local" / "mv_export.py"
SPEC = importlib.util.spec_from_file_location("yue2_mv_export", MODULE_PATH)
MV_EXPORT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MV_EXPORT)


class MVExportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        phase = np.arange(48000, dtype=np.float32) / 48000
        mono = (0.25 * np.sin(2 * np.pi * 440 * phase)).astype(np.float32)
        self.wave = np.column_stack((mono, mono))
        self.created = datetime(2026, 9, 22, 12, 34, 56, tzinfo=timezone.utc)

    def tearDown(self):
        self.temp.cleanup()

    def export(self, **overrides):
        values = dict(
            waveform=self.wave,
            sample_rate=48000,
            output_root=self.root,
            metadata=json.dumps(
                {
                    "title": "テスト曲",
                    "lyrics": "空に歌う",
                    "singing_lyrics": "そらにうたう",
                    "style": "bright pop",
                    "source_system": "YuE2",
                    "workflow_version": "1.5.4",
                    "folder": "/private/source/path",
                    "characters": [
                        {
                            "id": "akari",
                            "name": "アカリ",
                            "appearance": "赤い長髪、青い瞳",
                            "role": "主人公",
                            "dialogue": "一番を担当",
                            "actions": "海辺で歌う",
                        },
                        {
                            "id": "hikari",
                            "name": "ヒカリ",
                            "appearance": "金髪、眼鏡",
                            "role": "親友",
                            "dialogue": "二番を担当",
                            "actions": "隣で歌う",
                        },
                    ],
                    "visual_story": {
                        "relationships": "アカリとヒカリは親友",
                        "story": "二人の夏の思い出",
                        "ending": "夕暮れに並んで笑う",
                    },
                },
                ensure_ascii=False,
            ),
            source_system="YuE2",
            created_at=self.created,
            bundle_id="test0001",
        )
        values.update(overrides)
        return MV_EXPORT.export_mv_bundle(**values)

    def test_writes_portable_verified_bundle(self):
        result = self.export()
        folder = Path(result["folder"])
        self.assertEqual(
            sorted(path.name for path in folder.iterdir()),
            [
                "README.txt",
                "lyrics.json",
                "lyrics_display.txt",
                "lyrics_singing.txt",
                "master.flac",
                "mv_manifest.json",
            ],
        )
        info = sf.info(folder / "master.flac")
        self.assertEqual((info.frames, info.samplerate, info.channels, info.subtype), (48000, 48000, 2, "PCM_24"))
        manifest = json.loads((folder / "mv_manifest.json").read_text(encoding="utf-8"))
        lyrics = json.loads((folder / "lyrics.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema"], "comfyui.mv_asset_bundle")
        self.assertEqual(manifest["schema_version"], 2)
        self.assertEqual(manifest["title"], "テスト曲")
        self.assertEqual(manifest["source_system"], "YuE2")
        self.assertEqual(manifest["audio"]["file"], "master.flac")
        self.assertEqual(manifest["audio"]["duration_seconds"], 1.0)
        self.assertEqual(manifest["lyrics"]["timing_status"], "not_aligned")
        self.assertEqual(lyrics["display_text"], "空に歌う")
        self.assertEqual(lyrics["singing_text"], "そらにうたう")
        self.assertEqual(lyrics["segments"], [])
        self.assertNotIn("folder", manifest["source_metadata"])
        self.assertEqual([item["id"] for item in manifest["visual"]["characters"]], ["akari", "hikari"])
        self.assertEqual(manifest["visual"]["characters"][1]["appearance"], "金髪、眼鏡")
        self.assertEqual(manifest["visual"]["relationships"], "アカリとヒカリは親友")
        for name, expected in manifest["integrity"].items():
            payload = (folder / name).read_bytes()
            self.assertEqual(expected["bytes"], len(payload))
            self.assertEqual(expected["sha256"], hashlib.sha256(payload).hexdigest())

    def test_empty_lyrics_are_not_applicable(self):
        result = self.export(
            metadata={"title": "Instrumental"},
            source_system="generic",
            bundle_id="test0002",
        )
        manifest = json.loads(Path(result["manifest_path"]).read_text(encoding="utf-8"))
        self.assertEqual(manifest["lyrics"]["timing_status"], "not_applicable")
        self.assertNotIn("visual", manifest)

    def test_rejects_malformed_or_duplicate_character_ids(self):
        with self.assertRaises(ValueError):
            self.export(metadata={"characters": [{"id": "one"}, {"id": "one"}]}, bundle_id="test0007")
        with self.assertRaises(ValueError):
            self.export(metadata={"characters": [{"id": 1}]}, bundle_id="test0008")
        with self.assertRaises(ValueError):
            self.export(metadata={"characters": []}, bundle_id="test0009")

    def test_rejects_bad_metadata_nan_clipping_and_overwrite(self):
        with self.assertRaises(ValueError):
            self.export(metadata="[]", bundle_id="test0003")
        bad = self.wave.copy()
        bad[0, 0] = np.nan
        with self.assertRaises(ValueError):
            self.export(waveform=bad, bundle_id="test0004")
        clipped = self.wave.copy()
        clipped[0, 0] = 1.1
        with self.assertRaises(ValueError):
            self.export(waveform=clipped, bundle_id="test0005")
        self.export(bundle_id="test0006")
        with self.assertRaises(FileExistsError):
            self.export(bundle_id="test0006")


if __name__ == "__main__":
    unittest.main()
