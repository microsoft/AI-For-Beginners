# 訓練 Skip-Gram 模型

實驗作業，來自 [AI 初學者課程](https://github.com/microsoft/ai-for-beginners).

## 任務

在這個實驗中，我們邀請你使用 Skip-Gram 技術訓練 Word2Vec 模型。訓練一個帶有嵌入層的網絡，預測 $N$個 token 寬的 Skip-Gram 視窗中的相鄰詞語。你可以使用 [本課程的程式碼](../CBoW-TF.ipynb)，並稍作修改。

## 資料集

你可以使用任何書籍。你可以在以下網站找到大量免費文本： [古騰堡計劃](https://www.gutenberg.org/)，例如，以下是 [愛麗絲夢遊仙境](https://www.gutenberg.org/files/11/11-0.txt)) 路易斯·卡羅爾的作品。或者，你可以使用莎士比亞的戲劇，並透過以下程式碼取得：

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## 深入探索!

如果你有時間，而且想深入了解這個主題，可以嘗試探索以下幾項：

* 嵌入向量的大小會如何影響結果？
* 不同的文本風格會如何影響結果？
* 選取幾組差異很大的詞語及其同義詞，取得它們的向量表示，使用 PCA 將維度降至 2，並在二維空間中繪圖。你能看出任何規律嗎？

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->