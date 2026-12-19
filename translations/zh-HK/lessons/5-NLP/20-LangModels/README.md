# 預先訓練的大型語言模型

在之前所有任務中，我們都使用有標籤的資料集訓練神經網絡，以執行特定任務。對於 BERT 等大型 Transformer 模型，我們會以自我監督的方式進行語言建模，建立語言模型，然後再透過特定領域的訓練，將模型調整至適用於特定下游任務。不過，研究已證明，大型語言模型即使完全沒有接受任何特定領域的訓練，也能解決許多任務。能夠做到這一點的一類模型稱為 **GPT**: 生成式預訓練 Transformer。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## 文字生成與困惑度

神經網絡毋須經過下游訓練便能執行一般任務的概念，見於 [《語言模型是無監督的多任務學習者》](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) 論文。其主要概念是，許多其他任務都可以透過以下方式建模： <strong>文字生成</strong>, 因為理解文字，本質上就是能夠產生文字。由於模型是以涵蓋人類知識的大量文字進行訓練，因此它也會對各種主題有所認識。

> 理解和產生文字，也代表對我們周遭的世界有所了解。人們很大程度上也是透過閱讀來學習，而 GPT 網絡在這方面亦相似。

文字生成網絡會透過預測下一個詞語的機率 $$P(w_N)$$ 然而，下一個詞語的無條件機率，等於該詞語在文本語料庫中的出現頻率。GPT 能夠提供 <strong>條件機率</strong> 即根據之前的詞語，預測下一個詞語的機率： $$P(w_N | w_{n-1}, ..., w_0)$$

> 你可以在我們的 [初學者資料科學課程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

語言生成模型的品質可以透過 <strong>困惑度</strong>. 來定義。這是一種內在指標，讓我們無須使用任何特定任務的資料集，也能量度模型品質。它建基於以下概念： <em>句子的機率</em> 模型會為較可能是真實句子的內容給予較高機率 (（也就是模型不會 <strong>感到困惑</strong> ）)，而對較不合理的句子則給予較低機率 (例如 *它能做到甚麼?*)。我們向模型提供真實文本語料庫中的句子時，預期這些句子的機率會較高，而 <strong>困惑度</strong>. 則會較低。從數學角度來說，它定義為測試集反機率的正規化值：
$$
\mathrm{困惑度}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**你可以使用以下工具試驗文字生成： [Write With Transformer，這是 Hugging Face 的示範工具，可執行較舊的 GPT-2 模型](https://transformer.huggingface.co/doc/gpt2-large)**. 這是較舊的示範工具，因此有時可能速度較慢或無法使用。在這個編輯器中，你可以開始輸入文字，然後按下 **[TAB]** 即可顯示幾個續寫選項。如果選項太短，或你不滿意，請再次按下 [TAB] ，便會有更多選項，包括較長的文字內容。

## GPT 是一個模型系列

GPT 並非單一模型，而是由 [OpenAI](https://openai.com). 

開發和訓練的一系列模型。以下是三個歷史例子，展示這個系列如何發展；它們並非現時模型的使用建議：

| [GPT-2](https://openai.com/index/better-language-models/) (於 2019 年公布) | [GPT-3](https://arxiv.org/abs/2005.14165) (於 2020 年介紹) | [GPT-4](https://arxiv.org/abs/2303.08774) (於 2023 年報道) |
| -- | -- | -- |
| 一個以 Transformer 為基礎的大型語言模型，擁有 15 億個參數，使用包含 800 萬個網頁的資料集訓練。 | 一個自迴歸語言模型 (它會根據前面的詞語預測下一個詞語) 擁有 1,750 億個參數。 | 一個多模態模型，可接收圖像和文字輸入，並產生文字輸出。其技術報告沒有披露模型規模。 |

以上數據來自連結中的公告、論文和報告。由於 GPT-4 報告沒有提供模型規模，因此任何有關 GPT-4 參數數量的說法都應視為未經核實。

## 在本機執行模型或呼叫託管部署

使用語言模型有兩種方式：

* <strong>本機模型</strong>: 模型會在你的電腦上執行。 [範例筆記本](GPT-PyTorch.ipynb) 在本課程中會採用這種方式：它會下載 [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M)，這是一個小型開放模型 (擁有 3.62 億個參數，採用 Apache-2.0 授權條款) 該模型經過訓練，可預測文字中的下一個詞語，並使用 Hugging Face `transformers` 程式庫執行。OpenAI 最初的 GPT (「GPT-1」，2018 年) 是這個系列的歷史起點，但規模太小，無法按照筆記本中的提示作答。你毋須 Azure 帳戶、訂閱或 API 金鑰。
<em> <strong>託管模型</strong>: 雲端服務會代你執行模型。在 Microsoft Foundry 中，你可以建立 </em>部署* (即具名的模型端點) ，並在自己的 Azure 訂閱中以名稱呼叫它。這種方式屬於可選方案，需要 Azure 訂閱，而且可能需要付費。服務會按照 [已公布的淘汰時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)淘汰模型，因此你在論文或較舊教學中讀到的模型，可能已不再提供。請確認部署所用的模型和版本，以及其淘汰時間。

可選項目：在你的電腦上執行小型模型，使用 [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)；或試用託管部署，使用 [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## 提示工程

GPT 經過大量資料訓練，以理解語言和程式碼，因此會根據輸入內容提供輸出 (提示)。提示是 GPT 的輸入或查詢，用來向模型提供指示，要求模型完成特定任務。要取得理想結果，你需要使用最有效的提示，包括選擇合適的字詞、格式、片語，甚至符號。這種做法稱為 [提示工程](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[本文件](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) 會提供更多有關提示工程的資訊。

## ✍️ 範例筆記本： [試玩 GPT 風格模型](GPT-PyTorch.ipynb)

你可以透過以下筆記本繼續學習：

* [使用小型 GPT 風格模型和 Hugging Face Transformers 生成文字](GPT-PyTorch.ipynb)

## 總結

新一代通用預訓練語言模型不但能建模語言結構，也包含大量自然語言內容。因此，它們能有效地以零樣本或少樣本方式解決一些 NLP 任務。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->