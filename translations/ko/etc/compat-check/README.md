# Python 호환성 검사기

이 폴더를 사용해 Python 버전을 변경하기 전에 다음 질문에 답하세요
과정에서: **한 트랙의 모든 요구 사항 파일을
해당 Python에서?**

검사기는 pip의 리졸버에 질의합니다. 패키지를 설치하거나 소스에서 빌드하지 않으며
노트북 코드도 실행하지 않습니다. 따라서 Python이 하나만 설치된 노트북에서도
Windows와 Linux에서 Python 3.11, 3.12, 3.13, 3.14, 3.15를 판별할 수 있습니다.
대상 Python은 pip에 전달하는 숫자일 뿐입니다.

> **유지 관리자의 검토를 위한 초안.** 이 폴더의 어떤 것도 CI에서 실행되지 않습니다.
> 의 워크플로는 `ci-draft/` 바깥에 두었습니다 `.github/` 일부러 그렇게 했습니다.

## 이 폴더의 내용

| 경로 | 용도 |
|---|---|
| `check_lane.py` | 검사기입니다. Python 표준 라이브러리만 사용합니다. |
| `lanes.json` | 트랙 정의, 요구 사항 집합, 플랫폼 및 예상 실패 목록입니다. |
| `fixtures/` | 기록된 리졸버 실행 결과로, 테스트와 `--from-fixtures` 오프라인으로 실행할 수 있습니다. |
| `tests/` | 오프라인 단위 테스트입니다. pip를 실행하지 않습니다. |
| `ci-draft/lane-checks.yml` | 초안 GitHub Actions 워크플로이며, 활성화되어 있지 않습니다. |

## 트랙 실행

1. 저장소 루트에서 검사기용 작은 환경을 만듭니다. 다음을 사용하세요.
   Python 3.10 이상: 단위 테스트는 3.10, 3.11, 3.12, 3.13, 3.14
   및 3.15에서 통과하며, 이전 버전은 시험하지 않았습니다. 트랙의 Python을
   설치할 필요는 없습니다.

   ```powershell
   python -m venv .venv-compat
   ```

   Linux 또는 macOS에서는 `python3 -m venv .venv-compat`를 사용하고
   `./.venv-compat/bin/python` 아래 명령어에 나오는 곳에
   `.\.venv-compat\Scripts\python.exe`를 실행하세요. 검사기에는 pip의 `--report`
   옵션이 필요하며 pip 26.1과 26.3에서만 테스트했으므로 pip 26 이상을 사용하세요.

2. 트랙 하나 또는 모든 트랙을 확인합니다:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. 각 요구 사항 파일의 상태 줄을 확인하세요 (아래 표 참고).
   종료 코드는 `0` 모든 파일이 해결되었거나 예상된 실패인 경우, `1`
   트랙 검사에 실패한 경우, `2` 도구에 문제가 있는 경우,
   인덱스 또는 `lanes.json`에 문제가 있는 경우를 나타냅니다. `2` 는 트랙에 대한 증거가 아닙니다. 다시 실행하세요.

pip는 패키지 인덱스를 다음에서 읽습니다. **사용자 자신의 pip 설정**. 검사기는
인덱스 옵션을 허용하지 않고, 인덱스 주소를 출력하지 않으며, 어떤 파일에도 기록하지 않습니다.
이 폴더의 어떤 파일에도 인덱스 주소, 토큰 또는 자격 증명을 추가하지 마세요.
파일에.

## 결과 읽기

| 상태 | 의미 |
|---|---|
| `RESOLVES` | pip가 이 Python 및 플랫폼에서 모든 패키지에 대한 휠을 찾았습니다. |
| `NO WHEEL FOR <platform>` | 하나 이상의 요구 사항에 설치 가능한 휠이 없습니다. 차단 항목 줄에 패키지, 버전 및 이유가 표시됩니다 (예: `Requires-Python`, 이 태그에 맞는 휠이 없음, 또는 릴리스 후보만 있음). |
| `CONFLICT` | 모든 패키지에 휠이 있지만, 핀을 함께 충족할 수 없습니다. 충돌하는 패키지가 표시됩니다. |
| `EXPECTED-FAIL` | 집합이 `lanes.json` 에서 예상하는 대로 실패하고, 이유가 출력됩니다. |
| `UNEXPECTED-PASS` | 예상 실패로 등록된 집합이 이제 해결됩니다. 다음에서 제거하고 `expected_fail` 기뻐하세요. |
| `ERROR` | 도구 또는 인덱스에 문제가 있었습니다 (시간 초과, HTTP 오류). 다시 실행하세요. |

