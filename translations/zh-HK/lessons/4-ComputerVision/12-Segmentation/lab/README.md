# 人體分割

實驗作業摘自 [初學者 AI 課程](https://github.com/microsoft/ai-for-beginners).

## 任務

例如，在天氣預報等影片製作中，我們經常需要從攝影機拍攝的影像中剪出人物，再將其疊加到其他片段上。這通常會使用 <strong>色度鍵</strong> 技術：拍攝人物時，讓人物站在單一顏色的背景前，然後移除該背景。在這個實驗中，我們會訓練神經網絡模型來剪出人物的輪廓。

## 資料集

我們會使用 [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) 這個 Kaggle 資料集。請從 Kaggle 手動下載資料集。

## 啟動 Notebook

開啟以下檔案，開始進行實驗： [BodySegmentation.ipynb](BodySegmentation.ipynb)

## 重點摘要

人體分割只是我們可以對人物影像執行的常見任務之一。其他重要任務包括 <strong>骨架偵測</strong> 和 <strong>姿勢偵測</strong>. 請參閱 [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) 程式庫，了解如何實作這些任務。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->