# 使用光流法偵測動作

實驗作業，出自 [AI for Beginners 課程](https://aka.ms/ai-beginners).

## 任務

請看 [這段影片](../../../../../../lessons/4-ComputerVision/06-IntroCV/lab/palm-movement.mp4)，其中一個人的手掌在穩定的背景前向左移動/向右/向上/向下。

<img src="../../../../../../translated_images/zh-TW/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

<strong>你的目標</strong> 是能夠使用光流法判斷影片中哪些部分包含向上/向下/向左/向右的移動。

<strong>延伸目標</strong> 則是實際追蹤手掌/和手指的移動，並使用膚色資訊，如下列文章所述 [這篇部落格文章](https://dev.to/amarlearning/finger-detection-and-tracking-using-opencv-and-python-586m) 或 [此處](http://www.benmeline.com/finger-tracking-with-opencv-and-python/).

## 起始筆記本

開啟 [MovementDetection.ipynb](MovementDetection.ipynb)

## 重點

有時，只靠電腦視覺就能解決相對複雜的任務，例如動作偵測或指尖偵測。因此，了解 OpenCV 等函式庫能做到什麼非常有幫助。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->