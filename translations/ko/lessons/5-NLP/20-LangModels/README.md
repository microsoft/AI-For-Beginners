# 사전 학습된 대규모 언어 모델

이전의 모든 작업에서는 레이블이 지정된 데이터 세트를 사용해 특정 작업을 수행하도록 신경망을 학습시켰습니다. BERT와 같은 대규모 트랜스포머 모델에서는 자기 지도 방식의 언어 모델링을 사용해 언어 모델을 구축한 다음, 도메인별 추가 학습을 통해 특정 다운스트림 작업에 맞게 특화합니다. 하지만 대규모 언어 모델은 도메인별 학습을 전혀 하지 않고도 여러 작업을 해결할 수 있다는 사실이 입증되었습니다. 이러한 기능을 갖춘 모델 계열을 **GPT**: (Generative Pre-Trained Transformer)라고 합니다.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## 텍스트 생성과 퍼플렉시티

다운스트림 학습 없이 일반적인 작업을 수행하는 신경망이라는 아이디어는 [언어 모델은 비지도 방식의 멀티태스크 학습자](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) 논문에서 제시됩니다. 핵심 아이디어는 다른 여러 작업을 **텍스트 생성**, 으로 모델링할 수 있다는 것입니다. 텍스트를 이해한다는 것은 본질적으로 텍스트를 만들어 낼 수 있다는 뜻이기 때문입니다. 모델은 인간의 지식을 아우르는 방대한 텍스트로 학습되므로, 다양한 주제에 대한 지식도 갖추게 됩니다.

> 텍스트를 이해하고 만들어 낼 수 있으려면 주변 세계에 대한 지식도 어느 정도 필요합니다. 사람도 상당 부분 읽기를 통해 배우며, GPT 네트워크도 이런 점에서 비슷합니다.

텍스트 생성 네트워크는 다음 단어의 확률을 예측하는 방식으로 작동합니다 $$P(w_N)$$ 하지만 다음 단어의 무조건부 확률은 텍스트 말뭉치에서 해당 단어가 나타나는 빈도와 같습니다. GPT는 다음 단어의 **조건부 확률** 을 이전 단어들이 주어진 경우에 대해 계산할 수 있습니다: $$P(w_N | w_{n-1}, ..., w_0)$$

