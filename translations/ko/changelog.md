# 변경 기록

이 파일에는 영어 강좌 콘텐츠의 주목할 만한 변경 사항을 최신순으로 기록합니다. 번역은 자동으로 다음에서 수행되므로 [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator), 여기에 나열하지 않습니다. 학습자가 알아차릴 만한 변경 사항이라면 가장 최근 날짜 아래에 한 줄을 추가하세요. [AGENTS.md](./AGENTS.md) 에 변경 규칙이 설명되어 있습니다.

## 2026년 12월 12일

- **PyTorch Lightning 소개.** 다음 [프레임워크 강의](./lessons/3-NeuralNetworks/05-Frameworks/README.md) 에는 이제 수동 PyTorch 학습 루프와 Lightning을 비교하는 실습용 MNIST 노트북이 연결되어 있습니다. 여기에는 검증 곡선, 테스트 및 체크포인트 복원이 포함됩니다. @pravin-python의 기여를 바탕으로 했습니다.
- **Deep Q-Network.** [강의 22](./lessons/6-Other/22-DeepRL/README.md) 에는 @pravin-python의 기여를 바탕으로 한 PyTorch CartPole DQN 노트북이 추가되었습니다. Gymnasium, 리플레이 메모리 및 타깃 네트워크를 사용하고, 종료와 시간 제한을 구분하며, 시드가 지정된 학습 및 홀드아웃 평가 결과를 보고합니다.

콘텐츠를 새롭게 정비했습니다. 노트북을 최신 라이브러리와 모델로 업데이트하고, 설명을 바로잡고, 링크를 수정하고, 노트북이 실제로 실행되었는지 보여주는 도구를 추가했습니다.

### 모델 및 AI 서비스

