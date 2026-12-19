# 嵌入

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/27)

訓練以 BoW 或 TF/IDF 為基礎的分類器時，我們會處理長度為 `vocab_size`的高維詞袋向量，而且會明確地將低維位置表示向量轉換為稀疏的一位有效表示。不過，這種一位有效表示並不節省記憶體。此外，每個詞都會被獨立處理，即一位有效編碼向量不會表達詞語之間的語義相似性。

所謂的 <strong>嵌入</strong> 是以較低維度的稠密向量表示詞語，這些向量在某程度上反映詞語的語義。稍後我們會討論如何建立有意義的詞嵌入；但目前只需將嵌入視為降低詞向量維度的方法。

因此，嵌入層會以詞語作為輸入，並產生指定 `embedding_size`。 `Linear` 層，但它不再接收一位有效編碼向量，而是可以接收詞語編號作為輸入，讓我們無須建立大型的一位有效編碼向量。

在分類器網絡中將嵌入層用作第一層，就可以由詞袋模型轉為 <strong>嵌入袋</strong> 模型：我們會先將文本中的每個詞轉換為相應的嵌入，然後對所有嵌入計算某種匯總函數，例如 `sum`, `average` 或 `max`.  

![顯示以五個序列詞語建立嵌入分類器的圖片。](../../../../../translated_images/zh-HK/embedding-classifier-example.b77f021a7ee67eee.webp)

> 圖片由作者提供

## ✍️ 練習：嵌入

透過以下筆記本繼續學習：
* [使用 PyTorch 的嵌入](EmbeddingsPyTorch.ipynb)
* [TensorFlow 嵌入](EmbeddingsTF.ipynb)

## 語義嵌入：Word2Vec

嵌入層學會了將詞語映射為向量表示，但這種表示未必具有多少語義含義。如果能學習一種向量表示，令相似詞語或同義詞在某種向量距離（例如歐幾里得距離）上彼此接近，就更理想了 (例如歐幾里得距離).

要做到這一點，我們需要以特定方式，使用大量文本預先訓練嵌入模型。訓練語義嵌入的方法之一稱為 [Word2Vec](https://en.wikipedia.org/wiki/Word2vec)。它以兩種主要架構來產生詞語的分佈式表示：

 - <strong>連續詞袋</strong> (CBoW) — 在這種架構中，我們訓練模型根據周圍上下文預測一個詞。給定 n 元組 $(W_{-2},W_{-1},W_0,W_1,W_2)$，模型的目標是預測 $W_0$ 根據 $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** 會反轉 CBoW 的任務：它使用當前詞語來預測周圍上下文中的詞語。

CBoW 速度較快，而 skip-gram 速度較慢，但在表示低頻詞語方面表現較佳。

![顯示 CBoW 和 Skip-Gram 如何將詞語轉換為向量的圖片。](../../../../../translated_images/zh-HK/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> 圖片取自 [這篇論文](https://arxiv.org/pdf/1301.3781.pdf)

Word2Vec 預訓練嵌入 (以及其他類似模型，例如 GloVe) 也可以用來取代神經網絡中的嵌入層。不過，我們需要處理詞彙表，因為用來預先訓練 Word2Vec/GloVe 的詞彙表，很可能與文本語料庫中的詞彙表不同。請參閱上面的筆記本，了解如何解決這個問題。

## 上下文嵌入

傳統預訓練嵌入表示（例如 Word2Vec）的一個主要限制，是無法消解詞義。預訓練嵌入雖然可以捕捉詞語在上下文中的部分含義，但同一個詞的所有可能含義都會編碼在同一個嵌入中。這可能會為下游模型帶來問題，因為許多詞語（例如「play」）會因應使用時的上下文而有不同含義。

例如，「play」在以下兩個不同句子中的意思就截然不同：

- 我去看了一齣 <strong>戲</strong> 。
- John 想要 <strong>玩</strong> ，和朋友一起玩。

上述預訓練嵌入會以同一個嵌入表示「play」這個詞的兩種含義。要克服這項限制，我們需要根據 <strong>語言模型</strong>, 來建立嵌入；這種模型以大量文本語料庫訓練，並且 <em>知道</em> 詞語如何在不同上下文中組合。討論上下文嵌入超出了本教學的範圍，但稍後在課程中談到語言模型時，我們會再探討這個主題。

## 總結

在本課中，你學會了如何在 TensorFlow 和 Pytorch 中建立及使用嵌入層，讓詞語的語義含義得到更好的呈現。

## 🚀 挑戰

Word2Vec 曾用於一些有趣的應用，包括創作歌詞和詩歌。不妨看看 [這篇文章](https://www.politetype.com/blog/word2vec-color-poems) 當中介紹作者如何使用 Word2Vec 生成詩歌。也請觀看 [Dan Shiffmann 的這段影片](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) 了解這項技術的另一種解說。然後嘗試將這些技術應用於自己的文本語料庫，例如從 Kaggle 取得的語料庫。

## 可選額外內容：在自己的電腦上比較嵌入

如果你想將現代嵌入模型與純詞袋模型並排比較，可以試試這個可選的 [使用本機模型比較嵌入](../../X-Extras/X4-Embeddings/README.md) 實驗。它會在你的電腦上使用 Foundry Local 執行小型模型，無須帳戶或金鑰；只有在你同意後才會下載約 495 MB。課程其他部分都不會依賴這項內容。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## 複習與自學

閱讀這篇關於 Word2Vec 的論文： [向量空間中的詞語表示之高效估算](https://arxiv.org/pdf/1301.3781.pdf)

## [作業：筆記本](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->