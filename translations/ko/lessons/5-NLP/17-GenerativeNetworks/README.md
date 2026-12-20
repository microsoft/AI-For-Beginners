# 생성형 네트워크

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/33)

순환 신경망 (RNN) 및 장단기 메모리 셀과 같은 게이트 셀 변형 (LSTM) 및 게이트 순환 유닛 (GRU) 은 단어 순서를 학습하고 시퀀스에서 다음 단어를 예측할 수 있으므로 언어 모델링 메커니즘을 제공했습니다. 이를 통해 RNN을 **생성 작업**, 일반적인 텍스트 생성, 기계 번역, 심지어 이미지 캡션 생성과 같은 작업에 활용할 수 있습니다.

> ✅ 입력하면서 텍스트 자동 완성처럼 생성 작업의 혜택을 누린 순간들을 떠올려 보세요. 자주 사용하는 애플리케이션을 조사해 RNN을 활용하는지 알아보세요.

이전 단원에서 살펴본 RNN 아키텍처에서는 각 RNN 유닛이 다음 은닉 상태를 출력했습니다. 하지만 각 순환 유닛에 출력 하나를 더 추가하면 <strong>시퀀스</strong> (원래 시퀀스와 길이가 같은). 또한 각 단계에서 입력을 받지 않고 초기 상태 벡터만 받아 출력 시퀀스를 생성하는 RNN 유닛을 사용할 수도 있습니다.

이를 통해 아래 그림과 같은 다양한 신경망 아키텍처를 구성할 수 있습니다.

![일반적인 순환 신경망 패턴을 보여 주는 이미지.](../../../../../translated_images/ko/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> 블로그 게시물 이미지 [순환 신경망의 놀라운 효과](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) 작성자: [Andrej Karpaty](http://karpathy.github.io/)

* <strong>일대일</strong> 은 입력 하나와 출력 하나를 사용하는 전통적인 신경망입니다
* <strong>일대다</strong> 는 입력값 하나를 받아 출력값 시퀀스를 생성하는 생성형 아키텍처입니다. 예를 들어 **이미지 캡션 생성** 네트워크를 학습시켜 그림에 대한 텍스트 설명을 생성하려면 그림을 입력으로 받아 CNN에 통과시켜 은닉 상태를 얻은 다음, 순환 체인을 통해 캡션을 단어 단위로 생성할 수 있습니다
* <strong>다대일</strong> 은 이전 단원에서 설명한 텍스트 분류와 같은 RNN 아키텍처에 해당합니다
* <strong>다대다</strong>, 또는 **시퀀스-투-시퀀스** 는 다음과 같은 작업에 해당합니다 **기계 번역**, 에서는 첫 번째 RNN이 입력 시퀀스의 모든 정보를 은닉 상태에 모으고, 다른 RNN 체인이 이 상태를 출력 시퀀스로 펼칩니다.

이 단원에서는 텍스트를 생성하는 데 도움이 되는 간단한 생성 모델에 중점을 둡니다. 단순화를 위해 문자 단위 토큰화를 사용합니다.

이 RNN을 학습시켜 텍스트를 단계별로 생성해 보겠습니다. 각 단계에서 길이가 `nchars`인 문자 시퀀스를 입력하고, 각 입력 문자에 대해 다음 출력 문자를 생성하도록 네트워크에 요청합니다:

!['HELLO'라는 단어를 생성하는 RNN의 예를 보여 주는 이미지.](../../../../../translated_images/ko/rnn-generate.56c54afb52f9781d.webp)

텍스트를 생성할 때 (추론 중)에는 먼저 <strong>프롬프트</strong>, 를 RNN 셀에 입력해 중간 상태를 생성한 다음, 이 상태에서 생성을 시작합니다. 한 번에 문자 하나씩 생성하고, 상태와 생성된 문자를 다음 RNN 셀에 전달해 다음 문자를 생성합니다. 원하는 만큼의 문자를 생성할 때까지 이 과정을 반복합니다.

<img src="../../../../../translated_images/ko/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> 작성자가 만든 이미지

## ✍️ 연습 문제: 생성형 네트워크

다음 노트북에서 학습을 계속하세요:

* [PyTorch를 사용한 생성형 네트워크](GenerativePyTorch.ipynb)
* [TensorFlow를 사용한 생성형 네트워크](GenerativeTF.ipynb)

## 소프트 텍스트 생성과 온도

각 RNN 셀의 출력은 문자에 대한 확률 분포입니다. 생성된 텍스트의 다음 문자로 항상 확률이 가장 높은 문자를 선택하면, 이 예시처럼 텍스트가 같은 문자 시퀀스 사이를 계속 맴돌 수 있습니다:

```
today of the second the company and a second the company ...
```

하지만 다음 문자의 확률 분포를 살펴보면, 확률이 가장 높은 몇 개 문자의 차이가 크지 않을 수 있습니다. 예를 들어 한 문자의 확률은 0.2이고 다른 문자는 0.19일 수 있습니다. 시퀀스에서 다음 문자를 찾을 때 '*play*', 다음 문자는 공백일 수도 있고 **e** (예를 들어 단어 *player*).

이를 통해 확률이 더 높다는 이유만으로 해당 문자를 선택하는 것이 항상 "공정한" 것은 아니라는 결론을 내릴 수 있습니다. 두 번째로 확률이 높은 문자를 선택해도 의미 있는 텍스트가 만들어질 수 있기 때문입니다. 대신 <strong>샘플링하여</strong> 네트워크 출력이 제공하는 확률 분포에서 문자를 선택하는 편이 낫습니다. 또한 매개변수인 <strong>온도</strong>, 를 사용해 확률 분포를 더 평탄하게 만들어 무작위성을 높이거나, 확률이 가장 높은 문자에 더 집중하도록 분포를 더 가파르게 만들 수 있습니다.

위에 링크된 노트북에서 이 소프트 텍스트 생성이 어떻게 구현되는지 살펴보세요.

## 결론

텍스트 생성 자체도 유용하지만, 주요 이점은 RNN을 사용해 초기 특성 벡터로부터 텍스트를 생성할 수 있다는 점입니다. 예를 들어 텍스트 생성은 기계 번역의 일부로 활용됩니다 (시퀀스-투-시퀀스에서는 이때 상태 벡터가 <em>인코더</em> 에서 생성되어 번역된 메시지를 생성하거나 <em>디코딩하여</em> 번역된 메시지)를 만들거나 이미지의 텍스트 설명을 생성하는 데 사용됩니다 (이 경우 특성 벡터는 CNN 추출기에서 얻습니다).

## 🚀 도전 과제

이 주제에 관한 Microsoft Learn 강의를 수강해 보세요

* 다음을 사용한 텍스트 생성: [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## 복습 및 자기 주도 학습

지식을 넓히는 데 도움이 될 만한 글을 소개합니다

* Markov Chain, LSTM 및 GPT-2를 사용한 다양한 텍스트 생성 방법: [블로그 게시물](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* 다음에서 제공하는 텍스트 생성 예제: [Keras 문서](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [과제](lab/README.md)

문자 단위로 텍스트를 생성하는 방법을 살펴보았습니다. 실습에서는 단어 단위 텍스트 생성을 탐구합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->