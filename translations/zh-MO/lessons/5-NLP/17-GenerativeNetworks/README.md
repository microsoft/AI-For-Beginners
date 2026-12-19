# 生成式網絡

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/33)

循環神經網絡 (RNN) 及其閘控細胞變體，例如長短期記憶細胞 (LSTM) 及閘控循環單元 (GRU) 提供了一種語言建模機制，因為它們能夠學習詞語排序，並預測序列中的下一個詞。這讓我們可以使用 RNN 進行 <strong>生成式任務</strong>, 例如一般文字生成、機器翻譯，甚至圖像描述生成。

> ✅ 想想你曾幾何時受惠於生成式任務，例如打字時的文字補全。研究一下你喜愛的應用程式，看看它們是否運用了 RNN。

在上一個單元討論的 RNN 架構中，每個 RNN 單元都會產生下一個隱藏狀態作為輸出。不過，我們也可以為每個循環單元加入另一個輸出，這樣便可輸出一個 <strong>序列</strong> (長度與原始序列相同)。此外，我們可以使用每一步都不接受輸入的 RNN 單元，只提供某個初始狀態向量，然後產生一個輸出序列。

這樣便可構建下圖所示的不同神經網絡架構：

![圖片顯示常見的循環神經網絡模式。](../../../../../translated_images/zh-MO/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> 圖片取自網誌文章 [循環神經網絡的非凡效能](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) 作者 [Andrej Karpaty](http://karpathy.github.io/)

* <strong>一對一</strong> 是一種傳統神經網絡，具有一個輸入和一個輸出
* <strong>一對多</strong> 是一種生成式架構，接收一個輸入值並產生一系列輸出值。例如，如果我們想訓練一個 <strong>圖像描述生成</strong> 網絡以產生圖片的文字描述，我們可以將圖片作為輸入，透過 CNN 傳遞以取得其隱藏狀態，然後讓循環鏈逐字產生描述文字
* <strong>多對一</strong> 對應於我們在上一個單元介紹的 RNN 架構，例如文字分類
* <strong>多對多</strong>, 或 <strong>序列到序列</strong> 對應於例如 <strong>機器翻譯</strong>, 等任務；在這些任務中，第一個 RNN 會將輸入序列的所有資訊收集到隱藏狀態中，而另一個 RNN 鏈則會展開此狀態，形成輸出序列。

本單元將專注於協助我們生成文字的簡單生成模型。為求簡單，我們會使用字元級別的分詞。

我們會訓練這個 RNN 逐步生成文字。每一步都會取一段長度為 `nchars`個字元的序列，並要求網絡為每個輸入字元生成下一個輸出字元：

![圖片顯示 RNN 生成「HELLO」一詞的示例。](../../../../../translated_images/zh-MO/rnn-generate.56c54afb52f9781d.webp)

生成文字時 (推論期間)，我們會先提供某個 <strong>提示文字</strong>, ，並將其傳入 RNN 細胞以生成中間狀態，然後由此狀態開始生成。我們每次生成一個字元，並將狀態及生成的字元傳給另一個 RNN 細胞，以生成下一個字元，直至生成足夠的字元。

<img src="../../../../../translated_images/zh-MO/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> 圖片由作者提供

## ✍️ 練習：生成式網絡

請在以下筆記本中繼續學習：

* [使用 PyTorch 的生成式網絡](GenerativePyTorch.ipynb)
* [使用 TensorFlow 的生成式網絡](GenerativeTF.ipynb)

## 軟性文字生成與溫度

每個 RNN 細胞的輸出都是字元的機率分佈。如果我們總是選取機率最高的字元作為生成文字中的下一個字元，文字往往會在相同的字元序列之間不斷「循環」，如下例所示：

```
today of the second the company and a second the company ...
```

不過，如果我們查看下一個字元的機率分佈，可能會發現幾個最高機率之間的差距並不大，例如一個字元的機率為 0.2，另一個則為 0.19 等等。例如，當要確定序列中的下一個字元時 '*play*', 下一個字元同樣可能是空格，或 **e** (如單詞 *player*).

由此可見，選擇機率較高的字元並不總是「公平」的，因為選擇機率第二高的字元，仍可能產生有意義的文字。因此，更好的做法是 <strong>從網絡輸出所給出的機率分佈中抽樣選取</strong> 字元。我們亦可使用一個參數 <strong>溫度</strong>, ，以攤平機率分佈來增加隨機性，或令分佈更陡峭，讓結果更傾向於選取機率最高的字元。

請在上方連結的筆記本中，探索如何實作這種軟性文字生成。

## 結論

雖然文字生成本身可能已相當有用，但更大的效益在於能夠使用 RNN，根據某個初始特徵向量生成文字。例如，文字生成可用於機器翻譯中的一部分 (序列到序列；在此情況下，狀態向量來自 <em>編碼器</em> 會用來生成或 <em>解碼</em> 已翻譯的訊息)，或用於生成圖像的文字描述 (；在這種情況下，特徵向量會來自 CNN 特徵提取器).

## 🚀 挑戰

在 Microsoft Learn 上學習這個主題的課程

* 使用 [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## 複習與自學

以下是一些可擴展你知識的文章

* 使用 Markov Chain、LSTM 和 GPT-2 進行文字生成的不同方法： [網誌文章](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* 中的文字生成範例 [Keras 文件](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [作業](lab/README.md)

我們已了解如何逐字元生成文字。在實驗課中，你將探索詞語級別的文字生成。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->