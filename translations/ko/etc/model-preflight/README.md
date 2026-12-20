# 모델 사전 점검

기여자가 날짜가 명시된 근거를 통해
모델을 수업에서 사용할 수 있음을 보여 주는 데 도움이 되는 간단한 검사 두 가지입니다. 모델에 의존하는 샘플을 병합하거나 게시하기 전에 하나를 실행하고
결과를 풀 리퀘스트에 보관하세요.

| 도구 | 답하는 질문 | 파일 |
|---|---|---|
| 수명 주기 사전 점검 | 이 클라우드 모델은 정확한 버전, 지역 및 배포 유형을 기준으로 검토일로부터 6개월 후에도 제공되나요? | `lifecycle_preflight.py` |
| Foundry Local 사전 점검 | 고정된 SDK가 설치된 컴퓨터에서 이 Foundry Local 별칭을 수업에 사용할 수 있나요? | `foundry_local_preflight.py` |

두 도구 모두 Python 표준 라이브러리만 사용합니다. 각 도구는 참조 날짜와 데이터를 받아 근거와 함께 판정을 반환하는 일반
함수 모음과 얇은 명령줄 인터페이스로 구성됩니다. 수명 주기 사전 점검은 지정한 JSON 파일 두 개를 읽으며 네트워크 호출을 하지 않습니다.
Foundry Local 사전 점검은
저장된 카탈로그 파일을 읽습니다.
선택 사항인 `--live` 프로브만 설치된 SDK를 사용합니다.
어느 도구도 모델을 다운로드하거나 Foundry Local 서비스를 시작하지 않습니다.

| 종료 코드 | 판정 | 의미 |
|---|---|---|
| 0 | 승인됨 | 모든 항목이 모든 규칙을 통과했습니다. |
| 1 | 거부됨 | 하나 이상의 규칙에서 항목을 거부했습니다. |
| 2 | 실행되지 않음 | 입증된 것이 없습니다. 데이터, 도구 또는 로그인 정보가 없었습니다. 이는 실패도 승인도 아닙니다. 명령줄을 파싱할 수 없는 경우에도 종료 코드 2를 반환합니다. |

각 도구는 JSON 결과를 stdout에 출력하고 간단한 요약을 stderr에 출력합니다. PowerShell에서는 종료 코드를
읽으세요. `$LASTEXITCODE`. `--output PATH` 또한
JSON을 UTF-8 파일에 씁니다.

승인 결과는 날짜가 기록된 자료이지 보증이 아닙니다. 공급자는 긴급 폐지를 포함해 일정을 변경할 수 있습니다.
병합 전과 게시 전에 사전 점검을 다시 실행하고, 이후에는 매월, 수명 주기 공지가 있으면 즉시 실행하세요.
'안전한' 모델 목록을 의도적으로 제공하지 않습니다. 근거는 판정 결과입니다.
사전 점검은 클라우드 배포의 권한, 할당량, 연결 또는 도구 지원 여부를 확인하지 않습니다.
수명 주기 사전 점검
테스트 실행

## 저장소 루트에서 실행합니다:

테스트에는 네트워크, Azure 구독 또는 Foundry Local이 필요하지 않습니다. 테스트는

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

의 파일과
테스트 대역을 사용하며, 사전 점검이 네트워크 연결을 열면 실패합니다. Python 3.10, 3.11, 3.12, 3.13, 3.14 및 3.15.2에서 통과합니다. `fixtures/` Windows에서만 실행되며, 날짜는 2026-12-12입니다
. 일부 테스트는 테스트 파일 옆에 잠시 사용할
(폴더를 만들었다가 삭제합니다. 실행이 중단된 후 남아 있는 폴더는 삭제하세요.)수명 주기 사전 점검 `scratch-*`
결정 내용
사전 점검은 제공되는 각 샘플에 대해 모델, 정확한 버전, 위치, 배포 유형 및 업그레이드 정책의 튜플을 가져와 수명 주기 기록과 대조합니다.

## 채점기, 도구 모델, 에이전트 정의 또는 라우터와 같은 숨겨진 종속성에도

### 같은 규칙이 적용되며, 종속성 중 하나라도 실패하면 샘플이 거부됩니다. 배포 이름이나 환경 변수는 모델 식별자가 아닙니다. 확인되는 값을 기록하세요.

