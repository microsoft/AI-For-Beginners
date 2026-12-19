# 使用遷移學習分類 Oxford 寵物

來自 [AI for Beginners 課程](https://github.com/microsoft/ai-for-beginners).

## 任務

試想你需要為寵物託兒所開發一個應用程式，用來記錄所有寵物。這類應用程式的一項重要功能，是能從相片自動辨認品種。在這項作業中，我們會使用遷移學習，分類來自 [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) 寵物資料集的真實寵物圖像。

## 資料集

我們會使用原始的 [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) 寵物資料集，當中包含 37 種不同品種的狗和貓。

如要下載資料集，請使用以下程式碼片段：

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## 開始使用 Notebook

開啟以下檔案，開始實驗： [OxfordPets.ipynb](OxfordPets.ipynb)

## 重點

遷移學習和預訓練網絡讓我們能相對輕易地解決現實世界的圖像分類問題。然而，預訓練網絡在類型相近的圖像上效果良好；如果我們開始分類截然不同的圖像 (例如醫學圖像)，我們很可能會得到差得多的結果。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->