# v1.6.2 / LM Studio startup recovery / LM Studioの起動連携を修正

- Use an explicitly configured or PATH-available CLI before PowerShell discovery, repair a missing WSL interop socket only in child-process environments, and preserve valid/native environments. / 明示設定またはPATHのCLIをPowerShell探索より先に使い、子プロセスの欠落したWSL連携ソケットを補正。有効なソケットとネイティブ環境は維持。
- Report CLI discovery and execution failures with recovery guidance, and document LM Studio CLI, API, GGUF runtime, and fresh-session checks. / CLI探索・実行の失敗を復旧案内付きで表示し、LM Studio CLI・API・GGUF Runtime・新しいセッションでの確認手順を記載。
- Verify startup normal/error cases and the same failed input through the usual workflow to 144.7-second audio and MIDI. The original PowerShell failure was not reproduced; manual restart alone remains unverified. / 起動の正常例・異常例と、同じ失敗入力の通常経路から144.7秒の音声・MIDI出力までを確認。元のPowerShell失敗は再現できず、手動再起動だけの効果は未確認。

# v1.6.1 / Multi-character sheets and MV handoff / 複数キャラシートとMV連携

- Read 1–12 distinct characters from one uploaded sheet and retain stable IDs, names, appearance, roles, dialogue, actions, and relationships instead of flattening them into one singer. / 1枚のシートから1～12人を別々に読み取り、1人の歌唱者へ統合せず、ID・名前・外見・役割・セリフ・行動・関係性を保持。
- Include the validated character contract in MV bundle schema v2; legacy and generic bundles without visual metadata remain supported. / 検査済み人物契約をMVバンドルschema v2へ収録し、画像情報のない旧版・汎用バンドルも継続対応。
- Recover from the observed LM Studio GGUF cold-start race with bounded readiness checks and retries. / 実際に発生したLM Studio GGUFのコールドスタート競合を、上限付き準備確認と再試行で復旧。
- Improve the lyric-reading heuristic for the pronoun `君` while preserving honorific uses. / 歌詞中の代名詞「君」の読みを改善し、敬称としての用法は維持。
- Verify the normal image-to-song route with a two-person sheet: 181.798667-second 48 kHz stereo audio and a schema-v2 bundle preserving two distinct identities and their relationship. / 2人物シートで画像から作曲する通常経路を実行し、181.798667秒・48 kHzステレオ音声と、2人の別ID・外見・関係を保持したschema v2バンドルを確認。

# v1.6.0 / MV asset bridge / MV素材連携

- Add `MVAssetBundleExport`, a reusable node that accepts standard ComfyUI `AUDIO` plus optional metadata and writes a portable MV bundle after a successful song. / 標準ComfyUI `AUDIO` と任意メタデータを受け、曲成功後に可搬MV素材を書き出す汎用ノードを追加。
- Keep the normal song folder unchanged and create a separate `output/mv-assets/TITLE_TIMESTAMP_ID/` simultaneously. / 通常の曲フォルダーを変えず、別のMV素材フォルダーを同時作成。
- Export final FLAC, exact display/singing lyrics, machine-readable lyrics, source hashes, and `timing_status: not_aligned`; do not invent subtitle timestamps. / 最終FLAC、正確な表示／歌唱用歌詞、機械可読歌詞、元ファイルハッシュ、未整列時刻を出力し、字幕時刻を捏造しない。
- Add an inline workflow note and reciprocal links to the MiniMax H3 MV workflow, Release, and note guide. / ワークフロー内説明とMiniMax H3 MVの相互リンクを追加。
- Validate normal bundles, empty lyrics, invalid metadata, NaN audio, clipping, and overwrite refusal. / 正常系、空歌詞、不正メタデータ、NaN音声、クリッピング、上書き拒否を検査。

# v1.5.4

Continue image-based song creation when an image label or licence fragment with Latin characters or digits remains in a lyric after the LLM rewrite; replace only the affected line with singable Japanese. / 画像のラベル・ライセンス断片など英数字を含む文字列がLLM修正後も歌詞に残る場合、その行だけ歌える日本語へ置き換えて画像からの作曲を継続。

Verified a full image-mode run from the previously failing image through 183-second FLAC and MIDI output. / 以前失敗した画像で、183秒のFLACとMIDI出力まで画像モードの実行を確認。

# v1.5.3

Wait for the LM Studio API after CLI startup and retry startup once when the server is initially unavailable. / CLI起動後にLM Studio APIの応答を待機し、最初にサーバーが使えない場合は1回だけ起動を再試行。

Keep HTTP failures and malformed API responses visible instead of treating them as a stopped server. / HTTP失敗や不正なAPI応答は停止扱いで隠さず、そのまま表示。

# v1.5.2

Explain per-song JSON records, their lack of workflow import, and how to preserve playback when saving a workflow. / 曲ごとのJSONの用途、ワークフローへの読込非対応、再生を保持する保存方法を説明。

