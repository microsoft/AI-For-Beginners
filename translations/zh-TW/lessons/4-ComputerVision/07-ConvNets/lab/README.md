# 寵物臉孔分類

來自 [AI for Beginners 課程](https://github.com/microsoft/ai-for-beginners).

## 任務

想像一下，你需要為寵物托兒所開發一款應用程式，用來建立所有寵物的目錄。這類應用程式的一項實用功能，是能根據照片自動辨識品種。使用神經網路即可有效達成這個目標。

你需要使用 **Pet Faces** 資料集，訓練卷積神經網路來分類不同品種的貓和狗。

## 資料集

我們將使用 [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/)，其中包含 37 種不同品種的貓狗影像。

![我們將使用的資料集](../../../../../../translated_images/zh-TW/data.50b2a9d5484bdbf0.webp)

若要下載資料集，請使用以下程式碼片段：

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**注意:** Oxford-IIIT Pet Dataset 的影像會依檔名整理 (例如， `Abyssinian_1.jpg`, `Bengal_2.jpg`)。筆記本中包含程式碼，可將這些影像整理到各品種專屬的子目錄中，以便進行分類。

## 開始筆記本

開啟 [PetFaces.ipynb](PetFaces.ipynb)

## 重點摘要

你已從頭開始解決了一個相當複雜的影像分類問題! 類別數量不少，但你仍然成功達到不錯的準確率! 測量 top-k 準確率也很合理，因為有些類別彼此差異不明顯，即使是人類也容易混淆。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->