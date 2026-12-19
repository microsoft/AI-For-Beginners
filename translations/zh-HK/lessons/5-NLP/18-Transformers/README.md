# 注意力機制與 Transformer

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/35)

自然語言處理領域其中一個最重要的問題是 <strong>機器翻譯</strong>, 這是一項重要任務，也是 Google Translate 等工具的基礎。在本節中，我們會聚焦於機器翻譯，或更廣泛而言，任何 <em>序列到序列</em> 任務 (亦稱為 <strong>句子轉換</strong>).

使用 RNN 時，序列到序列會以兩個循環神經網絡實現，其中一個網絡是 <strong>編碼器</strong>, 會將輸入序列壓縮成隱藏狀態，而另一個網絡則是 <strong>解碼器</strong>, 會將這個隱藏狀態展開成翻譯結果。這種方法有幾個問題：

* 編碼器網絡的最終狀態難以記住句子的開頭，因此模型處理長句子的效果欠佳
* 序列中的所有詞語對結果的影響都相同。然而，實際上，輸入序列中的某些詞語往往比其他詞語對序列輸出有更大的影響。

<strong>注意力機制</strong> 提供一種方法，讓我們為每個輸入向量對 RNN 每項輸出預測的上下文影響賦予不同權重。其實現方式是在輸入 RNN 與輸出 RNN 的中間狀態之間建立捷徑。這樣一來，產生輸出符號 y<sub>t</sub>時，我們會考慮所有輸入隱藏狀態 h<sub>i</sub>，並為它們配置不同的權重係數 &alpha;<sub>t,i</sub>.

![展示編碼器/解碼器模型及加法注意力層的圖片](../../../../../translated_images/zh-HK/encoder-decoder-attention.7a726296894fb567.webp)

