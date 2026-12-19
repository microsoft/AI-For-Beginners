# 使用光流偵測動作

實驗作業，選自 [初學者人工智能課程](https://aka.ms/ai-beginners).

## 任務

請考慮 [這段影片](../../../../../../lessons/4-ComputerVision/06-IntroCV/lab/palm-movement.mp4)，其中一個人的手掌會向左移動/向右移動/向上移動/向下移動，背景保持穩定。

<img src="../../../../../../translated_images/zh-MO/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

<strong>你的目標</strong> 是能夠使用光流判斷影片中哪些部分包含向上/向下/向左/向右移動。

<strong>延伸目標</strong> 則是實際追蹤手掌/和手指的移動，使用膚色進行追蹤，正如 [這篇網誌文章](https://dev.to/amarlearning/finger-detection-and-tracking-using-opencv-and-python-586m) 或 [此處所述](http://www.benmeline.com/finger-tracking-with-opencv-and-python/).

## 入門筆記本

開啟以下檔案以開始實驗： [MovementDetection.ipynb](MovementDetection.ipynb)

## 重點

有時，單靠電腦視覺便能解決相對複雜的任務，例如動作偵測或指尖偵測。因此，了解 OpenCV 等程式庫能做到甚麼，會很有幫助。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->