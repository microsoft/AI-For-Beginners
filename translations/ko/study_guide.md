# 학습 가이드

이 가이드는 AI 초급 과정의 학습 계획을 세우는 데 도움이 됩니다. 어디서 시작할지, 각 강의에서 무엇을 할지, 학습 시간을 얼마나 잡을지, 다음 단계로 넘어갈 준비가 되었는지 확인하는 방법을 안내합니다. 강의를 대체하지는 않습니다. 각 강의 페이지와 노트북이 항상 기준이 됩니다.

링크 확인: 이 가이드의 링크는 2026년 12월 11일에 확인했습니다.

관련 페이지: [과정 README](./README.md), [문제 해결 가이드](./troubleshoot.md), 그리고 [설정 가이드](./lessons/0-course-setup/setup.md).

## 목차

- [학습 경로 선택](#choose-your-path)
- [시작하기 전에](#before-you-begin)
- [학습 경로](#learning-path)
- [학습 팁](#study-tips)
- [계속 학습하기](#keep-learning)
- [일반적인 문제](#common-problems)

## 학습 경로 선택

자신에게 가장 잘 맞는 항목을 선택하세요. 언제든지 학습 경로를 바꿀 수 있습니다.

| 상황 | 여기서 시작 | 그다음 |
| -- | -- | -- |
| AI를 처음 접함 | [1강](./lessons/1-Intro/README.md), 그런 다음 [학습 경로](#learning-path) 순서대로 진행 | 한 번에 한 강의씩 진행하세요. 퀴즈를 풀고 강의마다 노트북을 하나씩 해보세요. |
| 시간이 부족함 | 아래의 [빠른 학습 경로](#fast-track) 를 따르세요 | 나중에 건너뛴 강의로 돌아오세요. |
| 머신러닝에 이미 익숙함 | [이미 ML을 알고 있나요?](#already-know-ml) 아래 | 아는 내용은 훑어보세요. 새로운 내용의 노트북은 직접 해보세요. |
| GPU나 클라우드 계정이 없음 | [GPU도 클라우드 계정도 없음](#no-gpu-no-cloud-account) 아래 | 로컬 환경에서 시작하세요. 시작하는 데 계정은 필요하지 않습니다. |
| TensorFlow와 PyTorch 중 선택하기 | [TensorFlow 또는 PyTorch?](#tensorflow-or-pytorch) 아래 | 하나를 골라 계속 사용하세요. |
| 호스팅 언어 모델이 궁금함 | [로컬 모델 또는 호스팅 모델](#local-or-hosted-ai-models) 아래 | 먼저 핵심 강의를 마치세요. 호스팅 모델은 선택 사항입니다. |

### AI를 처음 접함

1. 이 가이드의 [시작하기 전에](#before-you-begin) 섹션을 읽으세요.
2. 선택 사항인 준비 과정: [초보자 친화적인 예제](./examples/README.md) 는 짧고 독립적으로 실행할 수 있는 프로그램입니다. 해당 페이지에서 요구하는 Python 버전을 확인하세요. 이 과정의 노트북에는 Python 3.11 또는 3.12가 필요합니다.
3. 1강부터 [학습 경로](#learning-path) 를 따라가세요. 과정은 주당 약 두 강의씩 12주 동안 진행하도록 계획되어 있지만, 더 천천히 진행해도 됩니다.

### 빠른 학습 경로

이 순서는 신경망 기초, 컴퓨터 비전, 텍스트, 언어 모델, 윤리라는 흐름을 과정 전체에 이어 줍니다. 기호 처리 강의, 직접 프레임워크를 만드는 강의, 이후의 컴퓨터 비전 강의는 건너뜁니다.

| 순서 | 강의 | 빠른 학습 경로에 포함된 이유 |
| -- | -- | -- |
| 1 | [1강: AI의 소개와 역사](./lessons/1-Intro/README.md) | 다른 모든 내용을 이해하는 데 필요한 용어를 익힙니다. |
| 2 | [3강: 퍼셉트론](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | 처음으로 학습 가능한 모델을 만듭니다. |
| 3 | [5강: 프레임워크 소개와 과적합](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | 선택한 프레임워크와 과적합을 소개합니다. |
| 4 | [7강: 합성곱 신경망](./lessons/4-ComputerVision/07-ConvNets/README.md) | 현대적인 이미지 모델의 핵심 아이디어입니다. |
| 5 | [8강: 사전 학습 네트워크와 전이 학습](./lessons/4-ComputerVision/08-TransferLearning/README.md) | 대부분의 프로젝트는 기존 모델을 재사용하는 것에서 시작합니다. |
| 6 | [13강: 텍스트 표현](./lessons/5-NLP/13-TextRep/README.md) | 텍스트가 숫자로 바뀌는 방법입니다. |
| 7 | [14강: 임베딩](./lessons/5-NLP/14-Embeddings/README.md) | 벡터로 표현한 단어입니다. |
| 8 | [16강: 순환 신경망](./lessons/5-NLP/16-RNN/README.md) | 시퀀스를 위한 모델입니다. |
| 9 | [18강: 트랜스포머](./lessons/5-NLP/18-Transformers/README.md) | 현재의 언어 모델을 뒷받침하는 아키텍처입니다. |
| 10 | [20강: 사전 학습된 대규모 언어 모델](./lessons/5-NLP/20-LangModels/README.md) | 사전 학습된 언어 모델을 사용합니다. |
| 11 | [24강: AI 윤리와 책임 있는 AI](./lessons/7-Ethics/README.md) | 이 강의는 건너뛰지 마세요. |

전체 학습 경로의 예상 시간: 실습을 제외하고 약 12~21시간입니다. 예상 시간에 대한 설명은 [시작하기 전에](#before-you-begin).

### 이미 ML을 알고 있나요?

과정 중간부터 시작해도 됩니다. 강의들은 III장 (신경망)의 개념을 바탕으로 하므로, 먼저 3~5강을 훑어보세요. 5강에서 프레임워크 노트북을 소개하므로 과정에서 사용하는 TensorFlow 또는 PyTorch 방식을 빠르게 익힐 수 있습니다.

| 목표 | 시작 위치 | 참고 사항 |
| -- | -- | -- |
| 컴퓨터 비전 | [7강: 합성곱 신경망](./lessons/4-ComputerVision/07-ConvNets/README.md) | 6강에서는 OpenCV 이미지 처리를 다룹니다. OpenCV를 사용해 본 적이 없다면 수강하세요. |
| 자연어 처리 | [13강: 텍스트 표현](./lessons/5-NLP/13-TextRep/README.md) | 먼저 [NLP 섹션 README](./lessons/5-NLP/README.md) 를 읽으세요. 라이브러리 관련 주의 사항이 정리되어 있습니다. |
| 언어 모델 | [18강: 트랜스포머](./lessons/5-NLP/18-Transformers/README.md)를 다룬 다음 [20강](./lessons/5-NLP/20-LangModels/README.md) | 14강과 16강에서 유용한 배경지식을 얻을 수 있습니다. |
| 강화 학습, 유전 알고리즘 또는 에이전트 | [VI장](./lessons/6-Other/21-GeneticAlgorithms/README.md) | 이 강의들은 대부분 다른 강의와 독립적입니다. |

### GPU도 클라우드 계정도 없음

전체 과정을 개인 컴퓨터에서 수강할 수 있습니다. [코드 실행 방법](./lessons/0-course-setup/how-to-run.md) 페이지에 따르면 Azure 계정, 구독 또는 모델 API 키 없이도 과정을 따라갈 수 있습니다.

- 초반 강의부터 시작하세요. 작은 예제를 사용합니다.
- 이후의 컴퓨터 비전 및 NLP 강의에서는 더 큰 모델을 학습합니다. 강의 내용에 따르면 일부 작업은 "CPU에서 쉽게 해결할 수 없습니다" (8강)이며, NLP 섹션 README에서는 대형 모델에 GPU를 권장합니다. 학습이 느리면 더 작은 옵션을 사용하세요 (학습 팁 [을 참고하거나](#study-tips)) 다시 실행하는 대신 노트북에 저장된 출력을 읽어보세요.
- 기본 Windows 환경에서는 TensorFlow 2.11 이상이 CUDA GPU를 지원하지 않습니다. 코드 실행 방법 페이지에서는 WSL2, Linux 또는 CPU 사용을 권장합니다.
- Binder에서는 일부 웹 액세스가 차단되므로 데이터 세트나 모델을 다운로드하는 노트북이 작동하지 않을 수 있습니다.
- Google Colab과 같은 무료 GPU 옵션이 있지만, 시작하는 데 꼭 필요한 것은 아닙니다.

### TensorFlow 또는 PyTorch?

대부분의 강의는 각 노트북의 두 가지 버전을 제공합니다. 5강에서는 선호하는 프레임워크를 선택하고 해당하는 노트북만 진행해도 된다고 설명합니다. 다만 노트북에도 이론이 포함되어 있으므로, 적어도 한 버전은 처음부터 끝까지 읽어보세요.

| 강의 | 제공 내용 |
| -- | -- |
| 2, 3, 4, 6, 21 | PyTorch와 TensorFlow 버전이 나뉘어 있지 않습니다. 이 노트북에서는 두 프레임워크를 모두 가져오지 않습니다. |
| 5 | PyTorch, Keras를 사용하는 TensorFlow (저수준)및 Keras (고수준). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | PyTorch 노트북 하나와 TensorFlow 노트북 하나입니다. |
| 8 | PyTorch 및 TensorFlow 전이 학습입니다. "Adversarial Cat" 노트북은 TensorFlow 전용입니다. |
| 11 | 서로 다른 내용을 다루는 노트북 두 개입니다. TensorFlow 노트북은 Keras를 사용한 단순 타일 방식과 경계 상자 회귀를 다룹니다. PyTorch 노트북은 IoU, 비최대 억제, 평균 정밀도를 구현하고 사전 학습된 탐지기를 실행합니다. 둘 다 읽어보세요. |
| 19 | TensorFlow 전용입니다. |
| 20 | PyTorch 전용입니다. |
| 23, 24 | 프레임워크가 없습니다. 23강에서는 NetLogo를 사용합니다. 24강은 읽기 자료입니다. |

무엇이든 설치하기 전에 강의 페이지를 확인하세요. 예를 들어 NLP 강의에는 PyTorch 노트북용 요구 사항 파일과 TensorFlow 노트북용 요구 사항 파일이 각각 있으며, TensorFlow 개체명 인식 노트북을 사용하려면 먼저 Kaggle에서 데이터 세트를 다운로드해야 합니다.

### 로컬 AI 모델 또는 호스팅 AI 모델

이 내용은 [과정 README](./README.md).

| | 의 "경로 선택" 섹션과 일치합니다. (로컬 경로) | 여기서 시작 (호스팅 경로) |
| -- | -- | -- |
| 선택 사항 | 모델 실행 위치 | 사용자의 컴퓨터 |
| 사용자 소유의 Microsoft Foundry 프로젝트 | 필요한 사항 | Azure 계정, 구독 또는 API 키가 필요하지 않음 |
| Azure 구독 및 Microsoft Entra ID 로그인 | 비용 | 개인 하드웨어 |
| 사용량에 따라 비용이 발생할 수 있음 | 모델 관리 주체 | 사용자 |

서비스 제공자. 공개된 일정에 따라 모델을 종료합니다. [핵심 강의에는 호스팅 경로가 필요하지 않습니다. 20강의 예제 노트북은 모델을 로컬에서 실행합니다. 호스팅 모델 강의는 선택 사항입니다:](./lessons/4-ComputerVision/X1-MAIVision/README.md) MAI 이미지 모델 실습 [에는 Azure 계정이 필요하고 이미지당 비용이 발생하며, 실제 서비스 환경에서 테스트되지 않았습니다. 호스팅 모델을 사용해 본다면 먼저](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 종료 일정을

## 확인하고 현재 모델은 강의에서 살펴보세요.

### 시작하기 전에

- **필요한 사전 지식.** Python 기초
- **변수, 반복문, 함수, 목록이 포함된 짧은 스크립트를 읽을 수 있어야 합니다. 전문가일 필요는 없습니다..** 학교 수준의 수학
- **평균, 간단한 확률, 그래프의 개념만 알면 시작하기에 충분합니다. 경사 하강법을 비롯한 나머지 내용은 강의에서 진행하면서 설명합니다..** 호기심

코드를 바꾸고 어떤 일이 일어나는지 확인해 보세요.

### 이 과정에서는 고급 수학을 가르치지 않습니다. README에서는 이를 위한 교재를 안내합니다.

1. 컴퓨터 설정하기 [이 교육 과정 시작하기](./lessons/0-course-setup/setup.md).
2. 의 안내에 따라 [코드 실행 방법](./lessons/0-course-setup/how-to-run.md)을 진행하세요. 로컬 경로에서는 miniconda와 이름이 지정된 환경을 사용합니다 `ai4beg`.
3. Python 3.11 또는 3.12를 사용하세요. [문제 해결 가이드](./troubleshoot.md) 에 따르면 Keras, TensorFlow, Gensim의 고정 버전은 더 낮거나 높은 Python 버전에 설치되지 않습니다.
4. 코드 실행 방법 페이지의 권장 사항대로 호환되지 않는 강의 종속성은 별도의 환경에 유지하세요.

아직 아무것도 설치하고 싶지 않다면 GitHub에서 강의를 읽고 노트북에 저장된 출력을 살펴볼 수 있습니다.

### 이 가이드에서 수준을 구분하는 방법

강의 자체에는 수준이 표시되어 있지 않습니다. 이 가이드에서는 학습 계획을 돕기 위해 세 가지 표기를 사용합니다:

| 표기 | 의미 |
| -- | -- |
| 초급 | 대부분 읽기와 간단한 코드 수정으로 이루어집니다. 노트북 컴퓨터에서 빠르게 실행됩니다. |
| 중급 | 모델을 학습하거나 더 큰 데이터 세트를 다룹니다. 실행을 기다려야 할 수 있습니다. |
| 고급 | 추가 라이브러리와 대용량 다운로드가 필요하거나 GPU가 있으면 훨씬 유리합니다. |

### 예상 학습 시간에 대한 설명

이 가이드의 모든 시간은 확정된 시간이 아닌 계획을 위한 예상치입니다. 읽을 분량과 강의당 노트북 수를 바탕으로 한 범위입니다. 다음을 기준으로 합니다:

- 강의 페이지를 읽고 퀴즈 풀기: 20~40분.
- 노트북 하나 따라 해보기: 45~90분.
- 실습: 1~3시간 추가.

설정, 데이터 세트 및 모델 다운로드, 장시간 학습은 포함하지 않습니다. 소요 시간은 하드웨어에 따라 달라집니다.

### 퀴즈

각 강의에는 강의 전 퀴즈와 강의 후 퀴즈가 있습니다. 부담 없이 풀 수 있는 퀴즈입니다. 첫 번째 퀴즈는 주제를 준비하는 데 도움을 주고, 두 번째 퀴즈는 내용을 기억하는 데 도움이 됩니다. 모든 퀴즈는 [온라인 퀴즈 앱](https://ff-quizzes.netlify.app/)에 있으며 각 강의에서 해당 퀴즈로 연결됩니다. 또한 `etc/quiz-app` 과정 README [에서](./README.md#quizzes) 설명하듯이, 폴더에서 퀴즈 앱을 로컬로 실행할 수도 있습니다.

### 비용이 발생할 수 있는 항목

- 개인 컴퓨터에서 진행하는 핵심 과정에는 유료 서비스가 필요하지 않습니다.
- 호스팅 모델 경로는 선택 사항이며 Azure 구독에 요금이 청구될 수 있습니다. MAI 이미지 실습은 이미지당 비용이 발생합니다.
- 클라우드 GPU 머신 (예: Azure 가상 머신) 에도 요금이 청구될 수 있습니다. 가격을 확인하고 작업을 마치면 머신을 중지하세요.

## 학습 경로

이 경로는 과정의 섹션 순서를 따릅니다. 각 표에서 "수행할 내용"은 강의 폴더의 활동을 나열합니다. 다음 표시가 있는 항목은 **선택 사항** 또는 <strong>추가</strong> 항목이므로 건너뛸 수 있습니다.

모든 강의에서 [자율 학습 단계](./lessons/0-course-setup/setup.md) 의 학습 순서를 따르면 효과적입니다:

1. 강의 전 퀴즈를 풉니다.
2. 강의 페이지를 읽습니다.
3. 노트북을 실행하고 그 안의 도전 과제를 시도합니다.
4. 강의 후 퀴즈를 풉니다.
5. 실습이나 과제가 있다면 수행합니다.

### 1단계: 기초 (1강과 2강)

**목표:** AI가 무엇인지, 어떻게 발전했는지, 기호 AI가 지식을 어떻게 표현하는지 이해합니다.

**사전 준비:** 1강을 읽는 데 별도의 설정은 필요하지 않습니다. 2강에는 노트북이 있으므로 먼저 [설정](#set-up-your-computer) 을 완료하세요.

| 순서 | 강의 | 할 일 | 프레임워크 | 예상 시간 |
| -- | -- | -- | -- | -- |
| 1 | [AI 소개 및 역사](./lessons/1-Intro/README.md) | 퀴즈, 읽기, 도전 과제. 과제 (선택 사항): [게임 잼](./lessons/1-Intro/assignment.md), 짧은 에세이. | 없음 | 20~40분, 에세이에 약 1시간 추가 |
| 2 | [지식 표현 및 전문가 시스템](./lessons/2-Symbolic/README.md) | 퀴즈, 읽기. 노트북: [동물](./lessons/2-Symbolic/Animals.ipynb) (전문가 시스템), [가족 온톨로지](./lessons/2-Symbolic/FamilyOntology.ipynb), [개념 그래프](./lessons/2-Symbolic/MSConceptGraph.ipynb). 과제 (선택 사항): [온톨로지 만들기](./lessons/2-Symbolic/assignment.md). | 없음 | 노트북 세 개 모두 2~4시간 |

**점검 항목.** 다음 단계로 넘어갈 준비가 되려면 다음을 할 수 있어야 합니다.

- 약한 AI와 강한 AI의 차이를 설명하고 튜링 테스트를 설명합니다.
- AI의 하향식 접근 방식과 상향식 접근 방식을 구분합니다.
- 전문가 시스템의 전방 추론과 후방 추론의 차이를 설명합니다.
- 온톨로지가 무엇인지 설명하고 간단한 예를 듭니다.

### 2단계: 신경망 (3~5강)

**목표:** 신경망을 직접 만들고, 프레임워크를 사용하면 어떻게 더 쉬워지는지 알아봅니다. 과적합을 식별하는 방법을 배웁니다.

**사전 준비:** 컴퓨터에서 Python과 Jupyter가 작동해야 합니다. 지금 TensorFlow 또는 PyTorch를 선택하세요.

| 순서 | 강의 | 할 일 | 프레임워크 | 예상 시간 |
| -- | -- | -- | -- | -- |
| 3 | [퍼셉트론](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | 퀴즈, 읽기, [퍼셉트론 노트북](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). 실습: [다중 클래스 분류](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | 노트북 하나 | 1~2시간, 실습에 1~3시간 추가 |
| 4 | [다층 퍼셉트론 및 자체 프레임워크 만들기](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | 퀴즈, 읽기, [OwnFramework 노트북](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). 실습: [자체 프레임워크로 MNIST 처리](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | 노트북 하나 | 1~2시간, 실습에 1~3시간 추가 |
| 5 | [프레임워크 소개 및 과적합](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | 퀴즈, 읽기. 다음 중 하나: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [Keras를 사용한 TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), 또는 [Keras (고수준)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). 실습: [PyTorch 또는 TensorFlow로 분류](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1.5~3시간, 실습에 1~3시간 추가 |

섹션 [개요](./lessons/3-NeuralNetworks/README.md) 에서는 뉴런 모델을 소개합니다. 빠르게 진행하고 싶다면 5강에서 저수준 노트북을 건너뛰고 바로 고수준 노트북으로 넘어가도 된다고 안내합니다.

**점검 항목.** 다음 단계로 넘어갈 준비가 되려면 다음을 할 수 있어야 합니다.

- 인공 뉴런을 입력, 가중치, 활성화 함수로 설명합니다.
- 경사 하강법과 역전파가 하는 일을 자신의 말로 설명합니다.
- MNIST 숫자로 모델을 학습시키고 정확도를 보고합니다.
- 과적합을 감지하는 방법을 말하고 이를 줄이는 방법 한 가지를 듭니다.

### 3단계: 컴퓨터 비전 (6~12강 및 추가 학습)

**목표:** 이미지를 처리하고, 분류하고, 생성하고, 객체를 찾고, 픽셀에 레이블을 지정합니다.

**사전 준비:** 2단계 점검 항목을 무리 없이 수행할 수 있어야 합니다. 여기 있는 노트북 중 일부는 데이터 세트나 사전 학습 모델을 다운로드합니다.

| 순서 | 강의 | 할 일 | 프레임워크 | 예상 시간 |
| -- | -- | -- | -- | -- |
| 6 | [컴퓨터 비전 소개. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV 노트북](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). 실습: [옵티컬 플로로 움직임 감지](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1~2시간, 실습에 1~3시간 추가 |
| 7 | [합성곱 신경망](./lessons/4-ComputerVision/07-ConvNets/README.md) | 노트북 하나: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) 또는 [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). 읽기 자료: [CNN 아키텍처](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). 실습: [반려동물 얼굴](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1~2시간, 실습에 1~3시간 추가 |
| 8 | [사전 학습 네트워크 및 전이 학습](./lessons/4-ComputerVision/08-TransferLearning/README.md) | 노트북 하나: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) 또는 [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). 읽기 자료: [학습 요령](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). 추가 학습: [적대적 고양이](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). 실습: [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1.5~3시간, 실습에 1~3시간 추가 |
| 9 | [오토인코더 및 VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | 노트북 하나: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) 또는 [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). 과제는 TensorFlow 노트북 끝에 있는 작업입니다. | PyTorch, TensorFlow | 1~2시간 |
| 10 | [생성적 적대 신경망 및 스타일 전이](./lessons/4-ComputerVision/10-GANs/README.md) | 노트북 하나: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) 또는 [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). 선택 사항: [스타일 전이](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1.5~3시간 |
| 11 | [객체 감지](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | 두 노트북은 서로 다른 내용을 다룹니다: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) 및 [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). 실습: [머리 감지](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 노트북당 1~2시간, 실습에 1~3시간 추가 |
| 12 | [시맨틱 분할. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | 노트북 하나: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) 또는 [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). 실습: [신체 분할](./lessons/4-ComputerVision/12-Segmentation/lab/README.md). 데이터 세트를 Kaggle에서 수동으로 다운로드해야 합니다. | PyTorch, TensorFlow | 1~2시간, 실습에 1~3시간 추가 |
| 선택 사항 | [MAI 이미지 모델로 이미지 생성 및 편집](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI 노트북](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). 호스팅 방식이며 Azure 계정이 필요하고 이미지당 비용이 발생하며, 실시간 검증을 거치지 않았습니다. 현재 모델은 강의를 참조하세요. | 호스팅 모델 | 1~2시간, Azure 설정 시간 별도 |
| 추가 학습 | [멀티모달 네트워크, CLIP 및 VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP 노트북](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | 강의 참조 | 1~2시간 |

이 단계에 대한 참고 사항:

- 15강에서는 [Gensim으로 Word2Vec 및 FastText 학습하기](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb)도 다룹니다. 직접 벡터를 학습시키고 뉴스 분류기에서 비교합니다. Python 3.11 또는 3.12에서 [별도의 requirements 파일](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) 을 사용하세요.
- 9강 [README](./lessons/4-ComputerVision/09-Autoencoders/README.md) 에는 TensorFlow 노트북의 VAE 섹션이 Keras 3에서 지원하지 않는 레거시 API를 사용한다고 안내되어 있으며, 대신 Keras 예제를 참조하도록 되어 있습니다.
- 11강 [README](./lessons/4-ComputerVision/11-ObjectDetection/README.md) 에서는 YOLO 문서가 역사적 자료라고 표시합니다. 관련 아이디어를 알아보는 데 참고하세요.
- MAI 실습에서는 이미지를 생성하고 편집합니다. 분류나 감지는 하지 않으므로 7~12강을 대체하지 않습니다.

**점검 항목.** 다음 단계로 넘어갈 준비가 되려면 다음을 할 수 있어야 합니다.

- OpenCV로 이미지를 불러와 간단한 필터나 연산을 적용합니다.
- 합성곱 네트워크의 필터가 하는 일과 피라미드 아키텍처가 무엇인지 설명합니다.
- 전이 학습을 설명하고 사전 학습 네트워크를 특징 추출기로 사용합니다.
- 생성자와 판별자가 서로 경쟁하며 학습하는 방식을 설명합니다.
- IoU와 비최대 억제를 정의하고 분할이 감지에 더해 주는 점을 설명합니다.

### 4단계: 자연어 처리 (13~20강)

**목표:** 텍스트를 숫자로 변환하고 단어 임베딩을 학습한 다음, 순환 신경망에서 트랜스포머와 언어 모델로 나아갑니다.

**사전 준비:** 설치하기 전에 [NLP 섹션 README](./lessons/5-NLP/README.md) 를 읽으세요. 라이브러리 관련 주의 사항과 GPU 메모리 팁이 설명되어 있습니다. 강의의 requirements 파일은 오래된 것이므로 수정 없이 설치하지 말라고 안내합니다.

| 순서 | 강의 | 할 일 | 프레임워크 | 예상 시간 |
| -- | -- | -- | -- | -- |
| 13 | [텍스트 표현. BoW 및 TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | 노트북 하나: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) 또는 [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). 과제: [노트북](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1~2시간 |
| 14 | [임베딩. Word2Vec 및 GloVe](./lessons/5-NLP/14-Embeddings/README.md) | 노트북 하나: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) 또는 [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). 과제: [노트북](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1~2시간 |
| 15 | [언어 모델링](./lessons/5-NLP/15-LanguageModeling/README.md) | CBoW 노트북 하나: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) 또는 [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). 실습: [스킵그램 모델 학습](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1~2시간, 실습에 1~3시간 추가 |
| 16 | [순환 신경망](./lessons/5-NLP/16-RNN/README.md) | 노트북 하나: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) 또는 [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). 과제: [노트북](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1~2시간 |
| 17 | [생성 순환 네트워크](./lessons/5-NLP/17-GenerativeNetworks/README.md) | 노트북 하나: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) 또는 [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). 실습: [단어 수준 텍스트 생성](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1~2시간, 실습에 1~3시간 추가 |
| 18 | [트랜스포머 및 BERT](./lessons/5-NLP/18-Transformers/README.md) | 노트북 하나: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) 또는 [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). 과제: [강의 참조](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1~2시간 |
| 19 | [개체명 인식](./lessons/5-NLP/19-NER/README.md) | [NER 노트북](./lessons/5-NLP/19-NER/NER-TF.ipynb). 실습: [의료 개체](./lessons/5-NLP/19-NER/lab/README.md). 등록 후 데이터 세트를 다운로드해야 합니다. | TensorFlow만 | 1~2시간, 실습에 1~3시간 추가 |
| 20 | [사전 학습된 대규모 언어 모델](./lessons/5-NLP/20-LangModels/README.md) | [GPT 노트북](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). 모델을 로컬에서 실행합니다. 강의의 호스팅 방식은 선택 사항입니다. | PyTorch만 | 1~2시간 |

이 단계에 대한 참고 사항:

- 20강에서는 여러 모델을 역사적 사례로 소개합니다. 이 모델들은 해당 분야의 발전 과정을 보여 줍니다. 현재 호스팅 모델은 강의와 연결된 서비스 종료 일정을 참조하세요.
- NLP 섹션 README는 대형 모델에 GPU를 권장하며, GPU 메모리 문제에 대한 팁도 제공합니다.

**체크포인트.** 다음 내용을 할 수 있으면 다음 단계로 넘어갈 준비가 된 것입니다:

- 문장을 BoW 또는 TF-IDF 벡터로 변환하고, TF-IDF가 흔한 단어의 가중치를 낮추는 이유를 설명합니다.
- 워드 임베딩이 무엇인지 설명하고 사전 학습된 임베딩을 사용합니다.
- 순환 셀과 LSTM이 이전 단어를 기억하는 방식을 설명합니다.
- 셀프 어텐션의 개요를 설명하고 BERT가 순환 신경망과 어떻게 다른지 말합니다.
- 퍼플렉시티가 측정하는 것과 로컬 모델과 호스팅 모델의 차이를 말합니다.

### 5단계: 기타 기법 (21~23강)

**목표:** 진화, 보상 학습, 에이전트 집단 등 신경망 주류 이외의 접근 방식을 살펴봅니다.

**사전 지식:** 21강과 23강은 앞 단계에서 배운 내용이 거의 필요하지 않습니다. 22강은 신경망 강의 내용을 바탕으로 합니다.

| 순서 | 강의 | 실습 | 프레임워크 | 예상 시간 |
| -- | -- | -- | -- | -- |
| 21 | [유전 알고리즘](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [유전 알고리즘 노트북](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). 과제: [디오판토스 방정식](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | 노트북 1개 | 1~2시간 |
| 22 | [심층 강화 학습](./lessons/6-Other/22-DeepRL/README.md) | CartPole 노트북 1개: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) 또는 [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). 실습: [Mountain Car 학습](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1.5~3시간, 실습 추가 1~3시간 |
| 23 | [다중 에이전트 시스템](./lessons/6-Other/23-MultiagentSystems/README.md) | 읽기 및 NetLogo 모델. 과제: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | 없음 | 1~2시간 |

22강에서는 Gymnasium을 사용합니다. 정책 경사 또는 액터-크리틱 노트북을 실행해 본 뒤, 다음과 비교해 보세요: [PyTorch의 심층 Q-네트워크](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb)는 각 행동의 가치를 학습합니다. 400회 학습 에피소드에 필요한 추가 시간도 고려하세요. 화면에 환경을 그리려면 추가 라이브러리와 디스플레이가 필요합니다. 시드가 지정된 한 번의 실행 결과만으로는 여러 실행에 걸친 신뢰성을 입증할 수 없습니다.

**체크포인트.** 다음 내용을 할 수 있으면 다음 단계로 넘어갈 준비가 된 것입니다:

- 유전 알고리즘의 단계인 집단, 선택, 교차, 돌연변이를 설명합니다.
- 강화 학습에서 정책과 보상이 무엇인지 자신의 말로 설명합니다.
- Gymnasium 환경을 실행하고 에이전트가 관찰하고 행동하는 내용을 설명합니다.
- NetLogo 모델이 무엇을 시뮬레이션하며 한계가 무엇인지 설명합니다.

### 6단계: 윤리 (24강)

**목표:** 책임 있는 AI의 원칙과, 이를 구축하는 과정에서 그 원칙이 중요한 이유를 배웁니다.

**사전 지식:** 강의 본문에서는 이 시점에 과정이 거의 끝났다고 설명하므로 마지막 강의로 듣는 것이 가장 좋습니다. 원한다면 더 일찍 읽어도 됩니다.

| 순서 | 강의 | 실습 | 프레임워크 | 예상 시간 |
| -- | -- | -- | -- | -- |
| 24 | [AI 윤리와 책임 있는 AI](./lessons/7-Ethics/README.md) | 퀴즈, 읽기 자료, 독학을 위한 Microsoft Learn 학습 경로 링크. | 없음 | 20~40분 |

**체크포인트.** 다음 내용을 할 수 있으면 과정을 마칠 준비가 된 것입니다:

- 강의에서 설명하는 책임 있는 AI의 여섯 가지 원칙을 말하고 각각의 예를 듭니다.
- 데이터의 균형만으로 공정성이 보장되지 않는 이유를 설명합니다.
- Responsible AI Toolbox의 도구 두 가지를 말합니다.

## 학습 팁

1. **다시 시작한 뒤 모두 실행하기.** 노트북을 신뢰하기 전에 커널을 다시 시작하고 맨 위부터 모든 셀을 실행하세요. 실행 방법 안내 페이지에서도 이를 권장합니다. 이전 출력만으로는 현재 코드가 작동하는지 알 수 없기 때문입니다.
2. **한 번에 한 가지씩 변경하기.** 많은 노트북에는 코드를 수정해 보라는 과제가 있습니다. 설정을 하나 바꾸고 실행한 뒤, 무엇이 달라졌는지 기록하세요.
3. **학습 기록 남기기.** 각 강의가 끝나면 배운 점, 이해하기 어려웠던 점, 다음에 해 보고 싶은 점을 세 줄로 적으세요.
4. **퀴즈 풀기.** 첫 번째 퀴즈는 무엇에 주목해야 하는지 알려 줍니다. 두 번째 퀴즈는 무엇을 익혔는지 보여 줍니다.
5. **프레임워크 하나 선택하기.** 강의에서는 프레임워크 하나를 선택해 진행해도 된다고 안내합니다. 중간에 바꾸면 비교하기 어렵습니다.
6. **학습이 느릴 때는 더 작은 선택지를 사용하기.** 문제 해결 안내서에서는 샘플 데이터를 사용하도록 권장하며, NLP README에서는 메모리가 부족할 때 미니배치 크기를 줄이도록 권장합니다. 기다릴 수 없다면 노트북에 저장된 출력을 확인하세요.
7. **실행하기 전에 읽기.** 실행하기 전에 코드를 검토하고, 신뢰할 수 없는 출처에서 노트북이나 모델 파일을 불러오지 마세요.
8. **환경 분리하기.** 강의에 다른 라이브러리 버전이 필요하면 새 환경을 만드세요. 과정용 환경의 모든 항목을 업그레이드하지 마세요.

## 계속 학습하기

### Microsoft Learn

과정 README에는 다음 모듈과 컬렉션으로 연결되는 링크가 있습니다:

- [이 과정을 위한 Microsoft Learn 컬렉션](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [TensorFlow를 사용한 컴퓨터 비전 입문](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [TensorFlow를 사용한 자연어 처리 입문](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [책임 있는 AI 원칙과 실천 수용하기](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Azure에서 AI 애플리케이션 및 에이전트 시작하기](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Microsoft Foundry에서 생성형 AI 앱 개발하기](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### 기타 교육 과정

과정 README에는 같은 팀에서 제공하는 관련 과정이 나열되어 있습니다. 다음 과정을 이어서 학습해 보세요:

| 배우고 싶은 내용... | 다음 과정을 살펴보세요 |
| -- | -- |
| 전통적인 머신 러닝 | [초보자를 위한 ML](https://aka.ms/ml-beginners) |
| 데이터 다루기 | [초보자를 위한 데이터 과학](https://aka.ms/datascience-beginners) |
| 생성형 AI 애플리케이션 | [초보자를 위한 생성형 AI](https://github.com/microsoft/generative-ai-for-beginners) |
| 에이전트 | [초보자를 위한 AI 에이전트](https://github.com/microsoft/ai-agents-for-beginners) |
| 모델 컨텍스트 프로토콜 | [초보자를 위한 MCP](https://github.com/microsoft/mcp-for-beginners) |

전체 목록은 [과정 README](./README.md) 의 '기타 교육 과정' 섹션을 참조하세요.

### 커뮤니티

- 다른 학습자와 교류하려면 [Microsoft Foundry Discord 서버](https://discord.gg/nTYy5BXMWG) 에 참여하세요.
- 제품에 관해 질문하려면 [Microsoft Foundry 개발자 포럼](https://aka.ms/foundry/forum).
- 에 참여하거나 [과정 토론](https://github.com/microsoft/AI-For-Beginners/discussions) 에서 질문하고 [문제 보고](https://github.com/microsoft/AI-For-Beginners/issues) 를 통해 오류를 알려 주세요.

## 자주 발생하는 문제

다음 항목은 [문제 해결 안내서](./troubleshoot.md)에 있습니다. 단계별 해결 방법은 안내서에서 확인하세요.

| 다음 문제가 발생하면... | 참고할 항목 |
| -- | -- |
| `ModuleNotFoundError` 또는 가져오기 오류, 잘못된 Python 버전 | Python 환경 문제 (항목 2) |
| `jupyter: command not found` | Jupyter가 설치되지 않음 (항목 3) |
| 버전 충돌 또는 호환되지 않는 패키지에 대한 경고 | 종속성 버전 충돌 (항목 4) |
| 누락된 구성이나 설정을 위한 `KeyError` 항목 | 환경 변수가 설정되지 않음 (항목 5) |
| 열리지 않는 노트북 | 노트북이 열리지 않거나 실행되지 않음 (항목 6) |
| 커널이 종료되거나 다시 시작됨, 또는 메모리 부족 | 커널 충돌 또는 멈춤 (항목 7) |
| 느린 노트북 | 노트북 실행 속도가 느림 (항목 8) |
| 복제 실패 | 저장소가 제대로 복제되지 않음 (항목 1) |

여전히 해결되지 않았나요? 먼저 [기존 이슈](https://github.com/microsoft/AI-For-Beginners/issues) 를 검색한 다음, 강의 이름과 전체 오류 메시지를 포함해 새 이슈를 등록하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->