기준일에 6개월을 더한 날짜를 월말로 제한합니다. 예를 들어 2026-12-11은 2027-06-11이 되고 2026-08-31은 2027-02-28이 됩니다.
사용 중단 날짜와 폐지 날짜가 모두 기준일보다 엄격히 뒤에 있는 경우에만 샘플을 승인합니다. 기준일과 같은 시점의 주요 일정은 거부됩니다. 폐지 후에는 모델에 대한 요청이
도구는 기본적으로 거부합니다. 거부 사유는 두 가지 유형 중 하나입니다: (유형
해당 상황) 기여자가 할 수 있는 일
제외됨
근거에 따르면 모델이 적합하지 않습니다. 미리 보기, 레거시, 사용 중단 예정, 사용 중단 또는 폐지 단계이거나, 주요 일정이 검토 기간 안에 있거나, 업그레이드 정책 또는 배포로 인해 다른 버전이 배포될 수 있습니다.

다른 모델을 선택하세요.
검증되지 않음
근거가 누락되었거나 오래되었거나 서로 모순되거나 다른 지역, 배포 유형 또는 버전에 관한 것이거나, 날짜가 기준일보다 뒤에 있지 않은 하한 날짜뿐입니다.
근거를 수정하거나 로컬 실습만 제공하세요.
하한 날짜와 단계 `410 Gone`.

기록에서 날짜를 하한으로 표시할 수 있습니다. 이는 '이 날짜보다 빠르지 않음'을 뜻합니다. 기준일보다 뒤인 하한 날짜는 통과하지만, 기준일과 같거나 더 이른 날짜는 실제 날짜가 그보다 늦은지 알 수 없으므로 검증되지 않은 것으로 처리합니다.

| 하한 날짜는 기록에 | 이 | 이고 |
|---|---|---|
| 라고 명시된 경우에만 허용됩니다. 게시자가 예외적인 수명 주기를 따르는지 여부는 검토자의 판단이지 도구의 판단이 아닙니다. | 정책의 산술 계산만으로 하한 날짜를 도출하지 마세요. 게시된 | 버전의 폐지 날짜는 |
| 입니다. 버전 날짜에 18개월을 더한 시점보다 3일 빠릅니다 | . 따라서 정책을 바탕으로 계산한 날짜가 실제 날짜보다 늦을 수 있습니다. 문서에서 보장하는 경우에만 하한 날짜를 기록하고, 해당 문서를 근거에 명시하세요. | 또는 |

### 만 통과됩니다. Models API는

도 보고할 수 있는데, 사전 점검은 이를 검증되지 않은 것으로 처리합니다. 폐지 일정에서 단계를 확인하고
를 근거와 함께 기록하세요.
입력
JSON 파일 두 개입니다. `cloud` 의 픽스처에서 모든 필드를 확인할 수 있습니다. `public` 인벤토리는 `fine_tuned` 목록을 포함하는 객체입니다. 일반 목록만 있어도 사용할 수 있으며, `false`제공되는 각 샘플마다 항목 하나가 있어야 합니다:
필드
의미

모델을 사용하는 노트북, 스크립트 또는 수업 파일입니다.
선택 사항입니다. 모델 게시자입니다. `gpt-5.2` 공급자가 게시한 모델 이름입니다. `2025-12-11` 검토한 정확한 버전입니다.
및 빈 값은 거부됩니다. (2027-06-11)배포의 Azure 지역입니다.
배포 SKU입니다. 예를 들어
도 허용됩니다. 배포를 다른 버전으로 이동시킬 수 있는 정책은 거부됩니다.

선택 사항입니다. 배포에서 현재 제공하는 버전입니다. 값이 `GenerallyAvailable` (와 다르면 별칭이 이동된 것으로 거부됩니다. `GA`) 선택 사항입니다. 숨겨진 종속성으로, 각 항목에
`Stable`및 동일한 튜플 필드가 있어야 합니다. 예를 들면 채점기 모델입니다.
수명 주기 데이터는 `GenerallyAvailable` 목록과

### 을 포함하는 객체입니다. 일반 목록만 있어도 사용할 수 있습니다.

필드 `fixtures/lifecycle/` 의미

기록이 설명하는 튜플입니다. 다른 지역이나 배포 유형에 대한 기록은 현재 항목의 근거가 아닙니다. `samples` 하한 날짜를 허용하려면 둘 다 필요합니다: (와)입니다.
또는

