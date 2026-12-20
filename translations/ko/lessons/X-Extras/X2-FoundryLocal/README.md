# Foundry Local로 내 컴퓨터에서 소형 언어 모델 실행하기

환영합니다! 이 선택형 추가 학습에서는 **언어 모델** (텍스트를 읽고 텍스트를 작성하는 프로그램) 전적으로 **내 컴퓨터에서**. 필수 과정에는 계정이나 키, 결제가 필요하지 않으며, 사용자가 동의하기 전에는 모델을 다운로드하지 않습니다.

모델에게 두 가지 간단한 작업을 맡깁니다. 먼저, 임의로 만든 과정 지원 질문 20개를 다섯 개 라벨로 분류한 다음, 일반 Python 규칙으로 답변을 <strong>평가합니다</strong> 두 번째로, 작은 읽기 전용 조회 함수에 (어떤 <strong>도구</strong>) 가 특정 주제를 다루는 수업을 묻도록 하여 질문에 답하게 합니다. 아주 작은 모델은 실수를 많이 하는데, 이것이 바로 이 수업의 요점입니다. 실수를 측정하고, 일부를 직접 살펴본 다음, 모델을 얼마나 신뢰할 수 있을지 판단합니다.

다른 수업은 이 수업에 의존하지 않으므로, 지금 건너뛰고 원할 때 언제든 다시 돌아와도 됩니다.

## 배울 내용

* Foundry Local이 무엇인지, Python SDK로 모델을 실행하는 방법
<em> 모델에 관한 정보를 확인하는 방법 (크기, 라이선스, 장치) </em>전에* 다운로드에 동의하는 방법
* 채팅 메시지를 하나 보내고 답변, 토큰 수, 소요 시간을 확인하는 방법
<em> 라벨이 붙은 질문 20개로 모델을 평가하는 방법과 점수에 </em>분모* (가 필요한 이유: 백분율만이 아니라 “20개 중 6개”라고 표시하기)
* 오답 하나를 직접 검토하고, 모델의 오류인지, 논쟁의 여지가 있는 라벨인지, 평가기 문제인지 판단하는 방법
* 모델이 도구를 안전하게 호출하는 방법: 인수를 확인하고, 읽기 전용 함수를 실행한 뒤, 결과를 모델에 다시 전달하기

## Foundry Local이란?

**Foundry Local** 은 자체 장치에서 AI 모델을 실행하는 Microsoft 런타임입니다. Python **SDK** (소프트웨어 개발 키트: 코드에서 이를 사용할 수 있게 하는 패키지)와 일반 컴퓨터에 맞게 준비된 모델 카탈로그를 제공하며, CPU를 대체 수단으로 사용하는 등 하드웨어를 자동으로 활용합니다. 각 모델은 여러 <em>변형</em>. 변형은 한 종류의 하드웨어에 맞춘 모델 빌드 하나를 의미합니다. 예를 들면 프로세서인 (CPU)그래픽 카드인 (GPU) 또는 신경망 처리 장치인 (NPU)입니다. 이 수업에서는 항상 CPU 변형을 요청하므로 모든 학습자가 같은 종류의 실행을 경험합니다.

SDK를 사용하면 모델이 **자체 Python 프로그램 안에서**, 실행되므로 별도의 서버를 시작할 필요가 없습니다. Foundry Local에는 명령줄 도구도 있지만 (아직 미리 보기 상태이며) 선택 사항인 로컬 웹 서버도 있습니다. 이 수업에서는 둘 다 사용하지 않습니다.

비공개인가요? Microsoft 문서에 따르면 프롬프트와 답변은 장치에서 처리되며, Foundry Local은 모델과 구성 요소를 다운로드하고 선택적 진단을 수행하기 위해 네트워크를 사용할 수 있습니다. Azure 구독은 필요하지 않습니다. 로컬에서 실행하면 텍스트가 컴퓨터에 유지되지만, 그렇다고 모델이 정확하거나 무해해지는 것은 아니므로 실제 데이터에 모델을 사용하기 전에 책임 있는 사용 섹션을 읽으세요.

이 수업에서 사용하는 몇 가지 용어입니다.

| 용어 | 여기서의 의미 |
|---|---|
| 모델 | 텍스트를 답변으로 바꾸는 숫자가 담긴 대용량 파일 |
| 별칭 | 카탈로그에 있는 모델의 짧은 이름. 예를 들어 `qwen2.5-0.5b` (이 `0.5b` 조정 가능한 숫자가 약 5억 개라는 뜻으로, 호스팅 채팅 서비스의 기반이 되는 모델에 비하면 매우 작습니다) |
| 토큰 | 짧은 단어 하나나 단어의 일부 정도에 해당하는 작은 텍스트 조각 |
| 정답 라벨 | 정답이라고 결정한 답 <em>전에</em> 모델이 질문을 보기 |
| 분모 | 점수의 기준이 되는 전체 수: “20개 중 6개”에서 분모는 20입니다 |
| 도구 | 모델이 코드에 실행을 <em>요청할</em> 수 있는 일반 함수 |

## 시작하기 전에