패키지 표에는 해결된 각 패키지와 버전 및 휠 태그가 표시됩니다.
표시는 `*` 요구 사항 파일에 적힌 패키지를 나타냅니다. 나머지는
종속 항목으로 가져온 것입니다.

로 표시된 차단 항목은 `(needed by <package>)` 다른 패키지를 통해 pip가 충족한 종속 항목입니다.
건너뛴 릴리스에 관한 pip의 메모에는 프로젝트 이름이
표시되지 않으므로, 검사기는 이런 차단 항목이나 여러 요구 사항을 한 번에 확인하는 실행에서
발견한 차단 항목에 그 메모를 사용하지 않습니다. 대신
`no-wheel` 패키지에 다른 Python이 필요하다고 pip 자체가 알리는 경우에만 보고합니다.
검사기는 요구 사항 하나만 pip에 질의할 때만 해당 메모를 사용합니다.
그래서 `--no-diagnose`이러한 단일 요구 사항 실행을 건너뛰는 경우에는
최신 릴리스에 다른 Python이 필요한 패키지가 다음과 같이 표시됩니다. `no-wheel`.

특정 Python에서 전체 상황을 파악하려면 요구 사항 파일을 직접 확인하세요:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

여러 Python 및 플랫폼의 행렬을 채우려면 (시간이 걸립니다;
`--record` 각 셀을 저장하며 `--reuse` 이미 저장된 셀은 건너뜁니다):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

를 사용하면 `--list` 모든 요구 사항 집합, 플랫폼 및 트랙을 확인할 수 있습니다.

## 작동 방식

각 셀마다 (요구 사항 집합 하나, Python 하나, 플랫폼 하나) 검사기는

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

를 실행하고 pip 출력의 JSON 보고서를 읽습니다. 아무것도 설치하지 않으며,
보고서 (다운로드 주소가 들어 있는 보고서) 는 메모리에서 잘라내므로 해당
주소가 파일에 기록되지 않습니다.

- **비용이 적은 이유:** 인덱스는 패키지 메타데이터를 제공하므로 pip는
  해결 과정에서 용량이 큰 휠을 다운로드하지 않습니다.
- **이유 `--only-binary=:all:`:** 과정에서 패키지를 컴파일하면 학습자의
  노트북에 부담을 줍니다. 소스 배포본만 있는 패키지는 "휠 없음"으로 간주합니다.
- **환경 마커:** 검사기는 대상 플랫폼에 적용되는 `sys_platform`,
  `os_name` 및 이와 유사한 값을 pip에 알려줍니다. 다음에
  나열된 마커만 `allowed_marker_overrides` 재정의할 수 있습니다.
- **건너뛴 줄:** 줄 자체의 마커가 대상 Python에서 거짓이면 (예를 들어
  3.15에서 `foundry-local-sdk>=2.5.0; python_version < "3.15"` 확인할 때),
  pip는 오류 없이 해당 줄을 건너뜁니다. 검사기는 건너뛴 `note:` 각 줄마다
  표시하므로 마커가 실수로 휠 누락을 감출 수 없습니다. pip에서
  오류를 확실히 내게 하려면 일반적인 최솟값만 두고 마커는 붙이지 마세요.
- **문제 원인 찾기:** 파일 전체가 실패하면 검사기는 각 요구 사항을
  개별적으로 테스트하고, 실패한 항목을 제거한 뒤 나머지를 다시 해결합니다.
  이렇게 하면 한 트랙 실행에서 여러 차단 항목의 이름을 확인할 수 있고 (실제 충돌과
  휠 누락을 구분할 수 있습니다).
- **릴리스 후보:** 사전 릴리스만 설치할 수 있는 경우 상태는
  입니다 `NO WHEEL` 단, 집합에서 `pre` 를 요청한 경우는 예외입니다 `lanes.json`.

### 플랫폼

