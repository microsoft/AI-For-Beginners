# 電腦視覺簡介

[電腦視覺](https://wikipedia.org/wiki/Computer_vision) 是一門旨在讓電腦對數碼影像取得高層次理解的學科。這個定義相當廣泛，因為 *「理解」* 可以指很多不同的事情，包括在圖片中找出物件 (<strong>物件偵測</strong>)、理解正在發生的事情 (<strong>事件偵測</strong>)、以文字描述圖片，或以 3D 重建場景。另有一些與人物影像相關的特別任務，例如年齡和情緒估算、人臉偵測和識別，以及 3D 姿勢估算，等等。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/11)

電腦視覺最簡單的任務之一是 <strong>影像分類</strong>.

電腦視覺通常被視為人工智能的一個分支。現時，大部分電腦視覺任務都使用神經網絡解決。我們會在本節了解更多電腦視覺所使用的特殊神經網絡類型， [卷積神經網絡](../07-ConvNets/README.md)。

不過，在將影像輸入神經網絡之前，很多時候先使用一些演算法技術改善影像會更合理。

有多個 Python 影像處理程式庫可供使用：

* **[imageio](https://imageio.readthedocs.io/en/stable/)** 可用於讀取及/寫入不同的影像格式。它亦支援 ffmpeg，這是一款可將影片影格轉換為影像的實用工具。
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (亦稱為 PIL) 功能稍為強大，亦支援一些影像處理功能，例如變形、調整調色盤等。
* **[OpenCV](https://opencv.org/)** 是一個以 C++ 編寫的強大影像處理程式庫，已成為影像處理的 <em>事實上</em> 標準。它提供方便的 Python 介面。
* **[dlib](http://dlib.net/)** 是一個 C++ 程式庫，實作了許多機器學習演算法，包括一些電腦視覺演算法。它亦提供 Python 介面，可用於人臉及面部特徵點偵測等具挑戰性的任務。

## OpenCV

[OpenCV](https://opencv.org/) 被視為影像處理的 <em>事實上</em> 標準。它包含大量以 C++ 實作的實用演算法。你亦可以從 Python 呼叫 OpenCV。

學習 OpenCV 的好地方是 [這個 Learn OpenCV 課程](https://learnopencv.com/getting-started-with-opencv/)。在我們的課程中，目標不是學習 OpenCV，而是向你展示一些可以使用它的例子，以及如何使用。

### 載入影像

在 Python 中，影像可以方便地表示為 NumPy 陣列。例如，大小為 320x200 像素的灰階影像會儲存在 200x320 的陣列中，而相同尺寸的彩色影像形狀則為 200x320x3 (代表 3 個色彩通道)。載入影像時，你可以使用以下程式碼：

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

傳統上，OpenCV 使用 BGR (藍-綠-紅) 編碼表示彩色影像，而其他 Python 工具則使用較傳統的 RGB (紅-綠-藍)。要令影像顯示正確，你需要將它轉換至 RGB 色彩空間；方法可以是在 NumPy 陣列中交換維度，或呼叫 OpenCV 函式：

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

同一個 `cvtColor` 函式亦可用於進行其他色彩空間轉換，例如將影像轉為灰階或 HSV (色相-飽和度-明度) 色彩空間。

你亦可以使用 OpenCV 逐影格載入影片，練習 [OpenCV Notebook](OpenCV.ipynb).

### 影像處理

將影像輸入神經網絡之前，你可能會想先進行幾個預處理步驟。OpenCV 可以做到很多事情，包括：

* <strong>調整大小</strong> 使用以下方法調整影像 `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* <strong>模糊</strong> 使用以下方法模糊影像 `im = cv2.medianBlur(im,3)` 或 `im = cv2.GaussianBlur(im, (3,3), 0)`
* 改變影像的 <strong>亮度和對比度</strong> 可以透過操作 NumPy 陣列來完成，詳情如 [這篇 Stackoverflow 筆記所述](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* 使用 [閾值處理](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) 透過呼叫 `cv2.threshold`/`cv2.adaptiveThreshold` 函式來進行；這通常比調整亮度或對比度更理想。
* 對影像套用不同的 [轉換](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) ：
    - **[仿射轉換](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** 如果你需要對影像進行旋轉、調整大小和傾斜，並且知道影像中三個點的來源和目標位置，仿射轉換便會很有用。仿射轉換會保持平行線平行。
    - **[透視轉換](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** 如果你知道影像中 4 個點的來源和目標位置，透視轉換便會很有用。例如，假如你用智能手機相機從某個角度拍攝一份矩形文件，並想將文件本身轉換成矩形影像。
* 利用 **[光流](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## 電腦視覺應用示例

在我們的 [OpenCV Notebook](OpenCV.ipynb)中，我們提供了一些例子，展示如何使用電腦視覺執行特定任務：

* <strong>預處理一本點字書的照片</strong>. 我們會探討如何使用閾值處理、特徵偵測、透視轉換和 NumPy 操作，分離個別點字符號，以便神經網絡進一步分類。

![點字影像](../../../../../translated_images/zh-HK/braille.341962ff76b1bd70.webp) | ![預處理後的點字影像](../../../../../translated_images/zh-HK/braille-result.46530fea020b03c7.webp) | ![點字符號](../../../../../translated_images/zh-HK/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> 圖片來源： [OpenCV.ipynb](OpenCV.ipynb)

* <strong>使用影格差異偵測影片中的動作</strong>. 如果攝影機固定，攝影機拍攝的影格應該會彼此相當相似。由於影格以陣列表示，只要將兩個連續影格的陣列相減，就能得出像素差異；靜止影格的差異應該很小，而影像中出現明顯動作時，差異則會增加。

![影片影格及影格差異的影像](../../../../../translated_images/zh-HK/frame-difference.706f805491a0883c.webp)

> 圖片來源： [OpenCV.ipynb](OpenCV.ipynb)

* <strong>使用光流偵測動作</strong>. [光流](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) 讓我們了解影片影格中的個別像素如何移動。光流分為兩種類型：

   - <strong>稠密光流</strong> 計算向量場，顯示每個像素正在移往何處
   - <strong>稀疏光流</strong> 以影像中的一些顯著特徵為基礎 (例如邊緣)，並追蹤它們在各影格之間的移動軌跡。

![光流影像](../../../../../translated_images/zh-HK/optical.1f4a94464579a83a.webp)

> 圖片來源： [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ 範例 Notebook：OpenCV [試用 OpenCV](OpenCV.ipynb)

讓我們透過探索 [OpenCV Notebook](OpenCV.ipynb)

## 總結

有時，純粹使用電腦視覺便能解決相對複雜的任務，例如動作偵測或指尖偵測。因此，了解電腦視覺的基本技術，以及 OpenCV 等程式庫能做到甚麼，會非常有用。

## 🚀 挑戰

觀看 [這段影片](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) ，了解 AI Show 介紹的 Cortic Tigers 項目，以及他們如何透過機械人建立以積木為基礎的解決方案，讓更多人能使用電腦視覺完成任務。請研究其他類似項目，看看它們如何協助新手入門。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## 複習及自學

閱讀更多關於光流的內容 [，參考這篇出色的教學](https://learnopencv.com/optical-flow-in-opencv/).

## [作業](lab/README.md)

在這個實驗中，你會取得一段包含簡單手勢的影片，目標是使用光流擷取向上/向下/向左/向右的動作。

<img src="../../../../../translated_images/zh-HK/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->