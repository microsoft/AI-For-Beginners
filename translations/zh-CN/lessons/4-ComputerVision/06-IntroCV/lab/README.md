# 使用光流检测运动

来自以下课程的实验作业 [人工智能入门课程](https://aka.ms/ai-beginners).

## 任务

请看 [这段视频](../../../../../../lessons/4-ComputerVision/06-IntroCV/lab/palm-movement.mp4)，其中一个人的手掌在稳定的背景上向左移动/向右/向上/向下

<img src="../../../../../../translated_images/zh-CN/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

<strong>你的目标</strong> 是使用光流确定视频中哪些部分包含向上/向下/向左/向右运动。

<strong>拓展目标</strong> 则是实际跟踪手掌/和手指的运动，并利用肤色，如 [这篇博文中](https://dev.to/amarlearning/finger-detection-and-tracking-using-opencv-and-python-586m) 或 [此处所述](http://www.benmeline.com/finger-tracking-with-opencv-and-python/).

## 开始使用笔记本

打开以下文件以开始实验： [MovementDetection.ipynb](MovementDetection.ipynb)

## 要点

有时，只需使用计算机视觉就能解决相对复杂的任务，例如运动检测或指尖检测。因此，了解 OpenCV 等库能做什么非常有帮助。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->