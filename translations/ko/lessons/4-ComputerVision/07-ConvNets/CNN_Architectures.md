# 잘 알려진 CNN 아키텍처

### VGG-16

VGG-16은 2014년 ImageNet 상위 5개 분류에서 92.7%의 정확도를 달성한 네트워크입니다. 다음과 같은 계층 구조를 갖습니다:

![ImageNet 계층](../../../../../translated_images/ko/vgg-16-arch1.d901a5583b3a51ba.webp)

보시다시피 VGG는 합성곱-풀링 계층이 차례로 이어지는 전통적인 피라미드 아키텍처를 따릅니다.

![ImageNet 피라미드](../../../../../translated_images/ko/vgg-16-arch.64ff2137f50dd49f.webp)

> 이미지 출처: [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet은 2015년 Microsoft Research가 제안한 모델 계열입니다. ResNet의 핵심 아이디어는 **잔차 블록**:

<img src="../../../../../translated_images/ko/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> 이미지 출처: [이 논문](https://arxiv.org/pdf/1512.03385.pdf)

항등 전달 경로를 사용하는 이유는 계층이 예측하도록 하기 위해서입니다: <strong>차이</strong> 이전 계층의 결과와 잔차 블록의 출력 사이의 차이—그래서 이름이 <em>잔차</em>. 인 블록은 학습하기가 훨씬 쉽고, 이러한 블록을 많이 쌓아 매우 깊은 네트워크를 만들 수 있습니다 ((가장 일반적인 변형은 ResNet-50, ResNet-101, ResNet-152이며, 숫자는 계층 수를 나타냅니다)).

이 네트워크를 데이터셋에 맞춰 복잡도를 조정할 수 있는 네트워크라고 생각할 수도 있습니다. 네트워크 학습을 시작할 때는 가중치 값이 작아서 대부분의 신호가 항등 전달 계층을 통과합니다. 학습이 진행되어 가중치가 커지면 네트워크 매개변수의 중요성이 커지고, 네트워크는 학습 이미지를 올바르게 분류하는 데 필요한 표현력을 갖추도록 조정됩니다.

### Google Inception

Google Inception 아키텍처는 이 아이디어를 한 단계 더 발전시켜, 각 네트워크 계층을 여러 경로의 조합으로 구성합니다:

<img src="../../../../../translated_images/ko/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> 이미지 출처: [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

여기서는 1x1 합성곱의 역할을 강조할 필요가 있습니다. 처음에는 이 연산이 이해되지 않을 수 있습니다. 왜 이미지에 1x1 필터를 적용해야 할까요? 하지만 합성곱 필터는 여러 깊이 채널에도 적용된다는 점을 기억해야 합니다 ((처음에는 RGB 색상, 이후 계층에서는 서로 다른 필터를 위한 채널)), 그리고 1x1 합성곱은 서로 다른 학습 가능한 가중치를 사용해 이러한 입력 채널을 함께 혼합합니다. 또한 이를 다운샘플링으로 볼 수도 있습니다 (풀링) 을 채널 차원에 적용하는 것으로 말입니다.

여기 [유용한 블로그 게시물](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) 이 있으며, [원 논문](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet은 크기를 줄인 모델 계열로, 모바일 기기에 적합합니다. 리소스가 부족하고 정확도를 조금 희생할 수 있다면 이 모델을 사용하세요. 이 모델의 핵심 아이디어는 이른바 **깊이별 분리 합성곱**, 이며, 이를 통해 합성곱 필터를 공간 합성곱과 깊이 채널에 적용하는 1x1 합성곱의 조합으로 나타낼 수 있습니다. 이 방식은 매개변수 수를 크게 줄여 네트워크 크기를 작게 만들고, 더 적은 데이터로도 학습하기 쉽게 합니다.

여기 [MobileNet에 관한 유용한 블로그 게시물](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## 결론

이번 단원에서는 컴퓨터 비전 신경망의 핵심 개념인 합성곱 신경망을 배웠습니다. 이미지 분류, 객체 탐지, 심지어 이미지 생성 네트워크를 구동하는 실제 아키텍처도 계층이 더 많고 몇 가지 학습 기법이 추가되었을 뿐, 모두 CNN을 기반으로 합니다.

## 🚀 도전 과제

함께 제공되는 노트북의 하단에는 더 높은 정확도를 얻는 방법에 관한 설명이 있습니다. 실험을 진행해 정확도를 더 높일 수 있는지 확인해 보세요.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## 복습 및 자기 학습

CNN은 컴퓨터 비전 작업에 가장 자주 사용되지만, 고정 크기 패턴을 추출하는 데도 대체로 효과적입니다. 예를 들어 소리를 다룰 때도 오디오 신호에서 특정 패턴을 찾기 위해 CNN을 사용할 수 있으며, 이 경우 필터는 1차원이어야 합니다 (그리고 이 CNN을 1D-CNN이라고 부릅니다). 또한 비디오에서 특정 사건이 발생하는 경우처럼 다차원 공간에서 특징을 추출하기 위해 3D-CNN을 사용하기도 합니다. CNN은 시간에 따라 변하는 특징의 특정 패턴을 포착할 수 있습니다. CNN으로 수행할 수 있는 다른 작업에 대해 복습하고 자기 학습을 진행해 보세요.

## [과제](lab/README.md)

이 실습에서는 고양이와 개의 다양한 품종을 분류해야 합니다. 이 이미지는 MNIST 데이터셋보다 복잡하고 차원도 높으며, 클래스가 10개가 넘습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->