# 嵌入

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/27)

訓練以 BoW 或 TF/IDF 為基礎的分類器時，我們會處理長度為 `vocab_size`的高維詞袋向量，而且會明確地將低維的位置表示向量轉換為稀疏的 one-hot 表示。不過，這種 one-hot 表示並不符合記憶體效益。此外，每個詞都會被視為彼此獨立，也就是說，one-hot 編碼向量無法表達詞語之間的語意相似性。

「 <strong>嵌入</strong> 」的概念是以較低維度的密集向量表示詞語，並以某種方式反映詞語的語意。我們稍後會討論如何建立有意義的詞嵌入；現在先將嵌入視為降低詞向量維度的一種方法。

因此，嵌入層會以一個詞作為輸入，並產生指定 `embedding_size`的輸出向量。從某種意義上說，它與 `Linear` 層非常相似，但它不會接收 one-hot 編碼向量，而是能以詞語編號作為輸入，讓我們不必建立大型的 one-hot 編碼向量。

在分類器網路中將嵌入層作為第一層，就能將詞袋模型轉換為 <strong>嵌入袋</strong> 模型：我們會先將文字中的每個詞轉換為對應的嵌入向量，再對所有嵌入向量計算某種彙總函數，例如 `sum`, `average` 或 `max`.  

![展示以嵌入分類器處理五個序列詞語的圖片。](../../../../../translated_images/zh-TW/embedding-classifier-example.b77f021a7ee67eee.webp)

> 圖片由作者提供

## ✍️ 練習：嵌入

請透過下列筆記本繼續學習：
* [使用 PyTorch 的嵌入](EmbeddingsPyTorch.ipynb)
* [TensorFlow 嵌入](EmbeddingsTF.ipynb)

## 語意嵌入：Word2Vec

然而，嵌入層雖然學會將詞語映射為向量表示，這種表示卻不一定具有豐富的語意。如果能學得一種向量表示，使相似詞或同義詞在某種向量距離上彼此接近，那就更理想了 (例如歐幾里得距離).

若要做到這一點，我們需要以特定方式，使用大量文字資料預先訓練嵌入模型。訓練語意嵌入的一種方法稱為 [Word2Vec](https://en.wikipedia.org/wiki/Word2vec)。它以兩種主要架構來產生詞語的分散式表示：

 - <strong>連續詞袋</strong> (CBoW) ——在這種架構中，我們訓練模型，根據周圍的上下文預測一個詞。給定 n-gram $(W_{-2}、W_{-1},W_0,W_1,W_2)$，模型的目標是預測 $W_0$ 取自 $(W_{-2}、W_{-1},W_1,W_2)$.
 - **Skip-gram** 則反轉了 CBoW 的任務：它使用目前的詞來預測周圍上下文中的詞。

CBoW 的速度較快，而 skip-gram 的速度較慢，但在表示低頻詞方面表現較佳。

![展示 CBoW 和 Skip-Gram 演算法如何將詞語轉換為向量的圖片。](../../../../../translated_images/zh-TW/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> 圖片取自 [這篇論文](https://arxiv.org/pdf/1301.3781.pdf)

Word2Vec 預訓練嵌入 (以及 GloVe 等其他類似模型) 也可以取代神經網路中的嵌入層。不過，我們需要處理詞彙表，因為用來預先訓練 Word2Vec/GloVe 的詞彙表可能與文字語料庫中的詞彙表不同。請參閱上方的筆記本，了解如何解決這個問題。

## 脈絡化嵌入

Word2Vec 等傳統預訓練嵌入表示的一項主要限制，是無法消解詞義。預訓練嵌入雖然能捕捉詞語在脈絡中的部分意義，但一個詞可能具有的所有意義都會編碼在同一個嵌入向量中。這可能會對下游模型造成問題，因為許多詞語（例如「play」）會依使用脈絡而有不同意義。

例如，以下兩個不同句子中的「play」一詞，意義就相當不同：

- 我去看了一齣 <strong>戲</strong> ，地點在劇院。
- John 想要和朋友一起 <strong>玩</strong> 。

上述預訓練嵌入會以相同的嵌入向量表示「play」一詞的這兩種意義。若要克服這項限制，我們需要根據 <strong>語言模型</strong>, 建立嵌入；這種模型會以大量文字語料進行訓練，並且 <em>知道</em> 詞語如何在不同脈絡中組合。本教學不會深入討論脈絡化嵌入，但在本課程稍後談到語言模型時，我們會再回來介紹。

## 結論

在本課程中，你學會了如何在 TensorFlow 和 Pytorch 中建立及使用嵌入層，讓詞語的語意得以更充分地呈現。

## 🚀 挑戰

Word2Vec 曾應用於一些有趣的情境，包括創作歌詞和詩歌。請參閱 [這篇文章](https://www.politetype.com/blog/word2vec-color-poems) ，了解作者如何運用 Word2Vec 創作詩歌。也請觀看 [Dan Shiffmann 的這部影片](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) ，進一步了解這項技術的另一種說明。接著試著將這些技術應用到自己的文字語料庫，也許可以使用來自 Kaggle 的資料。

## 選修延伸：在自己的電腦上比較嵌入

如果你想將現代嵌入模型與一般詞袋模型並列比較，可以試試選修的 [使用本機模型比較嵌入](../../X-Extras/X4-Embeddings/README.md) 實驗。它會在你的電腦上使用 Foundry Local 執行小型模型，不需要帳戶或金鑰；只有在你同意時才會下載約 495 MB 的資料。課程中的其他內容都不會依賴它。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## 複習與自學

請閱讀這篇關於 Word2Vec 的論文： [向量空間中詞語表示的有效估計](https://arxiv.org/pdf/1301.3781.pdf)

## [作業：筆記本](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->