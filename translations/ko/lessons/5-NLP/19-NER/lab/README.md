# NER

실습 과제: [AI 초보자 교육과정](https://github.com/microsoft/ai-for-beginners).

## 과제

이 실습에서는 의료 용어를 인식하는 개체명 인식 모델을 학습해야 합니다.

## 데이터 세트

NER 모델을 학습하려면 의료 개체가 올바르게 레이블링된 데이터 세트가 필요합니다. [BC5CDR 데이터 세트](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) 에는 1,500편이 넘는 논문에서 추출한 질병 및 화학 물질 개체가 레이블링되어 있습니다. 웹사이트에 가입하면 데이터 세트를 다운로드할 수 있습니다.

BC5CDR 데이터 세트는 다음과 같은 형태입니다.

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

이 데이터 세트의 처음 두 줄에는 논문 제목과 초록이 있고, 그 뒤에는 개별 개체와 제목 및 초록 블록 내에서의 시작 및 종료 위치가 나옵니다. 개체 유형에 더해, 일부 의학 온톨로지에서 해당 개체에 부여된 온톨로지 ID도 확인할 수 있습니다.

이를 BIO 인코딩으로 변환하는 Python 코드를 작성해야 합니다.

## 네트워크

NER를 처음 시도할 때는 수업에서 본 예제처럼 LSTM 네트워크를 사용할 수 있습니다. 하지만 NLP 작업에서는 [트랜스포머 아키텍처](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))와 특히 [BERT 언어 모델](https://en.wikipedia.org/wiki/BERT_(language_model)) 이 훨씬 더 나은 결과를 보여 줍니다. 사전 학습된 BERT 모델은 언어의 일반적인 구조를 이해하며, 비교적 적은 데이터 세트와 계산 비용으로 특정 작업에 맞게 미세 조정할 수 있습니다.

의료 분야에 NER를 적용하려는 만큼, 의료 텍스트로 학습한 BERT 모델을 사용하는 것이 적절합니다. Microsoft Research는 [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (라는 사전 학습 모델을 공개했습니다. 이전 이름은 *PubMedBERT*; 였으며, 자세한 내용은 [논문](https://arxiv.org/abs/2007.15779))을 참조하세요. 이 모델은 [PubMed](https://pubmed.ncbi.nlm.nih.gov/) 저장소의 초록을 사용해 처음부터 사전 학습되었습니다.

트랜스포머 모델을 학습할 때 <em>사실상</em> 표준은 [Hugging Face Transformers](https://huggingface.co/) 라이브러리입니다. 여기에는 BiomedBERT를 비롯해 커뮤니티가 관리하는 사전 학습 모델 저장소도 포함되어 있습니다. 이 모델을 불러와 사용하려면 코드 몇 줄이면 됩니다.

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

이 코드를 실행하면 `model` 토큰 분류 작업에 맞게 구성된 모델 자체를 얻을 수 있으며, 여기에는 `classes` 클래스 수와 `tokenizer` 입력 텍스트를 토큰으로 분할할 수 있는 객체도 포함됩니다. BiomedBERT의 토큰화를 고려해 데이터 세트를 BIO 형식으로 변환해야 합니다. 다음 [Python 코드 예시](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) 를 참고할 수 있습니다.

## 요약

이 작업은 방대한 자연어 텍스트에서 더 많은 통찰을 얻고자 할 때 실제로 수행하게 될 작업과 매우 유사합니다. 이 경우 학습한 모델을 [COVID 관련 논문 데이터 세트](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) 에 적용해 어떤 통찰을 얻을 수 있는지 살펴볼 수 있습니다. [이 블로그 게시물](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) 과 [이 논문](https://www.mdpi.com/2504-2289/6/1/4) 에서는 이 논문 집합에 NER를 적용해 수행할 수 있는 연구를 설명합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->