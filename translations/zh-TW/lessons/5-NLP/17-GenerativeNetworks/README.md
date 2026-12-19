# 生成式網路

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/33)

循環神經網路 (RNN) 及其閘控單元變體，例如長短期記憶單元 (LSTM) 和閘控循環單元 (GRU) 提供了語言建模的方法，因為它們能學習詞語順序，並預測序列中的下一個詞。這讓我們能將 RNN 用於 <strong>生成式任務</strong>, 例如一般文字生成、機器翻譯，甚至圖像說明生成。

> ✅ 想想你曾經受益於哪些生成式任務，例如打字時的文字補全。研究一下你最喜愛的應用程式，看看它們是否運用了 RNN。

在上一單元討論的 RNN 架構中，每個 RNN 單元都會產生下一個隱藏狀態作為輸出。不過，我們也可以為每個循環單元加入另一個輸出，讓它能輸出一個 <strong>序列</strong> (其長度與原始序列相同)。此外，我們可以使用每個步驟都不接受輸入的 RNN 單元，只提供某個初始狀態向量，然後產生一連串輸出。

這讓我們能採用下圖所示的不同神經網路架構：

![顯示常見循環神經網路模式的圖片。](../../../../../translated_images/zh-TW/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> 圖片出自部落格文章 [循環神經網路令人難以置信的效能](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) 作者： [Andrej Karpaty](http://karpathy.github.io/)

* <strong>一對一</strong> 是傳統的神經網路，具有一個輸入和一個輸出
* <strong>一對多</strong> 是一種生成式架構，接受一個輸入值，並產生一連串輸出值。例如，如果我們想訓練一個 <strong>圖像說明生成</strong> 網路來為圖片產生文字描述，我們可以將圖片作為輸入，經由 CNN 傳遞以取得其隱藏狀態，接著讓循環鏈逐字產生說明文字
* <strong>多對一</strong> 對應於我們在上一單元中描述的 RNN 架構，例如文字分類
* <strong>多對多</strong>, 或 <strong>序列到序列</strong> 對應於下列任務，例如 <strong>機器翻譯</strong>, 在這類任務中，第一個 RNN 會將輸入序列的所有資訊收集到隱藏狀態中，另一個 RNN 鏈則會將此狀態展開為輸出序列。

在本單元中，我們將著重於能協助我們生成文字的簡單生成模型。為求簡單，我們會使用字元層級的分詞方式。

我們將訓練這個 RNN 逐步生成文字。每個步驟中，我們會取得一段長度為 `nchars`的字元序列，並要求網路為每個輸入字元生成下一個輸出字元：

![顯示 RNN 生成單字「HELLO」範例的圖片。](../../../../../translated_images/zh-TW/rnn-generate.56c54afb52f9781d.webp)

生成文字 (推論期間)時，我們會從某個 <strong>提示文字</strong>, 開始，將其輸入 RNN 單元以產生中間狀態，然後從這個狀態開始生成。我們一次生成一個字元，並將狀態和生成的字元傳遞給另一個 RNN 單元，以生成下一個字元，直到產生足夠的字元為止。

<img src="../../../../../translated_images/zh-TW/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> 作者提供的圖片

## ✍️ 練習：生成式網路

請在下列筆記本中繼續學習：

* [使用 PyTorch 的生成式網路](GenerativePyTorch.ipynb)
* [使用 TensorFlow 的生成式網路](GenerativeTF.ipynb)

## 軟性文字生成與溫度

每個 RNN 單元的輸出都是字元的機率分布。如果我們總是選擇機率最高的字元作為生成文字中的下一個字元，文字往往會在相同的字元序列之間不斷「循環」，例如這個例子：

```
today of the second the company and a second the company ...
```

不過，如果我們查看下一個字元的機率分布，可能會發現幾個最高機率之間的差距不大，例如某個字元的機率是 0.2，另一個是 0.19 等等。舉例來說，在序列 '*play*', 中，下一個字元可以同樣合理地是空格，也可以是 **e** (，就像單字 *player*).

這讓我們得出結論：選擇機率較高的字元不一定總是「公平」的，因為選擇次高機率的字元仍可能產生有意義的文字。因此，更好的做法是從網路輸出的機率分布中 <strong>抽樣</strong> 字元。我們也可以使用一個參數，稱為 <strong>溫度</strong>, 若想增加隨機性，就可以用它來調平機率分布；若想更偏向機率最高的字元，則可以讓分布更陡峭。

請在上方連結的筆記本中，探索如何實作這種軟性文字生成。

## 結論

文字生成本身或許就很有用，但更主要的優勢在於能使用 RNN，從某個初始特徵向量生成文字。例如，文字生成可用於機器翻譯 (序列到序列架構中，此時來自 <em>編碼器</em> 的狀態向量會用來生成或 <em>解碼</em> 翻譯後的訊息)；也可用於生成圖像的文字描述 (此時特徵向量會來自 CNN 特徵擷取器).

## 🚀 挑戰

在 Microsoft Learn 上學習本主題的相關課程

* 使用以下工具生成文字： [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## 複習與自學

以下文章可協助你拓展知識

* 使用馬可夫鏈、LSTM 和 GPT-2 生成文字的不同方法： [部落格文章](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* 文字生成範例，請參閱 [Keras 說明文件](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [作業](lab/README.md)

我們已了解如何逐字元生成文字。在實驗課中，你將探索詞彙層級的文字生成。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->