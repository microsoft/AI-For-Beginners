# 嵌入

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/27)

當我們訓練以 BoW 或 TF/IDF 為基礎的分類器時，處理的是高維度的詞袋向量，其長度為 `vocab_size`，而且我們會明確地將低維度的位置表示向量轉換為稀疏的單熱表示。不過，這種單熱表示並不節省記憶體。此外，每個詞都被視為彼此獨立，即單熱編碼向量無法表達詞語之間的語意相似性。

嵌入的概念 <strong>嵌入</strong> 是以維度較低的稠密向量表示詞語，這些向量在某種程度上反映詞語的語意。我們稍後會討論如何建立有意義的詞嵌入；但現在，先將嵌入視為降低詞向量維度的一種方法。

因此，嵌入層會以一個詞作為輸入，並產生指定 `embedding_size`。某程度上，它與 `Linear` 層非常相似，但它接收的不是單熱編碼向量，而是詞語編號，因此我們無須建立大型的單熱編碼向量。

在分類器網絡中將嵌入層用作第一層，就可以由詞袋模型轉為 <strong>嵌入袋</strong> 模型：我們先將文本中的每個詞轉換為相應的嵌入，然後對所有這些嵌入計算某種彙總函數，例如 `sum`, `average` 或 `max`.  

![展示以五個序列詞語進行分類的嵌入模型示意圖。](../../../../../translated_images/zh-MO/embedding-classifier-example.b77f021a7ee67eee.webp)

> 圖片由作者提供

## ✍️ 練習：嵌入

請在以下筆記本中繼續學習：
* [使用 PyTorch 進行嵌入](EmbeddingsPyTorch.ipynb)
* [TensorFlow 嵌入](EmbeddingsTF.ipynb)

## 語意嵌入：Word2Vec

嵌入層學會將詞語映射至向量表示，但這種表示未必具有豐富的語意。如果能學到一種向量表示，令相似詞語或同義詞在某種向量距離（ (例如歐幾里得距離).

）上彼此接近，那就理想了。要做到這一點，我們需要以特定方式，使用大量文本預先訓練嵌入模型。訓練語意嵌入的方法之一稱為 [Word2Vec](https://en.wikipedia.org/wiki/Word2vec)。它以兩種主要架構來產生詞語的分佈式表示：

 - <strong>連續詞袋</strong> (CBoW) ——在這種架構中，我們訓練模型根據周圍的上下文來預測一個詞。給定 n 元組 $(W_{-2},W_{-1},W_0,W_1,W_2)$，模型的目標是預測 $W_0$ 由 $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** 則將 CBoW 任務反轉：它以目前的詞語來預測周圍上下文中的詞語。

CBoW 的速度較快，而 Skip-gram 的速度較慢，但在表示低頻詞方面表現更好。

![展示 CBoW 和 Skip-Gram 兩種將詞語轉換為向量的演算法示意圖。](../../../../../translated_images/zh-MO/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> 圖片取自 [這篇論文](https://arxiv.org/pdf/1301.3781.pdf)

預先訓練的 Word2Vec 嵌入 (以及 GloVe 等其他類似模型) 亦可用來取代神經網絡中的嵌入層。不過，我們需要處理詞彙表，因為用於預先訓練 Word2Vec/和 GloVe 的詞彙表，很可能與我們文本語料庫中的詞彙表不同。請參閱上方的筆記本，了解如何解決這個問題。

## 上下文嵌入

Word2Vec 等傳統預先訓練嵌入表示的一個主要限制，是無法消解詞義歧義。預先訓練的嵌入雖然能捕捉詞語在上下文中的部分含義，但一個詞可能具有的所有含義都會編碼在同一個嵌入中。這可能會令下游模型出現問題，因為許多詞語（例如「play」）會因應使用時的上下文而有不同含義。

例如，以下兩個不同句子中的「play」一詞，含義便大不相同：

- 我去看了一場 <strong>戲</strong> ，地點在劇院。
- John 想和朋友一起 <strong>玩</strong> 。

上述預先訓練的嵌入，會以同一個嵌入表示「play」一詞的這兩種含義。要克服這個限制，我們需要根據 <strong>語言模型</strong>, 建立嵌入；這種模型以大量文本語料庫訓練，並且 <em>懂得</em> 如何在不同上下文中組合詞語。本教學不會探討上下文嵌入，但稍後在課程討論語言模型時，我們會再談到這個主題。

## 總結

本課中，你學會了如何在 TensorFlow 和 Pytorch 中建立及使用嵌入層，以更好地反映詞語的語意。

## 🚀 挑戰

Word2Vec 曾用於一些有趣的應用，包括創作歌詞和詩歌。請閱讀 [這篇文章](https://www.politetype.com/blog/word2vec-color-poems) ，了解作者如何使用 Word2Vec 創作詩歌。也請觀看 [Dan Shiffmann 的這段影片](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) ，了解對這項技術的另一種解說。然後嘗試將這些技巧應用於自己的文本語料庫，例如從 Kaggle 取得的語料庫。

## 選修延伸：在自己的電腦上比較嵌入

如果你想將現代嵌入模型與普通詞袋模型並列比較，可以試試這個選修 [使用本機模型比較嵌入](../../X-Extras/X4-Embeddings/README.md) 實驗。它會在你的電腦上使用 Foundry Local 執行一個小型模型，無須帳戶或金鑰，而且只有在你同意後才會下載約 495 MB 的資料。課程中的其他內容都不依賴它。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## 複習及自主學習

閱讀這篇關於 Word2Vec 的論文： [向量空間中詞語表示的高效估算](https://arxiv.org/pdf/1301.3781.pdf)

## [作業：筆記本](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->