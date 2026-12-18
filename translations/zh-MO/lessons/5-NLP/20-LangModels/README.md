# 預訓練大型語言模型

在之前所有的任務中，我們都會使用已標註的資料集訓練神經網絡，令其執行特定任務。對於 BERT 等大型 Transformer 模型，我們會以自我監督的方式進行語言建模，建立語言模型，然後透過進一步的領域專屬訓練，令模型專門執行特定的下游任務。然而，研究已證明，大型語言模型即使沒有任何領域專屬訓練，也能解決許多任務。能夠做到這一點的一系列模型稱為 **GPT**: 生成式預訓練 Transformer。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## 文本生成與困惑度

神經網絡無需下游訓練便能執行一般任務的想法，見於 [《語言模型是無監督的多任務學習者》](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) 論文。其主要想法是，許多其他任務都可以透過 <strong>文本生成</strong>, 來建模，因為理解文本本質上代表能夠產生文本。由於模型是在涵蓋人類知識的大量文本上訓練，因此也會對各種主題有所了解。

> 理解和產生文本，也意味着對周遭世界有所認識。人們在很大程度上也是透過閱讀來學習，而 GPT 網絡在這方面亦相似。

文本生成網絡透過預測下一個字詞的機率 $$P(w_N)$$ 然而，下一個字詞的無條件機率等於該字詞在文本語料庫中的出現頻率。GPT 能夠提供 <strong>條件機率</strong> 亦即在已知前面字詞的情況下，下一個字詞的機率： $$P(w_N | w_{n-1}, ..., w_0)$$

> 你可以在我們的 [初學者數據科學課程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

語言生成模型的品質可以用 <strong>困惑度</strong>. 來衡量。這是一項內在指標，讓我們無需使用任何特定任務的資料集，也能衡量模型品質。它以 <em>句子的機率</em> 這一概念為基礎：模型會為較可能是真實的句子賦予較高機率 (（即模型不會對該句子感到 <strong>困惑</strong> ）)，並為較不合理的句子賦予較低機率 (例如 *它可以做甚麼?*)。當我們向模型提供真實文本語料庫中的句子時，預期這些句子的機率會較高，而 <strong>困惑度</strong>. 較低。從數學上來說，它的定義是測試集機率的標準化倒數：
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**你可以使用 [Write With Transformer（一個由 Hugging Face 提供、運行舊版 GPT-2 模型的示範）](https://transformer.huggingface.co/doc/gpt2-large)**. 來試用文本生成。這是較舊的示範，因此有時可能會比較慢或無法使用。在這個編輯器中，你可以開始輸入文本，然後按下 **[TAB]** 便會顯示幾個續寫選項。如果選項太短，或你不滿意，請再次按下 [TAB] ，便會有更多選項，包括較長的文本。

## GPT 是一系列模型

GPT 並非單一模型，而是由 [OpenAI](https://openai.com). 

開發和訓練的一系列模型。以下是三個歷史上的例子，展示了這一系列模型如何發展；它們並非今日選用模型的建議：

| [GPT-2](https://openai.com/index/better-language-models/) (於 2019 年公布) | [GPT-3](https://arxiv.org/abs/2005.14165) (於 2020 年介紹) | [GPT-4](https://arxiv.org/abs/2303.08774) (於 2023 年報告) |
| -- | -- | -- |
| 一個以 Transformer 為基礎的大型語言模型，擁有 15 億個參數，並以包含 800 萬個網頁的資料集訓練。 | 一個自回歸語言模型 (它根據前面的字詞預測每個下一個字詞) 擁有 1,750 億個參數。 | 一個多模態模型，可接收圖像和文本輸入，並產生文本輸出。其技術報告沒有披露模型大小。 |

以上數據來自連結中的公告、論文和報告。由於 GPT-4 報告沒有提供模型大小，因此請將任何引用的 GPT-4 參數數量視為未經核實。

## 在本地運行模型或呼叫託管部署

使用語言模型有兩種方式：

* <strong>本地模型</strong>: 模型會在你自己的電腦上運行。本課程中的 [範例筆記本](GPT-PyTorch.ipynb) 會採用這種方式：它會下載 [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M)，這是一個小型開放模型 (有 3.62 億個參數，採用 Apache-2.0 授權) ，經訓練以預測文本中的下一個字詞，並使用 Hugging Face 的 `transformers` 程式庫運行。OpenAI 最初推出的 GPT (「GPT-1」，2018 年) 是這一系列模型的歷史起點，但規模太小，無法按照筆記本中的提示運作。你不需要 Azure 帳戶、訂閱或 API 金鑰。
<em> <strong>託管模型</strong>: 雲端服務會替你運行模型。在 Microsoft Foundry 中，你可以建立一個 </em>部署* (即具名的模型端點) ，在自己的 Azure 訂閱中按名稱呼叫它。這種方式屬於可選項目，需要 Azure 訂閱，而且可能會產生費用。服務會按照 [公布的退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)淘汰模型，因此你在論文或較舊教學中看到的模型，可能已不再提供。請查看部署所使用的模型和版本，以及其退役時間。

可選項目：使用 [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)在你的電腦上運行小型模型，或使用 [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## 提示工程

GPT 經過海量數據訓練，以理解語言和程式碼，並會根據輸入內容提供輸出 (（提示）)。提示是 GPT 的輸入或查詢，當中會向模型提供要執行的任務指示。若要得到理想結果，你需要使用最有效的提示，這涉及選擇合適的字詞、格式、短語，甚至符號。這種方法稱為 [提示工程](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[這份文件](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) 提供更多有關提示工程的資訊。

## ✍️ 範例筆記本： [試用 GPT 類型模型](GPT-PyTorch.ipynb)

你可以在以下筆記本繼續學習：

* [使用小型 GPT 類型模型和 Hugging Face Transformers 生成文本](GPT-PyTorch.ipynb)

## 總結

新型通用預訓練語言模型不只會建模語言結構，還包含大量自然語言知識。因此，它們可以有效地用於零樣本或少樣本情境下解決一些 NLP 任務。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->