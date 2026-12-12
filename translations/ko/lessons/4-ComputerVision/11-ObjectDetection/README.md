# 객체 탐지

지금까지 다룬 이미지 분류 모델은 이미지를 입력받아 MNIST 문제의 '숫자' 클래스와 같은 범주형 결과를 출력했습니다. 하지만 많은 경우 사진에 사물이 있다는 것만 아는 것으로는 충분하지 않습니다. 사물의 정확한 위치도 알아낼 수 있어야 합니다. 바로 이것이 **객체 탐지**.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![객체 탐지](../../../../../translated_images/ko/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> 이미지 출처: [YOLO v2 웹사이트](https://pjreddie.com/darknet/yolov2/)

## 객체 탐지에 대한 단순한 접근법

사진에서 고양이를 찾고 싶다고 가정해 봅시다. 객체 탐지를 아주 단순하게 접근하면 다음과 같습니다.

1. 사진을 여러 타일로 나눕니다
2. 각 타일에 이미지 분류를 실행합니다.
3. 활성화 값이 충분히 높은 타일에는 해당 객체가 있다고 간주할 수 있습니다.

![단순한 객체 탐지](../../../../../translated_images/ko/naive-detection.e7f1ba220ccd08c6.webp)

> *이미지 출처: [실습 노트북](ObjectDetection.ipynb)*

하지만 이 접근법은 객체의 바운딩 박스를 매우 부정확하게만 찾을 수 있어 이상적이지 않습니다. 위치를 더 정확하게 찾으려면 일종의 <strong>회귀</strong> 를 사용해 바운딩 박스의 좌표를 예측해야 합니다. 그러려면 특정 데이터 세트가 필요합니다.

## 객체 탐지를 위한 회귀

[이 블로그 게시물](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) 에서 도형 탐지를 쉽게 소개합니다.

## 객체 탐지를 위한 데이터 세트

이 작업에는 다음 데이터 세트를 사용할 수 있습니다.

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20개 클래스
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80개 클래스, 바운딩 박스 및 분할 마스크

![COCO](../../../../../translated_images/ko/coco-examples.71bc60380fa6cceb.webp)

## 객체 탐지 지표

### 교집합 대 합집합

이미지 분류에서는 알고리즘의 성능을 쉽게 측정할 수 있지만, 객체 탐지에서는 클래스가 올바른지와 추론된 바운딩 박스 위치가 얼마나 정확한지를 모두 측정해야 합니다. 후자를 위해 이른바 **교집합 대 합집합** (IoU)를 사용합니다. 이는 두 박스가 얼마나 (또는 임의의 두 영역이 얼마나) 겹치는지를 측정합니다.

![IoU](../../../../../translated_images/ko/iou_equation.9a4751d40fff4e11.webp)

> *그림 2, 출처: [IoU를 설명하는 훌륭한 블로그 게시물](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

개념은 간단합니다. 두 도형의 교집합 영역을 합집합 영역으로 나눕니다. 두 영역이 동일하면 IoU는 1이고, 전혀 겹치지 않으면 0입니다. 그 외의 경우에는 0과 1 사이의 값이 됩니다. 일반적으로 IoU가 특정 값보다 큰 바운딩 박스만 고려합니다.

### 평균 정밀도

특정 객체 클래스 $C$ 가 얼마나 잘 인식되는지 측정한다고 해 봅시다. 이를 측정하기 위해 **평균 정밀도** 지표를 사용하며, 다음과 같이 계산합니다.

1. 정밀도-재현율 곡선은 탐지 임계값에 따른 정확도를 보여줍니다 (0에서 1까지).
2. 임계값에 따라 이미지에서 탐지되는 객체 수가 달라지고, 정밀도와 재현율 값도 달라집니다.
3. 곡선은 다음과 같이 나타납니다.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *이미지 출처: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

특정 클래스 $C$ 의 평균 정밀도는 이 곡선 아래의 면적입니다. 더 정확히 말하면, 재현율 축을 일반적으로 10개 구간으로 나누고 각 지점의 정밀도를 평균합니다.

$$
AP = {1\over11}\합계_{i=0}^{10}\mbox{정밀도}(\mbox{재현율}={i\over10})
$$

### AP와 IoU

IoU가 특정 값보다 큰 탐지만 고려합니다. 예를 들어 PASCAL VOC 데이터 세트에서는 일반적으로 $\mbox{IoU 임계값} = 0.5$ 을 사용하고, COCO에서는 여러 $\mbox{IoU 임계값}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *이미지 출처: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### 평균 평균 정밀도 - mAP

객체 탐지의 주요 지표는 **평균 평균 정밀도**, 또는 **mAP**. 라고 합니다. 이는 모든 객체 클래스에 대한 평균 정밀도 값의 평균이며, 때로는 $\mbox{IoU 임계값}$도 평균에 포함합니다. 계산 과정에 대한 자세한 설명은 **mAP** 에 대해
[이 블로그 게시물](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)에서 확인할 수 있고, [여기에서 코드 예제를 볼 수 있습니다](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## 비최대 억제

탐지기는 보통 같은 객체에 대해 서로 겹치는 여러 박스를 예측합니다. 객체마다 박스 하나만 남기기 위해 거의 모든 탐지기는 마지막 단계에서 **비최대 억제** (NMS):

1. 박스를 신뢰도 점수순으로 정렬하고 가장 점수가 높은 박스를 남깁니다.
2. 남은 박스 중 보존된 박스와 임계값을 초과하는 IoU로 겹치는 박스는 모두 제거합니다 (예: 0.5) - 이 박스들은 같은 객체를 가리킬 가능성이 높습니다.
3. 남은 박스에 대해 이 과정을 반복합니다.

별도의 **점수 임계값** 을 사용하면 신뢰도가 낮은 박스를 제거할 수 있습니다. 이 두 매개변수는 함께 객체 누락과 오탐 간의 절충을 조정합니다. IoU, NMS, AP를 직접 구현해 볼 수 있습니다. 다음 [PyTorch 노트북](ObjectDetectionPyTorch.ipynb).

## 다양한 객체 탐지 접근법

객체 탐지 알고리즘은 크게 두 가지 유형으로 나뉩니다.

* **영역 제안 네트워크** (R-CNN, Fast R-CNN, Faster R-CNN). 핵심 아이디어는 **관심 영역** (ROI) 을 생성한 다음 그 영역에 CNN을 적용해 최대 활성화를 찾는 것입니다. ROI를 더 영리한 방법으로 생성한다는 점을 제외하면 단순한 접근법과 조금 비슷합니다. 이런 방법의 주요 단점 중 하나는 이미지에 CNN 분류기를 여러 차례 적용해야 하므로 속도가 느리다는 것입니다.
* **단일 패스** (YOLO, SSD, RetinaNet) 방식입니다. 이러한 아키텍처에서는 한 번의 패스로 클래스와 ROI를 모두 예측하도록 네트워크를 설계합니다.

### R-CNN: 영역 기반 CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) 은 [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) 를 사용해 ROI 영역의 계층 구조를 생성합니다. 그런 다음 이 영역을 CNN 특징 추출기와 SVM 분류기에 전달해 객체 클래스를 판별하고, 선형 회귀를 사용해 *바운딩 박스* 좌표를 판별합니다. [공식 논문](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/ko/rcnn1.cae407020dfb1d1f.webp)

> *van de Sande 외, ICCV’11의 이미지*

![RCNN-1](../../../../../translated_images/ko/rcnn2.2d9530bb83516484.webp)

> *이미지 출처: [이 블로그](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

이 접근법은 R-CNN과 비슷하지만, 합성곱 계층을 적용한 뒤에 영역을 정의합니다.

![FRCNN](../../../../../translated_images/ko/f-rcnn.3cda6d9bb4188875.webp)

> 이미지 출처: [공식 논문](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

이 접근법의 핵심 아이디어는 신경망을 사용해 ROI를 예측하는 것입니다. 이를 이른바 *영역 제안 네트워크*. [논문](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/ko/faster-rcnn.8d46c099b87ef30a.webp)

> 이미지 출처: [공식 논문](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: 영역 기반 완전 합성곱 네트워크

이 알고리즘은 Faster R-CNN보다도 빠릅니다. 핵심 아이디어는 다음과 같습니다.

1. ResNet-101을 사용해 특징을 추출합니다
1. 특징을 **위치 민감 점수 맵**. 으로 처리합니다. 각 객체는 $C$ 개 클래스에서 $k\x k$ 개 영역으로 나뉘며, 객체의 각 부분을 예측하도록 학습합니다.
1. 각각의 부분에 대해 $k\x k$ 개 영역의 모든 네트워크가 객체 클래스를 투표하며, 가장 많은 표를 받은 객체 클래스를 선택합니다.

![R-FCN 이미지](../../../../../translated_images/ko/r-fcn.13eb88158b99a3da.webp)

> 이미지 출처: [공식 논문](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO는 실시간으로 작동하는 단일 패스 알고리즘입니다. 핵심 아이디어는 다음과 같습니다.

 * 이미지를 $S\x S$ 개 영역으로 나눕니다
 * 각 영역에 대해 **CNN이** 예측합니다. $n$ 개의 가능한 객체와 *바운딩 박스* 좌표 및 <em>신뢰도</em>=*확률,* * IoU를 예측합니다.

 ![YOLO](../../../../../translated_images/ko/yolo.a2648ec82ee8bb4e.webp)

> 이미지 출처: [공식 논문](https://arxiv.org/abs/1506.02640)

### 기타 알고리즘

* RetinaNet: [공식 논문](https://arxiv.org/abs/1708.02002)
   - [Torchvision의 PyTorch 구현](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras 구현](https://github.com/fizyr/keras-retinanet)
   - [Keras Samples의 RetinaNet 객체 탐지](https://keras.io/examples/vision/retinanet/) 예제
* SSD (Single Shot Detector): [공식 논문](https://arxiv.org/abs/1512.02325)

### 최신 탐지기

객체 탐지는 빠르게 발전하는 분야이며, 위의 아키텍처는 오늘날 사용되는 모델의 기반입니다.

* 그 **YOLO** 계열은 최초 버전 이후로도 계속 발전해 왔습니다. (YOLOv2, v3, ... 및 현재 유지 관리되는 [Ultralytics YOLO](https://docs.ultralytics.com/) 모델이 있습니다). 이 모델은 실시간 애플리케이션에서 널리 사용되며, Python 코드 몇 줄만으로 쉽게 사용할 수 있습니다.
* **DETR** ([논문](https://arxiv.org/abs/2005.12872)) 은 트랜스포머를 사용해 고정된 크기의 <em>세트</em> 를 직접 예측하므로 NMS나 사람이 설계한 영역 제안이 필요하지 않습니다. 사전 학습된 DETR 모델은 [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) 라이브러리에서 사용할 수 있습니다.
* COCO로 학습한 사전 학습 Faster R-CNN, RetinaNet, SSD 및 기타 탐지기는 [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)에서 바로 사용할 수 있습니다. 실제로는 이런 모델을 시작점으로 삼아 자체 데이터에 맞게 미세 조정하는 경우가 많습니다.

## ✍️ 연습 문제: 객체 탐지

다음 노트북에서 학습을 이어가세요.

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - 타일 기반의 단순한 접근법과 Keras의 간단한 바운딩 박스 회귀 모델을 다룹니다.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - IoU, 비최대 억제 및 평균 정밀도를 처음부터 구현하고, 사전 학습된 객체 탐지기를 `torchvision` 사용해 실제 이미지를 처리합니다.

## 결론

이번 강의에서는 객체 탐지를 구현하는 여러 방법을 빠르게 살펴보았습니다!

## 🚀 도전 과제

YOLO에 관한 다음 글과 노트북을 읽고 직접 실습해 보세요.

* [좋은 블로그 게시물](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) 에서 YOLO를 설명합니다
 * [공식 사이트](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras 구현](https://github.com/experiencor/keras-yolo2), [단계별 노트북](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras 구현](https://github.com/experiencor/keras-yolo2), [단계별 노트북](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## 복습 및 자기 학습

* [객체 탐지](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana 작성
* [객체 탐지 알고리즘의 훌륭한 비교](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [객체 탐지를 위한 딥러닝 알고리즘 검토](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [기본 객체 탐지 알고리즘을 단계별로 소개](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [객체 탐지를 위한 Faster R-CNN의 Python 구현](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [과제: 객체 탐지](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->