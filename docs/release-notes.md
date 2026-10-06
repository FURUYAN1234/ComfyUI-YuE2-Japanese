# v1.6.2 / LM Studio startup recovery / LM Studioの起動連携を修正

- Use an explicitly configured or PATH-available CLI before PowerShell discovery, repair a missing WSL interop socket only in child-process environments, and preserve valid/native environments. / 明示設定またはPATHのCLIをPowerShell探索より先に使い、子プロセスの欠落したWSL連携ソケットを補正。有効なソケットとネイティブ環境は維持。
- Report CLI discovery and execution failures with recovery guidance, and document LM Studio CLI, API, GGUF runtime, and fresh-session checks. / CLI探索・実行の失敗を復旧案内付きで表示し、LM Studio CLI・API・GGUF Runtime・新しいセッションでの確認手順を記載。
- Verify startup normal/error cases and the same failed input through the usual workflow to 144.7-second audio and MIDI. The original PowerShell failure was not reproduced; manual restart alone remains unverified. / 起動の正常例・異常例と、同じ失敗入力の通常経路から144.7秒の音声・MIDI出力までを確認。元のPowerShell失敗は再現できず、手動再起動だけの効果は未確認。

## Installation / 導入

Download `YuE2_Japanese_LMStudio_v1.6.2.zip`, extract into a new folder, verify with `python3 -B verify_package.py`, then follow README. The JSON asset alone is for an already-installed environment. / `YuE2_Japanese_LMStudio_v1.6.2.zip` を新規フォルダーへ展開し、`python3 -B verify_package.py` で検査してからREADMEに従って導入してください。JSON単体は導入済み環境への読込用です。

The package retains v1.6.1 multi-character sheets, reading review, audio/MIDI output and MV handoff. Model weights, local configuration, private dictionaries and generated songs are excluded. / v1.6.1の複数キャラシート・読み確認・音声／MIDI出力・MV連携を維持します。モデル重み・ローカル設定・個人辞書・生成曲は含みません。

Recovery instructions: [README](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese#recover-lm-studio-before-songwriting--作詞前に止まったときのlm-studio復旧). / 復旧手順はREADMEのLM Studio復旧節を参照してください。
