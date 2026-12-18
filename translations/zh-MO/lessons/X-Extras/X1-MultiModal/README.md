# 多模態網絡

Transformer 模型成功解決 NLP 任務後，類似的架構亦被應用於電腦視覺。多模態模型會結合不同類型的資料，例如圖像和文字。本課介紹 CLIP（用於配對圖像與文字），以及其後介紹由文字生成圖像的生成模型：DALL·E (已停止提供的模型，僅作歷史記錄) 以及取代它的託管文字生成圖像模型。

## 對比式語言－圖像預訓練 (CLIP)

CLIP 的主要概念是比較文字提示與圖像，並判斷圖像與提示的相符程度。

![CLIP 使用獨立的圖像和文字編碼器來比較配對表示](../../../../../translated_images/zh-MO/clip-arch.b3dbf20b4e8ed8be.webp)

> *圖片來自 [OpenAI 的 CLIP 網誌文章](https://openai.com/index/clip/)*

模型使用從互聯網取得的圖像及其說明文字進行訓練。對於每個批次，我們會取 N 對 (圖像、文字)，並將它們轉換為向量表示 I<sub>1</sub>、…、I<sub>N</sub> / T<sub>1</sub>、…、T<sub>N</sub>。然後將這些表示互相配對。損失函數的定義是，最大化一對中相應向量之間的餘弦相似度 (例如 I<sub>i</sub> 和 T<sub>i</sub>)，並最小化其他所有配對之間的餘弦相似度。這就是這種方法稱為 <strong>對比式</strong>.

CLIP 模型和程式庫可從 [OpenAI 的 GitHub 儲存庫](https://github.com/openai/CLIP)取得。相關方法載於 [OpenAI 的 CLIP 網誌文章](https://openai.com/index/clip/)，而論文則有更詳細的說明： [從自然語言監督中學習可遷移的視覺模型](https://arxiv.org/pdf/2103.00020.pdf).

完成模型預訓練後，我們可以向它提供圖像和文字提示，以取得相似度分數。對分數套用 softmax 可得出所提供候選項目的相對值，而非描述為真的校準機率。分數和預測結果取決於所選的提示和替代項目。CLIP 可用於多項任務：

<strong>圖像分類</strong>

假設我們要將圖像分為貓、狗和人類等類別。在這種情況下，我們可以向模型提供一張圖像及一系列文字提示: "<em>一張貓的照片</em>", "<em>一張狗的照片</em>", "<em>一張人類的照片</em>". 選取相似度分數最高的提示，同時要記住，正確的描述未必在候選項目之中。

![同一張 CLIP 示意圖：每張圖像都會與網格中的每個文字提示評分；分類時會選取該圖像所在列中分數最高的項目](../../../../../translated_images/zh-MO/clip-class.3af42ef0b2b19369.webp)

> *圖片來自 [OpenAI 的 CLIP 網誌文章](https://openai.com/index/clip/)*

<strong>以文字為基礎的圖像搜尋</strong>

我們也可以反過來做。如果有一組圖像，可以將這組圖像和文字提示一併交給模型，模型便會找出與指定提示最相似的圖像。

## ✍️ 範例： [使用 CLIP 進行圖像分類和圖像搜尋](Clip.ipynb)

開啟 [Clip.ipynb](Clip.ipynb) 筆記本，看看 CLIP 的實際運作。

## 使用 VQGAN+CLIP 生成圖像

CLIP 亦可用於 <strong>圖像生成</strong> ，根據文字提示生成圖像。為此，我們需要一個 <strong>生成器模型</strong> ，能夠根據向量輸入生成圖像。其中一個這類模型稱為 [VQGAN](https://compvis.github.io/taming-transformers/) (向量量化 GAN).

VQGAN 方法結合卷積式圖像編碼器和解碼器，以及經學習得出的 <strong>碼本</strong>, （可重用圖像部分的集合）。訓練期間，基於圖像區塊的 <strong>判別器</strong> 會協助解碼器生成逼真的細節。判別器是一種網絡，用來判斷圖像的每個區塊看起來是否真實。其後，自回歸 Transformer 會學習預測碼本項目的序列，這就是原始研究生成新圖像的方式。另一種由 CLIP 引導的最佳化方法則可在不透過該 Transformer 取樣的情況下使用解碼器。

如要進一步了解 VQGAN，請瀏覽 [Taming Transformers](https://compvis.github.io/taming-transformers/) 網站。

VQGAN 和傳統 GAN 都不能保證每次輸入都會產生連貫的圖像。CLIP 引導提供了一種方法，可引導生成結果符合文字描述，但不能保證結果一定符合描述。

![生成器會生成圖像，並由 CLIP 將圖像與文字提示比較；比較結果會引導最佳化](../../../../../translated_images/zh-MO/vqgan.5027fe05051dfa31.webp)

要生成與文字提示相符的圖像，我們會先從隨機編碼向量開始，並將它輸入 VQGAN 以生成圖像。接著使用 CLIP 產生損失函數，以顯示圖像與文字提示的相符程度。然後透過反向傳播調整輸入向量參數，目標是將此損失降至最低。

一個實作 VQGAN+CLIP 的程式庫是 [Pixray](https://github.com/pixray/pixray)。其主要分支自 2022 年起便沒有變更，因此應將它視為歷史範例，而非入門工具。

![Pixray 生成的圖片](../../../../../translated_images/zh-MO/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Pixray 生成的圖片](../../../../../translated_images/zh-MO/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Pixray 生成的圖片](../../../../../translated_images/zh-MO/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
根據提示生成的圖片 <em>一位年輕男性文學教師手持書本的水彩特寫肖像</em> | 根據提示生成的圖片 <em>一位年輕女性電腦科學教師與電腦的油畫特寫肖像</em> | 根據提示生成的圖片 <em>一位年長男性數學教師站在黑板前的油畫特寫肖像</em>

> 圖片來自 **Artificial Teachers** 系列，由 [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (已停止提供) 及其取代者

DALL·E 是 OpenAI 首個廣為人知的文字生成圖像系列。它已 <strong>停止提供</strong>, 因此現時無法執行。它仍值得作為歷史了解，因為兩個版本採用了不同的構想。

* **DALL·E 1** ([公告](https://openai.com/index/dall-e/)) 是一個有 120 億個參數的 GPT-3 版本。它將文字和圖像視為同一個 token 流來讀取，因此可以根據文字提示接續生成圖像 token。
* **DALL·E 2** ([公告](https://openai.com/index/dall-e-2/)) 採用了由 CLIP 圖像嵌入引導的 <strong>擴散模型</strong> ，而非單一 token 流。擴散模型從隨機雜訊開始，逐步將其移除。請參閱 [作者的研究說明](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI 的 [棄用頁面](https://developers.openai.com/api/docs/deprecations) (於 2026-12-11 查閱) 列出 `dall-e-2` 和 `dall-e-3` ，並指出其停用日期為 2026 年 5 月 12 日，並以其圖像生成指南作為替代方案。Microsoft Learn 的 [Azure 直接銷售的模型清單](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (於 2026-12-11 查閱) 已不再列出任何 DALL·E 模型。我們無法確認 DALL·E 1 停止提供的時間。

### 現今的文字生成圖像模型

在 Microsoft Foundry 中，現時的文字生成圖像模型主要來自兩個系列：OpenAI 的 **gpt-image** 模型和 Microsoft 的 **MAI-Image** 模型。上方的 Learn 頁面列出 gpt-image 模型，而選修的 [MAI 圖像模型實驗](../../4-ComputerVision/X1-MAIVision/README.md) 則使用 MAI-Image API。

它們與 2021 年和 2022 年的方法有何不同？擴散（DALL·E 2 背後的構想）現已成為圖像生成器的常見基礎，而 Microsoft 在其 [模型卡](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (（我們閱讀的 PDF 日期為 2026 年 11 月）)中將 MAI-Image 2.7 描述為基於擴散技術。我們找不到 gpt-image 模型的類似架構說明，因此不會對其作出此類宣稱。兩項實際差異則較容易確認：現時的模型亦可 <strong>編輯</strong> 你提供的圖像，而且你是以自己的部署方式呼叫託管服務，而非自行執行模型。

模型名稱和日期變動很快，因此此表只是某一時點的資料，並非使用建議。使用任何模型前，請先查看 [Foundry 模型停用時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 。

**截至 2026 年 12 月的圖像模型** (Microsoft Learn，於 2026-12-11 查閱)

| 模型 | 階段 | 停用日期 |
|---|---|---|
| gpt-image-1 | 預覽版 | 2026-10-28 (已於 2026-10-28 停用) |
| gpt-image-1-mini | 正式上市 | 2027-04-07 |
| gpt-image-1.5 | 正式上市 | 2027-06-16 |
| gpt-image-2 | 正式上市 | 2027-10-21 |
| gpt-image-2.5-flare | 正式上市 | 2027-09-09 |
| gpt-image-2.5-sunburst | 正式上市 | 2027-09-09 |
| MAI-Image-2.6 和 2.6-Flash | 停用時間表列為正式上市，模型頁面列為預覽版 | 2027-05-01 |
| MAI-Image-2.7 和 2.7-Flash | 預覽版 | 未有列出 |

OpenAI 自家 API 的日期可能與 Azure 的日期不同。例如，OpenAI 的棄用頁面列出 `gpt-image-2` 停用日期為 2027 年 2 月 10 日，早於上方的 Azure 日期。請務必查看你將使用的平台。我們亦無法確認每個模型是否都開放新用戶使用，或是否需要註冊；Microsoft 的 [有限存取頁面](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) 指出只有標示為有限存取的模型才需要註冊。

### 文字生成影片

模型亦可根據文字生成短片。OpenAI 的 Sora 最為人熟知。OpenAI 的 [說明文章](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (於 2026-12-11 查閱) 指出，Sora 網頁版和應用程式版已於 2026 年 4 月 26 日停止提供，而 Sora API 則於 2026 年 9 月 24 日停止提供。同一個棄用頁面列出 `sora-2` ，但沒有直接對應的替代方案。然而，同日查閱的 Microsoft Learn 模型頁面仍將 `sora-2` 描述為「預覽版」，而我們無法核實其 Azure 停用日期。由於資料來源互相矛盾，本課不會使用或推薦任何影片模型。

## 2023 年的圖片

這三張圖片於 2023 年 6 月使用 DALL·E 2 生成，該模型現已停止提供。它們展示了當時圖像生成器的能力；若要重現這項實驗，請使用現行模型。

![一位年輕男性文學教師手持書本的水彩特寫肖像](../../../../../translated_images/zh-MO/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![一位年輕女性電腦科學教師與電腦的油畫特寫肖像](../../../../../translated_images/zh-MO/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![一位年長男性數學教師站在黑板前的油畫肖像](../../../../../translated_images/zh-MO/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
2023 年 6 月，DALL·E 2 (已停止提供)。提示： <em>一位年輕男性文學教師手持書本的水彩特寫肖像</em> | 2023 年 6 月，DALL·E 2 (已停止提供)。提示： <em>一位年輕女性電腦科學教師與電腦的油畫特寫肖像</em> | 2023 年 6 月，DALL·E 2 (已停止提供)。提示： <em>一位年長男性數學教師站在黑板前的油畫特寫肖像</em>

生成圖像可能反映訓練資料中的偏見，或錯誤呈現人物和細節。請評估輸出是否適用於預定用途，告知他人圖像由 AI 生成，並不要將生成內容視為證據。

## 試用託管文字生成圖像模型

如要使用現行託管模型生成和編輯圖像，請參閱選修的 [MAI 圖像模型實驗](../../4-ComputerVision/X1-MAIVision/README.md)。此實驗需要 Azure 帳戶，每張圖像均需付費，並於 2026-12-11 在一個模型上進行即時測試。

## 參考資料

* VQGAN 論文： [用於高解像度圖像合成的 Taming Transformers](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP 論文： [從自然語言監督中學習可遷移的視覺模型](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->