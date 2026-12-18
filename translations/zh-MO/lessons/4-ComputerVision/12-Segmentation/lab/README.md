# 人體分割

來自 [AI 初學者課程](https://github.com/microsoft/ai-for-beginners).

## 任務

例如，在天氣預報等影片製作中，我們經常需要從攝影機畫面中剪出人物影像，並將其置於其他影片素材之上。這通常會使用 <strong>色度鍵</strong> 技術：拍攝人物時，讓其站在純色背景前，之後再移除背景。在這個實驗中，我們會訓練一個神經網絡模型，剪出人物的輪廓。

## 資料集

我們會使用 [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) （來自 Kaggle）。請從 Kaggle 手動下載資料集。

## 開始筆記簿

開啟 [BodySegmentation.ipynb](BodySegmentation.ipynb)

## 重點總結

人體分割只是我們可以對人物影像進行的常見任務之一。其他重要任務包括 <strong>骨架偵測</strong> 及 <strong>姿勢偵測</strong>. 可查看 [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) 程式庫，了解如何實作這些任務。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->