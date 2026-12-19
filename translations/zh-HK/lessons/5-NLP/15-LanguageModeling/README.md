# 語言建模

語義嵌入（例如 Word2Vec 和 GloVe）其實是邁向 <strong>語言建模</strong> 的第一步——建立某種程度上能夠 <em>理解</em> (或 <em>表徵</em>) 語言本質的模型。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/29)

語言建模的核心概念，是以無監督方式在未標記資料集上訓練模型。這一點很重要，因為我們有大量未標記文字可供使用，但標記文字的數量始終受限於我們能投入標記工作的精力。大多數時候，我們可以建立能夠 <strong>預測缺失詞語</strong> 的語言模型，因為在文字中隨機遮住一個詞語，並將它用作訓練樣本，是很容易做到的。

## 訓練嵌入

在之前的例子中，我們使用了預訓練的語義嵌入，不過看看這些嵌入如何訓練出來也很有意思。可以採用以下幾種方法：

* **N-Gram** 語言建模：查看前面的 N 個 token，藉此預測一個 token (N-gram)
* **Continuous Bag-of-Words** (CBoW)，即預測中間的 token $W_0$ 在 token 序列中 $W_{-N}$, ..., $W_N$.
* **Skip-gram**, 其中我們會預測一組相鄰的 token {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} 由中間的 token $W_0$.

![改編自一篇探討如何將詞語轉換為向量的論文中的圖片](../../../../../translated_images/zh-HK/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> 圖片來源： [這篇論文](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ 範例筆記本：訓練 CBoW 模型

請透過以下筆記本繼續學習：

* [使用 TensorFlow 訓練 CBoW Word2Vec](CBoW-TF.ipynb)
* [使用 PyTorch 訓練 CBoW Word2Vec](CBoW-PyTorch.ipynb)

## 使用 Gensim 訓練 Word2Vec 和 FastText

自行編寫訓練迴圈後，試試使用能代勞處理迴圈的程式庫。 [使用 Gensim 訓練 Word2Vec 和 FastText](Embeddings-Gensim.ipynb)這個筆記本最初由 @pravin-python 貢獻，會在 AG News 上訓練 CBoW、skip-gram 和 FastText 嵌入。筆記本會探索相似詞語、將向量視覺化、儲存並重新載入向量，並在新聞分類器中比較凍結和微調後的嵌入。

請使用 Python 3.11 或 3.12，以及 Gensim 4.4.0。在獨立環境中安裝此筆記本的 [requirements](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) ；此檔案會讓 NumPy 1.26.4 和 SciPy 1.17.1 保持相容。在 Linux Docker 中以 CPU 完整執行時，2026-12-12 使用 Python 3.11.18 耗時 143 秒，使用 Python 3.12.16 耗時 151 秒；執行時限制為四個 CPU，並採用預設的資料和訓練設定。這些是實測時間，並非時間限制；在其他機器上可能需要更長時間。筆記本會說明如何處理不含任何已知詞語的文章。

## 總結

在上一課中，我們看到詞語嵌入的效果就像魔法一樣! 現在我們知道，訓練詞語嵌入並非非常複雜；如有需要，我們應該也能為特定領域的文字訓練自己的詞語嵌入。 

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## 複習及自學

* [PyTorch 官方語言建模教學](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [TensorFlow 官方 Word2Vec 模型訓練教學](https://www.TensorFlow.org/tutorials/text/word2vec).
* 請參閱 [Gensim Word2Vec 文件](https://radimrehurek.com/gensim/models/word2vec.html) 了解程式庫的訓練參數。

## 🚀 [作業：訓練 Skip-Gram 模型](lab/README.md)

在實驗課中，我們會邀請你修改本課的程式碼，改為訓練 skip-gram 模型，而非 CBoW。 [閱讀詳情](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->