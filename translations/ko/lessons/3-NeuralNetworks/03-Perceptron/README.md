# 신경망 소개: 퍼셉트론

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/5)

현대적인 신경망과 유사한 것을 구현하려는 최초의 시도 중 하나는 1957년 코넬 항공 연구소의 Frank Rosenblatt가 수행했습니다. 이는 "Mark-1"이라 불리는 하드웨어 구현으로, 삼각형, 사각형, 원과 같은 기본적인 기하학적 도형을 인식하도록 설계되었습니다.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/ko/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/ko/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> 이미지 [위키백과에서](https://en.wikipedia.org/wiki/Perceptron)

입력 이미지는 20x20 광전지 배열로 표현되었으므로 신경망에는 입력이 400개, 이진 출력이 하나 있었습니다. 단순한 네트워크에는 뉴런 하나가 포함되어 있었는데, 이 뉴런은 **임계 논리 유닛이라고도 불렸습니다**. 신경망의 가중치는 학습 단계에서 수동으로 조정해야 하는 가변 저항기와 같은 역할을 했습니다.

> ✅ 가변 저항기는 사용자가 회로의 저항을 조절할 수 있게 해 주는 장치입니다.

> 당시 뉴욕 타임스는 퍼셉트론에 대해 다음과 같이 보도했습니다: *전자 컴퓨터의 배아로서 [the Navy] 걸을 수 있고, 말하고, 보고, 글을 쓰며, 스스로를 복제하고 자신의 존재를 의식할 수 있을 것으로 기대되는.*

## 퍼셉트론 모델

모델에 특성이 N개 있다고 가정하면 입력 벡터는 크기가 N인 벡터가 됩니다. 퍼셉트론은 **이진 분류** 모델입니다. 즉, 두 가지 입력 데이터 클래스 중 하나를 구분할 수 있습니다. 각 입력 벡터 x에 대해 퍼셉트론의 출력은 클래스에 따라 +1 또는 -1이라고 가정하겠습니다. 출력은 다음 공식을 사용해 계산합니다:

y(x) = f(w<sup>T</sup>x)

여기서 f는 계단 활성화 함수입니다

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/ko/activation-func.b4924007c7ce7764.webp"/>

## 퍼셉트론 학습

퍼셉트론을 학습시키려면 대부분의 값을 올바르게 분류하는 가중치 벡터 w를 찾아야 합니다. 즉, 다음 값을 최소화해야 합니다: <strong>오차</strong>. 이 오차 E는 **퍼셉트론 기준에 따라** 다음과 같이 정의됩니다:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

여기서:

* 합은 잘못 분류된 학습 데이터 포인트 i에 대해 계산합니다
* x<sub>i</sub> 는 입력 데이터이고, t<sub>i</sub> 는 음성 예시와 양성 예시에 따라 각각 -1 또는 +1입니다.

이 기준은 가중치 w의 함수로 간주되며, 이를 최소화해야 합니다. 흔히 **경사 하강법** 이라는 방법을 사용하며, 이 방법에서는 초기 가중치 w<sup>(0)</sup>에서 시작한 다음 각 단계에서 다음 공식에 따라 가중치를 갱신합니다:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

여기서 &eta; 는 소위 <strong>학습률</strong>, 이고, &nabla;E(w) 는 <strong>기울기</strong> E의 기울기입니다. 기울기를 계산하고 나면 다음을 얻습니다:

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

알고리즘은 Python으로 다음과 같이 작성할 수 있습니다:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## 결론

이번 강의에서는 이진 분류 모델인 퍼셉트론과 가중치 벡터를 사용해 퍼셉트론을 학습시키는 방법을 배웠습니다.

## 🚀 도전 과제

직접 퍼셉트론을 만들어 보고 싶다면 다음을 살펴보세요: [Two-Class Averaged Perceptron 구성 요소 참조](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) 의 [Azure ML 디자이너](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## 복습 및 자기 학습

퍼셉트론을 장난감 문제와 실제 문제에 어떻게 사용할 수 있는지 확인하고 학습을 계속하려면 다음을 살펴보세요: [퍼셉트론](Perceptron.ipynb) 노트북.

다음은 흥미로운 [퍼셉트론에 관한 글](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) 입니다.

## [과제](lab/README.md)

이번 강의에서는 이진 분류 작업을 위한 퍼셉트론을 구현하고, 이를 사용해 손으로 쓴 두 숫자를 분류했습니다. 이 실습에서는 숫자 분류 문제 전체를 해결해야 합니다. 즉, 주어진 이미지에 해당할 가능성이 가장 높은 숫자를 판별해야 합니다.

* [지침](lab/README.md)
* [노트북](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->