- **DALL·E 서비스 종료.** [멀티모달 네트워크](./lessons/X-Extras/X1-MultiModal/README.md) 에서는 이제 DALL·E를 과거의 기술로 소개하고, 이를 대체한 이미지 모델을 설명합니다. Pixray VQGAN+CLIP 라이브러리는 역사적 사례로 표시했습니다.
- **새로운 선택형 실습.** [MAI 이미지 모델로 이미지 생성 및 편집](./lessons/4-ComputerVision/X1-MAIVision/README.md) 은 유료 호스팅 실습입니다. 2026-12-11에 모델 하나로 실시간 테스트를 거쳤으며 (생성 및 편집)을 수행합니다. 클라이언트는 리디렉션을 따르지 않습니다. 실시간 실행에서 서비스가 클라이언트에 다음 헤더를 사용해 대기하도록 요청하는 것을 확인했습니다. `retry-after-ms` 헤더를 (HTTP 429) 받는 경우 이미지 사용량을 더 이상 소진하지 않습니다. 실습의 상태 메모에는 실시간으로 실행한 항목과 실행하지 않은 항목이 나열되어 있습니다. [컴퓨터 비전 개요](./lessons/4-ComputerVision/README.md), [GAN 강의](./lessons/4-ComputerVision/10-GANs/README.md) 및 멀티모달 강의에서도 이 실습으로 연결됩니다.
- **선택형 Foundry 실습 두 가지.** [Foundry Local](./lessons/X-Extras/X2-FoundryLocal/README.md) 을 사용하면 계정이나 키 없이 자신의 컴퓨터에서 소형 언어 모델을 실행할 수 있으며, 동의하기 전까지는 아무것도 다운로드하지 않습니다. 20개의 레이블이 지정된 질문으로 모델을 평가하고 읽기 전용 조회 도구를 호출하게 할 수 있습니다. [클라우드의 Microsoft Foundry](./lessons/X-Extras/X3-Foundry/README.md) 를 사용하려면 Azure 구독이 필요하며 비용이 발생할 수 있습니다. 키 대신 Microsoft Entra ID로 로그인하고, 호스팅된 배포를 호출하며, 임시 프롬프트 에이전트를 만듭니다. 클라우드 실습은 2026-12-11에 모델 하나로 한 차례 실시간 테스트를 거쳤습니다. README에는 실행 여부가 항목별로 기록되어 있으며, 해당 모델이 강좌의 6개월 수명 주기 검사를 통과하지 못했으므로 실습에서는 배포할 모델을 지정하지 않는다고 설명합니다.
- **선택형 임베딩 실습.** [로컬 모델로 임베딩 비교](./lessons/X-Extras/X4-Embeddings/README.md) 를 사용하면 계정이나 키 없이 자신의 컴퓨터에서 Foundry Local로 소형 임베딩 모델을 실행할 수 있으며, 동의하기 전까지는 아무것도 다운로드하지 않습니다. 임의로 만든 강좌 질문 20개와 문장 쌍 8개를 사용해 모델을 단순한 단어 가방 방식과 비교합니다. Windows 11 노트북 한 대에서 네 차례 실행한 결과, 단어 가방 방식은 최근접 이웃의 레이블이 질문 20개 중 7개에서 정답이었고, 임베딩 모델은 20개 중 15개에서 정답이었습니다. README에서는 이것이 벤치마크가 아니라 소규모 실험 한 번인 이유를 설명합니다. [강의 14](./lessons/5-NLP/14-Embeddings/README.md) 및 [Foundry Local 실습](./lessons/X-Extras/X2-FoundryLocal/README.md) 에서 이를 소개합니다. 실제 모델은 Windows에서 CPU로만 실행했습니다. macOS, Linux, GPU 및 NPU에서는 실행하지 않았습니다.
- **호스팅된 Foundry 실습의 에이전트 스킬.** 다음 [Microsoft Foundry 실습](./lessons/X-Extras/X3-Foundry/README.md) 에는 선택 사항인 파트 5가 추가되었습니다. 작은 텍스트 전용 에이전트 스킬이 있을 때와 없을 때 동일한 질문을 하고, 모델이 스킬을 불러오는지 보여주며, 스킬 사용에 따른 추가 요청 및 토큰 수를 집계합니다. 오프라인 검토기는 `skill_review.py`, 요청을 보내기 전에 스킬 폴더를 확인합니다. Agent Framework는 학습자 자신의 디스크에서 스킬을 읽으므로 Foundry 프로젝트에는 아무것도 저장되지 않습니다. Foundry 자체의 서비스 측 스킬은 미리 보기 기능이므로 실습에서는 사용하지 않습니다. 새 파트는 다음 조건으로 한 차례 실시간 실행했습니다. `--limit 5` (스킬이 있든 없든 5개 중 4개를 맞혔고, 모델은 5개 질문 중 3개에서 스킬을 불러왔습니다); 20개 질문 전체를 실행하지는 않았습니다. 정리 단계는 이제 9단계입니다.
- **언어 모델.** [강의 20](./lessons/5-NLP/20-LangModels/README.md) 에서는 검증되지 않은 GPT 관련 주장을 대체하고, Write With Transformer 링크를 구형 GPT-2 데모로 표시합니다. [NLP 개요](./lessons/5-NLP/README.md) 에서는 더 이상 GPT-3를 예시로 제시하지 않습니다.
- **언어 모델 샘플.** [GPT 노트북](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb) 은 소수 예시 프롬프트를 따르지 못하는 2018년 모델 GPT-1을 오픈 모델 SmolLM2-360M으로 대체합니다. bfloat16 체크포인트는 CPU에서 매우 느리므로 모델을 float32로 불러옵니다. 어떤 호출이 샘플링을 수행하고 어떤 호출이 그리디 방식을 사용하는지 명시하며, 저장된 출력은 노트북에 명시된 짧은 생성 길이로 전체 실행한 결과입니다.
- **Transformers 강의.** [강의 18](./lessons/5-NLP/18-Transformers/README.md) 에서는 OpenGPT3라는 표현을 없애고 표준 BERT 식별자를 사용합니다.
- **개체명 인식.** 다음 [실습](./lessons/5-NLP/19-NER/lab/README.md) 에서는 BiomedBERT 모델 이름을 사용하며, 샘플 코드도 수정했습니다.
- **역사적 표시.** 다음의 오래된 YOLO 및 RetinaNet Keras 저장소 [객체 탐지](./lessons/4-ComputerVision/11-ObjectDetection/README.md) 는 역사적 자료로 표시했습니다. [심층 강화 학습](./lessons/6-Other/22-DeepRL/README.md) 에서는 AlphaZero 설명을 바로잡고 서비스가 종료된 Project Bonsai 링크를 삭제했습니다. [이미지 분류기 예시](./examples/03-image-classifier.ipynb) 에서는 더 이상 MobileNetV2를 최첨단 모델이라고 부르지 않습니다.
- **모델 수명 주기 검사.** [등/model-preflight](./etc/model-preflight/README.md) 에는 호스팅된 모델이나 Foundry Local 별칭을 강의에서 사용할 수 있는지 날짜가 포함된 근거와 함께 기록하는 검사 두 가지를 추가했습니다.

