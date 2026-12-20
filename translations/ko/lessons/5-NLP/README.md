# 자연어 처리

![낙서로 표현한 NLP 작업 요약](../../../../translated_images/ko/ai-nlp.b22dcb8ca4707cea.webp)

이 섹션에서는 신경망을 사용해 **자연어 처리 (NLP)**. 와 관련된 작업을 다루는 데 중점을 둡니다. 컴퓨터가 해결할 수 있기를 바라는 NLP 문제는 많습니다:

* **텍스트 분류** 는 텍스트 시퀀스를 다루는 전형적인 분류 문제입니다. 예를 들어 이메일 메시지를 스팸과 스팸 아님으로 분류하거나, 기사를 스포츠, 비즈니스, 정치 등으로 분류할 수 있습니다. 챗봇을 개발할 때도 사용자가 말하려는 내용을 파악해야 하는 경우가 많습니다. 이 경우에는 **의도 분류**. 를 다룹니다. 의도 분류에서는 여러 범주를 다뤄야 하는 경우가 많습니다.
* **감성 분석** 은 텍스트의 감성을 식별합니다. 이는 분류 작업일 수도 있고 (예를 들어 긍정 또는 부정) 회귀 작업일 수도 있습니다 (연속적인 점수 예측)입니다. **측면 기반 감성 분석** (ABSA)에서는 감성을 여러 측면에 연결합니다. 예를 들면 다음과 같습니다: *이 식당에서는 음식은 마음에 들었지만 분위기는 끔찍했다*.
* **개체명 인식** (NER) 은 텍스트에서 특정 개체를 추출하는 문제를 말합니다. 예를 들어 다음 문장에서 *내일 파리로 가는 비행기를 타야 해* 라는 단어가 <em>내일</em> 은 DATE를 가리키고, <em>파리</em> 는 LOCATION임을 파악해야 할 수 있습니다.  
* **키워드 추출** 은 NER와 비슷하지만, 특정 개체 유형에 대해 사전 학습하지 않고 문장의 의미에 중요한 단어를 자동으로 추출해야 합니다.
* **텍스트 클러스터링** 은 비슷한 문장을 묶고 싶을 때 유용합니다. 예를 들어 기술 지원 대화에서 유사한 요청을 함께 묶을 수 있습니다.
* <strong>질의응답</strong> 은 모델이 특정 질문에 답하는 능력을 말합니다. 모델은 텍스트 단락과 질문을 입력받고, 질문의 답이 들어 있는 텍스트 내 위치를 제시해야 합니다 (또는 경우에 따라 답변 텍스트를 생성해야 합니다).
* **텍스트 생성** 은 모델이 새 텍스트를 생성하는 능력입니다. 다음 문자를 예측하는 분류 작업으로 볼 수 있으며/단어를 일부 *텍스트 프롬프트*. 를 기반으로 합니다. 대규모 언어 모델로 알려진 고급 텍스트 생성 모델은 (GPT 계열이 한 가지 예이며, [20강](./20-LangModels/README.md))에서 볼 수 있듯이, 분류와 같은 다른 NLP 작업도 다음과 같은 기법을 사용해 해결할 수 있습니다: [프롬프트 프로그래밍](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) 또는 [프롬프트 엔지니어링](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **텍스트 요약** 은 컴퓨터가 긴 텍스트를 읽고 몇 문장으로 요약하도록 하는 기법입니다.
* **기계 번역** 은 한 언어의 텍스트 이해와 다른 언어의 텍스트 생성을 결합한 것으로 볼 수 있습니다.

처음에는 대부분의 NLP 작업을 문법과 같은 전통적인 방법으로 해결했습니다. 예를 들어 기계 번역에서는 파서를 사용해 원래 문장을 구문 트리로 변환한 다음, 문장의 의미를 나타내는 상위 수준의 의미 구조를 추출했습니다. 그런 다음 이 의미와 대상 언어의 문법을 바탕으로 결과를 생성했습니다. 오늘날에는 많은 NLP 작업을 신경망으로 더 효과적으로 해결합니다.

> 많은 고전적인 NLP 방법은 [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) Python 라이브러리로 구현되어 있습니다. 온라인에서 이용할 수 있는 훌륭한 [NLTK Book](https://www.nltk.org/book/) 에서는 NLTK를 사용해 다양한 NLP 작업을 해결하는 방법을 다룹니다.

이 과정에서는 주로 NLP에 신경망을 사용하는 방법에 중점을 두며, 필요한 경우 NLTK를 사용합니다.

신경망을 사용해 표 형식 데이터와 이미지를 처리하는 방법은 이미 배웠습니다. 이러한 데이터 유형과 텍스트의 가장 큰 차이점은 텍스트가 길이가 가변적인 시퀀스인 반면, 이미지의 입력 크기는 미리 정해져 있다는 것입니다. 합성곱 네트워크는 입력 데이터에서 패턴을 추출할 수 있지만, 텍스트의 패턴은 더 복잡합니다. 예를 들어 부정 표현과 주어 사이에 여러 단어가 임의로 끼어들 수 있습니다 (예를 들어 *나는 오렌지를 좋아하지 않는다*, 와 *나는 크고 알록달록하고 맛있는 그 오렌지들을 좋아하지 않는다*)도 여전히 하나의 패턴으로 해석되어야 합니다. 따라서 언어를 처리하려면 다음과 같은 새로운 신경망 유형을 도입해야 합니다: *순환 신경망* 과 <em>트랜스포머</em>.

## 라이브러리 설치

PyTorch 요구 사항 (`requirements-pytorch.txt`) 과 TensorFlow 요구 사항 (`requirements-tf.txt`) 은 현재 노트북에 맞게 업데이트되었습니다. 특히 다음과 같습니다:

* PyTorch 노트북에서는 더 이상 `torchtext`를 사용하지 않습니다. 이 라이브러리의 [개발은 중단되었습니다](https://docs.pytorch.org/text/stable/)각 강의 폴더에 있는 소규모 `nlpdata.py` 헬퍼를 사용해 데이터를 불러오고 어휘를 구축하며, 임베딩 노트북의 GloVe 벡터는 다음에서 가져옵니다 `gensim.downloader`.
* TensorFlow 노트북은 다음에 버전을 고정해 둔 Keras 3을 사용합니다: [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). 이 파일에는 Hugging Face Transformers가 포함되어 있지 않습니다: [Transformers v5에서는 TensorFlow 백엔드가 제거되므로](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), TensorFlow 트랜스포머 노트북은 자체 트랜스포머 블록을 구축하며 Hugging Face BERT 모델을 미세 조정하지 않습니다. 이 작업에는 PyTorch 노트북을 사용하세요.
* `tensorflow_text` 에는 Windows용 휠이 없으므로 Linux와 macOS에만 설치됩니다. TensorFlow 노트북에서는 필요하지 않습니다.
* `tensorflow-datasets` 를 가져오지만 `importlib_resources` Python 3.9 미만에서만 사용하도록 선언되어 있어 이 파일과 과정 요구 사항 목록 양쪽에 포함되어 있습니다. 또한 과정의 NumPy 1.26 환경과의 호환성을 유지하기 위해 PyArrow 25.0.0을 지정합니다. 루트 요구 사항도 이제 동일한 TensorFlow 2.21 계열을 사용합니다. 이전 TensorFlow 2.17 환경에서는 protobuf 충돌이 발생할 수 있습니다 (자세한 내용은 [troubleshoot.md](../../troubleshoot.md)).
* TensorFlow 개체명 인식 노트북에는 다음 파일이 필요합니다: `ner_dataset.csv` 에서 제공하는 [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)파일을 다운로드해 노트북 폴더에 저장해야 합니다.

격리된 환경을 사용하고 선택한 노트북의 종속성을 확인하세요. 두 프레임워크는 요구 사항이 서로 다릅니다.

**전체 실행 완료:** 현재 TensorFlow 요구 사항을 과정 및 Binder 요구 사항과 함께 Linux Docker에서 Python 3.11.18 및 3.12.16, NumPy 1.26.4, SciPy 1.13.1 환경에 설치했습니다. 저장소 루트에서 `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` 오프라인 검사 8개를 모두 통과했습니다. 여기에는 데이터 세트 준비, 토큰화, 학습 및 모델 저장이 포함됩니다.

**기본 실행 완료:** 이전 버전의 요구 사항은 Python 3.13에 설치했으며, 이때 TensorFlow Datasets 노트북 6개와 PyTorch 노트북 7개가 각각 처음 6개의 코드 셀까지 실행되었습니다.

**실행하지 않음:** 업데이트된 스택에서 NLP 노트북 전체를 다시 실행하지는 않았습니다. 일부 노트북은 데이터 세트나 사전 학습 모델을 다운로드합니다 (임베딩 노트북은 약 1.7GB를 다운로드합니다). 따라서 상당한 디스크 공간과 네트워크 연결이 필요할 수 있습니다.

> TensorFlow를 사용해 NLP를 시도해 보려면 [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## PyTorch 헬퍼 코드 관련 참고 사항

PyTorch 헬퍼는 데이터 세트 어휘에서 패딩용 인덱스 0과 미지 단어용 인덱스 1을 예약합니다. 외부 어휘를 사용할 때 `<unk>`가 없다면 `unk` 인덱스를 지정해 `encode` 모델에 해당하는 임베딩 행이 있는지 확인하세요. 보고되는 에포크 손실은 스칼라 배치 손실의 샘플 가중 평균입니다. 합산 방식으로 계산된 손실은 예제 수로 나눕니다.

## GPU 경고

이 섹션의 예제 중 일부에서는 상당히 큰 모델을 학습합니다.
* **GPU 지원 컴퓨터 사용**: 대규모 모델을 다룰 때 대기 시간을 줄이려면 GPU를 지원하는 컴퓨터에서 노트북을 실행하는 것이 좋습니다.
* **GPU 메모리 제약**: GPU에서 실행하면 GPU 메모리가 부족해질 수 있으며, 특히 대규모 모델을 학습할 때 그렇습니다.
* **GPU 메모리 사용량**: 학습 중 사용되는 GPU 메모리 양은 미니배치 크기 등 여러 요인에 따라 달라집니다.
* **미니배치 크기 최소화**: GPU 메모리 문제가 발생하면 코드에서 미니배치 크기를 줄이는 방법을 고려해 보세요.
* **TensorFlow GPU 메모리 해제**: 이전 버전의 TensorFlow는 하나의 Python 커널에서 여러 모델을 학습할 때 GPU 메모리를 제대로 해제하지 못할 수 있습니다. GPU 메모리 사용량을 효과적으로 관리하려면 TensorFlow가 필요한 만큼만 GPU 메모리를 할당하도록 설정할 수 있습니다.
* **코드 추가**: 필요할 때만 TensorFlow가 GPU 메모리 할당을 늘리도록 설정하려면 노트북에 다음 코드를 포함하세요:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

고전적인 ML 관점에서 NLP를 배우고 싶다면 [이 강의 모음을 참조하세요](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## 이 섹션의 내용
이 섹션에서는 다음을 배웁니다:

* [텍스트를 텐서로 표현하기](13-TextRep/README.md)
* [단어 임베딩](14-Embeddings/README.md)
* [언어 모델링](15-LanguageModeling/README.md)
* [순환 신경망](16-RNN/README.md)
* [생성 네트워크](17-GenerativeNetworks/README.md)
* [트랜스포머](18-Transformers/README.md)
* [개체명 인식](19-NER/README.md)
* [사전 학습된 대규모 언어 모델](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->