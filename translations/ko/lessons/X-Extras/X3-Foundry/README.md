# 클라우드에서 Microsoft Foundry 사용하기 (선택 추가 학습)

> **2026-12-11에 GlobalStandard gpt-5.4-mini 배포가 있는 Foundry 프로젝트에서 실시간 검증됨**, 네이티브 배포만 사용한 경우입니다. **실시간 검증 안 됨:** 프로젝트 연결, 기타 모델, 유일한 역할이 Foundry User인 경우, HTTP 429 제한, 잘못된 도구 인수, Python 3.13을 사용하는 Windows 이외의 모든 시스템 (참조 [테스트한 항목과 테스트하지 않은 항목](#what-we-tested-and-what-we-did-not)).
>
> **이 추가 학습에는 Azure 구독이 필요하며 비용이 발생할 수 있습니다** (참조 [비용](#cost)). 구독이 없다면 다음으로 시작하세요. [Foundry Local](../X2-FoundryLocal/README.md). 이 기능은 계정 없이 컴퓨터에서 모델을 실행합니다.

환영합니다! 대부분의 과정에서는 코드가 자신의 컴퓨터에서 실행됩니다. 이 선택 추가 학습에서는 모델이 <strong>클라우드</strong>, 내부의 **Microsoft Foundry 프로젝트** 에서 실행될 때 무엇이 달라지는지 보여 줍니다. 본인 또는 강사가 소유한 프로젝트에서 첫 요청을 보내고, 모델이 프로젝트에 연결되는 방법을 알아보고, 간단한 **프롬프트 에이전트**, 를 만들고 호출한 다음, 동일한 20개의 라벨링 질문을 **Microsoft Agent Framework**, 의 두 가지 경로를 통해 실행해 하나의 고정된 루브릭으로 비교합니다.

다른 강의는 이 강의에 의존하지 않으므로 지금 건너뛰고 원할 때 돌아와도 됩니다.

| 파트 | 파일 | 수행 내용 |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | 배포 이름 뒤에 어떤 모델이 있는지 확인한 다음, 짧고 가상의 프롬프트 하나를 전송합니다 |
| 2 | [`02_model_connections.md`](02_model_connections.md) | 모델이 프로젝트에 연결되는 두 가지 방법을 알아보고, 프로젝트에 무엇이 있는지 나열합니다 (읽기 전용) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | 버전이 지정된 프롬프트 에이전트를 일회용 이름으로 만들고 호출한 다음 삭제합니다 |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | 같은 질문과 루브릭을 두 가지 Agent Framework 경로로 실행하고 결과를 비교합니다 |
| 5 (선택 사항) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | 간단한 텍스트 전용 **에이전트 스킬**, 을 사용하거나 사용하지 않고 같은 질문을 실행해 모델이 스킬을 불러오는 시점을 확인합니다 |

## 배우게 될 내용

* Foundry 프로젝트, 프로젝트 엔드포인트, 모델 배포란 무엇인지
* API 키 대신 Microsoft Entra ID로 로그인하는 방법과 필요한 역할
* Azure AI Projects SDK로 Responses API에 요청을 보내는 방법과 배포 이름 뒤에 실제로 어떤 모델이 있는지 확인하는 방법
* 네이티브 배포와 다른 리소스의 모델에 연결하는 프로젝트 연결의 차이
* 버전이 지정된 프롬프트 에이전트를 만들고, 호출하고, 삭제하는 방법
* 같은 작업과 루브릭을 사용해 애플리케이션 소유 에이전트와 서비스 관리 에이전트의 차이를 알아봅니다
* 고정된 루브릭으로 답변을 채점하고, 분모를 보고하며, 오류 하나를 직접 검토하는 방법
* 에이전트 스킬이란 무엇인지, 단계별로 모델에 연결되는 방법, 신뢰하기 전에 스킬을 검토하는 방법 (선택 파트 5)
* 실행 전에 첫 요청, 에이전트 실행, 전체 강의에 들 수 있는 비용

## Microsoft Foundry란?

**Microsoft Foundry** 는 AI 앱과 에이전트를 구축하기 위한 Microsoft의 클라우드 플랫폼입니다. 작업은 <strong>프로젝트</strong>. 에서 구성합니다. 프로젝트에는 **모델 배포**, 와 에이전트, 다른 리소스에 대한 연결이 포함되며, 하나의 웹 주소인 **프로젝트 엔드포인트**. 가 있습니다. 코드는 **Microsoft Entra ID**, 로 로그인합니다. 이는 Azure 계정을 보호하는 로그인 서비스이며, 서비스는 <strong>역할</strong>.

을 통해 계정이 수행할 수 있는 작업을 결정합니다. 이 추가 학습에서 사용하는 몇 가지 용어는 다음과 같습니다.

| 용어 | 여기서의 의미 |
|---|---|
| Foundry 프로젝트 | 배포, 에이전트, 연결을 보관하는 Azure 구독 내 작업 공간 |
| 프로젝트 엔드포인트 | 다음 형식으로 된 프로젝트의 웹 주소 `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. 비밀 정보는 아니지만 공개적으로 게시하지 마세요 |
| 모델 배포 | 프로젝트에서 호출할 수 있는 이름이 지정된 모델 사본입니다. 배포를 만드는 사람이 이름을 선택하므로, 배포 이름은 별칭일 뿐 어떤 모델인지 증명하지는 않습니다 |
| Responses API | 스크립트에서 프롬프트를 보내고 답변을 받는 데 사용하는 요청 형식입니다. 프로젝트 엔드포인트에서는 OpenAI Responses API와 호환됩니다 |
| Microsoft Entra ID | Microsoft의 로그인 서비스입니다. 한 번 로그인하면 `az login`스크립트에서 그 로그인 정보를 재사용합니다. API 키는 사용하지 않습니다 |
| 역할 | Azure의 권한 집합입니다. 이 추가 학습에 필요한 최소 권한 역할은 **Foundry User** (참조 [필요한 역할](#the-role-you-need-foundry-user)) |
| 토큰 | 대략 짧은 단어 하나나 단어의 일부에 해당하는 작은 텍스트 조각입니다. 모델은 토큰을 읽고 쓰며, 서비스는 보통 토큰 단위로 요금을 청구합니다 |
| 프롬프트 에이전트 | 이름과 버전 번호로 프로젝트에 저장되는 모델, 지침, 선택적 도구 |
| 도구 | 모델이 코드에 실행해 달라고 <em>요청할</em> 수 있는 일반 함수입니다. 여기서는 강의 내용을 읽기 전용으로 조회합니다 |
| Microsoft Agent Framework | Python 및 .NET으로 에이전트를 구축하기 위한 Microsoft의 오픈 소스 라이브러리입니다. 이 추가 학습에서는 Python 패키지를 사용합니다 |

Foundry는 시간이 지나며 이름이 변경되었습니다. 이전 페이지와 스크린샷에는 *Azure AI Foundry* 또는 *Azure AI Studio*, 라고 표시되어 있을 수 있으며, 역할 이름도 변경되었습니다. Foundry 포털에서 **New Foundry** 토글이 켜져 있는지 확인하세요. 아래 단계는 새 포털을 기준으로 합니다.

## Foundry Local인가요, 호스팅된 Foundry 프로젝트인가요?

두 경로 모두 *Foundry*, 라는 단어를 사용하지만 서로 다른 것입니다. Foundry Local은 컴퓨터에서 모델을 실행합니다. 호스팅된 Foundry 프로젝트는 클라우드에서 모델을 실행합니다.

| | Foundry Local ([다른 추가 학습](../X2-FoundryLocal/README.md)) | 호스팅된 Foundry 프로젝트 (이 추가 학습) |
|---|---|---|
| 모델 실행 위치 | 자신의 컴퓨터 | 클라우드, 배포가 위치한 Azure 지역 |
| 필요한 것 | 계정, 키 또는 결제 불필요 | Azure 구독, Foundry 프로젝트, 모델 배포, 역할 |
| 비용 | 서비스 비용 없음. 컴퓨터의 프로세서와 디스크를 사용합니다 | 일반적으로 토큰 단위로 요금이 청구되므로 실행할 때마다 비용이 듭니다 |
| 로그인 | 없음 | Microsoft Entra ID (`az login`) |
| 모델 | 선택하여 다운로드한 모델 | 배포 이름 뒤에 있는 모델입니다. 이름은 식별자가 아니므로 스크립트 01에서 실제 모델을 조회합니다 |
| 텍스트가 전송되는 위치 | 프롬프트와 답변이 컴퓨터에서 처리됩니다 | 프롬프트가 서비스로 전송됩니다. 가상의 데이터나 동의를 받은 데이터만 사용하세요 |
| 모델 사용 가능 여부를 유지하는 주체 | 디스크에 파일로 보관하는 사용자 | 서비스와 배포 소유자입니다. 모델은 공개된 일정에 따라 지원이 종료됩니다 |
| 발생할 수 있는 문제 | 대용량 다운로드, 느린 컴퓨터 | 로그인 또는 역할 문제, 할당량 제한 (HTTP 429), 배포 누락 또는 지원 종료, 예상치 못한 청구 |
| 적합한 용도 | 계정 없이 학습하기 | 공유 수업 프로젝트, 서비스가 저장하는 에이전트, 실제 프로젝트에 필요한 습관 익히기 |

이 모든 것이 처음이라면 먼저 [Foundry Local 추가 학습](../X2-FoundryLocal/README.md) 을 진행하세요. 첫 단계로 구독이 필요 없으며, 이 추가 학습에서 다시 사용하는 채점 개념을 익힐 수 있습니다.

호스팅된 모델은 프로젝트 없이도 해당 모델이 포함된 Azure 리소스의 주소를 통해 직접 호출할 수 있습니다. 이 경로에는 에이전트, 평가 또는 Foundry 플랫폼 도구가 없으므로 이 추가 학습에서는 사용하지 않으며 테스트도 하지 않았습니다.

## 각 항목의 소유자는 누구인가요?

스크립트 01은 가장 간단한 경우입니다. 코드가 프로젝트의 배포에 프롬프트를 바로 보내며, 응답 외에는 아무것도 저장되지 않습니다 (참조 [비용](#cost)). 스크립트 03과 04에서는 <em>에이전트</em>, 를 추가합니다. 여기서 <em>에이전트</em> 는 서로 다른 두 가지 의미일 수 있습니다. 스크립트 04를 실행하기 전에 이 표를 읽어 보세요.

| | 경로 1: 애플리케이션 소유 (`Agent` + `FoundryChatClient`) | 경로 2: 서비스 관리 (`FoundryAgent`) |
|---|---|---|
| 정의 | Python 프로세스에서 실행되고 배포를 호출하는 `Agent` 객체 | 프로젝트에 저장되고 이름과 버전 번호가 지정된 에이전트의 클라이언트 |
| 지침과 루브릭의 소유자 | 스크립트 | 저장된 에이전트 버전 (스크립트 04에서는 같은 텍스트로 일회용 에이전트를 만듭니다) |
| 도구 선언 주체 | 스크립트 | 저장된 에이전트 버전 |
| 함수 실행 주체 | 스크립트 | 스크립트입니다. 서비스는 함수를 실행하지 않고 `lookup_lesson`코드에 실행을 요청합니다 |
| 모델 | 에 지정된 배포 `FOUNDRY_MODEL_DEPLOYMENT` | 에이전트 버전 안에 저장된 (모델 또는 연결) 입니다. 이 경로에서는 Agent Framework에 모델 설정을 전달하지 않습니다 |
| 프로젝트에 저장되는 항목 | 기본적으로 30일 동안 보관되는 응답 | 에이전트와 해당 버전, 응답 |
| 정리해야 하는 항목 | 직접 만든 항목 없음 | 일회용 에이전트입니다. 스크립트는 이를 `finally` 블록 |
| 에서 삭제합니다 | 비용이 발생하는 항목 | 모델 토큰 (모델 토큰입니다. 에이전트 실행 비용에는 모델 호출과 도구 비용이 포함됩니다. 이 추가 학습에서는 서비스 측 도구를 사용하지 않습니다) |

* **각 질문은 새로 시작합니다** 두 경로 모두 그렇습니다. 하나의 질문 안에서는 도구 호출 후의 후속 요청이 ID로 이전 응답을 참조합니다. 두 경로 모두 해당 후속 요청에 `previous_response_id` 을 전송합니다. 실시간 실행에서 실제 서비스가 스크립트 03과 스크립트 04의 두 경로 모두에서 이 후속 요청을 수락하는 것을 확인했습니다.
* Python 프로세스의 `Agent` 은 **Foundry에서 호스팅되는 에이전트가** 아닙니다. 호스팅된 에이전트 배포와 여러 에이전트로 구성된 시스템 구축은 이 추가 학습의 범위에 포함되지 않습니다.
* 스크립트에서는 이전 Assistants API의 (스레드와 실행) 을 사용하지 않으며, 미리 보기 전용 기능도 사용하지 않습니다.

## 시작하기 전에

수업에서는 보통 강사가 프로젝트, 배포, 역할을 준비합니다. 혼자 진행한다면 Microsoft의 [Foundry 리소스 설정 빠른 시작](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) 을 참고하세요.

| 필요한 것 | 세부 정보 |
|---|---|
| Azure 구독 | 본인, 학교 또는 강사의 구독입니다. 이 추가 학습에는 비용이 들 수 있으므로 먼저 [비용](#cost) 을 확인하세요 |
| Foundry 프로젝트 | Foundry 포털에서 만들며 주소는 [ai.azure.com](https://ai.azure.com) 입니다. 포털의 **New Foundry** 토글을 켜야 합니다. 프로젝트 엔드포인트가 필요합니다 |
| 해당 프로젝트의 모델 배포 | 할당량이 있는 지역에서 Responses API와 도구 호출을 지원하는 모델의 배포가 필요합니다. 이 추가 학습에서는 특정 모델을 권장하지 않습니다. 사용할 배포를 강사에게 문의하세요. 수업이 끝난 뒤에도 최소 6개월 동안 사용할 수 있어야 하므로 지원 종료 날짜를 확인하세요 |
| Microsoft Entra 로그인 | 로그인된 Azure CLI. 다음 명령으로 로그인합니다. `az login` ([설치 방법](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| 역할 | **Foundry User** 프로젝트 또는 Foundry 리소스에 대한 역할 (아래 참조) |
| Python | 3.11~3.14. 이 범위를 벗어나면 스크립트가 메시지를 표시하고 중단됩니다. 실시간 실행에서는 Windows의 Python 3.13.14를 사용했습니다. 오프라인 테스트는 Windows의 Python 3.11, 3.12, 3.13, 3.14에서 통과했습니다 |
| 디스크 공간 | Python 패키지용 약 110MB |
| 소요 시간 | Windows에서 한 번 측정한 값이며 보장값은 아닙니다. 스크립트 01은 약 10초, 스크립트 03은 약 24초가 걸렸습니다 (그중 약 11초는 에이전트를 만드는 데 걸렸습니다), 스크립트 04는 `--limit 5` 약 36초, 스크립트 04 전체는 약 78초가 걸렸습니다. 로그인 라이브러리가 다른 자격 증명 소스를 시도한 뒤 `az login` 세션을 사용하므로 로그인에 약 1초가 추가될 수 있습니다. Python에서 큰 패키지를 불러오기 때문에 각 스크립트를 처음 실행할 때는 더 오래 걸릴 수 있습니다 (사용량이 많은 Windows 컴퓨터에서 오프라인으로 실행한 경우 일부는 30~60초가 걸렸습니다) |

아직 과정용 Python을 설정하지 않았다면 먼저 [코드 실행 방법](../../0-course-setup/how-to-run.md).

### 필요한 역할: Foundry User

**Foundry User** 는 에이전트를 구축하고 테스트하며 배포된 모델을 사용하는 사용자에게 Microsoft Learn이 권장하는 최소 권한 역할입니다. Owner나 Contributor가 아니라 이 역할을 요청하세요. **Foundry User만으로 충분한지는 확인되지 않았습니다 (검증되지 않음):** 실시간 실행에 사용한 계정에는 더 광범위한 역할도 할당되어 있었으므로, 해당 실행만으로는 Foundry User만으로 가능한 작업을 알 수 없습니다.

* **이름:** Foundry User의 이전 이름은 **Azure AI User** 였으며, Microsoft가 Foundry 역할 이름을 변경하면서 현재 이름이 되었습니다. 권한은 변경되지 않았습니다. 이름 변경이 진행되는 동안 이전 페이지와 포털의 일부 위치에는 이전 이름이 계속 표시될 수 있습니다.
* **범위:** Microsoft의 역할 페이지에는 다음에 할당하라고 나와 있습니다 **Foundry 리소스**, SDK 개요에는 다음에 할당하라고 나와 있습니다 **Foundry 프로젝트**. 프로젝트에서 권한을 요청하고, 로그인이나 호출이 계속 실패하면 리소스에서도 요청하세요. 이 추가 자료의 모든 호출에 어느 범위가 충분한지는 확인하지 않았습니다.
* **할 수 없는 작업:** 프로젝트나 계정을 만들거나, 모델 배포를 관리하거나, 에이전트를 게시할 수 없습니다. 이 추가 자료에는 그런 작업이 필요하지 않습니다.
* **읽기 전용 조회:** 스크립트 01과 04는 배포의 세부 정보를 읽고, 2부에서는 배포와 연결을 나열합니다. 실제 실행에서는 이 조회가 작동했지만 계정에 더 광범위한 역할이 부여되어 있었으므로 Foundry User만으로 읽을 수 있는지는 확인하지 않았습니다. 조회가 거부되면 스크립트는 모델 ID가 `UNVERIFIED` 로 표시하고 사용자가 지정한 배포로 계속 진행합니다. 다른 배포로 전환하지 않습니다.
* **역할을 부여하는 사람:** 프로젝트 또는 리소스의 소유자입니다. Foundry 포털에서 소유자는 <strong>관리</strong>, 를 연 다음 **프로젝트 세부 정보**, 를 연 다음 <strong>사용자</strong>, 를 연 다음 **사용자 추가**.
* **스크립트에서:** Microsoft Learn은 이름 변경이 적용되는 동안 역할 이름 대신 역할 정의 ID를 사용할 것을 권장합니다. 이 추가 자료는 코드에서 역할을 할당하지 않으므로 둘 다 필요하지 않습니다.

스크립트는 API 키를 사용하지 않습니다. 키는 역할 확인을 건너뛰므로 Microsoft Entra ID만 사용합니다. 자세한 내용은 [역할 페이지](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) 를 참조하세요.

### 지역 및 할당량

배포는 하나의 Azure 지역에 있으며 모든 모델이 모든 지역에서 제공되는 것은 아닙니다. 각 배포는 다음을 사용합니다. <strong>할당량</strong>: 구독, 지역, 모델별로 설정되며 분당 토큰 수로 측정되는 한도입니다. 여러 학습자가 하나의 배포를 공유하거나 스크립트 04를 연달아 여러 번 실행하면 서비스가 **HTTP 429** (요청이 너무 많음)이라는 응답을 보낼 수 있습니다. 그러면 스크립트에 "요금 또는 할당량 한도 (HTTP 429)"라고 표시됩니다. 1분 기다렸다가 다시 실행하거나 강사에게 할당량을 늘려 달라고 요청하세요. 더 적은 양을 실행하려면 `python 04_agent_framework.py --limit 5`을 사용하세요. 할당량을 보려면 다른 역할이 필요할 수 있으니 강사에게 문의하세요.

자세한 내용은 Microsoft의 다음 페이지를 참조하세요. [할당량](https://learn.microsoft.com/azure/foundry/how-to/quota) 및 [지역별 가용성](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### 비용

> **이 스크립트를 실행하는 데는 비용이 듭니다.** 실제 실행에서 요청 수와 토큰 수를 한 번 측정했지만, 가격은 제시하지 않으며 비용이 얼마인지 알려드릴 수 없습니다. 실행하기 전에 비용을 추정할 때 이 절을 참고하세요.

<em> 표준 배포 유형은 <strong>토큰당</strong>: 요금을 부과합니다. 프롬프트의 토큰과 답변의 토큰이 모두 포함됩니다. 반면 </em>프로비저닝된* 배포 유형은 요청을 처리하는지 여부와 관계없이 예약된 용량에 대해 시간 단위로 요금을 부과합니다. 스크립트 01은 배포 유형을 출력합니다.
* 에이전트 실행에는 모델 호출 비용과 서비스가 실행하는 도구 비용이 청구됩니다. 이 추가 자료는 서비스 측 도구를 사용하지 않습니다.
* 모델, 지역, 배포 유형에 따라 다르므로 가격은 제시하지 않습니다. Microsoft의 [비용 추정 가이드](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) 를 사용해 보유한 가격표를 적용하세요.

| 스크립트 | 전송하는 요청 수 (최소) | 그중 모델 호출 수 (최소) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| 2부의 목록 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (질문 20개 전체) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (질문 20개 전체) | 41 | 40 |

<em>요청에는</em> 읽기 전용 조회와 에이전트 생성 및 삭제 호출이 포함됩니다. *모델 호출은* 토큰을 사용하는 Responses 요청입니다. 횟수는 <strong>최솟값</strong>: 입니다. 모델이 도구 질문에서 도구를 한 번 호출하고 분류 질문에서는 호출하지 않는다고 가정한 수치입니다. 도구를 더 자주 호출하면 스크립트가 보내는 요청도 늘어나며, 정해진 한도까지 증가할 수 있습니다. 실제 실행에서 전체 스크립트 04는 요청 49개를 보냈고 그중 45개가 모델 호출이었습니다. 경로 2에서 모델이 분류 질문 하나에도 도구를 호출했기 때문입니다. 스크립트 05의 최솟값은 배포 조회 1회에 더해 두 번의 실행에서 각 질문당 모델 호출 1회입니다. 모델이 스킬을 불러오거나 파일을 읽을 때마다 실행 B에서는 모델 호출이 하나 더 전송됩니다. (질문당 최대 3회 추가)그리고 각 호출은 스킬의 텍스트를 반복해서 포함하므로 입력 토큰이 늘어납니다. 실제 실행 한 번에서 `--limit 5` 모델 호출 13회가 발생했습니다 (실행 A에서 5회, 실행 B에서 8회). 실행 B는 입력 토큰 6,706개를 읽은 반면 실행 A는 624개를 읽었습니다.

스크립트 04를 끝까지 실행하면 대략 10,000~15,000개의 토큰을 사용합니다. 프롬프트 크기를 기준으로 한 대략적인 추정치입니다. 실제 실행 한 번에서 두 경로를 합쳐 약 12,400개의 토큰이 측정되었습니다. 스크립트 04는 완료되면 실제 합계를 출력합니다.

* Azure에 비용 데이터가 표시되기까지 8~24시간이 걸릴 수 있습니다. Azure Cost Management에서 예산을 설정하면 알림을 받을 수 있지만 지출이 중단되지는 않습니다. 자세한 내용은 [비용 관리](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* 더 이상 필요하지 않은 항목은 삭제하세요 (참조: [9단계](#step-9-clean-up)).

## 단계

모든 명령은 이 폴더에서 실행하세요 (`lessons/X-Extras/X3-Foundry`), 같은 터미널 창에서 실행합니다.

### 1단계: 가상 환경을 만들고 패키지 설치하기

가상 환경은 **가상 환경** Python 패키지를 별도로 보관하는 전용 폴더입니다. 가상 환경을 사용하면 이 패키지들이 강의의 `ai4beg` 환경과 분리됩니다.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS 또는 Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` 는 테스트를 거친 정확한 버전을 고정합니다. 더 최신 버전도 있지만 테스트하지 않았습니다. 업그레이드한다면 먼저 오프라인 테스트를 실행하세요. 자세한 내용은 (참조: [오프라인 테스트 실행](#run-the-offline-tests)).

### 2단계: 로그인하기

```text
az login
```

브라우저 창이 열립니다. 다음 역할이 있는 계정을 선택하세요. **Foundry User** 역할. 여러 테넌트에 속해 있다면 (조직)을 추가하여 올바른 조직을 선택하세요. `--tenant <your-tenant-id>` 를 선택하세요.

스크립트는 `DefaultAzureCredential`를 사용합니다. 이 도구는 컴퓨터에서 로그인 정보를 찾으며, 여기에는 `az login` 세션도 포함됩니다. 여러 소스를 순서대로 시도하며, 첫 번째로 확인하는 것은 `AZURE_` 환경 변수입니다. 다른 작업을 위해 이런 변수를 설정해 두었다면 다른 ID로 로그인할 수 있습니다. 예상치 못한 권한 오류가 발생하면 이 터미널에서 해당 변수를 제거한 다음 `az account show` 를 실행하여 어떤 계정이 `az login` 사용 중인지 확인하세요.

### 3단계: 환경 변수 두 개 설정하기

환경 변수는 **환경 변수** 터미널이 여기서 시작하는 프로그램에 전달하는 이름이 있는 설정입니다. 스크립트는 다음 두 변수에서 설정을 읽습니다.

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS 또는 Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

꺾쇠괄호를 포함해 각 자리 표시자를 바꾸세요.

* **`FOUNDRY_PROJECT_ENDPOINT`:** 를 열고 [ai.azure.com](https://ai.azure.com) 에서 **새 Foundry** 전환을 켜고 프로젝트를 선택한 다음 프로젝트 시작 페이지에서 프로젝트 엔드포인트를 복사하세요. 일부 페이지에서는 이 페이지를 <em>홈</em> 또는 <em>개요</em>.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** 라고 합니다. 모델 이름이 아니라 배포의 <em>이름</em> 을 사용하세요. 다음 메뉴를 확인하세요. <strong>빌드</strong>, 를 연 다음 <strong>모델</strong> (이라고 표시된 페이지도 있으며 <strong>빌드</strong>, 를 연 다음 <strong>배포</strong>)를 선택합니다. 메뉴 이름과 위치는 바뀔 수 있으므로 찾을 수 없다면 강사에게 문의하세요.

스크립트는 이 두 설정만 읽습니다. 로그인 라이브러리는 자체 `AZURE_` 변수도 읽습니다 (2단계 참조). 스크립트는 `.env` 파일을 읽지 않으며 두 설정 모두 기본값이 없습니다. 의도된 동작입니다. 스크립트는 사용자가 선택하지 않은 모델을 절대 사용할 수 없습니다. 설정이 누락되면 스크립트가 중단되고 이를 알려줍니다. 이 변수에 키를 넣거나 변수 값을 커밋하지 마세요. 새 터미널 창을 열 때마다 다시 설정해야 합니다.

### 4단계: 첫 번째 응답 보내기

```text
python 01_first_response.py
```

스크립트는 두 가지 작업을 합니다.

1. 배포를 **조회한 다음** 배포 정보를 (읽기 전용으로) 출력합니다. 프로젝트에 표시된 배포 이름 뒤의 게시자, 모델, 버전, 배포 유형 및 기능을 확인할 수 있습니다. 배포 이름은 별칭일 뿐이므로 답변을 신뢰하기 전에 이 보고서를 읽으세요. 보고서에는 클라우드, 지역 또는 업그레이드 정책이 표시되지 않습니다. 포털에서 이를 확인하고 모델의 [지원 종료 날짜](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. 를 확인하세요. (한 문장으로 퍼셉트론이 무엇인지 설명하세요.) 라는 짧은 가상 프롬프트 하나를 `responses.create`와 함께 보내고 답변, 서비스가 보고하는 이름을 `Model:` 줄에 출력합니다 (실제 실행에서는 배포 이름이 표시되었습니다. 실제 모델을 확인하려면 앞의 배포 보고서를 읽으세요.). 지연 시간과 토큰 수도 출력합니다. 지연 시간에는 첫 로그인에 걸린 시간도 포함됩니다.

비용: 요청 2회, 모델 호출 1회. 조회가 거부되면 스크립트는 모델 ID가 **확인되지 않음** 으로 표시하고 사용자가 지정한 배포로 프롬프트를 보냅니다. 다른 배포를 시도하지 않습니다.

### 5단계: 모델 연결에 대해 알아보기 (선택 사항)

를 여세요 [`02_model_connections.md`](02_model_connections.md). A부는 연결을 설정하는 강사용 안내서입니다. B부는 학습자를 위한 읽기 전용 연습입니다. 짧은 스크립트를 `list_models.py` 에 복사해 실행하면 프로젝트의 배포와 연결을 나열합니다 (이름, 모델, 유형만 표시하며 주소나 키는 표시하지 않습니다).

```text
python list_models.py
```

비용: 요청 2회, 모델 호출 없음.

### 6단계: 프롬프트 에이전트 만들기, 호출하기, 삭제하기

```text
python 03_prompt_agent.py
```

스크립트는 고유한 일회용 이름으로 프롬프트 에이전트를 만듭니다 (`ai4beg-disposable-` 뒤에는 무작위 문자 12개가 붙습니다)저장된 버전을 다시 읽어 어떤 모델을 사용하는지 표시합니다 (또는 연결) 한 다음 분류 질문과 도구 질문을 하나씩 보내고, 마지막에 에이전트를 삭제합니다. 정리 작업은 `finally` 블록 안에 있으므로 문제가 발생해도 실행됩니다. 비용: 요청 6회, 모델 호출 3회. 실제 실행에서는 에이전트를 만드는 데 약 11초가 걸렸으므로 기다리는 동안 스크립트를 중단하지 마세요.

### 7단계: Agent Framework의 두 경로 비교하기

먼저 소규모로 실행한 다음 전체 실행을 해 보세요.

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` 질문 20개 중 처음 N개만 실행합니다. 두 경로에는 동일한 질문, 지침, 평가기가 사용되므로 차이는 에이전트의 소유 주체에서 비롯됩니다. 자세한 내용은 (참조: [소유 주체는 누구인가요?](#who-owns-what)). 경로 2는 이름과 버전이 고정된 일회용 에이전트 하나를 만들고 마지막에 삭제합니다. 지정한 모델이나 연결을 사용할 수 없거나 다른 문제가 발생하면 스크립트가 명확한 메시지를 표시하고 중단됩니다. 다른 모델로 대체하지 않습니다.

스크립트는 도구 경로도 확인합니다. 도구인 `lookup_lesson`는 길이가 1~60자인 문자열만 허용하며, 조건에 맞지 않는 인수는 함수에 전달되지 않습니다.

### 8단계: 에이전트 스킬을 사용하거나 사용하지 않고 동일한 질문 실행하기 (선택 사항)

```text
python 05_agent_skill.py --limit 5
```

에이전트 스킬은 **에이전트 스킬** 라는 파일이 들어 있는 폴더입니다 `SKILL.md`: 맨 위에는 짧은 설명이, 그 아래에는 지침이 있습니다. 이 형식은 공개 사양입니다 (Agent Framework 페이지에서 링크한 Agent Skills 사양이며, [참고 자료](#references))에 연결되어 있습니다. Microsoft Agent Framework는 사용자의 디스크에 있는 이러한 폴더를 읽습니다. 이 폴더의 스킬은 [`skills/support-triage/`](skills/support-triage/SKILL.md)입니다. 다섯 가지 레이블의 동률 처리 방법을 안내하는 일반 텍스트입니다. 스크립트는 각 단계를 출력합니다.

1. **탐색.** 코드가 폴더를 읽습니다. 모델에는 스킬의 이름과 설명만 전달됩니다.
2. **로드.** 질문에 적합한 스킬이 있으면 모델이 이름으로 스킬을 요청합니다 (도구 `load_skill` 를 통해)합니다. 코드는 `SKILL.md`의 텍스트를 반환합니다. 서비스가 아니라 코드가 도구를 실행합니다.
3. **자세히 알아보기.** 모델은 폴더에 있는 추가 파일 하나를 요청할 수 있습니다 (도구 `read_skill_resource` 를 통해).

합니다. 실행 A에서는 강의 평가 기준만 사용합니다. 실행 B에서는 동일한 평가 기준, 질문, 평가기에 스킬을 더해 사용합니다. 스크립트는 각 실행의 점수와 분모, 모델이 스킬을 로드한 질문 수, 스킬로 인해 추가된 요청과 토큰을 출력합니다. 모델이 스킬을 전혀 로드하지 않을 수도 있으며, 그런 경우 스크립트가 이를 알려줍니다. **질문 5개 또는 20개를 한 번 실행하는 것만으로 스킬이 도움이 된다고 입증할 수는 없습니다**, 그리고 스킬은 토큰과 요청을 추가합니다.

**프로젝트에 아무것도 저장되지 않습니다.** Route 1은 애플리케이션이 소유하므로 skill은 Python 프로세스 안에 있으며 스크립트는 프로젝트에 에이전트, skill 또는 다른 객체를 만들지 않습니다. 삭제할 것이 없습니다. 이 추가 항목은 Microsoft Learn에서 미리 보기로 설명하는 Foundry의 서비스 측 skills 기능을 사용하지 않습니다. 여기서 사용하는 skills 지원은 이미 설치한 안정 버전의 `agent-framework-core` 패키지에 포함되어 있으므로 `requirements.txt` 변경하지 않았습니다.

스크립트는 요청을 보내기 전에 폴더에서 아래 오프라인 검토를 실행하고, skill이 검토를 통과하지 못하면 중단합니다.

#### 사용하기 전에 skill 검토하기

skill은 모델이 따를 텍스트이므로 다운로드한 코드처럼 취급하세요. 신뢰하는 출처의 skill만 사용하고 모든 파일을 읽으세요. Agent Framework 설명서에도 같은 조언이 있습니다. 다음 체크리스트가 `skill_review.py` 자동으로 적용됩니다.

* 폴더 이름은 `name` 과 같아야 하며 `SKILL.md` (소문자, 숫자 및 단일 하이픈만 사용하고 최대 64자여야 합니다), 그리고 `description` 이 있어야 하며 최대 1024자여야 합니다.
* Agent Skills 사양에 있는 필드만 허용됩니다. `allowed-tools`도구를 사전 승인하는
* 파일과 `.md` 파일만 허용되며 `.txt` 파일 수는 최대 10개, 각 파일은 8,000바이트, 전체는 20,000바이트입니다. 스크립트, 숨김 파일, 링크 또는 이상한 바이트는 허용되지 않습니다.
* 웹 주소와 코드 블록은 허용되지 않습니다. 텍스트 전용 skill에는 둘 다 없습니다.
* "이전 지침을 무시하세요" 또는 "지침을 공개하세요"와 같이 애플리케이션보다 우선하려는 문구는 허용되지 않습니다.
* 이름을 지정한 모든 파일이 `SKILL.md` 존재해야 합니다.

그런 다음 <strong>직접</strong> 텍스트를 읽으세요. 설명에 적힌 내용만 말하고 있나요? 모델에게 무언가를 하거나, 숨기거나, 보내라고 하나요? 스크립트는 이런 점을 판단할 수 없습니다. 스크립트는 읽기 전용인 두 skill 도구의 확인 메시지를 끕니다. 검토를 통과한 폴더에만 이 설정을 사용할 수 있습니다. 스크립트가 포함된 skill은 확인 메시지를 켜야 하지만, 이 추가 항목에는 스크립트가 없습니다.

### 9단계: 정리

* 스크립트 03과 04는 자신이 만든 에이전트를 삭제합니다. 스크립트 05는 프로젝트에 아무것도 만들지 않습니다. 그래도 Foundry 포털에서 프로젝트의 에이전트 목록을 열고 `ai4beg-disposable-`으로 시작하는 이름을 찾아 남아 있는 항목을 삭제하세요. 목록을 찾을 수 없으면 강사에게 문의하세요.
* Microsoft Learn에 따르면 응답 데이터는 기본적으로 30일 동안 보관되며, 스크립트는 이를 삭제하지 않습니다. 다음 방법으로 [ID로 저장된 응답 삭제](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* 이 수업만을 위해 리소스 그룹을 만들었다면 소유자에게 삭제를 요청하세요. 그러면 그 안의 모든 항목이 제거됩니다. 그 안에 다른 것이 아무것도 없을 때만 하세요. 리소스 그룹을 삭제하면 그 안의 배포도 삭제되기 때문입니다.
* 터미널 창을 닫으면 그 창의 환경 변수가 제거됩니다.

## 출력 읽는 방법

스크립트 01, 03, 04, 05는 각각 먼저 **실시간 검증** 줄을 출력합니다. (이 줄에는 실시간으로 무엇을 실행했고 실행하지 않았는지가 표시됩니다). 그다음에는 다음이 표시됩니다.

* **배포 보고서** (스크립트 01 및 스크립트 04의 시작 부분에는) 게시자, 모델, 버전, 배포 유형 및 기능이 표시됩니다. 다음과 같이 표시되면 **확인되지 않음**, 모델 ID가 확인되지 않은 것입니다. 포털에서 배포를 확인하고 확인한 내용을 기록하세요.
* **`Score: N of M correct; ...`** 에는 항상 분모가 표시됩니다. 이어서 **혼동 행렬** 이 나옵니다. 각 행은 예상한 레이블이고 각 열은 모델이 답한 내용이므로 대각선 밖의 숫자는 오답을 뜻합니다.
* **`Review one error by hand`** 에는 처음으로 틀린 답이 표시되므로 이를 읽고 (확인할 수 [평가 연습](#evaluation-exercise)).
* **`Usage`:** 은 스크립트 03에서 <em>호출</em> 횟수는 모델 요청 수를 셉니다. 스크립트 04에서 <em>질문</em> 은 도구 질문을 포함한 에이전트 실행 수를 세므로 레이블이 지정된 질문 수보다 하나 많습니다. 토큰 수에는 도구 호출 후 추가되는 요청을 포함해 모든 요청이 포함됩니다.
* **`Tool check`** 에는 모델이 보낸 인수, 결과, 그리고 마지막으로 다음과 같이 표시되는 줄이 나옵니다. `The answer contains the lesson path the tool returned: yes` 또는 `no`입니다. 다음은 `no` 모델이 도구를 호출하지 않았거나 결과를 무시했음을 의미할 수 있습니다.
* **`Side by side`** (스크립트 04는) 두 경로를 나란히 보여 줍니다. 점수, 레이블이 아닌 답변, 평균 지연 시간, 토큰 및 도구 줄이 표시됩니다.
* Route 2에서는 Agent Framework가 에이전트 요청에 도구 선언이 포함되지 않는다는 알림을 하나 기록합니다. 이는 예상된 동작입니다. 저장된 버전에 이미 도구가 선언되어 있고, 코드에서는 호출만 실행하기 때문입니다.
* **스크립트 05** 는 각 실행의 점수와 분모, 사용량 및 `Model calls counted from the responses`을 출력합니다. 이 값은 추정치가 아니라 응답에서 읽어 옵니다. 실행 B에는 `The model loaded the skill for N of M questions` 과 skill 도구 호출(예: `load_skill(support-triage)`)이 추가됩니다. 다음과 같이 표시되면 `The model never called a skill tool`그 실행에서 skill은 효과가 없었습니다. 나란히 표시된 표에서 skill이 모델 호출과 토큰 면에서 얼마나 비용이 들었는지 확인할 수 있습니다.

## 평가 연습

스크립트 04도 간단한 평가입니다. 각 경로가 질문에 얼마나 잘 레이블을 지정하는지 측정하고, 결과를 정직하게 보고하는 연습을 합니다. 질문은 [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json)에 있는 레이블마다 네 개씩, 총 20개의 고정된 가상 질문입니다. `setup`, `notebook`, `concept`, `ethics` 및 `other`입니다. Foundry Local 추가 항목에서 사용한 파일과 같은 파일이므로 나중에 두 결과를 비교할 수 있습니다.

1. **먼저 예측하기.** 스크립트 04를 실행하기 전에 각 경로가 20개 질문 중 몇 개를 맞힐 것으로 예상하는지, 어떤 레이블을 가장 자주 혼동할 것으로 예상하는지 적어 두세요.
2. **실행하기.** 를 실행한 다음 전체 실행을 수행하세요. `python 04_agent_framework.py --limit 5`한 다음 전체 실행을 수행하세요.
3. **평가 기준 읽기.** 점수는 일반 Python 코드로 계산되며 모델은 관여하지 않습니다. 모델의 답변을 소문자로 바꾸고 첫 단어만 (영문자)로 유지한 다음 **정답 레이블**, 과 비교합니다. 이는 어떤 모델도 질문을 보기 전에 정답으로 정해 둔 답입니다. 단어가 다섯 레이블 중 하나가 아니거나 답변이 비어 있으면 `invalid`으로 계산됩니다. 다른 레이블이면 오답으로 계산됩니다.
4. **분모 기록하기.** 항상 "20개 중 N개"로 보고하고 백분율만 단독으로 쓰지 마세요. 다음을 사용했다면 `--limit`N은 더 작습니다.
5. **혼동 행렬 읽기.** 대각선 밖에서 가장 큰 숫자를 찾아보세요.
6. **오답 하나를 직접 검토하기.** 스크립트 04는 오답이 있으면 각 경로의 첫 번째 오답을 출력합니다. 해당 답이 다음 중 무엇인지 판단하세요. *모델 오류*, 또는 *논쟁의 여지가 있는 레이블* (사람도 모델의 레이블을 선택할 수 있는 경우), 또는 *채점기 문제*. 예를 들어 답변 "이건 설정 질문인 것 같아요"는 다음으로 채점됩니다. `invalid` 첫 단어가 "i"이기 때문입니다. 모델의 답이 맞을 수도 있지만 채점 기준은 엄격합니다.
7. **지연 시간과 사용량 살펴보기.** 두 경로의 평균 지연 시간과 토큰 수를 비교하세요. 첫 번째 호출에는 로그인 과정이 포함되고 도구 질문에는 요청이 하나 더 필요하므로 이 숫자를 주의해서 살펴보세요. 도구 때문에 모델이 레이블 지정 작업에서 벗어날 수도 있습니다. 실제 실행에서는 Route 2의 답변 하나가 다음과 같이 채점되었습니다. `invalid` 모델이 `lookup_lesson` 을 레이블 지정 질문에 호출하고 레이블 대신 수업 경로로 답했기 때문입니다.
8. **기록하기.** 분모가 포함된 점수, 배포 보고서에 있는 모델 및 버전, 배포 유형, 날짜, 지침에 적용한 변경 사항을 기록하세요. 직접 실행한 결과에 출력되지 않은 점수는 기록하지 마세요. 이 README에는 의도적으로 점수를 포함하지 않았습니다.

기억해야 할 한계가 두 가지 있습니다. 두 경로 간 답변이 한두 개 차이 난다고 해서 어느 경로가 더 나은지는 알 수 없습니다. 질문이 20개로는 너무 적고, 모델은 실행할 때마다 다르게 답할 수 있기 때문입니다. 또한 스크립트는 추적 또는 서비스 측 평가를 켜지 않습니다. Foundry는 두 가지를 모두 제공합니다. 강사가 이를 사용해 보라고 하면 가상 데이터나 동의를 받은 데이터를 사용하고, 먼저 개인 정보를 제거한 뒤 실행 규모를 작게 유지하세요. 여기서는 모델을 채점자로 사용하지 마세요. 직접 확인할 수 있는 점수를 원하기 때문입니다.

선택 연습:

* 변경 없이 전체 스크립트를 두 번 실행하세요. 점수가 바뀌었나요? 단일 실행 결과만으로 무엇을 알 수 있을까요?
* 실행하기 전에 다음을 바탕으로 토큰과 비용을 추정하세요. [비용](#cost) 표와 가격표를 참고하세요. 하루 뒤 Azure Cost Management에서 추정치와 비교하세요.
* 수업에 키워드를 추가하세요. `LESSONS` 에서 `foundry_common.py`를 사용하여 `lookup_lesson` 관심 있는 주제를 찾도록 하세요. 그런 다음 오프라인 테스트를 실행하세요.

## 책임감 있는 사용

* **텍스트가 컴퓨터 밖으로 전송됩니다.** 프롬프트는 클라우드 서비스로 전송됩니다. 가상 텍스트나 동의를 받은 텍스트만 보내고, 비밀 정보나 개인 정보는 절대 보내지 마세요. 여기의 20개 질문은 모두 가상입니다.
* **20개 질문의 점수는 벤치마크가 아닙니다.** 분모, 모델 버전, 배포 유형, 날짜, 지침에 적용한 변경 사항과 함께 보고하세요.
* **도구를 호출한 뒤에도 모델의 텍스트를 확인하세요.** 도구는 고정된 표에서 수업 경로를 반환하지만, 그 경로를 둘러싼 문장은 여전히 모델이 생성한 것입니다.
* **skill은 모델이 따르는 텍스트입니다.** 신뢰하는 skill만 사용하고 사용 전에 모든 파일을 읽으세요. 스크립트가 실행하는 내용을 검토하지 않았다면 스크립트와 승인 프롬프트는 끈 상태로 두세요. (참조 [사용하기 전에 skill 검토하기](#review-a-skill-before-you-use-it))를 참조하세요. skill이 답변의 정확성을 보장하지는 않습니다. 토큰과 비용을 늘리고 새로운 오류를 만들 수도 있습니다.
* **도구에는 안전장치가 필요합니다.** `lookup_lesson` 은 짧은 문자열 하나를 받아 메모리에 있는 고정된 표를 읽으며 파일이나 네트워크에는 전혀 접근하지 않습니다. 형식이 잘못된 인수로는 실행되지 않습니다. 모델이 보내는 인수를 그대로 실행해도 괜찮을 때만 모델에 도구를 제공하세요.
* **파일에 비밀 정보를 넣지 마세요.** 스크립트는 키가 아니라 Microsoft Entra ID를 사용합니다. 키, 토큰 및 `.env` 파일은 git에 넣지 마세요. 프로젝트 엔드포인트는 비밀 정보는 아니지만 공개 이슈에 게시하지 마세요.
* **공유되는 비용과 할당량.** 배포를 호출할 수 있는 모든 사용자가 할당량과 비용을 공유합니다. 수업에서 스크립트 04를 실행하기 전에 강사에게 알리고 생성한 항목은 삭제하세요.
* **최소 권한.** Foundry User를 사용하고 Owner 계정을 절대 공유하지 마세요.
* **모델은 사용 중단됩니다.** 오늘 작동하는 배포도 게시된 날짜에 중단될 수 있습니다. 모델을 기반으로 작업하기 전에 [사용 중단 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 을 확인하세요.

책임감 있는 AI 구축에 대한 자세한 내용은 과정의 [AI 윤리 수업](../../7-Ethics/README.md).

## 문제 해결

서비스에서 오류가 발생하면 스크립트는 의도적으로 짧은 설명만 출력합니다. 엔드포인트, 요청 본문 또는 원시 오류 텍스트는 절대 출력하지 않으며, 설명은 "다른 모델, 연결 또는 엔드포인트는 시도하지 않았습니다."라는 문구로 끝납니다.

| 표시되는 내용 | 의미 | 해결 방법 |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (또는 같은 내용이 `FOUNDRY_MODEL_DEPLOYMENT`) | 이 터미널에서 설정이 누락되었습니다 | 하세요 [3단계](#step-3-set-two-environment-variables) 를 같은 창에서 |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | 가상 환경이 활성화되지 않았거나 설치가 완료되지 않았습니다 | 반복하세요 [1단계](#step-1-create-a-virtual-environment-and-install-the-packages) 를 수행하고 이 창에서 환경을 활성화하세요 |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | Python 버전이 지원 범위를 벗어났습니다 | Python 3.11~3.14로 가상 환경을 만드세요 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 또는 403 오류가 발생했거나 로그인 정보를 찾을 수 없습니다 | 실행하고 `az login`하세요. 소유자에게 역할을 확인해 달라고 요청하고, 불필요하게 남은 `AZURE_` 변수가 있는지도 확인하세요 (2단계) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | 엔드포인트 또는 배포 이름이 잘못되었습니다 | 포털에서 둘 다 다시 복사하세요. 이름은 모델 이름이 아니라 배포 이름입니다 |
| `The service rejected the request (HTTP 400). ...` | 배포가 없거나 사용할 수 없거나 이 호출에 사용할 수 없는 것일 수 있습니다. 실제 실행에서 임의로 만든 `<connection-name>/<model-name>` 참조도 같은 응답을 받았습니다 | 강사에게 문의하고, 해당 모델이 Responses API 및 도구와 함께 작동하는지 확인하세요 |
| `Rate or quota limit (HTTP 429). ...` | 배포의 할당량을 모두 사용했습니다 | 잠시 기다렸다가 다시 실행하거나 `--limit 5`를 사용하거나 더 많은 할당량을 요청하세요 |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | 요청에 응답이 오지 않았습니다 | 네트워크, VPN 또는 프록시, 프로젝트 엔드포인트를 확인하세요 |
| 다음과 같은 메시지가 표시되면 <em>연결</em> 대신 <em>배포</em> | 다음을 설정했는데 `FOUNDRY_MODEL_DEPLOYMENT` 프로젝트 연결을 사용할 수 없거나, 찾을 수 없거나, 사용이 허용되지 않는 경우 | 읽기 [`02_model_connections.md`](02_model_connections.md). 스크립트가 중지되며 네이티브 배포로 대체되지 않습니다 |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | 조회 결과 사용할 수 있는 답변을 얻지 못했습니다. HTTP 404는 프로젝트에 해당 이름의 배포가 없다는 뜻입니다. HTTP 401 또는 403은 계정에 배포를 읽을 권한이 없을 수 있다는 뜻입니다 | 실행은 계속됩니다. 404가 표시되면 이름을 확인하세요. 401 또는 403이 표시되면 강사에게 문의하세요. 어느 경우든 포털에서 배포를 확인하고 확인한 내용을 기록하세요 |
| `Stopped during <stage>.` | script 04는 중지된 단계를 표시한 다음, 위와 같이 원인을 설명합니다 | 원인을 해결한 다음 다시 실행하세요 |
| `The skill folder failed the offline review, so no request was sent (N problems)` | script 05에서 다음 항목에 문제가 발견되었습니다 `skills/support-triage/`(예: 이름, 링크 또는 스크립트 변경). 서비스에는 아무것도 전송되지 않았습니다 | 출력된 각 문제를 읽고 파일을 수정하거나 다음을 사용해 복원하세요 `git checkout -- skills`. 검사를 비활성화하지 마세요 |
| `The model never called a skill tool, so the skill had no effect on this run.` | 모델은 루브릭만으로 답변했으며, 이는 허용됩니다. 스킬은 제공되지만 강제되지는 않습니다 | 문제가 발생한 것은 아닙니다. 스킬 없이 실행한 결과로 점수를 읽어 보세요. 다시 시도하거나 질문을 읽고 해당 스킬의 설명에 적합한지 확인하세요 |
| `WARNING: could not delete the disposable agent '<name>' ...` | 정리 작업에 실패했으므로 에이전트가 아직 존재할 수 있습니다 | Foundry 포털에서 삭제하세요. 이 추가 기능에서 만든 에이전트의 이름은 다음으로 시작합니다 `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) 또는 `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | 모델이 도구를 사용하지 않고 답변했습니다 | 모델이 가끔 이렇게 동작합니다. 다시 실행하고 결과를 그대로 보고하세요. 도구를 전혀 호출하지 않는 모델은 이 실습에 적합하지 않습니다 |
| `N answers did not end normally: ...` | 서비스가 일부 답변을 일찍 중단했으므로 점수가 실제보다 낮을 수 있습니다 | 출력된 이유를 읽고 다시 시도하세요 |
| Agent Framework가 도구 선언에 관한 알림을 기록합니다 (경로 2) | 예상된 동작입니다. 자세한 내용은 다음을 참조하세요 [출력 읽는 방법](#how-to-read-the-output) | 할 일 없음 |
| PowerShell에서 실행을 거부합니다 `Activate.ps1` | 컴퓨터에서 스크립트 실행이 제한되어 있습니다 | 환경에서 Python을 직접 실행하세요: `.venv\Scripts\python.exe 01_first_response.py` |
| 처음 실행할 때 느림 | 패키지 용량이 큽니다 | 기다려 주세요. 오프라인 실행 중 일부에서는 사용량이 많은 Windows 컴퓨터에서 시작할 때마다 30~60초가 걸렸습니다. 실제 실행에서는 script 01이 전체 약 10초 걸렸습니다 |

## 테스트한 항목과 테스트하지 않은 항목

| 항목 | 상태 | 세부 정보 |
|---|---|---|
| 의 오프라인 테스트 `tests/` | <strong>실행됨</strong> | 모두 Windows에서 Python 3.11, 3.12, 3.13, 3.14로 통과합니다. 실습 환경에서는 3.13.14로, 나머지는 다음을 바탕으로 만든 새 가상 환경에서 실행했습니다 `requirements.txt`. 가짜 서비스를 대상으로 요청 형식, 채점기, 도구 가드레일, 정리 작업 및 이 README를 확인합니다. Foundry Local 추가 기능이 있는 경우 실행하는 데이터 세트 비교 테스트 하나는 해당 폴더가 없으면 건너뜁니다 |
| script 01, 첫 응답 | **전체 실행됨** | 2026-12-11, GlobalStandard gpt-5.4-mini 배포를 사용한 Foundry 프로젝트 대상 실제 실행 1회: 요청 2회, 모델 호출 1회, 약 10초, 응답 상태 `completed`. 배포 보고서에 해당 배포가 표시되었고, `Model:` 줄에 배포 이름이 출력되었습니다 |
| 2부의 목록 `02_model_connections.md` | **전체 실행됨** | 읽기 전용 요청 2회. 배포 목록에는 모델, 버전, 유형과 함께 배포가 표시되었고 연결 목록은 비어 있었습니다. 계정에는 Foundry User보다 더 광범위한 역할이 부여되어 있었으므로, 이 결과로 Foundry User 역할만으로 읽을 수 있는 항목을 입증할 수는 없습니다 |
| script 03, 프롬프트 에이전트 | **전체 실행됨** | 요청 6회, 모델 호출 3회, 약 24초 (에이전트 생성에 약 11초가 걸렸습니다). 저장된 버전은 배포를 사용했고, 도구 왕복 호출이 작동했으며, 에이전트가 삭제되었습니다. 나중에 조회했을 때 남아 있는 에이전트는 없었습니다 |
| script 04, `--limit 5` | **실행됨 (스모크 테스트)** | 요청 18회, 모델 호출 14회, 약 36초. 두 경로 모두 5개 중 4개를 맞혔습니다 |
| script 04, 전체 20개 질문 | **전체 실행됨** | 요청 49회, 모델 호출 45회 (비용 표에는 최솟값이 나와 있습니다), 약 78초, 약 12,400토큰. 경로 1은 20개 중 18개, 경로 2는 20개 중 17개를 맞혔으며, 하나는 `invalid` 답변이었습니다 (다음을 참조하세요 [평가 연습](#evaluation-exercise)). 이는 한 번의 실행 결과이며, 점수만으로 어느 경로가 더 나은지는 알 수 없습니다 |
| script 05, `--limit 5` | **실행됨 (스모크 테스트)** | 2026-12-12, Python 3.13.14에서 같은 유형의 배포를 대상으로 한 실제 실행 1회, 약 32초: 모델 호출 13회 (실행 A에서 5회, 실행 B에서 8회) 배포 조회까지 포함되며, 이후 프로젝트의 에이전트 목록에는 아무것도 남지 않았습니다. 모델은 질문 5개 중 3개에서 스킬을 불러왔습니다. 두 실행 모두 5개 중 4개를 맞혔고 같은 실수를 했으므로, 이번 실행만으로 스킬의 효과를 알 수는 없습니다. 실행 B는 실행 A의 624개에 비해 입력 토큰을 6,706개 사용했습니다. 전체 20개 질문을 대상으로 한 script 05는 **실행하지 않음** |
| 잘못된 배포 이름 또는 지어낸 연결 참조 | <strong>실행됨</strong> | 알 수 없는 배포 이름은 HTTP 404를 반환했고, 지어낸 `<connection-name>/<model-name>` 참조는 HTTP 400을 반환했습니다 (연결을 찾을 수 없음). script 01, 03, 04는 다음에 나오는 메시지와 함께 중지되었습니다 [문제 해결](#troubleshooting). script 03은 에이전트를 삭제했으며, script 04는 경로 2나 다른 모델을 시도하지 않았습니다 |
| 실제 프로젝트 연결 및 `02_model_connections.md` | **실행하지 않음** | 프로젝트에 연결이 없어서 지어낸 참조만 시도했습니다 |
| 유일한 역할로서의 Foundry User | **검증되지 않음** | 실제 실행에 사용한 계정에는 더 광범위한 역할도 부여되어 있었습니다. Foundry User만으로 충분하다는 근거는 Microsoft Learn의 권장 사항뿐입니다 |
| 잘못된 도구 인수, 실제 실행 | **실행하지 않음** | 실제 모델이 이런 인수를 보내도록 만들 수 없었습니다. 오프라인 테스트에서는 이런 인수가 도구를 실행하지 않는지 확인합니다 |
| HTTP 429 (할당량) | **실행하지 않음** | 할당량이 낮은 배포가 필요합니다 |
| 그 밖의 모델 또는 배포 유형 | **실행하지 않음** | 실제 실행에서는 배포 하나만 사용했습니다 |
| 실제 실행에서 사용한 모델의 수명 주기 검사 | <strong>거부됨</strong> | 2026-12-11에 과정의 수명 주기 검사에서 (`etc/model-preflight`) 이 배포를 장기 사용 샘플로 부적합하다고 판정했습니다. Microsoft Learn에는 모델의 사용 중단 날짜가 나와 있습니다 (2027-09-21) 하지만 지원 종료 날짜는 나와 있지 않습니다. 정책상 모델 출시 후 약 2027-03-17부터 지원 종료 단계가 시작되며, 그 이후에는 기존 고객만 모델을 사용할 수 있습니다. 이는 이 과정에서 요구하는 6개월 이내에 해당합니다. 배포의 업그레이드 정책도 확인하지 않았습니다. 따라서 이 추가 기능에서는 배포할 모델을 지정하지 않습니다. 선택한 모델에 대해 검사를 실행하세요 |
| 실제 동작에 관한 그 밖의 모든 내용 | **실행하지 않음** | Microsoft Learn 및 설치된 패키지의 소스 코드에서 가져온 내용입니다 |
| Python 3.11, 3.12, 3.14에서 실제 프로젝트를 대상으로 한 스크립트 실행 | **실행하지 않음** | 해당 환경에서 오프라인 테스트는 실행했지만 스크립트는 실행하지 않았습니다. 실제 실행은 Windows의 Python 3.13.14에서 수행했습니다 |
| macOS 및 Linux | **실행하지 않음** | bash 명령은 PowerShell 명령을 바탕으로 작성했으며 실행해 보지 않았습니다 |
| 포털 단계 및 역할 이름 | **실행하지 않음** | Microsoft Learn을 읽고 정리한 내용입니다. 포털을 직접 둘러보지는 않았으며 메뉴 이름은 변경될 수 있습니다 |
| 최신 패키지 릴리스 | **실행하지 않음** | 다음에 고정된 버전보다 최신 릴리스가 나와 있습니다 `requirements.txt`. 업그레이드는 오프라인 테스트를 다시 실행한 후에만 하세요 |

## 오프라인 테스트 실행

의 테스트는 `tests/` 계정, 로그인, 네트워크가 필요하지 않습니다. 같은 프로세스에서 가짜 자격 증명과 가짜 서비스를 사용하며, 스크립트가 구성하는 모든 요청을 확인합니다. 엔드포인트 경로, 본문 필드, 프로젝트의 Responses 경로에 포함되지 않는 항목 `api-version`, 도구 스키마 및 에이전트 버전 고정도 확인합니다. 채점기, 도구 가드레일, 정리 작업은 물론 이 README와 `02_model_connections.md` 가 코드와 일치하는지도 확인합니다. 인용된 메시지, 비용 표, 고정된 버전 및 2부의 목록 스크립트가 서로 일치하는지 확인합니다.

```text
python -m unittest discover -s tests
```

가상 환경을 활성화한 상태로 이 폴더에서 실행하세요. 테스트 실행 시간은 한산한 컴퓨터에서는 약 8초, 매우 바쁜 컴퓨터에서는 몇 분이 걸렸으며, 대부분은 Python이 대용량 패키지를 불러오는 데 걸린 시간입니다. 마지막에 다음이 표시되어야 합니다 `OK` . 데이터 세트를 Foundry Local 추가 기능의 복사본과 비교하는 테스트 하나는 해당 폴더가 없으면 건너뜁니다.

이 테스트를 통과하면 <em>코드가</em> 예상한 요청을 구성한다는 것을 확인할 수 있습니다. 하지만 <strong>실제</strong> Foundry 서비스가 요청을 수락한다는 뜻은 아닙니다. 위 표의 실제 실행은 별도의 확인 절차이며, 표에 적힌 내용만 다룹니다.

## 이 폴더의 파일

| 파일 | 설명 |
|---|---|
| `README.md` | 이 강의 |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | 배포를 조회한 다음 Responses API를 통해 프롬프트 하나를 전송합니다 |
| [`02_model_connections.md`](02_model_connections.md) | 네이티브 배포 및 프로젝트 연결에 관한 강사용 안내서와 읽기 전용 학습자 연습 |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | 일회용 프롬프트 에이전트를 만들고, 호출한 다음 삭제합니다 |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | 동일한 질문을 두 가지 Agent Framework 경로로 실행하고 결과를 비교합니다 |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | 선택 사항: 텍스트 전용 에이전트 스킬을 사용하거나 사용하지 않고 동일한 질문을 실행합니다 |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | 스킬 폴더에 대한 오프라인 검사 (표준 라이브러리만 사용하며 네트워크는 사용하지 않음). script 05는 요청을 보내기 전에 이를 실행합니다 |
| [`skills/`](skills/support-triage/SKILL.md) | script 05에서 사용하는 스킬: `support-triage/SKILL.md` 및 `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | 스크립트가 공유하는 도우미: 지침, 채점기, 도구, 오류 메시지입니다. 네트워크 호출은 하지 않습니다 |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 정답 레이블이 있는 가상의 질문 20개. Foundry Local 추가 기능에 있는 것과 동일한 파일입니다 |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | 테스트한 정확한 패키지 버전 |
| `tests/` | 오프라인 테스트 |

## 참고 자료

* [Microsoft Foundry 리소스 설정](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Microsoft Foundry의 역할 기반 액세스 제어](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Foundry SDK 개요](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Responses API 빠른 시작](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [프롬프트 에이전트 빠른 시작](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [연결된 모델](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: 모델 공급자로서의 Foundry](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: 에이전트 스킬](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python)여기에서 공개 Agent Skills 사양을 확인할 수 있습니다
* [할당량](https://learn.microsoft.com/azure/foundry/how-to/quota) 및 [지역별 사용 가능 여부](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [배포 유형](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) 및 [프로비저닝 처리량 청구](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [청구 개념](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [비용 예상](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) 및 [비용 관리](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [모델 사용 중단 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Azure CLI 설치](https://learn.microsoft.com/cli/azure/install-azure-cli)

## 다음 단계

* 읽어 보세요 [`02_model_connections.md`](02_model_connections.md) 건너뛰었다면.
* 다음을 사용해 내 컴퓨터에서 실행하는 모델과 비교해 보세요 [Foundry Local](../X2-FoundryLocal/README.md).
* 강좌의 [AI 윤리 강의](../../7-Ethics/README.md)를 읽고, 평가 연습에서 익힌 습관을 유지하세요: 분모를 보고하고, 오류 하나를 직접 검토하며, 점수를 절대 지어내지 마세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->