# AGENTS.md

## 프로젝트 개요

AI for Beginners는 인공지능의 기초를 다루는 12주, 24강으로 구성된 종합 교육 과정입니다. 이 교육용 저장소에는 Jupyter Notebook을 활용한 실습 강의, 퀴즈, 실습 랩이 포함되어 있습니다. 교육 과정에서 다루는 주제는 다음과 같습니다.

- 지식 표현 및 전문가 시스템을 활용한 기호 AI
- TensorFlow와 PyTorch를 활용한 신경망 및 딥러닝
- 컴퓨터 비전 기법 및 아키텍처
- 자연어 처리 (NLP) 트랜스포머와 BERT 포함
- 전문 주제: 유전 알고리즘, 강화 학습, 다중 에이전트 시스템
- AI 윤리 및 책임 있는 AI 원칙

**주요 기술:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (퀴즈 앱용)

**아키텍처:** 주제별로 구성된 Jupyter Notebook을 포함한 교육 콘텐츠 저장소이며, Vue.js 기반 퀴즈 애플리케이션과 다양한 언어 지원을 제공합니다.

## 설정 명령

### 기본 개발 환경 (Python/Jupyter)

이 교육 과정은 Python과 Jupyter Notebook에서 실행되도록 설계되었습니다. 권장 방법은 miniconda를 사용하는 것입니다:

```bash
# Clone the repository
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners

# Create and activate conda environment
conda env create --name ai4beg --file environment.yml
conda activate ai4beg

# Start Jupyter Notebook
jupyter notebook
# OR
jupyter lab
```

### 대안: devcontainer 사용

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### 퀴즈 애플리케이션 설정

퀴즈 앱은 다음 위치에 있는 별도의 Vue.js 애플리케이션입니다 `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## 개발 워크플로

### Jupyter Notebook 작업

1. **로컬 개발:**
   - conda 환경 활성화: `conda activate ai4beg`
   - Jupyter 시작: `jupyter notebook` 또는 `jupyter lab`
   - 강의 폴더로 이동하여 다음 파일을 엽니다 `.ipynb` 파일
   - 강의를 따라가며 셀을 대화형으로 실행합니다

2. **Python 확장을 사용하는 VS Code:**
   - VS Code에서 저장소 열기
   - Python 확장 설치
   - VS Code가 conda 환경을 자동으로 감지하고 사용합니다
   - 열기 `.ipynb` 파일을 VS Code에서 바로 엽니다

3. **클라우드 개발:**
   - **GitHub Codespaces:** "Code" → "Codespaces" → "Create codespace on main"을 클릭합니다
   - **Binder:** README의 Binder 배지를 사용해 브라우저에서 실행합니다
   - 참고: Binder는 리소스가 제한적이며 일부 웹 접근에 제한이 있습니다

### 고급 강의를 위한 GPU 지원

후반부 강의는 GPU 가속을 활용하면 큰 도움이 됩니다:

- **Azure Data Science VM:** GPU를 지원하는 NC 시리즈 VM 사용
- **Azure Machine Learning:** GPU 컴퓨팅을 사용하는 노트북 기능 활용
- **Google Colab:** 노트북을 개별적으로 업로드 (무료 GPU를 지원합니다)

### 퀴즈 앱 개발

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## 테스트 지침

이 저장소는 소프트웨어 테스트보다 학습 콘텐츠에 초점을 둔 교육용 저장소입니다. 일반적인 테스트 모음은 없습니다.

### 검증 방법:

1. **Jupyter Notebook:** 코드 예제가 제대로 작동하는지 확인하기 위해 셀을 순서대로 실행합니다
2. **퀴즈 앱 테스트:** 개발 서버를 통한 수동 테스트
3. **번역 검증:** 다음 폴더의 번역 콘텐츠 확인 `translations/` 폴더
4. **퀴즈 앱 린트:** `npm run lint` 에서 `etc/quiz-app/`

### 코드 예제 실행:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## 코드 스타일

### Python 코드 스타일

- 교육용 코드에 표준 Python 규칙을 적용합니다
- 최적화보다 학습을 우선시하는 명확하고 읽기 쉬운 코드
- 핵심 개념을 설명하는 주석
- Jupyter Notebook에 적합하도록 가능한 경우 셀을 독립적으로 구성합니다
- 강의 콘텐츠에는 엄격한 린트 요구 사항이 없습니다

### JavaScript/Vue.js (퀴즈 앱)

- ESLint 설정 위치: `etc/quiz-app/eslint.config.js`
- 실행 `npm run lint` 문제를 확인하려면, 또는 `npm run lint -- --fix` 수정 사항을 적용하려면
- Vite 및 Node.js 24 LTS를 사용하는 Vue 3 Options API 규칙
- 컴포넌트 기반 아키텍처

### 파일 구성

```
lessons/
  ├── 0-course-setup/          # Setup instructions
  ├── 1-Intro/                 # Introduction to AI
  ├── 2-Symbolic/              # Symbolic AI
  ├── 3-NeuralNetworks/        # Neural Networks basics
  ├── 4-ComputerVision/        # Computer Vision
  ├── 5-NLP/                   # Natural Language Processing
  ├── 6-Other/                 # Other AI techniques
  ├── 7-Ethics/                # AI Ethics
  └── X-Extras/                # Additional content

etc/
  ├── quiz-app/                # Vue.js quiz application
  └── quiz-src/                # Quiz source files

translations/                  # Multi-language translations
```

## 빌드 및 배포

### Jupyter 콘텐츠

빌드 과정이 필요하지 않습니다. Jupyter Notebook을 직접 실행하면 됩니다.

### 퀴즈 애플리케이션

```bash
cd etc/quiz-app

# Development
npm run serve

