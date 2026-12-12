# 신경망 소개

![낙서로 표현한 신경망 입문 콘텐츠 요약](../../../../translated_images/ko/ai-neuralnetworks.1c687ae40bc86e83.webp)

서론에서 논의했듯이, 지능을 구현하는 방법 중 하나는 **컴퓨터 모델** 또는 **인공 두뇌를 학습시키는 것입니다**. 20세기 중반부터 연구자들은 다양한 수학적 모델을 시도했고, 최근 들어 이 접근법이 매우 성공적임이 입증되었습니다. 뇌를 모방한 이러한 수학적 모델을 **신경망이라고 부릅니다**.

> 신경망은 때때로 *인공 신경망*, 이라고도 부르는데, 실제 뉴런으로 이루어진 네트워크가 아니라 모델을 가리킨다는 점을 나타내기 위해서입니다.

## 기계 학습

신경망은 다음과 같은 더 큰 분야의 일부입니다 **기계 학습**, 이 분야의 목표는 데이터를 사용해 문제를 해결할 수 있는 컴퓨터 모델을 학습시키는 것입니다. 기계 학습은 인공지능의 큰 부분을 차지하지만, 이 커리큘럼에서는 전통적인 기계 학습을 다루지 않습니다.

> 별도로 마련된 **[초보자를 위한 기계 학습](http://github.com/microsoft/ml-for-beginners)** 커리큘럼을 방문해 전통적인 기계 학습에 대해 더 알아보세요.

기계 학습에서는 예제 데이터 세트가 있다고 가정합니다. **X**, 그리고 이에 대응하는 출력값 **Y**. 예제는 흔히 다음으로 이루어진 N차원 벡터입니다. <strong>특성</strong>, 출력값은 <strong>레이블</strong>.

가장 흔한 두 가지 기계 학습 문제를 살펴보겠습니다.

* <strong>분류</strong>, 입력 객체를 두 개 이상의 클래스로 분류해야 하는 문제입니다.
* <strong>회귀</strong>, 각 입력 샘플에 대해 숫자 값을 예측해야 하는 문제입니다.

> 입력과 출력을 텐서로 나타내면, 입력 데이터 세트는 크기가 M&times;N인 행렬입니다. 여기서 M은 샘플 수이고 N은 특성 수입니다. 출력 레이블 Y는 크기가 M인 벡터입니다.

이 커리큘럼에서는 신경망 모델에만 초점을 맞춥니다.

## 뉴런 모델

생물학을 통해 우리 뇌가 신경 세포 (뉴런)로 이루어져 있으며, 각 세포에는 여러 개의 '입력'인 (수상돌기) 와 하나의 '출력'인 (축삭)이 있다는 것을 알고 있습니다. 수상돌기와 축삭은 모두 전기 신호를 전달할 수 있으며, 시냅스로 알려진 이들 사이의 연결은 신경전달물질에 의해 조절되어 전도도가 다양하게 나타날 수 있습니다.

![뉴런 모델](../../../../translated_images/ko/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![뉴런 모델](../../../../translated_images/ko/artneuron.1a5daa88d20ebe6f.webp)
----|----
실제 뉴런 *([이미지](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) Wikipedia에서)* | 인공 뉴런 *(저자 제작 이미지)*

따라서 뉴런의 가장 단순한 수학적 모델에는 여러 입력 X<sub>1</sub>, ..., X<sub>N</sub> 과 출력 Y, 그리고 일련의 가중치 W<sub>1</sub>, ..., W<sub>N</sub>가 포함됩니다. 출력은 다음과 같이 계산됩니다.

<img src="../../../../translated_images/ko/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

여기서 f는 어떤 비선형 **활성화 함수**.

> 초기 뉴런 모델은 고전 논문 [신경 활동에 내재한 관념에 관한 논리적 계산](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) 에서 Warren McCullock과 Walter Pitts가 1943년에 설명했습니다. Donald Hebb는 저서 "[행동의 조직: 신경심리학적 이론](https://books.google.com/books?id=VNetYrB8EBoC)"에서 이러한 네트워크를 학습시키는 방법을 제안했습니다.

## 이 절에서

이 절에서는 다음 내용을 학습합니다.
* [퍼셉트론](03-Perceptron/README.md)두 클래스 분류를 위한 초기 신경망 모델 중 하나
* [다층 네트워크](04-OwnFramework/README.md) 함께 제공되는 노트북 [자체 프레임워크를 만드는 방법](04-OwnFramework/OwnFramework.ipynb)
* [신경망 프레임워크](05-Frameworks/README.md)다음 노트북과 함께 살펴봅니다: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) 및 [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [과적합](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->