# 預訓練大型語言模型

在先前的所有任務中，我們都使用有標記的資料集來訓練神經網路執行特定任務。對於 BERT 等大型 Transformer 模型，我們會以自我監督的方式進行語言建模，建立語言模型，接著透過進一步的領域特定訓練，讓模型能處理特定的下游任務。不過，研究已證明，大型語言模型即使完全沒有接受領域特定訓練，也能解決許多任務。具備這種能力的一系列模型稱為 **GPT**: 生成式預訓練 Transformer。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## 文字生成與困惑度

神經網路不經下游訓練就能執行一般任務的概念，呈現在 [《語言模型是無監督的多任務學習者》](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) 這篇論文中。其主要概念是，許多其他任務都可以透過 <strong>文字生成</strong>, 來建模，因為理解文字本質上就代表能夠產生文字。由於模型是在涵蓋人類知識的大量文字上訓練，因此也會對各種主題具備豐富知識。

> 理解並能夠產生文字，也意味著對我們周遭的世界有所認識。人們在很大程度上也透過閱讀學習，而 GPT 網路在這方面也很相似。

文字生成網路會透過預測下一個詞的機率來運作 $$P(w_N)$$ 然而，下一個詞的無條件機率等於該詞在文字語料庫中的出現頻率。GPT 能提供 <strong>條件機率</strong> 也就是根據前面的詞來預測下一個詞的機率： $$P(w_N | w_{n-1}, ..., w_0)$$

> 如需進一步了解機率，請參閱我們的 [初學者資料科學課程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

語言生成模型的品質可以透過 <strong>困惑度</strong>. 這是一種內在指標，可讓我們不使用任何特定任務的資料集來衡量模型品質。它以 <em>句子的機率</em> 為概念基礎：模型會為可能是真實句子的句子賦予較高的機率 (（也就是說，模型不會對它感到 <strong>困惑</strong> ）)，而對較不合理的句子則賦予較低的機率 (（例如， *它能做到什麼?*)）。當我們將真實文字語料庫中的句子提供給模型時，預期它們會有較高的機率，以及較低的 <strong>困惑度</strong>. 從數學上來說，它定義為測試集反機率的正規化值：
$$
\mathrm{困惑度}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**您可以使用以下工具試玩文字生成： [Write With Transformer，這是 Hugging Face 提供、可執行較舊 GPT-2 模型的示範工具](https://transformer.huggingface.co/doc/gpt2-large)**. 這是較舊的示範工具，因此有時可能會執行緩慢或無法使用。在這個編輯器中，您可以開始撰寫文字，然後按下 **[TAB]** 就會看到幾個續寫選項。如果選項太短，或您不滿意，請再按下 [TAB] 一次，就會看到更多選項，包括較長的文字片段。

## GPT 是一系列模型

GPT 並非單一模型，而是由以下機構開發與訓練的一系列模型： [OpenAI](https://openai.com). 

以下是三個歷史上的例子。它們展示了這一系列模型如何發展，並非建議您現在使用這些模型：

| [GPT-2](https://openai.com/index/better-language-models/) (於 2019 年公布) | [GPT-3](https://arxiv.org/abs/2005.14165) (於 2020 年介紹) | [GPT-4](https://arxiv.org/abs/2303.08774) (於 2023 年報告) |
| -- | -- | -- |
| 以 Transformer 為基礎的大型語言模型，具有 15 億個參數，訓練資料集包含 800 萬個網頁。 | 自迴歸語言模型 (它會根據前面的詞來預測每個下一個詞) 具有 1,750 億個參數。 | 可接受影像與文字輸入，並產生文字輸出的多模態模型。其技術報告未揭露模型大小。 |

這些數據來自連結中的公告、論文和報告。由於 GPT-4 報告沒有提供模型大小，因此請將任何流傳的 GPT-4 參數數量視為未經證實。

## 在本機執行模型或呼叫託管部署

使用語言模型有兩種方式：

* <strong>本機模型</strong>: 模型會在您自己的電腦上執行。本課程中的 [範例筆記本](GPT-PyTorch.ipynb) 採用此方式：它會下載 [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M)，這是一個小型開放模型 (具有 3 億 6,200 萬個參數，採用 Apache-2.0 授權) 這個模型經過訓練，可預測文字中的下一個詞，並使用 Hugging Face `transformers` 函式庫來執行。OpenAI 最初的 GPT (「GPT-1」，2018 年) 是這一系列模型的歷史起點，但規模太小，無法配合筆記本中的提示使用。您不需要 Azure 帳戶、訂閱或 API 金鑰。
<em> <strong>雲端託管模型</strong>: 雲端服務會為您執行模型。在 Microsoft Foundry 中，您可以建立 </em>部署* (也就是具名的模型端點) 並在自己的 Azure 訂閱中以名稱呼叫它。這種方式為選用方案，需要 Azure 訂閱，且可能產生費用。服務會依照 [已公布的淘汰時程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)淘汰模型，因此您在論文或較舊教學中讀到的模型可能已不再提供。請確認部署使用的模型和版本，以及其淘汰時間。

選用項目：使用 [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)在您的電腦上執行小型模型，或使用 [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## 來試用託管部署

提示工程 (由於 GPT 已透過大量資料訓練來理解語言和程式碼，因此會根據輸入提供輸出)（提示） [。提示是 GPT 的輸入或查詢，透過提示可向模型提供要執行任務的指示。若要引導模型產生預期結果，您需要設計最有效的提示，包括選擇合適的字詞、格式、片語，甚至符號。這種做法稱為](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[提示工程](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) 本文件

## 提供更多提示工程相關資訊。 [✍️ 範例筆記本：](GPT-PyTorch.ipynb)

使用 GPT 風格模型進行實驗

* [請在以下筆記本中繼續學習：](GPT-PyTorch.ipynb)

## 使用小型 GPT 風格模型和 Hugging Face Transformers 生成文字

結論

## [新一代通用預訓練語言模型不只會建模語言結構，也包含大量自然語言內容。因此，它們能有效用於零樣本或少樣本設定下的部分 NLP 任務。](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->