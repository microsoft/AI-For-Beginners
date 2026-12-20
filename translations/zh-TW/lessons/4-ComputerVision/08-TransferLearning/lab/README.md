# 使用遷移學習分類 Oxford Pets

作業來自 [AI for Beginners 課程](https://github.com/microsoft/ai-for-beginners).

## 任務

想像一下，你需要為寵物托育中心開發一個應用程式，用來建立所有寵物的目錄。這類應用程式的一項很棒的功能，就是能從照片自動辨識品種。在這份作業中，我們將使用遷移學習，來分類來自 [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) 寵物資料集的真實寵物影像。

## 資料集

我們將使用原始的 [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) 寵物資料集，其中包含 37 種不同品種的狗和貓。

若要下載資料集，請使用以下程式碼片段：

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## 開始使用筆記本

開啟 [OxfordPets.ipynb](OxfordPets.ipynb)

## 重點

遷移學習和預訓練網路，讓我們能相對輕鬆地解決真實世界的影像分類問題。然而，預訓練網路在相似類型的影像上表現良好；如果我們開始分類截然不同的影像 (（例如醫學影像）)，很可能會得到差得多的結果。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->