# Japanese Song Creation / 日本語おまかせ作曲 — LM Studio × YuE2 / ComfyUI

[![Download Japanese Song Creation / YuE2 ComfyUI workflow ZIP / 作曲ワークフローをダウンロード](docs/assets/yue2-download-banner.png)](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/archive/refs/heads/main.zip)

**Workflow package / ワークフロー配布ZIP:** Extract `ComfyUI-YuE2-Japanese-main.zip` and open `ComfyUI-YuE2-Japanese-main/`, then follow the installation instructions and model requirements in this README. / `ComfyUI-YuE2-Japanese-main.zip` を展開して `ComfyUI-YuE2-Japanese-main/` を開き、このREADMEの導入手順と必要なモデル・環境を確認してください。


**Source code is public and software use is free. Personal, business, internal and commissioned use, and free integration/provision require no application, prior contact or permission from FURU. Third-party and API terms remain separate. / ソースコード公開・利用無料。個人利用、業務、社内利用、受託制作、無料の組み込み・無料提供には、申請・事前連絡・FURUの許可は不要です。第三者とAPIの条件は別です。**

## Usage terms / 利用条件

> [!NOTE]
> **Current scope / 現行の適用範囲:** YuE2 Japanese v1.6.2: Apache-2.0 for the independent integration code/workflow; separately installed YuE code is Apache-2.0. / 独立した連携コード・ワークフローはApache-2.0。別途導入するYuEコードもApache-2.0。
>
> Source code is public and software use is free. Personal, business, internal and commissioned use, and free integration/provision require no application, prior contact or permission from FURU. Third-party and API terms remain separate. / ソースコード公開・利用無料。個人利用、業務、社内利用、受託制作、無料の組み込み・無料提供には、申請・事前連絡・FURUの許可は不要です。第三者とAPIの条件は別です。
>
> You may publish, sell, monetize and deliver text, images, comics, videos and other outputs made with the software without application, individual permission, fees or attribution to FURU. / 道具として制作した文章・画像・漫画・動画等は公開・販売・収益化・納品できます。FURUへの申請・個別許可・利用料・クレジット表記は不要です。
>
> Free Web articles, paid note introductions, and independently authored explanations, reviews and courses require no permission, prior contact or fees to FURU if copies or modified versions of the software are not included in the product. / 無料Web記事、note等の有料紹介記事、独自の解説・レビュー・講座は、対象ソフトウェアの複製・改変版を商品に含めなければ、FURUへの許可・事前連絡・利用料は不要です。
>
> FURU permits screenshots and operation videos for introductions insofar as FURU can authorize them, and ordinary links to distribution pages. Check rights and conditions for third-party works, images, materials, audio and other content shown in them separately. / FURUが許諾できる操作画面・操作動画の紹介掲載と、通常の配布ページへのリンクを認めます。掲載した第三者の作品・画像・素材・音声等の権利と条件は別途確認してください。
>
> Free redistribution and integration must follow each applicable license: retain the required copyright/license/third-party notices and identify modifications where required. FURU asks services to make their applicable notices available on an accessible information page, without adding obligations beyond existing licenses. Do not falsely imply official FURU publication, endorsement or partnership. / 無料再配布・無料組み込みでは各適用ライセンスに従い、必要な著作権表示・許諾文・第三者ライセンスを保持し、該当する改変を明示してください。サービスでは利用者が確認できる説明ページに適用条件を案内することをお願いしますが、既存ライセンスを超える義務は追加しません。FURUの公式・公認・提携と偽って表示しないでください。
>
> Current MIT, Apache-2.0 and GPL-3.0 grants also allow software sales, paid distribution, integration into paid offerings, paid functionality and software copies in paid teaching materials or purchaser/member bonuses, subject to the respective license obligations. FURU prior permission is not additionally required for those licensed uses. The seven-app commercialization permission policy is not retroactively imposed on these already licensed projects. A third-party license, model or API may impose separate limits that FURU cannot waive. / 現行のMIT・Apache-2.0・GPL-3.0許諾では、各ライセンスの義務を満たせば、ソフトウェアの販売・有料配布、有料商品等への組み込み、機能の有料提供、有料教材・購入者限定特典・会員向け配布への複製同梱も認められます。その許諾内の利用へFURUの事前許可を追加で求めません。7アプリの商品化の事前許可方針を、既に許諾済みの本プロジェクトへ遡及適用しません。第三者ライセンス・モデル・APIには別の制限があり、FURUは免除できません。
>
> Advertising revenue or voluntary donations alone do not make software access paid in FURU's usage guidance. Internal-only integration, use as your own production tool, commissioned creation and sales/delivery of completed works do not require FURU permission. This does not redefine third-party NonCommercial terms; free access with advertising can still require a separate assessment under those terms. / FURUの利用案内では広告収益や任意の寄付だけでは機能の有料提供として扱いません。社内だけの組み込み、自分で道具として使う受託制作・完成作品の販売・納品にはFURUの許可は不要です。この区分は第三者の非商用条件の意味を変更せず、広告付きの無料提供なども第三者条件を別途判断してください。
>
> If you seek a separately negotiated permission beyond an applicable license, contact FURU with the project/version/files, use, recipients and charging arrangement. Permission is effective when FURU replies by email or another recorded method expressly granting permission and its scope. No paper contract or seal is needed. An inquiry, automatic reply or silence is not permission. The existing licensed uses above require no such inquiry. FURU cannot grant rights belonging to someone else. / 適用ライセンスの範囲外で個別の許可を求める場合は、プロジェクト・版・ファイル、利用方法、提供先、料金の有無を添えてFURUへお問い合わせください。FURUがメール等の記録に残る方法で許可の旨と対象範囲を返信すれば、その範囲で有効です。紙の契約書・押印は不要です。問い合わせ送信、自動返信、無応答だけでは許可になりません。前記の既存許諾内の利用には、この問い合わせは不要です。FURUは他者の権利を許可できません。
>
> Using the software alone does not give FURU rights in your outputs or apply software terms to those outputs. Copies or modified software included in an output remain separately subject to their applicable software licenses. Copyright eligibility/ownership, third-party rights, contracts and API provider terms must be assessed separately. / 利用しただけでFURUが成果物の権利を取得したり、ソフトウェア条件を成果物へ適用したりしません。成果物中のソフトウェア自体の複製・改変部分は、別途その適用ライセンスに従います。著作権の成立・帰属、第三者の権利、契約、API提供元の条件は別途判断してください。
>
> Valid previous MIT, GPL, Apache, Creative Commons and other grants are not revoked or narrowed. Previous releases, existing ZIPs and inherited licensed portions retain their existing permissions. This 2026-10-08 documentation revision clarifies the stated current source commits and designates no new software restrictions. A future change must identify the eligible version, files and rights holder and cannot take away valid earlier grants. / 過去に有効に付与されたMIT・GPL・Apache・Creative Commons等の許諾を取り消したり狭めたりしません。過去版・既存ZIP・従前の許諾を引き継ぐ部分は従来の許諾を保持します。2026-10-08の今回の文書改定は記載した現行ソースコミットの条件を明確化し、新たなソフトウェア制限は指定しません。将来変更する場合は適用可能な版・ファイル・権利者を明示し、以前の有効な許諾を狭めません。
>
> YuE2-3B / YuE2-Vae weights are CC BY-NC 4.0. FURU cannot authorize commercial use of these weights or guarantee that a paid production is allowed. Check the model license and rights holder separately. / YuE2-3B・YuE2-Vaeの重みはCC BY-NC 4.0です。FURUは重みの商用利用を許可できず、有料制作が可能とは保証しません。モデルの利用条件と権利者を別途確認してください。
>
> [Full guidance / 利用案内全文](FURU_TERMS.md) · [Version, files and rights holders / 版・ファイル・権利者](LICENSE_SCOPE.md) · [Existing LICENSE / 既存LICENSE](LICENSE)


[Release notes for v1.6.2 / v1.6.2の更新履歴](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/releases/tag/v1.6.2)

Current source and installer ZIP are v1.6.2, including LM Studio startup recovery and the existing multi-character features. / 現行ソースと導入ZIPはv1.6.2です。LM Studioの起動連携修正と既存の複数キャラ機能を含みます。

[Installer ZIP / 導入用ZIP](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/archive/refs/heads/main.zip) · [Workflow JSON / ワークフローJSON](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/releases/download/v1.6.2/YuE2_Japanese_LMStudio_GPU.json)

Install the complete ZIP first; the JSON is also provided separately for importing after setup. / 初回はZIP一式を導入し、環境構築後の読込用にJSONも単独配布しています。

![Japanese song creation / 日本語おまかせ作曲](docs/assets/note-thumbnail-v1.4.0.png)

Enter a casual Japanese request; LM Studio writes Japanese lyrics and musical style, then YuE2 generates vocals and accompaniment. / 日本語で気軽に希望を入力すると、LM Studioが日本語の歌詞と曲調を作り、YuE2が歌と伴奏を生成します。

This local setup combines LM Studio on Windows with ComfyUI and an isolated YuE2 environment in WSL. / WindowsのLM Studioと、WSL内のComfyUI・独立したYuE2環境を組み合わせるローカル構成です。

![YuE2 to MiniMax H3 MV bridge / YuE2からMiniMax H3 MVへの連携](docs/assets/workflow-bridge-yue2-to-mv-v1.2.0.png)

