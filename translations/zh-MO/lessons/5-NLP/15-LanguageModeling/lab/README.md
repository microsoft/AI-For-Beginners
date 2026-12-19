# 訓練 Skip-Gram 模型

來自 [AI 初學者課程](https://github.com/microsoft/ai-for-beginners).

## 任務

在這個實驗中，我們將挑戰你使用 Skip-Gram 技術訓練 Word2Vec 模型。訓練一個帶有嵌入層的網絡，以預測 $N$個詞元寬的 Skip-Gram 視窗中的相鄰詞語。你可以使用 [本課程中的程式碼](../CBoW-TF.ipynb)，並稍作修改。

## 資料集

你可以使用任何書籍。你可以在 [古騰堡計劃](https://www.gutenberg.org/)，例如，這裡有一個可直接前往 [《愛麗絲夢遊仙境》](https://www.gutenberg.org/files/11/11-0.txt)) 的連結，作者是路易斯·卡羅。或者，你也可以使用莎士比亞的戲劇，並透過以下程式碼取得：

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## 探索!

如果你有時間並想深入探討這個主題，試著探索以下幾點：

* 嵌入向量的大小會如何影響結果？
* 不同的文本風格會如何影響結果？
* 選取幾組差異很大的詞語及其同義詞，取得它們的向量表示，使用 PCA 將維度降至 2，並在二維空間中繪圖。你能看到任何模式嗎？

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->