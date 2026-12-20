# 多模態網路

Transformer 模型成功解決 NLP 任務後，類似的架構也被應用於電腦視覺。多模態模型會結合不同類型的資料，例如影像和文字。本課將介紹 CLIP，它能將影像與文字配對；接著介紹能根據文字生成影像的模型：DALL·E (已停用的模型，保留作為歷史紀錄) 以及取而代之的託管文字轉影像模型。

## 對比式語言－影像預訓練 (CLIP)

CLIP 的核心概念是比較文字提示與影像，並判斷影像和提示的相符程度。

![CLIP 使用獨立的影像和文字編碼器，比較配對後的表示](../../../../../translated_images/zh-TW/clip-arch.b3dbf20b4e8ed8be.webp)

> *圖片取自 [OpenAI 的 CLIP 部落格文章](https://openai.com/index/clip/)*

模型使用從網際網路取得的影像及其說明文字進行訓練。對每個批次，我們會取 N 組 (影像、文字)，並將它們轉換為一些向量表示 I<sub>1</sub>、...、I<sub>N</sub> / T<sub>1</sub>、...、T<sub>N</sub>。接著會將這些表示配對。損失函數的定義是：最大化一組配對所對應向量之間的餘弦相似度 (例如 I<sub>i</sub> 和 T<sub>i</sub>)之間的相似度，同時最小化其他所有配對之間的餘弦相似度。這就是這種方法稱為 <strong>對比式</strong>.

CLIP 模型和程式庫可從 [OpenAI 的 GitHub 存放庫](https://github.com/openai/CLIP)取得。這種方法介紹於 [OpenAI 的 CLIP 部落格文章](https://openai.com/index/clip/)以及論文中更詳細的說明： [從自然語言監督中學習可轉移的視覺模型](https://arxiv.org/pdf/2103.00020.pdf).

完成模型預訓練後，我們可以提供影像和文字提示，取得相似度分數。對分數套用 softmax 會產生所提供候選項目的相對值，而不是描述為真的校準機率。分數和預測結果會依提示及所選的替代項目而有所不同。CLIP 可用於多種任務：

<strong>影像分類</strong>

假設我們要將影像分類為貓、狗和人類等類別。在這種情況下，我們可以提供一張影像，以及一系列文字提示: "<em>一張貓的照片</em>", "<em>一張狗的照片</em>", "<em>一張人類的照片</em>". 選擇相似度分數最高的提示，但請記住，正確的描述可能不在選項中。

![相同的 CLIP 示意圖：每張影像都會與每個文字提示逐一比對並以網格呈現；分類時會選取影像那一列中分數最高的項目](../../../../../translated_images/zh-TW/clip-class.3af42ef0b2b19369.webp)

> *圖片取自 [OpenAI 的 CLIP 部落格文章](https://openai.com/index/clip/)*

<strong>以文字搜尋影像</strong>

我們也可以反向操作。如果有一組影像，就可以將這組影像和文字提示傳入模型，找出與該提示最相似的影像。

## ✍️ 範例： [使用 CLIP 進行影像分類與影像搜尋](Clip.ipynb)

開啟 [Clip.ipynb](Clip.ipynb) 筆記本，看看 CLIP 的實際運作。

## 使用 VQGAN+CLIP 生成影像

CLIP 也可用於根據文字提示 <strong>生成影像</strong> 。若要做到這點，我們需要一個 <strong>生成器模型</strong> ，能根據向量輸入生成影像。其中一種模型稱為 [VQGAN](https://compvis.github.io/taming-transformers/) (向量量化 GAN).

VQGAN 方法結合卷積式影像編碼器與解碼器，以及經學習的 <strong>碼本</strong>, ，也就是一組可重複使用的影像局部。在訓練期間，以區塊為基礎的 <strong>判別器</strong> 會協助解碼器產生逼真的細節。判別器是一種網路，用來判斷影像的各個區塊看起來是否真實。接著，自回歸 Transformer 會學習預測碼本項目的序列，這就是原始研究生成新影像的方式。另一種由 CLIP 引導的最佳化方法，則可在不透過該 Transformer 取樣的情況下使用解碼器。

請前往 [Taming Transformers](https://compvis.github.io/taming-transformers/) 網站，深入了解 VQGAN。

VQGAN 和傳統 GAN 都無法保證每次輸入都能產生連貫的影像。CLIP 引導提供了一種依文字描述引導生成過程的方法，但無法保證結果一定符合描述。

![生成器產生影像，再由 CLIP 將影像與文字提示比較；比較結果會引導最佳化](../../../../../translated_images/zh-TW/vqgan.5027fe05051dfa31.webp)

若要生成符合文字提示的影像，我們會先使用隨機編碼向量，並將它傳入 VQGAN 以產生影像。接著使用 CLIP 產生損失函數，表示影像與文字提示的相符程度。然後透過反向傳播調整輸入向量參數，以最小化此損失。

實作 VQGAN+CLIP 的程式庫是 [Pixray](https://github.com/pixray/pixray)。它的主要分支自 2022 年以來就未再變更，因此請將它視為歷史範例，而非入門工具。

![由 Pixray 產生的圖片](../../../../../translated_images/zh-TW/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![由 Pixray 產生的圖片](../../../../../translated_images/zh-TW/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![由 Pixray 產生的圖片](../../../../../translated_images/zh-TW/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
根據提示生成的圖片 <em>一位年輕男性文學教師手持書本的水彩特寫肖像</em> | 根據提示生成的圖片 <em>一位年輕女性電腦科學教師與電腦的油畫特寫肖像</em> | 根據提示生成的圖片 <em>一位年長男性數學教師站在黑板前的油畫特寫肖像</em>

> 圖片取自 <strong>人工教師</strong> 作品集，作者為 [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (已停用) 以及取而代之的模型

DALL·E 是 OpenAI 第一個廣為人知的文字轉影像系列。它已 <strong>停用</strong>, 因此目前無法執行。不過，了解它仍有歷史價值，因為兩個版本採用了不同的概念。

* **DALL·E 1** ([公告](https://openai.com/index/dall-e/)) 是 GPT-3 的一個版本，具有 120 億個參數。它將文字和影像視為同一串 token，因此能以影像 token 接續文字提示。
* **DALL·E 2** ([公告](https://openai.com/index/dall-e-2/)) 採用 <strong>擴散模型</strong> ，並由 CLIP 影像嵌入引導，而非使用單一 token 串流。擴散模型會從隨機雜訊開始，逐步將雜訊移除。請參閱 [作者的研究說明](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI 的 [棄用頁面](https://developers.openai.com/api/docs/deprecations) (於 2026-12-11 查閱) 列出 `dall-e-2` 和 `dall-e-3` ，並註明停用日期為 2026 年 5 月 12 日，同時指向取而代之的影像生成指南。Microsoft Learn 的 [直接由 Azure 銷售的模型清單](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (於 2026-12-11 查閱) 已不再列出任何 DALL·E 模型。我們無法確認 DALL·E 1 何時停止提供。

### 當今的文字轉影像模型

在 Microsoft Foundry 中，文字轉影像模型現在主要來自兩個系列：OpenAI 的 **gpt-image** 模型，以及 Microsoft 的 **MAI-Image** 模型。上方的 Learn 頁面列出了 gpt-image 模型，而選擇性的 [MAI 影像模型實驗室](../../4-ComputerVision/X1-MAIVision/README.md) 則使用 MAI-Image API。

它們與 2021 年和 2022 年的方法有何不同？擴散技術是 DALL·E 2 背後的概念，現在已成為影像生成器的常見基礎；Microsoft 在其 [模型卡](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (（我們閱讀的 PDF 日期為 2026 年 11 月）)中將 MAI-Image 2.7 描述為以擴散技術為基礎。我們找不到 gpt-image 模型可供比較的架構說明，因此不對其架構做出推論。另有兩項實際差異較容易確認：目前的模型也能 <strong>編輯</strong> 你提供的影像，而且你是透過自己的部署，以託管服務的方式呼叫它們，而不是自行執行模型。

模型名稱和日期變動很快，因此這份表格只是某個時間點的資料，而非推薦清單。使用任何模型前，請先查看 [Foundry 模型停用時程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 。

**截至 2026 年 12 月的影像模型** (Microsoft Learn，於 2026-12-11 查閱)

| 模型 | 階段 | 停用日期 |
|---|---|---|
| gpt-image-1 | 預覽版 | 2026-10-28 (已停用) |
| gpt-image-1-mini | 正式上市 | 2027-04-07 |
| gpt-image-1.5 | 正式上市 | 2027-06-16 |
| gpt-image-2 | 正式上市 | 2027-10-21 |
| gpt-image-2.5-flare | 正式上市 | 2027-09-09 |
| gpt-image-2.5-sunburst | 正式上市 | 2027-09-09 |
| MAI-Image-2.6 和 2.6-Flash | 停用時程列為正式上市，模型頁面列為預覽版 | 2027-05-01 |
| MAI-Image-2.7 和 2.7-Flash | 預覽版 | 未列出 |

OpenAI 自家 API 的日期可能與 Azure 的日期不同。例如，OpenAI 的棄用頁面列出 `gpt-image-2` 停用日期為 2027 年 2 月 10 日，比上方的 Azure 日期更早。請務必確認你要使用的平台。我們也無法確認每個模型是否都開放新使用者使用，或是否需要註冊；Microsoft 的 [有限存取頁面](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) 指出，只有標示為有限存取的模型才需要註冊。

### 文字轉影片

模型也能根據文字生成短片。OpenAI 的 Sora 最廣為人知。OpenAI 的 [說明文章](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (於 2026-12-11 查閱) 指出，Sora 網頁版和應用程式體驗已於 2026 年 4 月 26 日停止提供，Sora API 則於 2026 年 9 月 24 日停止提供。同一個棄用頁面列出 `sora-2` ，但沒有一對一的替代品。不過，Microsoft Learn 的模型頁面在同一天仍將 `sora-2` 描述為「預覽版」，而且我們無法確認它在 Azure 上的停用日期。由於來源資訊不一致，本課不會使用或推薦任何影片模型。

## 2023 年的圖片

這三張圖片是 2023 年 6 月使用 DALL·E 2 生成的，該模型目前已停用。它們展示了當時影像生成器的能力；若想重現這項實驗，請使用目前的模型。

![一位年輕男性文學教師手持書本的水彩特寫肖像](../../../../../translated_images/zh-TW/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![一位年輕女性電腦科學教師與電腦的油畫特寫肖像](../../../../../translated_images/zh-TW/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![一位年長男性數學教師站在黑板前的油畫肖像](../../../../../translated_images/zh-TW/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
2023 年 6 月，DALL·E 2 (已停用)。提示： <em>一位年輕男性文學教師手持書本的水彩特寫肖像</em> | 2023 年 6 月，DALL·E 2 (已停用)。提示： <em>一位年輕女性電腦科學教師與電腦的油畫特寫肖像</em> | 2023 年 6 月，DALL·E 2 (已停用)。提示： <em>一位年長男性數學教師站在黑板前的油畫特寫肖像</em>

生成的影像可能反映訓練資料中的偏見，也可能錯誤呈現人物和細節。請評估輸出是否適合預定用途，告知他人影像是由 AI 生成，且不要將生成內容視為證據。

## 試用託管文字轉影像模型

若想使用目前的託管模型生成和編輯影像，請參閱選擇性的 [MAI 影像模型實驗室](../../4-ComputerVision/X1-MAIVision/README.md)。它需要 Azure 帳戶，每張影像都會產生費用，並於 2026-12-11 在一個模型上進行即時測試。

## 參考資料

* VQGAN 論文： [用於高解析度影像合成的 Taming Transformers](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP 論文： [從自然語言監督中學習可轉移的視覺模型](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->