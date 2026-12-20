# Mountain Car 탈출 훈련

다음에서 제공하는 실습 과제: [초보자를 위한 AI 커리큘럼](https://github.com/microsoft/ai-for-beginners).

## 과제

강화 학습(RL) 에이전트를 훈련해 [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) 를 Gymnasium 환경에서 제어하세요.

<img alt="Mountain Car" src="../../../../../../translated_images/ko/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## 환경

Mountain Car는 계곡에 갇힌 자동차로 구성되어 있습니다. 목표는 오른쪽 언덕의 깃발에 도달하는 것입니다. 행동은 왼쪽으로 가속하기, 오른쪽으로 가속하기, 가속하지 않기입니다. 관측값은 위치와 속도입니다. 각 단계의 보상은 -1이며, 목표에 도달하면 에피소드가 종료되고 제한 시간에 도달하면 잘립니다.

## 시작 노트북

다음 파일을 열어 실습을 시작하세요: [MountainCar.ipynb](MountainCar.ipynb)

## 할 일

수업에서 다룬 CartPole 코드를 Mountain Car에 맞게 수정하세요. Gymnasium은 모든 환경에 동일한 인터페이스를 제공하지만, 알고리즘은 각 환경의 관측값, 행동, 보상 및 종료 조건에 맞아야 합니다. Mountain Car에는 두 가지 관측값이 있습니다 (위치와 속도) 와 세 가지 행동이 있으며, 보상도 CartPole과 다릅니다.

완료한 후에는 훈련한 정책을 여러 개의 독립적인 에피소드에서 테스트하고, 노트북의 무작위 기준선과 비교하세요. 다른 사람이 실행을 재현할 수 있도록 시드와 설정을 기록해 두세요.

## 핵심 요점

Gymnasium은 모든 환경에 동일한 인터페이스를 제공하므로, 새로운 환경에서 강화 학습 알고리즘을 시험하는 일은 대체로 간단합니다. 그래도 알고리즘이 환경의 관측값, 행동 및 보상에 맞는지 확인해야 합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->