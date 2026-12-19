# オプティカルフローを使った動きの検出

実習課題： [AI for Beginners Curriculum](https://aka.ms/ai-beginners).

## 課題

次の [動画](../../../../../../lessons/4-ComputerVision/06-IntroCV/lab/palm-movement.mp4)では、人物の手のひらが左へ/右へ/上へ/下へ動きます（背景は安定しています）。

<img src="../../../../../../translated_images/ja/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

<strong>目標は</strong> Optical Flowを使って、動画のどの部分に上/下/左/右方向の動きが含まれているかを判定できるようになることです。

<strong>発展課題</strong> 実際に手のひらや/指の動きを肌の色を使って追跡することです。詳しくは [このブログ記事](https://dev.to/amarlearning/finger-detection-and-tracking-using-opencv-and-python-586m) または [こちら](http://www.benmeline.com/finger-tracking-with-opencv-and-python/).

## 開始用ノートブック

ラボを開始するには、 [MovementDetection.ipynb](MovementDetection.ipynb)

## 要点

動きの検出や指先の検出といった比較的複雑なタスクも、コンピュータービジョンだけで解決できる場合があります。そのため、OpenCVのようなライブラリで何ができるのかを知っておくと非常に役立ちます。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->