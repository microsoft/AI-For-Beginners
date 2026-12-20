# 퍼셉트론을 이용한 다중 클래스 분류

다음에서 제공하는 실습 과제 [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## 과제

이 단원에서 개발한 MNIST 손글씨 숫자 이진 분류 코드를 사용하여 모든 숫자를 인식할 수 있는 다중 클래스 분류기를 만드세요. 학습 및 테스트 데이터 세트에서 분류 정확도를 계산하고 혼동 행렬을 출력하세요.

## 힌트

1. 각 숫자에 대해 "이 숫자 대 나머지 모든 숫자"의 이진 분류기용 데이터 세트를 만드세요
1. 이진 분류를 위해 서로 다른 퍼셉트론 10개를 학습시키세요 (숫자마다 하나씩)
1. 입력 숫자를 분류하는 함수를 정의하세요

> <strong>힌트</strong>: 퍼셉트론 10개의 가중치를 하나의 행렬로 결합하면, 행렬 곱셈 한 번으로 입력 숫자에 퍼셉트론 10개를 모두 적용할 수 있습니다. 그런 다음 가장 가능성이 높은 숫자는 출력에 `argmax` 연산을 적용하기만 하면 찾을 수 있습니다.

## 노트북 시작하기

다음 파일을 열어 실습을 시작하세요 [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->