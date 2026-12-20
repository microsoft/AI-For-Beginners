# 개체명 인식

지금까지는 주로 분류라는 NLP 작업 하나에 집중해 왔습니다. 하지만 신경망으로 수행할 수 있는 다른 NLP 작업도 있습니다. 그중 하나는 **[개체명 인식](https://wikipedia.org/wiki/Named-entity_recognition)** (NER)입니다. 이 작업은 장소, 사람 이름, 날짜 및 시간 범위, 화학식 등 텍스트 내의 특정 개체를 인식합니다.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## NER 사용 예시

Amazon Alexa와 같은 음성 비서와 비슷한 자연어 챗봇을 개발한다고 가정해 보겠습니다. 지능형 챗봇은 다음과 같은 방식으로 작동합니다. <em>이해</em> 입력 문장을 텍스트 분류하여 사용자가 원하는 것을 파악합니다. 이 분류의 결과를 이른바 <strong>의도</strong>, 라고 하며, 이는 챗봇이 무엇을 해야 하는지 결정합니다.

<img alt="Bot NER" src="../../../../../translated_images/ko/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> 이미지 제공: 저자

하지만 사용자는 문구의 일부로 몇 가지 매개변수를 제공할 수도 있습니다. 예를 들어 날씨를 물을 때 위치나 날짜를 지정할 수 있습니다. 봇은 이러한 개체를 이해하고 작업을 수행하기 전에 그에 맞는 매개변수 슬롯을 채울 수 있어야 합니다. 바로 이때 NER가 필요합니다.

> ✅ 또 다른 예로는 [과학 의학 논문 분석](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/)이 있습니다. 여기서 찾아야 할 주요 항목 중 하나는 질병이나 의약 물질과 같은 특정 의학 용어입니다. 일부 질병은 부분 문자열 검색으로 추출할 수 있겠지만, 화합물이나 약물 이름처럼 더 복잡한 개체에는 더 복잡한 접근 방식이 필요합니다.

## 토큰 분류로서의 NER

NER 모델은 본질적으로 **토큰 분류 모델**, 입니다. 각 입력 토큰이 개체에 속하는지, 속한다면 어떤 개체 클래스에 해당하는지 판단해야 하기 때문입니다.

다음 논문 제목을 살펴보겠습니다:

**삼첨판 역류** 및 <strong>탄산리튬</strong> <strong>독성</strong> 신생아에서.

여기서 개체는 다음과 같습니다:

* 삼첨판 역류는 질병입니다 (`DIS`)
* 탄산리튬은 화학 물질입니다 (`CHEM`)
* 독성도 질병입니다 (`DIS`)

하나의 개체가 여러 토큰에 걸쳐 있을 수 있다는 점에 유의하세요. 또한 이 사례처럼 연속된 두 개체를 구분해야 합니다. 따라서 각 개체에 두 개의 클래스를 사용하는 것이 일반적입니다. 하나는 개체의 첫 번째 토큰을 표시하며 (흔히 `B-` 접두사로 <strong>b</strong>시작을)나타내고, 다른 하나는 개체의 이어지는 부분을 나타냅니다 (`I-`즉, <strong>i</strong>내부 토큰입니다). 또한 `O` 모든 <strong>o</strong>기타 토큰을 나타내는 클래스로 사용합니다. 이러한 토큰 태깅을 [BIO 태깅](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (또는 IOB 태깅)이라고 합니다. 태그를 붙이면 제목은 다음과 같이 표시됩니다:

토큰 | 태그
------|-----
삼첨판 | B-DIS
판막 | I-DIS
역류 | I-DIS
및 | O
리튬 | B-CHEM
탄산염 | I-CHEM
독성 | B-DIS
안에 | O
하나의 | O
신생아 | O
영아 | O
. | O

### BIO 태그 읽고 쓰기

이 `B-` 접두사를 사용하면 같은 유형의 두 개체가 나란히 있을 때 이를 구분할 수 있습니다. 새로운 `B-` 태그는 언제나 새 개체의 시작을 의미합니다. 사람 (`PER`)및 조직 (`ORG`) 위치 (`LOC`) 개체를 포함하는 범용 예시를 살펴보겠습니다:

토큰 | 태그 | 설명
------|-----|--------
Angela | B-PER | 여기서 새 사람 개체가 시작됩니다
Merkel | I-PER | …그리고 이어집니다
방문했다 | O | 어떤 개체에도 속하지 않음
the | O |
United | B-ORG | 여기서 새 조직이 시작됩니다
Nations | I-ORG | …그리고 이어집니다
안에 | O |
New | B-LOC | 여기서 새 위치가 시작됩니다
York | I-LOC | …그리고 이어집니다
. | O |

태그를 다시 개체로 변환하는 방법은 간단한 반복문입니다. 각 `B-X`에서 새 개체를 시작하고, 같은 유형의 각 `I-X` 에서 개체를 이어 가며, `O` (또는 다음 개체가 나오면 닫습니다). 모델은 앞에 같은 유형의 개체가 없는데도 내부 태그가 나타나는 고립된 `I-X`태그를 출력할 수 있습니다. 이는 해당 유형의 선행 개체가 없는 내부 태그입니다. 기본 평가 방식에서는 `seqeval`와 같이 이를 새 개체의 시작으로 처리하며, 개체 유형이 바뀌는 경우도 마찬가지입니다:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

위 표에 대해 이를 호출하면 다음 결과가 반환됩니다 `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

태그가 `["met", "Angela", "Merkel", "."]` 인 경우 `O I-PER I-PER O`디코더는 다음을 반환합니다 `[("PER", "Angela Merkel")]`골드 태그와 비교하면 `O B-PER I-PER O`, `seqeval` F1 = 1.0이 됩니다. 반환된 개체와 점수를 매긴 개체가 일치합니다. 만약 `I-ORG` 가 뒤따르면 `I-PER`사람 개체를 이어 가는 대신 조직 개체를 시작합니다.

위에서 설명한 방식을 IOB2라고도 합니다. 다음 방식도 볼 수 있습니다: *IOB1* (에서는 `B-` 같은 유형의 인접한 두 개체를 구분할 때만 사용되며) 그리고 *BIOES* (는 `E-` 개체의 <strong>e</strong>끝을 표시하는 태그와 `S-` 및 <strong>s</strong>단일 토큰 개체를 표시하는 태그를 추가합니다). 기본 개념은 같습니다. 학습과 평가에 동일한 방식을 일관되게 사용하면 됩니다.

토큰과 클래스 사이에 일대일 대응을 만들어야 하므로, 이 그림에서 가장 오른쪽에 있는 <strong>다대다</strong> 신경망 모델을 학습시킬 수 있습니다:

![일반적인 순환 신경망 패턴을 보여 주는 이미지.](../../../../../translated_images/ko/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *이미지 출처: [이 블로그 게시물](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) 작성자 [Andrej Karpathy](http://karpathy.github.io/). NER 토큰 분류 모델은 이 그림에서 가장 오른쪽에 있는 네트워크 구조에 해당합니다.*

## NER 모델 학습

NER 모델은 본질적으로 토큰 분류 모델이므로, 이 작업에는 이미 익숙한 RNN을 사용할 수 있습니다. 이 경우 순환 네트워크의 각 블록이 태그 ID를 반환합니다. 다음 [TensorFlow 노트북](NER-TF.ipynb) 에서는 토큰 분류를 위한 LSTM 학습 방법을 보여 줍니다.

### 사전 학습된 트랜스포머 미세 조정

LSTM은 좋은 출발점이지만, 실제로는 대부분의 최신 NER 시스템이 다음과 같은 사전 학습된 트랜스포머를 미세 조정합니다: [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (자세한 내용은 [이전 강의](../18-Transformers/README.md))를 참조하세요. 사전 학습된 모델은 이미 언어에 대해 많은 것을 "알고" 있으므로, 비교적 작은 레이블 데이터 세트와 적당한 학습량만으로도 충분합니다. 절차는 다음과 같습니다:

1. 사전 학습된 모델을 가져와 그 위에 작은 분류 계층을 추가합니다. 분류 계층은 <strong>각</strong> 토큰의 출력 벡터에 적용합니다 (에서 [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) 라이브러리를 사용할 경우, 이를 `AutoModelForTokenClassification`)라고 합니다. 출력 클래스의 수는 `2 * (number of entity types) + 1`입니다: `B-` 및 `I-` 각 개체 유형에 해당하는 클래스와 `O`.
2. 데이터 세트를 BIO 태그가 붙은 단어로 변환하고 사전 학습 모델의 토크나이저로 토큰화합니다 (자세한 내용은 다음 섹션을 참조하세요).
3. 각 토큰에 대해 계산한 일반적인 교차 엔트로피 손실을 사용하여 작은 학습률로 학습합니다 (약 `2e-5` 에서 `5e-5`) 사이의 학습률로 몇 에포크 동안 학습합니다.
4. 개체 수준 지표를 사용하여 모델을 평가합니다 (아래 참조) 별도로 보류해 둔 데이터 세트에서 평가하고, 직접 만든 문장에도 적용합니다.

### 하위 단어 토큰과 레이블 정렬

실제 적용에는 한 가지 문제가 있습니다. 트랜스포머 모델은 완전한 단어가 아니라 **하위 단어 토큰**: 으로 처리합니다. 희귀한 단어는 여러 조각으로 나뉘며, 다음과 같은 특수 토큰도 `[CLS]` 및 `[SEP]` 문장에 추가됩니다. 그 결과 토큰 수가 단어 수준 태그의 수와 더 이상 일치하지 않습니다! 예를 들어 범용 BERT 토크나이저는 다음 단어를 `Tricuspid` 로 나누며 `Tri`, `##cus` 접두사 `##pid` (는 `##` 단어가 이어짐을 표시합니다), 따라서 하나의 태그 `B-DIS` 를 어떻게 처리할지 결정해야 합니다.

토크나이저는 각 토큰이 원래 어느 단어에서 왔는지 알려 주므로 도움이 됩니다 (`word_ids()` Hugging Face tokenizers에서는). 가장 일반적인 전략은 다음과 같습니다:

* 단어의 레이블을 **첫 번째** 하위 단어 토큰에 부여합니다.
* 특수 값 `-100` 은 다른 모든 토큰에 부여합니다 (특수 토큰 및 이어지는 하위 단어 조각). 이 값은 PyTorch의 교차 엔트로피 손실이 기본적으로 무시하는 값이므로, 해당 위치는 학습 손실에 반영되지 않으며 평가 중에도 건너뜁니다.

토큰 | 단어 | 학습에 사용되는 레이블
------|------|------------------------
[CLS] | *(특수)* | -100
Tri | 삼첨판 | B-DIS
##cus | 삼첨판 | -100
##pid | 삼첨판 | -100
판막 | 판막 | I-DIS
[SEP] | *(특수)* | -100

또 다른 방법은 단어의 모든 조각에 레이블을 부여하고 `B-DIS` 를 `I-DIS` 이어지는 조각에 해당하는 레이블로 바꾸는 것입니다. 어떤 방법을 선택하든 예측 시에는 첫 번째 하위 단어의 태그를 전체 단어의 태그로 사용합니다. 다음 [예제 노트북](NER-PyTorch.ipynb) 에서 이 정렬을 실제로 구현하는 방법을 보여 줍니다.

## NER 모델 평가

NER 모델이 얼마나 잘 작동하는지 어떻게 알 수 있을까요? 먼저 **토큰 정확도**: 즉, 올바른 태그가 붙은 토큰의 비율을 측정할 수 있습니다. 하지만 이 수치는 오해를 불러일으킬 수 있습니다. 대부분의 텍스트에서 대다수 토큰은 `O` (널리 사용되는 CoNLL-2003 데이터 세트에서는 80%가 넘습니다). 항상 `O` 만 출력하는 "모델"도 개체를 하나도 찾지 못하면서 높은 정확도를 얻을 수 있습니다!

우리가 실제로 중요하게 여기는 것은 완전한 <strong>개체</strong>. 를 찾아냈는지 여부입니다. 즉, **개체 수준** 평가에서는 예측한 개체의 경계와 <em>및</em> 유형이 실제 (골드) 개체와 정확히 일치해야 정답으로 처리됩니다. 그런 다음 다음 항목을 셉니다:

* **참 양성 (TP)**: 골드 개체와 정확히 일치하는 예측 개체;
* **거짓 양성 (FP)**: 어떤 골드 개체와도 일치하지 않는 예측 개체;
* **거짓 음성 (FN)**: 모델이 놓친 골드 개체.

이 값을 사용해 다음을 계산합니다 <strong>정밀도</strong> = TP / (TP + FP) (찾아낸 개체 중 얼마나 많은 개체가 올바른지), <strong>재현율</strong> = TP / (TP + FN) (실제 개체 중 얼마나 많은 개체를 찾아냈는지)그리고 **F1**, 은 두 값의 조화 평균입니다: 2 * 정밀도 * 재현율 / (정밀도 + 재현율).

짧은 문장을 사용해 어떻게 계산되는지 살펴보겠습니다:

토큰 | Barack | Obama | 였다 | 태어났다 | 안에서 | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
골드 | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
예측 | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

모델은 토큰 9개 중 7개를 맞혔습니다 (토큰 정확도 78%). 골드 개체는 다음과 같습니다 `Barack Obama` (PER), `Honolulu` (LOC) 및 `Hawaii` (LOC). 모델은 다음을 찾았습니다 `Obama` (PER), `Honolulu` 및 `Hawaii`. 마지막 두 개체만 정확히 일치하므로 TP = 2, FP = 1입니다 (`Obama`, 경계가 잘못됨), FN = 1 (`Barack Obama`), 정밀도 = 재현율 = F1 = 2/3 ≈ 0.67입니다. 경계를 조금만 잘못 잡아도 완전히 놓친 것으로 처리됩니다. 그래서 개체 수준 점수는 보통 토큰 정확도보다 낮지만, 훨씬 더 현실적인 평가를 제공합니다.

직접 구현할 필요는 없습니다. 다음 [`seqeval`](https://github.com/chakki-works/seqeval) 라이브러리는 BIO 태그 목록으로부터 개체 유형별 및 전체 개체 수준 정밀도, 재현율, F1을 계산합니다:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ 개체 유형이 여러 개라면 유형별 점수를 다양한 방식으로 평균낼 수 있습니다 (<em>마이크로</em> 평균은 모든 개체를 한데 모아 계산하며; <em>매크로</em> 평균은 모든 유형에 동일한 가중치를 부여합니다). 애플리케이션에서 드문 개체 유형 하나가 특히 중요하다면 어떤 평균을 살펴보시겠습니까?

## ✍️ 예제 노트북: NER

다음 노트북에서 학습을 계속하세요:

* [TensorFlow를 사용한 NER](NER-TF.ipynb)
* [PyTorch와 Transformers를 사용한 NER](NER-PyTorch.ipynb) 소규모 사전 학습 트랜스포머 미세 조정 (DistilBERT) CoNLL-2003의 일부 데이터에서

PyTorch 노트북에서는 TensorFlow 강의와 별도의 환경에서 Python 3.11 또는 3.12를 사용하세요. 이 폴더에서 다음을 사용해 환경을 만드세요 `python -m venv .venv` (먼저 `python --version` 확인). 운영 체제에 맞는 명령으로 강의 패키지를 설치하세요:

| 운영 체제 | 설치 명령 |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS 또는 Linux | `.venv/bin/python -m pip install -r requirements.txt` |

VS Code나 기존 Jupyter 설치에서 노트북을 열고 이 환경의 `.venv` 커널을 선택하세요. 노트북의 작업 디렉터리는 이 강의 폴더로 유지하세요. 첫 번째 노트북 셀에서도 실행합니다 `%pip install -r requirements.txt`; 고정되지 않은 설치 항목은 없습니다. 패키지, 데이터 세트 및 모델을 처음 다운로드할 때 인터넷 연결이 필요합니다. 기본 실험은 학습 문장 2,000개를 3에폭 동안 사용하고, 검증 및 테스트에는 각각 문장 500개를 사용합니다.

이 강의에서는 현재 PyArrow 휠에 NumPy 2가 필요하므로 NumPy 2와 PyArrow를 함께 고정합니다. NumPy 1이 필요한 과정의 Gensim 환경 위에 이 스택을 설치하지 마세요.

**전체 실행 완료, 2026-12-12:** Linux Docker의 CPU에서 Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6, PyArrow 26.0.1을 사용해 기본 설정으로 코드 셀 17개를 모두 실행했습니다. 노트북 실행에는 630.29초가 걸렸습니다 (약 10.5분)계산 스레드 2개와 CPU 4개로 제한된 컨테이너를 사용했습니다. 검증 엔터티 정밀도는/재현율은/F1은 0.860/0.868/0.864였으며, 테스트 엔터티 F1은 0.829였습니다. 검증 토큰 정확도는 97.7%로, 항상 `O`을 예측하는 경우의 83.6%보다 높았습니다. 이는 시드 하나로 실행한 결과이며, 보장된 점수나 하드웨어 벤치마크가 아닙니다. 사용자 지정 문장 예제에서는 여전히 `Eiffel Tower` 을 조직으로 잘못 분류했습니다.

저장소 루트에서 다음 명령을 실행해 디코더 회귀 테스트를 실행하세요 `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **전체 실행 완료:** 동일한 환경에서 테스트 4개가 모두 통과했으며, 이 강의의 코드 조각과 노트북을 모두 검사했습니다 `seqeval`. 실행된 사본과 JSON 보고서를 만들며 전체 노트북을 다시 실행하려면 다음을 사용하세요 [노트북 하네스](../../../etc/notebook-tests/README.md)실행 종속성은 이 강의의 요구 사항과 별개입니다. 네이티브 Windows, macOS 및 GPU 학습은 **실행하지 않음**: 이번 검사는 Linux Docker CPU에서만 수행했습니다. TensorFlow 노트북과 선택적 챌린지 변형은 변경하거나 다시 실행하지 않았습니다.

**오픈 웨이트 모델 확인, 2026-12-12.** 모델과 토크나이저 모두 로드됨 `distilbert/distilbert-base-cased` 리비전에서 `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`safetensors 가중치를 사용했습니다. [게시자가 고정한 모델 카드](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) 및 [최신 Transformers 문서](https://huggingface.co/docs/transformers/model_doc/distilbert) 에는 토큰 분류 지원이 설명되어 있습니다. 게시자는 지원 중단 또는 서비스 종료 날짜를 제시하지 않았으므로 수명 주기 날짜와 6개월간의 이용 가능성은 **확인되지 않음**. 이는 호스팅 모델의 수명 주기 승인 절차가 아닌 로컬 실습입니다. 데이터 세트도 리비전에 고정되어 있으므로 `3a0c0677d3177b6122fceed3239dda7a5de6a514`검토하세요 [데이터 세트 카드와 라이선스를](https://huggingface.co/datasets/tomaarsen/conll2003) 다른 용도로 사용하기 전에 확인하세요.

> **데이터 세트.** `NER-TF.ipynb` Kaggle의 [명명된 개체 인식을 위한 주석 코퍼스](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)를 사용해 학습합니다. 파일은 `ner_dataset.csv` 이 저장소에 포함되어 있지 않습니다. Kaggle에서 다운로드한 다음 실행 전에 노트북과 같은 위치에 두세요.

## 결론

NER 모델은 **토큰 분류 모델**, 이므로 토큰 분류를 수행하는 데 사용할 수 있습니다. 이는 NLP에서 매우 흔한 작업으로, 장소, 이름, 날짜 등을 포함한 특정 개체를 텍스트에서 인식하는 데 도움이 됩니다.

## 🚀 챌린지

아래에 링크된 과제를 완료해 의료 용어를 위한 개체명 인식 모델을 학습한 다음, 다른 데이터 세트에 적용해 보세요.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## 복습 및 자기 학습

블로그를 읽고 [순환 신경망의 놀라운 효과](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) 해당 글의 추가 읽기 섹션을 따라가며 지식을 넓히세요.

## [과제](lab/README.md)

이 강의의 과제에서는 의료 개체 인식 모델을 학습해야 합니다. 이 강의에 설명된 대로 LSTM 모델 학습부터 시작한 다음 BERT 트랜스포머 모델을 사용할 수 있습니다. 모든 세부 사항은 [안내](lab/README.md) 를 읽어 확인하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->