# v1.5.1 / 標準の1曲完走へ復帰

Remove selectable verse counts and restore the original standard two-verse planner; preserve reading review and lyric scrolling. / 番数選択を削除し、従来の標準構成（2番まで）へ復帰。読み確認と歌詞スクロールは維持。

## v1.5.0 / 今回の更新

The default is a full song with two verses; select one to three verses in Input switches. / 初期設定は2番までの1曲完走。入力切替で1〜3番を選べます。
Adding verses regenerates the whole arrangement, so duration does not grow proportionally. / 番数を増やすと曲全体を作り直すため、長さは比例して増えません。
Controlled trials with shared lyrics, style and seed produced 181.8s and 193.1s; ASR found the added verse and chorus, but other sections shortened. / 共通歌詞・曲調・seedでの比較は181.8秒と193.1秒。音声認識で追加の番とサビを確認しましたが、他の部分が短くなりました。
Review hiragana line by line before generation; optionally remember corrected phrases in a private dictionary. / 生成前にひらがなの読みを行ごとに確認し、修正した語句を個人辞書へ記憶できます。
The confirmation warns that edits after generation require a new song; existing audio is retained. / 生成後の修正は再生成となり曲が変わることを確認画面で案内。元音声は残ります。
Audio and MIDI lyrics can auto-scroll by playback progress; manual scrolling pauses following. This is approximate, not vocal alignment. / 音声・MIDIの歌詞は再生時間に合わせて自動スクロールし、手動操作で停止。歌声と厳密に同期する方式ではありません。
Dedicated image loading is disabled when image mode is OFF; the guide includes the folder layout. / 画像OFF時は専用画像読込を無効化し、説明欄にフォルダ構成図を掲載しました。

# v1.4.1

Correct the version attributed to the historical both-inputs-ON measurement; retain the v1.4.0 features and known download issue. / 両方ONの過去実測に付いていた版の誤記を訂正し、v1.4.0の機能と既知の保存問題を維持します。

# v1.1.1

## v1.4.0

- Added optional comic/artwork theme songs with AI musical choices and full-song structure. / 漫画・1枚絵から音楽設定もおまかせで1曲を作る入力を追加。
- Added AI titles for every mode, preserving manually entered lyrics. / 入力歌詞を保持し、全モードの曲名をAIが作成。
- Added completion colors and notifications, separate audio/MIDI players, visible downloads and lyric displays. / 完了色・通知、独立した音声／MIDI再生・保存・歌詞表示を追加。
- Added kana lyric events to MIDI and documented VOCALOID6 import support and untested limits. / MIDIにかな歌詞を収録し、VOCALOID6の読込対応と未検証範囲を明記。
- Added version/date/time download names, portable example artwork, and updated installation and workflow guides. / バージョン・日時付き取得名、配布可能な見本画像を追加し、導入・ワークフロー説明を更新。

## v1.3.0

Add MiniMax H3-style LLM startup/progress banners and elapsed node titles, with manual/cache exclusion and error handling. / MiniMax H3形式のLLM起動・進行通知とノード名の経過秒数を追加し、手動・キャッシュでの省略とエラー表示に対応しました。

Verified real LLM-to-song execution and cached rerun; update screenshots and installation article. / 実際のLLMから曲生成までとキャッシュ再実行を確認し、画面画像・導入記事を更新しました。

Separate input controller, dimmed OFF inputs, visible combined-input rules and eleven presets. / 入力切替を独立ノードに分離し、OFF入力のグレー表示、両方ON時の規則表示、11種類のプリセットを追加。


Prevent switching the last enabled input OFF in the UI; restore invalid saved states with presets ON. / 画面上で最後のONをOFFにできないよう修正し、不正な保存状態はプリセットONで復元。

# v1.1.0

Independent preset/manual switches; both-OFF validation; visible usage notes. / プリセット・手動の個別切替、両方OFFの拒否、ノード内の使用説明を追加。

# Changelog / 変更履歴

## v1.0.0

- Add automatic, preset and manual free-input song creation. / おまかせ・プリセット・手動自由入力による作曲を追加。
- Add voice, genre, mood, instruments and tempo selections. / 声・ジャンル・雰囲気・楽器・テンポの選択を追加。
- Add natural, approximate and sample-exact edited duration modes, preserving original audio. / 元音声を残す可変尺・目標尺・サンプル単位のぴったり尺編集を追加。
- Replace machine-specific workflow folders with portable installation and direct JSON import. / PC固有のフォルダーを汎用の導入先とJSON直接読込へ変更。
- Publish direct ZIP/JSON links, semantic version tags and newly captured screenshots. / ZIP・JSON直接リンク、バージョン番号タグ、撮影し直した画像で公開。
- Preserve sentence-paired English / Japanese documentation. / 文ごとの英語 / 日本語の併記を維持。

Earlier timestamp labels were development identifiers and are superseded by semantic versioning. / 以前の日時ラベルは開発識別子であり、今後はバージョン番号で管理します。