| 는 통과합니다. | 및 |
|---|---|
| `sample_path` | 는 제외되며, |
| `publisher` | 와 |
| `model` | 도 제외됩니다. |
| `version` | 와 같은 날짜 `latest`, `default`, `auto` 또는 날짜와 시간입니다. 값이 누락되었거나 유효하지 않으면 검증되지 않은 것으로 처리합니다. |
| `location` | 날짜가 하한 날짜뿐인 경우에는 |
| `deployment_type` | 입니다. `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` 각 날짜의 출처를 설명하는 텍스트입니다. 필수입니다.)최소 하나의 출처가 필요합니다. 문서 링크 또는 실행한 명령이어야 합니다. |
| `resolved_version` | 데이터를 읽은 UTC 날짜입니다. 기준일보다 달력상 1개월 넘게 오래된 확인 결과는 오래된 것으로 처리됩니다. `version` 자체 선언 항목입니다. 사전 점검은 이를 확인할 수 없습니다. |
| `dependencies` | 는 로그인하지 않고 데이터를 내보냈다는 뜻입니다. 이는 근거가 아니며 실행 결과는 실행되지 않음입니다. `role` 실행 |

매일 결과가 동일하게 나오도록 `records` 를 전달하세요. 생략하면 현재 UTC 날짜를 사용합니다. (회귀 인벤토리에는)
버전, `authenticated`:

| 버전, | 그리고 사용 중단 날짜가 |
|---|---|
| `model`, `version`, `location`, `deployment_type` | 일정 각주에만 기재된 Mistral 모델이 포함됩니다. 해당 날짜에 세 항목 모두 거부됩니다: |
| `cloud`, `fine_tuned` | 로그인하지 않고 내보낸 데이터는 근거가 아닙니다. 실행은 실행되지 않음이며 네트워크 호출을 하지 않습니다: `public` 자체 샘플을 검토하려면 같은 명령에 자체 파일을 지정하세요: `false`. |
| `stage` | `GenerallyAvailable` 빈 인벤토리, 없거나 읽을 수 없는 파일, 기록이 없는 수명 주기 파일도 확인된 항목이 없으므로 실행되지 않음으로 처리됩니다. `GA` 결과 읽기 `Preview` 각 샘플에는 JSON `Legacy` 목록에 검토 기록 하나가 생성됩니다. `Deprecating`, `Deprecated` 해당 기록을 풀 리퀘스트에 붙여 넣으세요. `Retired`. |
| `deprecation_date`, `retirement_date` | 검토 기록 필드 `2027-06-08` JSON 키 |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` 샘플 경로 |
| `deprecation_evidence`, `retirement_evidence` | 모델 및 버전 |
| `sources` | 및 |
| `checked_utc` | 위치 |
| `authenticated` | 및 `false` 단계 |

### 두 주요 일정의 근거

및 `--reference-date` , 각각 해당
와

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

또는 `gpt-5.2` 출처 `2025-12-11`, `gpt-4o-mini`
UTC 확인 날짜 `2024-07-18` 검토자
기준일

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

판정
및

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

다음 검토 시점

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

: 기준일로부터 1개월 후 또는 주요 일정이 검토 기간에 들어오기 직전. 승인된 샘플에만 다음 검토 시점이 있습니다.
최상위 키

### 는 항상

입니다. 측정값이 아니라 고정된 값입니다. `review_records` 검사 테스트는 두 도구 모두 네트워킹 모듈을 가져오지 않는지, 실행 중 소켓을 열지 않는지 확인합니다.
읽기 전용으로 데이터 수집

| 읽기 전용 출처를 사용하고 | 에 출처를 명시하세요. |
|---|---|
| 모델 폐지 일정 및 Microsoft Learn의 폐지 정책: | `sample_path` |
| 및 | `model`, `version` 지역별 모델 목록 `resolved_version` |
| Models - List, API 2024-10-01 | `location` . 여기에는 `deployment_type` |
| 및 | `stage` |
| , 즉 폐지 날짜가 보고됩니다: | `deprecation.evidence` Azure CLI 쿼리는 `retirement.evidence`지역별 모델 메타데이터를 읽습니다. 이 도구에서는 출력 형식을 검증하지 않았으므로 값을 JSON에 직접 복사하고 명령을 출처로 명시하세요. `date` Learn 권한 참조에 따르면 모델 목록을 조회하려면 `basis` (`exact` 이 필요하고, 배포 목록을 조회하려면 `lower_bound`) |
| 이 필요합니다. 기본 제공 | `sources` |
| Reader 역할에는 컨트롤 플레인에 대한 | `checked_utc` |
| 권한이 있으므로 두 작업을 모두 처리할 수 있습니다. 이 내용은 문서에서 확인했으며 구독에 대해 실행해 보지는 않았습니다. | `reviewer` |
| 이 파일에 키, 토큰, 테넌트 또는 구독 ID, 엔드포인트를 절대 넣지 마세요. | `cutoff` |
| 테스트는 이 폴더의 파일에서 GUID, Azure 리소스 경로, 엔드포인트 호스트 이름, 전달자 토큰, 키처럼 보이는 문자열 및 사용자 프로필 경로를 검색하지만, 사용자의 파일은 검색할 수 없습니다. | `decision`, `rejection_kind` 공유 배포 검증 `reasons` |
| 강사 | `next_review`공유 배포란 수업 참여자가 프로젝트 연결 또는 게이트웨이를 통해 접근하는 배포입니다. |

다음 단계에서는 메타데이터만 읽습니다: `network_calls` 모델 `0`테스트
예
아니요

### 확인

개요 `sources`:

- 설정
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  단계
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- 결과 (실행)명령
  `lifecycleStatus` 출력 `deprecation.inference`파일
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  데이터 `az cognitiveservices model list --location <region>`
  기록
  필드
  값

샘플
`Microsoft.CognitiveServices/locations/models/read` 배포
연결 `Microsoft.CognitiveServices/accounts/deployments/read`수명 주기
검토 `*/read` 날짜
모델 ID

버전 ID
지역
SKU
정책

### 증거 (추가 정보)

참조
문서

1. 배포의 모델 이름, 버전 및 게시자를 확인하고 (`properties.model`),
   SKU와 (`sku.name`) 업그레이드 옵션을 확인하세요. (`properties.versionUpgradeOption`).
   Deployments - List 참조 (API 2024-10-01) 에 설명되어 있습니다:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   배포 목록을 표시하는 Azure CLI 명령은 여기서 검증하지 않았습니다.
2. 인벤토리 항목을 하나 작성합니다. `deployment_type` 는 SKU 이름입니다. 검토한
   버전을 `version` 에, 배포에서 현재 제공하는 버전을
   에 입력하세요 `resolved_version`; 값이 일치하지 않으면 거부됩니다. 업그레이드 정책은
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` 이어야 하며,
   `OnceCurrentVersionExpired` 배포를 다른 버전으로 변경할 수 있습니다. 또한
   명시적인 버전이 없는 배포에는 변경될 수 있는 기본값이 지정됩니다.
