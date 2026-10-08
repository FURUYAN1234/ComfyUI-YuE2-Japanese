> 現行ソースと名前付き導入ZIPはv1.6.2です。LM Studioの起動連携修正と複数キャラ機能を含みます。

## 利用条件（2026-10-08 文書改定）

YuE2 Japanese v1.6.2：独立した連携コード・ワークフローはApache-2.0。別途導入するYuEコードもApache-2.0。 YuE2-3B・YuE2-Vaeの重みはCC BY-NC 4.0です。FURUは重みの商用利用を許可できず、有料制作が可能とは保証しません。モデルの利用条件と権利者を別途確認してください。

ソースコード公開・利用無料。個人利用、業務、社内利用、受託制作、無料の組み込み・無料提供には、申請・事前連絡・FURUの許可は不要です。第三者とAPIの条件は別です。

道具として制作した文章・画像・漫画・動画等は公開・販売・収益化・納品できます。FURUへの申請・個別許可・利用料・クレジット表記は不要です。

無料Web記事、note等の有料紹介記事、独自の解説・レビュー・講座は、対象ソフトウェアの複製・改変版を商品に含めなければ、FURUへの許可・事前連絡・利用料は不要です。

FURUが許諾できる操作画面・操作動画の紹介掲載と、通常の配布ページへのリンクを認めます。掲載した第三者の作品・画像・素材・音声等の権利と条件は別途確認してください。

無料再配布・無料組み込みでは各適用ライセンスに従い、必要な著作権表示・許諾文・第三者ライセンスを保持し、該当する改変を明示してください。サービスでは利用者が確認できる説明ページに適用条件を案内することをお願いしますが、既存ライセンスを超える義務は追加しません。FURUの公式・公認・提携と偽って表示しないでください。

現行のMIT・Apache-2.0・GPL-3.0許諾では、各ライセンスの義務を満たせば、ソフトウェアの販売・有料配布、有料商品等への組み込み、機能の有料提供、有料教材・購入者限定特典・会員向け配布への複製同梱も認められます。その許諾内の利用へFURUの事前許可を追加で求めません。7アプリの商品化の事前許可方針を、既に許諾済みの本プロジェクトへ遡及適用しません。第三者ライセンス・モデル・APIには別の制限があり、FURUは免除できません。

FURUの利用案内では広告収益や任意の寄付だけでは機能の有料提供として扱いません。社内だけの組み込み、自分で道具として使う受託制作・完成作品の販売・納品にはFURUの許可は不要です。この区分は第三者の非商用条件の意味を変更せず、広告付きの無料提供なども第三者条件を別途判断してください。

適用ライセンスの範囲外で個別の許可を求める場合は、プロジェクト・版・ファイル、利用方法、提供先、料金の有無を添えてFURUへお問い合わせください。FURUがメール等の記録に残る方法で許可の旨と対象範囲を返信すれば、その範囲で有効です。紙の契約書・押印は不要です。問い合わせ送信、自動返信、無応答だけでは許可になりません。前記の既存許諾内の利用には、この問い合わせは不要です。FURUは他者の権利を許可できません。

利用しただけでFURUが成果物の権利を取得したり、ソフトウェア条件を成果物へ適用したりしません。成果物中のソフトウェア自体の複製・改変部分は、別途その適用ライセンスに従います。著作権の成立・帰属、第三者の権利、契約、API提供元の条件は別途判断してください。

本案内はLICENSE_SCOPE.mdに版・コミット・ファイルとして記載したFURUの寄与部分を対象とします。第三者のコード・モデル・ノード・素材・外部サービス・別プロジェクトはそれぞれの条件を保持します。リンク・同梱・紹介しただけでFURUの許諾対象にはなりません。一般的なアイデア・手法・独自開発した実装・法令上認められる利用は制限しません。

過去に有効に付与されたMIT・GPL・Apache・Creative Commons等の許諾を取り消したり狭めたりしません。過去版・既存ZIP・従前の許諾を引き継ぐ部分は従来の許諾を保持します。2026-10-08の今回の文書改定は記載した現行ソースコミットの条件を明確化し、新たなソフトウェア制限は指定しません。将来変更する場合は適用可能な版・ファイル・権利者を明示し、以前の有効な許諾を狭めません。

法令で認められる範囲で現状のまま提供し、動作・適合性・成果物の独自性や第三者権利の非侵害を保証しません。法令上免除できない責任は免除しません。

公開案内は「ソースコード公開・利用無料」とします。商品化を制限する独自条件の対象を「OSS」と表示しません。今回の改定は既存のMIT・Apache・GPLを保持し、商品化制限のある独自条件へ置き換えません。

利用案内全文: https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/blob/main/FURU_TERMS.md
適用範囲: https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/blob/main/LICENSE_SCOPE.md


# 日本語でおまかせ作曲。漫画・1枚絵からテーマソングも作れるComfyUI導入ガイド

![日本語でおまかせ作曲](assets/note-thumbnail-v1.4.0.png)

## v1.6.1：複数キャラシートを別人物として作詞し、MVへ引き継ぐ

1枚のキャラクターシートや漫画画像に複数人がいても、1～12人を別々の人物として読み取るようにしました。名前、外見、役割、セリフ、行動、人物同士の関係を安定ID付きで保持し、表情差分やポーズ差分を別人として数えたり、複数人を1人へ統合したりしません。

曲の生成が成功すると、通常の `ComfyUI/output/audio/YuE2/日時_ID/` とは別に、⑥「曲完成と同時にMV素材を書き出す」が `ComfyUI/output/mv-assets/曲名_日時_ID/` を同時に作ります。

