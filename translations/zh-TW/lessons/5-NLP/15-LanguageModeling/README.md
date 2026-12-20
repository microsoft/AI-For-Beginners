# 語言模型

語意嵌入（例如 Word2Vec 和 GloVe）事實上是邁向 <strong>語言模型</strong> ——建立某種能夠 <em>理解</em> (或 <em>表徵</em>) 語言本質的模型。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/29)

語言模型背後的主要概念，是以非監督式方式在未標記資料集上訓練模型。這很重要，因為我們有大量可用的未標記文字，而標記文字的數量則始終受限於我們能投入標記工作的心力。通常，我們可以建立能夠 <strong>預測缺失詞語</strong> 的語言模型，因為只要遮蔽文字中的隨機詞語，再將它當作訓練樣本就很容易。

## 訓練嵌入

在先前的範例中，我們使用了預訓練的語意嵌入，不過看看這些嵌入如何訓練出來也很有意思。可以採用幾種不同的做法：

* **N 元語言模型** ，透過查看前面 N 個詞元來預測一個詞元 (N 元語言模型)
* <strong>連續詞袋</strong> (CBoW)，預測中間的詞元 $W_0$ 在詞元序列中 $W_{-N}$, ..., $W_N$.
* **Skip-gram**, ，預測一組相鄰詞元 {$W_{-N},\⋯、W_{-1}, W_1,\⋯、 W_N$} 由中間的詞元 $W_0$.

![取自一篇介紹如何將詞語轉換為向量的論文中的圖片](../../../../../translated_images/zh-TW/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> 圖片來源： [這篇論文](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ 範例筆記本：訓練 CBoW 模型

請透過以下筆記本繼續學習：

* [使用 TensorFlow 訓練 CBoW Word2Vec](CBoW-TF.ipynb)
* [使用 PyTorch 訓練 CBoW Word2Vec](CBoW-PyTorch.ipynb)

## 使用 Gensim 訓練 Word2Vec 和 FastText

自行撰寫訓練迴圈後，試試使用能替你處理迴圈的函式庫。 [使用 Gensim 訓練 Word2Vec 和 FastText](Embeddings-Gensim.ipynb)此筆記本最初由 @pravin-python 貢獻，使用 AG News 訓練 CBoW、skip-gram 和 FastText 嵌入。筆記本會探索相似詞、視覺化向量、儲存並重新載入向量，並在新聞分類器中比較凍結與微調後的嵌入。

請使用 Python 3.11 或 3.12 搭配 Gensim 4.4.0。在獨立環境中安裝此筆記本的 [相依套件](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) ；此檔案會讓 NumPy 1.26.4 和 SciPy 1.17.1 保持相容。在 Linux Docker 中使用預設資料和訓練設定，並限制為四個 CPU 時，完整執行的時間在 2026-12-12 使用 Python 3.11.18 時為 143 秒，使用 Python 3.12.16 時為 151 秒。這些是實測時間，不是時間限制；其他機器可能需要更久。筆記本會說明如何處理不含任何已知詞語的文章。

## 結論

在前一課中，我們看到詞嵌入的效果就像魔法一樣! 現在我們知道，訓練詞嵌入並不是很複雜的工作；必要時，我們應該能夠針對特定領域的文字訓練自己的詞嵌入。 

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## 複習與自學

* [PyTorch 官方語言模型教學](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [TensorFlow 官方 Word2Vec 模型訓練教學](https://www.TensorFlow.org/tutorials/text/word2vec).
* 請參閱 [Gensim Word2Vec 文件](https://radimrehurek.com/gensim/models/word2vec.html) 以瞭解函式庫的訓練參數。

## 🚀 [作業：訓練 Skip-Gram 模型](lab/README.md)

在實驗課中，我們會請你修改本課的程式碼，改為訓練 skip-gram 模型，而不是 CBoW。 [閱讀詳細內容](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->