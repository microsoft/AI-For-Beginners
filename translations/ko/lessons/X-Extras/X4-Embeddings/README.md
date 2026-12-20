# 로컬 모델로 임베딩 비교하기

환영합니다! 이 선택형 추가 자료는 다음과 함께 제공됩니다 [레슨 14, 임베딩](../../5-NLP/14-Embeddings/README.md). 여기서는 **임베딩 모델** (문장을 숫자 목록으로 바꾸는 모델) 을 Foundry Local을 사용해 내 컴퓨터에서 직접 실행해 볼 수 있습니다. 필요한 과정에는 계정, 키, 결제가 필요하지 않으며, 사용자가 동의하기 전에는 모델을 다운로드하지 않습니다.

두 문장의 유사도를 측정하는 두 가지 방법을 비교합니다. 첫 번째 방법은 단순한 **단어 모음** 으로, 두 문장에 공통으로 들어 있는 단어만 셉니다. 두 번째 방법은 실제 임베딩 모델입니다. 두 방법 모두 가상의 강좌 지원 질문 20개를 대상으로 점수를 매기므로, 각 방법이 어디서 실패하는지 직접 확인할 수 있습니다.

다른 레슨은 이 레슨에 의존하지 않으므로, 지금 건너뛰고 언제든 원할 때 돌아와도 됩니다.

## 학습 내용

* 로컬 임베딩 모델로 텍스트를 벡터로 바꾸는 방법과 숫자 1024개로 이루어진 벡터의 모습
* 다음 방법으로 두 텍스트의 유사도를 측정하는 방법 **코사인 유사도**
* 임베딩 모델과 비교할 수 있도록 몇 줄의 Python으로 단어 모음 기준선을 만드는 방법
* 다음 방법으로 기법의 점수를 계산하는 방법 **최근접 이웃, 하나씩 제외하기**, 그리고 점수에는 왜 다음 항목이 필요한지 <em>분모</em> (단순한 백분율이 아니라 "20개 중 15개"처럼 표시)
* 오답 하나를 직접 살펴보고 실수가 방법, 레이블, 데이터 중 어디에서 비롯되었는지 판단하는 방법

## 몇 가지 용어

| 단어 | 여기서의 의미 |
|---|---|
| 임베딩 | 모델이 만든 텍스트의 의미를 나타내는 숫자 목록 |
| 벡터 | 숫자로 이루어진 목록. 여기서는 임베딩에 숫자 1024개, 단어 모음에는 단어별 개수 232개가 사용됩니다 |
| 코사인 유사도 | 두 벡터가 같은 방향을 얼마나 향하는지를 나타내는 -1부터 1까지의 숫자. 값이 높을수록 더 유사합니다 |
| 단어 모음 | 각 단어가 얼마나 자주 나타나는지 세고 순서는 무시하는 방식 |
| 최근접 이웃 | 가장 유사한 <em>다른</em> 항목 |
| 하나씩 제외하기 | 각 질문을 자기 자신은 제외한 나머지 19개 질문과 비교합니다 |
| 정답 레이블 | 어떤 방법도 질문을 보기 전에 정답이라고 결정한 답 |
| 분모 | 점수가 몇 개를 기준으로 하는지 나타내는 전체 개수. "20개 중 15개"에서 분모는 20입니다 |
| 별칭 | Foundry Local 카탈로그에 있는 모델의 짧은 이름 |

## 시작하기 전에

| 필요한 항목 | 세부 정보 |
|---|---|
| Python | 고정된 SDK에서 지정한 범위인 3.11~3.14 |
| 디스크 공간 | Python 패키지에 약 300 MB, 모델 다운로드에 495 MB 정도 (실행 시 디스크에서 511 MB를 사용했습니다) |
| 메모리 | 실행 중 스크립트가 최대 약 1.6 GB를 사용했습니다 (1556 MB) |
| 소요 시간 | 몇 분 정도 여유를 두세요. CPU에서 문장 36개를 임베딩하는 데 32~53초가 걸렸고, 모델이 이미 다운로드된 상태에서 스크립트 전체 실행에는 37~58초가 걸렸습니다 |
| 계정, 키 또는 결제 | 필요 없음 |
| 테스트 환경 | CPU에서 모델을 실행한 Windows 11 x64 노트북 (플랫폼별 차이 참고) |

아직 강좌용 Python 설정을 하지 않았다면 다음 자료부터 시작하세요 [코드 실행 방법](../../0-course-setup/how-to-run.md).

## 설치

