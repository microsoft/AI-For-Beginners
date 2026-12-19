# 寵物面孔分類

實驗作業來自 [AI for Beginners 課程](https://github.com/microsoft/ai-for-beginners).

## 任務

想像一下，你需要為寵物託管中心開發一個應用程式，用來為所有寵物建立目錄。這類應用程式的一項出色功能，是能根據相片自動辨認品種。使用神經網絡就能有效做到這一點。

你需要使用 **Pet Faces** 數據集，訓練卷積神經網絡，以分類不同品種的貓和狗。

## 數據集

我們會使用 [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/)，當中包含 37 種不同品種的貓狗相片。

![我們會處理的數據集](../../../../../../translated_images/zh-HK/data.50b2a9d5484bdbf0.webp)

使用以下程式碼片段下載數據集：

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**注意:** Oxford-IIIT Pet Dataset 的相片是按檔案名稱排列的 (例如， `Abyssinian_1.jpg`, `Bengal_2.jpg`)。筆記簿中包含程式碼，可將這些相片整理到按品種分類的子目錄中，以便進行分類。

## 開始使用筆記簿

開啟以下檔案，開始實驗 [PetFaces.ipynb](PetFaces.ipynb)

## 總結

你已從頭開始解決了一個相當複雜的圖像分類問題! 類別數量不少，但你仍然取得了合理的準確度! 量度 top-k 準確度亦有其意義，因為有些類別之間的差異並不明顯，即使是人類也容易混淆。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->