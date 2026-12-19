# 寵物面孔分類

實驗作業，出自 [人工智能初學者課程](https://github.com/microsoft/ai-for-beginners).

## 任務

假設你需要為寵物託兒所開發一個應用程式，用來為所有寵物建立目錄。這類應用程式的一項出色功能，是能夠從照片自動識別品種。使用神經網絡即可成功實現這項功能。

你需要訓練一個卷積神經網絡，以 **Pet Faces** 資料集對不同品種的貓狗進行分類。

## 資料集

我們將使用 [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/)，該資料集包含 37 種不同品種的貓狗圖像。

![我們將處理的資料集](../../../../../../translated_images/zh-MO/data.50b2a9d5484bdbf0.webp)

要下載資料集，請使用以下程式碼片段：

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**注意:** Oxford-IIIT Pet Dataset 的圖像按檔案名稱排列 (例如 `Abyssinian_1.jpg`, `Bengal_2.jpg`)）。筆記本包含程式碼，會將這些圖像整理到按品種劃分的子目錄中，方便進行分類。

## 啟動筆記本

開啟以下筆記本以開始實驗： [PetFaces.ipynb](PetFaces.ipynb)

## 總結

你已從零開始解決了一個相當複雜的圖像分類問題! 類別數目相當多，但你仍然取得了合理的準確度! 由於某些類別即使在人類看來也難以區分，因此衡量 top-k 準確度亦有其意義。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->