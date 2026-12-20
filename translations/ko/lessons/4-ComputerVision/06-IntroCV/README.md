# 컴퓨터 비전 소개

[컴퓨터 비전](https://wikipedia.org/wiki/Computer_vision) 은 디지털 이미지에 대한 고차원적인 이해를 컴퓨터가 얻도록 하는 것을 목표로 하는 분야입니다. 이는 꽤 폭넓은 정의인데, <em>이해</em> 에는 사진에서 사물을 찾는 것부터 (**객체 탐지**)무슨 일이 일어나고 있는지 이해하는 것, 즉 (**이벤트 탐지**)부터 사진을 텍스트로 설명하거나 장면을 3D로 재구성하는 것까지 다양한 작업이 포함될 수 있습니다. 사람 이미지와 관련된 특수 작업도 있습니다. 예를 들면 나이와 감정 추정, 얼굴 탐지 및 식별, 3D 자세 추정 등이 있습니다.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/11)

컴퓨터 비전의 가장 간단한 작업 중 하나는 **이미지 분류**.

입니다. 컴퓨터 비전은 흔히 AI의 한 분야로 여겨집니다. 오늘날 대부분의 컴퓨터 비전 작업은 신경망을 사용해 해결합니다. 컴퓨터 비전에 사용되는 특수한 유형의 신경망인 [합성곱 신경망](../07-ConvNets/README.md)에 대해 이 절 전반에 걸쳐 자세히 알아보겠습니다.

하지만 이미지를 신경망에 입력하기 전에, 많은 경우 이미지의 품질을 높이기 위해 몇 가지 알고리즘 기법을 사용하는 것이 좋습니다.

이미지 처리를 위한 Python 라이브러리로는 다음과 같은 것들이 있습니다.

* **[imageio](https://imageio.readthedocs.io/en/stable/)** 를 사용하면/다양한 형식의 이미지를 읽고 쓸 수 있습니다. 또한 비디오 프레임을 이미지로 변환하는 데 유용한 도구인 ffmpeg도 지원합니다.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (PIL이라고도 함) 은 좀 더 강력하며, 모핑, 팔레트 조정 등의 이미지 조작 기능도 지원합니다.
* **[OpenCV](https://opencv.org/)** 는 C++로 작성된 강력한 이미지 처리 라이브러리로, 이미지 처리의 <em>사실상의</em> 표준이 되었습니다. 사용하기 편리한 Python 인터페이스도 제공합니다.
* **[dlib](http://dlib.net/)** 은 컴퓨터 비전 알고리즘을 비롯해 여러 머신러닝 알고리즘을 구현한 C++ 라이브러리입니다. Python 인터페이스도 제공하며, 얼굴 및 얼굴 랜드마크 탐지와 같은 까다로운 작업에 사용할 수 있습니다.

## OpenCV

[OpenCV](https://opencv.org/) 은 <em>사실상의</em> 이미지 처리 표준으로 여겨집니다. C++로 구현된 유용한 알고리즘이 많이 포함되어 있습니다. Python에서도 OpenCV를 호출할 수 있습니다.

OpenCV를 배우기 좋은 곳은 [이 Learn OpenCV 강좌](https://learnopencv.com/getting-started-with-opencv/)입니다. 이 교육 과정의 목표는 OpenCV를 배우는 것이 아니라, OpenCV를 어떤 상황에서 어떻게 사용할 수 있는지 몇 가지 예를 보여주는 것입니다.

### 이미지 불러오기

Python에서는 이미지를 NumPy 배열로 편리하게 표현할 수 있습니다. 예를 들어 크기가 320x200픽셀인 그레이스케일 이미지는 200x320 배열에 저장되고, 같은 크기의 컬러 이미지는 200x320x3 형태를 갖습니다 (세 가지 컬러 채널을 기준으로). 이미지를 불러오려면 다음 코드를 사용할 수 있습니다.

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

전통적으로 OpenCV는 BGR (파랑-초록-빨강) 인코딩을 컬러 이미지에 사용하지만, 나머지 Python 도구는 더 일반적인 RGB (빨강-초록-파랑)인코딩을 사용합니다. 이미지가 올바른 색상으로 보이게 하려면 NumPy 배열의 차원 순서를 바꾸거나 OpenCV 함수를 호출해 RGB 색 공간으로 변환해야 합니다.

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

같은 `cvtColor` 함수를 사용해 이미지를 그레이스케일이나 HSV (색조-채도-명도) 색 공간으로 변환하는 등 다른 색 공간 변환도 수행할 수 있습니다.

OpenCV를 사용해 비디오를 프레임 단위로 불러올 수도 있습니다. 예시는 실습의 [OpenCV 노트북](OpenCV.ipynb).

### 에 나와 있습니다.

이미지를 신경망에 입력하기 전에 몇 가지 전처리 단계를 적용할 수 있습니다. OpenCV로 할 수 있는 작업은 다양하며, 다음과 같은 것들이 있습니다.

* **크기 조정** 을 사용해 `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **블러 처리** 를 사용해 `im = cv2.medianBlur(im,3)` 또는 `im = cv2.GaussianBlur(im, (3,3), 0)`
* 이미지의 **밝기와 대비** 는 NumPy 배열을 조작해 변경할 수 있습니다. 그 방법은 [이 Stackoverflow 설명](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* 에 나와 있습니다. [임계값 처리](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) 를 `cv2.threshold`/`cv2.adaptiveThreshold` 함수를 호출해 수행할 수 있으며, 이는 밝기나 대비를 조정하는 것보다 더 적합한 경우가 많습니다.
* 다양한 [변환](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) 을 이미지에 적용할 수 있습니다.
    - **[아핀 변환](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** 은 이미지에서 세 점의 원본 위치와 대상 위치를 알고 있을 때 회전, 크기 조정, 기울이기를 함께 적용하는 데 유용합니다. 아핀 변환은 평행선을 평행하게 유지합니다.
    - **[원근 변환](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** 은 이미지에서 네 점의 원본 위치와 대상 위치를 알고 있을 때 유용합니다. 예를 들어 스마트폰 카메라로 비스듬한 각도에서 직사각형 문서를 촬영한 뒤, 문서 자체를 직사각형 이미지로 만들고 싶을 때 사용할 수 있습니다.
* 광학 흐름을 사용해 이미지 내 움직임을 이해하기 **[광학 흐름](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## 컴퓨터 비전 활용 사례

저희의 [OpenCV 노트북](OpenCV.ipynb)에서는 컴퓨터 비전을 사용해 특정 작업을 수행하는 몇 가지 사례를 소개합니다.

* **점자책 사진 전처리**. 임계값 처리, 특징점 탐지, 원근 변환 및 NumPy 조작을 사용해 개별 점자 기호를 분리한 다음 신경망으로 분류하는 방법을 살펴봅니다.

![점자 이미지](../../../../../translated_images/ko/braille.341962ff76b1bd70.webp) | ![전처리된 점자 이미지](../../../../../translated_images/ko/braille-result.46530fea020b03c7.webp) | ![점자 기호](../../../../../translated_images/ko/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> 이미지 출처: [OpenCV.ipynb](OpenCV.ipynb)

* **프레임 차이를 사용해 비디오에서 움직임 탐지하기**. 카메라가 고정되어 있다면 카메라 영상의 연속된 프레임은 서로 상당히 비슷해야 합니다. 프레임은 배열로 표현되므로, 연속된 두 프레임의 배열을 빼기만 해도 픽셀 차이를 구할 수 있습니다. 정지된 프레임에서는 그 차이가 작고, 이미지에서 상당한 움직임이 발생하면 커집니다.

![비디오 프레임과 프레임 차이 이미지](../../../../../translated_images/ko/frame-difference.706f805491a0883c.webp)

> 이미지 출처: [OpenCV.ipynb](OpenCV.ipynb)

* **광학 흐름을 사용해 움직임 탐지하기**. [광학 흐름](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) 을 사용하면 비디오 프레임에서 개별 픽셀이 어떻게 움직이는지 파악할 수 있습니다. 광학 흐름에는 두 가지 유형이 있습니다.

   - **조밀 광학 흐름** 은 각 픽셀의 이동 방향을 나타내는 벡터 필드를 계산합니다.
   - **희소 광학 흐름** 은 이미지에서 몇 가지 특징적인 지점을 선택하는 방식입니다. (예: 가장자리)를 선택하고, 프레임마다 이 지점의 궤적을 추적합니다.

![광학 흐름 이미지](../../../../../translated_images/ko/optical.1f4a94464579a83a.webp)

> 이미지 출처: [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ 예제 노트북: OpenCV [OpenCV를 직접 사용해 보기](OpenCV.ipynb)

OpenCV 노트북을 살펴보며 [OpenCV 노트북](OpenCV.ipynb)

## 실험해 봅시다.

움직임 탐지나 손가락 끝 탐지처럼 비교적 복잡한 작업도 컴퓨터 비전만으로 해결할 수 있는 경우가 있습니다. 따라서 컴퓨터 비전의 기본 기법과 OpenCV 같은 라이브러리로 할 수 있는 일을 알아두면 매우 유용합니다.

## 🚀 도전 과제

AI 쇼에서 소개한 Cortic Tigers 프로젝트와, 로봇을 통해 컴퓨터 비전 작업을 대중화하기 위해 블록 기반 솔루션을 만든 방법을 알아보려면 [이 동영상](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) 을 시청하세요. 이 분야에 입문하는 학습자를 돕는 비슷한 프로젝트를 찾아 조사해 보세요.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## 복습 및 자기 학습

광학 흐름에 대해 더 읽어보려면 [이 훌륭한 튜토리얼](https://learnopencv.com/optical-flow-in-opencv/).

## [과제](lab/README.md)

이번 실습에서는 간단한 제스처를 담은 비디오를 사용합니다. 목표는 광학 흐름을 이용해 위쪽 움직임과/아래쪽/왼쪽/오른쪽 움직임을 추출하는 것입니다.

<img src="../../../../../translated_images/ko/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->