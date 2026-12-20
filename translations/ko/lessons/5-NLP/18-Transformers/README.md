# 어텐션 메커니즘과 트랜스포머

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/35)

자연어 처리 분야에서 가장 중요한 문제 중 하나는 **기계 번역**, Google 번역과 같은 도구의 기반이 되는 필수 작업입니다. 이 섹션에서는 기계 번역, 또는 더 일반적으로 모든 *시퀀스-투-시퀀스* 작업 (이라고도 하는 **문장 변환**).

RNN에서는 시퀀스-투-시퀀스를 두 개의 순환 신경망으로 구현합니다. 한 신경망인 <strong>인코더</strong>, 는 입력 시퀀스를 하나의 은닉 상태로 압축하고, 다른 신경망인 <strong>디코더</strong>, 는 이 은닉 상태를 번역 결과로 펼칩니다. 이 접근 방식에는 몇 가지 문제가 있습니다.

* 인코더 신경망의 마지막 상태는 문장의 시작 부분을 기억하기 어려워 긴 문장에서 모델의 품질이 떨어집니다.
* 시퀀스의 모든 단어가 결과에 동일한 영향을 미칩니다. 하지만 실제로는 입력 시퀀스의 특정 단어가 다른 단어보다 시퀀스 출력에 더 큰 영향을 미치는 경우가 많습니다.

**어텐션 메커니즘은** RNN의 각 출력 예측에 대한 입력 벡터별 문맥적 영향을 가중하는 방법을 제공합니다. 이를 구현하는 방법은 입력 RNN과 출력 RNN의 중간 상태 사이에 바로 가기를 만드는 것입니다. 이렇게 하면 출력 기호 y<sub>t</sub>를 생성할 때 모든 입력 은닉 상태 h<sub>i</sub>를 서로 다른 가중치 계수 &alpha;<sub>t,i</sub>.

![인코더/디코더 모델과 덧셈형 어텐션 레이어를 보여 주는 이미지](../../../../../translated_images/ko/encoder-decoder-attention.7a726296894fb567.webp)

