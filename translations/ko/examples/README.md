# 초보자 친화적인 AI 예제

환영합니다! 이 디렉터리에는 AI와 머신러닝을 시작하는 데 도움이 되는 간단한 독립형 예제가 들어 있습니다. 각 예제는 자세한 주석과 단계별 설명을 제공하여 초보자도 쉽게 따라 할 수 있도록 설계되었습니다.

## 📚 예제 개요

| 예제 | 설명 | 난이도 | 사전 요구 사항 |
|---------|-------------|------------|---------------|
| [안녕 AI 세계](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | 첫 번째 AI 프로그램 - 간단한 패턴 인식 | ⭐ 초급 | Python 기초 |
| [간단한 신경망](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | 신경망을 처음부터 만들기 | ⭐⭐ 초급+ | Python, 기초 수학 |
| [이미지 분류기](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | 사전 학습된 모델로 이미지 분류하기 | ⭐⭐ 초급+ | Python, numpy |
| [텍스트 감성 분석](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | 텍스트 감성 분석 (긍정/부정) | ⭐⭐ 초급+ | Python |

## 🚀 시작하기

### 사전 요구 사항

Python이 설치되어 있는지 확인하세요 (3.8 이상 권장). 필수 패키지를 설치하세요:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

또는 기본 커리큘럼의 conda 환경을 사용하세요:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### 예제 실행하기

**Python 스크립트의 경우 (.py 파일):**
```bash
python 01-hello-ai-world.py
```

**Jupyter 노트북의 경우 (.ipynb 파일):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 학습 경로

예제를 순서대로 진행하는 것을 권장합니다:

1. **"안녕 AI 세계"** - 패턴 인식의 기초 배우기
2. **간단한 신경망 만들기** - 신경망의 작동 방식 이해하기
3. **이미지 분류기 사용해 보기** - 실제 이미지로 AI가 작동하는 모습 살펴보기
4. **텍스트 감성 분석하기** - 자연어 처리 살펴보기

## 💡 초보자를 위한 팁

- **코드 주석을 주의 깊게 읽으세요** - 각 줄의 기능을 설명합니다
- **실험해 보세요!** - 값을 바꿔 보고 어떤 일이 일어나는지 확인하세요
- **모든 것을 이해하지 못해도 걱정하지 마세요** - 배우는 데는 시간이 걸립니다
- <strong>질문하세요</strong> - 다음을 이용하세요 [토론 게시판](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 다음 단계

이 예제들을 마친 후 전체 커리큘럼을 살펴보세요:
- [AI 소개](../lessons/1-Intro/README.md)
- [신경망](../lessons/3-NeuralNetworks/README.md)
- [컴퓨터 비전](../lessons/4-ComputerVision/README.md)
- [자연어 처리](../lessons/5-NLP/README.md)

## 🤝 기여하기

이 예제들이 도움이 되었나요? 예제를 개선하는 데 함께해 주세요:
- 문제를 신고하거나 개선 사항 제안하기
- 초보자를 위한 예제 추가하기
- 문서와 주석 개선하기

---

*기억하세요. 모든 전문가도 한때는 초보자였습니다. 즐겁게 배우세요! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->