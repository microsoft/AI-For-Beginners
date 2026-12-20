# 분할

이미지에서 객체의 위치를 찾기 위해 객체의 *경계 상자를 예측하는 객체 탐지를 이전에 배웠습니다.*. 하지만 어떤 작업에서는 경계 상자뿐 아니라 객체의 위치를 더 정밀하게 파악해야 합니다. 이 작업을  <strong>분할</strong>.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/23)

분할은 **픽셀 분류**, 로 볼 수 있지만, <strong>각</strong> 이미지의 픽셀마다 클래스를 예측해야 합니다 (<em>배경</em> 도 클래스 중 하나입니다). 분할 알고리즘에는 크게 두 가지가 있습니다.

* **의미론적 분할** 은 픽셀의 클래스만 알려 주며, 같은 클래스에 속한 서로 다른 객체를 구별하지 않습니다
* **인스턴스 분할** 은 클래스를 서로 다른 인스턴스로 나눕니다.

예를 들어 인스턴스 분할에서는 이 양들이 서로 다른 객체이지만, 의미론적 분할에서는 모든 양이 하나의 클래스로 표현됩니다.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/ko/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> 이미지 출처: [이 블로그 게시물](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

분할을 위한 신경망 아키텍처는 다양하지만, 모두 같은 구조를 가지고 있습니다. 어느 정도는 이전에 배운 오토인코더와 비슷하지만, 원본 이미지를 분해하는 대신 목표는 <strong>마스크</strong>. 를 만드는 것입니다. 따라서 분할 네트워크는 다음과 같은 부분으로 구성됩니다.

* <strong>인코더</strong> 는 입력 이미지에서 특징을 추출합니다
* <strong>디코더</strong> 는 이러한 특징을 **마스크 이미지**, 로 변환하며, 마스크 이미지의 크기는 입력과 같고 채널 수는 클래스 수에 해당합니다.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/ko/segm.92442f2cb42ff4fa.webp" width="80%">

> 이미지 출처: [이 논문](https://arxiv.org/pdf/2001.05566.pdf)

분할에 사용되는 손실 함수에 대해서도 특히 언급해야 합니다. 일반적인 오토인코더를 사용할 때는 두 이미지 간의 유사도를 측정해야 하며, 이때 평균 제곱 오차 (MSE) 를 사용할 수 있습니다. 분할에서는 타깃 마스크 이미지의 각 픽셀이 클래스 번호를 나타내며, 이 번호는 (세 번째 차원을 따라 원-핫 인코딩됩니다). 따라서 분류에 특화된 손실 함수인 교차 엔트로피 손실을 사용하고, 모든 픽셀에 대해 평균을 구해야 합니다. 마스크가 이진인 경우에는 **이진 교차 엔트로피 손실** (BCE) 을 사용합니다.

> ✅ 원-핫 인코딩은 클래스 레이블을 클래스 수와 같은 길이의 벡터로 인코딩하는 방법입니다. 다음을 살펴보세요: [이 문서](https://datagy.io/sklearn-one-hot-encode/) 에서 이 기법을 자세히 알아볼 수 있습니다.

## 의료 영상 분할

이번 강의에서는 네트워크를 학습시켜 의료 영상에서 사람의 모반 (점이라고도 함) 을 인식하는 분할을 살펴봅니다. 이미지 출처는 PH² 피부경 이미지 데이터베이스이며, 이 데이터베이스는 [Mendonça와 동료들이 2013년에 발표한 논문](https://doi.org/10.1109/EMBC.2013.6610779). 이전 아카이브 링크는 사용할 수 없으며, 현재 승인된 다운로드 경로와 이용 약관은 확인되지 않았습니다. 진행하기 전에 두 노트북 중 하나에 있는 데이터 세트 설정 안내를 확인하세요. 이 데이터 세트에는 세 가지 클래스, 즉 일반 모반, 비정형 모반, 흑색종에 해당하는 이미지가 200개 있습니다. 모든 이미지에는 해당 모반의 윤곽을 표시하는 <strong>마스크</strong> 도 포함되어 있습니다.

> ✅ 이 기법은 이러한 유형의 의료 영상에 특히 적합합니다. 그 밖에 어떤 실제 응용 분야를 생각해 볼 수 있을까요?

<img alt="navi" src="../../../../../translated_images/ko/navi.2f20b727910110ea.webp"/>

> PH<sup>2</sup> 데이터베이스에서 가져온 이미지

배경에서 모반을 분할하는 모델을 학습시킵니다.

## ✍️ 연습: 의미론적 분할

아래 노트북을 열어 다양한 의미론적 분할 아키텍처를 자세히 알아보고, 이를 직접 다뤄 보며 실제 작동 모습을 확인하세요.

* [Semantic Segmentation Pytorch](SemanticSegmentationPytorch.ipynb)
* [Semantic Segmentation TensorFlow](SemanticSegmentationTF.ipynb)

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## 결론

분할은 경계 상자를 넘어 픽셀 수준에서 분류하는 매우 강력한 이미지 처리 기법입니다. 의료 영상을 비롯한 다양한 분야에서 사용됩니다.

## 🚀 도전 과제

신체 분할은 사람 이미지에서 수행할 수 있는 일반적인 작업 중 하나입니다. 그 밖의 중요한 작업으로는 **골격 감지** 및 **포즈 감지**. 를 사용해 보세요 [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) 라이브러리에서 포즈 감지가 어떻게 활용되는지 확인해 보세요.

## 복습 및 자기 학습

이 [위키백과 문서](https://wikipedia.org/wiki/Image_segmentation) 에서는 이 기법의 다양한 응용 분야를 잘 개괄합니다. 이 분야의 인스턴스 분할과 파놉틱 분할 하위 영역에 대해서도 직접 더 알아보세요.

## [과제](lab/README.md)

이 실습에서는 다음을 사용해 **인체 분할** 을 시도해 보세요: [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) (Kaggle 제공).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->