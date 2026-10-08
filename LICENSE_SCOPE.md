# License scope and existing permissions / ライセンス適用範囲と既存の許諾

Documentation revision / 文書改定: 2026-10-08. Software baseline / ソフトウェア基準: **YuE2 Japanese v1.6.2**, commit `e94dbc325b2e529431186e06b466e3d51b952636`.

This document clarifies rights; it does not replace [LICENSE](LICENSE), impose additional restrictions on existing software, change version numbers or republish ZIPs. / 本書は権利の説明です。[LICENSE](LICENSE)を置き換えず、既存ソフトウェアへ独自制限を加えず、版番号変更やZIP再公開も行いません。

| Scope / 対象 | Rights and applicable terms / 権利と適用条件 |
|---|---|
| Current code and workflow / 現行コード・ワークフロー | Apache-2.0 for the independent integration code/workflow; separately installed YuE code is Apache-2.0. / 独立した連携コード・ワークフローはApache-2.0。別途導入するYuEコードもApache-2.0。 |
| Rights holders / 権利者 | FURU/FURUYAN1234 integration contributions; M-A-P YuE authors and model rights holders; Qwen authors; mido, pykakasi and abcMIDI authors. / 連携部分はFURU/FURUYAN1234。M-A-PのYuE作者・モデル権利者、Qwen作者、mido・pykakasi・abcMIDIの作者は別の権利者。 |
| Third-party models and services / 第三者モデル・サービス | YuE2-3B / YuE2-Vae weights are CC BY-NC 4.0. FURU cannot authorize commercial use of these weights or guarantee that a paid production is allowed. Check the model license and rights holder separately. / YuE2-3B・YuE2-Vaeの重みはCC BY-NC 4.0です。FURUは重みの商用利用を許可できず、有料制作が可能とは保証しません。モデルの利用条件と権利者を別途確認してください。 |
| Existing releases and ZIPs / 既存Release・ZIP | Keep the license shipped with the acquired version; no retrospective custom restrictions. / 取得した版に付属する許諾を保持し、独自制限は遡及適用しません。 |
| Custom terms target in this revision / 今回の独自条件適用対象 | None of the existing code, workflow JSONs or inherited licensed files. / 既存コード・ワークフローJSON・従前許諾のあるファイルには新規適用しません。 |

Existing MIT/GPL/Apache grants allow paid distribution and commercial use subject to their respective obligations. No additional FURU application, permission or fee is required for those licensed uses. This does not authorize a noncommercial third-party model for commercial use. / 既存のMIT・GPL・Apache許諾は、それぞれの義務を守る有料配布・商用利用を認めます。その許諾内の利用についてFURUへの追加申請・許可・利用料は不要です。第三者の非商用モデルの商用利用まで許可するものではありません。

Retain the license texts and copyright/NOTICE files that apply to each component. Modified redistribution must satisfy the respective license, including source and notice obligations where applicable. The request to display service notices does not add a new requirement to MIT/GPL/Apache-only services. / 各構成要素のライセンス本文・著作権表示・NOTICEを保持してください。改変再配布では各許諾に従い、該当する対応ソースや表示の義務を満たしてください。サービス説明ページへの表示のお願いを、MIT・GPL・Apacheだけのサービスへ追加するものではありません。

See [component/model notices](NOTICE.md) and [FURU usage guidance](FURU_TERMS.md). / [構成要素・モデルの条件](NOTICE.md)と[FURUの利用案内](FURU_TERMS.md)を参照してください。

## File-level scope / ファイルごとの範囲

| Files/components / ファイル・構成要素 | Rights and conditions / 権利・条件 |
|---|---|
| `custom_nodes/**`, `runtime/**`, `install.py`, `download_models.py`, distributed workflow and root documents / 配布ワークフローとルート文書 | FURU integration contributions under Apache-2.0; inherited third-party portions follow NOTICE.md / FURU連携部分はApache-2.0、第三者由来部分はNOTICE.md参照 |
| Separately installed YuE code and separately downloaded YuE2/Qwen weights / 別途導入するYuEコード・YuE2/Qwen重み | YuE code Apache-2.0; YuE2 weights CC BY-NC 4.0; Qwen source terms / YuEコードとモデル重みの条件は別 |

Use per-file headers, bundled LICENSE/NOTICE files and the pinned source commit to resolve individual third-party contributions; the repository owner is not asserted to own all bundled material. / 個々の第三者寄与はファイル内表示・同梱LICENSE/NOTICE・上記ソースコミットで確認し、リポジトリ所有者が同梱物すべての権利者であるとは扱いません。
