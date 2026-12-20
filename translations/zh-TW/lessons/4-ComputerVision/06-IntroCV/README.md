# 電腦視覺導論

[電腦視覺](https://wikipedia.org/wiki/Computer_vision) 是一門旨在讓電腦能夠深入理解數位影像的學科。這是一個相當廣泛的定義，因為 <em>理解</em> 可以指許多不同的事情，包括在圖片中找出物件 (<strong>物件偵測</strong>)、理解正在發生什麼事 (<strong>事件偵測</strong>)、以文字描述圖片，或以 3D 重建場景。也有一些與人像相關的特殊任務：年齡與情緒估測、臉部偵測與識別，以及 3D 姿勢估測等。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/11)

電腦視覺中最簡單的任務之一是 <strong>影像分類</strong>.

電腦視覺通常被視為人工智慧的一個分支。如今，大多數電腦視覺任務都使用神經網路來解決。我們將在本節中進一步了解用於電腦視覺的特殊神經網路類型， [卷積神經網路](../07-ConvNets/README.md)。

不過，在將影像輸入神經網路之前，許多情況下先使用一些演算法技術來增強影像會很有幫助。

有幾個可用於影像處理的 Python 函式庫：

* **[imageio](https://imageio.readthedocs.io/en/stable/)** 可用於讀取/和寫入不同的影像格式。它也支援 ffmpeg，這是一個將影片影格轉換成影像的實用工具。
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (也稱為 PIL) 功能稍微強大一些，也支援變形、調整色盤等影像處理功能。
* **[OpenCV](https://opencv.org/)** 是一個以 C++ 撰寫的強大影像處理函式庫，並已成為影像處理的 <em>事實上</em> 標準。它提供方便的 Python 介面。
* **[dlib](http://dlib.net/)** 是一個以 C++ 撰寫的函式庫，實作了許多機器學習演算法，包括一些電腦視覺演算法。它也提供 Python 介面，可用於臉部與臉部特徵點偵測等具有挑戰性的任務。

## OpenCV

[OpenCV](https://opencv.org/) 被視為影像處理的 <em>事實上</em> 標準。它包含許多以 C++ 實作的實用演算法。你也可以從 Python 呼叫 OpenCV。

學習 OpenCV 的好地方是 [這門 Learn OpenCV 課程](https://learnopencv.com/getting-started-with-opencv/)。在我們的課程中，目標不是學習 OpenCV，而是向你展示一些使用它的範例，以及如何使用。

### 載入影像

在 Python 中，影像可以方便地表示為 NumPy 陣列。例如，大小為 320x200 像素的灰階影像會儲存在 200x320 的陣列中，而相同尺寸的彩色影像形狀則為 200x320x3 (代表 3 個色彩通道)。若要載入影像，可以使用以下程式碼：

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

傳統上，OpenCV 使用 BGR (藍－綠－紅) 編碼來表示彩色影像，而其他 Python 工具則使用較為傳統的 RGB (紅－綠－藍)。若要讓影像正確顯示，你需要將它轉換為 RGB 色彩空間，可以交換 NumPy 陣列中的維度，或呼叫 OpenCV 函式：

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

同一個 `cvtColor` 函式也可以用來執行其他色彩空間轉換，例如將影像轉為灰階或 HSV (色相－飽和度－明度) 色彩空間。

你也可以使用 OpenCV 逐影格載入影片，練習中提供了一個範例 [OpenCV Notebook](OpenCV.ipynb).

### 影像處理

將影像輸入神經網路之前，你可能會想先套用幾個預處理步驟。OpenCV 可以處理許多事項，包括：

* <strong>調整大小</strong> 使用 `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* <strong>模糊</strong> 使用 `im = cv2.medianBlur(im,3)` 或 `im = cv2.GaussianBlur(im, (3,3), 0)`
* 變更影像的 <strong>亮度和對比</strong> 可以透過操作 NumPy 陣列來完成，如 [這篇 Stackoverflow 說明](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* 使用 [閾值處理](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) 呼叫 `cv2.threshold`/`cv2.adaptiveThreshold` 函式即可完成，這通常比調整亮度或對比更理想。
* 套用不同的 [轉換](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) 至影像：
    - **[仿射轉換](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** 如果你需要對影像進行旋轉、調整大小和傾斜，且知道影像中三個點的來源位置與目的位置，就可以使用仿射轉換。仿射轉換會保持平行線彼此平行。
    - **[透視轉換](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** 如果你知道影像中四個點的來源位置與目的位置，就可以使用透視轉換。例如，若你用智慧型手機相機從某個角度拍攝矩形文件，並想將文件本身轉換成矩形影像。
* 透過使用 **[光流](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## 電腦視覺應用範例

在我們的 [OpenCV Notebook](OpenCV.ipynb)中，我們提供了一些電腦視覺可用於執行特定任務的範例：

* <strong>對點字書照片進行預處理</strong>. 我們將示範如何使用閾值處理、特徵偵測、透視轉換和 NumPy 操作，將個別點字符號分離出來，以便交由神經網路進一步分類。

![點字影像](../../../../../translated_images/zh-TW/braille.341962ff76b1bd70.webp) | ![點字影像預處理結果](../../../../../translated_images/zh-TW/braille-result.46530fea020b03c7.webp) | ![點字符號](../../../../../translated_images/zh-TW/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> 圖片來源： [OpenCV.ipynb](OpenCV.ipynb)

* <strong>使用影格差異偵測影片中的動作</strong>. 如果攝影機固定，攝影機畫面中的影格應該彼此相當相似。由於影格以陣列表示，只要將連續兩個影格的陣列相減，就能得到像素差異；靜態影格的差異應該很小，而當影像中出現明顯動作時，差異就會變大。

![影片影格及影格差異影像](../../../../../translated_images/zh-TW/frame-difference.706f805491a0883c.webp)

> 圖片來源： [OpenCV.ipynb](OpenCV.ipynb)

* <strong>使用光流偵測動作</strong>. [光流](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) 讓我們能了解影片影格中的個別像素如何移動。光流有兩種類型：

   - <strong>密集光流</strong> 會計算向量場，顯示每個像素的移動方向
   - <strong>稀疏光流</strong> 則以影像中的一些顯著特徵為基礎 (例如邊緣)，並建立這些特徵逐影格移動的軌跡。

![光流影像](../../../../../translated_images/zh-TW/optical.1f4a94464579a83a.webp)

> 圖片來源： [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ 範例 Notebook：OpenCV [動手嘗試 OpenCV](OpenCV.ipynb)

讓我們透過探索 [OpenCV Notebook](OpenCV.ipynb)

## 結論

有時，動作偵測或指尖偵測等相對複雜的任務，單靠電腦視覺就能解決。因此，了解電腦視覺的基本技術，以及 OpenCV 等函式庫能做到什麼，會很有幫助。

## 🚀 挑戰

觀看 [這部影片](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) ，了解 AI Show 中的 Cortic Tigers 專案，以及他們如何透過機器人打造以積木為基礎的解決方案，讓電腦視覺任務更普及。請研究其他有助於新手進入這個領域的類似專案。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## 複習與自主學習

閱讀更多關於光流的內容 [請參閱這篇精彩的教學](https://learnopencv.com/optical-flow-in-opencv/).

## [作業](lab/README.md)

在這個實驗中，你會使用一段包含簡單手勢的影片，並運用光流來擷取/向下/向左/向右移動

<img src="../../../../../translated_images/zh-TW/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->