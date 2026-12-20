# 訓練 Skip-Gram 模型

來自 [AI 初學者課程](https://github.com/microsoft/ai-for-beginners).

## 任務

在這個實驗中，你將挑戰自己，使用 Skip-Gram 技術訓練 Word2Vec 模型，並訓練一個具有嵌入層的網路，以預測 $N$- 個詞元寬的 Skip-Gram 視窗中的相鄰詞。你可以使用 [本課程中的程式碼](../CBoW-TF.ipynb)，並稍作修改。

## 資料集

你可以使用任何書籍。你可以在以下網站找到許多免費文本： [古騰堡計畫](https://www.gutenberg.org/)，例如，這裡有一個 [《愛麗絲夢遊仙境》](https://www.gutenberg.org/files/11/11-0.txt)) ，作者是 Lewis Carroll。或者，你也可以使用莎士比亞的戲劇，並透過以下程式碼取得：

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## 探索!

如果你有時間，也想深入了解這個主題，可以試著探索以下幾件事：

* 嵌入維度大小會如何影響結果？
* 不同的文字風格會如何影響結果？
* 挑選幾種差異很大的詞及其同義詞，取得它們的向量表示，套用 PCA 將維度降至 2，並將它們繪製在 2D 空間中。你看出任何模式嗎？

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->