> 採用加法注意力機制的編碼器－解碼器模型，見 [Bahdanau 等人，2015 年](https://arxiv.org/pdf/1409.0473.pdf)，引自 [這篇網誌文章](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

注意力矩陣 {&alpha;<sub>i,j</sub>} 表示某些輸入詞語在產生輸出序列中的指定詞語時所起的作用程度。以下是一個這類矩陣的例子：

![展示 RNNsearch-50 找到的範例對齊的圖片，引自 Bahdanau - arviz.org](../../../../../translated_images/zh-HK/bahdanau-fig3.09ba2d37f202a6af.webp)

> 圖片引自 [Bahdanau 等人，2015 年](https://arxiv.org/pdf/1409.0473.pdf) (圖 3)

注意力機制是 NLP 目前或接近目前最先進技術的重要基礎。然而，加入注意力機制會大幅增加模型參數的數量，令 RNN 面臨擴展性問題。RNN 擴展的一個主要限制是，模型的循環特性令訓練難以進行批次處理及平行化。在 RNN 中，序列的每個元素都必須按次序處理，因此難以輕易平行化。

![編碼器讀取中文字，解碼器則輸出英文短句「Knowledge is power」。](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> 圖片引自 [Google 的網誌](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

注意力機制的普及，加上這項限制，促成了我們今天熟知並使用的 Transformer 模型，從 BERT (2018) 到 GPT 系列大型語言模型。

## Transformer 模型

Transformer 背後的主要理念之一，是避免 RNN 的序列特性，並建立可在訓練時平行化的模型。這透過實現以下兩個理念達成：

* 位置編碼
* 使用自注意力機制捕捉模式，而非使用 RNN (或 CNN) (因此，介紹 Transformer 的論文名為 *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### 位置編碼/嵌入

位置編碼的概念如下。 
1. 使用 RNN 時，詞元的相對位置會以步數表示，因此毋須明確表示。 
2. 然而，改用注意力機制後，我們便需要知道詞元在序列中的相對位置。 
3. 要取得位置編碼，我們會在詞元序列中加入一個代表各詞元在序列中位置的序列 (即一串數字 0、1、2……；下圖由 1 開始計數，效果相同).
4. 接着，我們會將詞元位置與詞元嵌入向量混合。要將位置 (整數) 轉換成向量，我們可以採用不同方法：

* 可訓練嵌入，與詞元嵌入類似。這就是我們在此採用的方法。我們會在詞元及其位置上套用嵌入層，產生維度相同的嵌入向量，然後將它們相加。
* 固定位置編碼函數，源自原論文提出的方法。

<img src="../../../../../translated_images/zh-HK/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> 圖片由作者提供

位置嵌入的結果會同時嵌入原始詞元及其在序列中的位置。

### 多頭自注意力

接下來，我們需要捕捉序列中的一些模式。為此，Transformer 會使用 <strong>自注意力</strong> 機制，本質上就是對同一個序列同時套用注意力機制作為輸入及輸出。套用自注意力後，我們便可以考慮句子中的 <strong>上下文</strong> ，並了解哪些詞語彼此相關。例如，它能讓我們找出代詞所指的詞語，例如 <em>它</em>, 亦能將上下文納入考慮：

![在「The animal didn't cross the street because it was too tired」（動物沒有過馬路，因為牠太累了）中，「it」的注意力最集中於「animal」。如果將「tired」改成「wide」，注意力便會最集中於「street」。](../../../../../translated_images/zh-HK/CoreferenceResolution.861924d6d384a7d6.webp)

> 圖片來自 [Google 網誌](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

在 Transformer 中，我們會使用 <strong>多頭注意力</strong> 讓網絡能夠捕捉多種不同類型的依賴關係，例如長期與短期詞語關係、共指關係與其他關係等。

[TensorFlow Notebook](TransformersTF.ipynb) 包含更多有關 Transformer 層實作的詳情。

### 編碼器－解碼器注意力

在 Transformer 中，注意力機制有兩個用途：

* 使用自注意力捕捉輸入文本中的模式
* 執行序列翻譯——即編碼器與解碼器之間的注意力層。

編碼器－解碼器注意力與本節開首所述 RNN 使用的注意力機制非常相似。這段動畫圖解說明了編碼器－解碼器注意力的作用。

![展示 Transformer 模型如何進行評估的 GIF 動畫。](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

由於每個輸入位置都會獨立對應至每個輸出位置，Transformer 比 RNN 更能平行化，因此可構建規模更大、表達能力更強的語言模型。每個注意力頭都可用來學習詞語之間的不同關係，從而改善下游自然語言處理任務的表現。

## BERT

**BERT** (來自 Transformer 的雙向編碼器表示) 是一個非常大型的多層 Transformer 網絡，具有 12 層，適用於 *BERT-base*, 以及 24 層，適用於 *BERT-large*. 模型首先會以大型文本資料庫進行預訓練 (維基百科 + 書籍) 採用無監督訓練 (預測句子中被遮蓋的詞語)。在預訓練期間，模型會吸收大量語言理解能力，之後可透過微調，將這些能力應用於其他資料集。這個過程稱為 <strong>遷移學習</strong>.

![BERT 會接收含有一個被遮蓋詞語的句子，並根據被遮蓋位置的輸出預測該詞語。](../../../../../translated_images/zh-HK/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> 圖片 [來源](http://jalammar.github.io/illustrated-bert/)

## ✍️ 練習：Transformer

請在以下 Notebook 繼續學習：

* [PyTorch 中的 Transformer](TransformersPyTorch.ipynb)
* [TensorFlow 中的 Transformer](TransformersTF.ipynb)

## 總結

本課介紹了 Transformer 和注意力機制，兩者都是 NLP 工具箱中的重要工具。Transformer 架構有很多變體，包括 BERT、DistilBERT、BigBird、GPT 等，並且可以進行微調。 [HuggingFace 套件](https://github.com/huggingface/) 提供用於訓練許多這類架構的程式碼庫，並支援 PyTorch。Transformers v5 不再支援 TensorFlow，因此 [TensorFlow Notebook](TransformersTF.ipynb) 會使用 Keras 實作 Transformer 區塊，而不會使用 Hugging Face 模型。

## 🚀 挑戰

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## 複習及自學

* [網誌文章](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/)，講解經典的 [Attention is all you need](https://arxiv.org/abs/1706.03762) 這篇 Transformer 論文。
* [一系列網誌文章](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) 詳細講解 Transformer 架構。

## [作業](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->