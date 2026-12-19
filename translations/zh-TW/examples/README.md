# 適合初學者的 AI 範例

歡迎! 此目錄包含簡單、獨立的範例，協助你開始學習 AI 和機器學習。每個範例都適合初學者，並附有詳細註解和逐步說明。

## 📚 範例總覽

| 範例 | 說明 | 難度 | 先備知識 |
|---------|-------------|------------|---------------|
| [哈囉 AI 世界](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | 你的第一個 AI 程式——簡單的模式辨識 | ⭐ 初學者 | Python 基礎 |
| [簡單神經網路](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | 從頭開始建構神經網路 | ⭐⭐ 初學者進階 | Python、基礎數學 |
| [影像分類器](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | 使用預訓練模型分類影像 | ⭐⭐ 初學者進階 | Python、numpy |
| [文字情緒分析](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | 分析文字情緒 (正向/負向) | ⭐⭐ 初學者進階 | Python |

## 🚀 開始使用

### 先備條件

請確認已安裝 Python (建議使用 3.8 或更新版本)。安裝所需套件：

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

或使用主要課程中的 conda 環境：

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### 執行範例

**Python 指令碼 (.py 檔案):**
```bash
python 01-hello-ai-world.py
```

**Jupyter 筆記本 (.ipynb 檔案):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 學習路徑

建議依照順序瀏覽範例：

1. **從「哈囉 AI 世界"** 」開始——學習模式辨識的基礎
2. <strong>建構簡單神經網路</strong> ——了解神經網路的運作方式
3. <strong>試用影像分類器</strong> ——透過真實影像看看 AI 的實際應用
4. <strong>分析文字情緒</strong> ——探索自然語言處理

## 💡 給初學者的提示

- <strong>仔細閱讀程式碼註解</strong> ——註解會說明每一行的作用
- **動手嘗試!** ！試著更改數值，看看會發生什麼事
- <strong>不必擔心自己無法理解所有內容</strong> ——學習需要時間
- <strong>提出問題</strong> ——使用 [討論區](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 接下來

完成這些範例後，請探索完整課程：
- [AI 入門](../lessons/1-Intro/README.md)
- [神經網路](../lessons/3-NeuralNetworks/README.md)
- [電腦視覺](../lessons/4-ComputerVision/README.md)
- [自然語言處理](../lessons/5-NLP/README.md)

## 🤝 參與貢獻

覺得這些範例有幫助嗎？歡迎協助我們改進：
- 回報問題或提出改進建議
- 新增更多適合初學者的範例
- 改善文件和註解

---

*請記住：每位專家都曾是初學者。祝你學習愉快！! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->