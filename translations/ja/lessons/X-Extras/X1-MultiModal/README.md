# マルチモーダルネットワーク

NLPタスクを解決するTransformerモデルの成功を受け、同様のアーキテクチャがコンピュータービジョンにも応用されてきました。マルチモーダルモデルは、画像やテキストなど異なる種類のデータを組み合わせます。このレッスンでは、画像とテキストを対応付けるCLIPと、テキストから画像を生成するモデルDALL·E (現在は提供終了したモデル。履歴として掲載しています) 、および後継となるホスト型テキスト画像生成モデルを紹介します。

## 対照言語画像事前学習 (CLIP)

CLIPの主な考え方は、テキストプロンプトと画像を比較し、画像がプロンプトにどの程度合致するかを判定することです。

![CLIPは画像とテキストに別々のエンコーダーを使い、対応する表現を比較します](../../../../../translated_images/ja/clip-arch.b3dbf20b4e8ed8be.webp)

> *画像出典： [OpenAIのCLIPブログ記事](https://openai.com/index/clip/)*

このモデルは、インターネットから取得した画像とそのキャプションを使って学習します。各バッチについて、 (画像とテキスト)のペアをN組取り、それらをベクトル表現I<sub>1</sub>、...、I<sub>N</sub> / T<sub>1</sub>、...、T<sub>N</sub>に変換します。次に、それらの表現を対応付けます。損失関数は、1組に対応するベクトル (例：I<sub>i</sub> とT<sub>i</sub>)のコサイン類似度を最大化し、それ以外のすべての組のコサイン類似度を最小化するように定義されます。そのため、この手法は <strong>対照的</strong>.

CLIPモデルとライブラリは、次から入手できます。 [OpenAIのGitHubリポジトリ](https://github.com/openai/CLIP)。この手法については、 [OpenAIのCLIPブログ記事](https://openai.com/index/clip/)と、論文 [自然言語による教師あり学習から転移可能な視覚モデルを学習する](https://arxiv.org/pdf/2103.00020.pdf).

このモデルを事前学習した後、画像とテキストプロンプトを与えて類似度スコアを取得できます。スコアにsoftmaxを適用すると、指定した候補間での相対値が得られますが、説明が正しいことを示す校正済み確率ではありません。スコアや予測は、選んだプロンプトや代替候補によって変わります。CLIPはいくつかのタスクに利用できます。

<strong>画像分類</strong>

たとえば、画像を猫、犬、人間に分類するとします。この場合、モデルに画像と一連のテキストプロンプトを与えます。: "<em>猫の写真</em>", "<em>犬の写真</em>", "<em>人間の写真</em>". 類似度スコアが最も高いプロンプトを選びます。ただし、正しい説明が候補に含まれていない場合もあります。

![同じCLIPの図。各画像をグリッド内のすべてのテキストプロンプトと照合し、分類では画像の行で最も高いスコアを選択します](../../../../../translated_images/ja/clip-class.3af42ef0b2b19369.webp)

> *画像出典： [OpenAIのCLIPブログ記事](https://openai.com/index/clip/)*

<strong>テキストによる画像検索</strong>

逆のこともできます。画像のコレクションがある場合、そのコレクションとテキストプロンプトをモデルに渡すと、指定したプロンプトに最も近い画像が得られます。

## ✍️ 例： [画像分類と画像検索にCLIPを使う](Clip.ipynb)

次の [Clip.ipynb](Clip.ipynb) ノートブックを開いて、CLIPの動作を確認してください。

## VQGAN+CLIPによる画像生成

CLIPはテキストプロンプトからの <strong>画像生成</strong> にも使用できます。そのためには、ベクトル入力に基づいて画像を生成できる <strong>生成モデル</strong> が必要です。そのようなモデルの1つが [VQGAN](https://compvis.github.io/taming-transformers/) (ベクトル量子化GAN).

VQGANの手法では、畳み込み画像エンコーダーとデコーダーを、学習された <strong>コードブック</strong>, （再利用可能な画像パーツの集まり）と組み合わせます。学習中は、パッチベースの <strong>識別器</strong> によって、デコーダーがリアルな細部を生成できるようになります。識別器は、画像の各パッチが本物らしく見えるかを判定するネットワークです。その後、自己回帰型Transformerがコードブック項目の系列を予測するよう学習します。これが、元の研究で新しい画像を生成する方法です。別途行うCLIP誘導型の最適化では、そのTransformerからサンプリングせずにデコーダーを使用できます。

VQGANの詳細については、 [Taming Transformers](https://compvis.github.io/taming-transformers/) のウェブサイトをご覧ください。

VQGANも従来型GANも、あらゆる入力に対して一貫性のある画像を生成できるとは限りません。CLIPによるガイダンスを使うと、テキストの説明に沿うよう生成を誘導できますが、結果が説明と一致する保証はありません。

![生成器が画像を生成し、CLIPがテキストプロンプトと比較します。その比較結果を最適化の指針にします](../../../../../translated_images/ja/vqgan.5027fe05051dfa31.webp)

テキストプロンプトに対応する画像を生成するには、まずランダムなエンコーディングベクトルを用意し、VQGANに渡して画像を生成します。次にCLIPを使って、画像がテキストプロンプトにどの程度合致するかを示す損失関数を作ります。そして、入力ベクトルのパラメーターを誤差逆伝播法で調整し、この損失を最小化します。

VQGAN+CLIPを実装したライブラリに [Pixray](https://github.com/pixray/pixray)があります。メインブランチは2022年以降更新されていないため、これから使うツールではなく、歴史的な事例として扱ってください。

![Pixrayで生成された画像](../../../../../translated_images/ja/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Pixrayで生成された画像](../../../../../translated_images/ja/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Pixrayで生成された画像](../../../../../translated_images/ja/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
次のプロンプトから生成された画像： <em>本を持つ若い男性文学教師のクローズアップ水彩肖像画</em> | 次のプロンプトから生成された画像： <em>コンピューターを持つ若い女性コンピューターサイエンス教師のクローズアップ油彩肖像画</em> | 次のプロンプトから生成された画像： <em>黒板の前に立つ年配の男性数学教師のクローズアップ油彩肖像画</em>

> 画像出典： **Artificial Teachers** コレクション、制作： [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (提供終了) とその後継モデル

DALL·Eは、OpenAIが初めて広く知られるようになったテキスト画像生成モデル群です。現在は <strong>提供終了しており</strong>, 使うことはできません。それでも、2つのバージョンで異なるアイデアが使われていたため、歴史として知っておく価値はあります。

* **DALL·E 1** ([発表](https://openai.com/index/dall-e/)) は、パラメーター数120億のGPT-3のバージョンでした。テキストと画像を1つのトークン列として読み込むため、テキストプロンプトに画像のトークンを続けて生成できました。
* **DALL·E 2** ([発表](https://openai.com/index/dall-e-2/)) では、単一のトークン列ではなく、CLIPの画像埋め込みによって誘導される <strong>拡散モデル</strong> が使われていました。拡散モデルはランダムなノイズから始めて、段階的にノイズを取り除きます。詳しくは、 [著者による研究の説明](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAIの [提供終了に関するページ](https://developers.openai.com/api/docs/deprecations) (（2026-12-11閲覧）) には、 `dall-e-2` および `dall-e-3` が2026年5月12日に提供終了予定と記載され、後継として同社の画像生成ガイドが案内されています。Microsoft Learnの [Azureから直接販売されているモデル一覧](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (（2026-12-11閲覧）) には、DALL·Eモデルが掲載されていません。DALL·E 1がいつ利用できなくなったかは確認できませんでした。

### 現在のテキスト画像生成モデル

Microsoft Foundryでは、現在、テキスト画像生成モデルは主に2つの系統から提供されています。OpenAIの **gpt-image** モデルと、Microsoftの **MAI-Image** モデルです。上記のLearnページにはgpt-imageモデルが掲載されており、任意参加の [MAI画像モデルのラボ](../../4-ComputerVision/X1-MAIVision/README.md) ではMAI-Image APIを使用します。

これらは2021年や2022年の手法とどう違うのでしょうか。DALL·E 2の背景にある拡散技術は、現在では画像生成器の一般的な基盤となっています。また、Microsoftは [モデルカード](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (（確認したPDFの日付は2026年11月）)でMAI-Image 2.7を拡散ベースと説明しています。gpt-imageモデルについて同等のアーキテクチャ説明は見つからなかったため、ここでは断定しません。確認しやすい実用上の違いは2つあります。現在のモデルでは、指定した画像の <strong>編集</strong> もでき、モデルを自分で実行するのではなく、自分のデプロイを使ってホスト型サービスとして呼び出します。

モデル名や日付は頻繁に変わるため、この表はある時点の記録であり、推奨ではありません。モデルを使う前に、 [Foundryのモデル提供終了スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) を確認してください。

**2026年12月時点の画像モデル** (Microsoft Learn、2026-12-11閲覧)

| モデル | 段階 | 提供終了日 |
|---|---|---|
| gpt-image-1 | プレビュー | 2026-10-28 (すでに提供終了) |
| gpt-image-1-mini | 一般提供 | 2027-04-07 |
| gpt-image-1.5 | 一般提供 | 2027-06-16 |
| gpt-image-2 | 一般提供 | 2027-10-21 |
| gpt-image-2.5-flare | 一般提供 | 2027-09-09 |
| gpt-image-2.5-sunburst | 一般提供 | 2027-09-09 |
| MAI-Image-2.6および2.6-Flash | 提供終了スケジュールでは一般提供、モデルページではプレビュー | 2027-05-01 |
| MAI-Image-2.7および2.7-Flash | プレビュー | 掲載なし |

OpenAI独自のAPIでは、Azureと提供終了日が異なる場合があります。たとえば、OpenAIの提供終了に関するページには、 `gpt-image-2` が2027年2月10日に提供終了予定と記載されており、上記のAzureの日付より早くなっています。利用するプラットフォームで必ず確認してください。また、すべてのモデルが新規ユーザーに開放されているのか、登録が必要なのかも確認できませんでした。Microsoftの [限定アクセスのページ](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) には、「限定アクセス」と記されたモデルのみ登録が必要とあります。

### テキストから動画を生成

モデルはテキストから短い動画を生成することもできます。最もよく知られているのはOpenAIのSoraです。OpenAIの [ヘルプ記事](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (（2026-12-11閲覧）) によると、Soraのウェブ版とアプリ版は2026年4月26日に、Sora APIは2026年9月24日に提供終了しました。同じ提供終了ページには、 `sora-2` が一対一の後継なしで提供終了すると記載されています。一方、同日確認したMicrosoft Learnのモデルページでは、 `sora-2` は「プレビュー中」と記載されたままで、Azureでの提供終了日は確認できませんでした。情報源の記述が一致しないため、このレッスンでは動画モデルを使用したり推奨したりしません。

## 2023年の画像

この3枚の画像は、現在は提供終了しているDALL·E 2を使って2023年6月に生成しました。当時の画像生成器でできたことを示しています。同じ実験を行う場合は、現在のモデルを使ってください。

![本を持つ若い男性文学教師のクローズアップ水彩肖像画](../../../../../translated_images/ja/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![コンピューターを持つ若い女性コンピューターサイエンス教師のクローズアップ油彩肖像画](../../../../../translated_images/ja/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![黒板の前に立つ年配の男性数学教師の油彩肖像画](../../../../../translated_images/ja/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
2023年6月、DALL·E 2 (提供終了)。プロンプト： <em>本を持つ若い男性文学教師のクローズアップ水彩肖像画</em> | 2023年6月、DALL·E 2 (提供終了)。プロンプト： <em>コンピューターを持つ若い女性コンピューターサイエンス教師のクローズアップ油彩肖像画</em> | 2023年6月、DALL·E 2 (提供終了)。プロンプト： <em>黒板の前にいる年配の男性数学教師のクローズアップ油彩肖像画</em>

生成画像には、学習データの偏りが反映されたり、人や細部が不正確に描かれたりすることがあります。用途に照らして出力を評価し、画像がAI生成であることを人々に伝え、生成コンテンツを証拠として扱わないでください。

## ホスト型テキスト画像生成モデルを試す

現在のホスト型モデルで画像を生成・編集したい場合は、任意参加の [MAI画像モデルのラボ](../../4-ComputerVision/X1-MAIVision/README.md)をご覧ください。Azureアカウントが必要で、画像ごとに料金がかかります。2026-12-11に1つのモデルで実機テストを行いました。

## 参考資料

* VQGANの論文： [高解像度画像合成のためのTransformerの制御](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIPの論文： [自然言語による教師あり学習から転移可能な視覚モデルを学習する](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->