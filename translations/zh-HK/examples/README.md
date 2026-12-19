# 適合初學者的 AI 範例

歡迎! 此目錄包含簡單、獨立的範例，幫助你開始學習 AI 和機器學習。每個範例都適合初學者，並附有詳細註解和逐步說明。

## 📚 範例概覽

| 範例 | 說明 | 難度 | 先備知識 |
|---------|-------------|------------|---------------|
| [Hello AI World](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | 你的第一個 AI 程式——簡單的模式識別 | ⭐ 初級 | Python 基礎 |
| [簡單神經網絡](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | 從零開始建立神經網絡 | ⭐⭐ 初級進階 | Python、基礎數學 |
| [圖像分類器](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | 使用預先訓練的模型分類圖像 | ⭐⭐ 初級進階 | Python、numpy |
| [文字情緒分析](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | 分析文字情緒 (正面/負面) | ⭐⭐ 初級進階 | Python |

## 🚀 入門指南

### 先備條件

請確保已安裝 Python (建議使用 3.8 或以上版本)。安裝所需套件：

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

或者使用主要課程內容中的 conda 環境：

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### 執行範例

**執行 Python 指令碼 (.py 檔案):**
```bash
python 01-hello-ai-world.py
```

**執行 Jupyter 筆記本 (.ipynb 檔案):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 學習路徑

建議按以下次序學習範例：

1. **從 "Hello AI World"** - 學習模式識別的基礎
2. <strong>建立簡單神經網絡</strong> - 了解神經網絡的運作方式
3. <strong>試用圖像分類器</strong> - 透過真實圖像看看 AI 如何運作
4. <strong>分析文字情緒</strong> - 探索自然語言處理

## 💡 初學者貼士

- <strong>仔細閱讀程式碼註解</strong> - 註解會說明每一行的作用
- **動手嘗試!** - 試着更改數值，看看會有甚麼結果
- <strong>不用擔心未能理解所有內容</strong> - 學習需要時間
- <strong>提出問題</strong> - 使用 [討論區](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 下一步

完成這些範例後，可以探索完整課程內容：
- [AI 入門](../lessons/1-Intro/README.md)
- [神經網絡](../lessons/3-NeuralNetworks/README.md)
- [電腦視覺](../lessons/4-ComputerVision/README.md)
- [自然語言處理](../lessons/5-NLP/README.md)

## 🤝 貢獻

覺得這些範例有幫助？歡迎協助我們改進：
- 回報問題或提出改進建議
- 新增更多適合初學者的範例
- 改善文件和註解

---

*記住：每位專家都曾經是初學者。祝你學習愉快! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->