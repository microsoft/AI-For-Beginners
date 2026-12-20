# 객체 탐지

지금까지 살펴본 이미지 분류 모델은 이미지를 입력받아 MNIST 문제의 ‘숫자’ 클래스처럼 범주형 결과를 출력했습니다. 하지만 많은 경우, 사진에 사물이 있다는 사실만 아는 것으로는 충분하지 않습니다. 사물의 정확한 위치도 파악하고 싶습니다. 이것이 바로 **객체 탐지**.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![객체 탐지](../../../../../translated_images/ko/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> 이미지 출처: [YOLO v2 웹사이트](https://pjreddie.com/darknet/yolov2/)

## 객체 탐지의 단순한 접근법

사진에서 고양이를 찾고 싶다고 가정해 보겠습니다. 객체 탐지에 대한 아주 단순한 접근법은 다음과 같습니다.

1. 사진을 여러 타일로 나눕니다
2. 각 타일에 이미지 분류를 적용합니다.
3. 활성화 값이 충분히 높은 타일에는 해당 객체가 있다고 볼 수 있습니다.

![단순한 객체 탐지](../../../../../translated_images/ko/naive-detection.e7f1ba220ccd08c6.webp)

> *이미지 출처: [연습 노트북](ObjectDetection.ipynb)*

하지만 이 접근법은 알고리즘이 객체의 경계 상자 위치를 매우 부정확하게만 찾을 수 있으므로 이상적이지 않습니다. 위치를 더 정확하게 찾으려면 일종의 <strong>회귀</strong> 를 사용해 경계 상자의 좌표를 예측해야 하며, 이를 위해서는 특수한 데이터셋이 필요합니다.

## 객체 탐지를 위한 회귀

[이 블로그 게시물](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) 은 도형 탐지에 대해 이해하기 쉽게 잘 소개합니다.

## 객체 탐지 데이터셋

이 작업에 사용할 수 있는 데이터셋은 다음과 같습니다.

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20개 클래스
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80개 클래스, 경계 상자 및 분할 마스크

![COCO](../../../../../translated_images/ko/coco-examples.71bc60380fa6cceb.webp)

## 객체 탐지 지표

### 교집합 대 합집합

이미지 분류에서는 알고리즘의 성능을 측정하기 쉽지만, 객체 탐지에서는 클래스의 정확성과 추론된 경계 상자 위치의 정밀도를 모두 측정해야 합니다. 후자의 경우 이른바 **교집합 대 합집합** (IoU)를 사용하며, 이는 두 상자가 얼마나 (또는 임의의 두 영역이 얼마나) 겹치는지를 측정합니다.

![IoU](../../../../../translated_images/ko/iou_equation.9a4751d40fff4e11.webp)

> *의 그림 2 [훌륭한 IoU 블로그 게시물](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

아이디어는 간단합니다. 두 도형이 교차하는 영역을 합집합 영역으로 나눕니다. 두 영역이 동일하면 IoU는 1이고, 완전히 분리되어 있으면 0입니다. 그 외의 경우에는 0과 1 사이의 값이 됩니다. 일반적으로 IoU가 특정 값보다 큰 경계 상자만 고려합니다.

### 평균 정밀도

주어진 객체 클래스 $C$ 를 얼마나 잘 인식하는지 측정한다고 가정해 보겠습니다. 이를 측정하기 위해 다음과 같이 계산되는 **평균 정밀도** 지표를 사용합니다.

1. 정밀도-재현율 곡선은 탐지 임계값에 따른 정확도를 보여 줍니다 (0에서 1까지).
2. 임계값에 따라 이미지에서 탐지되는 객체의 수와 정밀도 및 재현율 값이 달라집니다.
3. 곡선은 다음과 같이 나타납니다.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *이미지 출처: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

주어진 클래스의 평균 정밀도 $C$ 는 이 곡선 아래의 면적입니다. 좀 더 정확히 말하면, 일반적으로 재현율 축을 10개 구간으로 나누고 각 지점의 정밀도를 평균합니다.

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP와 IoU

IoU가 특정 값보다 큰 탐지만 고려합니다. 예를 들어 PASCAL VOC 데이터셋에서는 일반적으로 $\mbox{IoU 임계값} = 0.5$ 을 사용하고, COCO에서는 여러 $\mbox{IoU 임계값}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *이미지 출처: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### 평균 평균 정밀도 - mAP

객체 탐지의 주요 지표는 다음과 같습니다. **평균 평균 정밀도**, 또는 **mAP**. 이는 모든 객체 클래스에 대한 평균 정밀도 값의 평균이며, 경우에 따라 $\mbox{IoU 임계값}$에 대해서도 평균을 냅니다. 계산 과정에 대한 자세한 설명은 **mAP** 에서 확인할 수 있으며,
[이 블로그 게시물](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)뿐만 아니라 [코드 예제가 있는 이곳](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## 에서도 볼 수 있습니다.

탐지기는 보통 같은 객체에 대해 서로 겹치는 상자를 여러 개 예측합니다. 객체마다 상자 하나만 남기기 위해 거의 모든 탐지기는 마지막에 **비최대 억제** (NMS):

1. 상자를 신뢰도 점수순으로 정렬하고 가장 점수가 높은 상자를 남깁니다.
2. 남은 상자 중 보존된 상자와 IoU가 임계값보다 크게 겹치는 상자는 모두 제거합니다 (예: 0.5) - 이 상자들은 같은 객체를 나타낼 가능성이 큽니다.
3. 남은 상자에 대해 이 과정을 반복합니다.

별도의 **점수 임계값** 을 사용하면 신뢰도가 낮은 상자가 제거됩니다. 이 두 매개변수는 함께 객체 누락과 오탐 사이의 절충을 조정합니다. IoU, NMS, AP는 [PyTorch 노트북](ObjectDetectionPyTorch.ipynb).

## 에서 직접 구현할 수 있습니다.

객체 탐지 알고리즘은 크게 두 가지 유형으로 나뉩니다.

* **영역 제안 네트워크** (R-CNN, Fast R-CNN, Faster R-CNN). 핵심 아이디어는 **관심 영역** (ROI) 을 생성한 다음, 그 영역에 CNN을 적용해 최대 활성화를 찾는 것입니다. ROI를 더 영리한 방식으로 생성한다는 점을 제외하면 단순한 접근법과 다소 비슷합니다. 이러한 방법의 주요 단점 중 하나는 이미지에 대해 CNN 분류기를 여러 번 실행해야 하므로 느리다는 것입니다.
* <strong>원패스</strong> (YOLO, SSD, RetinaNet) 방식입니다. 이러한 아키텍처에서는 네트워크가 한 번의 처리로 클래스와 ROI를 모두 예측하도록 설계합니다.

### R-CNN: 영역 기반 CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) 은 [선택적 탐색](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) 을 사용해 계층적인 ROI 영역 구조를 생성합니다. 그런 다음 해당 영역을 CNN 특징 추출기와 SVM 분류기에 통과시켜 객체 클래스를 판별하고, 선형 회귀를 사용해 *경계 상자* 좌표를 구합니다. [공식 논문](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/ko/rcnn1.cae407020dfb1d1f.webp)

> *van de Sande 외 저자의 ICCV’11 논문 그림*

![RCNN-1](../../../../../translated_images/ko/rcnn2.2d9530bb83516484.webp)

> *이미지 출처: [이 블로그](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

이 접근법은 R-CNN과 비슷하지만, 합성곱 계층을 적용한 뒤에 영역을 정의합니다.

![FRCNN](../../../../../translated_images/ko/f-rcnn.3cda6d9bb4188875.webp)

> 이미지 출처: [공식 논문](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

이 접근법의 핵심 아이디어는 신경망을 사용해 ROI를 예측하는 것입니다. 이를 *영역 제안 네트워크*. [라고 합니다. 논문](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/ko/faster-rcnn.8d46c099b87ef30a.webp)

> 이미지 출처: [공식 논문](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: 영역 기반 완전 합성곱 네트워크

이 알고리즘은 Faster R-CNN보다도 빠릅니다. 핵심 아이디어는 다음과 같습니다.

1. ResNet-101을 사용해 특징을 추출합니다
1. 특징은 다음에 의해 처리됩니다. **위치 민감 점수 맵**. 각 객체를 $C$ 개 클래스에 대해 $k\곱하기 k개의$ 영역으로 나누고, 객체의 각 부분을 예측하도록 학습합니다.
1. 각 $k\곱하기 k개의$ 영역에 있는 부분마다 모든 네트워크가 객체 클래스에 투표하고, 투표수가 가장 많은 객체 클래스를 선택합니다.

![r-fcn 이미지](../../../../../translated_images/ko/r-fcn.13eb88158b99a3da.webp)

> 이미지 출처: [공식 논문](https://arxiv.org/abs/1605.06409)

### YOLO - 한 번만 보면 됩니다

YOLO는 실시간으로 작동하는 원패스 알고리즘입니다. 핵심 아이디어는 다음과 같습니다.

 * 이미지를 $S\곱하기 S개의$ 영역으로 나눕니다
 * 각 영역에 대해 **CNN이** 다음을 예측합니다. $n$ 개의 가능한 객체, *경계 상자* 좌표 및 <em>신뢰도</em>=<em>확률</em> * IoU.

 ![YOLO](../../../../../translated_images/ko/yolo.a2648ec82ee8bb4e.webp)

> 이미지 출처: [공식 논문](https://arxiv.org/abs/1506.02640)

### 기타 알고리즘

* RetinaNet: [공식 논문](https://arxiv.org/abs/1708.02002)
   - [Torchvision의 PyTorch 구현](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras 구현](https://github.com/fizyr/keras-retinanet) (역사적 자료이며 2023년 3월 이후 업데이트되지 않음)
   - [Keras Samples의 RetinaNet을 사용한 객체 탐지](https://keras.io/examples/vision/retinanet/) Keras Samples에서
* SSD (Single Shot Detector): [공식 논문](https://arxiv.org/abs/1512.02325)

### 최신 탐지기

객체 탐지는 빠르게 발전하는 분야이며, 앞서 소개한 아키텍처는 현재 사용되는 기술의 토대입니다.

* 그 **YOLO** 계열은 원래 버전 이후에도 계속 발전해 왔습니다 (YOLOv2, v3 등과 현재도 유지 관리되는 [Ultralytics YOLO](https://docs.ultralytics.com/) 모델). 이러한 모델은 실시간 애플리케이션에서 널리 사용되며, 몇 줄의 Python 코드만으로 쉽게 사용할 수 있습니다.
* **DETR** ([논문](https://arxiv.org/abs/2005.12872)) 은 트랜스포머를 사용해 고정 크기의 <em>집합</em> 으로 된 상자를 직접 예측하므로 NMS나 직접 설계한 영역 제안이 필요하지 않습니다. 사전 학습된 DETR 모델은 [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) 라이브러리에서 사용할 수 있습니다.
* COCO로 학습한 사전 학습 Faster R-CNN, RetinaNet, SSD 및 기타 탐지기는 [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)에서 바로 사용할 수 있습니다. 실제로는 이러한 모델로 시작해 자신의 데이터에 맞게 미세 조정하는 경우가 많습니다.

## ✍️ 연습: 객체 탐지

다음 노트북으로 학습을 이어가세요.

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - 타일 기반의 단순한 접근법과 Keras를 사용한 간단한 경계 상자 회귀 모델을 다룹니다.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - IoU, 비최대 억제, 평균 정밀도를 처음부터 구현하고 사전 학습된 객체 탐지기를 `torchvision` 실제 이미지에 적용합니다.

## 결론

이번 강의에서는 객체 탐지를 구현하는 다양한 방법을 빠르게 살펴보았습니다!

## 🚀 도전 과제

YOLO에 관한 다음 글과 노트북을 살펴보세요. 이 자료들은 역사적인 자료로, 원래의 YOLO와 YOLOv2를 다루며 2023년 이후 업데이트되지 않은 Keras 2 및 TensorFlow 1 시대의 코드를 사용합니다. 따라서 실행하기보다는 아이디어를 이해하는 데 활용하세요. 직접 탐지기를 사용해 보려면 사전 학습된 torchvision 모델을 사용하세요. [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) 또는 현재 유지 관리되는 [Ultralytics YOLO](https://docs.ultralytics.com/models/) 모델을 사용하세요.

* [좋은 블로그 게시물](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) YOLO를 설명하는 (2018)
 * [공식 사이트](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras 구현](https://github.com/experiencor/keras-yolo2) (역사적 자료이며 2023년 3월에 마지막으로 업데이트됨), [단계별 노트북](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras 구현](https://github.com/experiencor/keras-yolo2) (역사적 자료), [단계별 노트북](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## 복습 및 자기 주도 학습

* [객체 탐지](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana 저
* [객체 탐지 알고리즘 비교](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [객체 탐지를 위한 딥러닝 알고리즘 검토](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [기본 객체 탐지 알고리즘 단계별 소개](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [객체 탐지를 위한 Python 기반 Faster R-CNN 구현](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [과제: 객체 탐지](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->