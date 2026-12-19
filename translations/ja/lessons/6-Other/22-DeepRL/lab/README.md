# Mountain Carを脱出させるための訓練

次のラボ課題 [AI for Beginnersカリキュラム](https://github.com/microsoft/ai-for-beginners).

## 課題

目標は、RLエージェントを訓練して [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) をGymnasiumで制御することです。

<img alt="Mountain Car" src="../../../../../../translated_images/ja/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## 環境

Mountain Carは、谷に閉じ込められた車で構成されています。目標は右側の丘にある旗に到達することです。アクションは、左に加速する、右に加速する、または加速しない、のいずれかです。観測値は位置と速度です。各ステップの報酬は-1です。目標に到達するとエピソードは終了し、制限時間に達すると打ち切られます。

## 開始用ノートブック

次を開いてラボを開始してください [MountainCar.ipynb](MountainCar.ipynb)

## やること

レッスンのCartPoleのコードをMountain Car向けに修正してください。Gymnasiumではすべての環境で同じインターフェースが使われますが、それでもアルゴリズムを各環境の観測値、アクション、報酬、終了条件に適合させる必要があります。Mountain Carの観測値は2つです (位置と速度) で、アクションは3つあり、報酬はCartPoleとは異なります。

完了したら、訓練した方策を複数の独立したエピソードでテストし、ノートブックのランダムなベースラインと比較してください。他の人が実行を再現できるよう、シード値と設定を記録してください。

## 要点

Gymnasiumではすべての環境で同じインターフェースが使われるため、新しい環境でRLアルゴリズムを試すのは、多くの場合簡単です。それでも、アルゴリズムが環境の観測値、アクション、報酬に適合するか確認する必要があります。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->