![YuE2からMiniMax H3 MVへの連携](assets/workflow-bridge-yue2-to-mv-v1.2.0.png)

MV素材には、完成した `master.flac`、表示用の正確な歌詞、歌唱用の読み、`lyrics.json`、元ファイルのハッシュを持つ `mv_manifest.json` を収録します。v1.6.1のschema v2では人物ごとのID・外見・役割・関係性も収録し、次のMVワークフローが同じシート内の人物を `<Subject 1>`、`<Subject 2>`…として別々に固定できます。歌詞時刻は推測して埋めず `not_aligned` と明示し、次のMVワークフローで最終音源へ合わせます。

実機では2人物の同じシートを使い、通常経路から181.798667秒・48 kHzステレオの曲とschema v2のMV素材を生成しました。アカリの赤橙色ボブ・眼鏡なし、ヒカリの金髪ボブ・青い目・丸眼鏡、2人の幼馴染関係を別々に保持し、3人目や表情差分を別人物として登録していないことを確認しています。

![v1.6.1でも維持するv1.6.0の実ワークフロー配置](assets/workflow-yue2-v1.6.0.png)

⑦の説明枠からMiniMax H3 MVワークフローへ進めます。作曲時と同じキャラクターシートを接続すると、MV側はmanifestの人物IDとシート画像を照合し、人物の融合・入れ替わり・分身を禁止した演出指示を作ります。20秒などの確認尺または曲末までの可変尺、字幕、元曲リップシンク指示、画風維持、タイトル、終了リンク、映像・音声フェード付きMVを生成できます。