### 더 이상 실행되지 않던 코드

- **PyTorch NER 기여.** [강의 19](./lessons/5-NLP/19-NER/README.md) 에는 TensorFlow LSTM 예제와 함께 @pravin-python의 트랜스포머 미세 조정 노트북이 추가되었습니다. 강의 종속성을 고정하고, 변경할 수 없는 모델 및 데이터 세트 리비전을 사용하며, 개체 단위 평가를 수행합니다. 노트북과 강의에서는 고립된 `I-` 태그를 일관되게 다음과 같이 디코딩합니다: `seqeval`. 고립 태그와 개체 유형 변경을 다루는 집중 테스트가 포함되어 있습니다. 오픈 웨이트 모델의 수명 주기 날짜는 여전히 명시적으로 검증되지 않았습니다.
- **나만의 임베딩 학습.** [강의 15](./lessons/5-NLP/15-LanguageModeling/README.md#training-word2vec-and-fasttext-with-gensim) 에는 현재 강좌 헬퍼에 맞게 조정한 @pravin-python의 Word2Vec 및 FastText용 Gensim 노트북이 추가되었습니다. 별도의 Python 3.11/3.12 환경이 포함되어 있으며, 비어 있거나 알 수 없는 항목만 포함된 문서에서 관련 없는 단어가 아니라 빈 임베딩 가방이 생성되는지 확인합니다.
- **컴퓨터 비전.** 다음 노트북 [전이 학습](./lessons/4-ComputerVision/08-TransferLearning/README.md), [오토인코더](./lessons/4-ComputerVision/09-Autoencoders/README.md), [스타일 전이](./lessons/4-ComputerVision/10-GANs/README.md) 및 [분할](./lessons/4-ComputerVision/12-Segmentation/README.md) 에서는 최신 TorchVision 및 Keras API를 사용합니다.
- **분할.** 다음의 PyTorch 노트북 [강의 12](./lessons/4-ComputerVision/12-Segmentation/README.md) 에서는 더 이상 모든 픽셀이 전경인 마스크를 생성하지 않습니다.
- **자연어 처리.** 공유 `torchnlp.py` 헬퍼(강의 14, 16, 17 및 18)와 다음 노트북 [임베딩](./lessons/5-NLP/14-Embeddings/README.md), [RNN](./lessons/5-NLP/16-RNN/README.md), [트랜스포머](./lessons/5-NLP/18-Transformers/README.md) 및 [개체명 인식](./lessons/5-NLP/19-NER/README.md) 에서는 BERT 입력, 알 수 없는 토큰 처리 및 NER 평가를 수정했습니다.
- **torchtext를 사용하지 않는 강의 13.** [텍스트 표현](./lessons/5-NLP/13-TextRep/README.md) 에서는 표준 라이브러리 헬퍼를 사용해 AG News를 불러오고 어휘를 구성합니다. `nlpdata.py`torchtext는 더 이상 유지 관리되지 않기 때문입니다. 다운로드 파일은 해시로 확인하고, 다운로드한 데이터는 Git에서 제외하며, 헬퍼에는 오프라인 테스트가 포함되어 있습니다. 이는 프로토타입입니다.
- **Gymnasium.** 강의 22의 CartPole 노트북과 MountainCar 실습 [은](./lessons/6-Other/22-DeepRL/README.md) 기존 `gym` 패키지에서 Gymnasium으로 전환합니다. PyTorch CartPole 노트북은 결과를 재현할 수 있도록 시드를 설정합니다. Q-learning 노트북은 가장 우수한 Q 테이블의 실제 복사본을 보관합니다. `Qbest = Q` 은 동일한 테이블에 두 번째 이름만 붙였기 때문에, 애니메이션에서 최상의 테이블 대신 마지막 테이블을 재생했습니다.
- **개념 그래프.** 다음 [ConceptNet 노트북](./lessons/2-Symbolic/MSConceptGraph.ipynb) 에서는 요청 실패를 숨기지 않고 표시합니다.
- **자연어 처리용 TensorFlow 노트북.** 다음 TensorFlow 노트북 [텍스트 표현](./lessons/5-NLP/13-TextRep/README.md), [언어 모델링](./lessons/5-NLP/15-LanguageModeling/README.md), [RNN](./lessons/5-NLP/16-RNN/README.md) 및 [텍스트 생성](./lessons/5-NLP/17-GenerativeNetworks/README.md) 에서는 Keras 3을 사용합니다. `TextVectorization`임베딩 노트북은 Gensim 4 및 Keras 3으로 전환하고, 개체명 인식 노트북은 데이터 세트를 다시 불러오며, 트랜스포머 노트북에서는 Keras 3에서 실행할 수 없는 BERT 셀을 삭제했습니다.
- **스크래치 노트북 삭제.** `lessons/6-Other/22-DeepRL/tmp.ipynb` 을 삭제했습니다. 연결된 항목이 없었고, 오래된 `gym` 패키지를 가져왔으며, Keras 3에서 허용하지 않는 Keras 옵티마이저 인자 (`lr`) 를 사용했습니다.

### 설명 수정

- [소개](./lessons/1-Intro/README.md): 음성 도우미 예시를 업데이트했습니다.
- [기호주의 AI](./lessons/2-Symbolic/README.md), [나만의 프레임워크](./lessons/3-NeuralNetworks/04-OwnFramework/README.md), [PyTorch 및 Keras](./lessons/3-NeuralNetworks/05-Frameworks/README.md) 및 [AI 윤리](./lessons/7-Ethics/README.md): 설명을 수정했습니다.
- [유전 알고리즘](./lessons/6-Other/21-GeneticAlgorithms/README.md): 최적해를 보장한다는 설명을 삭제했습니다.
- 윤리 강의의 퀴즈 후 질문에서 차별의 단일 원인을 더 이상 지목하지 않습니다. 아래의 두 가지 퀴즈 오타 수정과 함께 영어 퀴즈 원본에서 수정했습니다. `etc/quiz-src/questions-en.txt`퀴즈 앱이 불러오는 영어 퀴즈 데이터는 (의 강의 9, 18 및 24에 있으며 `etc/quiz-app/src/assets/translations/en`영어 원본을 보관하는 폴더이지 번역 폴더가 아닙니다.) 에서 해당 원본으로 다시 생성했으며 `etc/quiz-src/qzmkjson.py`생성기가 25개 파일 모두에 대해 만든 출력은 저장소와 일치합니다. 퀴즈 앱을 빌드하거나 실행하지는 않았습니다.
- [CNN 아키텍처](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md): ResNet 변형 이름과 블록 수를 수정했습니다.
- [전이 학습](./lessons/4-ComputerVision/08-TransferLearning/README.md): 각 모델의 적합한 용도를 솔직하게 설명하고, 반려동물 품종 수를 바로잡았으며, TensorFlow 노트북의 검증 데이터와 테스트 데이터 관련 표현을 수정했습니다.
- [분할](./lessons/4-ComputerVision/12-Segmentation/README.md): PH2 데이터 세트를 명시하고 점수를 설명했습니다.
- 임베딩 노트북: GloVe를 올바르게 설명하고, Word2Vec과 GloVe를 혼동한 부분을 수정했으며, 학습 데이터만으로 측정한 정확도임을 표시했습니다.
- PyTorch 트랜스포머 노트북의 BERT 입력 및 학습 설명을 복원했으며, NER 노트북에 초보자를 위한 홀드아웃 평가 설명을 추가했습니다.
- [오토인코더](./lessons/4-ComputerVision/09-Autoencoders/README.md): PyTorch 노트북의 적대적 오토인코더는 판별자를 학습하지 못했습니다. 순전파에서 마지막 계층을 건너뛰었고 업데이트 단계에서 디코더의 옵티마이저를 사용했기 때문입니다. 이제 정상적으로 학습합니다. 변분 오토인코더는 표준 편차를 사용해 샘플링하고 `exp(0.5 * z_log)` 손실 함수의 가정에 맞게 동작하며, 노이즈 제거기는 배치마다 새로운 노이즈를 생성하고, `vae.png` 그림에는 대체 텍스트가 있습니다.
- [나만의 프레임워크](./lessons/3-NeuralNetworks/04-OwnFramework/README.md): 노트북에서 0-1 손실을 더 이상 거꾸로 설명하지 않습니다. 손실은 오류를 세며, 공식과 코드 및 그래프가 이제 서로 일치합니다.
- PyTorch 임베딩 노트북에서는 실제로 word2vec 벡터를 임베딩 행렬에 복사합니다. (에 할당해도 `.data` 한 행의 값은 바뀌지 않았습니다), 그리고 CBoW 노트북에서는 더 이상 학습 세트와 테스트 세트를 뒤바꾸지 않습니다.
- [스타일 전이](./lessons/4-ComputerVision/10-GANs/README.md): 첫 번째 노트북의 이미지 다운로드가 Windows에서 작동하고 저장소의 이미지를 더 이상 덮어쓰지 않으며, 노트북에서 이미지를 float32로 변환합니다 `preprocess_input`. uint8 값이 순환해 잘못된 값이 되었기 때문입니다. TensorFlow 1 그래프 코드를 사용하던 두 번째 노트북은 Keras 3용으로 다시 작성했습니다.
- 노트북 8개의 오타 15개, 영어 퀴즈 원문의 오타 2개, 퀴즈 앱 README의 퀴즈 개수, README 표와 퀴즈 참고 사항의 사소한 오류 6개를 수정했습니다.

### 접근성

- 다이어그램 [NLP](./lessons/5-NLP/18-Transformers/README.md) 및 [세그멘테이션](./lessons/4-ComputerVision/12-Segmentation/README.md) 강의에 이제 스크린 리더 사용자를 위한 설명이 추가되었습니다.
- 기호 AI 강의의 [기호 AI 강의](./lessons/2-Symbolic/README.md) 노트북 링크에 설명적인 링크 텍스트를 사용합니다.

### 링크

- 다중 에이전트 강의의 [다중 에이전트 강의](./lessons/6-Other/23-MultiagentSystems/README.md). 프레임워크 강의의 Dropout 앵커를 수정했습니다. PH2 논문은 DOI를 통해 링크했습니다. 윤리 퀴즈 링크 끝에 슬래시를 추가했습니다.
- 루트 README, 마인드맵 및 여러 강의 페이지의 다른 끊어진 링크와 위치가 변경된 링크를 수정했습니다.

### 설정 및 환경

- 분리된 15강 Gensim 환경을 Gensim 4.4.0, Matplotlib 3.11.2 및 scikit-learn 1.9.1로 업데이트했습니다. Python 3.11 및 3.12에서 강의의 NumPy 1.26.4를 지원하는 SciPy 1.17.1을 고정했습니다.
- TensorFlow 및 TensorBoard 2.21을 TensorFlow Text 2.21.1 및 TensorFlow Datasets 4.9.10에 맞췄습니다. imageio와 scikit-image를 함께 업데이트하고, 누락된 TensorFlow Datasets 사전 요구 사항을 추가했습니다. NumPy 1.26과 SciPy 1.13은 그대로 유지했습니다. 3.16은 NumPy 1.26에서 가중치를 저장할 때 실패하므로 Keras 3.15를 고정하고, PyArrow 25도 고정했습니다. 현재 setuptools에서 가져오기가 실패하는 사용하지 않는 TensorFlow Hub 의존성을 제거했습니다. 데이터 세트 준비, 학습, 모델 저장 및 로드, TensorBoard 이벤트, 이미지 크기 조정, Parquet 파일을 오프라인으로 확인하는 테스트를 추가했습니다.
- 강의, 개발 컨테이너 및 Binder 요구 사항에서 Gensim을 4.4.0으로, smart-open을 10.0.3으로 함께 업데이트했습니다. 기존 NumPy, SciPy 및 TensorFlow 버전은 유지했습니다. 작은 Word2Vec 모델을 학습하고 압축된 단어 벡터를 읽고 쓰는 오프라인 테스트를 추가했습니다. 사전 학습 임베딩 노트북 전체는 별도의 검증이 여전히 필요합니다.
- 사용되지 않는 레거시 `.devcontainer/Dockerfile`, 아티팩트 해시를 확인하지 않고 패키지를 설치하던 것을 제거했습니다. 활성 개발 컨테이너는 여전히 `.devcontainer/devcontainer.json`에서 선택한 이미지와 conda 환경을 사용하며 설정은 변경되지 않았습니다. MAI 이미지 랩의 오프라인 가짜 서버는 이제 응답 헤더의 제어 문자를 인코딩하며, 리디렉션 헤더 회귀 테스트도 추가했습니다.
- 설정 [설정](./lessons/0-course-setup/setup.md) 및 [실행 방법](./lessons/0-course-setup/how-to-run.md) 안내를 업데이트했습니다. 지원되는 Python 버전도 명시했습니다. Python 3.11 또는 3.12이며, [troubleshoot.md](./troubleshoot.md) 에 설명되어 있습니다.
- `requirements.txt`, `.devcontainer/requirements.txt` 및 `binder/requirements.txt` Gymnasium과 PyTorch Lightning을 추가하고 Binder의 Keras 버전을 수정했습니다.
- 루트 및 개발 컨테이너 요구 사항은 이제 `transformers` 5.26.0 및 `tokenizers` 0.23.3으로 버전을 고정하며, 세 파일 어디에도 더 이상 이전 `gym` 패키지가 없습니다. 어떤 강의도 이 패키지를 가져오지 않기 때문입니다 (강의에서는 Gymnasium을 사용합니다). 이전 루트 파일에는 여전히 `gym`이 포함되어 있었는데, 이 파일을 새 Python 3.12 환경에 설치했습니다 (TensorFlow 2.17.0, Keras 3.16.0): `pip check` 은 오류 없이 설치되었고 TensorFlow 노트북 두 개를 끝까지 실행했으며, 노트북 네 개의 처음 여섯 셀도 실행했습니다. 현재 상태의 최종 파일은 설치하지 않았습니다. 해결기 검사 결과, Python 3.12에서 휠이 없는 것은 pip가 소스에서 빌드하는 `promise`뿐입니다. 다른 TensorFlow 노트북은 이 스택에서 실행하지 않았습니다. 이 함수를 호출하는 NLP 노트북 여섯 개는 `tfds.load` 대신 필요합니다 `lessons/5-NLP/requirements-tf.txt` 고정된 TensorFlow 2.17에서는 pip가 `protobuf` 4.25.9와 `tensorflow-metadata` 1.21.0을 선택하며, 이 두 버전을 사용하면 `import tensorflow_datasets` 실패합니다 (TensorFlow를 설치하지 않은 상태에서도 이를 재현했습니다. [troubleshoot.md](./troubleshoot.md) 에 오류 메시지가 있습니다).
- 거의 내용이 없는 플레이스홀더 패키지 `huggingface==0.0.1` 는 루트, 개발 컨테이너, Binder 및 TensorFlow NLP 요구 사항 파일에서 더 이상 버전을 고정하지 않습니다. 이 패키지는 의존성을 선언하지 않으며 어떤 강의도 가져오지 않습니다. 강의에서는 `transformers` 및 `tokenizers`.
- README에는 로컬 모델 경로와 호스팅 모델 경로 중 하나를 선택하는 방법이 설명되어 있으며, 실행 방법 안내는 선택적 언어 모델 추가 기능을 가리킵니다.
- 환경 파일 (`environment.yml` 루트의 `.devcontainer` 및 `binder`) 개발 컨테이너 이미지에서는 더 이상 torchtext와 torchdata를 설치하지 않습니다. 어떤 강의도 이를 가져오지 않으며, 마지막 torchtext 릴리스는 PyTorch 2.3.0용으로 빌드되었으므로 이를 유지하면 PyTorch 업데이트가 제한됩니다.
- `environment.yml` (루트의 파일과 `.devcontainer`) 에서는 버전을 열어 두지 않고 이제 Python 3.12를 고정합니다. Python 3.13 이상에서는 pip 해결기가 고정된 TensorFlow, Gensim 및 pandas용 휠을 찾지 못합니다. Binder는 repo2docker에서 가장 잘 지원되는 Python 3.11을 유지하며, `tensorflow-text` 는 2026년 12월 해결기 검사에서 3.11에서는 해결되었지만 3.12에서는 해결되지 않았습니다. [실행 방법](./lessons/0-course-setup/how-to-run.md) 에도 이를 명시했습니다. 이 버전 고정은 pip 해결기로만 확인했습니다. 변경을 수행한 머신에는 conda와 Docker가 설치되어 있지 않아 conda 환경, 개발 컨테이너 또는 Binder 이미지를 빌드하지 않았습니다.
- 개발 컨테이너는 Python 3.12 conda 환경의 이름을 따서 지정했으며, 기본 인터프리터는 이제 `/opt/conda/envs/ai4beg/bin/python`을 가리킵니다. conda는 보통 이 위치에 `ai4beg` 환경을 만듭니다. 개발 컨테이너를 빌드하지 않았으므로 이 경로는 검증되지 않았습니다.
- `binder/postBuild.sh` 을 삭제했습니다. repo2docker는 `postBuild`라는 파일을 실행하므로 Binder는 이 스크립트를 실행한 적이 없습니다. 스크립트의 유일한 줄인 `conda update -n base -c conda-forge conda`에는 `-y` 도 없었습니다.
- `lessons/5-NLP/requirements-pytorch.txt` 는 과거의 버전 고정 목록을 노트북에서 가져오는 항목으로 대체하며, `lessons/5-NLP/requirements-tf.txt` 는 TensorFlow 2.21 및 Keras 3으로 업데이트됩니다. Transformers v5에서 TensorFlow 백엔드가 제거되었고 TensorFlow 노트북에서 가져오지 않으므로 TensorFlow 파일에서 `transformers`를 제거했습니다. 또한 `importlib_resources`를 추가했습니다. 이 항목은 `tensorflow-datasets` 을 가져오지만 Python 3.9 미만에서만 선언합니다. 이 항목이 없으면 새로 설치할 때 `tfds.load` 가 실패합니다.

### 테스트 및 근거

- [etc/notebook-tests](./etc/notebook-tests/README.md) 는 새 커널에서 노트북을 실행하고 실행된 사본과 JSON 보고서를 체크아웃 디렉터리 밖에 저장하는 하네스를 추가합니다. NLP 도우미 및 NER 평가 회귀 테스트도 포함되어 있습니다.
- [etc/compat-check](./etc/compat-check/README.md) 는 선택적 검사 도구입니다. Python 3.11부터 3.15까지 Windows 및 Linux에서 각 요구 사항 파일을 휠로 설치할 수 있는지 pip 해결기에 묻고, 실제 설치는 하지 않습니다. 테스트가 오프라인으로 실행될 수 있도록 기록된 결과를 포함하며, 초안 CI 워크플로도 제공합니다. 이 워크플로는 `.github` 외부에 보관되어 있으며 활성화되어 있지 않습니다.
- MAI, Foundry Local, 호스팅 Foundry 및 임베딩 랩에는 각각 오프라인 테스트가 있습니다. 호스팅 랩의 README에는 실제 서비스로 실행한 부분과 실행하지 않은 부분이 명시되어 있습니다.
- 여러 Python 버전의 Windows에서 오프라인 테스트를 실행했습니다. compat-check 테스트는 (87) 및 모델 사전 검사 테스트는 (172) Python 3.10부터 3.15까지 통과하며, Foundry Local 랩의 테스트는 (62) 3.11부터 3.15까지 통과합니다. Foundry Local SDK 2.4.1도 3.14에서 설치 및 가져오기가 가능합니다. 호스팅 Foundry 랩의 테스트는 (275) 3.11, 3.12, 3.13 및 3.14에서 통과합니다. 3.15에서는 의도한 대로 스크립트가 버전 메시지를 표시하고 중지합니다. 임베딩 랩의 테스트는 (70) 3.11부터 3.15까지 통과하며 MAI 랩의 테스트는 (22) 3.11부터 3.14까지 통과합니다. 노트북 하네스 테스트는 (18) 및 NLP 도우미 테스트는 (18개이며 하나는 건너뛰었습니다) 3.14와 3.15에서 통과합니다.
- 다음 항목을 설치했습니다 `lessons/5-NLP/requirements-pytorch.txt` 및 `lessons/5-NLP/requirements-tf.txt` 새 Python 3.13 환경에 (`pip check` 오류 없이 설치되었습니다) 그리고 PyTorch 노트북 7개와 TensorFlow Datasets 노트북 6개의 처음 여섯 코드 셀까지 실행했습니다. 전체 실행이 아닌 스모크 테스트였습니다. 이 검사에서 TensorFlow 파일에 누락된 `importlib_resources` 줄을 발견했습니다.

### 문서

- [AGENTS.md](./AGENTS.md) 를 다시 작성했습니다. 이제 번역에 관한 규칙을 정합니다 (수작업으로 편집하지 않음), 모델에 관한 규칙을 정합니다 (사용 중단된 모델은 사용하지 않고, 가급적 최소 6개월간 제공되는 모델을 사용하며, 교체 후 재검증) 그리고 근거에 관한 규칙을 정합니다.
- [CONTRIBUTING.md](./CONTRIBUTING.md) 를 같은 규칙과 풀 리퀘스트 체크리스트를 포함하도록 다시 작성했습니다. [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md), [SUPPORT.md](./SUPPORT.md) 와 이 변경 로그를 루트에 새로 추가했으며, 이제 [풀 리퀘스트 템플릿](./.github/PULL_REQUEST_TEMPLATE.md).
- 번역 관련 피드백은 이제 [Co-op Translator 이슈](https://github.com/Azure/co-op-translator/issues/new/choose). [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md) 에서 받습니다. 이 파일은 그 이유를 설명하며, 저장소 내 번역 양식은 해당 프로젝트 링크로 대체했습니다.
- [study_guide.md](./study_guide.md) 가 새로 추가되었습니다. 학습자가 학습 경로를 선택하고, 각 강의에 필요한 시간을 계획하며, 다음 단계로 넘어갈 준비가 되었는지 판단하는 데 도움을 줍니다. README에서도 이 문서로 링크합니다.
- [troubleshoot.md](./troubleshoot.md) 에서는 이제 Microsoft가 서비스 종료한 Azure Notebooks로 학습자를 안내하지 않고, 대신 Azure Machine Learning의 노트북을 권장합니다. 또한 합성곱 연산에서 멈춘 것처럼 보이는 TensorFlow 노트북에 관한 새 항목도 추가했습니다. 시도할 설정 하나와 측정 결과도 설명합니다.

### 감사의 말

- 풀 리퀘스트로 열려 있던 두 기여 사항을 이번 업데이트에 포함했으며, 작성자 이름은 커밋에 표시되어 있습니다. @SoulmatelynchVFX가 [마인드맵](./etc/Mindmap.md) ([#785](https://github.com/microsoft/AI-For-Beginners/pull/785)) 의 오버피팅 항목을 수정했고, @crispyaus가 [오토인코더](./lessons/4-ComputerVision/09-Autoencoders/README.md) 및 [언어 모델](./lessons/5-NLP/20-LangModels/README.md) 강의의 오타를 수정했습니다 ([#783](https://github.com/microsoft/AI-For-Beginners/pull/783)). @Lanqiao-Luca의 [#788](https://github.com/microsoft/AI-For-Beginners/pull/788)는 강의 및 윤리 퀴즈 링크를 복원하지만, 이번 업데이트에 이미 포함된 수정 사항과 겹칩니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->