| 필요한 항목 | 세부 정보 |
|---|---|
| Python | 3.11~3.14. 고정된 SDK가 지원한다고 선언한 범위입니다. 실제 모델로 수업을 실행할 때는 Python 3.13.14를 사용했고, 범위 내 모든 버전에서 단위 테스트를 실행했습니다 (참조 [테스트한 항목과 테스트하지 않은 항목](#what-we-tested-and-what-we-did-not)) |
| 디스크 공간 | Python 패키지에 약 300MB, 테스트한 모델에 822MB가 필요합니다. 모델 용량은 다운로드에 동의한 뒤의 기준입니다 |
| 메모리 | 실행 중 스크립트의 메모리 사용량은 최대 약 1.6GB였습니다 |
| 시간 | 몇 분 정도 여유를 두세요. 실행 시 SDK 시작에는 20~36초가 걸렸고, 수업 전체에는 97초가 걸렸습니다 (가장 빨랐던 스크립트 실행) 에서 213초 (노트북 실행) 은 컴퓨터가 바쁜 상태일 때 걸린 시간입니다 |
| 계정, 키 또는 결제 | 필요 없음 |
| 테스트 환경 | CPU에서 모델을 실행한 Windows 11 x64 노트북 (플랫폼 차이 참조) |

아직 과정용 Python을 설정하지 않았다면 다음 안내부터 시작하세요. [코드 실행 방법](../../0-course-setup/how-to-run.md).

## 설치

이 폴더에서 터미널을 엽니다 (`lessons/X-Extras/X2-FoundryLocal`) 그리고 **가상 환경**. 을 만듭니다. 가상 환경은 패키지를 별도로 보관하는 폴더이므로 이 수업이 다른 Python 환경을 변경하지 않습니다.

Windows의 경우 (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

macOS 또는 Linux의 경우 (Windows 명령만 테스트했습니다):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` 는 3.11~3.14 사이의 버전을 출력해야 합니다. 대신 과정의 conda 환경을 사용한다면 먼저 그 환경에서 실행하세요. `python --version` 이 SDK는 더 낮거나 높은 버전에 설치되지 않기 때문입니다. `pip install -r requirements.txt` 그런 다음 SDK와 필요한 항목을 설치합니다. 이것이 유일한 설치 단계입니다. Foundry Local 명령줄 도구를 설치할 필요는 없습니다.

스크립트에는 그 이상이 필요하지 않습니다. 새 가상 환경에서 <strong>노트북</strong> 을 실행하려면 해당 환경에 노트북 커널도 필요합니다. 다음을 실행하세요. `pip install ipykernel` 그 환경에서 (노트북은 다음을 사용해 실행했습니다. `ipykernel` 7.4.0)또는 노트북 커널이 이미 포함된 과정의 conda 환경을 사용하세요.

### 왜 이 특정 SDK 버전인가요?

`requirements.txt` 에는 한 줄이 들어 있습니다. `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** 는 일부러 한 버전으로 고정했습니다. 존재하는 최신 버전이 아니라, 점검을 통과한 최신 버전을 선택했습니다. 2026-12-11 당시 사용한 패키지 인덱스의 최신 버전은 2.5.0이었습니다. 이 폴더에 포함되지 않은 소규모 도구 테스트에서 (날씨 도구 하나를 호출한 뒤 도구 결과를 보내는 두 번째 요청을 수행했을 때)2.4.1은 답변에 결과를 사용했지만, 2.5.0은 같은 도구를 호출한 다음 “죄송하지만 해당 요청은 도와드릴 수 없습니다.”라고 답했습니다. 2026-12-11에 2.4.1과 2.5.0으로 이 테스트를 실행했습니다. 이전에 2.2.1, 2.3.0, 2.3.1, 2.4.0도 확인했을 때는 올바르게 답했지만, 이를 다시 실행하지는 않았습니다. 일반 채팅은 2.5.0에서 정상적으로 작동했습니다. 아주 작은 모델 하나만 테스트했으므로 더 큰 모델에도 영향이 있는지는 알 수 없으며, 이 수업의 스크립트 자체를 2.5.0에서 실행하지도 않았습니다. 따라서 2.4.1로 고정합니다. 나중에 더 최신 SDK를 사용하려면 먼저 단위 테스트와 도구 단계를 다시 실행해 확인하세요.
* **`; python_version < "3.15"`** 은 <em>표시자</em>. 입니다. SDK 자체 메타데이터에 Python 3.11~3.14 지원이라고 명시되어 있기 때문에, 이 줄은 Python 3.15보다 낮은 버전에서만 사용하도록 pip에 알립니다. Python 3.15에서는 pip가 `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` 를 출력하고 아무것도 설치하지 않으며, 스크립트는 명확한 메시지를 표시하고 종료됩니다 (문제 해결 참조).
* 패키지 이름은 **`foundry-local-sdk`**. 라는 패키지는 `foundry-local` (이 포함되지 않은 `-sdk`) 이 SDK가 아니므로 설치하지 마세요.

### 설치 단계 확인 (모델은 다운로드되지 않습니다)

```powershell
python foundry_local_labeller.py --list
```

이 명령은 Foundry Local을 시작하고, 이 수업에서 사용할 수 있는 모델을 출력하며, 모델은 다운로드하지 않습니다. 실행 시 첫 시작에는 20~36초가 걸렸습니다. 목록은 의도적으로 제한되어 있습니다. 라이선스가 `apache-2.0` 또는 `mit`라고 명시되어 있고, CPU 변형이 있으며, 채팅 또는 코딩용 텍스트 모델이어야 합니다.

*2026-12-11 실행 예시: Windows 11 x64 노트북, Python 3.13.14, SDK 2.4.1 (발췌: 실제 출력 중 세 줄. 다음 `--list` 명령의 나머지 행은 생략했습니다):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

각 행에는 별칭, 다운로드 크기, SDK가 검색한 폴더에서 모델을 찾았는지 여부가 표시됩니다 (`downloaded`)그리고 카탈로그에 모델의 도구 호출 지원 여부가 명시되어 있는지도 표시됩니다. 마지막 항목은 게시자의 주장일 뿐 증거는 아니므로, 이 수업의 “모델이 도구를 호출하게 하기” 섹션에서 실제 왕복 호출로 확인합니다. 테스트한 모델은 `qwen2.5-0.5b`뿐입니다. 나머지 행은 자체 카탈로그에서 어떤 항목을 제공하는지 확인할 수 있도록 표시했습니다.

여기서는 `downloaded=no` 모델이 이미 해당 컴퓨터에 있었는데도 표시되었습니다. 스크립트에 모델 위치를 알려주지 않았기 때문입니다. “다운로드 전에 확인하기”와 문제 해결 섹션에서 그 이유를 설명합니다.

## 다운로드 전에 확인하기

모델은 대용량 파일이므로 수업에서 사용자 몰래 다운로드해서는 안 됩니다. 이 수업은 절대 그렇게 하지 않습니다. 모델이 없으면 스크립트는 먼저 정보를 출력하고 중단하며, 다음을 추가했을 때만 다운로드합니다. `--consent-download` (노트북에서 변경하는 경우 `I_CONSENT_TO_DOWNLOAD` 을 `True`).

| 상황 | 결과 |
|---|---|
| 모델이 이미 컴퓨터에 있음 | 다운로드할 것이 없으므로 수업이 계속 진행됩니다 |
| 모델이 없고 다운로드에 동의하지 않음 | 스크립트가 정보를 출력하고, 아무것도 다운로드하지 않았다고 알린 뒤 종료 코드 2로 종료됩니다 |
| 모델이 없고 다음을 추가함 `--consent-download` | 스크립트가 10퍼센트마다 한 줄씩 출력하며 모델을 다운로드한 다음 계속 진행합니다 |

표시되는 정보는 별칭, 정확한 변형, 장치, 다운로드 크기, 라이선스, 파일이 저장될 폴더입니다. SDK의 기본 모델 폴더가 비어 있는 컴퓨터에서 확인한 결과는 다음과 같습니다.

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*2026-12-11 실행 예시: Windows 11 x64 노트북, Python 3.13.14, SDK 2.4.1, 별칭 qwen2.5-0.5b (실제 출력, 종료 코드 2, 다운로드 없음):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

동의하기 전에 이 정보를 읽으세요. 디스크 공간과 사용할 의향이 있는 연결 상태인지 확인하고 모델 라이선스를 읽으세요. 표시된 라이선스는 게시자의 주장일 뿐이므로, 모델을 기반으로 무언가를 만들기 전에 실제 라이선스를 읽으세요. 동의하려면 다음을 실행합니다.

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

사용한 컴퓨터에 모델이 이미 있었으므로 실제 다운로드를 실행하지 않았으며, 따라서 표시할 실제 다운로드 출력은 없습니다. 의사 결정 로직은 가짜 모델을 사용하는 단위 테스트로 다룹니다.

이미 Foundry Local 명령줄 도구로 모델을 다운로드했다면 SDK가 도구와 다른 폴더를 확인할 수 있습니다. 저희 컴퓨터에서도 그랬습니다. SDK는 다음과 같이 표시했습니다. `cached: False` 다음을 추가할 때까지 `--cache-dir <folder with your downloaded models>`명령줄 도구의 `foundry cache location` 에는 폴더가 표시됩니다.

## ✍️ 예시: [Foundry Local로 질문에 라벨을 붙이고 도구 호출하기](X2-FoundryLocal.ipynb)

다음을 엽니다. [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) 노트북을 열고 셀을 하나씩 실행합니다. 커널은 (Python 환경) 을 선택하세요. 이 환경에서 `pip install -r requirements.txt`을 실행했습니다. 노트북은 진행하면서 각 단계를 설명하며, 실제 실행 한 번의 출력도 저장되어 있어 결과를 비교할 수 있습니다. 변경하지 않는 한 모델은 다운로드되지 않습니다. `I_CONSENT_TO_DOWNLOAD`.

터미널을 선호하시나요? 이 폴더에서 같은 수업을 스크립트로 실행하세요.

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| 옵션 | 기능 |
|---|---|
| `--alias` | 사용할 모델 별칭입니다. 필수이며 기본값은 없습니다. `qwen2.5-0.5b` 은 저희가 <em>테스트한</em>, 별칭이며 권장 사항은 아닙니다 |
| `--list` | 이 수업에서 사용할 수 있는 모델을 나열한 다음 종료합니다 |
| `--cache-dir` | 다운로드한 모델을 보관하는 폴더입니다. 생략하면 SDK의 기본 폴더를 사용합니다 |
| `--consent-download` | 모델이 없으면 다운로드에 동의합니다 |
| `--system-prompt-file` | 내장된 시스템 프롬프트 대신 텍스트 파일에 있는 사용자 지정 시스템 프롬프트를 사용합니다 |
| `--limit N` | 처음 N개 질문만 사용합니다. 그러면 점수의 분모는 N이 됩니다 |
| `--skip-tool` | 도구 왕복 호출을 건너뜁니다 |
| `--results-json` | 원시 답변, 소요 시간 및 점수를 JSON 파일에 기록합니다 |
| `--questions` | 다른 라벨이 지정된 질문 파일을 사용합니다 |

스크립트는 작업이 완료되면 0, 문제가 발생하면 1, 건너뛰면 2로 종료됩니다 (예를 들어 카탈로그에 없는 별칭이거나, 다운로드되지 않은 모델에 대해 동의를 받지 못한 경우입니다).

`qwen2.5-0.5b` 은 이전 계열의 매우 작은 모델입니다. 더 새로운 소형 모델이 더 나은 결과를 낼 수도 있지만, 다른 모델은 테스트하지 않았으며 새 모델마다 별도의 다운로드 결정과 검사가 필요합니다.

아래 출력은 스크립트와 노트북을 실행한 결과입니다. 모두 실제 결과이며, 블록에 "발췌"라고 표시된 경우를 제외하고는 편집하지 않았습니다.

> **2026-12-11 실행 예시, Windows 11 x64 노트북 (Intel Core Ultra 9 285H, 메모리 63 GB; 모델은 CPU에서 실행되었으며, 당시 다른 프로그램과 자원을 공유하고 있어 부하가 있었습니다), Python 3.13.14, `foundry-local-sdk` 2.4.1, 별칭 `qwen2.5-0.5b`.** 모델은 이미 이 컴퓨터에 있었고, 우리는 모델을 가리키도록 설정했습니다 `--cache-dir` . 실행 시간은 달라질 수 있습니다.

## 단일 채팅 완성

하나의 **채팅 완성** 은 질문 하나와 답변 하나로 이루어집니다. 스크립트는 모델을 메모리에 불러온 다음 (노트북 실행에서 9.2초가 걸렸고) 퍼셉트론을 한 문장으로 설명하도록 요청합니다. 느린 컴퓨터가 긴 글을 기다리지 않도록 답변은 80토큰으로 제한합니다.

*2026-12-11 실행 예시, SDK 2.4.1, 별칭 `qwen2.5-0.5b` (스크립트 실행, 발췌):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

주목할 점:

* 답변이 문장 중간에 끝납니다. `finish: length` 은 모델이 아니라 80토큰 제한 때문에 답변이 끝났다는 뜻입니다. `finish: stop` 라면 모델이 스스로 답변을 끝냈다는 뜻입니다.
<em> 우리는 </em>한* 문장을 요청했지만 여러 문장을 받았습니다. 소형 모델은 길이 지시를 무시하는 경우가 많습니다.
* 유창함이 정확함을 뜻하지는 않습니다. "이진 분류"는 두 가지 클래스를 뜻하지만, 답변은 "두 개 이상의 그룹"이라고 말합니다. 매끄러운 글은 실수를 감출 수 있습니다. 그래서 이 수업의 나머지 부분에서는 답변을 읽기 좋다는 이유로 신뢰하는 대신 점수를 매깁니다.
<em> 온도는 0입니다. 즉, 모델은 다음 토큰으로 가능성이 가장 높은 것을 항상 선택하므로 같은 질문에는 같은 답변을 내야 합니다. 따라서 결과를 </em>재현할 수 있습니다*. 그렇다고 결과가 옳아지는 것은 아닙니다.

## 질문에 라벨을 지정하고 답변에 점수 매기기

`support_questions.json` 에는 <strong>가상의</strong> 학습자가 이 강좌에 보낼 법한 질문 20개가 있으며, 실제 학습자 데이터는 사용하지 않았습니다. 각 질문에는 정답 라벨이 지정되어 있습니다. 라벨은 다섯 가지이며 (`setup`, `notebook`, `concept`, `ethics` 라벨마다 `other`) 질문이 네 개씩 있습니다. 항상 <em>같은</em> 라벨을 추측하는 프로그램은 20개 중 4개를 맞힙니다. 무작위로 추측해도 평균적으로 마찬가지로 (다섯 개 중 하나)입니다. 모델이 유용한 일을 하고 있음을 보여 주려면 이 수치를 넘어야 합니다.

시스템 <strong>프롬프트</strong> 는 모델이 각 질문을 받기 전에 읽는 지시문입니다. 여기서 사용하는 기본 프롬프트는 다음과 같습니다.

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

각 질문은 다음과 같은 형식으로 모델에 전달됩니다: `Question: <the question>` 뒤에 `Label:`가 붙습니다. 매번 새로운 채팅 세션을 사용하므로 한 질문이 다른 질문의 내용을 보지 않습니다. 각 답변은 16토큰으로 제한됩니다.

모델이 항상 깔끔한 단어 하나로 답하는 것은 아니므로, 채점기는 엄격하고 단순하게 작동합니다. `normalise_answer` 은 앞뒤 공백을 제거하고 답변을 소문자로 바꾼 뒤, 첫 번째 연속된 **문자열을 유지합니다**. 따라서 `Setup.` 와 `**Setup**` 는 `setup`가 되고, `I think this is about ethics` 는 `i`가 됩니다. 이는 라벨이 아닙니다. 답변이 비어 있거나 다섯 라벨 중 하나가 아니면 **유효하지 않은 답변**. 으로 처리됩니다. 오답이지만 전체 20개 답변의 수에는 포함됩니다. 이 규칙에 동의하지 않을 수도 있습니다. 이것은 우리가 <em>정한</em> 규칙이며, 다른 규칙을 적용하면 점수도 달라집니다.

`score_labels` 은 정규화된 답변을 정답 라벨과 비교합니다. 정답 수와 전체 개수를 (분모)로 반환하고, 유효하지 않은 답변 수와 **혼동 행렬**: 을 반환합니다. 행은 정답 라벨별로, 열은 답변별로 구성되므로 정답은 대각선에 놓입니다. 20개 질문의 백분율은 실제보다 더 정밀해 보이므로 백분율은 출력하지 않습니다.

*2026-12-11 실행 예시, SDK 2.4.1, 별칭 `qwen2.5-0.5b` (기본 프롬프트를 사용한 스크립트 실행, 발췌):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

결과를 읽는 방법:

* 모델은 **20개 중 6개** 를 맞혔습니다. 항상 하나의 라벨만 추측할 때의 20개 중 4개보다 두 문제 더 맞힌 셈이지만, 이는 **좋은 분류기라는** 증거가 되지 않습니다. 질문이 20개뿐이므로 답변 한두 개만 바뀌어도 결과가 달라질 수 있습니다.
* 모델은 **한 번도** 답하지 않았습니다 `concept` 또는 `other`라고. 모델은 `notebook` 라고 8번, `ethics` 라고 7번 답했으므로, 답변 20개 중 15개에서 이 두 단어만 사용했습니다.
* 20개 답변 중 3개는 **유효하지 않았고**: `activation`, `convolutions` 답변 `language` 은 라벨이 아니라 질문에서 가져온 단어입니다.
* 답변은 짧습니다 (20개 답변 모두를 생성하는 데 완료 토큰 37개가 사용되었습니다). 하지만 매번 호출할 때마다 지시문과 질문을 다시 보냅니다. 프롬프트 토큰 2636개가 나온 것은 이 때문입니다.
* 소요 시간은 여러 사람이 공유하는 부하가 높은 컴퓨터에서 측정했습니다. 같은 20개 질문을 이 스크립트 실행에서는 70.21초, 노트북 실행에서는 84.74초 만에 처리했으며, 두 실행에서 원시 답변 20개도 모두 같았습니다.

### 프롬프트 변경 하나를 정직하게 살펴보기

첫 실행 후 프롬프트를 **한 가지** 수정했습니다. 마지막 줄을 `Reply with the label only: one lowercase word and nothing else.`에서 `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` 로 바꿨습니다. 실행 결과는 다음과 같습니다.

| 실행 (스크립트 또는 노트북) | 프롬프트 | 정답 | 유효하지 않은 답변 | 호출 20회의 소요 시간 |
|---|---|---|---|---|
| 스크립트 | 기본값 | 20개 중 6개 | 20개 중 3개 | 70.21초 |
| 노트북 | 기본값 | 20개 중 6개 | 20개 중 3개 | 84.74초 |
| 스크립트 | 마지막 줄 변경 | 20개 중 7개 | 20개 중 4개 | 47.83초 |

* 변경된 줄은 답변 20개 중 **15개의 답변을 바꿨고** (정규화 후에도 같은 답변은 5개뿐이었습니다). 그런데 점수는 질문 하나만큼 움직여 (20개 중 6개에서 7개가 되었고) 유효하지 않은 답변 수도 3개에서 4개로 늘었습니다. 20개 중 한 문제만큼 점수가 움직인 것은 진전이 아니라 잡음입니다.
* 모델의 사각지점도 옮겨 갔습니다. 기본 프롬프트에서는 모델이 `concept` 또는 `other`라고 답하지 않았습니다. 마지막 줄을 바꾼 뒤에는 `setup` 또는 `notebook`.
<em> 우리는 이 20개 질문에서 모델이 저지른 실수를 </em>살펴본 뒤* 프롬프트를 수정했습니다. 따라서 20개 중 7개라는 결과는 변경된 프롬프트가 새 질문에서 어떤 성능을 낼지에 대한 **공정한 추정치가 아닙니다** . 질문과 프롬프트의 작성자도 같습니다. 이 모든 수치는 벤치마크가 아니라 수업 활동의 일부로 봐야 합니다.

## 오류 하나를 직접 검토하기

점수만으로는 답변이 <em>왜</em> 틀렸는지 알 수 없습니다. 따라서 스크립트는 라벨링을 마칠 때 정답으로 처리되지 않은 모든 질문을 원시 답변과 함께 나열합니다 (위 실행에서는 20개 중 14개였습니다). 그중 일부를 직접 읽어 보세요. 여기서 하나를 단계별로 검토합니다.

*2026-12-11 실행 예시, SDK 2.4.1, 별칭 `qwen2.5-0.5b` (스크립트 실행, 발췌: 14개 항목 중 2개):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**q17 검토 예시**

1. **질문을 읽습니다.** 구체적인 수업 노트북과 그 안의 셀을 언급합니다. 프롬프트에서는 `notebook` 가 "특정 수업 노트북을 실행하는 데 관한 문제나 질문"을 뜻하므로, 정답 라벨은 프롬프트를 따릅니다.
2. **프롬프트의 다른 정의를 읽습니다.** `setup` 는 "소프트웨어, 환경, 커널, 하드웨어 또는 클라우드 작업 공간의 설치나 구성"을 뜻합니다. 여기에는 <em>커널</em>, 이 나옵니다. 이미지를 불러오는 동안 계속 다시 시작되는 커널은 메모리 문제일 수 있으며, 이는 하드웨어 문제입니다. 프롬프트는 두 방향을 모두 가리킵니다.
3. **판정을 내립니다.** 이는 **논쟁의 여지가 있는 정답 라벨** 이며, 라벨 정의도 서로 겹칩니다. 명백한 모델 오류는 아닙니다. 다른 검토자가 합리적으로 `setup`.
4. **를 선택할 수도 있습니다. 어떻게 할지 결정합니다.** 작성된 정답 라벨을 그대로 유지합니다. 모델의 답변을 본 뒤 라벨을 바꾸면 잘못된 이유로 점수가 올라갑니다. 라벨이나 정의를 바꾸고 싶다면 *실행하기 전에* 변경한 뒤 20개 질문 전체를 다시 채점하세요.

**모든 오류가 이와 같은 것은 아닙니다.** q03, "과적합과 과소적합의 차이는 무엇인가요?"를 읽어 보세요. 이 질문은 `ethics`을 받았습니다. 질문을 어떻게 읽어도 `ethics` 가 맞으므로, 이 사례는 명백한 모델 오류입니다. 오류를 유형별로 분류하면 점수만 볼 때보다 더 많은 것을 알 수 있습니다. 그리고 q17의 정답 라벨이 `setup`라면 첫 실행 점수는 20개 중 6개가 아니라 7개가 됩니다. 논쟁의 여지가 있는 라벨 하나가 점수를 한 문제만큼 바꿀 수 있다는 사실은 질문 20개만으로는 얼마나 제한적인 정보밖에 얻을 수 없는지 보여 줍니다.

## 모델이 도구를 호출하게 하기

도구는 <strong>툴</strong> (이라고도 하는 *함수 호출*) 은 모델이 코드에 실행을 요청할 수 있는 일반적인 Python 함수입니다. 모델은 직접 아무것도 실행하지 않습니다. 도구 이름과 인수를 작성할 뿐이며, **실행 여부는 코드가 결정합니다** . 이 수업의 도구는 `lookup_lesson(topic)`에 직접 작성된 표만 읽는 의도적으로 작고 안전한 도구입니다. 파일을 열지 않고, 네트워크를 사용하지 않으며, 수업의 제목과 경로 또는 `foundry_local_labeller.py`를 반환합니다. `error`.

왕복 과정은 네 단계로 이루어집니다:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**모델에서 온 인수를 절대 신뢰하지 마세요.** 인수는 텍스트로 전달되므로 비어 있거나, 너무 길거나, 유형이 잘못되었거나, JSON조차 아닐 수 있습니다. `run_tool_call` 은 조회를 실행하기 전에 도구 이름과 인수를 검사합니다 <em>합니다</em> : 정확히 하나의 키인 `topic`가 있어야 하며, 그 값은 1~60자의 문자열이어야 합니다. 이 호출들은 우리가 직접 만든 것이며 (모델 출력이 아닙니다):

*2026-12-11 실행 예시, SDK 2.4.1 (노트북 실행; 이 블록에는 모델이 관여하지 않습니다):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

이제 모델을 사용한 실제 왕복 과정입니다. 우리는 <em>강제로</em> 첫 단계를 실행하도록 `ToolChoice.REQUIRED`을 사용하므로 데모에서 항상 도구 호출이 표시됩니다.

*2026-12-11 실행 예시, SDK 2.4.1, 별칭 `qwen2.5-0.5b` (스크립트 실행):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

주목할 점:

* **왕복 과정이 제대로 작동했습니다.** 모델은 `{"topic":"perceptron"}`을 작성했고, 코드는 이를 검사한 다음 조회를 실행하고 결과를 다시 전달했습니다. 첫 단계를 강제했기 때문에 이 실행으로는 모델이 스스로 도구 사용을 선택했을지 알 수 없습니다. 그 점은 테스트하지 않았습니다.
* **최종 문장을 도구 결과와 대조합니다.** 첫 문장은 제목과 일치합니다 `Perceptron` 그리고 폴더도 그렇지만, `lessons/3-NeuralNetworks/03-Perceptron/` (모델은 파일 이름을 빠뜨렸습니다 `README.md`). 두 번째 문장은 <strong>도구에서</strong> 가져온 것이 아닙니다. 도구는 제목과 경로만 반환했습니다. 두 번째 문장은 모델이 추가한 것이며, 많은 정보를 담고 있지 않습니다. 도구 결과가 답변의 일부를 뒷받침하더라도 전체 답변을 뒷받침하는 것은 아닙니다.
* **`True` 마지막 줄의.** 은 약한 검사입니다. 답변에 수업 폴더나 경로가 언급되는지만 확인합니다. 답변의 모든 주장이 근거로 뒷받침되는지는 확인하지 않습니다.

## 연습 문제

각 연습에서는 노트북, 스크립트, 이 폴더만 사용하며 추가 다운로드가 필요하지 않습니다.

1. **오류 하나를 직접 검토하기.** 오류 목록에서 *q17이 아닌* 질문 하나를 고르세요. 질문, 정답 라벨, 원시 답변과 판정을 적습니다: *모델 오류*, *논쟁의 여지가 있는 정답 라벨*, *채점기가 지나치게 엄격함* 또는 *프롬프트가 불명확함*. "논쟁의 여지가 있는 정답 라벨"을 선택했다면 어떤 라벨을 지정할지, 그리고 그 이유를 말하세요. 다음 틀을 사용할 수 있습니다:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **기준 점수를 넘기기?** 모델의 점수를 "항상 하나의 라벨만 추측"하는 점수인 20개 중 4개와 비교하세요. 질문이 20개뿐인 상황에서 차이가 의미가 있을 만큼 큰가요? 무엇을 알아내야 할까요?
3. **프롬프트를 바꾸고 공정하게 확인하기.** 시스템 프롬프트를 텍스트 파일에 복사하고, 문구를 바꾼 다음 스크립트를 실행하세요: `--system-prompt-file`. 시도한 모든 문구를 기록하세요. 이 20개 질문을 보면서 문구를 조정하면 새 점수는 더 이상 공정한 추정치가 아닙니다. 실행하기 전에 정답 레이블이 붙은 새로운 질문을 5~10개 작성하고 두 점수를 모두 분모와 함께 보고하세요. <strong>새로운</strong> 정답 레이블이 붙은 질문 <em>실행하기</em> 그리고 두 점수를 모두 분모와 함께 보고하세요.
4. **도구에 새로운 단어 가르치기.** 도구는 아직 "neuron"이라는 단어를 모르기 때문에 `lookup_lesson("neuron")` 오류를 반환합니다. `foundry_local_labeller.py`에서 `"neuron"` Perceptron 항목의 키워드에 `LESSONS` 를 추가하고, `lookup_lesson("neuron")` 를 호출해 이제 Perceptron 강의를 반환하는지 확인하세요. 그런 다음 이 폴더에서 단위 테스트를 실행하세요: `python -m unittest discover -s tests`. SDK와 모델은 필요하지 않습니다. 마지막으로 키워드를 대문자로 시작하도록 바꾸고 테스트를 다시 실행하세요. 어떤 테스트가 실패하며, 조회도 실패하는 이유는 무엇인가요? `"Neuron"` 대문자로 시작하는 단어로 바꾸고 테스트를 다시 실행하세요. 어떤 테스트가 실패하며, 조회도 실패하는 이유는 무엇인가요? (힌트: 조회는 주제를 소문자로 바꾼 다음 비교합니다.)

## 책임 있는 사용

* **매개변수가 5억 개나 되는 모델은 좋은 분류기가 아닙니다.** 위 점수가 그 증거입니다. 또한 프롬프트를 작성한 저자들이 직접 만든 질문 20개에 대한 점수이므로, 벤치마크가 아니라 수업용 연습으로 받아들이세요. 실제 학습자의 메시지를 포함해 실제 사람에 관한 어떤 사항도 이런 모델로 결정하지 마세요.
* **도구를 호출한 뒤에도 모델의 응답을 확인하세요.** "모델이 도구를 호출하게 하기"의 최종 텍스트에는 도구가 반환한 적 없는 주장이 포함되어 있습니다. 답변을 되풀이하기 전에 도구 결과와 대조하세요.
* **가상 데이터나 동의를 받은 데이터를 사용하세요.** 권한이 있고 텍스트가 어디로 전송되는지 알고 있지 않다면 실제 학습자의 메시지, 개인 정보 또는 기밀 정보를 모델에 붙여 넣지 마세요. 로컬에서 실행하면 <em>모델은</em> 컴퓨터에 남아 있습니다. 이 강의에서는 SDK가 필수적이지 않은 원격 측정 데이터를 전송하지 않도록 설정하지만, 네트워크 트래픽을 검사하지 않았으므로 컴퓨터 밖으로 아무것도 전송되지 않는다고 보장할 수는 없습니다. 모델을 다운로드할 때는 네트워크를 사용합니다.
* **도구에 안전장치를 마련하세요.** 모델이 보낸 내용을 검증하고, 필요한 기능만 노출하며, 사람이 승인하지 않는 한 도구는 읽기 전용으로 유지하고, 실행된 내용을 기록하세요. `lookup_lesson` 고정된 표만 읽으며 다른 작업은 하지 않습니다.
* **라이선스를 확인하세요.** 이 강의에서는 메타데이터에 다음과 같이 표시된 모델만 허용합니다: `apache-2.0` 또는 `mit`. 메타데이터는 게시자의 주장일 뿐이므로 모델을 기반으로 무언가를 만들기 전에 라이선스를 읽어 보세요.
* **측정한 내용을 밝히세요.** 점수를 보고할 때는 항상 분모, 모델, SDK 버전, 프롬프트를 함께 밝히고 오류를 확인한 뒤 프롬프트를 변경했는지도 명시하세요.

## 문제 해결

아래 내용은 새로운 시도를 할 때 흔히 생기는 일이며, 어느 것도 여러분의 잘못이 아닙니다.

| 표시되는 내용 | 발생 원인 | 해결 방법 |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` 또는 pip에서 다음이 출력됩니다 `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | 사용 중인 Python 버전이 SDK에서 지원하는 범위보다 최신입니다 | Python 3.11~3.14로 새 가상 환경을 만들고 다시 설치하세요 |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | 코드를 실행하는 환경에 SDK가 없습니다. 노트북에서는 터미널 환경이 아니라 커널 환경을 뜻합니다 | 해당 환경에 요구 사항을 설치한 다음 커널을 다시 시작하세요 |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | 별칭의 철자가 틀렸거나 카탈로그에 해당 별칭이 없습니다 | 다음을 실행하세요: `--list` 결과에서 별칭을 복사하세요. 모델은 다운로드되지 않았습니다 |
| `This model is not downloaded yet ... Nothing has been downloaded.` | 이는 오류가 아니라 동의 절차입니다 | 다음 항목에 동의하거나 `--consent-download`를 확인하고, 아니면 다음 행을 읽으세요 |
| `cached: False` 또는 `downloaded=no`를 확인하세요. 하지만 이미 모델을 다운로드했습니다 | SDK가 모델이 있는 폴더와 다른 폴더를 확인했습니다 | 다음을 추가하세요: `--cache-dir <folder with your downloaded models>` (노트북에서 `CACHE_DIR`) |
| 를 변경했는데 `CACHE_DIR` 노트북에서 바꾼 내용이 적용되지 않았습니다 | SDK가 이미 이 커널에서 실행 중이며 처음 설정한 값을 계속 사용합니다 | 커널을 다시 시작하고 셀을 처음부터 다시 실행하세요 |
| 처음 시작하는 데 시간이 오래 걸리거나 전체 실행에 몇 분이 걸립니다 | 저희가 실행했을 때 SDK를 시작하는 데 20~36초가 걸렸으며, 컴퓨터가 바쁘면 더 오래 걸립니다 | 기다리면서 필요하지 않은 프로그램을 닫으세요. 저희가 실행했을 때 스크립트는 메모리를 최대 약 1.6GB 사용했습니다 |
| 답변이 문장 중간에서 멈추고 다음을 표시합니다 `finish: length` | 토큰 제한에 도달했습니다 | 다음을 높이거나 `max_output_tokens`그대로 받아들이세요. 레이블 지정 단계에서는 의도적으로 그렇게 처리합니다 |
| 점수가 여기 있는 예시와 다릅니다 | SDK 버전, 모델 파일, 하드웨어 또는 프롬프트가 다르면 답변도 달라집니다 | 숫자를 *분모와 함께*, 비교하고 정확한 점수가 아니라 오류 유형을 비교하세요 |
| SDK를 직접 업그레이드한 뒤 도구 단계에서 "죄송하지만 해당 요청은 도와드릴 수 없습니다."라고 답합니다 | 작은 도구 테스트에서 SDK 2.5.0으로 실행했을 때 확인한 내용입니다 ("이 SDK 버전을 지정한 이유"를 참조하세요) | 고정된 버전으로 돌아가거나, 새 버전을 신뢰하기 전에 도구 단계와 단위 테스트를 다시 실행하세요 |
| 도구 단계가 다음을 언급하는 오류와 함께 중단됩니다 `multi-call assistant turn` (스크립트에서 다음을 출력합니다 `FAILED: FoundryLocalException: ...`) | 모델이 한 답변에서 도구 호출을 두 번 요청했지만 `ask_with_tool` 첫 번째 호출의 결과만 반환하며 SDK는 모든 호출에 대한 결과를 요구합니다. 이 강의를 세 번 실행하는 동안에는 이 문제를 보지 못했습니다 (스크립트 두 번과 노트북 한 번 실행) | 다음으로 단계를 건너뛰거나 `--skip-tool`를 바꿔 `ask_with_tool` 모든 호출에 응답하게 하세요. 각 호출 ID마다 하나씩 `ToolResultItem` 동일한 후속 요청에 모두 포함해야 합니다 |

## 플랫폼별 차이

Microsoft 문서에 따르면 Foundry Local은 Windows, macOS (Apple 실리콘) 및 Linux를 지원합니다. **이 강의는 CPU에서 모델을 실행하는 Windows 11 x64 노트북으로 진행했습니다.** 노트북에는 그래픽 프로세서도 있습니다 (GPU) 와 신경망 처리 장치도 있습니다 (NPU)이지만 사용하지 않았습니다. macOS나 Linux에서는 실행하지 않았으므로 고정된 SDK가 해당 운영체제에 설치되는지, 또는 같은 별칭과 CPU 변형이 카탈로그에 있는지 확인할 수 없습니다. 다음을 실행해 `--list` 컴퓨터에서 사용할 수 있는 항목을 확인하세요. 별칭을 찾을 수 없으면 스크립트는 명확한 메시지를 표시하고 아무것도 다운로드하지 않습니다.

이 강의에서는 의도적으로 모델의 **CPU 변형** 을 사용하므로 모든 학습자가 같은 유형으로 실행합니다. 카탈로그에는 GPU 및 NPU 변형도 있을 수 있습니다. 이들은 테스트하지 않았으며 더 빠르거나 다르게 동작할 수 있습니다. 가상 환경을 만들고 활성화하는 명령은 Windows와 macOS 또는 Linux에서 서로 다릅니다 (설치를 참조하세요)그리고 다운로드한 모델의 기본 폴더는 시스템에 따라 다르므로 이미 다운로드한 모델을 스크립트가 찾지 못하면 다음을 추가하세요: `--cache-dir` 이미 다운로드한 모델을 스크립트가 찾지 못하면 추가하세요.

## 테스트한 항목과 테스트하지 않은 항목

| 항목 | 방법 | 상태 |
|---|---|---|
| 채점기, 조회 도구, 인수 검사, 답변 정규화, 동의 결정 | 가짜 모델을 사용한 단위 테스트 62개, SDK 및 모델 없음: `python -W error -m unittest discover -s tests`, Python 3.13.14 | 실행함 |
| 지원 범위 내 다른 버전에서도 동일한 단위 테스트 62개 | SDK가 없는 환경에서 Python 3.11.18, 3.12.16, 3.14.10, 3.15.2를 사용해 Windows 11 x64에서 동일한 명령을 실행 (테스트에는 SDK가 필요하지 않습니다) | 실행함 |
| Python 3.14에 SDK 설치 | Python 3.14.10의 새 가상 환경에서 `pip install -r requirements.txt` 설치했습니다 `foundry-local-sdk` 2.4.1 및 `onnxruntime` 1.31.0을 설치했고 두 패키지 모두 임포트했습니다. 그 환경에서도 테스트 62개가 모두 통과했습니다. 모델은 로드하지 않았습니다 | 실행함 (스모크 테스트) |
| 실제 모델을 사용한 채팅 완성, 20개 질문의 레이블 지정, 도구 왕복 | 스크립트, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (프롬프트를 바꾼 경우를 포함해 두 번 실행) | 실행함 |
| 노트북 | 모델이 이미 컴퓨터에 있는 상태에서 새 커널로 처음부터 끝까지 한 번 실행 | 실행함 |
| 동의 분기 | SDK의 기본 폴더에 모델이 없는 컴퓨터에서 스크립트 실행 | 실행함 |
| 건너뛰기 메시지 | 존재하지 않는 별칭 (Python 3.13.14) 및 Python 3.15.2 (SDK 없이 pip 드라이 런과 스크립트 실행) | 실행함 |
| 다운로드 자체 | | **실행하지 않음** (모델이 이미 컴퓨터에 있었습니다) |
| Python 3.11, 3.12, 3.14에서 실제 모델로 스크립트 실행 및 3.11과 3.12에 SDK 설치 | | **실행하지 않음** |
| macOS, Linux, GPU 및 NPU 변형 | | **실행하지 않음** |
| 다른 모델: `qwen2.5-0.5b`; 모델이 스스로 도구를 선택하게 하기 | | **실행하지 않음** |
| SDK 2.4.1 및 2.5.0에서 진행한 소규모 도구 테스트. 이 폴더의 일부가 아닙니다 | 날씨 도구 하나를 실행한 뒤 결과를 다시 보내는 두 번째 요청: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | 실행함 |
| 이 강의의 자체 스크립트를 사용한 SDK 2.5.0 | | **실행하지 않음** ("이 SDK 버전을 지정한 이유"를 참조하세요) |

## 다음 단계

호스팅 모델을 대신 사용해 보고 싶다면 다음을 참조하세요: [Microsoft Foundry 추가 자료](../X3-Foundry/README.md). 이 방법은 Azure 구독이 필요하고 비용이 발생할 수 있으며, 이 강의에서는 사용하지 않습니다. 로컬 모델이 문장을 벡터로 변환하는 방법을 알아보려면 다음을 살펴보세요: [임베딩 추가 자료](../X4-Embeddings/README.md).

## 이 폴더의 파일

| 파일 | 설명 |
|---|---|
| `README.md` | 이 강의 |
| `X2-FoundryLocal.ipynb` | 실제 실행 한 번의 출력이 저장된 노트북 |
| `foundry_local_labeller.py` | 도우미 코드와 명령줄 스크립트: 채점기, 조회 도구, Foundry Local 어댑터 |
| `support_questions.json` | 정답 레이블이 붙은 가상 질문 20개 |
| `requirements.txt` | 고정된 SDK |
| `tests/test_scorer.py` | 오프라인 단위 테스트 |

## 참고 자료

* [Foundry Local이란?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local 시작하기](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Local SDK 참조](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Local CLI 참조](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (명령줄 도구는 프리뷰 버전입니다)
* [GitHub의 Foundry Local](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->