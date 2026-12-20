# 使用光流法偵測動作

實驗作業，取自 [AI 初學者課程](https://aka.ms/ai-beginners).

## 任務

請考慮 [這段影片](../../../../../../lessons/4-ComputerVision/06-IntroCV/lab/palm-movement.mp4)，當中一個人的手掌在穩定的背景前向左移動/向右/向上/向下。

<img src="../../../../../../translated_images/zh-HK/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

<strong>你的目標</strong> 是能夠使用光流法判斷影片中哪些部分有向上/向下/向左/向右的動作。

<strong>進階目標</strong> 則是實際追蹤手掌/和手指的移動，方法如 [這篇網誌文章所述](https://dev.to/amarlearning/finger-detection-and-tracking-using-opencv-and-python-586m) 或 [此處](http://www.benmeline.com/finger-tracking-with-opencv-and-python/).

## 入門筆記本

開啟以下檔案以開始實驗 [MovementDetection.ipynb](MovementDetection.ipynb)

## 重點

有時，只需使用電腦視覺便能解決相對複雜的任務，例如動作偵測或指尖偵測。因此，了解 OpenCV 等程式庫的功能非常有幫助。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->