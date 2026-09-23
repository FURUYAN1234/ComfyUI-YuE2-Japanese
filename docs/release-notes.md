# v1.6.1 Multi-character sheets and MV handoff / 複数キャラシートとMV連携

Image mode now identifies 1–12 people separately from a single character sheet or comic image. It preserves stable IDs plus each person’s name, appearance, role, dialogue, actions, and relationships through songwriting instead of merging repeated poses or different people. / 画像モードは1枚のキャラクターシートまたは漫画画像から1～12人を別々に識別します。表情・ポーズ差分や別人物を統合せず、安定IDと名前・外見・役割・セリフ・行動・関係性を作詞まで保持します。

The MV bundle is now schema v2. When character data exists, `mv_manifest.json` contains a strictly validated `visual.characters` contract and story context; bundles without visual data remain valid for older and generic producers. / MVバンドルはschema v2になり、人物情報がある場合は厳格に検査した `visual.characters` と物語情報を `mv_manifest.json` へ収録します。画像情報のない旧版・汎用の生成元も引き続き利用できます。

The planner also waits for a selected GGUF runtime during LM Studio cold start and retries the observed transient load failure with a fixed upper bound. / 作詞器はLM Studioのコールドスタート時に選択済みGGUF Runtimeの準備を待ち、観測された一時的な読込失敗だけを上限付きで再試行します。

The normal image-to-song route was verified with a two-person sheet, producing 181.798667 seconds of 48 kHz stereo audio and a schema-v2 bundle that retained exactly two identities and their relationship. / 2人物シートを使う画像から作曲の通常経路で、181.798667秒・48 kHzステレオ音声と、2人だけの別ID・外見・関係を保持したschema v2バンドルを確認しました。

# v1.6.0 Portable MV asset export / 可搬MV素材の同時書き出し

After a successful song, node ⑥ now creates a separate `ComfyUI/output/mv-assets/TITLE_TIMESTAMP_ID/` bundle containing the final FLAC, exact display/singing lyrics, `lyrics.json`, `mv_manifest.json`, and a README. The normal audio/MIDI folder remains unchanged. / 曲生成成功後、⑥が通常の音声・MIDIフォルダーを変えず、別のMV素材バンドルを同時作成します。最終FLAC、正確な表示／歌唱用歌詞、`lyrics.json`、`mv_manifest.json`、READMEを収録します。

The manifest records source hashes and explicitly marks lyrics as not aligned rather than inventing timestamps. The downstream [MiniMax H3 MV workflow](https://github.com/FURUYAN1234/comfyui-h3-workflows/releases/tag/v1.2.1) performs final-audio alignment, subtitles, source-audio lip-sync direction, variable duration, and finishing overlays. / manifestは元ファイルのハッシュを記録し、時刻を捏造せず未整列と明示します。次のMiniMax H3 MVワークフローが最終音源への時刻合わせ、字幕、元曲リップシンク指示、可変尺、仕上げ表示を担当します。

The exporter is reusable with other singing systems because it accepts standard ComfyUI `AUDIO` and optional JSON metadata. Tests cover the normal bundle plus malformed and unsafe inputs. / 標準ComfyUI `AUDIO` と任意JSONを受けるため他の歌声システムでも再利用できます。正常バンドルに加えて不正・危険入力をテストしています。

# v1.5.4 Image-text lyric recovery / 画像文字混入時の歌詞復旧

Image labels and licence text can contain Latin characters or digits that do not belong in a singable lyric. The planner first asks the LLM to fix such a line; if the retry still contains the image fragment, it substitutes only that line with a natural Japanese lyric and continues the full song. / 画像内のラベルやライセンス表記には、歌詞に向かない英数字が含まれることがあります。作詞器はまずLLMへその行の修正を依頼し、再試行後も画像断片が残る場合だけ、その行を自然な日本語の歌詞へ置換して1曲の生成を続けます。

A live image-mode execution using the formerly failing image completed successfully and saved a 182.96-second FLAC and MIDI. Other image-reading, API, and generation failures remain errors. / 以前失敗した画像を使う実機の画像モードは成功し、182.96秒のFLACとMIDIを保存しました。画像読取り・API・生成の別の失敗は引き続きエラーとして表示します。

# v1.5.3 LM Studio startup recovery / LM Studio起動の復旧

The planner now checks for a ready LM Studio API after invoking the CLI and waits up to 30 seconds. If the server remains unavailable, it invokes the start command once more and waits again before reporting a clear error. / 作詞処理はCLI呼び出し後にLM Studio APIの準備完了を確認し、最大30秒待機します。サーバーがまだ使えない場合は起動コマンドを1回だけ再実行して再度待機し、その後に明確なエラーを表示します。

This fixes the observed case where a cold LM Studio launch outlived the original CLI timeout. It does not claim recovery from invalid responses, wrong ports, or model errors. / LM Studioのコールド起動が元のCLIタイムアウトを超えた事例を修正します。不正な応答、誤ったポート、モデルエラーからの復旧を保証するものではありません。

## v1.5.2 Output record guide / 生成記録の説明

Document each output JSON and distinguish records from importable ComfyUI workflows. / 出力JSONごとの用途と、読込用ワークフローJSONとの違いを明記。

Keep the audio/MIDI folder with a saved workflow to preserve player references. / 保存したワークフローと音声・MIDIの曲フォルダーを一緒に保管する手順を追加。

Song generation behavior is unchanged. / 曲生成の動作は変更していません。
