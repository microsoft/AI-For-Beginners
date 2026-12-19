# 计算机视觉简介

[计算机视觉](https://wikipedia.org/wiki/Computer_vision) 是一门旨在让计算机能够对数字图像获得高层次理解的学科。这个定义相当宽泛，因为 <em>理解</em> 可以指许多不同的事情，包括在图片中查找物体 (<strong>物体检测</strong>)、理解正在发生的事情 (<strong>事件检测</strong>)、用文字描述图片，或以 3D 形式重建场景。还有一些与人类图像相关的特殊任务：年龄和情绪估计、人脸检测与识别，以及 3D 姿态估计等。

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/11)

计算机视觉最简单的任务之一是 <strong>图像分类</strong>.

计算机视觉通常被视为人工智能的一个分支。如今，大多数计算机视觉任务都使用神经网络来解决。我们将在本节中进一步了解计算机视觉所用的一种特殊神经网络， [卷积神经网络](../07-ConvNets/README.md)。

不过，在将图像传入神经网络之前，很多时候可以先使用一些算法技术来增强图像。

有多个可用于图像处理的 Python 库：

* **[imageio](https://imageio.readthedocs.io/en/stable/)** 可用于读取和/写入不同的图像格式。它还支持 ffmpeg，这是一款可将视频帧转换为图像的实用工具。
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (也称为 PIL) 功能稍强大一些，还支持变形、调色板调整等图像处理操作。
* **[OpenCV](https://opencv.org/)** 是一个用 C++ 编写的强大图像处理库，现已成为图像处理的 <em>事实上的</em> 标准。它提供了便捷的 Python 接口。
* **[dlib](http://dlib.net/)** 是一个 C++ 库，实现了许多机器学习算法，其中包括一些计算机视觉算法。它也提供 Python 接口，可用于人脸和人脸关键点检测等具有挑战性的任务。

## OpenCV

[OpenCV](https://opencv.org/) 被视为 <em>事实上的</em> 图像处理标准。它包含许多用 C++ 实现的实用算法。你也可以从 Python 调用 OpenCV。

学习 OpenCV 的一个好地方是 [这个 Learn OpenCV 课程](https://learnopencv.com/getting-started-with-opencv/)。在我们的课程中，目标不是学习 OpenCV，而是向你展示一些可以使用它的示例，以及如何使用。

### 加载图像

在 Python 中，图像可以方便地表示为 NumPy 数组。例如，大小为 320x200 像素的灰度图像将存储在一个 200x320 的数组中，而相同尺寸的彩色图像的形状则为 200x320x3 (对应 3 个颜色通道)。要加载图像，可以使用以下代码：

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

传统上，OpenCV 使用 BGR (蓝-绿-红) 编码表示彩色图像，而其他 Python 工具则使用更常见的 RGB (红-绿-蓝)编码。要使图像显示正确，需要将其转换为 RGB 颜色空间，可以交换 NumPy 数组中的维度，也可以调用 OpenCV 函数：

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

同一个 `cvtColor` 函数还可用于执行其他颜色空间转换，例如将图像转换为灰度图，或转换为 HSV (色相-饱和度-明度) 颜色空间。

你也可以使用 OpenCV 逐帧加载视频，练习 [OpenCV Notebook](OpenCV.ipynb).

### 中提供了一个示例。

在将图像输入神经网络之前，你可能需要执行几个预处理步骤。OpenCV 可以完成许多操作，包括：

* <strong>调整大小</strong> 使用以下方法对图像进行 `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* <strong>模糊处理</strong> 使用以下方法对图像进行 `im = cv2.medianBlur(im,3)` 或 `im = cv2.GaussianBlur(im, (3,3), 0)`
* 更改图像的 <strong>亮度和对比度</strong> 可以通过 NumPy 数组操作实现，如 [Stackoverflow 上的这篇说明](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* 中所述。 [使用阈值处理](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) 通过调用 `cv2.threshold`/`cv2.adaptiveThreshold` 函数来实现，这通常比调整亮度或对比度更可取。
* 应用不同的 [变换](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) 来处理图像：
    - **[仿射变换](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** 如果你需要对图像进行旋转、缩放和倾斜，并且知道图像中三个点的源位置和目标位置，那么仿射变换会很有用。仿射变换可以保持平行线仍然平行。
    - **[透视变换](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** 如果你知道图像中四个点的源位置和目标位置，那么透视变换会很有用。例如，用智能手机相机从某个角度拍摄矩形文档，并希望将文档本身转换为矩形图像。
* 通过使用 **[光流](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## 计算机视觉应用示例

在我们的 [OpenCV Notebook](OpenCV.ipynb)中，我们给出了一些示例，展示如何使用计算机视觉来执行特定任务：

* <strong>对盲文书籍照片进行预处理</strong>. 我们重点介绍如何使用阈值处理、特征检测、透视变换和 NumPy 操作，将单个盲文符号分离出来，以便神经网络进一步分类。

![盲文图像](../../../../../translated_images/zh-CN/braille.341962ff76b1bd70.webp) | ![预处理后的盲文图像](../../../../../translated_images/zh-CN/braille-result.46530fea020b03c7.webp) | ![盲文符号](../../../../../translated_images/zh-CN/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> 图像来自 [OpenCV.ipynb](OpenCV.ipynb)

* <strong>使用帧差检测视频中的运动</strong>. 如果摄像机固定，那么摄像机画面中的各帧应该彼此非常相似。由于帧以数组形式表示，只需将连续两帧对应的数组相减，就能得到像素差值；静止画面中的差值应该较小，而图像中出现明显运动时，差值会变大。

![视频帧及帧差图像](../../../../../translated_images/zh-CN/frame-difference.706f805491a0883c.webp)

> 图像来自 [OpenCV.ipynb](OpenCV.ipynb)

* <strong>使用光流检测运动</strong>. [光流](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) 可以帮助我们了解视频帧中的各个像素如何移动。光流有两种类型：

   - <strong>稠密光流</strong> 计算一个向量场，显示每个像素的移动方向
   - <strong>稀疏光流</strong> 基于选取图像中的一些显著特征 (例如边缘)，并逐帧构建它们的轨迹。

![光流图像](../../../../../translated_images/zh-CN/optical.1f4a94464579a83a.webp)

> 图像来自 [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ 示例 Notebook：OpenCV [体验 OpenCV 的实际应用](OpenCV.ipynb)

让我们通过探索 [OpenCV Notebook](OpenCV.ipynb)

## 来做一些 OpenCV 实验。

有时，运动检测或指尖检测等相对复杂的任务仅用计算机视觉就能解决。因此，了解计算机视觉的基本技术以及 OpenCV 等库能够实现的功能非常有帮助。

## 🚀 挑战

观看 [这段视频](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) ，了解 AI Show 中的 Cortic Tigers 项目，以及他们如何构建基于积木的解决方案，通过机器人普及计算机视觉任务。研究其他有助于新手入门该领域的类似项目。

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## 复习与自学

进一步阅读有关光流的内容 [请参阅这篇精彩教程](https://learnopencv.com/optical-flow-in-opencv/).

## [作业](lab/README.md)

在本实验中，你将拍摄一段包含简单手势的视频，目标是使用光流提取/向下/向左/向右移动。

<img src="../../../../../translated_images/zh-CN/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->