> 덧셈형 어텐션 메커니즘을 적용한 인코더-디코더 모델, 출처: [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), 인용 출처: [이 블로그 게시물](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

어텐션 행렬 {&alpha;<sub>i,j</sub>} 은 특정 입력 단어가 출력 시퀀스의 특정 단어를 생성하는 데 어느 정도 영향을 미치는지를 나타냅니다. 아래는 이러한 행렬의 예입니다.

![Bahdanau의 RNNsearch-50에서 찾은 정렬 예시 이미지 - arviz.org에서 가져옴](../../../../../translated_images/ko/bahdanau-fig3.09ba2d37f202a6af.webp)

> 그림 출처: [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (그림 3)

어텐션 메커니즘은 현재 또는 현재에 가까운 NLP 최첨단 기술의 상당 부분을 가능하게 합니다. 하지만 어텐션을 추가하면 모델 매개변수 수가 크게 늘어나 RNN의 확장성 문제가 발생했습니다. RNN 확장의 주요 제약 요인은 모델의 순환적 특성 때문에 학습을 배치 처리하고 병렬화하기 어렵다는 점입니다. RNN에서는 시퀀스의 각 요소를 순서대로 처리해야 하므로 쉽게 병렬화할 수 없습니다.

![인코더는 중국어 문자를 읽고, 디코더는 영어 문구 "Knowledge is power"를 생성합니다.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> 그림 출처: [Google 블로그](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

어텐션 메커니즘의 도입과 이러한 제약이 결합되면서 BERT부터 (2018) GPT 계열의 대규모 언어 모델에 이르기까지 오늘날 우리가 알고 사용하는 트랜스포머 모델이 탄생했습니다.

## 트랜스포머 모델

트랜스포머의 핵심 아이디어 중 하나는 RNN의 순차적 특성을 피하고 학습 중 병렬 처리가 가능한 모델을 만드는 것입니다. 이는 다음 두 가지 아이디어를 구현하여 달성합니다.

* 위치 인코딩
* RNN 대신 패턴을 포착하기 위해 셀프 어텐션 메커니즘을 사용합니다. (또는 CNN) (이것이 트랜스포머를 소개한 논문의 제목이 *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### 위치 인코딩/임베딩

위치 인코딩의 개념은 다음과 같습니다. 
1. RNN을 사용할 때는 토큰의 상대적 위치가 단계 수로 표현되므로, 이를 명시적으로 나타낼 필요가 없습니다. 
2. 하지만 어텐션으로 전환하면 시퀀스 내 토큰의 상대적 위치를 알아야 합니다. 
3. 위치 인코딩을 만들려면 토큰 시퀀스에 시퀀스 내 토큰 위치의 시퀀스를 더합니다. (즉, 0, 1, 2, ...와 같은 숫자 시퀀스입니다. 아래 그림에서는 1부터 세기 시작하지만, 같은 방식으로 작동합니다.).
4. 그런 다음 토큰 위치를 토큰 임베딩 벡터와 결합합니다. 위치 (정수) 를 벡터로 변환하는 방법에는 여러 가지가 있습니다.

* 토큰 임베딩과 마찬가지로 학습 가능한 임베딩을 사용할 수 있습니다. 여기서는 이 방법을 사용합니다. 토큰과 위치에 모두 임베딩 레이어를 적용해 차원이 같은 임베딩 벡터를 얻은 다음, 두 벡터를 더합니다.
* 원 논문에서 제안한 고정 위치 인코딩 함수입니다.

<img src="../../../../../translated_images/ko/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> 저자 제공 이미지

위치 임베딩을 사용하면 원래 토큰과 시퀀스 내 위치를 모두 임베딩으로 표현할 수 있습니다.

### 멀티헤드 셀프 어텐션

다음으로 시퀀스 내의 패턴을 포착해야 합니다. 이를 위해 트랜스포머는 **셀프 어텐션** 메커니즘을 사용합니다. 이는 입력과 출력이 동일한 시퀀스인 어텐션입니다. 셀프 어텐션을 적용하면 문장 내 <strong>문맥</strong> 을 고려하고, 서로 어떤 단어가 연관되어 있는지 파악할 수 있습니다. 예를 들어 *it*, 과 같은 대명사가 무엇을 가리키는지 파악하고 문맥도 고려할 수 있습니다.

!["The animal didn't cross the street because it was too tired"에서는 "it"에 대한 어텐션이 "animal"에 가장 강하게 집중됩니다. "tired"를 "wide"로 바꾸면 어텐션은 "street"에 가장 강하게 집중됩니다.](../../../../../translated_images/ko/CoreferenceResolution.861924d6d384a7d6.webp)

> 이미지 출처: [Google 블로그](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

트랜스포머에서는 **멀티헤드 어텐션** 을 사용하여 네트워크가 여러 유형의 의존 관계를 포착하도록 합니다. 예를 들어 장기 및 단기 단어 관계, 상호 참조 관계 등입니다.

[TensorFlow 노트북](TransformersTF.ipynb) 에서 트랜스포머 레이어 구현에 관한 자세한 내용을 확인할 수 있습니다.

### 인코더-디코더 어텐션

트랜스포머에서는 두 곳에서 어텐션을 사용합니다.

* 셀프 어텐션을 사용해 입력 텍스트 내의 패턴을 포착합니다.
* 시퀀스 번역을 수행합니다. 이는 인코더와 디코더 사이에 있는 어텐션 레이어입니다.

인코더-디코더 어텐션은 이 섹션의 앞부분에서 설명한 RNN의 어텐션 메커니즘과 매우 유사합니다. 이 애니메이션 다이어그램은 인코더-디코더 어텐션의 역할을 설명합니다.

![트랜스포머 모델에서 평가가 수행되는 방식을 보여 주는 애니메이션 GIF입니다.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

각 입력 위치가 각 출력 위치에 독립적으로 매핑되므로 트랜스포머는 RNN보다 병렬 처리를 더 잘 수행할 수 있으며, 이를 통해 훨씬 더 크고 표현력이 뛰어난 언어 모델을 만들 수 있습니다. 각 어텐션 헤드는 단어 간의 서로 다른 관계를 학습하는 데 사용할 수 있어, 자연어 처리의 후속 작업 성능을 향상합니다.

## BERT

**BERT** (트랜스포머 기반 양방향 인코더 표현) 는 12개 레이어로 구성된 매우 큰 다층 트랜스포머 네트워크로, *BERT-base*, 는 24개, *BERT-large*. 는 대규모 텍스트 데이터 말뭉치로 먼저 사전 학습됩니다. (위키백과 + 도서) 비지도 학습을 사용해 (문장의 마스킹된 단어를 예측합니다). 사전 학습 중 모델은 상당한 수준의 언어 이해 능력을 습득하며, 이를 미세 조정을 통해 다른 데이터 세트에 활용할 수 있습니다. 이 과정을 **전이 학습**.

![BERT는 단어 하나가 마스킹된 문장을 입력받고, 마스킹된 위치의 출력을 바탕으로 해당 단어를 예측합니다.](../../../../../translated_images/ko/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> 이미지 [출처](http://jalammar.github.io/illustrated-bert/)

## ✍️ 연습 문제: 트랜스포머

다음 노트북에서 학습을 이어가세요.

* [PyTorch의 트랜스포머](TransformersPyTorch.ipynb)
* [TensorFlow의 트랜스포머](TransformersTF.ipynb)

## 결론

이번 강의에서는 NLP 도구 상자의 필수 도구인 트랜스포머와 어텐션 메커니즘을 배웠습니다. BERT, DistilBERT, BigBird, GPT 등을 비롯해 미세 조정할 수 있는 다양한 트랜스포머 아키텍처가 있습니다. [HuggingFace 패키지](https://github.com/huggingface/) 는 PyTorch를 사용해 이러한 아키텍처 다수를 학습할 수 있는 저장소를 제공합니다. Transformers v5는 더 이상 TensorFlow를 지원하지 않으므로, [TensorFlow 노트북](TransformersTF.ipynb) 은 Keras로 트랜스포머 블록을 구현하며 Hugging Face 모델은 사용하지 않습니다.

## 🚀 도전 과제

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## 복습 및 자기 학습

* [블로그 게시물](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/)고전적인 [Attention is all you need](https://arxiv.org/abs/1706.03762) 트랜스포머 논문을 설명합니다.
* [일련의 블로그 게시물](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) 에서 아키텍처를 자세히 설명합니다.

## [과제](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->