3. 숨겨진 종속성을 나열하세요. (채점기, 도구 모델, 에이전트 정의,
   라우터) 를 `dependencies`.
4. 프로젝트 연결 또는 게이트웨이가 모델 앞에 있는 경우,
   양쪽 끝과 실제 백엔드 버전을 모두 확인하세요. 연결이 작동한다고 해서 모델이
   승인된 것은 아닙니다.
5. 버전, 지역 또는 SKU를 변경한 후, 공급자 공지가 있을 때, 그리고 매월
   사전 점검을 다시 실행하세요.

## Foundry Local 사전 점검

### 확인 항목

검사는 다음 순서로 실행됩니다. Python과 SDK는 환경에서 가져오고,
카탈로그 검사는 저장된 카탈로그 파일 두 개에서, 프로브는 실제 실행에서 가져옵니다:

1. Python 버전은 고정된 SDK의 범위인 3.11~3.14입니다.
2. 설치된 `foundry-local-sdk` 버전은 고정된 릴리스와 정확히 일치합니다.
3. 별칭은 카탈로그에 있습니다. 다른 모델로 대체하지 않습니다.
4. 별칭과 CPU 변형은 `Public` 출처에서 가져오며,
   `apache-2.0` 또는 `MIT` 라이선스가 있어야 하고 CPU 변형에 다운로드 크기가 표시되어야 합니다. 다운로드
   크기는 다운로드 전에 학습자가 확인할 수 있도록 표시됩니다.
5. 에이전트 강의에는 카탈로그의 도구 호출 플래그가 true여야 합니다. 플래그가 false인 경우와
   카탈로그에 플래그가 표시되지 않는 경우 모두 사용할 수 없습니다.
6. 프로브를 통과합니다. 모델의 사용 가능 여부는 플래그가 아니라 실제 동작으로 판단합니다. 모델이
   플래그를 true로 보고하면서도 도구 왕복 호출에 실패할 수 있습니다. 채팅 강의는
   짧은 응답이 필요하고, 에이전트 강의는 도구 왕복 호출이 필요합니다.

