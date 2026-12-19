# 生成式網絡

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/33)

循環神經網絡 (RNN) 及其閘控單元變體，例如長短期記憶單元 (LSTM) 及閘控循環單元 (GRU) 提供了一種語言建模機制，因為它們能夠學習詞語的排序，並預測序列中的下一個詞語。這讓我們可以使用 RNN 執行 <strong>生成任務</strong>, 例如一般文字生成、機器翻譯，甚至圖片說明生成。

> ✅ 想想你在輸入文字時，曾多少次受惠於文字補全等生成任務。研究一下你喜愛的應用程式，看看它們有否採用 RNN。

在上一個單元討論的 RNN 架構中，每個 RNN 單元都會輸出下一個隱藏狀態。不過，我們亦可以為每個循環單元加入另一個輸出，讓它輸出一個 <strong>序列</strong> (其長度與原始序列相同)。此外，我們可以使用不會在每個步驟接收輸入的 RNN 單元，而只需提供一個初始狀態向量，然後產生一個輸出序列。

這樣便可以構建出下圖所示的不同神經網絡架構：

![顯示常見循環神經網絡模式的圖片。](../../../../../translated_images/zh-HK/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> 圖片來自網誌文章 [循環神經網絡令人難以置信的效用](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) 作者： [Andrej Karpaty](http://karpathy.github.io/)

* <strong>一對一</strong> 是一種傳統神經網絡，具有一個輸入和一個輸出
* <strong>一對多</strong> 是一種生成式架構，接收一個輸入值，並產生一連串輸出值。例如，如果我們想訓練一個 <strong>圖片說明生成</strong> 網絡，為圖片產生文字描述，我們可以將圖片作為輸入，透過 CNN 處理以取得其隱藏狀態，然後由循環鏈逐字產生說明
* <strong>多對一</strong> 對應上一個單元介紹的 RNN 架構，例如文字分類
* <strong>多對多</strong>, 或 <strong>序列到序列</strong> 對應的任務包括 <strong>機器翻譯</strong>, 在這種情況下，第一個 RNN 會將輸入序列的所有資訊收集至隱藏狀態，而另一個 RNN 鏈則會展開此狀態，形成輸出序列。

在本單元中，我們會專注於能協助我們生成文字的簡單生成模型。為求簡單，我們會使用字元級別的分詞方式。

我們會訓練這個 RNN 逐步生成文字。每個步驟中，我們會輸入一段長度為 `nchars`的字元序列，並要求網絡為每個輸入字元生成下一個輸出字元：

![顯示 RNN 生成單字「HELLO」示例的圖片。](../../../../../translated_images/zh-HK/rnn-generate.56c54afb52f9781d.webp)

生成文字時 (在推論期間)，我們會以某些 <strong>提示文字</strong>, 作為起點，將其傳入 RNN 單元以生成其中間狀態，然後從此狀態開始生成。我們每次生成一個字元，並將此狀態和生成的字元傳給另一個 RNN 單元，以生成下一個字元，直至生成足夠數量的字元。

<img src="../../../../../translated_images/zh-HK/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> 圖片由作者提供

## ✍️ 練習：生成式網絡

透過以下筆記本繼續學習：

* [使用 PyTorch 的生成式網絡](GenerativePyTorch.ipynb)
* [使用 TensorFlow 的生成式網絡](GenerativeTF.ipynb)

## 柔性文字生成與溫度

每個 RNN 單元的輸出都是一個字元機率分佈。如果我們總是選擇機率最高的字元作為生成文字中的下一個字元，文字往往會在相同的字元序列之間不斷循環，例如以下例子：

```
today of the second the company and a second the company ...
```

不過，如果我們查看下一個字元的機率分佈，便會發現幾個最高機率之間的差距可能不大，例如一個字元的機率可能是 0.2，另一個則是 0.19 等等。舉例來說，在序列 '*play*', 中，下一個字元同樣可能是空格或 **e** (，如單字 *player*).

這讓我們得出結論：選擇機率較高的字元不一定總是「公平」的，因為選擇機率第二高的字元仍可能產生有意義的文字。更好的做法是 <strong>抽樣</strong> 網絡輸出所提供的機率分佈中的字元。我們亦可以使用一個參數，稱為 <strong>溫度</strong>, ，以拉平機率分佈（如果我們想增加隨機性），或令分佈更陡峭（如果我們想更傾向選擇機率最高的字元）。

在上文連結的筆記本中，探索如何實作這種柔性文字生成。

## 總結

文字生成本身或許已經很有用，但更大的好處在於能夠使用 RNN，從某個初始特徵向量生成文字。例如，文字生成會用於機器翻譯的其中一個部分 (序列到序列；在這種情況下，來自 <em>編碼器</em> 的狀態向量會用來生成或 <em>解碼</em> 翻譯後的訊息)；另一個例子是生成圖片的文字描述 (在這種情況下，特徵向量會來自 CNN 特徵提取器).

## 🚀 挑戰

在 Microsoft Learn 上學習本主題的課程

* 使用以下工具生成文字： [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## 複習及自學

以下文章可助你增進知識

* 使用馬可夫鏈、LSTM 和 GPT-2 生成文字的不同方法： [網誌文章](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* 文字生成範例（使用 [Keras 文件](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [作業](lab/README.md)

我們已了解如何逐字元生成文字。在實驗課中，你將探索以詞語為單位的文字生成。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->