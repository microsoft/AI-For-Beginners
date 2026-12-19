# 翻訳

AI for Beginners の翻訳はすべて、英語の原文に基づき [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) が自動的に生成しています。このリポジトリでは、レッスンを手作業で翻訳していません。

## 手動で変更しないでください

次の場所にあるファイルを作成、編集、名前変更、移動、削除しないでください。

- `translations/` および `translated_images/` リポジトリのルートにある
- という名前のその他のフォルダー `translations`（ `etc/quiz-app/src/assets/translations/`）も含みます。このフォルダーには、英語版の生成済みクイズデータも格納されています。
- たとえば `README.ja.md`.

翻訳ツールは英語の原文からこれらのファイルを再生成するため、手動で編集すると変更が上書きされ、言語間で内容にずれが生じます。これらのファイルを変更するプルリクエストは、このページへの案内を添えてクローズされます。

## 代わりに行うこと

| 見つけた内容 | 行うこと |
|---|---|
| 英語のレッスン、ノートブック、課題、またはクイズの問題の誤り | こちらでプルリクエストを作成して、英語の原文を修正してください。翻訳には自動的に反映されます。詳しくは [CONTRIBUTING.md](../CONTRIBUTING.md). |
| ある言語での不自然または誤った表現、書式の崩れ、未翻訳のテキスト | 次の場所で issue を作成し [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) 、次のフォームを使用してください： <strong>翻訳に関するフィードバック</strong> フォーム。 |
| 新しい言語の追加リクエスト | Azure の/で issue を作成し、次のフォームを使用してください： <strong>言語サポートのリクエスト</strong> フォームです。 [サポート対象言語](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) は、そこに一覧表示されています。 |
| クイズアプリのクイズに誤りがある、または古い情報が表示されている | 英語の原文を編集し `etc/quiz-src/questions-en.txt` 、プルリクエストでその旨を伝えてください。そうすれば、メンテナーがクイズデータを再生成できます。 |

## 翻訳なしでコースをダウンロードする

このリポジトリのファイルの大半は翻訳版です。翻訳版を含めずにクローンするには、 [README](../README.md).

あらゆる言語を学ぶすべての学習者を支援してくださり、ありがとうございます。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->