이 없으면 `--live` 프로브를 실행할 수 없으므로 최선의 결과는 NOT EXECUTED입니다
(`probe_not_run`또는 `sdk_not_installed` SDK가 없는 경우입니다). 프로브를 통과해야만
ACCEPTED가 됩니다. 거부 결과는 항상 NOT EXECUTED 사유보다 우선하며, 두 결과 모두
표시됩니다.

여기서는 별칭이 없으면 거부됩니다. 강의에서는 실행 시 코드에서 별칭을 확인하고
명확한 메시지와 함께 건너뛰세요. 절대로 다른 모델로 대체하지 마세요.

### 카탈로그 저장

이 도구는 Foundry Local CLI에서 저장한 두 파일로부터 카탈로그를 읽습니다:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

해당 CLI를 처음 실행하면 Foundry Local 서비스가 시작되며 실행 공급자가
다운로드될 수 있습니다. 사전 점검은 CLI를 실행하지 않습니다. Windows PowerShell 5.1은
리디렉션할 때 UTF-16으로 기록하며, `>`도구는 UTF-8만 읽고 추측하지 않고
`catalog_unreadable` 오류를 보고합니다.

### 실행

카탈로그 플래그가 false인 별칭을 사용하는 에이전트 강의:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

확인 날짜는 UTC 기준 오늘 날짜입니다. 이 컴퓨터에는 Foundry Local이 없으므로
거부 결과가 NOT EXECUTED 사유 옆에 표시됩니다. Foundry Local이 없는 컴퓨터에서
모든 카탈로그 검사를 통과한 별칭은 NOT EXECUTED입니다. 이는
실패도 다운로드도 절대 아닙니다:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python 및 SDK

| Python | 설치된 SDK | 결과 |
|---|---|---|
| 3.11~3.14 | `foundry-local-sdk` 2.4.1 | 카탈로그 검사를 계속합니다. |
| 3.11~3.14 | 그 밖의 모든 버전 | REJECTED, `sdk_outside_pin`. |
| 3.11~3.14 | 없음 | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 이상 또는 3.11 미만 | 무엇이든 | REJECTED, `python_version_unsupported`. |

강의의 requirements는 다음과 같이 SDK 버전을 고정하세요:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 및 2.5.0 휠에는 `Requires-Python: <3.15,>=3.11`이 선언되어 있습니다. 이
마커가 없으면 Python 3.15의 pip는 오류를 내지 않고 이전 1.2.x 계열로 해석합니다 (1.2.4가
대신 확인되었습니다) . 이 마커를 사용하면 pip가 명확한 오류를 냅니다. 절대로
`pip install foundry-local`를 실행하지 마세요. 이 이름은 관계없는 서드파티 자리표시자입니다.
조직에서 승인한 패키지 소스에서 설치하세요. 사전 점검은
pip보다 엄격합니다 `==`: 사전 릴리스, 사후 릴리스 또는 다음과 같은 로컬 버전
`2.4.1+cpu` 은 `sdk_outside_pin`.

버전을 고정할 때 기록한 스모크 테스트에서는 공식 날씨 도구
흐름이 다음 버전에서 올바르게 응답했고 `qwen2.5-0.5b` SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
및 SDK 2.5.0에서는 거부했습니다. 버전을 변경하기 전에 실제 프로브를
실행하세요.

### 실제 프로브

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

가 있고 `--live` 카탈로그 파일이 없으면 별칭 및 변형 목록은
설치된 SDK에서 가져옵니다. 카탈로그 파일 두 개가 모두 있으면 해당 파일이 카탈로그를 제공하고 SDK는
프로브에만 사용됩니다. `--cache-dir` SDK가 모델 캐시를 사용하도록 지정합니다.

- 변형이 로컬 캐시에 이미 있어야 합니다. 캐시되지 않은 변형은
  건너뛰고 (NOT EXECUTED로 표시되며, `probe_skipped`) 다운로드하지 않습니다.
- 채팅 강의는 1~40단어의 응답으로 통과합니다.
- 에이전트 강의는 읽기 전용 도구를 사용한 왕복 호출로 통과합니다.
  `lookup_course_topic`: 모델이 도구를 호출하고 올바른 이름과
  유효한 인수를 사용해야 하며, 조회에서 주제를 찾아야 하고, 최종 답변은
  조회 결과를 사용해야 합니다.
- 프로브 오류 텍스트는 500자로 잘립니다. 로컬 경로가 포함될 수 있으므로
  공유하기 전에 내용을 확인하세요.