# Production build
npm run build  # Outputs to etc/quiz-app/dist/

# Deploy to Azure Static Web Apps
# Azure automatically creates GitHub Actions workflow
# See etc/quiz-app/README.md for detailed deployment instructions
```

### 문서 사이트

이 저장소는 문서화에 Docsify를 사용합니다:
- `index.html` 진입점으로 사용됩니다
- 빌드가 필요하지 않습니다. GitHub Pages에서 바로 제공합니다
- 다음에서 이용할 수 있습니다: https://microsoft.github.io/AI-For-Beginners/

## 기여 지침

### 풀 리퀘스트 절차

1. **제목 형식:** 변경 사항을 설명하는 명확하고 구체적인 제목
2. **CLA 요구 사항:** Microsoft CLA에 서명해야 합니다 (자동화된 검사)
3. **콘텐츠 지침:**
   - 교육적 초점과 초보자 친화적인 접근 방식을 유지합니다
   - 노트북의 모든 코드 예제를 테스트합니다
   - 노트북이 처음부터 끝까지 실행되는지 확인합니다
   - 영어 콘텐츠를 수정하면 번역도 업데이트합니다
4. **퀴즈 앱 변경 사항:** 실행 `npm run lint` 커밋하기 전에

### 번역 기여

- co-op-translator를 사용해 GitHub Actions에서 번역을 자동화합니다
- 수동 번역은 다음 위치에 추가합니다 `translations/<language-code>/`
- 퀴즈 번역은 다음 위치에 추가합니다 `etc/quiz-app/src/assets/translations/`
- 지원 언어: 40개 이상 (전체 목록은 README를 참조하세요)

### 주요 기여 분야

현재 필요한 사항은 다음을 참조하세요 `etc/CONTRIBUTING.md` 에서 확인할 수 있습니다:
- 심층 강화 학습 섹션
- 객체 감지 개선
- 개체명 인식 예제
- 사용자 지정 임베딩 학습 샘플

## 환경 구성

### 필수 종속 항목

```bash
# Core Python packages (from requirements.txt)
tensorflow==2.17.0
torch (via conda)
torchvision (via conda)
keras==3.5.0
opencv (via conda)
scikit-learn
numpy==1.26
pandas==2.2.2
matplotlib==3.9
jupyter
```

### 환경 변수

기본 사용에는 특별한 환경 변수가 필요하지 않습니다.

Azure 배포의 경우 (퀴즈 앱):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure에서 자동 설정됩니다)

## 디버깅 및 문제 해결

### 일반적인 문제

**문제:** Conda 환경 생성 실패
- **해결 방법:** 먼저 conda를 업데이트합니다: `conda update conda -y`
- 디스크 공간이 충분한지 확인합니다 (50GB 권장)

**문제:** Jupyter 커널을 찾을 수 없음
- **해결 방법:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**문제:** 노트북에서 GPU를 감지하지 못함
- **해결 방법:** 
  - CUDA 설치 확인: `nvidia-smi`
  - PyTorch GPU 확인: `python -c "import torch; print(torch.cuda.is_available())"`
  - TensorFlow GPU 확인: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**문제:** 퀴즈 앱이 시작되지 않음
- **해결 방법:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**문제:** Binder 시간 초과 또는 다운로드 차단
- **해결 방법:** 더 나은 리소스 접근을 위해 GitHub Codespaces 또는 로컬 설정을 사용합니다

### 메모리 문제

일부 강의는 상당한 RAM을 필요로 합니다 (8GB 이상 권장):
- 리소스를 많이 사용하는 강의에는 클라우드 VM을 사용합니다
- 모델 학습 중에는 다른 애플리케이션을 닫습니다
- 메모리가 부족하면 노트북에서 배치 크기를 줄입니다

## 추가 참고 사항

### 강의 담당자를 위한 정보

- 다음을 참조하세요 `lessons/0-course-setup/for-teachers.md` 강의 운영 지침
- 각 강의는 독립적으로 구성되어 있어 순서대로 또는 개별적으로 진행할 수 있습니다
- 예상 소요 기간: 주당 2강씩 12주

### 클라우드 리소스

- **Azure for Students:** 학생에게 무료 크레딧 제공
- **Microsoft Learn:** 강의 전반에 걸쳐 보충 학습 경로를 연결해 두었습니다
- **Binder:** 무료이지만 리소스가 제한적이며 일부 네트워크 제한이 있습니다

### 코드 실행 옵션

1. **로컬 (권장):** 완전한 제어, 최상의 성능, GPU 지원
2. **GitHub Codespaces:** 클라우드 기반 VS Code로 빠른 접근에 적합
3. **Binder:** 브라우저 기반 Jupyter로 무료이지만 제한이 있습니다
4. **Azure ML Notebooks:** GPU를 지원하는 엔터프라이즈 옵션
5. **Google Colab:** 노트북을 개별적으로 업로드하며 무료 GPU 등급을 사용할 수 있습니다

### 노트북 사용

- 노트북은 학습을 위해 셀 단위로 실행하도록 설계되었습니다
- 많은 노트북은 처음 실행할 때 데이터세트를 다운로드합니다 (시간이 걸릴 수 있습니다)
- 일부 모델은 합리적인 학습 시간을 위해 GPU가 필요합니다
- 컴퓨팅 요구 사항을 줄이기 위해 가능한 경우 사전 학습된 모델을 사용합니다

### 성능 고려 사항

- 후반부 컴퓨터 비전 강의 (CNN, GAN) 는 GPU를 활용하면 효과적입니다
- NLP 트랜스포머 강의에는 상당한 RAM이 필요할 수 있습니다
- 처음부터 학습하는 것은 교육적이지만 시간이 많이 걸립니다
- 전이 학습 예제는 학습 시간을 최소화합니다

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->