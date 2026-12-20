# 합성곱 신경망

앞서 신경망은 이미지 처리에 매우 뛰어나며, 단층 퍼셉트론조차 MNIST 데이터 세트의 손글씨 숫자를 꽤 정확하게 인식할 수 있다는 점을 살펴보았습니다. 하지만 MNIST 데이터 세트는 매우 특별합니다. 모든 숫자가 이미지 중앙에 배치되어 있어 문제가 더 단순하기 때문입니다.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/13)

실생활에서는 이미지 속 정확한 위치와 관계없이 사진에 있는 사물을 인식할 수 있어야 합니다. 컴퓨터 비전은 일반적인 분류와 다릅니다. 사진에서 특정 사물을 찾으려 할 때 이미지 전체를 훑으며 특정한 <strong>패턴</strong> 과 그 조합을 찾기 때문입니다. 예를 들어 고양이를 찾을 때는 먼저 수염을 이룰 수 있는 수평선을 찾고, 수염의 특정한 조합을 통해 실제로 고양이 사진이라는 것을 알아낼 수 있습니다. 패턴의 상대적인 위치와 존재 여부가 중요하며, 이미지에서 정확히 어디에 위치하는지는 중요하지 않습니다.

패턴을 추출하기 위해 **합성곱 필터**. 를 사용하겠습니다. 아시다시피 이미지는 2차원 행렬 또는 색상 깊이를 가진 3차원 텐서로 표현됩니다. 필터를 적용한다는 것은 비교적 작은 **필터 커널** 행렬을 가져와 원본 이미지의 각 픽셀에 대해 주변 점들과의 가중 평균을 계산하는 것을 의미합니다. 이를 이미지 전체를 미끄러지듯 이동하면서 필터 커널 행렬의 가중치에 따라 모든 픽셀의 평균을 구하는 작은 창으로 볼 수 있습니다.

![수직 에지 필터](../../../../../translated_images/ko/filter-vert.b7148390ca0bc356.webp) | ![수평 에지 필터](../../../../../translated_images/ko/filter-horiz.59b80ed4feb946ef.webp)
----|----

> 이미지: Dmitry Soshnikov

예를 들어 MNIST 숫자에 3x3 수직 및 수평 에지 필터를 적용하면 원본 이미지에서 수직 및 수평 에지가 있는 부분을 강조해 (예: 높은 값) 표시할 수 있습니다. 따라서 이 두 필터를 사용해 에지를 '찾을' 수 있습니다. 이와 마찬가지로 다른 저수준 패턴을 찾는 다양한 필터를 설계할 수 있습니다.

<img src="../../../../../translated_images/ko/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> 이미지 출처: [Leung-Malik 필터 뱅크](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

하지만 패턴을 수동으로 추출하도록 필터를 설계할 수도 있지만, 네트워크가 패턴을 자동으로 학습하도록 설계할 수도 있습니다. 이것은 CNN의 핵심 아이디어 중 하나입니다.

## CNN의 핵심 아이디어

CNN은 다음과 같은 중요한 아이디어를 바탕으로 작동합니다.

* 합성곱 필터는 패턴을 추출할 수 있습니다
* 필터가 자동으로 학습되도록 네트워크를 설계할 수 있습니다
* 원본 이미지뿐 아니라 고수준 특징에서도 패턴을 찾는 데 같은 접근법을 사용할 수 있습니다. 따라서 CNN의 특징 추출은 저수준 픽셀 조합에서 시작해 그림의 여러 부분을 조합한 고수준 특징에 이르는 특징 계층 구조를 이룹니다.

![계층적 특징 추출](../../../../../translated_images/ko/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> 이미지 출처: [Hislop-Lynch의 논문](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), 을 바탕으로 한 [그들의 연구](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ 연습: 합성곱 신경망

관련 노트북을 풀어 보면서 합성곱 신경망의 작동 방식과 학습 가능한 필터를 구현하는 방법을 계속 살펴보겠습니다.

* [합성곱 신경망 - PyTorch](ConvNetsPyTorch.ipynb)
* [합성곱 신경망 - TensorFlow](ConvNetsTF.ipynb)

## 피라미드 구조

이미지 처리에 사용되는 대부분의 CNN은 이른바 피라미드 구조를 따릅니다. 원본 이미지에 적용되는 첫 번째 합성곱 계층에는 일반적으로 필터 수가 비교적 적으며 (8-16)서로 다른 픽셀 조합에 해당합니다. 예를 들어 가로/세로 획선이 있습니다. 다음 단계에서는 네트워크의 공간 차원을 줄이고 필터 수를 늘려 단순한 특징을 조합할 수 있는 경우를 더 많이 표현합니다. 각 계층을 거쳐 최종 분류기에 가까워질수록 이미지의 공간 차원은 줄어들고 필터 수는 늘어납니다.

예를 들어 2014년 ImageNet의 상위 5개 분류에서 92.7%의 정확도를 달성한 네트워크인 VGG-16의 구조를 살펴보겠습니다.

![ImageNet 계층](../../../../../translated_images/ko/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNet 피라미드](../../../../../translated_images/ko/vgg-16-arch.64ff2137f50dd49f.webp)

> 이미지 출처: [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## 가장 잘 알려진 CNN 아키텍처

[가장 잘 알려진 CNN 아키텍처에 대한 학습을 계속하세요](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->