- 사전 점검은 모델이나
  실행 공급자를 다운로드하거나, 모델을 등록하거나, 웹 서비스를 시작하는 SDK 함수를 호출하지 않습니다. 코드에 그러한 이름이 나타나면
  테스트가 실패합니다.
- 실제 SDK를 대상으로 실제 실행 경로를 테스트하지는 않았습니다. 이 파일의 끝을 참조하세요.

### 로컬 모델 수명 주기

Foundry Local의 수명 주기 또는 사용 중단 정책을 찾지 못했습니다. pull request에 확인한 날짜와 출처를 기록하고, "공지를 찾지 못함"이라고
기재한 뒤 게시 전에, 그리고 매월 다시 확인하세요.
사전 점검이 대신 확인해 주지는 않습니다. 사전 점검은
별칭이 카탈로그에서 사라졌는지만 확인할 수 있습니다 (`alias_missing`).

A `phi-3` 별칭에는 다음 경고가 표시됩니다 `older_family`: 새
샘플에서는 더 최신 모델 계열을 우선 사용하세요. 이는 최신성을 위한 권장 사항이지 사용 중단 공지가 아니며, 경고는
판정을 절대 바꾸지 않습니다.

## 규칙 및 테스트

모든 규칙, NOT EXECUTED 사유 및 경고에는 다음과 같은 이름의 테스트가 있습니다: `test_` 및 해당
코드. 다음의 보호 테스트는 `tests/test_guards.py` 표와
코드가 서로 일치하지 않으면 실패합니다.

### 수명 주기 규칙

