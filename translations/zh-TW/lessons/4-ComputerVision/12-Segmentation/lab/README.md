# 人體分割

實驗作業，取自 [AI for Beginners 課程](https://github.com/microsoft/ai-for-beginners).

## 任務

例如，在影片製作中，像是天氣預報，我們經常需要從攝影機畫面中去除人物影像，並將其疊加在其他影片素材上。這通常會使用 <strong>色度鍵</strong> 技術：拍攝人物時，讓人物站在單一顏色的背景前，再將該背景移除。在這個實驗中，我們將訓練神經網路模型來去除人物的輪廓。

## 資料集

我們將使用 [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) 這個 Kaggle 資料集。請從 Kaggle 手動下載資料集。

## 開始使用筆記本

開啟 [BodySegmentation.ipynb](BodySegmentation.ipynb)

## 重點

人體分割只是我們可以對人物影像執行的常見任務之一。其他重要任務包括 <strong>骨架偵測</strong> 和 <strong>姿態偵測</strong>. 請參閱 [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) 程式庫，了解如何實作這些任務。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->