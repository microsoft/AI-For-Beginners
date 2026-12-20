# AI-For-Beginners 문제 해결 가이드

이 가이드는 [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) 저장소를 사용하거나 기여할 때 발생하는 일반적인 문제를 해결하는 데 도움이 됩니다. 각 문제에는 배경, 증상, 설명 및 단계별 해결 방법이 포함되어 있습니다.

---

## 목차

- [일반적인 문제](#general-issues)
- [설치 문제](#installation-issues)
- [구성 문제](#configuration-issues)
- [노트북 실행](#running-notebooks)
- [성능 문제](#performance-problems)
- [교재 웹사이트 문제](#textbook-website-problems)
- [기여 관련 문제](#contributing-issues)
- [자주 묻는 질문](#faq)
- [도움 받기](#getting-help)

---

## 일반적인 문제

### 1. 저장소가 제대로 복제되지 않음

**배경:** 복제하면 저장소를 내 컴퓨터에 복사할 수 있습니다.

**증상:**
- 오류: `fatal: repository not found`
- 오류: `Permission denied (publickey)`

**가능한 원인:**
- 저장소 URL이 잘못됨
- 권한 부족
- SSH 키가 구성되지 않음

**해결 방법:**
1. **저장소 URL 확인.**  
   HTTPS URL 사용:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **SSH가 실패하면 HTTPS로 전환.**  
   다음 메시지가 표시되면 `Permission denied (publickey)`, 위의 HTTPS 링크를 SSH 대신 사용하세요.
3. **SSH 키 구성 (선택 사항).**  
   SSH를 사용하려면 다음을 참조하세요: [GitHub의 SSH 가이드](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## 설치 문제

### 2. Python 환경 문제

**배경:** 이 저장소는 Python과 여러 라이브러리를 사용합니다.

**증상:**
- 오류: `ModuleNotFoundError: No module named '<package>'`
- 스크립트나 노트북을 실행할 때 가져오기 오류 발생

**가능한 원인:**
- 종속 항목이 설치되지 않음
- Python 버전이 잘못됨

**해결 방법:**
1. **가상 환경 설정.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **종속 항목 설치.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Python 버전 확인.**  
   Python 3.11 또는 3.12를 사용하세요. Keras 3.15와 Transformers 5.27에는 Python 3.11 이상이 필요합니다. 최신 TensorFlow 버전에서 지원하더라도, 강의에서 고정한 NumPy 1.26, SciPy 1.13 및 pandas 2.2.2는 Python 3.13 이상용 사전 빌드 패키지를 제공하지 않습니다.
   ```bash
   python --version
   ```

### 3. Jupyter가 설치되지 않음

**배경:** 노트북은 핵심 학습 자료입니다.

**증상:**
- 오류: `jupyter: command not found`
- 노트북이 실행되지 않음

**가능한 원인:**
- Jupyter가 설치되지 않음

**해결 방법:**
1. **Jupyter Notebook 설치.**  
   ```bash
   pip install notebook
   ```
   또는 Anaconda를 사용하는 경우:
   ```bash
   conda install notebook
   ```
2. **Jupyter Notebook 시작.**  
   ```bash
   jupyter notebook
   ```

### 4. 종속 항목 버전 충돌

**배경:** 패키지 버전이 서로 맞지 않으면 프로젝트가 작동하지 않을 수 있습니다.

**증상:**
- 호환되지 않는 버전에 관한 오류 또는 경고

**가능한 원인:**
- 오래되었거나 충돌하는 Python 패키지

**해결 방법:**
1. **깨끗한 환경에 설치.**  
   이전 venv 삭제/conda 환경을 삭제하고 새 환경을 만드세요.
2. **정확한 버전 사용.**  
   항상 다음을 실행하세요:
   ```bash
   pip install -r requirements.txt
   ```
   실패하면 README에 설명된 대로 누락된 패키지를 수동으로 설치하세요.
3. **`No module named 'importlib_resources'` 노트북에서 호출할 때 `tfds.load`.**
   `tensorflow-datasets` 이 패키지를 가져오지만 Python 3.9 미만에서만 사용하도록 선언합니다. 업데이트된 강의 및 NLP TensorFlow 요구 사항에는 모두 이 패키지가 명시되어 있습니다. 요구 사항을 다시 설치하거나 다음을 실행하세요:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` 가져올 때 `tensorflow_datasets`.**
   이전 강의 환경에서는 TensorFlow 2.17을 사용했으며, 이 버전은 protobuf를 5 미만으로 유지하여 최신 TensorFlow Datasets 메타데이터와 충돌했습니다. protobuf만 따로 업그레이드하지 말고, 업데이트된 `requirements.txt`를 사용해 새 환경을 만드세요. TensorFlow는 이제 Binder의 `tensorflow-text==2.21.1`와 일치하도록 2.21을 유지합니다. 별도의 NLP 요구 사항에서도 `tf-keras` 를 2.21로 유지합니다. 이 중 하나만 2.22로 업데이트하지 마세요.
5. **`ValueError: NoneType copy mode not allowed` Keras 모델을 저장할 때.**
   Keras 3.16은 가중치를 저장할 때 `copy=None` 를 NumPy에 전달하지만, 강의에서 고정한 NumPy 1.26은 해당 인수 값을 지원하지 않습니다. 요구 사항에서 Keras 3.15로 고정하여 NumPy 1.26에서 모델을 저장하고 다시 불러올 수 있습니다. 기존 강의 환경에서 NumPy를 변경하지 말고 업데이트된 요구 사항을 다시 설치하세요.

---

## 구성 문제

### 5. 환경 변수가 설정되지 않음

**배경:** 일부 모듈에는 키, 토큰 또는 구성 설정이 필요할 수 있습니다.

**증상:**
- 오류: `KeyError` 또는 구성이 누락되었다는 경고

**가능한 원인:**
- 필수 환경 변수가 설정되지 않음

**해결 방법:**
1. **다음 파일이 있는지 확인하세요: `.env.example` 또는 유사한 파일.**
2. **파일을 만들고 `.env` 필요한 값을 입력하세요.**
3. **환경 변수를 설정한 후 터미널이나 IDE를 다시 불러오세요.**

---

## 노트북 실행

### 6. 노트북이 열리지 않거나 실행되지 않음

**배경:** Jupyter 노트북을 사용하려면 적절한 설정이 필요합니다.

**증상:**
- 노트북이 실행되지 않음
- 브라우저가 자동으로 열리지 않음

**가능한 원인:**
- Jupyter가 설치되지 않음
- 브라우저 구성 문제

**해결 방법:**
1. **Jupyter 설치 (위의 설치 문제 참조).**
2. **노트북을 수동으로 열기.**
   - 터미널에 표시된 URL을 복사하세요 (예: `http://localhost:8888/?token=...`) 브라우저에 붙여넣으세요.

### 7. 커널이 충돌하거나 멈춤

**배경:** 리소스 한도나 코드 오류로 노트북 커널이 충돌할 수 있습니다.

**증상:**
- 커널이 종료되거나 반복해서 다시 시작됨
- 메모리 부족 오류

**가능한 원인:**
- 대용량 데이터 세트
- 호환되지 않는 코드 또는 패키지

**해결 방법:**
1. **커널 다시 시작.**  
   Jupyter에서 "커널 다시 시작" 버튼을 사용하세요.
2. **메모리 사용량 확인.**  
   사용하지 않는 애플리케이션을 닫으세요.
3. **클라우드 플랫폼에서 노트북 실행.**  
   다음을 사용하세요: [Google Colab](https://colab.research.google.com/) 또는 [Azure Machine Learning의 노트북](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## 성능 문제

### 8. 노트북 실행 속도가 느림

**배경:** 일부 AI 작업에는 상당한 메모리와 CPU가 필요합니다.

**증상:**
- 실행 속도가 느림
- 노트북 팬이 크게 돌아감

**가능한 원인:**
- 대용량 데이터 세트 또는 모델
- 제한된 시스템 리소스

**해결 방법:**
1. **클라우드 플랫폼 사용.**
   - 노트북을 Colab에 업로드하거나 Azure Machine Learning 노트북에서 실행하세요.
2. **데이터 세트 크기 줄이기.**
   - 연습에는 샘플 데이터를 사용하세요.
3. **불필요한 프로그램 닫기.**
   - 시스템 RAM을 확보하세요.

### 9. TensorFlow 노트북이 합성곱 연산에서 멈춘 것처럼 보임

**배경:** TensorFlow는 CPU에서 일부 연산 속도를 높이기 위해 Intel의 oneDNN 라이브러리를 사용할 수 있습니다. 이 기능은 기본적으로 켜져 있으며, TensorFlow는 다음으로 시작하는 한 줄을 출력합니다: `oneDNN custom operations are on` 시작할 때.

**증상:**
- 예를 들어 전이 학습 단원의 `AdversarialCat_TF` 노트북에서 CPU로 합성곱 신경망을 실행하는 셀, 이를테면 VGG16의 첫 번째 예측이 CPU 코어 하나 또는 두 개를 사용하며 몇 분 동안 실행됨
- 같은 셀이 다른 컴퓨터에서는 몇 초 만에 완료됨

**가능한 원인:**
- 이 현상을 측정한 Windows 컴퓨터 한 대에서는 TensorFlow 2.22.0의 기본 설정으로 VGG16의 첫 예측에 281초가 걸렸으며, oneDNN을 끄면 0.5초가 걸렸습니다. 어떤 프로세서와 TensorFlow 버전이 영향을 받는지 알 수 없으므로, 규칙이 아니라 시도해 볼 방법으로 생각하세요.
- 첫 가져오기가 느리거나 모델을 아직 다운로드 중인 경우입니다. 이는 다른 문제이므로 먼저 다운로드가 완료될 때까지 기다리세요.

**해결 방법:**
1. **노트북을 중지하고 커널을 다시 시작.**
2. **TensorFlow를 가져오기 전에 oneDNN 끄기.** 첫 번째 셀에서 첫 번째 `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   TensorFlow를 이 커널에서 이미 가져왔다면, 설정은 한 번만 읽히므로 먼저 커널을 다시 시작하세요.
3. **노트북이 정상 속도로 실행된다면 그대로 두기.** 두 설정은 계산을 서로 다른 순서로 실행하므로 표시되는 숫자가 약간 달라질 수 있습니다.

---

## 교재 웹사이트 문제

### 10. 챕터가 로드되지 않음

**배경:** 온라인 교재에는 강의와 챕터가 표시됩니다.

**증상:**
- 챕터 (예: Transformers/BERT) 가 누락되었거나 열리지 않음

**알려진 문제:**  
- [문제 #303](https://github.com/microsoft/AI-For-Beginners/issues/303): “18 Transformers. BERT. can't be opened on the textbook website.” 파일 이름 오류로 인해 발생 (`READMEtransformers.md` 대신 `README.md`).

**해결 방법:**
1. **파일 이름 변경 오류 확인.**  
   기여자라면 챕터 파일 이름이 다음과 같은지 확인하세요: `README.md`.
2. **누락된 파일 신고.**  
   챕터 이름과 오류 세부 정보를 포함해 GitHub 이슈를 여세요.

---

## 기여 관련 문제

### 11. PR이 승인되지 않거나 빌드에 실패함

**배경:** 기여는 테스트를 통과하고 지침을 따라야 합니다.

**증상:**
- Pull request가 거부됨
- CI/CD 파이프라인 오류

**가능한 원인:**
- 테스트 실패
- 코딩 표준을 따르지 않음

**해결 방법:**
1. **기여 지침 읽기.**
   - 저장소의 다음 파일을 따르세요: [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **푸시하기 전에 로컬에서 테스트 실행.**
3. **린트 규칙이나 형식 요구 사항 확인.**

---

## 자주 묻는 질문

### 특정 모듈에 대한 도움은 어디에서 받을 수 있나요?
- 각 모듈에는 대개 자체 README가 있습니다. 설정과 사용 팁은 먼저 해당 파일을 확인하세요.

### 버그를 신고하거나 기능을 요청하려면 어떻게 하나요?
- [GitHub 이슈 열기](https://github.com/microsoft/AI-For-Beginners/issues/new) 명확한 설명과 재현 단계를 포함하세요.

### 목록에 없는 문제도 도움을 요청할 수 있나요?
- 네! 먼저 기존 이슈를 검색하고, 문제가 없다면 새 이슈를 만드세요.

---

## 도움 받기

- **이슈 확인:** [GitHub 이슈](https://github.com/microsoft/AI-For-Beginners/issues)
- **질문하기:** GitHub Discussions를 이용하거나 이슈를 여세요.
- **커뮤니티:** 채팅 관련 저장소 링크를 확인하세요/포럼 옵션.

---

_마지막 업데이트: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->