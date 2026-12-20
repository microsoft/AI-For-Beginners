# 재현 가능한 노트북 실행

이 실행기는 기여자가 실제로 실행된 노트북 셀을 확인할 수 있도록 돕습니다. 실행에 사용된
소스 리비전과 Python 환경도 함께 기록합니다. 실행된 노트북 사본과 JSON 보고서를 저장하며,
원본 노트북을 덮어쓰지 않습니다.

실행에 성공했다고 해서 모델의 품질이 입증되는 것은 아닙니다. 실행
보고서와 더불어 학습 목표, 평가 방법, 측정 결과도 검토하세요.
번역 폴더는 항상 제외됩니다.

## 격리된 환경 준비

검토 중인 레슨에서 지원하는 Python 버전을 사용하세요. 가상 환경을 사용하면 패키지를
다른 레슨 및 시스템의 Python과 분리할 수 있습니다. 먼저 레슨에 호환되는
종속 항목을 설치한 다음 이 폴더의 하니스 도구를 설치하세요.
이 폴더의 하니스 도구를 설치하세요.

예를 들어 저장소 루트에서 PowerShell을 사용하는 경우:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

설치에는 조직에서 승인한 패키지 소스나 라우팅 래퍼를 사용하세요.
내부 패키지 피드 URL이나 자격 증명을 requirements 파일에 넣지 마세요.
실행기는 패키지를 설치하거나 PR 코드를 다운로드하지 않습니다.

하니스 도구에는 PyTorch, TensorFlow, 데이터 세트 또는 모델 가중치가 포함되어 있지 않습니다.
호환되지 않는 종속 항목 스택마다 별도의 환경을 사용하세요. 모든 테스트를 한 번의
명령으로 실행하려고 TensorFlow와 PyTorch 레슨 환경을
혼합하지 마세요.

## 노트북 전체 실행

먼저 노트북 코드를 검토하세요. 노트북을 실행하면 데이터를 다운로드하고 레슨
디렉터리에 파일을 만들며 환경에 접근할 수 있습니다. 실행기는 샌드박스가 아닙니다.
각 노트북은 실행기를 시작한 것과 동일한 Python 실행 파일을 사용하는 새 커널에서 실행됩니다.
노트북에 저장된 커널 이름은 이 설정에 영향을 주지 않습니다.

소스 루트는 현재 체크아웃이거나 정확한 PR 리비전의 별도 체크아웃일 수 있습니다.
새 증거 저장 디렉터리를 선택하세요 **체크아웃 외부에** 두세요:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

다음을 사용하면 `--notebook` 여러 번 실행하여 노트북을 여러 개 실행할 수 있습니다. 또는 다음을 선택하세요:
미리 정의된 테스트 모음 하나를 선택하세요:

| 테스트 모음 | 포함된 소스 범위 | 관련 PR |
|---|---|---|
| `nlp` | GPT를 포함한 NLP PyTorch 노트북 7개 | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightning 소개 | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim 임베딩 | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