> 확률에 관한 자세한 내용은 다음에서 확인할 수 있습니다: [초보자를 위한 데이터 과학 커리큘럼](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

언어 생성 모델의 품질은 <strong>퍼플렉시티</strong>. 를 사용해 정의할 수 있습니다. 이는 작업별 데이터 세트 없이도 모델 품질을 측정할 수 있는 내재적 지표입니다. 다음 개념에 기반합니다: *문장의 확률* - 모델은 실제일 가능성이 높은 문장에 높은 확률을 부여합니다 ((즉, 모델은 <strong>당황하지</strong> 않으며), 의미가 잘 통하지 않는 문장에는 낮은 확률을 부여합니다 (예를 들어 *그것은 무엇을 할 수 있나요?*). 모델에 실제 텍스트 말뭉치의 문장을 입력하면 높은 확률과 낮은 <strong>퍼플렉시티</strong>. 를 기대할 수 있습니다. 수학적으로는 테스트 세트의 역확률을 정규화한 값으로 정의됩니다:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**다음을 사용해 텍스트 생성을 실험해 볼 수 있습니다: [Write With Transformer, 이전 GPT-2 모델을 실행하는 Hugging Face 데모](https://transformer.huggingface.co/doc/gpt2-large)**. 이전 버전의 데모이므로 느리거나 때때로 사용할 수 없을 수 있습니다. 이 편집기에서 텍스트를 입력하기 시작한 다음 **[TAB]** 키를 누르면 여러 가지 이어쓰기 옵션이 표시됩니다. 옵션이 너무 짧거나 마음에 들지 않으면 [TAB] 키를 다시 누르세요. 더 긴 텍스트를 포함해 다른 옵션이 표시됩니다.

## GPT는 모델 계열입니다

GPT는 단일 모델이 아니라, 다음에서 개발하고 학습시킨 모델 모음입니다: [OpenAI](https://openai.com). 

다음은 역사적인 사례 세 가지입니다. 이 사례들은 모델 계열의 발전 과정을 보여 주며, 오늘날 사용할 모델을 추천하는 것은 아닙니다:

| [GPT-2](https://openai.com/index/better-language-models/) (2019년 발표) | [GPT-3](https://arxiv.org/abs/2005.14165) (2020년 설명) | [GPT-4](https://arxiv.org/abs/2303.08774) (2023년 보고) |
| -- | -- | -- |
| 매개변수가 15억 개이며, 웹 페이지 800만 개로 이루어진 데이터 세트를 사용해 학습한 대규모 트랜스포머 기반 언어 모델입니다. | 자기회귀 언어 모델 (앞선 단어들을 바탕으로 다음 단어를 하나씩 예측합니다) 매개변수는 1,750억 개입니다. | 이미지와 텍스트 입력을 받아 텍스트를 출력하는 멀티모달 모델입니다. 기술 보고서에는 모델 크기가 공개되어 있지 않습니다. |

수치는 링크된 발표 자료, 논문 및 보고서에서 가져왔습니다. GPT-4 보고서에는 모델 크기가 제시되어 있지 않으므로, GPT-4의 매개변수 수라고 인용된 내용은 검증되지 않은 것으로 간주하세요.

## 로컬에서 모델 실행하기 또는 호스팅 배포 호출하기

언어 모델을 사용하는 방법에는 두 가지가 있습니다:

* **로컬 모델**: 모델이 사용자의 컴퓨터에서 실행됩니다. 이 강의의 [예제 노트북](GPT-PyTorch.ipynb) 은 이 방식을 사용합니다. 다음을 다운로드합니다: [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), 소규모 오픈 모델 (매개변수 3억 6,200만 개, Apache-2.0 라이선스) 텍스트의 다음 단어를 예측하도록 학습된 이 모델을 Hugging Face `transformers` 라이브러리를 사용해 실행합니다. 원래 OpenAI GPT인 ("GPT-1", 2018년) 은 역사적으로 출발점이 된 모델이지만, 노트북의 프롬프트를 따라가기에는 너무 작습니다. Azure 계정, 구독 또는 API 키는 필요하지 않습니다.
* **호스팅 모델**: 클라우드 서비스가 모델을 대신 실행합니다. Microsoft Foundry에서는 사용자의 <em>배포</em> ((이름이 지정된 모델 엔드포인트)) 에서 모델을 만들고 이름으로 호출할 수 있습니다. 이 방식은 선택 사항이며 Azure 구독이 필요하고 비용이 발생할 수 있습니다. 서비스는 모델을 다음에 명시된 [지원 종료 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)에 따라 사용 중단하므로, 논문이나 오래된 튜토리얼에서 읽은 모델이 더 이상 제공되지 않을 수 있습니다. 배포에서 사용하는 모델과 버전, 그리고 지원 종료 시점을 확인하세요.

선택 사항: 다음을 사용해 컴퓨터에서 소규모 모델을 실행하거나 [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)을 사용하거나, 다음을 통해 호스팅 배포를 사용해 보세요: [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## 프롬프트 엔지니어링

GPT는 언어와 코드를 이해하도록 방대한 양의 데이터로 학습되었기 때문에 입력에 대한 응답을 출력합니다 (프롬프트). 프롬프트는 GPT에 입력하는 내용 또는 질의로, 수행할 작업에 대한 지침을 모델에 제공합니다. 원하는 결과를 얻으려면 적절한 단어, 형식, 구문 또는 기호를 선택해 가장 효과적인 프롬프트를 작성해야 합니다. 이 접근 방식을 [프롬프트 엔지니어링](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[이 문서](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) 에서 프롬프트 엔지니어링에 관한 자세한 내용을 확인할 수 있습니다.

## ✍️ 예제 노트북: [GPT 스타일 모델 사용해 보기](GPT-PyTorch.ipynb)

다음 노트북에서 학습을 이어가세요:

* [소규모 GPT 스타일 모델과 Hugging Face Transformers를 사용한 텍스트 생성](GPT-PyTorch.ipynb)

## 결론

새로운 범용 사전 학습 언어 모델은 언어 구조를 모델링할 뿐만 아니라 방대한 자연어 데이터도 포함합니다. 따라서 제로샷 또는 퓨샷 설정에서 일부 NLP 작업을 효과적으로 해결하는 데 사용할 수 있습니다.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->