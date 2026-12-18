# 使用遷移學習分類 Oxford Pets

來自 [AI for Beginners 課程](https://github.com/microsoft/ai-for-beginners).

## 任務

想像一下，你需要為寵物託管中心開發一個應用程式，用來為所有寵物建立目錄。這類應用程式的一項出色功能，是能夠自動從照片識別品種。在這項作業中，我們會使用遷移學習，對來自 [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) 寵物數據集的真實寵物影像進行分類。

## 數據集

我們會使用原始的 [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) 寵物數據集，其中包含 37 種不同品種的貓和狗。

使用以下程式碼片段下載數據集：

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## 開始使用 Notebook

開啟 [OxfordPets.ipynb](OxfordPets.ipynb)

## 重點

遷移學習和預先訓練的網絡，讓我們能相對輕易地解決現實世界中的影像分類問題。然而，預先訓練的網絡在類型相似的影像上表現良好；如果我們開始分類截然不同的影像 (例如醫學影像)，我們很可能會得到差得多的結果。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->