| 규칙 | 종류 | 의미 | 테스트 |
|---|---|---|---|
| `inventory_incomplete` | 검증되지 않음 | 샘플 경로, 모델, 위치 또는 배포 유형이 누락되었습니다. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | 검증되지 않음 | 버전이 비어 있거나 latest, default 또는 auto입니다. 검토한 정확한 버전이 아닙니다. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | 제외됨 | 배포가 검토한 것과 다른 버전으로 확인됩니다. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | 제외됨 | 업그레이드 정책에 따라 배포 버전이 변경될 수 있습니다. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | 검증되지 않음 | 업그레이드 정책이 기록되지 않았습니다. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | 검증되지 않음 | 모델 및 버전에 대한 수명 주기 기록이 없습니다. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | 검증되지 않음 | 기록이 다른 위치에 적용되므로 이 위치에 대한 근거가 없습니다. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | 검증되지 않음 | 기록이 다른 배포 유형에 적용되므로 이 유형에 대한 근거가 없습니다. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | 검증되지 않음 | 같은 튜플에 대한 두 기록의 단계 또는 날짜가 서로 다릅니다. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | 제외됨 | 단계가 프리뷰입니다. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | 제외됨 | 단계가 레거시입니다. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | 제외됨 | 단계가 사용 중단 예정, 사용 중단 또는 폐기 상태입니다. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | 검증되지 않음 | 단계가 일반 공급 상태가 아니며 사전 점검에서 인식하는 단계도 아닙니다 (예: Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | 검증되지 않음 | 사용 중단 날짜가 없거나 날짜 형식이 아닙니다. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | 검증되지 않음 | 폐기 날짜가 없거나 날짜 형식이 아닙니다. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | 제외됨 | 사용 중단 날짜가 기준일과 같거나 그 이전입니다 (날짜가 하한인 경우 검증되지 않음). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | 제외됨 | 폐기 날짜가 기준일과 같거나 그 이전입니다 (날짜가 하한인 경우 검증되지 않음). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | 검증되지 않음 | 하한은 퍼블릭 클라우드이며 미세 조정되지 않은 모델에만 유효합니다. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | 검증되지 않음 | 마일스톤의 날짜 출처를 설명하는 근거 텍스트가 없습니다. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | 검증되지 않음 | 기록에 출처가 나열되어 있지 않습니다. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | 검증되지 않음 | UTC 확인 날짜가 없거나 날짜 형식이 아니거나 기준일보다 늦습니다. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | 검증되지 않음 | 확인 날짜가 기준일보다 역월 기준으로 한 달 넘게 오래되었습니다. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | 종속성이 | 숨겨진 종속성 (채점기, 도구 모델, 에이전트 정의, 라우터) 와 같은 규칙 검사에서 실패한 경우 제외되며, 그 외에는 검증되지 않음 | `LifecycleRuleTests.test_ineligible_dependency` |

### 수명 주기: NOT EXECUTED

| 사유 | 종류 | 의미 | 테스트 |
|---|---|---|---|
| `no_inventory` | 미실행 | 인벤토리에 제공된 샘플이 없으므로 확인하지 않았습니다. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | 미실행 | 수명 주기 기록이 없으므로 근거를 제시할 수 없습니다. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | 미실행 | 로그인하지 않은 상태에서 수명 주기 데이터를 내보냈으므로 근거로 사용할 수 없습니다. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | 미실행 | 데이터 파일이 없거나 UTF-8 JSON 형식이 아니거나 구조가 잘못되었습니다. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local 규칙

| 규칙 | 종류 | 의미 | 테스트 |
|---|---|---|---|
| `python_version_unsupported` | 거부됨 | Python 버전이 고정된 SDK의 범위인 3.11~3.14를 벗어납니다. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | 거부됨 | 설치된 foundry-local-sdk가 고정된 릴리스와 정확히 일치하지 않습니다. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | 거부됨 | 별칭이 카탈로그에 없습니다. 다른 모델로 대체하지 않습니다. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | 거부됨 | 별칭 레코드 또는 CPU 변형이 Public 출처에서 제공되지 않았습니다. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | 거부됨 | 라이선스가 없거나 apache-2.0 또는 MIT가 아닙니다. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | 거부됨 | 별칭에 CPU 변형이 없습니다. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | 거부됨 | CPU 변형에 다운로드 크기가 표시되어 있지 않습니다. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | 거부됨 | 에이전트 레슨에는 도구 호출이 필요하지만 카탈로그 플래그가 false입니다. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | 거부됨 | 에이전트 레슨에는 도구 호출이 필요하지만 카탈로그에 플래그가 없습니다. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | 거부됨 | 플래그 값과 관계없이 프로브를 실행했지만 모델이 통과하지 못했습니다. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: 실행되지 않음

| 사유 | 종류 | 의미 | 테스트 |
|---|---|---|---|
| `sdk_not_installed` | 실행되지 않음 | foundry-local-sdk가 설치되어 있지 않으므로 Foundry Local을 사용할 수 없습니다. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | 실행되지 않음 | 카탈로그 데이터가 제공되지 않았습니다. 두 카탈로그 파일을 모두 전달하거나 --live를 사용하세요. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | 실행되지 않음 | 카탈로그 파일이 없거나 UTF-8 JSON이 아니거나 형식이 올바르지 않습니다. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | 실행되지 않음 | 라이브 프로브가 요청되지 않았습니다. 변형이 캐시에 있는 상태에서 --live를 전달하세요. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | 실행되지 않음 | 해당 변형은 로컬 모델 캐시에 없습니다. 이 사전 검사는 다운로드를 수행하지 않습니다. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | 실행되지 않음 | 라이브 런타임을 열 수 없었습니다. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: 경고

| 경고 | 종류 | 의미 | 테스트 |
|---|---|---|---|
| `older_family` | 경고 | phi-3 계열은 오래된 계열입니다. 새 샘플에서는 최신 계열을 사용하는 것이 좋습니다. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | 경고 | 프로브는 완료되었지만 SDK를 닫는 데 실패했습니다. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## 기타 사례 및 테스트

| 사례 | 테스트 |
|---|---|
| 두 마일스톤이 모두 더 늦다는 증거가 있는 적격 튜플은 허용됨 | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| 컷오프 날짜와 같은 마일스톤은 거부됨 | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| 컷오프 날짜보다 하루 늦은 하한은 허용됨 | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| 마일스톤 중 하나라도 기간 내에 있으면 샘플이 거부됨 | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| 컷오프 날짜는 해당 월의 마지막 날로 제한됨 | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` 버전 2025-12-11, 지원 종료일 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` 버전 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| 각주에만 표시된 지원 중단 | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| 각 거부 픽스처는 각각의 규칙에 걸림 | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| 이미 지원 중단된 채점기는 샘플을 거부함 | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| 인증되지 않은 내보내기는 실행되지 않음 | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| 모든 수명 주기 결과에서 네트워크 호출 횟수는 0으로 보고됨 | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| 채팅 레슨은 프로브를 통과한 후에만 허용됨 | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| 에이전트 레슨은 도구 왕복 테스트를 통과한 후에만 허용됨 | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Foundry Local이 없는 컴퓨터에서는 실행되지 않으며 아무것도 열리지 않음 | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| 라이브 실행은 캐시에 없는 변형을 그대로 둠 | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## 픽스처

모든 픽스처는 오프라인 JSON이며 `description`. 어떤 픽스처에도 테넌트,
구독, 배포 이름, 키 또는 엔드포인트가 포함되어 있지 않습니다.

| 픽스처 | 내용 |
|---|---|
| `lifecycle/records.json` | 수명 주기 레코드. `gpt-5.2`, `gpt-4o-mini` 및 `mistral-document-ai-2512` 에는 2026-12-11에 지역 모델 목록과 지원 종료 일정에서 읽은 값이 들어 있습니다 (해당 `gpt-5.2` 지원 중단일은 하한값입니다). 모든 `example-*` 레코드는 SYNTHETIC입니다. |
| `lifecycle/records_unauthenticated.json` | 로그인하지 않은 상태에서 내보내기를 시도한 기록입니다. |
| `lifecycle/inventory_eligible.json` | 2026-12-11에 허용되는 SYNTHETIC 샘플입니다. |
| `lifecycle/inventory_regression.json` | 회귀 샘플 세 개로, 모두 2026-12-11에 거부됩니다. |
| `lifecycle/inventory_rejections.json` | 각각 하나의 규칙에 걸리는 SYNTHETIC 샘플입니다. |
| `lifecycle/inventory_empty.json` | 샘플 없음: 실행되지 않음. |
| `foundry_local/aliases.json` | 의 구조 `foundry model list -o json`: 실제 내보내기에서 복사한 레코드 9개와 SYNTHETIC `example-*` 소스, 라이선스, 크기 규칙을 위한 레코드 3개입니다. |
| `foundry_local/variants.json` | 의 구조 `foundry model list --variants -o json`이며, 실제 데이터와 SYNTHETIC 데이터의 구성은 동일합니다. |
| `foundry_local/environments.json` | Python 및 SDK 조합의 이름으로, Python 3.15와 SDK 2.5.0 및 1.2.4를 포함합니다. 실제 인터프리터가 아니라 설명용입니다. |
| `foundry_local/probe_results.json` | 테스트 더블로 사용한 프로브 결과입니다. 두 실패 결과는 SDK 2.5.0에서 기록했고, 통과 및 캐시되지 않음 형태는 구성한 것입니다. |

목록에 있는 경로는 자리 표시자이며 이 저장소의 파일이 아닙니다.
실제 레코드의 날짜는 2026-12-11에 확인했으며 오래된 정보가 됩니다. 다음 출처에서
다시 확인한 뒤 새로운 결정을 내릴 때 참고하세요.

## 검증되지 않은 사항

- 실제 SDK를 대상으로 Foundry Local 라이브 프로브를 실행하지 않았습니다. 테스트는
  가짜 SDK를 통해서만 이를 실행합니다 (`tests/_fake_sdk.py`).
- SDK를 초기화하거나 카탈로그를 나열할 때 네트워크 요청이 발생하는지는
  검증되지 않았습니다. `--live` 네트워크를 사용할 가능성이 있다고 간주하세요.
- SDK 카탈로그가 `Public` 소스에 어떻게 대응되는지는 검증되지 않았습니다. 한
  기록된 실행에서는 CLI가 53개를 나열한 반면 SDK는 별칭 52개를 나열했으며,
  `deepseek-r1-1.5b`는 없었습니다. 라이브 카탈로그는 해당 별칭을 `alias_missing` 로 보고하고,
  CLI 내보내기는 `no_cpu_variant`로 보고합니다. 둘 다 거부합니다.
- 의 출력 형식과 `az cognitiveservices model list` 배포를
  나열하는 명령의 출력 형식은 검증되지 않았습니다.
- 기록된 실패는 고정된 버전인 2.4.1이 아니라 SDK 2.5.0에서 발생했습니다.
  `lookup_course_topic` 프로브는 2.4.1에서 실행되지 않았습니다.
- 별칭마다 CPU 변형이 하나라고 가정합니다. 목록에서 첫 번째 항목입니다.
- 시간대 오프셋이 없는 날짜와 시간은 UTC로 읽습니다.
- 가드 테스트는 증명이 아니라 경고 장치입니다. import와 이름을 살펴보지만
  어떤 코드 경로도 네트워크에 도달하지 않는다는 점을 보여줄 수는 없습니다.
- 테스트는 Windows에서만, Python 3.10부터 3.15.2까지 실행했습니다. Python 3.15에서의 Foundry Local 사전 검사
  사례는 설명된 환경으로 확인했으며, 실제 Python 3.15 인터프리터의 SDK로 확인한 것은 아닙니다.
  고정된 SDK가
  3.15를 지원하지 않기 때문입니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->