이 폴더에서 터미널을 엽니다 (`lessons/X-Extras/X4-Embeddings`) 그리고 다음을 만들어 **가상 환경**, 패키지를 보관하는 전용 폴더입니다.

Windows에서 (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

macOS 또는 Linux에서 (Windows 명령만 테스트했습니다):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` 한 줄이 들어 있습니다: `foundry-local-sdk==2.4.1; python_version < "3.15"`. `==` 일부러 한 버전으로 고정했습니다. 테스트한 버전이며 [레슨 X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) 에서는 최신 버전이 자동으로 더 나은 것은 아닌 이유를 설명합니다. 이 실습은 SDK 2.5.0에서 테스트하지 않았습니다. 다음 표시자는 SDK가 지원하지 않는 Python에서 pip 실행을 중단시키며, 그러면 스크립트도 명확한 메시지를 표시하고 중단됩니다. 패키지는 `python_version < "3.15"` 입니다. 이름이 `foundry-local-sdk`인 패키지는 `foundry-local` 다른 것입니다.

## 다운로드 전에 확인하기

모델은 큰 파일이므로 이 실습에서는 몰래 다운로드하지 않습니다. 먼저 카탈로그에서 제공하는 모델을 확인하세요 (이 명령은 아무것도 다운로드하지 않습니다):

```powershell
python 01_compare_embeddings.py --list
```

*2026-12-12 실행 예시: Windows 11 x64 노트북, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

더 작은 모델을 사용하세요. 8b 모델은 10배 이상 크며, 실행해 보지 않았습니다. 일부러 기본 별칭은 설정하지 않았습니다. 사용할 모델은 직접 선택하세요.

그런 다음 별칭을 사용해 스크립트를 실행합니다. 모델이 없고 다운로드에 동의하지 않았다면, 스크립트는 정보를 출력하고 아무것도 다운로드되지 않았다고 알린 뒤 종료 코드 2로 중단됩니다:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

동의하려면 플래그를 추가하세요. 다운로드는 한 번만 수행됩니다:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### 강좌의 모델 사전 검사에 관한 참고 사항

강좌에는 다음 기능이 있습니다 [모델 사전 검사](../../../etc/model-preflight/README.md) 레슨에서 사용하기 전에 모델을 확인합니다. 다음 모델의 경우 `qwen3-embedding-0.6b` 카탈로그 정보는 허용했습니다 (CPU 변형, 495 MB, `apache-2.0`공개 소스). 하지만 실시간 검사는 채팅 모델이나 도구 호출 모델만 테스트할 수 있습니다. 임베딩 모델은 검사할 수 없고, 어떤 모델도 다운로드하지 않습니다. 따라서 이 실습의 실시간 검사는 실습 자체입니다. 이 스크립트는 작업이 다음 항목이 아니거나 `embeddings` 라이선스가 다음 항목이 아닌 모델을 거부하며 `apache-2.0` 또는 `mit`, 실제 모델로 한 번 실행해 보았습니다 (테스트 내용 참고).

## 1단계: 먼저 예상하기

파일을 엽니다 `support_questions.json`. 가상의 질문 20개와 각 질문의 정답 레이블이 들어 있습니다: `setup`, `notebook`, `concept`, `ethics` 또는 `other`. 예를 들어 "과적합과 과소적합의 차이는 무엇인가요?"의 레이블은 `concept`.

아무것도 실행하기 전에 먼저 예상해 보세요. 20개 중 몇 개의 질문에서 단어 모음과 임베딩 모델 각각이 <em>같은</em> 레이블을 가진 최근접 이웃을 찾을까요? 그런 다음 실습을 실행해 결과와 비교하세요.

## 2단계: 실행하기

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

스크립트는 다음 순서로 다섯 가지 작업을 수행합니다:

1. 모델 정보를 출력하고 확인합니다.
2. 질문 20개와 다음 자료의 문장 16개를 한 번의 요청으로 임베딩하고 `pairs.json` 형태와 소요 시간을 출력합니다.
3. 같은 텍스트에 대해 단어 모음 벡터를 만듭니다 (어휘 항목은 232개입니다);
4. 각 질문에 대해 각 방법으로 가장 유사한 <em>다른</em> 질문을 찾고 정답 레이블을 확인합니다.
5. 각 방법의 점수, 쌍 표, 검토할 질문을 출력합니다.

유용한 옵션: `--limit 10` 질문 앞의 10개만 사용합니다 (그러면 점수는 10개를 기준으로 합니다), 그리고 `--results-json out.json` 벡터를 제외한 점수와 실행 시간을 저장합니다.

*실행 예시 (발췌), Windows 11 x64 노트북, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

같은 컴퓨터에서 네 번 실행한 결과 두 점수는 모두 같았습니다 (20개 중 7개와 20개 중 15개). 달라진 것은 소요 시간뿐입니다. 이것은 <strong>하나의</strong> 작은 실험입니다. 정직한 한계 참고.

## 3단계: 같은 의미인가, 같은 단어인가?

`pairs.json` 에는 가상의 문장 쌍 8개가 있습니다. 네 쌍은 의미는 같지만 공통 단어가 적고 (`same_meaning`), 네 쌍은 공통 단어가 있지만 의미는 다릅니다 (`shared_words`). 스크립트는 두 방법으로 각 쌍의 코사인 유사도를 출력합니다:

| 쌍 | 유형 | 단어 모음 | 임베딩 |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

네 개의 `same_meaning` 쌍에서는 매번 임베딩이 단어 모음보다 더 높은 값을 냈습니다. p05와 p06에서는 의미가 다른데도 단어 모음의 값이 더 높았습니다. p07과 p08은 주의 깊게 살펴보세요. 임베딩은 의미를 공유하지 않는다고 레이블을 붙인 쌍 <em>의미를</em> 에 대해 p07의 점수를 0.964로 매겼는데, 이는 높은 값입니다. 숨길 결과가 아니라 살펴볼 가치가 있습니다. 를 열고 쌍, 레이블, 모델 중 무엇이 문제인지 판단해 보세요. 또한 서로 다른 모델의 코사인 값은 척도가 다르므로 한 모델의 0.6은 다른 모델의 0.6과 같은 뜻이 아니라는 점도 기억하세요. `pairs.json` 그리고 쌍이나 레이블 또는 모델 중 무엇이 잘못되었는지 판단해 보세요. 또한 서로 다른 모델의 코사인 값은 척도가 다르므로 한 모델의 0.6은 다른 모델의 0.6과 같은 뜻이 아니라는 점도 기억하세요.

## 4단계: 오답 하나를 직접 살펴보기

실행 결과 임베딩 방법은 오답이 5개였습니다: q03↔q04, q06, q08, q10. 예를 들어 q03 ("과적합과 과소적합의 차이는 무엇인가요?", 정답 레이블 `concept`) 의 최근접 이웃은 q04였습니다 ("일부 집단을 충분히 대표하지 않는 학습 데이터가 어떻게 불공정한 결과로 이어질 수 있나요?", 정답 레이블 `ethics`) 코사인 유사도 0.581로 q03을 가리켰습니다. 두 질문 모두 모델이 데이터로부터 학습하는 방식에 관한 것이므로, 레이블에 대해서는 의견이 다를 수 있습니다.

직접 오답 하나를 선택하고 다음 세 가지를 생각해 보세요. 다음 중 무엇인가요? <em>모델이</em> 잘못되었나요, <em>레이블에</em> 논쟁의 여지가 있나요, 아니면 <em>데이터가</em> 너무 적어서 방법이 더 나은 이웃을 찾지 못했나요? 각각 한 문장씩 적으세요. 첫 번째 경우에만 모델 오류라고 할 수 있습니다.

## 출력 읽는 방법

* **점수는 분모를 기준으로 한 개수입니다.** "20개 중 15개"는 질문 20개 중 15개에서 같은 레이블을 가진 최근접 이웃이 있었다는 뜻입니다.
* **각 `ERR` 행은** 질문, 최근접 이웃, 코사인 유사도를 보여 줍니다. 이웃의 정답 레이블을 확인하세요.
* **스크립트는 일부러 경고와 함께 끝납니다:** 작은 데이터 집합에서 한 번 실행한 결과일 뿐이며 어떤 방법이 더 나은지 보여 주지는 않습니다.

## 연습 문제

1. **어휘 목록 변경하기.** 에서 `embedding_tools.py`를 찾아 `tokenize` 단어들을 제외하도록 수정하세요 `the`, `a`, `is`, `how` 그리고 `i`. 오프라인 테스트를 실행한 다음 실습도 실행하세요. 단어 모음 점수가 달라졌나요? 분모와 함께 보고하세요.
2. **새 쌍 작성하기.** 에 아홉 번째 쌍을 추가하세요 `pairs.json` 단어 모음은 틀리고 임베딩은 맞힐 것으로 예상하는 쌍을 추가하세요. 실습을 실행해 예상이 맞았는지 확인하세요.
3. **레이블 바꾸기.** 를 `support_questions.json` 새 파일로 복사하고 논쟁의 여지가 있다고 생각하는 정답 레이블 하나를 바꾼 뒤 다음 옵션을 사용해 실행하세요 `--questions your-file.json`. 점수는 어떻게 변했으며, 항목 20개에 대한 점수에서 무엇을 알 수 있나요?
4. **사용하기 `--limit`.** 다음 옵션으로 실행하세요 `--limit 10`. 10개 기준 점수를 20개 기준 점수와 비교할 수 없는 이유는 무엇인가요?
5. **다른 모델 시도하기.** 디스크 공간 5773 MB를 확보할 수 있다면 다음을 실행하세요 `--list` 그런 다음 8b 별칭을 다음 옵션과 함께 실행하세요 `--consent-download`. 실수의 <em>유형</em> 을 비교하세요. 서로 다른 모델의 벡터를 서로 비교하지 마세요.

## 정직한 한계

* **질문 20개는 벤치마크를 만들기에는 너무 적습니다.** 정답이 하나 늘거나 줄면 점수가 5퍼센트포인트 변합니다. 질문과 레이블은 같은 작성자가 만들었습니다.
* **한 번의 실행으로는 어떤 방법이 더 나은지 알 수 없습니다.** 결과는 이 모델, 이 데이터, 이 컴퓨터에 한정됩니다.
* **여기서 사용한 단어 모음은 가능한 가장 단순한 기준선입니다.** 더 나은 기준선은 (예를 들어 드문 단어에 가중치를 주는 방법은) 더 나은 결과를 낼 수 있으며, 우리는 그런 방법을 테스트하지 않았습니다.
* **서로 다른 모델의 벡터는 서로 비교할 수 없습니다** 숫자가 서로 다른 것을 의미하기 때문입니다.
* **가상 데이터만 사용.** 권한이 없는 한 실제 학습자의 메시지나 기밀 정보를 모델에 붙여 넣지 마세요. 스크립트가 텍스트 임베딩을 위해 네트워크 호출을 하지 않으므로 프롬프트는 컴퓨터에 그대로 남습니다. 모델을 다운로드할 때는 네트워크를 사용하며, SDK가 자체 구성 요소를 위해 네트워크에 연결할 수도 있습니다. 네트워크 트래픽은 검사하지 않았습니다.
* **라이선스 확인.** 이 실습에서는 메타데이터에 다음과 같이 표시된 모델만 허용합니다 `apache-2.0` 또는 `mit`. 메타데이터는 게시자가 제공한 정보입니다.

## 비용 및 안전

| 항목 | 예상되는 내용 |
|---|---|
| 비용 | 없음. 계정, 키, 호스팅 서비스가 필요하지 않습니다 |
| 다운로드 | 한 번, 약 495 MB의 `qwen3-embedding-0.6b` (테스트 실행에서는 디스크에서 약 511 MB) |
| 메모리 | 테스트 실행에서 최고 약 1.6 GB |
| CPU 시간 | 네 차례 실행에서 문장 36개의 임베딩에 32~53초 |
| 모델 저장 위치 | 실습 이름을 딴 캐시 폴더: `.ai-for-beginners-x4` 를 전달하지 않으면 사용자 폴더에 저장됩니다 `--cache-dir` |
| 삭제 방법 | 사용 중인 프로그램을 모두 닫은 다음 해당 폴더를 삭제합니다. Windows에서는 (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. macOS 또는 Linux에서는: `rm -rf ~/.ai-for-beginners-x4`. 삭제하면 되돌릴 수 없으므로 먼저 경로를 확인하세요 |

## 문제 해결

| 표시되는 내용 | 발생 이유 | 해결 방법 |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` 또는 pip에 다음이 표시됩니다 `Ignoring foundry-local-sdk: markers ...` | 사용 중인 Python 버전이 SDK에서 지원하는 버전보다 최신입니다 | Python 3.11~3.14로 가상 환경을 만들고 다시 설치하세요 |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | 스크립트를 실행하는 환경에 SDK가 없습니다 | 해당 환경에 요구 사항을 설치하세요 |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | 별칭의 철자가 틀렸거나 카탈로그에 해당 별칭이 없습니다 | 실행하세요 `--list` 목록에서 별칭을 복사하세요. 아무것도 다운로드되지 않았습니다 |
| `This model is not downloaded yet ... Nothing has been downloaded.` | 오류가 아니라 동의 확인 단계입니다 | 다음에 동의하세요 `--consent-download` |
| `cached: False` 모델을 이미 다운로드했더라도 | SDK가 다른 폴더를 확인했습니다 | 추가하세요 `--cache-dir <folder with your downloaded models>` |
| 실행에 1분 이상 걸립니다 | CPU에서 임베딩을 생성하는 작업은 느리며, 컴퓨터가 바쁘면 더 느립니다 | 기다리는 동안 필요하지 않은 프로그램을 닫으세요 |
| 점수가 예시와 다릅니다 | SDK 버전, 모델 파일 또는 하드웨어가 다릅니다 | 수치를 비교하세요 *분모와 함께* 그리고 실수의 유형도 확인하세요 |

## 플랫폼별 차이

Microsoft 문서에 따르면 Foundry Local은 Windows, macOS (Apple 실리콘) 및 Linux를 지원합니다. **이 실습은 모델을 CPU에서 실행하여 Windows 11 x64 노트북에서 진행했습니다.** macOS나 Linux에서는 실행하지 않았으며 GPU 또는 NPU 변형도 사용하지 않았습니다. 모든 학습자가 동일한 방식으로 실행할 수 있도록 실습에서 CPU 변형을 의도적으로 사용합니다.

Microsoft Learn 페이지 'Foundry Local로 텍스트 임베딩 생성'에는 임베딩을 읽는 더 최신으로 보이는 방법이 나와 있습니다 (이라는 `embedding.dimensions` 속성). 이 속성은 고정된 SDK 2.4.1에는 없으므로 이 실습에서는 원시 숫자를 직접 디코딩합니다. 그 코드는 `01_compare_embeddings.py`에 있습니다. 최신 SDK로 업데이트한다면 오프라인 테스트와 실습을 다시 실행하세요.

## 테스트한 항목과 테스트하지 않은 항목

| 항목 | 방법 | 상태 |
|---|---|---|
| 수학, 단어 모음, 최근접 이웃, 점수 계산, 서식 지정, 가짜 SDK를 사용한 SDK 어댑터, 동의 절차, 문서 | SDK와 모델을 사용하지 않는 오프라인 테스트: `python -W error -m unittest discover -s tests`, Windows 11 x64에서 | 실행 완료: Python 3.11.18, 3.12.16, 3.13.14 및 3.14.10에서 테스트 70개 통과 |
| 실제 모델 | 스크립트, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: 네 차례 실행, 첫 실행에서 다운로드 수행 | 실행 완료 |
| `--list`, 알 수 없는 별칭 및 동의 분기 (빈 캐시 폴더, 다운로드된 항목 없음) | Python 3.13.14 | 실행 완료 |
| 8b 모델 | | **실행 안 함** |
| macOS, Linux, GPU 및 NPU | | **실행 안 함** |
| SDK 2.5.0 | | **실행 안 함** |
| 이 README의 bash 명령 | | **실행 안 함** |
| 이 모델에 대한 강의 사전 점검 프로브 | 카탈로그 확인은 통과했습니다. 실시간 프로브는 임베딩 모델에 적용되지 않습니다 (위 참고 사항 참조) | 일부 실행 |

## 오프라인 테스트 실행

```powershell
python -W error -m unittest discover -s tests
```

SDK와 모델이 필요하지 않으며 1초도 걸리지 않습니다.

## 다음 단계

호스팅 모델을 대신 사용해 보려면 다음을 참조하세요 [Microsoft Foundry 추가 자료](../X3-Foundry/README.md). 이 방법에는 Azure 구독이 필요하고 비용이 발생할 수 있으며, 이 실습은 이에 의존하지 않습니다. 소형 채팅 모델을 로컬에서 실행하려면 다음을 참조하세요 [Foundry Local 추가 자료](../X2-FoundryLocal/README.md).

## 이 폴더의 파일

| 파일 | 설명 |
|---|---|
| `README.md` | 이 실습 |
| `01_compare_embeddings.py` | 명령줄 스크립트와 Foundry Local 어댑터 |
| `embedding_tools.py` | 도우미 코드: 코사인, 단어 모음, 최근접 이웃, 점수 계산, 서식 지정 |
| `support_questions.json` | 정답 레이블이 포함된 가상 질문 20개 (X2와 동일한 파일) |
| `pairs.json` | 가상 문장 쌍 8개 |
| `requirements.txt` | 고정된 SDK |
| `tests/test_tools.py` | 도우미 코드와 데이터를 위한 오프라인 테스트 |
| `tests/test_lab.py` | 가짜 SDK를 사용한 스크립트 오프라인 테스트 |
| `tests/test_docs.py` | README와 코드의 일관성을 확인하는 오프라인 테스트 |

## 참고 자료

* [Foundry Local로 텍스트 임베딩 생성](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Foundry Local이란?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK 참조](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [14과: 임베딩](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->