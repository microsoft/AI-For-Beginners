# 注意力機制與 Transformer

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/35)

NLP 領域中最重要的問題之一是 <strong>機器翻譯</strong>, 這是 Google 翻譯等工具的基礎任務。在本節中，我們將聚焦於機器翻譯，或更廣泛地說，任何 <em>序列到序列</em> 任務 (也稱為 <strong>句子轉換</strong>).

使用 RNN 時，序列到序列是由兩個循環網路實作，其中一個網路是 <strong>編碼器</strong>, 會將輸入序列壓縮成一個隱藏狀態，另一個網路則是 <strong>解碼器</strong>, 會將此隱藏狀態展開為翻譯結果。這種做法有幾個問題：

* 編碼器網路的最終狀態難以記住句子的開頭，因此模型處理長句子的品質不佳
* 序列中的所有詞彙對結果的影響都相同。然而，實際上，輸入序列中的特定詞彙往往比其他詞彙更能影響序列輸出。

<strong>注意力機制</strong> 提供一種方法，讓我們能為每個輸入向量對 RNN 每個輸出預測的上下文影響加權。實作方式是在輸入 RNN 和輸出 RNN 的中間狀態之間建立捷徑。如此一來，產生輸出符號 y<sub>t</sub>時，我們會將所有輸入隱藏狀態 h<sub>i</sub>納入考量，並為它們設定不同的權重係數 &alpha;<sub>t,i</sub>.

![顯示編碼器/解碼器模型及加法注意力層的圖片](../../../../../translated_images/zh-TW/encoder-decoder-attention.7a726296894fb567.webp)