| 의 이름 `lanes.json` | 의미 |
|---|---|
| `win_amd64` | x86-64 Windows입니다. |
| `manylinux2014_x86_64` | 가장 오래된 공통 휠 태그를 사용하는 Linux입니다. |
| `manylinux_2_28_x86_64` | 최신 glibc를 사용하는 Linux입니다. Linux 트랙에는 이 항목을 사용하세요. NumPy 2.3 이상은 `manylinux_2_27` 및 `manylinux_2_28` 휠만 배포하므로 `manylinux2014_x86_64` 에서는 잘못된 "휠 없음" 결과가 나옵니다. |
| `macosx_14_0_arm64` | Apple 실리콘 기반 macOS입니다. |

## 트랙 변경

모든 내용은 `lanes.json`.

1. 에 있습니다. 요구 사항 집합을 추가하려면 `requirement_sets`아래에 항목을 추가하세요. 해당 항목을
   파일에 (`"file": "requirements.txt"`)연결하거나, `pip:` conda 파일의 목록에
   (`"file": "environment.yml", "section": "pip"`)연결하거나, 줄을 인라인으로 나열하세요
   (`"inline": ["numpy>=2"]`).
2. 트랙에서 사용하려면 트랙의 `sets`에 이름을 추가하세요. 해당 집합은 해결되어야 합니다.
3. 알려진 문제를 기록하려면 집합을 `expected_fail` 로 옮기고
   패키지와 최소 한 문장으로 된 이유를 적으세요:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. 트랙을 다시 실행하세요. 차단 항목이 해결되면 `UNEXPECTED-PASS`,
   가 표시되며, 이는 `lanes.json` 및 계획을 업데이트하라는 신호입니다.

## 테스트용 실행 결과 기록

픽스처는 주소를 모두 제거한 리졸버 응답입니다. 각 pip
실행의 픽스처에는 요구 사항 줄, 종료 코드, pip 오류 텍스트 및
잘라낸 보고서가 포함됩니다. 보고서에는 패키지 이름, 버전, 휠 파일 이름과 해당 패키지가
요청되었는지, 철회되었는지 또는 다음 항목의 제한을 받았는지가 기록됩니다 `Requires-Python`. 다운로드
주소, 파일 해시, 인덱스 주소 또는 로컬 경로는 저장하지 않습니다. 다음을 변경한 후
다시 기록하세요: `lanes.json` 또는 요구 사항 파일:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

pip나 네트워크 없이 재생합니다:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

요구 사항 줄, Python 버전, 플랫폼 또는 마커 재정의가
변경되면 픽스처는 "오래된" 상태가 됩니다. 검사기는 추측하지 않고 이를
알립니다.

## 테스트 실행

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

테스트는 오프라인으로 실행됩니다. 또한 배포 파일에 URL,
다운로드 링크, 파일 해시 또는 로컬 경로가 없는지도 확인합니다.

## 검사기로 알 수 없는 것

- **Conda 패키지.** `pytorch`, `torchvision` 및 `opencv` conda 파일에 있는 항목은
  pip 패키지가 아니므로 검사하지 않습니다.
  `conda-pins-proxy` 집합은 pip에 동일한 버전 핀만 질의합니다
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` 등). conda
  빌드는 별개이므로 해당 집합을 증명이 아닌 참고 자료로 취급하세요.
- **코드의 실행 여부.** 해결된 집합도 가져오기 또는 실행 시점에
  실패할 수 있습니다. 다음을 사용해 `etc/notebook-tests` 노트북을 실행하세요.
- **업스트림의 실제 상태.** 결과는 pip가 사용하도록
  설정된 패키지 인덱스에 관한 것입니다. 다른 인덱스에 최신 휠이 있을 수 있고, 인덱스가
  공개 레지스트리보다 업데이트가 늦을 수도 있습니다.
- **공개 CI.** GitHub 호스팅 러너는 공개 레지스트리를 사용합니다. 해당 환경에서 통과한 실행 결과는
  공개 레지스트리가 제공하는 내용을 보여줍니다. 내 컴퓨터의 인덱스가
  동일한 파일을 제공한다는 뜻은 아닙니다.
- **Git에서 설치하는 패키지.** URL이나 경로가 포함된 요구 사항 줄은
  의도적으로 거부되므로 요구 사항 파일을 통해 검사기가 다른 인덱스로 연결될 수 없습니다.

실행을 일찍 중단했다면, 실행이 남긴 `.compat-check-work` 폴더를 삭제하거나
또는 다른 위치를 선택하세요. `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->