- [YuE2 v1.6.2 導入ZIP](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/releases/download/v1.6.2/YuE2_Japanese_LMStudio_v1.6.2.zip)
- [YuE2 v1.6.2 Release](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/releases/tag/v1.6.2)
- [MiniMax H3 MVワークフロー](https://github.com/FURUYAN1234/comfyui-h3-workflows/releases/tag/v1.2.1)
- MVの詳しいnote：`https://note.com/happy_duck780/n/ne8a84cb6db37`

書き出しノードは標準ComfyUI `AUDIO` と任意JSONを受けるため、同じ受け渡し仕様を使えば他の歌声システムにも応用できます。既存の曲フォルダーへファイルを混ぜず、作曲用の記録とMV受け渡し素材を分離しています。

## v1.5.4：画像内の文字断片で作詞を止めず、歌を続ける

画像から歌を作るとき、画像中のラベルやライセンス表記などの英数字が歌詞へ混ざる場合があります。まずLLMに歌詞として自然な日本語へ直すよう依頼し、それでも残ったときだけ該当する1行を自然な日本語の歌詞へ置き換え、曲の生成を続けるようにしました。

実際にエラーになった同じ画像で、画像モードから182.96秒のFLACとMIDI出力まで完走しています。画像の読取り違い、LM Studio接続、曲生成の別の失敗を成功扱いにする変更ではありません。

- [導入ZIP v1.5.4](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/releases/download/v1.5.4/YuE2_Japanese_LMStudio_v1.5.4.zip)
- [リリースページ v1.5.4](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/releases/tag/v1.5.4)

## v1.5.3：LM Studioが起動途中でも待機して再試行

LM StudioのAPIがまだ起動していないとき、作詞ノードは起動コマンドの直後に失敗とはせず、APIが応答するまで待機するようにしました。最初の待機で応答しなければ、起動を1回だけ再試行します。

これで、LM Studio本体のコールド起動がCLIの30秒待機を超えた場合にも、起動完了後に作詞へ進めます。ポート設定の誤り、不正なAPI応答、モデル読込の失敗を成功扱いにする変更ではありません。

## v1.5.1：読み確認・記憶と、1曲完走を初期設定に



作詞後、曲生成前に読み確認の窓が開きます。上段が元の歌詞、下段が編集できるひらがなです。全行を確認し、必要なら「手で修正した読みを発音辞書へ登録する」にチェックします。個人辞書は専用実行環境の private/lyric_readings.json に保存し、配布ZIPには入りません。自動の読み候補には誤りがあるため、固有名詞などは確認してください。

右の「この読みで曲を生成」を押すと、開始後はその回の読みを修正できず、再生成すると曲が変わる可能性があることを1回確認します。キャンセルなら編集へ戻ります。左の中止ボタンは今回の生成を中止します。元の音声は残ります。

音声・MIDI再生ノードに「自動スクロール ON（目安）」を追加しました。再生位置に合わせて歌詞を送り、手でスクロールすると追従を止め、ボタンで再開できます。歌声との正確なカラオケ同期ではありません。画像OFF時には専用の画像読込も非活性化します。左の説明欄にはフォルダ構成図を追加しました。

画像のワークフローと同じように、「こんな感じの曲がほしい」と日本語で書いて、あとはローカルのAIに任せたい。今回は、その入口をComfyUIに用意しました。

入力するのは、たとえばこんな一言です。

> 雨の日にコンビニ行く感じ。ちょっと切ないけど明るい、女の子の声で。歌詞もおまかせ。

LM StudioのQwen3.5 9Bがこの文章から歌詞と曲調を作り、YuE2が歌と伴奏を生成します。作詞モデルをGPUから解放してから曲生成へ進むので、同じGPUを順番に使います。

試した環境では、4行の日本語歌詞から39.6秒の曲ができました。ComfyUIの実行開始から保存完了までは166.2秒。モデルの読み込みも含む時間です。ただし日本語の発音や歌詞の再現には確認が必要で、今回の結果を「毎回そのまま完成曲として使える」とは扱っていません。

## ワークフローの入手

- [導入ZIP v1.6.2](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/releases/download/v1.6.2/YuE2_Japanese_LMStudio_v1.6.2.zip)
- [ワークフローJSON](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/releases/download/v1.6.2/YuE2_Japanese_LMStudio_GPU.json)

初回はZIP全体を導入してください。JSON単体は導入済み環境への読み込み用です。

![プリセットと自由入力に対応したワークフロー](assets/workflow-v1.4.0.png)

## 漫画や1枚絵から、テーマソングも作れる

メインは「日本語でざっくり希望を伝えて、おまかせ作曲」。それに加えて、四コマ漫画や1枚絵を読み込ませ、物語や雰囲気からテーマソングを作る入力も用意しました。

画像テーマのノードをONにして画像の種類・読む順番を選ぶと、歌詞・曲名・曲調・楽器・テンポ・歌手の男女までAIに任せます。画像を使う場合は「1曲」に固定し、イントロから最後のサビ・アウトロまで作る構成です。通常の日本語入力、プリセット、自由歌詞、行数・秒数設定はグレーになり、OFFへ戻すと元の設定を再利用できます。

読み取った内容は詳細欄にも表示します。文字が小さい漫画や特殊なコマ割りには読み違いがあるため、セリフとオチを確認して使ってください。

曲名は手動歌詞を含めて全曲AIが考えます。音声とMIDIのダウンロード名は `曲名_v1.5.4_年月日時分秒.flac`／`.mid`。年から秒まで14桁で、同じ曲には同じ日時を付けます。

## ボタンで選ぶ・日本語で任せる・自由入力する

![入力切替・優先関係と11種類のプリセット](assets/switches-v1.2.0.png)

プリセットノードには「明るいポップ」「穏やかアコースティック」「切ないバラード」「元気なロック」「幻想的エレクトロ」に加え、「夜のジャズ」「ゆったりLo-fi」「軽快なダンス」「壮大なオーケストラ」「しっとり和風」「穏やかな子守歌」の計11種類のボタンがあります。押すと声・曲調・雰囲気・楽器・BPMがまとめて入り、個別の選択欄で調整できます。音声の特徴を指示するもので、特定の歌手の声を再現する音声クローン機能ではありません。

独立した入力切替ノードに「プリセットを使う」「手動入力を使う」のON/OFFスイッチがあります。プリセットだけONなら、日本語の希望と選択設定からLM Studioが作詞します。手動だけONなら、入力した歌詞・曲調を使い、曲名だけAIが考えます（歌詞と曲調は必須）。両方ONなら、手動歌詞を使い、プリセットに手動曲調を追加します。最後に残ったONをOFFにしようとしてもONを維持します。片方を切り替えるときは、先にもう片方をONにしてください。

OFF側のプリセット・自由入力欄はグレー表示になり編集できません。入力済みの内容は消さず、ONにすると再び使えます。曲調の矛盾は自動調整しないため、声や楽器を変更するときはプリセット側も合わせるか、その項目をおまかせにしてください。

![歌詞の行数は6種類＋自由指定](assets/lyric-presets-v1.2.1.png)

歌詞の行数は作詞ノードで「4・8・12・16・24・32行」「自由に指定（1〜64行）」から選べます。空行・見出しは行数に含めません。手動ONでは入力した歌詞をそのまま採用し、行数設定を無効表示にします。

曲の長さは「入力切替・優先関係」ノードの「曲の長さ」「曲の秒数」で設定します。作詞ノードの重複した時間設定はなくしました。歌詞行数と秒数は別の設定で、目標秒数によって選択行数を勝手に変えません。「可変尺」は自然に生成された長さを保ち、「目標尺」は指定秒数を目安に作詞します。「ぴったり尺」は生成後の音声をフェード・カット、または無音補完で指定秒数へ編集します。元の曲は audio_original.flac に残します。歌詞やフレーズの途中で切れる場合があり、モデルが自然な終わり方で秒数を守るという意味ではありません。

実検証では、プリセットから68.3秒の曲を生成しました。自由入力では53.5秒の元音声を生成し、10秒へ編集できました。完成欄には曲名・長さ・作成方法・歌詞・曲調を表示します。

v1.2.0の実生成検証では、自由指定7行から実際に7行の歌詞を生成し、約73.0秒の元音声を30.0秒へ編集できました。全工程194.824秒（モデル読込込み、キャッシュ省略なし）。手動入力は行数設定にかかわらず入力歌詞を保持することも確認しています。1〜64行の入力検査を行い、実曲生成は7行で確認しました。

v1.3.0では、MiniMax H3の動画ワークフローと同じ形式のLLM通知を追加しました。画面上部中央の通知と作詞ノード名に、起動・接続確認、GPUへの読込、作詞、GPU解放、完了を表示し、処理中は経過秒数が進みます。「LLM完了」は作詞が終わった段階で、曲そのものの完成は結果ノードで確認してください。手動歌詞は変更せず曲名用にLLMを起動し、キャッシュを使う場合も「LLMの起動なし」と表示します。エラー・中断でタイマーを止め、接続が切れた場合は処理状態が未確認であることを表示します。

![LLMをGPUへ読み込んでいる間の通知](assets/llm-status-v1.3.0.png)

v1.5.1の配布例は、画像OFF・1曲完走・2番で開きます。「1曲（イントロ〜エンディング）」は入力切替ノードの曲の長さで選べます。画像ONでは秒数自由の1曲構成に固定されます。AIがイントロ・1番・サビ・2番・サビ・ブリッジ・最後のサビ・アウトロを組み立て、歌唱セクションを各2〜4行、アウトロを1〜2行で作ります。このモードでは秒数と歌詞行数の欄を無効にし、音声を指定秒数でカットしません。自然な終わり方を指示しますが、仕上がりは試聴で確認してください。手動ONなら入力歌詞をそのまま使い、AIによる書き換えは行いません。

曲の保存・検査が終わると、曲生成ノードが緑枠になり「曲の生成完了」と表示します。上部にも曲名・長さ付きの大きな緑の通知が出ます。通知が消えた後もノードの完了表示は残り、③で再生、④で歌詞・曲情報を確認できます。

音声とMIDIは別々の再生ノードになり、それぞれに歌詞とダウンロードボタンを表示します。MIDIには歌唱メロディーの音符とかなの歌詞イベントを入れています。試聴は簡易楽器音です。元の歌声を再現するものではなく、歌詞の読み・音符への割り当て・タイミングは歌唱編集ソフトで調整してください。ぴったり尺の音声編集はMIDIには反映しません。

通常の文章入力では歌詞行数を選び、必要に応じて「ぴったり尺」へ変更できます。画像モードでは通常の行数・秒数指定を使いません。

## 最初に知っておいてほしいこと

扱うのは、リンク先の現在のYuE2-3Bです。旧YuE v1の導入記事とモデルを混ぜないでください。また、YuE2モデルはCC BY-NC 4.0、非商用の条件です。

YuE2単体でも日本語の歌詞・曲調で生成する実験は通りました。今回LLMを間に入れたのは、日本語が一切使えないからではなく、短く曖昧な依頼から歌詞や楽器・声・曲調まで補ってもらうためです。

以下は、これまでの[日本語LLMを使う動画ワークフロー記事](https://note.com/happy_duck780/n/n15e732b3147b)と同じく、配布物の中身、環境構築、モデル取得、操作、保存先の順で説明します。JSONだけでなく、導入スクリプトとカスタムノードを含むZIP一式を使ってください。

## 配布物と、別途必要なもの

|同梱物|用途|
|---|---|
|`workflows/*.json`|説明1枠＋実行ノードのComfyUIワークフロー|
|`custom_nodes/comfyui-yue2-local/`|カスタムノード1パッケージ。入力切替・プリセット・自由入力・作詞・曲生成のノード|
|`runtime/`|LM Studio連携とYuE2子プロセスの実行コード|
|`install.py`|専用Python環境とノード、JSONの配置|
|`models.json` / `download_models.py`|13ファイルの固定取得先とSHA256確認付き取得|
|`verify_package.py` / `SHA256SUMS.json`|配布内容の欠落・変更・余分なファイル検出|
|`docs/note-article.md` / `assets/`|note用原稿、ワークフロー画像、サムネイル|

**JSONだけを読み込んでも動きません。** ZIPを全部展開して導入してください。モデル、LM Studio、ComfyUI、生成曲、APIキーは同梱していません。外部の有料APIキーは不要です。初回のソフト・モデル取得にはインターネット接続を使います。

## 動作確認した環境

- Windows＋WSL2 Ubuntu、NVIDIA GPU（VRAM 16GB）。
- ComfyUIはWSL内の既存環境。YuE2だけPython 3.12.3の独立venv。
- YuE2側：PyTorch 2.10.0+cu128 / CUDA 12.8、sm_120対応を実機確認。
- LM Studio：Qwen3.5 9B Q4_K_M、GPU最大オフロード、コンテキスト4096（画像・33行以上は8192）。
- YuE2：非量子化YuE2-3B＋YuE2-Vae、公式コードの固定コミット。通常の32ステップ生成。独自のステップ削減は行っていません。

これは16GBで短い曲を生成できた実例です。すべての長さ・他GPUの動作を保証する最低要件ではありません。YuE2のモデル本体等で約7.8GBに加え、LLM・Python環境・ダウンロード用の空き容量が必要です。余裕を持って数十GBの空き容量を用意してください。

## 1. WindowsとWSLを準備

既にWSL内でComfyUIを使えている場合は、その環境を利用できます。既存ComfyUIのPythonやTorchをこの説明のために入れ替える必要はありません。

新規の場合はWindowsに[最新のNVIDIAドライバー](https://www.nvidia.com/Download/index.aspx)を入れ、[MicrosoftのWSL導入手順](https://learn.microsoft.com/windows/wsl/install)に従います。管理者PowerShellでのUbuntu 24.04導入例です。

```powershell
wsl --install -d Ubuntu-24.04
```

案内に従って再起動とUbuntuのユーザー作成を済ませます。以降、Linux用コマンドは**Ubuntuのターミナル**で実行します。WindowsのPowerShellへLinuxのコマンドをそのまま貼り付けないでください。

```bash
sudo apt update
sudo apt install -y git python3.12-venv libsndfile1 unzip build-essential
nvidia-smi
```

GPU名が表示されることを確認します。WSL内へ別のLinux用GPUドライバーを重ねて入れる手順ではありません。GPUが見えない状態なら、先にWindows側ドライバーとWSLの状態を確認してください。

## 2. WSL内にComfyUIを準備

既存環境があれば、その実際のフォルダーを以降の `--comfyui` に指定します。新規導入は[ComfyUI公式手順](https://docs.comfy.org/installation/manual_install)を参照してください。以下はCUDA 12.8版PyTorchを使う新規作成例です。GPUとドライバーの対応はComfyUI公式手順でも確認してください。`~/ComfyUI` が既に存在する場合、この新規作成例を重ねて実行しません。

```bash
cd ~
git clone https://github.com/Comfy-Org/ComfyUI.git
cd ~/ComfyUI
python3.12 -m venv .venv
.venv/bin/python -m pip install torch==2.10.0 torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py --listen 127.0.0.1 --port 8188
```

Windowsのブラウザーで `http://127.0.0.1:8188` を開きます。新規導入の確認ができたら、起動したターミナルで `Ctrl+C` を押して一度停止し、次の導入へ進みます。既存ComfyUIでは普段の起動方法を維持してください。YuE2用ライブラリは次の独立venvへ入るため、ComfyUI本体のrequirementsへYuE2を追加する必要はありません。

## 3. 配布ZIPを展開し、YuE2を導入

ZIPはUbuntuから使える作業フォルダーへ展開します。例：`~/Downloads/yue2-packages/` 配下。ZIP名は受け取った実ファイル名を指定します。

```bash
mkdir -p ~/Downloads/yue2-packages
unzip /mnt/c/Users/Windowsのユーザー名/Downloads/受け取ったZIP名.zip -d ~/Downloads/yue2-packages
```

展開されたフォルダーへ移動します。`README.md` と `install.py` が見える階層が正しい位置です。ブラウザーで編集中のワークフローを保存し、ComfyUIの実行キューが空の状態にしてから導入してください。

```bash
cd ~/Downloads/yue2-packages/YuE2_Japanese_LMStudio_v1.6.2
python3 verify_package.py
python3 install.py --comfyui ~/ComfyUI
```

インストーラーは公式YuE2ソースを固定コミットで取得します。新規環境は `~/.local/share/yue2/.venv` に作成し、更新時は既存の `local_config.json` にある専用環境を維持します。既存の異なるYuE2ソースへ勝手に上書きせず停止します。その場合は `--runtime ~/.local/share/yue2-music` のように別フォルダーを指定できます。

配布ZIPを別の場所へ展開した場合は、上記の `cd` のパスを読み替えてください。`--runtime` を変更した場合は、以降の専用環境のパスもその指定先へ読み替えます。

配置結果：

```text
~/.local/share/yue2/
  .venv/                  YuE2専用Python
  repo/                   固定した公式YuE2ソース
  planner.py / run_song.py
~/ComfyUI/
  custom_nodes/comfyui-yue2-local/__init__.py
  custom_nodes/comfyui-yue2-local/local_config.json
  user/default/workflows/YuE2/
    YuE2_日本語おまかせ_LMStudio_GPU.json
  models/yue2/
```

ノードを手動コピーする場合もフォルダーの二重入れに注意してください。`custom_nodes/comfyui-yue2-local/comfyui-yue2-local/__init__.py` ではありません。専用環境の位置はインストーラーが `local_config.json` に記録します。

導入後はComfyUIを再起動し、保存済みワークフローをブラウザーで再読込します。

## 4. LM Studioと作詞モデルを準備

Windowsに[LM Studio](https://lmstudio.ai/download)をインストールして起動します。ワークフロー左の「Qwen3.5 9Bを開く」から[モデルページ](https://lmstudio.ai/models/qwen/qwen3.5-9b)へ進み、LM Studioで **Qwen3.5 9BのQ4_K_M** をダウンロードしてください。作詞側モデルはComfyUIのmodelsフォルダーへ入れません。

UbuntuからWindows側CLIが見えることを確認します。

```bash
(cd ~/.local/share/yue2 && python3 -c "import planner; print(planner.cli('ls'))")
```

通常インストールのLM Studio CLIはWindowsのLocalAppDataから自動検出します。独自配置で見つからない場合のみ、ComfyUIを起動するUbuntuシェルで `YUE2_LMS_CLI` に実在する `lms.exe` のWSL形式パスを設定します。

```bash
export YUE2_LMS_CLI='/mnt/c/実際の配置先/lms.exe'
```

実行時にCLIで専用の `yue2-planner` としてモデルをロードし、作詞後にそのモデルだけをアンロードします。LM Studioは起動しておいてください。他の大きなモデルを手動ロードしたままだとVRAMが足りなくなることがあります。

接続先はWSLの既定ゲートウェイ側Windows、ポート1234です。APIが停止していればCLIで同アドレスへ起動します。WSLからWindowsへの接続が許可された構成を前提とし、インターネットへポートを公開する必要はありません。ミラーネットワーク、ポート変更、API認証必須構成はこの版の実機検証対象外です。接続できない場合はLM StudioのDeveloper画面とWindowsのファイアウォールを確認してください。

## 5. ワークフローからモデルを取得

取得したワークフローJSONをComfyUIの「開く」、またはキャンバスへのドラッグ＆ドロップで読み込みます。②のモデル選択欄と `properties.models` に、公式の固定リビジョンの取得先を設定しています。不足モデルの案内から取得先を開ける、ComfyUIで一般的な形式です。

**重み2ファイルだけでは動きません。** 設定・トークナイザー・ライセンスを含む13ファイルが必要です。ComfyUIの版によってはブラウザーのDownloadsへ保存され、自動でWSLの正しいフォルダーへ配置されません。**②の「必須モデル一式を取得 / Download models」ボタン**なら、全13ファイルを所定位置へ保存し、サイズとSHA256も確認します。取得中は同じボタンに状態を表示します。失敗時にはエラーが表示され、未完了の `.part` は完成品として使われません。ボタンと同じ処理をUbuntuから実行する方法は次です。

```bash
cd ~/Downloads/yue2-packages/YuE2_Japanese_LMStudio_v1.6.2
python3 download_models.py --comfyui ~/ComfyUI
python3 download_models.py --comfyui ~/ComfyUI --check-only
```

必須配置：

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

既存ファイルが正しければ再取得しません。内容不一致は上書きせずエラーになります。取得途中の `.part` は完成品として使いません。モデルの追加後はComfyUIを再起動またはモデル一覧を更新し、②で上記の2つの `model.safetensors` を選択してください。

## 6. 日本語で入力して生成

①に、例えば次を入力して「実行する」を押します。

> 雨の日にコンビニ行く感じ。ちょっと切ないけど明るい、女の子の声で。歌詞もおまかせ。

処理は「①作詞と曲調 → 作詞LLM解放 → ②YuE2生成 → ③再生」の順です。英語の曲調を書く必要はありません。④には歌詞・英語の曲調・実際の曲の秒数・保存先が表示されます。

|設定|意味|
|---|---|
|`brief`|日本語の希望。ジャンル、雰囲気、声、場面など|
|歌詞の行数|4・8・12・16・24・32行／自由に指定|
|自由指定の行数|1〜64行。自由指定のときだけ編集可能。空行と見出しは数えません|
|設定ノード `use_presets` / `use_manual`|個別ON/OFF。片方だけ・両方ONに対応。両方OFFは不可|
|設定ノード `timing`|可変尺・目標尺・ぴったり尺（編集）|
|設定ノード `seconds`|目標尺・ぴったり尺で使う10～240の整数|
|声・曲調・楽器・BPM|ボタンで一括設定した後、個別に調整可能|
|①`seed`|作詞候補を変える種|
|②`seed`|同じ歌詞・曲調から曲の候補を変える種|
|`model` / `vae`|取得済みYuE2-3B / YuE2-Vaeの重み|

時間は本文に「30秒くらい」と日本語で書くこともできます。ただし本文だけの秒数はLLMへの希望で、数値として検証する専用パーサーはありません。明確に渡したい場合はノードの時間設定を使います。ノードの秒数モードは本文より優先し、指定した歌詞行数を保ち、短い表現・テンポ・曲調への指示を調整します。

**目標尺は目安です。** 旧版の30秒指定では62.1秒となった実測があります。正確なファイル長が必要なら「ぴったり尺（編集）」を選びます。生成後のカット・フェード・無音補完なので、自然なフレーズ終端は保証しません。60／120秒・数値上限の実生成は未検証です。

## 出力先と記録

`ComfyUI/output/audio/YuE2/日時_ID/` へ保存します。主なファイルは `audio.flac`、`song_plan.json`、`score.abc`、`result.json`、`details.json` です。元の指示、生成歌詞・曲調、seedなどを残すため、別候補との比較に使えます。再生ノードの一時音声とは別に、完成音声をoutputへ保存します。

実行ログは専用環境の `jobs/` にあります。ログには入力した文章が含まれるため、公開配布へそのまま混ぜないでください。

## 実測と確認範囲

|条件|生成音声の長さ|全工程時間|
|---|---:|---:|
|日本語おまかせ、従来4行|39.5587秒|166.211秒|
|日本語おまかせ、目標30秒|62.1187秒|191.927秒|

全工程時間はComfyUIの実行開始から成功まで。LLMのロード、作詞、解放、YuE2のロードと生成、保存を含みます。成功した各1回の値で、前の失敗試行やモデルダウンロード時間は含みません。実行キャッシュによるノード省略はありません。従来4行のYuE2子プロセスのピークGPU確保量は約7.84GiB、予約量は約7.88GiBです。PC全体の最大VRAM値ではありません。

実際のComfyUIボタンから曲生成・ファイル保存を確認し、39.6秒音声はブラウザーの再生位置が進むことも確認しました。ASRでは日本語の冒頭が認識される一方、サビに歌詞との不一致がありました。歌唱側の違いと認識器の誤りをASRだけでは分けられないため、全歌詞の正確な歌唱や音楽品質の合格とは扱っていません。

日本語の曖昧な指示はLLMが具体的な歌詞と英語の曲調へ変換できました。またYuE2単体へ日本語の曲調と日本語歌詞を渡す実験でも生成は成功しています。「日本語は全く使えない」という結果ではありません。ただし、曖昧な要望をそのまま毎回意図通りに歌へ変換する能力の保証でもありません。[公式デモ](https://map-yue2.github.io/)にも日本語歌唱例があります。

## 困ったとき

### LM Studioで止まったときの復旧手順

作詞前に `powershell.exe`・`GetFolderPath('LocalApplicationData')` を含む `subprocess.CalledProcessError` が出た場合は、Windows側のLM Studio CLIを調べる処理で失敗しています。接続タイムアウトや `No LM Runtime found for model format 'gguf'` は、APIやRuntimeの確認が必要な別の症状です。

1. 未保存のワークフローと入力を保存し、他のComfyUIジョブが動いていないことを確認します。WindowsでLM Studioを開き、起動完了を待ちます。
2. WindowsのPowerShellで次の3つを確認します。独自配置では実際のCLIパスに置き換えます。GGUF Runtimeが未選択ならLM StudioのRuntime設定で導入済みのものを選び、Qwen3.5 9B Q4_K_Mの取得を完了させます。

```powershell
& "$env:USERPROFILE\.lmstudio\bin\lms.exe" --version
& "$env:USERPROFILE\.lmstudio\bin\lms.exe" server status
& "$env:USERPROFILE\.lmstudio\bin\lms.exe" runtime ls
```

3. Developer画面でAPIがポート1234で動き、ワークフローが使うWindows側ゲートウェイのアドレスへWSLから接続できることを確認します。アプリの起動だけではAPIの準備完了とは判断できません。
4. 保存後、他のジョブがないComfyUIを停止し、新しいUbuntuターミナルから普段の起動方法で起動し直して、保存済みワークフローを開き再実行します。長時間起動したプロセスに古いWSL連携先が残る場合があるため、ブラウザーだけの再読込では足りません。

PowerShellの探索だけが失敗し、CLI自体は動く場合は、ComfyUIを起動する前の同じUbuntuシェルで実パスを指定できます。`YOUR_WINDOWS_USER` を自分のWindowsユーザー名に置換し、ファイルの存在を確認してください。

```bash
export YUE2_LMS_CLI="/mnt/c/Users/YOUR_WINDOWS_USER/.lmstudio/bin/lms.exe"
"$YUE2_LMS_CLI" --version
```

この設定はCLI探索の迂回であり、API停止・接続先・ポートの誤りやRuntime・モデル不足は別途確認します。今回のためにComfyUI本体をGit更新する必要はありません。

2026年10月6日の検証では、ローカル連携コードの対処後、起動テスト19件と同じ失敗入力の通常経路を確認し、144.7秒の音声とMIDIを保存できました。最初のPowerShell失敗は再現できず、手動再起動だけの効果は未確認です。このコード対処はv1.6.2のソースと導入ZIPに含まれています。

詳しい操作は[LM Studio CLI](https://lmstudio.ai/docs/cli)、[APIサーバー](https://lmstudio.ai/docs/developer/core/server)、[Runtime](https://lmstudio.ai/docs/cli/runtime/runtime)、[WSL連携](https://wsl.dev/technical-documentation/interop/)の公式資料も参照してください。



|症状|確認する場所・対処|
|---|---|
|赤い未定義ノード|カスタムノードの配置階層とComfyUI起動ログを確認。配置後に本体再起動とブラウザー再読込|
|モデルがない／config・tokenizerがない|重みだけでなく13ファイルを取得し `download_models.py --check-only` で検査|
|CUDAが使えない／sm_120エラー|WSLの `nvidia-smi` とYuE2専用venvのTorchを確認。ComfyUI側と混同しない|
|LM Studio CLIがない|Windowsへ通常インストールして起動。独自配置なら `YUE2_LMS_CLI` を実パスで指定|
|モデルが見つからない|LM StudioでQwen3.5 9B Q4_K_Mの取得を完了。識別名 `qwen/qwen3.5-9b` を確認|
|接続拒否／タイムアウト|LM Studio Developer画面、ポート1234、WSLからWindowsへの通信を確認|
|VRAM不足|他の画像・動画・LLM処理を終え、短い試作で再実行|
|作詞が途中終了|曲生成は開始しません。ログとLM Studioのモデル設定を確認して再実行|
|中止がすぐ反映されない|YuE2子プロセスは停止処理あり。LM Studioのロード／API応答中は最大約180秒の待ちが残り得ます|
|秒数や歌詞が期待と違う|④と音声を確認。時間は目標、歌唱品質は候補ごとに試聴。seedで別候補を作成|

## バージョン管理と再構築

[GitHubソース](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese) / [この版のRelease](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/releases/tag/v1.5.2)

配布版：`v1.5.1`、タグ：`v1.5.1`。Releaseの `YuE2_Japanese_LMStudio_v1.5.2.zip` を使用してください。GitHub自動生成のSource code ZIPとは別です。


配布識別子は `VERSION`、変更点は `CHANGELOG.md` に記載しています。ソースはGitで管理し、改行変換を止める `.gitattributes` を設定しています。GitHubのタグ付きReleaseから配布ZIPを取得できます。

タグ付きソースからの構築：

```bash
git clone --branch v1.5.1 https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese.git
cd ComfyUI-YuE2-Japanese
```

```bash
python3 build_package.py --output /保存先フォルダー
```

生成ZIPを新規フォルダーへ展開し、その中で `python3 verify_package.py` を実行します。SHA256一覧はマニフェスト自身以外の全ファイルを対象とし、余分なファイルもエラーにします。確認後にPythonを実行すると `__pycache__` ができる場合があるため、配布原本の確認は導入前に行ってください。

## ライセンス・参照

連携コード：Apache-2.0。YuE2モデル：CC BY-NC 4.0。Qwen・LM Studio・ComfyUIは各配布元の条件に従います。詳細は `LICENSE` と `NOTICE.md`、取得した各モデル内のライセンスを参照してください。

- [YuE2公式ソース](https://github.com/multimodal-art-projection/YuE)
- [YuE2-3B](https://huggingface.co/m-a-p/YuE2-3B) / [YuE2-Vae](https://huggingface.co/m-a-p/YuE2-Vae)
- [LM StudioのQwen3.5 9Bページ](https://lmstudio.ai/models/qwen/qwen3.5-9b)
- [導入検討時の参考記事](https://note.com/humble_bobcat51/n/n977c99a109eb)


## 歌詞・曲情報と完了表示

④は「✅ 曲の生成が完了 / Completed」を先頭に、曲名、実際の長さ、目標時間、時間設定、曲生成・保存の所要時間、改行付き歌詞、曲調・声・楽器、保存先を表示します。表示を読みやすくする変更で、後続ノードへ渡す生成記録JSONは維持します。曲生成時間にはLM Studioでの作詞時間を含みません。

既存利用者は最新版ZIPを展開して整合性を確認し、`python3 install.py --comfyui ~/ComfyUI` を実行後、ComfyUIを再起動してブラウザーを再読込してください。編集中の指示は先に保存し、インストーラーが作るバックアップも保持してください。


更新後の通常ワークフローも実機で再確認：従来4行の日本語入力から59.9587秒の曲を生成。全工程171.848秒（作詞・ロード・保存を含む、キャッシュ省略なし）。曲生成から保存まで68.72秒。実ブラウザーで改行付き歌詞・曲情報・完了表示を確認。既存の同一条件をキャッシュで再表示する経路も確認。

公開記事・試聴例：https://note.com/happy_duck780/n/n57df44cf7fd2


掲載サンプル「傘下のコンビニエンス」（39.6秒）の生成歌詞：

```text
[Verse]
雨の音がリズムを刻む
温かいおにぎりが待つ

[Chorus]
少し切ないけど笑顔で
明るい灯りに照らされて
```

歌唱の書き起こしではなく、生成時に指定した歌詞です。試聴音声はnoteに掲載し、配布ZIPには同梱しません。

## プリセットと手動入力を個別にON/OFF

プリセットON・手動OFFなら、選択した設定を使ってLM Studioが作詞します。プリセットOFF・手動ONなら、自由入力の歌詞・曲調を使い、曲名だけAIが考えます（歌詞と曲調は必須）。両方ONなら、手動歌詞を使い、プリセットに手動曲調を追加できます。最後に残ったONをOFFにしようとしてもONを維持します。片方を切り替えるときは、先にもう片方をONにしてください。

プリセットボタンはプリセット側がONのときだけ使用できます。曲調の矛盾は自動解消しないため、声や楽器を変更したい場合はプリセット側も合わせるか、その項目をおまかせにしてください。

v1.2.1の独立した切り替えノードで両方ONを実機確認しました。59.039秒の音声を、実行開始から保存完了まで81.695秒で生成（キャッシュ省略なし）。曲生成・保存は81.45秒です。歌唱品質は別途試聴して確認してください。

両方ONの優先関係は切り替えノードにも記載しました。歌詞は自由入力、曲名はAIが作成。曲調はプリセット＋自由入力を上書きせず併用し、矛盾する指定の自動優先処理はありません。プリセット曲調を使わない場合は自由入力だけONにします。


追加した11種類のボタン設定は、すべて実APIで確認しました。「夜のジャズ」＋自由入力歌詞では38.679秒の音声を、実行開始から保存完了まで51.354秒で生成（キャッシュ省略なし）。全11種類を聴き比べて音楽品質を評価したものではありません。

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

## v1.5.1：標準の1曲完走に統一

1曲完走は従来の標準構成（器楽イントロ・1番・サビ・2番・サビ・ブリッジ・最後のサビ・アウトロ）です。番数選択はありません。手動歌詞はそのまま使用します。v1.5.0で残っていた番数選択を取り除きました。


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
| `details.json` | Song title, display lyrics, style and saved-file location for the player / 再生欄で使う曲名・表示歌詞・曲調・保存先 |
| `midi_export.json` | MIDI conversion results and lyric alignment information; present after MIDI export / MIDI変換結果・歌詞割当情報。MIDI出力時に作成 |
| `日時_ID.state.json` (next to the folder / フォルダーの隣) | Job progress/completion/error record / 処理の進行・完了・エラー記録 |

Some files exist only after their corresponding stage completes. These JSON files are readable records for checking or manually copying lyrics/settings; they do not guarantee identical regeneration. / 処理段階によって存在するファイルは異なります。JSONは確認や歌詞・設定の手動転記に使う記録で、同じ曲の再生成を保証するものではありません。

To reopen the node layout and inputs, save/export the workflow from ComfyUI after generation. Keep the corresponding audio/MIDI folder too: a saved workflow can retain player references, but it does not embed the media. Moving or deleting the files can break playback. / ノード配置と入力を再度開くには、生成後にComfyUIでワークフローを保存・エクスポートしてください。再生参照は保持できますが音声・MIDI本体は埋め込まれないため、曲フォルダーも一緒に保管してください。移動・削除すると再生できなくなる場合があります。

Records can include your prompts, lyrics and local paths; they are excluded from the public distribution. / 記録には入力文章・歌詞・ローカルパスが含まれるため、公開配布には含めません。

## 更新履歴

- **v1.5.4（2026年9月16日）**：画像内のラベル・ライセンス表記などの英数字がLLM修正後も歌詞へ残る場合、その行だけ自然な日本語へ置換して画像モードの作曲を続けます。以前エラーになった同じ画像で、182.96秒のFLACとMIDI出力まで完走しました。
- **v1.5.3（2026年9月16日）**：LM StudioのAPIが停止しているとき、CLIでの起動直後に失敗と扱わず、API応答を待つ処理を追加しました。応答がない場合は起動を1回だけ再試行し、それでも接続できなければ原因を確認できるエラーを表示します。ポート設定や不正なAPI応答、モデル読込の失敗を成功扱いにする変更ではありません。
- **v1.5.2（2026年9月14日）**：曲ごとのJSONの用途、ワークフローへの読込・復元非対応、再開用ワークフローと音声・MIDI本体の保管方法、FLACとMIDIの違いを追記。曲生成の動作は変更なし。
- **v1.5.1（2026年9月14日）**：番数選択を削除し、従来の標準構成（2番までを含む1曲完走）へ復帰。README・説明欄・記事・設定画像・配布リンクを修正。
- **v1.5.0についての訂正**：旧記事の「1〜3番を選択できる」は現在の仕様ではありません。最新版は標準構成のみで、手動歌詞は入力どおり使用します。

詳細と過去の配布物は [GitHub Releases](https://github.com/FURUYAN1234/ComfyUI-YuE2-Japanese/releases) を参照してください。