> 採用加法注意力機制的編碼器－解碼器模型，出自 [Bahdanau 等人，2015 年](https://arxiv.org/pdf/1409.0473.pdf)，引自 [這篇部落格文章](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

注意力矩陣 {&alpha;<sub>i,j</sub>} 代表特定輸入詞彙在產生輸出序列中某個詞彙時所發揮的影響程度。以下是這類矩陣的一個範例：

![顯示 RNNsearch-50 找到的範例對齊方式，取自 Bahdanau - arviz.org 的圖片](../../../../../translated_images/zh-TW/bahdanau-fig3.09ba2d37f202a6af.webp)

> 圖表出自 [Bahdanau 等人，2015 年](https://arxiv.org/pdf/1409.0473.pdf) (圖 3)

注意力機制是 NLP 目前或接近目前最先進成果的重要基礎。然而，加入注意力機制會大幅增加模型參數量，導致 RNN 面臨擴展性問題。RNN 擴展的一項主要限制在於，模型的循環特性使訓練難以批次處理及平行化。在 RNN 中，序列的每個元素都必須依序處理，因此不容易平行化。

![編碼器讀取中文字元，解碼器則產生英文詞組「Knowledge is power」。](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> 圖表出自 [Google 部落格](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

注意力機制的採用，加上這項限制，促成了我們今日所知並使用的 Transformer 模型，從 BERT (2018) 到 GPT 系列大型語言模型。

## Transformer 模型

Transformer 背後的主要概念之一，是避開 RNN 的序列特性，建立能在訓練期間平行化的模型。這是透過實作以下兩項概念達成的：

* 位置編碼
* 使用自注意力機制擷取模式，而非使用 RNN (或 CNN) (因此，介紹 Transformer 的論文名為 *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### 位置編碼/嵌入

位置編碼的概念如下。 
1. 使用 RNN 時，詞元的相對位置由步數表示，因此不需要明確表示。 
2. 然而，改用注意力機制後，我們就需要知道詞元在序列中的相對位置。 
3. 若要取得位置編碼，我們會在詞元序列中加入一個代表詞元在序列中位置的序列 (也就是一串數字 0、1、2、……；下圖從 1 開始計數，效果相同).
4. 接著，我們將詞元位置與詞元嵌入向量混合。若要將位置 (整數) 轉換成向量，可以採用不同的方法：

* 可訓練嵌入，做法類似詞元嵌入。本文採用這種方法。我們在詞元和其位置上套用嵌入層，產生維度相同的嵌入向量，再將它們相加。
* 固定的位置編碼函數，如原始論文所提出。

<img src="../../../../../translated_images/zh-TW/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> 圖片由作者提供

透過位置嵌入，我們得到的結果會同時嵌入原始詞元及其在序列中的位置。

### 多頭自注意力

接下來，我們需要擷取序列中的一些模式。為此，Transformer 使用 <strong>自注意力</strong> 機制，本質上就是將注意力套用在相同的輸入與輸出序列上。套用自注意力可讓我們納入 <strong>上下文</strong> 的考量，並找出句子中彼此相關的詞彙。例如，它能讓我們看出哪些詞彙是共指關係所指涉的對象，例如 <em>它</em>, 也能將上下文納入考量：

![在「The animal didn't cross the street because it was too tired」中，對「it」的注意力最集中在「animal」上。將「tired」改為「wide」後，注意力最集中在「street」上。](../../../../../translated_images/zh-TW/CoreferenceResolution.861924d6d384a7d6.webp)

> 圖片取自 [Google 部落格](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

在 Transformer 中，我們使用 <strong>多頭注意力</strong> 讓網路能夠擷取多種不同類型的依存關係，例如長期與短期詞彙關係、共指關係與其他關係等。

[TensorFlow Notebook](TransformersTF.ipynb) 包含 Transformer 層實作的更多詳細資訊。

### 編碼器－解碼器注意力

在 Transformer 中，注意力機制用於兩個地方：

* 使用自注意力擷取輸入文字中的模式
* 進行序列翻譯——也就是編碼器與解碼器之間的注意力層。

編碼器－解碼器注意力與本節開頭所述的 RNN 注意力機制非常相似。這張動畫圖解說明了編碼器－解碼器注意力的作用。

![動畫 GIF，展示 Transformer 模型如何進行評估。](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

由於每個輸入位置都會獨立對應到每個輸出位置，Transformer 比 RNN 更能平行化，因此能建立規模更大、表現力更強的語言模型。每個注意力頭都能用來學習詞彙間不同的關係，進而改善下游自然語言處理任務。

## BERT

**BERT** (Transformer 雙向編碼器表示) 是一個非常大型的多層 Transformer 網路，包含 12 層，適用於 *BERT-base*, 以及 24 層，適用於 *BERT-large*. 模型首先會使用大型文字資料集進行預訓練 (維基百科 + 書籍) 採用非監督式訓練 (預測句子中遭遮蔽的詞彙)。在預訓練期間，模型會吸收大量語言理解能力，之後可透過微調，運用於其他資料集。這個過程稱為 <strong>遷移學習</strong>.

![BERT 接收一個含有遮蔽詞彙的句子，並根據遮蔽位置的輸出預測該詞彙。](../../../../../translated_images/zh-TW/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> 圖片 [來源](http://jalammar.github.io/illustrated-bert/)

## ✍️ 練習：Transformer

請透過以下 Notebook 繼續學習：

* [PyTorch 中的 Transformer](TransformersPyTorch.ipynb)
* [TensorFlow 中的 Transformer](TransformersTF.ipynb)

## 結論

本課程介紹了 Transformer 與注意力機制，這些都是 NLP 工具箱中的重要工具。Transformer 架構有許多變體，包括 BERT、DistilBERT、BigBird、GPT 等，皆可進行微調。 [HuggingFace 套件](https://github.com/huggingface/) 提供用於以 PyTorch 訓練許多此類架構的資源庫。Transformers v5 不再支援 TensorFlow，因此 [TensorFlow Notebook](TransformersTF.ipynb) 使用 Keras 實作 Transformer 區塊，並未使用 Hugging Face 模型。

## 🚀 挑戰

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## 複習與自學

* [部落格文章](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/)，介紹經典的 [Attention is all you need](https://arxiv.org/abs/1706.03762) Transformer 論文。
* [一系列部落格文章](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) 詳細介紹 Transformer 架構。

## [作業](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->