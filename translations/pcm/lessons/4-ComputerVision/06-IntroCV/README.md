# Introduction to Computer Vision

[Computer Vision](https://wikipedia.org/wiki/Computer_vision) na field wey aim na make computers fit get deep understanding of digital images. This definition broad well-well, because *understanding* fit mean plenty different things, including finding an object for picture (**object detection**), understanding wetin dey happen (**event detection**), describing picture with text, or rebuilding scene for 3D. E get special tasks wey concern human images too: estimating age and emotion, detecting and identifying face, and estimating 3D pose, to mention small number.

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/11)

One of the simplest tasks for computer vision na **image classification**.

People dey often see computer vision as one branch of AI. Nowadays, dem dey solve most computer vision tasks with neural networks. We go learn more about the special kind of neural networks wey dem dey use for computer vision, [convolutional neural networks](../07-ConvNets/README.md), throughout this section.

But before you give the image to neural network, for plenty cases e make sense to use some algorithm techniques to improve the image.

Some Python libraries dey available for image processing:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** fit help read/and write different image formats. E still support ffmpeg, one useful tool to change video frames to images.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (wey dem also dey call PIL) get small more power, and e support some image changes like morphing, palette adjustments, and more.
* **[OpenCV](https://opencv.org/)** na powerful image processing library wey dem write for C++, and e don become the *standard wey people dey use for practice* for image processing. E get convenient Python interface.
* **[dlib](http://dlib.net/)** na C++ library wey dey implement plenty machine learning algorithms, including some Computer Vision algorithms. E get Python interface too, and person fit use am for difficult tasks like detecting face and face landmarks.

## OpenCV

[OpenCV](https://opencv.org/) dem dey see am as the *standard wey people dey use for practice* for image processing. E get plenty useful algorithms wey dem implement for C++. You fit call OpenCV from Python too.

One good place to learn OpenCV na [this Learn OpenCV course](https://learnopencv.com/getting-started-with-opencv/). For our curriculum, our aim no be to learn OpenCV, but na to show you some examples of where and how person fit use am.

### Loading Images

Person fit represent images for Python easily with NumPy arrays. For example, dem go store grayscale images wey size na 320x200 pixels for 200x320 array, and color images of the same size go get shape 200x320x3 (for 3 color channels). To load image, you fit use this code:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Traditionally, OpenCV dey use BGR (Blue-Green-Red) encoding for color images, while the other Python tools dey use the more traditional RGB (Red-Green-Blue). To make the image show well, you need change am to RGB color space, either by swapping dimensions for the NumPy array, or by calling OpenCV function:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

The same `cvtColor` function fit do other color space changes too, like changing image to grayscale or HSV (Hue-Saturation-Value) color space.

You fit use OpenCV load video frame by frame too - dem give one example for the exercise [OpenCV Notebook](OpenCV.ipynb).

### Image Processing

Before you give image to neural network, you fit want do some pre-processing steps. OpenCV fit do plenty things, including:

* **Resizing** the image with `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Blurring** the image with `im = cv2.medianBlur(im,3)` or `im = cv2.GaussianBlur(im, (3,3), 0)`
* Changing the **brightness and contrast** of the image fit happen through NumPy array changes, as dem describe [for this Stackoverflow note](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Using [thresholding](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) by calling `cv2.threshold`/`cv2.adaptiveThreshold` functions, wey people dey often prefer pass adjusting brightness or contrast.
* Applying different [transformations](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) to the image:
    - **[Affine transformations](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** fit help if you need combine rotation, resizing and skewing for the image, and you know where three points dey for the source and destination images. Affine transformations dey keep parallel lines parallel.
    - **[Perspective transformations](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** fit help when you know where four points dey for the source and destination images. For example, if you use smartphone camera take picture of rectangular document from some angle, and you wan make the document itself show as rectangular image.
* Understanding movement inside the image by using **[optical flow](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Examples of using Computer Vision

For our [OpenCV Notebook](OpenCV.ipynb), we give some examples of how person fit use computer vision do particular tasks:

* **Pre-processing photograph of Braille book**. We go focus on how we fit use thresholding, feature detection, perspective transformation and NumPy changes to separate each Braille symbol so neural network fit classify dem later.

![Braille Image](../../../../../translated_images/pcm/braille.341962ff76b1bd70.webp) | ![Braille Image Wey Dem Don Pre-process](../../../../../translated_images/pcm/braille-result.46530fea020b03c7.webp) | ![Braille Symbols](../../../../../translated_images/pcm/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Image from [OpenCV.ipynb](OpenCV.ipynb)

* **Detecting movement for video with frame difference**. If camera no dey move, frames from the camera feed suppose resemble each other well-well. Since dem dey represent frames as arrays, if we subtract the arrays for two frames wey follow each other, we go get the pixel difference. E suppose small for frames wey no get movement, and e go increase when plenty movement happen for the image.

![Image of video frames and frame differences](../../../../../translated_images/pcm/frame-difference.706f805491a0883c.webp)

> Image from [OpenCV.ipynb](OpenCV.ipynb)

* **Detecting movement with Optical Flow**. [Optical flow](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) dey help us understand how each pixel for video frames dey move. Optical flow get two types:

   - **Dense Optical Flow** dey calculate vector field wey show where each pixel dey move go
   - **Sparse Optical Flow** dey use some special features for the image (for example, edges), and trace how dem dey move from one frame go the next.

![Image of Optical Flow](../../../../../translated_images/pcm/optical.1f4a94464579a83a.webp)

> Image from [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Example Notebooks: OpenCV [try OpenCV as e dey work](OpenCV.ipynb)

Make we try some things with OpenCV as we dey explore [OpenCV Notebook](OpenCV.ipynb)

## Conclusion

Sometimes, person fit solve tasks wey get some complexity, like detecting movement or fingertip, with computer vision alone. So e dey helpful well-well to know the basic computer vision techniques, and wetin libraries like OpenCV fit do.

## 🚀 Challenge

Watch [this video](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) from the AI show to learn about the Cortic Tigers project and how dem build block-based solution to make computer vision tasks available to everybody through robot. Do some research about other projects like this wey dey help new learners start for this field.

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Review & Self Study

Read more about optical flow [for this great tutorial](https://learnopencv.com/optical-flow-in-opencv/).

## [Assignment](lab/README.md)

For this lab, you go use video wey get simple gestures, and your aim na to extract upward/downward/left/right movements with optical flow.

<img src="../../../../../translated_images/pcm/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->