이 테스트 모음은 경로를 지정할 뿐, 구현이 승인되었거나 병합되었음을 의미하지 않습니다. 선택한 체크아웃에
없는 노트북은 건너뛰지 않고 명시적으로 실패합니다.
적절한 검토 완료 PR 체크아웃을 `--root` 추가 사항을 테스트할 때 지정하세요.
하니스 스크립트는 이 브랜치에 그대로 두고 별도의 소스에 대해 실행하세요:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` 은 초 단위 제한입니다 <strong>셀마다</strong>, 학습을 포함한/다운로드
셀의 제한 시간입니다. 오류가 발생하거나 시간이 초과되면 명령은 0이 아닌 코드로 종료되고
부분적으로 실행된 노트북이 보존됩니다. 기존 증거 디렉터리는 절대 덮어쓰지 않습니다.
다음과 같은 노트북 태그는 `skip-execution` 또는 `raises-exception` 실패를 숨기지 않습니다.

## 스모크 테스트 결과를 정확하게 해석하세요

스모크 테스트는 비어 있지 않은 코드 셀 중 앞부분 몇 개만 실행합니다. 이를 통해
가져오기나 설정 오류를 빠르게 발견할 수 있지만, 학습,
평가 또는 이후 실습이 작동한다는 것을 입증하지는 않습니다.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

보고서에는 `smoke_passed`라고 기록되며, 절대로 `passed`라고 기록되지 않습니다. 노트북이 스모크 테스트 제한보다 짧더라도 마찬가지입니다.
전체 실행에서는 절대로 `--max-cells`을 허용하지 않습니다. 어느 실행 모드도
모델을 조용히 다시 작성하거나 에포크 수를 줄이거나 사용할 수 없는 자산을 대체하지 않습니다.

## 증거 해석

실행된 노트북과 함께 `report.json` 을 읽으세요. `notebooks/`.
보고서에는 Git 리비전과 변경 사항 여부, 소스 SHA-256 해시, Python
실행 파일/버전, 설치된 패키지 버전, 요청된 시드/장치, 셀
개수, 경과 시간, 종속 항목 일관성 및 실행 오류가 포함됩니다.

실행기는 실행 전에 저장된 출력을 지우고, `pip check` 이 성공적으로 완료되어야 합니다.
기본적으로 CPU에서 볼 수 있는 CUDA 설정을 사용하며, 각 노트북 실행 전에 Python과 설치된
NumPy/PyTorch 패키지의 시드를 설정합니다. 다음을 사용하면 `--device auto` 현재 환경의
GPU 가시성을 유지하고 `--seed` 초기 시드를 변경할 수 있습니다. 노트북
코드가 이러한 설정을 덮어쓸 수 있으므로 동작을 문서화하세요. 난수 시드만으로는
하드웨어, 패키지 버전 또는 데이터 세트가 달라져도 동일한 결과가 보장되지 않습니다.

재현성을 위해 깨끗한 체크아웃을 사용하고, 호환되는 환경
사양과 버전 목록을 모두 보관하세요. 변경 사항 플래그는
커밋만으로는 소스를 재현할 수 없다는 경고입니다. 검토한 패치도 보존하세요.
패키지 목록에는 이름과/버전이 포함되며, 비공개 레지스트리 URL은 포함되지 않습니다.
실행된 출력과 오류 메시지에 민감한 정보가 포함될 수도 있습니다.
아티팩트를 공유하기 전에 검토하세요.

검토 대상 기여에 다음 추가 검사를 사용하세요:

| 영역 | 실행 성공 여부 외에 확인할 증거 |
|---|---|
| NLP 종속 항목 | 지원되는 Python 버전, 종속 항목의 정상적인 해결, 실제 사용된 모델, 생략된 사전 학습 벡터 다운로드 여부. 수정되었거나 부분 실행된 결과는 변경 없이 전체 실행한 결과가 아닙니다. |
| DQN | 학습/및 평가 보상, 에피소드 수, 시드, 측정된 CPU 실행 시간. 예외가 발생하지 않았다는 이유만으로 수렴했다고 추정하지 마세요. |
| NER | 잘못된/태그나 고아 BIO 태그가 개체 디코더와 평가에서 일관되게 처리되는지 확인하세요. 명시적인 소규모 예시와 보류된 데이터의 개체 수준 점수도 살펴보세요. |
| Lightning | 실제 학습, 검증 및 테스트 루프 호출 여부, 로거/플로팅 출력. `trainer.fit(...)` 은 테스트 루프를 실행하지 않습니다. |
| Gensim | 미지 토큰만 포함된 문서, 빈 배치 처리, 각 비교에서 서로 독립적으로 초기화된 임베딩. |

실행기는 발생한 일을 기록하지만, 이러한
과학적 검사나 지원되지 않는 패키지 조합의 안전성을 자동으로 인증하지 않습니다.

## 하니스 테스트

실행기 테스트는 임시 Git 저장소에서 아주 작은 노트북을 생성해 실행합니다.
추가 레슨 로직 테스트는 PyTorch
소개 및 유전 알고리즘 노트북에서 실제 정의를 불러오며, 필요한 경우
경량 텐서 대역을 사용합니다. 이 테스트에는 하니스 종속 항목은 필요하지만 ML 패키지,
데이터 세트 또는 모델 다운로드는 필요하지 않습니다.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

테스트에서는 소스 보존, 인터프리터/작업 디렉터리 선택,
새 커널, 셀 실패 및 시간 초과 표시, 노트북 누락, 명시적 스모크 테스트 보고,
종속 항목 충돌 및 제외된 경로를 확인합니다.
레슨 검사는 매개변수/기울기 업데이트, N-queens 백트래킹 및
PyTorch 분할 모델의 출력을 확인합니다. 마지막 검사는
노트북 소스를 읽고 모델이 원시 점수를 반환하는지 확인합니다. 손실 함수와 마스크 임계값이
이를 기대하기 때문입니다. 이 검사는 실제 PyTorch 실행이나
학습 수렴을 입증하지 않습니다.

NLP 도우미 및 NER 회귀 테스트에는 레슨 종속 항목의 NumPy도 필요하지만,
PyTorch, TensorFlow, 데이터 세트 또는 모델 다운로드는 필요하지 않습니다:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

이 테스트는 실제 도우미 함수와 노트북의 준비 및/평가
셀을 불러옵니다. 경량 프레임워크 대역은 샘플 가중 손실, 미지 토큰, 보류된
문장 분할 및 패딩 마스크를 확인합니다. 전체 프레임워크 실행은
별도의 검증 단계로 남습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->