# 多模態網絡

Transformer 模型成功解決 NLP 任務後，類似架構亦應用於電腦視覺。多模態模型會結合不同類型的資料，例如圖像和文字。本課會介紹 CLIP，這種模型能將圖像與文字配對；然後介紹根據文字生成圖像的生成模型：DALL·E (已停用的模型，僅作歷史記錄) 以及取代它的託管文字轉圖像模型。

## 對比式語言－圖像預訓練 (CLIP)

CLIP 的主要概念是比較文字提示與圖像，並判斷圖像與提示的吻合程度。

![CLIP 使用獨立的圖像和文字編碼器來比較配對表示](../../../../../translated_images/zh-HK/clip-arch.b3dbf20b4e8ed8be.webp)

> *圖片來源： [OpenAI 的 CLIP 網誌文章](https://openai.com/index/clip/)*

模型使用從互聯網取得的圖像及其說明文字進行訓練。對於每個批次，我們會取 N 對 (圖像、文字)，並將它們轉換為一些向量表示 I<sub>1</sub>、…、I<sub>N</sub> / T<sub>1</sub>、…、T<sub>N</sub>。然後會將這些表示互相配對。損失函數的定義是，盡量提高一對向量之間的餘弦相似度 (例如 I<sub>i</sub> 和 T<sub>i</sub>)，並盡量降低所有其他配對之間的餘弦相似度。因此，這種方法稱為 <strong>對比式</strong>.

CLIP 模型及程式庫可在 [OpenAI 的 GitHub 儲存庫](https://github.com/openai/CLIP)取得。這種方法載於 [OpenAI 的 CLIP 網誌文章](https://openai.com/index/clip/)，亦有更詳細的論文介紹： [從自然語言監督學習可遷移的視覺模型](https://arxiv.org/pdf/2103.00020.pdf).

完成預訓練後，我們可以提供圖像和文字提示，取得相似度分數。對分數套用 softmax 會得出所提供候選項目的相對值，而不是經校準、代表描述屬實的機率。分數和預測結果會受所選提示及替代項目影響。CLIP 可用於多項任務：

<strong>圖像分類</strong>

假設我們要將圖像分類為貓、狗和人類。在這種情況下，我們可以向模型提供一張圖像，以及一系列文字提示: "<em>一張貓的照片</em>", "<em>一張狗的照片</em>", "<em>一張人類的照片</em>". 選擇相似度分數最高的提示，但要記住，正確描述未必在選項之中。

![同一張 CLIP 示意圖：每張圖像都會與網格中的每個文字提示評分；分類時會選取圖像所在列中分數最高的項目](../../../../../translated_images/zh-HK/clip-class.3af42ef0b2b19369.webp)

> *圖片來源： [OpenAI 的 CLIP 網誌文章](https://openai.com/index/clip/)*

<strong>以文字搜尋圖像</strong>

我們亦可以反過來操作。如果有一組圖像，可以將這組圖像和文字提示交給模型，模型便會找出與指定提示最相似的圖像。

## ✍️ 範例： [使用 CLIP 進行圖像分類和圖像搜尋](Clip.ipynb)

開啟 [Clip.ipynb](Clip.ipynb) 筆記本，看看 CLIP 的實際運作。

## 使用 VQGAN+CLIP 生成圖像

CLIP 亦可用於根據文字提示 <strong>生成圖像</strong> 。要做到這一點，我們需要一個 <strong>生成模型</strong> ，能夠根據向量輸入生成圖像。其中一種模型稱為 [VQGAN](https://compvis.github.io/taming-transformers/) (向量量化 GAN).

VQGAN 方法結合卷積式圖像編碼器和解碼器，以及經學習得到的 <strong>碼簿</strong>, ，即一組可重用的圖像區塊。在訓練期間，基於圖像區塊的 <strong>判別器</strong> 會協助解碼器生成逼真的細節。判別器是一個網絡，用來判斷圖像中的每個區塊看起來是否真實。然後，自回歸 Transformer 會學習預測碼簿項目的序列；原始研究就是以此生成新圖像。另一種由 CLIP 引導的最佳化方法則可以在不從該 Transformer 取樣的情況下使用解碼器。

如欲進一步了解 VQGAN，請瀏覽 [Taming Transformers](https://compvis.github.io/taming-transformers/) 網站。

VQGAN 和傳統 GAN 都無法保證每次輸入都能生成連貫的圖像。CLIP 引導可讓生成結果朝文字描述的方向調整，但不能保證結果一定符合描述。

![生成模型會生成圖像，再由 CLIP 將圖像與文字提示比較；比較結果會用於引導最佳化](../../../../../translated_images/zh-HK/vqgan.5027fe05051dfa31.webp)

要生成符合文字提示的圖像，我們會先取一個隨機編碼向量，並將它傳入 VQGAN 生成圖像。然後使用 CLIP 產生損失函數，顯示圖像與文字提示的吻合程度。接着透過反向傳播調整輸入向量參數，目標是盡量降低損失。

一個實作 VQGAN+CLIP 的程式庫是 [Pixray](https://github.com/pixray/pixray)。它的主要分支自 2022 年起便沒有更新，因此應視作歷史例子，而不是入門工具。

![Pixray 生成的圖片](../../../../../translated_images/zh-HK/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Pixray 生成的圖片](../../../../../translated_images/zh-HK/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Pixray 生成的圖片](../../../../../translated_images/zh-HK/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
根據提示生成的圖片 <em>一幅文學科年輕男教師手持書本的水彩近照肖像</em> | 根據提示生成的圖片 <em>一幅電腦科學年輕女教師與電腦的油畫近照肖像</em> | 根據提示生成的圖片 <em>一幅黑板前數學科年長男教師的油畫近照肖像</em>

> 圖片來自 **Artificial Teachers** 系列，作者為 [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (已停用) 以及取代它的模型

DALL·E 是 OpenAI 首個廣為人知的文字轉圖像模型系列。它已 <strong>停用</strong>, 因此現時無法執行。它仍值得作為歷史了解，因為兩個版本採用了不同的概念。

* **DALL·E 1** ([公告](https://openai.com/index/dall-e/)) 是 GPT-3 的一個版本，擁有 120 億個參數。它將文字和圖像視為同一串 token，因此可以在文字提示後續生成圖像 token。
* **DALL·E 2** ([公告](https://openai.com/index/dall-e-2/)) 採用了由 CLIP 圖像嵌入引導的 <strong>擴散模型</strong> ，而非單一 token 串流。擴散模型從隨機雜訊開始，逐步將雜訊移除。請參閱 [作者的研究說明](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI 的 [棄用頁面](https://developers.openai.com/api/docs/deprecations) (於 2026-12-11 查閱) 列出 `dall-e-2` 及 `dall-e-3` ，其停用日期為 2026 年 5 月 12 日，並指向其圖像生成指南作為替代方案。Microsoft Learn 的 [直接由 Azure 銷售的模型清單](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (於 2026-12-11 查閱) 已不再列出任何 DALL·E 模型。我們無法確認 DALL·E 1 何時停止提供。

### 現今的文字轉圖像模型

在 Microsoft Foundry 中，現時的文字轉圖像模型主要來自兩個系列：OpenAI 的 **gpt-image** 模型和 Microsoft 的 **MAI-Image** 模型。上面的 Learn 頁面列出 gpt-image 模型，而選修的 [MAI 圖像模型實驗](../../4-ComputerVision/X1-MAIVision/README.md) 會使用 MAI-Image API。

它們與 2021 和 2022 年的方法有何不同？擴散是 DALL·E 2 背後的概念，現已成為圖像生成模型常用的基礎；Microsoft 在其 [模型卡](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (中將 MAI-Image 2.7 描述為基於擴散模型（我們查閱的 PDF 日期為 2026 年 11 月）。)我們找不到 gpt-image 模型相若的架構說明，因此不會對其架構作出推斷。兩個實際差異較容易確認：現今的模型亦可以 <strong>編輯</strong> 你提供的圖像，而你是透過自己的部署以託管服務方式呼叫模型，而不是自行執行模型。

模型名稱和日期變動很快，因此這張表只反映某一時點的資料，並非建議。使用任何模型前，請先查看 [Foundry 模型停用時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 。

**截至 2026 年 12 月的圖像模型** (Microsoft Learn，於 2026-12-11 查閱)

| 模型 | 階段 | 停用日期 |
|---|---|---|
| gpt-image-1 | 預覽版 | 2026-10-28 (已停用) |
| gpt-image-1-mini | 正式推出 | 2027-04-07 |
| gpt-image-1.5 | 正式推出 | 2027-06-16 |
| gpt-image-2 | 正式推出 | 2027-10-21 |
| gpt-image-2.5-flare | 正式推出 | 2027-09-09 |
| gpt-image-2.5-sunburst | 正式推出 | 2027-09-09 |
| MAI-Image-2.6 和 2.6-Flash | 停用時間表列為正式推出，模型頁面列為預覽版 | 2027-05-01 |
| MAI-Image-2.7 和 2.7-Flash | 預覽版 | 未有列出 |

OpenAI 自家 API 的日期可能與 Azure 的日期不同。例如，OpenAI 的棄用頁面列出 `gpt-image-2` ，停用日期為 2027 年 2 月 10 日，比上面的 Azure 日期早。請務必查看你將使用的平台。我們亦無法確認是否所有模型都開放新用戶使用，或是否需要註冊；Microsoft 的 [有限存取頁面](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) 指出，只有標示為有限存取的模型才需要註冊。

### 文字轉影片

模型亦可以根據文字生成短片。OpenAI 的 Sora 最為人熟悉。OpenAI 的 [說明文章](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (於 2026-12-11 查閱) 指出，Sora 網站和應用程式的服務已於 2026 年 4 月 26 日終止，Sora API 則於 2026 年 9 月 24 日終止。同一個棄用頁面列出 `sora-2` ，但沒有一對一的替代品。然而，同日 Microsoft Learn 的模型頁面仍將 `sora-2` 描述為「預覽版」，而我們無法核實其 Azure 停用日期。由於資料來源說法不一，本課不會使用或建議任何影片模型。

## 2023 年的圖片

這三張圖片於 2023 年 6 月使用現已停用的 DALL·E 2 製作。它們展示當時圖像生成模型的能力；如要重做這個實驗，請使用現行模型。

![一幅手持書本的年輕男文學教師水彩近照肖像](../../../../../translated_images/zh-HK/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![一幅手持電腦的年輕女電腦科學教師油畫近照肖像](../../../../../translated_images/zh-HK/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![一幅站在黑板前的年長男數學教師油畫肖像](../../../../../translated_images/zh-HK/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
2023 年 6 月，DALL·E 2 (已停用)。提示： <em>一幅文學科年輕男教師手持書本的水彩近照肖像</em> | 2023 年 6 月，DALL·E 2 (已停用)。提示： <em>一幅電腦科學年輕女教師與電腦的油畫近照肖像</em> | 2023 年 6 月，DALL·E 2 (已停用)。提示： <em>一幅黑板前數學科年長男教師的油畫近照肖像</em>

生成圖像可能反映訓練資料中的偏見，或錯誤呈現人物和細節。請按預定用途評估生成結果，告知他人圖像由 AI 生成，亦不要將生成內容視為證據。

## 試用託管文字轉圖像模型

如要使用現行託管模型生成和編輯圖像，請參閱選修的 [MAI 圖像模型實驗](../../4-ComputerVision/X1-MAIVision/README.md)。這需要 Azure 帳戶，每張圖像均需付費；我們曾於 2026-12-11 使用其中一個模型進行實測。

## 參考資料

* VQGAN 論文： [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP 論文： [從自然語言監督學習可遷移的視覺模型](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->