v1.6.1 identifies 1–12 distinct people in one character sheet or comic image and preserves their stable IDs, appearance, roles, dialogue, actions, and relationships through songwriting and the portable MV bundle. Pass that folder and the same sheet to the [MiniMax H3 MV workflow](https://github.com/FURUYAN1234/comfyui-h3-workflows) for fixed test clips or full-song variable-length video, subtitles, source-audio lip-sync direction, titles, end links, and fades. / v1.6.1は1枚のキャラクターシートや漫画画像から1～12人を別々に識別し、安定ID・外見・役割・セリフ・行動・関係性を作詞と可搬MV素材まで保持します。そのフォルダーと同じシートを [MiniMax H3 MVワークフロー](https://github.com/FURUYAN1234/comfyui-h3-workflows) に渡すと、短い検証尺または1曲可変尺、字幕、元曲リップシンク指示、タイトル、終了リンク、フェード付きMVへ進めます。

**This package targets YuE2-3B; legacy YuE v1 models and installation instructions are different. / 対象はYuE2-3Bで、旧YuE v1向けのモデル・導入手順とは異なります。**

YuE2 models use CC BY-NC 4.0 for noncommercial use; check the [official repository](https://github.com/multimodal-art-projection/YuE) and model licenses. / YuE2モデルはCC BY-NC 4.0の非商用ライセンスなので、[公式リポジトリ](https://github.com/multimodal-art-projection/YuE)と各モデルの条件を確認してください。

![Standard full-song controls / 標準の1曲完走設定](docs/assets/standard-controls-v1.5.1.png)

[Earlier full-layout image / 従来の全体配置画像](docs/assets/workflow-v1.4.0.png)

This image is captured from the final workflow in ComfyUI, with no personal paths or private input included. / この画像は完成したワークフローをComfyUIで撮影したもので、個人のパスや私的な入力は含めていません。

## v1.6.1 / Multi-character MV handoff / 複数キャラのMV引き継ぎ

![v1.6.0 layout retained in v1.6.1 / v1.6.1でも維持するv1.6.0の配置](docs/assets/workflow-yue2-v1.6.0.png)

Node ⑥ runs after a successful song and creates `ComfyUI/output/mv-assets/TITLE_TIMESTAMP_ID/` separately from the normal song folder. It contains `master.flac`, exact display lyrics, singing/readings lyrics, `lyrics.json`, `mv_manifest.json`, and a short README. / ⑥は曲生成成功後に動き、通常の曲フォルダーとは別に `ComfyUI/output/mv-assets/曲名_日時_ID/` を作ります。`master.flac`、正確な表示歌詞、歌唱用読み、`lyrics.json`、`mv_manifest.json`、短い説明を収録します。

The schema-v2 manifest records source hashes and, when present, a strictly validated contract for 1–12 characters. It keeps repeated poses as views of the same person and distinct people as distinct IDs. Lyric timing stays `not_aligned`; the downstream MV workflow aligns exact lyrics against the final master audio before subtitles and lip-sync validation. / schema v2のmanifestは元ファイルのハッシュに加え、存在する場合は1～12人の人物契約を厳格に検査して記録します。表情・ポーズ差分は同一人物、別人は別IDとして保持します。歌詞時刻は `not_aligned` として捏造せず、次のMVワークフローが最終音源へ正確な歌詞を合わせます。

The live v1.6.1 workflow was run with a two-person sheet. It generated a 181.798667-second, 48 kHz stereo song and a schema-v2 bundle containing only the two detected people, preserving Akari's reddish-orange bob/no-glasses traits, Hikari's blonde bob/blue eyes/round glasses, and their childhood-friend relationship. / v1.6.1の通常ワークフローを2人物シートで実行し、181.798667秒・48 kHzステレオの曲とschema v2バンドルを生成しました。人物はアカリとヒカリの2人だけで、アカリの赤橙色ボブ・眼鏡なし、ヒカリの金髪ボブ・青い目・丸眼鏡、幼馴染の関係を別々に保持しました。

[MiniMax H3 MV repository / MVリポジトリ](https://github.com/FURUYAN1234/comfyui-h3-workflows) · [H3 repository ZIP / H3リポジトリのZIP](https://github.com/FURUYAN1234/comfyui-h3-workflows/archive/refs/heads/main.zip) · MV note guide / MVのnote解説: `https://note.com/happy_duck780/n/ne8a84cb6db37`

## v1.5.4 / Image-text lyric recovery / 画像文字混入時の歌詞復旧

When an image reading places a label, licence fragment, or other ASCII/numeric text into a lyric line, the planner still asks the LLM to rewrite it first. If the same problem remains, it replaces only that line with a natural Japanese lyric and continues the song. / 画像の読取りでラベル・ライセンス断片など英数字を含む文字列が歌詞へ混ざった場合、まずLLMへ修正を依頼します。それでも残る場合は、その行だけ自然な日本語の歌詞へ置き換えて作曲を続行します。

A full image-mode run using the failing image completed with a 183-second FLAC and MIDI output. This does not treat unrelated image-reading, API, or song-generation errors as success. / 問題が出た画像を使う画像モードの実行では、183秒のFLACとMIDI出力まで完走しました。画像読取り・API・曲生成の別の失敗まで成功扱いにする変更ではありません。

## v1.5.3 / LM Studio startup recovery / LM Studio起動の復旧

When the API is not already reachable, the workflow now waits for the server to become ready after starting LM Studio; it retries the start at most once before returning a clear connection error. / APIへ接続できない場合、LM Studioの起動後にサーバー応答を待ち、最大1回だけ再起動を試してから接続エラーを表示します。

This covers a cold LM Studio launch that continues after the CLI's first 30-second wait. It does not hide invalid API responses, incorrect ports, or model-loading errors. / CLIの最初の30秒待機後も続くLM Studioのコールド起動を扱います。不正なAPI応答、誤ったポート、モデル読込失敗を隠す処理ではありません。

## v1.5.1 / Previous full-song update / 以前の1曲完走更新

Full songs use the original standard structure: verse 1, chorus, verse 2, chorus, bridge, final chorus and outro, with an instrumental intro. There is no verse-count selector. / 1曲完走は従来の標準構成（器楽イントロ・1番・サビ・2番・サビ・ブリッジ・最後のサビ・アウトロ）を使い、番数選択はありません。
Manual lyrics stay unchanged; this restriction applies to AI-written full songs. / 手動歌詞はそのまま使い、この標準構成はAI作詞の1曲完走に適用します。

Review hiragana line by line before generation; optionally remember corrected phrases in a private dictionary. / 生成前にひらがなの読みを行ごとに確認し、修正した語句を個人辞書へ記憶できます。
The confirmation warns that edits after generation require a new song; existing audio is retained. / 生成後の修正は再生成となり曲が変わることを確認画面で案内。元音声は残ります。
Audio and MIDI lyrics can auto-scroll by playback progress; manual scrolling pauses following. This is approximate, not vocal alignment. / 音声・MIDIの歌詞は再生時間に合わせて自動スクロールし、手動操作で停止。歌声と厳密に同期する方式ではありません。
Dedicated image loading is disabled when image mode is OFF; the guide includes the folder layout. / 画像OFF時は専用画像読込を無効化し、説明欄にフォルダ構成図を掲載しました。

## Comics and artwork as song ideas / 漫画・1枚絵からテーマソング

Japanese text requests remain the main input; you can also load a comic or artwork and turn its story into a theme song. / メインは日本語おまかせ入力で、漫画や1枚絵を読み込んで物語に合うテーマソングも作れます。

Connect one image to Visual theme and turn it ON. Choose comic or artwork, and the reading order for a four-panel page. / 画像テーマノードへ1枚を接続してONにし、漫画・1枚絵の種類と四コマの読む順番を選びます。

Image mode fixes the duration to a full song and lets the AI choose title, lyrics, style, instruments, tempo and singer gender. / 画像ONでは1曲構成に固定し、曲名・歌詞・曲調・楽器・テンポ・歌声の男女をAIに任せます。

Normal text, preset, free-lyrics, line-count and seconds controls become inactive; their values return when image mode is OFF. / 通常の文章・プリセット・自由歌詞・行数・秒数欄は非活性化し、画像をOFFに戻すと保存していた値を再利用できます。

Read the image interpretation in Details to check dialogue and the ending; small text or unusual layouts can be misread. / 詳細欄の画像解釈でセリフや結末を確認してください。細かな文字や特殊なレイアウトは読み違える場合があります。

All output titles are AI-generated, including manual-lyrics songs. Downloads use `TITLE_v1.6.2_YYYYMMDDHHMMSS.flac` and `.mid` with the same timestamp. / 手動歌詞を含む全曲の曲名はAIが考え、ダウンロード名は `曲名_v1.6.2_年月日時分秒.flac` と `.mid` で同じ日時を使います。

## LLM startup and progress / LLMの起動・進行表示

A centered banner and the lyric node title show the current LLM phase and elapsed seconds, using the same presentation as the MiniMax H3 workflow. / MiniMax H3ワークフローと同じ形式で、画面上部中央の通知と作詞ノード名にLLMの処理段階・経過秒数を表示します。

The display follows queue acceptance, startup/connection, GPU loading, lyric generation, GPU release and completion. / 実行受付、起動・接続確認、GPU読込、作詞、GPU解放、完了の順に表示します。

Manual lyrics are preserved while the LLM generates the title; cache reuse shows that no new LLM call is needed. / 手動歌詞は保持してLLMが曲名を考え、キャッシュ再利用時は新たなLLM呼び出しがないことを表示します。

LLM completion means lyrics are ready; song completion is shown separately in the results node. / LLMの完了は作詞完了を意味し、曲の完成は結果ノードで別に表示します。

Errors and interruptions stop the timer; a lost connection is shown as an unknown state. / エラーや中断ではタイマーを止め、接続断では処理状態が未確認であることを表示します。

![Actual GPU loading notification / 実際のGPU読込通知](docs/assets/llm-status-v1.3.0.png)

## Full song and completion / 1曲構成と完成表示

Select “1曲（イントロ〜エンディング）” in Input switches to request an instrumental intro, two verses, recurring choruses, a bridge, final chorus and outro. / 入力切替の「1曲（イントロ〜エンディング）」を選ぶと、器楽イントロ・1番・サビ・2番・サビ・ブリッジ・最後のサビ・アウトロを持つ構成を依頼します。

The LLM chooses 2–4 lines for each vocal section and 1–2 for the outro; the seconds and lyric-count controls are disabled in this mode. / LLMが各歌唱セクションを2〜4行、アウトロを1〜2行で作り、このモードでは秒数・歌詞行数の指定欄を無効化します。

The audio is kept without duration trimming; a natural ending is requested but must be checked by listening. / 音声は秒数でカットせず保持し、自然な終わり方を指示しますが、結果は試聴で確認してください。

Manual ON preserves your lyrics and asks the LLM only for a title. / 手動ONでは入力歌詞を変更せず、LLMには曲名だけを依頼します。

After audio and details have been saved and validated, the song node gets a green border and completion label, and a large green notification shows the title and duration. / 音声と曲情報の保存・検査が終わると、曲生成ノードに緑枠・完了表示を出し、大きな緑の通知に曲名と長さを表示します。

The node label remains after the notification closes; a new execution switches it back to creating. / 通知が消えた後もノードの完了表示を残し、次の実行時は作曲中へ切り替えます。

## Playback and downloads / 再生とダウンロード

The audio and MIDI nodes each provide a player, visible download button and original lyrics. / 音声とMIDIの各ノードに、プレーヤー・明示的なダウンロードボタン・元の歌詞を表示します。

The installer prepares abcMIDI and the lyric converter in the isolated runtime. / インストーラーが独立環境にabcMIDIと歌詞変換ライブラリを準備します。

MIDI comes from the generated score; it does not reproduce the exact rendered vocals, instrumentation or audio timing. Exact-duration audio edits do not alter MIDI. / MIDIは生成楽譜由来で、完成音声の歌声・全楽器・時間軸を完全再現するものではありません。ぴったり尺の音声編集はMIDIには適用しません。

## Package contents and separate requirements / 配布物と別途必要なもの

| Item / 同梱物 | Purpose / 用途 |
|---|---|
| `workflows/*.json` | ComfyUI workflow with one guide, presets, free input and execution nodes / 説明1枠・プリセット・自由入力・実行ノードのComfyUIワークフロー |
| `custom_nodes/comfyui-yue2-local/` | One package containing input control, preset, free-input, planning and generation nodes / 入力切替・プリセット・自由入力・作詞・曲生成のノードを含む1パッケージ |
| `runtime/` | LM Studio integration and YuE2 subprocess code / LM Studio連携とYuE2子プロセスの実行コード |
| `install.py` | Install the isolated environment, nodes and workflow / 専用環境・ノード・ワークフローの配置 |
| `models.json`, `download_models.py` | Pinned downloads and SHA256 checks for 13 files / 13ファイルの固定取得先とSHA256検査付き取得 |
| `verify_package.py`, `SHA256SUMS.json` | Detect missing, changed and extra package files / 配布内容の欠落・変更・余分なファイルを検出 |
| `docs/note-article.md`, `docs/assets/` | Article draft, workflow screenshot and thumbnail / 記事原稿・ワークフロー画像・サムネイル |

**Loading the JSON alone is insufficient; extract and install the entire ZIP. / JSONだけを読み込んでも動かないため、ZIP全体を展開して導入してください。**

Weights, LM Studio, ComfyUI, generated songs and credentials are not bundled. / モデル、LM Studio、ComfyUI、生成曲、認証情報は同梱していません。

No paid external API key is required; initial software and model downloads need internet access. / 外部の有料APIキーは不要で、初回のソフト・モデル取得にはインターネット接続を使います。

## Tested environment / 動作確認した環境

- Windows and WSL2 Ubuntu, NVIDIA GPU with 16GB VRAM. / WindowsとWSL2 Ubuntu、NVIDIA GPU（VRAM 16GB）。
- Existing ComfyUI in WSL, with a separate Python 3.12.3 venv for YuE2. / WSL内の既存ComfyUIと、YuE2専用のPython 3.12.3独立venv。
- YuE2: PyTorch 2.10.0+cu128, CUDA 12.8; sm_120 support verified on the actual GPU. / YuE2側はPyTorch 2.10.0+cu128、CUDA 12.8で、sm_120対応を実機確認。
- LM Studio: Qwen3.5 9B Q4_K_M, maximum GPU offload, context 4096 (8192 for images or more than 32 lyric lines). / LM StudioはQwen3.5 9B Q4_K_M、GPU最大オフロード、コンテキスト4096（画像・33行以上は8192）。
- Unquantized YuE2-3B and YuE2-Vae, pinned official source, standard 32-step generation. / 非量子化YuE2-3BとYuE2-Vae、固定した公式ソース、通常の32ステップ生成。

These are successful short-song measurements on 16GB VRAM, not minimum requirements guaranteed for every GPU or song length. / これは16GBで短い曲を生成できた実例であり、すべてのGPUや曲の長さを保証する最低要件ではありません。

Allow tens of GB of free storage for approximately 7.8GB of YuE2 model files, the LLM, Python environments and downloads. / 約7.8GBのYuE2モデルファイルに加えてLLM・Python環境・ダウンロード領域が必要なので、数十GBの空き容量を用意してください。

## 1. Prepare Windows and WSL / WindowsとWSLを準備

Reuse a working WSL ComfyUI installation; you do not need to replace its Python or Torch to match this guide. / WSL内のComfyUIが動作していれば再利用でき、この説明に合わせて既存のPythonやTorchを入れ替える必要はありません。

For a fresh setup, install the [Windows NVIDIA driver](https://www.nvidia.com/Download/index.aspx) and follow [Microsoft's WSL guide](https://learn.microsoft.com/windows/wsl/install). / 新規の場合は[Windows用NVIDIAドライバー](https://www.nvidia.com/Download/index.aspx)を導入し、[MicrosoftのWSL導入手順](https://learn.microsoft.com/windows/wsl/install)に従ってください。

Run this Ubuntu 24.04 installation example in administrator PowerShell. / 次のUbuntu 24.04導入例は管理者PowerShellで実行します。

```powershell
wsl --install -d Ubuntu-24.04
```

Restart and create your Ubuntu user as prompted. / 案内に従って再起動とUbuntuのユーザー作成を済ませてください。

Run subsequent Linux commands in the **Ubuntu terminal**, not Windows PowerShell. / 以降のLinux用コマンドはWindowsのPowerShellではなく、**Ubuntuのターミナル**で実行してください。

```bash
sudo apt update
sudo apt install -y git python3.12-venv libsndfile1 unzip build-essential
nvidia-smi
```

Confirm that the GPU appears; if it does not, check the Windows driver and WSL first. / GPU名が表示されることを確認し、表示されなければ先にWindows側ドライバーとWSLの状態を確認してください。

Do not install an additional Linux GPU display driver inside WSL for this procedure. / この手順ではWSL内へ別のLinux用GPUディスプレイドライバーを重ねて導入しません。

## 2. Prepare ComfyUI in WSL / WSL内にComfyUIを準備

For an existing installation, use its actual folder with `--comfyui` in later commands. / 既存環境がある場合は、以降の `--comfyui` にその実際のフォルダーを指定してください。

For a fresh installation, consult the [official ComfyUI instructions](https://docs.comfy.org/installation/manual_install) and check GPU and driver compatibility. / 新規導入は[ComfyUI公式手順](https://docs.comfy.org/installation/manual_install)を参照し、GPUとドライバーの対応を確認してください。

The following example uses CUDA 12.8 PyTorch; do not run this new-install example over an existing `~/ComfyUI`. / 以下はCUDA 12.8版PyTorchを使う新規作成例であり、`~/ComfyUI` が既に存在する場合は重ねて実行しないでください。

```bash
cd ~
git clone https://github.com/Comfy-Org/ComfyUI.git
cd ~/ComfyUI
python3.12 -m venv .venv
.venv/bin/python -m pip install torch==2.10.0 torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py --listen 127.0.0.1 --port 8188
```

Open `http://127.0.0.1:8188` in a Windows browser. / Windowsのブラウザーで `http://127.0.0.1:8188` を開いてください。

After checking a fresh installation, stop that terminal with `Ctrl+C` before installing YuE2. / 新規導入の動作確認後は、そのターミナルで `Ctrl+C` を押して一度停止し、YuE2の導入へ進んでください。

Keep your usual launch method for an existing ComfyUI installation. / 既存ComfyUIでは普段の起動方法を維持してください。

YuE2 dependencies go into a separate venv, so do not add them to ComfyUI's requirements. / YuE2用ライブラリは独立venvへ入るため、ComfyUI本体のrequirementsへ追加する必要はありません。

## 3. Extract and install the package / 配布ZIPを展開して導入

Download `ComfyUI-YuE2-Japanese-main.zip` and extract it into a WSL-accessible working folder such as `~/Downloads/yue2-packages/`. For a separately built package containing `SHA256SUMS.json`, run `python3 verify_package.py` in that package before installation. / `ComfyUI-YuE2-Japanese-main.zip` を取得し、Ubuntuから使える作業フォルダー（例 `~/Downloads/yue2-packages/`）へ展開します。別途ビルドしたパッケージに `SHA256SUMS.json` がある場合は、導入前に展開先で `python3 verify_package.py` を実行します。

Replace `YOUR_WINDOWS_USER` with your Windows username and use the actual downloaded ZIP filename. / `YOUR_WINDOWS_USER` はWindowsのユーザー名へ置き換え、取得した実際のZIP名を指定してください。

```bash
mkdir -p ~/Downloads/yue2-packages
unzip /mnt/c/Users/YOUR_WINDOWS_USER/Downloads/ComfyUI-YuE2-Japanese-main.zip -d ~/Downloads/yue2-packages
```

Enter the extracted folder containing `README.md` and `install.py`. / `README.md` と `install.py` が見える展開先フォルダーへ移動してください。

Save unsaved browser workflows and let the ComfyUI queue finish before installation. / 導入前にブラウザーで編集中のワークフローを保存し、ComfyUIの実行キューが空になるまで待ってください。

```bash
cd ~/Downloads/yue2-packages/ComfyUI-YuE2-Japanese-main
python3 install.py --comfyui ~/ComfyUI
```

The installer uses `~/.local/share/yue2` for a new runtime, preserves an existing configured runtime when upgrading, and accepts `--runtime` to choose another directory. / 新規の専用環境は `~/.local/share/yue2` に作成し、更新時は既存設定の環境を維持し、`--runtime` で別の配置先も選べます。

The installer checks out the pinned official source and installs dependencies into that runtime’s `.venv`. / インストーラーは固定した公式ソースを取得し、その専用環境の `.venv` に依存物を導入します。

It stops instead of overwriting an incompatible existing YuE2 source; use a separate directory such as `--runtime ~/.local/share/yue2-music` in that case. / 既存の異なるYuE2ソースには上書きせず停止するため、その場合は `--runtime ~/.local/share/yue2-music` など別フォルダーを指定してください。

If you change the extraction or runtime folder, adapt later paths accordingly. / ZIPの展開先や専用環境のフォルダーを変更した場合は、以降のパスもその指定先へ読み替えてください。

The installed layout is shown below; `.venv` is YuE2's Python environment and `repo` contains the pinned official source. / 配置結果は以下のとおりで、`.venv` はYuE2専用Python環境、`repo` は固定した公式ソースです。

```text
~/.local/share/yue2/
  .venv/
  repo/
  planner.py / run_song.py
~/ComfyUI/
  custom_nodes/comfyui-yue2-local/__init__.py
  custom_nodes/comfyui-yue2-local/local_config.json
  user/default/workflows/YuE2/
    YuE2_日本語おまかせ_LMStudio_GPU.json
  models/yue2/
```

For manual copying, avoid the extra nesting `custom_nodes/comfyui-yue2-local/comfyui-yue2-local/__init__.py`. / 手動コピーでも `custom_nodes/comfyui-yue2-local/comfyui-yue2-local/__init__.py` のようなフォルダーの二重入れを避けてください。

The installer records your runtime path in local-only `local_config.json`; this file is never distributed. / 専用環境の位置はローカル専用の `local_config.json` に記録し、このファイルは配布しません。

The default workflow folder is `ComfyUI/user/default/workflows/YuE2`; `--workflow-dir` selects another folder. / ワークフローの標準配置先は `ComfyUI/user/default/workflows/YuE2` で、`--workflow-dir` で別フォルダーも指定できます。

Backups are stored under the selected runtime’s `backups` folder. / バックアップは選択した専用環境の `backups` フォルダーへ保存します。

Restart ComfyUI and reload the saved workflow in the browser after installation. / 導入後はComfyUIを再起動し、保存済みワークフローをブラウザーで再読込してください。

## 4. Prepare LM Studio and the lyric model / LM Studioと作詞モデルを準備

Install and launch [LM Studio](https://lmstudio.ai/download) on Windows. / Windowsに[LM Studio](https://lmstudio.ai/download)を導入して起動してください。

Use the workflow guide's Qwen3.5 9B link or this [model page](https://lmstudio.ai/models/qwen/qwen3.5-9b) to download **Qwen3.5 9B Q4_K_M** in LM Studio. / ワークフロー左のQwen3.5 9Bリンクか、この[モデルページ](https://lmstudio.ai/models/qwen/qwen3.5-9b)から、LM Studioで **Qwen3.5 9B Q4_K_M** を取得してください。

The lyric model belongs in LM Studio, not ComfyUI's models folder. / 作詞モデルはLM Studioで管理し、ComfyUIのmodelsフォルダーには入れません。

Check that Ubuntu can find the Windows CLI. / UbuntuからWindows側CLIが見えることを確認してください。

```bash
(cd ~/.local/share/yue2 && python3 -c "import planner; print(planner.cli('ls'))")
```

The runtime automatically discovers a standard LM Studio CLI installation under Windows LocalAppData. / 通常インストールのLM Studio CLIはWindowsのLocalAppDataから自動検出します。

Only if a nonstandard installation is not found, set `YUE2_LMS_CLI` to the actual WSL path of `lms.exe` in the Ubuntu shell that launches ComfyUI. / 独自配置で見つからない場合のみ、ComfyUIを起動するUbuntuシェルで、`YUE2_LMS_CLI` に実在する `lms.exe` のWSL形式パスを設定してください。

```bash
export YUE2_LMS_CLI='/mnt/c/YOUR_ACTUAL_INSTALL_PATH/lms.exe'
```

Keep LM Studio open; the runtime loads a dedicated `yue2-planner` model with maximum GPU offload and context 4096 (8192 for images or more than 32 lyric lines), then unloads that model after planning. / LM Studioは起動したままにし、実行時には専用の `yue2-planner` をGPU最大オフロード・コンテキスト4096（画像・33行以上は8192）でロードし、作詞後にそのモデルだけをアンロードします。

Other large models left loaded manually can exhaust VRAM. / 他の大きなモデルを手動ロードしたままだとVRAMが不足することがあります。

The runtime connects to Windows through WSL's default gateway on port 1234 and starts the API through the CLI if it is stopped. / 接続先はWSLの既定ゲートウェイ側Windowsのポート1234で、APIが停止していればCLIで起動します。

WSL-to-Windows communication must be allowed, but an internet-facing port is unnecessary. / WSLからWindowsへの通信が許可された構成が必要ですが、インターネットへポートを公開する必要はありません。

Mirrored networking, custom ports and authentication-required API configurations have not been validated. / ミラーネットワーク、ポート変更、API認証必須構成は実機検証対象外です。

If connection fails, inspect LM Studio's Developer screen and the Windows firewall. / 接続できない場合はLM StudioのDeveloper画面とWindowsのファイアウォールを確認してください。

## 5. Download models from the workflow / ワークフローからモデルを取得

Open the downloaded JSON using ComfyUI’s Open command or drag it onto the canvas. / ComfyUIの「開く」またはキャンバスへのドラッグ＆ドロップで、取得したJSONを開いてください。

Node ②'s model selectors and `properties.models` contain pinned official download URLs for ComfyUI's standard missing-model dialog. / ②のモデル選択欄と `properties.models` には、ComfyUI標準の不足モデル案内で使える公式固定リビジョンの取得先を登録しています。

**The two weight files alone are insufficient; all 13 files, including configuration, tokenizer and licenses, are required. / 重み2ファイルだけでは動かず、設定・トークナイザー・ライセンスを含む全13ファイルが必要です。**

The standard dialog may save files into browser Downloads without placing them in the correct WSL folder. / 標準の案内ではブラウザーのDownloadsへ保存され、WSLの正しいフォルダーへ自動配置されない場合があります。

Click **Download models / 必須モデル一式を取得** on node ② to save all 13 files to their required locations and verify size and SHA256. / ②の **Download models / 必須モデル一式を取得** ボタンなら、全13ファイルを所定位置へ保存し、サイズとSHA256を確認できます。

Progress and errors appear on the button, and incomplete `.part` files are never treated as finished models. / 取得中の状態とエラーはボタンに表示され、未完了の `.part` は完成モデルとして使われません。

These Ubuntu commands run the same download and verification process. / Ubuntuから次のコマンドでも同じ取得・検査処理を実行できます。

```bash
cd ~/Downloads/yue2-packages/ComfyUI-YuE2-Japanese-main
python3 download_models.py --comfyui ~/ComfyUI
python3 download_models.py --comfyui ~/ComfyUI --check-only
```

Required model layout: / 必須モデルの配置：

```text
ComfyUI/models/yue2/
  YuE2-3B/
    model.safetensors
    config.json
    generation_config.json
    yue2_generation_config.json
    qwen.tiktoken
    weights_manifest.json
    LICENSE
    THIRD_PARTY_NOTICES.md
  YuE2-Vae/
    model.safetensors
    config.json
    weights_manifest.json
    LICENSE
    THIRD_PARTY_NOTICES.md
```

Valid existing files are reused; mismatched files produce an error rather than being overwritten. / 正しい既存ファイルは再取得せず、内容不一致のファイルは上書きせずエラーになります。

After downloading, refresh model lists or restart ComfyUI and select the two `model.safetensors` entries on node ②. / 取得後はモデル一覧を更新するかComfyUIを再起動し、②で2つの `model.safetensors` を選択してください。

## 6. Choose presets or enter freely / プリセット選択・自由入力

### Preset and manual switches / プリセットと手動の切り替え

Presets ON + Manual OFF: use the selected presets and let LM Studio write lyrics. / プリセットON・手動OFF：選択した設定でLM Studioが作詞します。

Presets OFF + Manual ON: use your lyrics and style; AI generates the title. Lyrics and style are required. / プリセットOFF・手動ON：自由入力の歌詞・曲調を使い、AIが曲名を作ります。歌詞と曲調は必須です。

Both ON: use your lyrics and add your style to the selected presets. / 両方ON：手動歌詞を使い、プリセットに手動曲調を追加します。

The last enabled switch stays ON when clicked OFF; enable the other switch first to change sides. / 最後のONをOFFにしようとしてもONを維持します。切り替える場合は先にもう片方をONにしてください。

Preset buttons are usable when the preset input is enabled. / プリセットボタンはプリセット入力がONのときに使用できます。

Conflicting instructions are not resolved automatically; match voice/instrument selections or leave those preset fields automatic. / 矛盾する指定は自動調整しないため、声・楽器を合わせるか該当プリセットをおまかせにしてください。


Voice choices describe vocal characteristics; this version does not clone a voice from a reference audio file. / 声の選択は声質の指示であり、この版は参照音声から声を複製する機能ではありません。

Instrument choices are arrangement presets, not separately rendered or editable stems. / 楽器の選択は編成のプリセットであり、楽器ごとの分離音源を生成・編集する機能ではありません。

BPM 0 means automatic; explicit tempo accepts 40–220 BPM. / BPMの0はおまかせで、指定する場合は40～220です。

Manual lyrics can contain sections such as `[Verse]` and `[Chorus]`; if none exist, a Verse label is added without rewriting the lyrics. / 自由入力の歌詞には `[Verse]`・`[Chorus]` などを使え、タグがない場合は歌詞を書き換えずVerseタグを補います。

Empty manual lyrics or a missing style and preset produce an error before generation. / 手動歌詞が空欄、または曲調とプリセットが両方未指定なら、生成前にエラーを表示します。

Manual OFF ignores the manual node, so its example does not replace automatic lyrics. / 手動OFFでは手動ノードの内容を使わず、初期例が自動作詞へ混ざることはありません。

## Lyric line count / 歌詞の行数

![Six lyric presets and custom entry / 6種類の行数プリセットと自由指定](docs/assets/lyric-presets-v1.2.1.png)

Choose 4, 8, 12, 16, 24 or 32 lines, or Custom (1–64 lines) in the lyric planner. / 作詞ノードの「歌詞の行数」で「4・8・12・16・24・32行」「自由に指定（1〜64行）」を選べます。

Headings and blank lines do not count; Custom lines is editable only in Custom mode. / 見出し・空行を除いて数え、「自由指定の行数」は自由指定のときだけ編集できます。

Manual ON uses the entered lyrics unchanged and disables both line-count controls. / 手動ONでは入力歌詞をそのまま使い、行数の設定は両方とも無効になります。

Set song duration and seconds in Input switches & priority; the current planner has no duplicate time controls. / 曲の長さと秒数は「入力切替・優先関係」で設定し、現行の作詞ノードには重複する時間設定を置きません。

Target seconds do not change the selected lyric count; short targets with many lines may require editing or a different lyric count. / 目標秒数によって選択した行数は変えず、短い秒数に多くの行を指定した場合は編集や行数の見直しが必要になることがあります。

## Duration modes / 時間の指定方法

| Mode / 方法 | Result / 結果 |
|---|---|
| Natural length / 可変尺 | Keep the song's generated duration unchanged / 生成された曲の長さをそのまま保持 |
| Approximate target / 目標尺 | Adjust planning toward the target; exact duration is not guaranteed / 目標に合わせて作詞を調整するが、正確な秒数は保証しない |
| Exact edited length / ぴったり尺 | Edit the generated audio to the selected number of seconds / 生成後の音声を指定秒数へ編集 |

The target is an integer from 10 to 240 seconds. / 目標秒数は10～240の整数です。

Exact editing fades the final half-second, trims longer audio and pads shorter audio with silence. / ぴったり尺は末尾0.5秒をフェードし、長い音声はカット、短い音声は無音で補います。

This can cut a lyric line or leave a silent tail, so it does not guarantee a musically natural ending. / 歌詞の途中で切れたり末尾が無音になったりするため、音楽的に自然な終わり方を保証する処理ではありません。

The original is retained as `audio_original.flac`; the final `audio.flac` is checked by sample count. / 元音声を `audio_original.flac` に残し、完成版の `audio.flac` はサンプル数で秒数を検査します。

Song information records original length, final length and the finishing method. / 曲情報には元の長さ・完成後の長さ・尺調整の方法を記録します。

Natural and approximate modes do not alter the generated audio. / 可変尺・目標尺では生成音声を編集しません。

Without the new settings node, existing workflows retain their original lyric-length and approximate-duration controls. / 新しい設定ノードを接続しない既存ワークフローでは、従来の歌詞量・目標時間設定を維持します。

A Japanese prose request such as “30秒くらい” is still an LLM instruction; the settings node takes precedence when connected. / 本文の「30秒くらい」はLLMへの指示として扱い、設定ノードが接続されていればノード指定を優先します。

A previous approximate 30-second target yielded 62.1 seconds; exact editing is a separate postprocessing operation. / 従来の目標30秒では62.1秒になった実測があり、ぴったり尺はこれとは別の生成後編集です。

## Lyrics, song information and completion / 歌詞・曲情報と完了表示

Node ④ begins with a completion message and shows title, actual length, target, duration mode, generation/save time, multiline lyrics, style, voice, instruments and saved folder. / ④は完了メッセージを先頭に、曲名・実際の長さ・目標時間・時間設定・曲生成と保存の所要時間・改行付き歌詞・曲調・声・楽器・保存先を表示します。

The existing UI message is “✅ 曲の生成が完了 / Completed”. / 現在の画面の完了メッセージは「✅ 曲の生成が完了 / Completed」です。

The generation-record JSON remains available to downstream nodes, with preset and finishing metadata added. / 後続ノードへ渡す生成記録JSONを維持し、プリセットと尺調整の情報を追加しています。

Displayed generation/save time excludes LM Studio lyric planning. / 表示する曲生成・保存時間にはLM Studioでの作詞時間を含みません。

To upgrade, save current inputs, extract and verify the latest ZIP, run `python3 install.py --comfyui ~/ComfyUI`, restart ComfyUI and reload the browser. / 更新時は編集中の入力を保存し、最新版ZIPを展開・検査して `python3 install.py --comfyui ~/ComfyUI` を実行後、ComfyUIを再起動してブラウザーを再読込してください。

Keep the backups created by the installer. / インストーラーが作成するバックアップも保持してください。

Listen to the published example in the [note article](https://note.com/happy_duck780/n/n57df44cf7fd2). / 掲載例は[note記事](https://note.com/happy_duck780/n/n57df44cf7fd2)で試聴できます。

These are the supplied generation lyrics for the 39.6-second sample “傘下のコンビニエンス”, not a transcription of the singing. / 以下は39.6秒の掲載サンプル「傘下のコンビニエンス」の生成時に指定した歌詞であり、歌唱の書き起こしではありません。

```text
[Verse]
雨の音がリズムを刻む
温かいおにぎりが待つ

[Chorus]
少し切ないけど笑顔で
明るい灯りに照らされて
```

The listening sample is hosted on note and is not included in the distribution ZIP. / 試聴音声はnoteに掲載し、配布ZIPには同梱していません。

## Output and records / 出力先と記録

Finished songs are saved under `ComfyUI/output/audio/YuE2/日時_ID/`, separately from the player's temporary audio. / 完成音声は再生ノードの一時音声とは別に、`ComfyUI/output/audio/YuE2/日時_ID/` へ保存します。

Main files are `audio.flac`, `song_plan.json`, `score.abc`, `result.json` and `details.json`. / 主なファイルは `audio.flac`、`song_plan.json`、`score.abc`、`result.json`、`details.json` です。

The `MV asset bundle` node also writes `ComfyUI/output/mv-assets/曲名_日時_ID/` with `master.flac`, display lyrics, singing/readings lyrics, `lyrics.json` and `mv_manifest.json`. It accepts standard ComfyUI `AUDIO` plus optional metadata JSON, so it can be connected to other singing systems. / `MV素材を書き出す`ノードは、`ComfyUI/output/mv-assets/曲名_日時_ID/` へ最終音源、表示歌詞、歌唱用読み、`lyrics.json`、`mv_manifest.json`も出力します。標準`AUDIO`と任意のメタデータJSONを受けるため、他の歌声システムにも接続できます。

The exporter does not invent lyric timestamps. `lyrics.json` and the manifest use `timing_status: not_aligned`; align the lyrics against `master.flac` before subtitle or lip-sync validation. / 書き出しノードは歌詞時刻を推測しません。`lyrics.json`とmanifestは`timing_status: not_aligned`を示すため、字幕・リップシンク検査前に`master.flac`へ時間合わせしてください。

Original instructions, lyrics, style and seeds remain available for comparing candidates. / 元の指示・歌詞・曲調・seedなどを残すため、別候補との比較に使えます。

Runtime logs are in the dedicated environment's `jobs/` folder and contain prompts, so do not include personal logs in public distributions. / 実行ログは専用環境の `jobs/` にあり入力文章を含むため、個人のログを公開配布へ混ぜないでください。


FLAC stores the finished vocals and accompaniment using lossless audio compression; it is generally larger than MP3. MIDI stores note/lyric events rather than the finished recording. / FLACは歌声と伴奏が入った完成音声を、音質を落とさず圧縮する形式で、一般にMP3より容量は大きめです。MIDIは完成音声ではなく音符・歌詞などの演奏データです。

### Record JSON versus workflow JSON / 記録JSONとワークフローJSONの違い

The dated folders hold records for each generated song, not ComfyUI workflow backups. This workflow has no file-import node for restoring these records. Dragging them onto ComfyUI does not restore nodes or settings. / 日時付きフォルダーは曲ごとの生成記録です。ワークフローのバックアップではなく、これらを読み込んで復元する専用ノードもありません。ComfyUIへドラッグしてもノードや設定は復元できません。

| File / ファイル | Purpose / 用途 |
|---|---|
| `song_plan.json` | Original request, AI song plan, lyrics/style and reading information / 元の希望・AIの曲企画・歌詞・曲調・読み情報 |
| `request.json` | Lyrics, style and seed passed to the song model / 作曲モデルへ渡した歌詞・曲調・seed |
| `config.json` | Generation and runtime settings / 生成・実行環境の設定 |
| `plan.json`, `plan_manifest.json` | Intermediate score plan and its file hashes / 中間の楽譜計画と関連ファイルのハッシュ |
| `result.json` | Completion state, duration, timing and output information / 完了状態・音声の長さ・処理時間・出力情報 |
| `details.json` | Song title, display/singing lyrics, language, source system, style and saved-file location / 曲名・表示／歌唱歌詞・言語・生成元・曲調・保存先 |
| `midi_export.json` | MIDI conversion results and lyric alignment information; present after MIDI export / MIDI変換結果・歌詞割当情報。MIDI出力時に作成 |
| `日時_ID.state.json` (next to the folder / フォルダーの隣) | Job progress/completion/error record / 処理の進行・完了・エラー記録 |

Some files exist only after their corresponding stage completes. These JSON files are readable records for checking or manually copying lyrics/settings; they do not guarantee identical regeneration. / 処理段階によって存在するファイルは異なります。JSONは確認や歌詞・設定の手動転記に使う記録で、同じ曲の再生成を保証するものではありません。

To reopen the node layout and inputs, save/export the workflow from ComfyUI after generation. Keep the corresponding audio/MIDI folder too: a saved workflow can retain player references, but it does not embed the media. Moving or deleting the files can break playback. / ノード配置と入力を再度開くには、生成後にComfyUIでワークフローを保存・エクスポートしてください。再生参照は保持できますが音声・MIDI本体は埋め込まれないため、曲フォルダーも一緒に保管してください。移動・削除すると再生できなくなる場合があります。

Records can include your prompts, lyrics and local paths; they are excluded from the public distribution. / 記録には入力文章・歌詞・ローカルパスが含まれるため、公開配布には含めません。

## Measurements and validation scope / 実測と確認範囲

| Condition / 条件 | Audio duration / 音声の長さ | End-to-end time / 全工程時間 |
|---|---:|---:|
| Japanese request, legacy 4 lines / 日本語おまかせ・従来4行 | 39.5587 s / 秒 | 166.211 s / 秒 |
| Japanese request, 30-second target / 日本語おまかせ・目標30秒 | 62.1187 s / 秒 | 191.927 s / 秒 |
| Readable-lyrics update, legacy 4 lines / 歌詞表示更新後・従来4行 | 59.9587 s / 秒 | 171.848 s / 秒 |

End-to-end time runs from ComfyUI execution start to success and includes model loading, planning, unloading, music generation and saving. / 全工程時間はComfyUIの実行開始から成功までで、モデルのロード・作詞・解放・曲生成・保存を含みます。

Each value is one successful run, excluding model downloads and prior failed attempts, with no cached node skipping. / 各値は成功した1回の実測で、モデル取得時間や先行する失敗試行を含まず、実行キャッシュによるノード省略もありません。

In the original four-line test, peak allocated GPU memory for the YuE2 subprocess was about 7.84GiB and reserved memory about 7.88GiB, not total PC VRAM usage. / 元の4行試験でYuE2子プロセスのピークGPU確保量は約7.84GiB、予約量は約7.88GiBであり、PC全体の最大VRAM使用量ではありません。

Actual ComfyUI button execution produced saved audio, and playback progression was observed for the 39.6-second sample. / 実際のComfyUIボタンから曲生成と保存を確認し、39.6秒の音声ではブラウザーの再生位置が進むことも確認しました。

The readable-lyrics update took 68.72 seconds for music generation and saving; multiline lyrics, song details and completion were checked in the actual browser, including a cached redisplay. / 歌詞表示更新後の曲生成・保存は68.72秒で、実ブラウザーで改行付き歌詞・曲情報・完了表示を確認し、キャッシュで再表示する経路も確認しました。

ASR recognized opening Japanese lines but disagreed with chorus lyrics; ASR alone cannot distinguish singing differences from recognition errors. / ASRでは日本語の冒頭が認識される一方サビに不一致があり、ASRだけでは歌唱側の違いと認識器の誤りを区別できません。

This is not approval of exact sung lyrics or subjective music quality, and a fresh installation on another PC has not been performed. / 正確な歌詞の歌唱や主観的な音楽品質の合格を意味せず、他PCへの新規導入も未実施です。

The LLM converted vague Japanese instructions into lyrics and English style, and a separate direct YuE2 test also generated audio from Japanese style and lyrics. / LLMは曖昧な日本語指示を歌詞と英語の曲調へ変換でき、YuE2単体へ日本語の曲調と歌詞を渡す別の実験でも音声を生成できました。

Japanese input is usable in these examples, but that does not guarantee every vague request will match the intended song. / これらの例で日本語入力は使えましたが、すべての曖昧な要望が意図どおりの歌になる保証ではありません。

The [official demo](https://map-yue2.github.io/) also contains Japanese singing examples. / [公式デモ](https://map-yue2.github.io/)にも日本語歌唱例があります。

## Troubleshooting / 困ったとき

| Symptom / 症状 | Check or action / 確認・対処 |
|---|---|
| Red missing nodes / 赤い未定義ノード | Check folder nesting and startup logs, restart ComfyUI and reload the browser / 配置階層と起動ログを確認し、本体再起動とブラウザー再読込 |
| Missing weights, config or tokenizer / 重み・設定・トークナイザー不足 | Download all 13 files and run `download_models.py --check-only` / 全13ファイルを取得し `download_models.py --check-only` で検査 |
| CUDA or sm_120 error / CUDA・sm_120エラー | Check WSL `nvidia-smi` and Torch in the YuE2 venv, separately from ComfyUI / WSLの `nvidia-smi` とYuE2専用venvのTorchを確認し、ComfyUI側と区別 |
| CLI not found / CLIがない | Launch the installed Windows LM Studio; set an actual `YUE2_LMS_CLI` path for nonstandard layouts / WindowsのLM Studioを起動し、独自配置なら `YUE2_LMS_CLI` を実パスで指定 |
| LLM not found / 作詞モデルがない | Finish Qwen3.5 9B Q4_K_M download and check identifier `qwen/qwen3.5-9b` / Qwen3.5 9B Q4_K_Mの取得を完了し、識別名 `qwen/qwen3.5-9b` を確認 |
| Connection refused or timeout / 接続拒否・タイムアウト | The workflow waits for LM Studio after one automatic retry; if it still fails, check LM Studio Developer, port 1234 and WSL-to-Windows communication / ワークフローは自動再試行後にLM Studioの応答を待機します。それでも失敗するときはDeveloper画面・ポート1234・WSLからWindowsへの通信を確認 |
| Out of VRAM / VRAM不足 | Finish other image, video or LLM workloads and retry a short song / 他の画像・動画・LLM処理を終え、短い試作で再実行 |
| Truncated lyrics planning / 作詞が途中終了 | Music generation will not start; inspect logs and model settings before retrying / 曲生成は開始しないため、ログとモデル設定を確認して再実行 |
| Slow cancellation / 中止の反映が遅い | YuE2 has subprocess cancellation, but LM Studio loading or API waits can take up to about 180 seconds / YuE2子プロセスは停止処理があるが、LM Studioロード・API応答中は最大約180秒の待ちが残る場合あり |
| Unexpected length or lyrics / 秒数・歌詞が期待と違う | Inspect node ④, listen, and change the seed; use exact-edit mode only when a fixed duration matters / ④と音声を確認しseedで別候補を作成、固定尺にはぴったり尺の編集を使用 |

### Recover LM Studio before songwriting / 作詞前に止まったときのLM Studio復旧

A `subprocess.CalledProcessError` mentioning `powershell.exe` and `GetFolderPath('LocalApplicationData')` means Windows CLI discovery failed before songwriting. A connection timeout or `No LM Runtime found for model format 'gguf'` needs a different check. / `powershell.exe` と `GetFolderPath('LocalApplicationData')` を含む `subprocess.CalledProcessError` は、作詞前のWindows CLI探索での失敗です。接続タイムアウトや `No LM Runtime found for model format 'gguf'` は別の確認が必要です。

1. Save unsaved workflows and inputs, and check that no other ComfyUI job is active. Open LM Studio on Windows and let startup finish. / 未保存のワークフローと入力を保存し、ComfyUIで他のジョブが動いていないことを確認します。WindowsでLM Studioを開き、起動完了を待ちます。
2. In Windows PowerShell, check the CLI, server and runtime with the commands below. For a custom installation, replace the CLI path with the actual one. Select the installed GGUF runtime in LM Studio's Runtime settings if none is selected; finish downloading Qwen3.5 9B Q4_K_M. / WindowsのPowerShellで次のコマンドを実行し、CLI・サーバー・Runtimeを確認します。独自配置ではCLIを実パスへ置換します。GGUF Runtimeが未選択ならLM StudioのRuntime設定で導入済みのものを選び、Qwen3.5 9B Q4_K_Mの取得も完了させます。

```powershell
& "$env:USERPROFILE\.lmstudio\bin\lms.exe" --version
& "$env:USERPROFILE\.lmstudio\bin\lms.exe" server status
& "$env:USERPROFILE\.lmstudio\bin\lms.exe" runtime ls
```

3. In Developer, check that the API is running on port 1234 and is reachable from WSL at the Windows gateway address used by this workflow. A running Windows app alone does not prove API readiness. / Developer画面でAPIがポート1234で動き、このワークフローが使うWindows側ゲートウェイのアドレスへWSLから接続できることを確認します。Windowsアプリの起動だけではAPIの準備完了とは判断できません。
4. After saving and stopping the idle ComfyUI, start it again from a fresh Ubuntu terminal using your usual launch command, then reopen the saved workflow and retry. A long-running process can retain a WSL interop socket that no longer exists; restarting the browser alone does not refresh that process environment. / 保存後、他のジョブがないComfyUIを停止し、新しいUbuntuターミナルから普段の起動コマンドで起動し直して、保存済みワークフローを開き再実行します。長時間起動したプロセスに消失したWSL連携ソケットが残る場合があり、ブラウザーだけの再読込ではプロセスの環境は更新されません。

If PowerShell discovery still fails but the CLI itself runs, set its actual WSL path in the same Ubuntu shell **before starting ComfyUI**. Replace `YOUR_WINDOWS_USER`; confirm the file exists. / PowerShellによる探索だけが失敗し、CLI自体は動く場合は、**ComfyUIを起動する前の同じUbuntuシェル**で実在するCLIのWSL形式パスを指定します。`YOUR_WINDOWS_USER` を置換し、ファイルの存在を確認してください。

```bash
export YUE2_LMS_CLI="/mnt/c/Users/YOUR_WINDOWS_USER/.lmstudio/bin/lms.exe"
"$YUE2_LMS_CLI" --version
```

This bypasses CLI discovery; it does not fix a stopped API, wrong address/port, missing runtime or missing model. / これはCLI探索の迂回であり、API停止、接続先・ポートの誤り、Runtime・モデル不足を直す設定ではありません。

v1.6.2 checks an available CLI before PowerShell discovery, refreshes a missing WSL interop socket for child processes, and reports actionable CLI failures. Startup regression tests passed; the same failed input completed through the normal workflow and saved 144.7-second audio plus MIDI. The initial PowerShell failure was not reproduced, and manual restart alone was not verified. / v1.6.2では利用可能なCLIをPowerShell探索より先に確認し、子プロセスの欠落したWSL連携ソケットを補正して、CLI失敗を対処可能なメッセージで表示します。起動回帰テストが合格し、同じ失敗入力が通常経路から完走して144.7秒の音声とMIDIを保存しました。最初のPowerShell失敗は再現できず、手動再起動だけの効果は未確認です。

References / 参照: [LM Studio CLI](https://lmstudio.ai/docs/cli), [API server](https://lmstudio.ai/docs/developer/core/server), [Runtime selection](https://lmstudio.ai/docs/cli/runtime/runtime), [WSL interop](https://wsl.dev/technical-documentation/interop/).

## Version control and rebuilding / バージョン管理と再構築

[Source / ソース](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese) · [Release notes / 更新履歴](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/releases/tag/v1.6.2)

Current source and source tag: `v1.6.2`. The named installer asset is `ComfyUI-YuE2-Japanese-main.zip`. / 現行ソースとソースタグは `v1.6.2` です。導入用の名前付きAssetは `ComfyUI-YuE2-Japanese-main.zip` です。

Use the named v1.6.2 Release asset for installation; the exact tagged source can rebuild the same package. / 導入には名前付きv1.6.2 Release Assetを使用してください。同じ配布物をタグ付きソースから再構築できます。

`VERSION` contains the distribution identifier, `CHANGELOG.md` records changes, and `.gitattributes` prevents line-ending conversion in Git. / `VERSION` に配布識別子、`CHANGELOG.md` に変更点を記録し、Gitの改行変換は `.gitattributes` で止めています。

Build from the exact tagged source with these commands. / タグ付きソースから次のコマンドで構築できます。

```bash
git clone --branch v1.6.2 https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese.git
cd ComfyUI-YuE2-Japanese
python3 build_package.py --output /YOUR_OUTPUT_FOLDER
```

Replace `/YOUR_OUTPUT_FOLDER` with your output directory. / `/YOUR_OUTPUT_FOLDER` は保存先フォルダーへ置き換えてください。

Extract the generated ZIP into a new folder and run `python3 -B verify_package.py` inside it. / 生成ZIPを新規フォルダーへ展開し、その中で `python3 -B verify_package.py` を実行してください。

The SHA256 manifest covers every file except itself and rejects missing, changed and extra files. / SHA256一覧はマニフェスト自身以外の全ファイルを対象とし、欠落・変更・余分なファイルをエラーにします。

Verify before installation because normal Python execution may create `__pycache__`. / 通常のPython実行で `__pycache__` が作られる場合があるため、導入前に原本を検査してください。

Before publication, the clean remote-tag rebuild and downloaded Release ZIP are compared by relative file paths and SHA256. / 公開時にはクリーンな公開タグからの再構築と、取得したRelease ZIPの相対パス・SHA256を照合します。

## Licenses and references / ライセンス・参照

Integration code uses Apache-2.0; YuE2 models use CC BY-NC 4.0 for noncommercial use. / 連携コードはApache-2.0、YuE2モデルは非商用のCC BY-NC 4.0です。

Qwen, LM Studio and ComfyUI have their own terms; see `LICENSE`, `NOTICE.md` and the downloaded model licenses. / Qwen・LM Studio・ComfyUIは各配布元の条件に従い、`LICENSE`、`NOTICE.md`、取得したモデル内のライセンスも参照してください。

- [Official YuE2 source / YuE2公式ソース](https://github.com/multimodal-art-projection/YuE)
- [YuE2-3B model / YuE2-3Bモデル](https://huggingface.co/m-a-p/YuE2-3B)
- [YuE2-Vae model / YuE2-Vaeモデル](https://huggingface.co/m-a-p/YuE2-Vae)
- [Qwen3.5 9B in LM Studio / LM StudioのQwen3.5 9B](https://lmstudio.ai/models/qwen/qwen3.5-9b)
- [Reference article / 導入検討時の参考記事](https://note.com/humble_bobcat51/n/n977c99a109eb)

Press one of the eleven preset buttons to fill voice, genre, mood, instruments and BPM, then fine-tune the selection fields. / 11種類のプリセットボタンで声・曲調・雰囲気・楽器・BPMを一括設定し、選択欄で調整できます。

![Preset buttons / プリセットボタン](docs/assets/switches-v1.2.0.png)

Verified through the actual Run button: the Ballad preset produced 69.4 seconds of audio in 205.047 seconds end to end, including lyric planning and model switching; song generation and saving took 82.3 seconds. / 実際の実行ボタンから、バラード設定で69.4秒の音声を生成し、作詞・モデル切替を含む全工程205.047秒、曲生成・保存82.3秒を確認しました。

In pre-v1.4.0 validation, manual free input skipped the LLM and produced an original 53.479-second track; exact editing created 480,000 frames at 48 kHz (10 seconds) and retained the original. / v1.4.0より前の検証では自由入力でLLMを呼ばず53.479秒の元音声を生成し、48 kHz・480,000フレーム（10秒）へ編集して元音声を保持しました。



Switch validation: all three valid combinations passed the actual ComfyUI planning API; both OFF returned HTTP 400 before execution. / 切替検証：有効な3通りは実ComfyUIの作詞APIで成功し、両方OFFは実行前にHTTP 400で拒否しました。

In v1.2.1, the separate controller with both inputs ON produced 59.039 seconds of audio in 81.695 seconds from Run to saved completion, with no cached nodes; song generation/saving took 81.45 seconds. / v1.2.1の独立した切替ノードで両方ONにして59.039秒の音声を生成し、実行開始から保存完了まで81.695秒（キャッシュ省略なし）、曲生成・保存81.45秒を確認しました。


### Separate input control / 独立した入力切り替え

The Input switches node controls separate Presets and Free input nodes; timing stays in the controller. / 入力切替ノードで独立したプリセット・自由入力ノードを制御し、時間も切替ノードで設定します。

OFF inputs are dimmed and cannot be edited; existing values are retained and restored when enabled. / OFF側はグレー表示・編集不可となり、入力内容は消さずにONへ戻したときに再利用します。

With both ON, lyrics come from free input and style combines presets with free text; the AI creates the title. / 両方ONでは自由入力の歌詞とプリセット＋追記の曲調を使い、曲名はAIが作ります。

No automatic priority resolves contradictory styles; use free input alone to exclude all preset style. / 矛盾する曲調の自動優先処理はなく、プリセットの曲調を外したい場合は自由入力のみONにしてください。

Additional presets: Night jazz, Lo-fi, Dance, Orchestral, Japanese folk and Lullaby. / 夜のジャズ・ゆったりLo-fi・軽快なダンス・壮大なオーケストラ・しっとり和風・穏やかな子守歌を追加し、計11種類から選べます。


All 11 button settings passed the live API. The new Jazz button with free lyrics generated 38.679 seconds of audio in 51.354 seconds end to end, without cached nodes; genre quality was not rated for every preset. / 全11ボタンの設定は実APIで確認済みです。追加したジャズと自由入力歌詞では38.679秒の音声を全工程51.354秒・キャッシュ省略なしで生成しました。全プリセットの曲調再現品質を評価したものではありません。

Validated in the live workflow: 7 requested lyric lines produced 7 lines, 73.0s original audio and an exact 30.0s edited output in 194.824s end to end, including model loading and no cached node skipping. / 実ワークフローで7行指定から7行の歌詞・約73.0秒の元音声・30.0秒の編集音声を生成し、全工程194.824秒（モデル読込込み・キャッシュ省略なし）でした。

Pre-v1.4.0 manual API verification preserved the entered 4 lines even with a stored custom count of 17; the LLM was not called. / v1.4.0より前の手動API検証では自由指定17行の保存値があっても入力した4行を保持し、LLMは呼び出されませんでした。

The example starts with a full song and two verses, with image input OFF. / 配布例は1曲完走・2番で始まり、画像入力はOFFです。

Line validation covers 1–64; actual song generation was checked at 7 lines, not every length. / 行数の検査範囲は1〜64行で、実際の曲生成は7行で確認し、全行数を実生成したわけではありません。

Fixed recursion when disabled DOM inputs restored their values during queueing; a regression test covers the callback setter. / 無効な入力欄が実行時に値を復元して再帰する不具合を修正し、値設定コールバックの回帰テストを追加しました。

## Lyrics MIDI and VOCALOID / 歌詞付きMIDIとVOCALOID

The MIDI playback node shows the original lyrics and downloads MIDI containing kana lyric events on the vocal score track. / MIDI再生ノードには元の歌詞を表示し、歌唱楽譜トラックにかなの歌詞イベントを含むMIDIをダウンロードできます。

The note-to-lyric assignment is approximate; check readings, syllables, held notes and phrase boundaries in your singing editor. The preview uses a simple synthesized instrument, not a singing voice. / 音符と歌詞は仮割り当てです。歌唱編集ソフトで読み・音節・伸ばす音・フレーズの区切りを確認してください。ノードの試聴は簡易楽器音で、歌声ではありません。

VOCALOID6 version 6.2 and later supports importing MIDI lyric information, according to the [official FAQ](https://www.vocaloid.com/support/faq/617). / [公式FAQ](https://www.vocaloid.com/support/faq/617)によると、VOCALOID6 Ver.6.2以降はMIDIの歌詞情報の読み込みに対応しています。

Import the MIDI via File → Import, use its vocal melody track with a Japanese voice, and use Job → Convert Phonemes to Match Language if needed; see page 22 of the [official manual](https://rsc-net.vocaloid.com/assets/pdf_files/bb/VOCALOID_Reference_Manual_JPN.pdf). / 「ファイル→インポート」でMIDIを取り込み、歌唱メロディのトラックに日本語のボイスを設定し、必要に応じて「ジョブ→発音記号を言語に合わせて変換」を実行します。[公式マニュアル](https://rsc-net.vocaloid.com/assets/pdf_files/bb/VOCALOID_Reference_Manual_JPN.pdf)22ページを参照してください。

This provides a route to singing the melody and lyrics with VOCALOID6, using a separately installed editor and Japanese voice; importing alone does not guarantee correct pronunciation or alignment. / 別途導入したVOCALOID6と日本語ボイスで、このメロディーと歌詞を歌わせるための素材として利用できます。ただし、取り込むだけで読み方や音符への割当が正しくなる保証はありません。

This export has been checked by re-reading its Japanese lyric events; import and singing in VOCALOID itself have not been tested here. / この出力は日本語の歌詞イベントを再読み込みして確認しています。VOCALOID本体での取り込み・歌唱は未検証です。


The MIDI player highlights kana lyrics at the MIDI event times and follows seeking. This is approximate score alignment, not forced alignment to the generated vocals. / MIDI再生ノードでは歌詞イベントの時刻に合わせてかな歌詞を強調し、シークにも追従します。楽譜への仮割当であり、生成された歌声との厳密な同期ではありません。

Full-song artwork verification generated 214.48 seconds of audio without duration editing and completed both audio and MIDI output; this does not certify every visual detail or musical quality. / 1枚絵の1曲検証では214.48秒の音声を秒数編集なしで生成し、音声・MIDIの両出力が完了しました。画像の全細部の理解や音楽的品質を保証する検証ではありません。

Save the workflow after generation to retain the audio/MIDI player references and lyrics when reopening it. The media files remain in the output folder and are not embedded in the JSON. / 生成後にワークフローを保存すると、開き直した際に音声・MIDIの再生参照と歌詞を復元します。メディア本体はoutputフォルダーに保存され、JSONには埋め込みません。


## Known download issue / 既知の保存問題

In one Windows test environment, Chrome blocked downloads to Windows folders while saving to WSL succeeded, despite no configured Chrome policies. / 一部のWindows検証環境で、Chromeのポリシー設定がない状態でもWindows側フォルダーへのダウンロードがブロックされ、WSLへの保存は成功する現象を確認しています。

The cause remains unresolved; this is not established as a Chrome update or a workflow defect. / 原因は未解決で、Chromeの更新またはワークフローの不具合とは特定できていません。

Generated audio and MIDI remain under ComfyUI/output/audio/YuE2/; a blocked browser download does not mean generation failed. / 生成音声とMIDIはComfyUI/output/audio/YuE2/に残り、ブラウザーの保存失敗は曲生成の失敗を意味しません。


### Lyric readings and memory / 歌詞の読み修正・記憶

The included workflow already connects reading review between planning and song generation. / 配布ワークフローは作詞と曲生成の間に読み確認を接続済みです。
Enter one `単語=よみ` per line, for example `今日=きょう`. / 1行に1件、例として `今日=きょう` を入力します。
Once applies temporary overrides; Remember adds or updates entries; Delete accepts one registered word per line. / 「今回だけ」は一時修正、「記憶・更新」は登録・更新、「登録を削除」は単語だけを1行ずつ入力します。
Enabled uses remembered entries even with an empty correction field; OFF bypasses all readings and leaves the dictionary unchanged. / ONでは修正欄が空でも記憶した読みを適用し、OFFでは辞書を変更せず全修正を無効にします。
The review output shows singing lyrics and remembered entries after execution; display lyrics remain unchanged. / 実行後の確認出力で生成用の読みと記憶済み一覧を表示し、表示歌詞の表記は保持します。
Longer phrases win; replacements are literal and context independent. Register a longer phrase for ambiguous readings. / 長い語句を優先する文字列置換です。文脈で読みが違う場合は長い語句で登録してください。
The private dictionary is stored under the configured runtime in `private/lyric_readings.json`, outside the distribution. / 個人辞書は設定済み実行環境の `private/lyric_readings.json` に保存し、配布には含めません。
Regeneration can change melody and vocals; kana does not guarantee correct singing. / 再生成でメロディーや歌い方が変わる場合があり、かな指定でも正しい歌唱を保証しません。

After planning, edit the lower hiragana rows and choose Generate song or Cancel; enable the memory checkbox to remember edits. / 作詞後、下段のひらがなを編集して生成または中止を選びます。修正を記憶する場合は辞書登録のチェックをONにします。
Review is enabled by default; every execution reopens it even with fixed seeds. / 確認窓は既定でON。同じseedでも実行ごとに開きます。

The review window pairs each original lyric line above its editable reading below. Changed lines can be remembered as phrase readings. / 確認窓は1行ごとに上段へ元の歌詞、下段へ編集可能な読みを表示します。修正した行は語句の読みとして記憶できます。

Readings are converted to hiragana before review using the existing MIDI reading dependency; unresolved letters, numbers, or kanji require correction before confirmation. / 既存のMIDI用読み変換を用い、確認前にひらがなへ変換します。未変換の英数字・漢字が残る場合は修正してから確定します。
Automatic readings are suggestions, not verified pronunciation. / 自動変換は読み候補であり、正しい発音を検証したものではありません。

Before generation, a confirmation explains that lyrics/readings cannot be edited during that run and regenerating may change the song; Cancel returns to editing without saving or starting. / 生成前に、その回の歌詞・読みは開始後に修正できず、再生成で曲が変わる可能性があることを確認します。キャンセルでは保存・生成せず編集へ戻ります。

## Other apps and workflows / その他のアプリ・ワークフロー

[AI Manga Creative Suite overview / AIまんが制作エコシステムの全体案内](https://note.com/happy_duck780/n/nbdf826604ce7)

| Tool / ツール | Purpose / 用途 | Links / リンク |
| --- | --- | --- |
| Super FURU AI 4-koma System / Super FURU AI 4コマシステム | Manga generation / 漫画生成 | [GitHub](https://github.com/FURUYAN1234/nano-banana-pro) · [Guide / 解説](https://note.com/happy_duck780/n/ndf063558c1f5) |
| AI Image Bridge / クリスタ用AI画像編集プラグイン | Edit CLIP STUDIO PAINT layers with AI / クリスタのレイヤーをAIで編集 | [GitHub](https://github.com/FURUYAN1234/ai-image-bridge) · [Guide / 解説](https://note.com/happy_duck780/n/n6747a089fce7) |
| AI Story Maker / AI物語メーカー | Story and plot creation / 物語・プロット作成 | [GitHub](https://github.com/FURUYAN1234/story-maker) · [Guide / 解説](https://note.com/happy_duck780/n/nd3d972922868) |
| AI Character Sheet Maker / AIキャラクターシートメーカー | Character reference sheets / キャラクター資料作成 | [GitHub](https://github.com/FURUYAN1234/character-sheet-maker) · [Guide / 解説](https://note.com/happy_duck780/n/neccbebd7d957) |
| AI Comic Translation Tool / AI漫画翻訳ツール | Manga translation / 漫画翻訳 | [GitHub](https://github.com/FURUYAN1234/comic-translation) · [Guide / 解説](https://note.com/happy_duck780/n/ne462dfc55ec8) |
| PanoForge / 360度AIパノラマ生成ツール | 360-degree backgrounds / 360度背景生成 | [GitHub](https://github.com/FURUYAN1234/panoforge) · [Guide / 解説](https://note.com/happy_duck780/n/nb53b121fef88) |
| AI Voice Comic Maker / AI音声コミックメーカー | Voiced comic videos / 漫画の音声付き動画化 | [GitHub](https://github.com/FURUYAN1234/ai-voice-comic-maker) · [Guide / 解説](https://note.com/happy_duck780/n/ndc6533c1512f) |
| Monogatari Buzz Maker / 物語バズメーカー | Trend research and creative planning / 話題調査・創作企画 | [GitHub](https://github.com/FURUYAN1234/viral-radar) · [Guide / 解説](https://note.com/happy_duck780/n/ncc593101d77f) |
| Narrated Video Maker / ナレーション動画メーカー | Narrated videos with subtitles and BGM / ナレーション・字幕・BGM付き動画 | [GitHub](https://github.com/FURUYAN1234/gemini-narration-studio) · [Guide / 解説](https://note.com/happy_duck780/n/n97d49c1c98b1) |
| FURU Animation Studio / アニメ制作スタジオ | Animate manga with dialogue, music and sound effects / 漫画の人物を動かし、台詞・劇伴・効果音を合わせる | [GitHub](https://github.com/FURUYAN1234/furu-animation-studio) · [Guide / 解説](https://note.com/happy_duck780/n/nf9a11835069c) |
| FURU Voice Lens | Two-model speaker comparison / 2モデルによる声紋照合 | [GitHub](https://github.com/FURUYAN1234/furu-voice-lens) · [Guide / 解説](https://note.com/happy_duck780/n/n500688eb2cb5) |
| MiniMax H3 Video / MiniMax H3動画生成 | T2V, I2V and Ref2V workflows / 文章・開始画像・参照画像から動画生成 | [GitHub](https://github.com/FURUYAN1234/comfyui-h3-workflows) · [Guide / 解説](https://note.com/happy_duck780/n/n15e732b3147b) |
| MiniMax H3 MV / MiniMax H3ミュージックビデオ | Music videos from completed songs / 完成曲からMV制作 | [GitHub](https://github.com/FURUYAN1234/comfyui-h3-workflows) · [Guide / 解説](https://note.com/happy_duck780/n/ne8a84cb6db37) |
| KomaOrbit / 一枚絵から3D構図を探すツール | Explore viewpoints and export images / 視点の調整・画像出力 | [GitHub](https://github.com/FURUYAN1234/comfyui-h3-workflows) · [Guide / 解説](https://note.com/happy_duck780/n/n3f68482d5edd) |
| Long Video AnimeSharp Upscaler / 長尺動画AnimeSharpアップスケーラー | Video upscaling with audio retention / 音声を保持して動画を拡大 | [GitHub](https://github.com/FURUYAN1234/comfyui-long-video-upscaler) · [Guide / 解説](https://note.com/happy_duck780/n/n0f190160e307) |
| Japanese Narration / 日本語おまかせナレーション | Voice consultation and speech synthesis / 声の相談・音声生成 | [GitHub](https://github.com/FURUYAN1234/ComfyUI-Local-Narration-Japanese) · [Guide / 解説](https://note.com/happy_duck780/n/nda7ed302d544) |
| MangaScreen JP / 日本語操作・原寸出力対応版 | Manga lines, fills and screentones / 漫画の線画・ベタ・網点処理 | [GitHub](https://github.com/FURUYAN1234/ComfyUI-MangaScreen-JP) · [Guide / 解説](https://note.com/happy_duck780/n/n5c89a250fb82) |
| AI Usage / 残量（旧：Codex Usage） | Windows AI usage overlay (Codex, Antigravity, Claude, Muse Code) / Codex・Antigravity・Claude・Muse Codeの残量表示ツール | [GitHub](https://github.com/FURUYAN1234/codex-usage-overlay) · [Guide / 解説](https://note.com/happy_duck780/n/n98e53f17d74a) |
| Local Handoff MCP / ローカルの作業引き継ぎ | Resume work between Codex and Antigravity in the same project folder / 同じ作業フォルダーでCodexとAntigravityの作業を引き継ぐ | [GitHub](https://github.com/FURUYAN1234/local-handoff-mcp) · [Guide / 解説](https://note.com/happy_duck780/n/n806c7bc6de94) |
| AI Tracer Nazori-kun / AIトレーサー なぞり君 | Replay inking and original-color fills in a browser / ブラウザーでペン入れと元色の彩色を再生 | [Web app / 公開アプリ](https://furuyan1234.github.io/ai-tracer-nazori-kun/) · [GitHub](https://github.com/FURUYAN1234/ai-tracer-nazori-kun) · [Guide / 解説](https://note.com/happy_duck780/n/n75301de9493a) |

## CLIP Drop / 習作・ベータ版

クリスタの .clip を SVG・PSD・PNG に変換するWindows用の習作です。 / An experimental Windows converter for Clip Studio Paint files.

- [GitHub](https://github.com/FURUYAN1234/clip-drop) · [note](https://note.com/happy_duck780/n/n8a38199a75db)
