# 멀티모달 네트워크

Transformer 모델이 NLP 작업을 해결하는 데 성공한 뒤, 비슷한 아키텍처가 컴퓨터 비전에도 적용되었습니다. 멀티모달 모델은 이미지와 텍스트처럼 서로 다른 종류의 데이터를 결합합니다. 이 단원에서는 이미지와 텍스트를 대응시키는 CLIP과 텍스트로부터 이미지를 생성하는 생성 모델 DALL·E를 소개합니다. (현재는 폐기되어 역사적 참고용으로만 제공되는 모델) 그리고 이를 대체한 호스팅 텍스트-이미지 모델을 살펴봅니다.

## 대조적 언어-이미지 사전 학습 (CLIP)

CLIP의 핵심 아이디어는 텍스트 프롬프트와 이미지를 비교하여 이미지가 프롬프트에 얼마나 잘 부합하는지 판단하는 것입니다.

![CLIP은 짝을 이룬 표현을 비교하기 위해 이미지 인코더와 텍스트 인코더를 따로 사용합니다](../../../../../translated_images/ko/clip-arch.b3dbf20b4e8ed8be.webp)

> *이미지 출처: [OpenAI의 CLIP 블로그 게시물](https://openai.com/index/clip/)*

이 모델은 인터넷에서 얻은 이미지와 해당 이미지의 캡션으로 학습됩니다. 각 배치에서 다음과 같은 N개의 (이미지와 텍스트 쌍)을 가져와 벡터 표현 I<sub>1</sub>부터 I<sub>N</sub> / 와 T<sub>1</sub>부터 T<sub>N</sub>로 변환합니다. 그런 다음 이 표현들을 서로 대응시킵니다. 손실 함수는 한 쌍에 해당하는 벡터 (예: I<sub>i</sub> 와 T<sub>i</sub>)사이의 코사인 유사도를 최대화하고, 다른 모든 쌍 사이의 코사인 유사도는 최소화하도록 정의됩니다. 그래서 이 접근 방식을 <strong>대조적</strong>.

CLIP 모델과 라이브러리는 다음에서 이용할 수 있습니다. [OpenAI의 GitHub 저장소](https://github.com/openai/CLIP)이 접근 방식은 [OpenAI의 CLIP 블로그 게시물](https://openai.com/index/clip/)에서 설명하며, 논문 [자연어 감독을 통한 전이 가능한 시각 모델 학습](https://arxiv.org/pdf/2103.00020.pdf).

모델을 사전 학습한 후에는 이미지와 텍스트 프롬프트를 입력해 유사도 점수를 얻을 수 있습니다. 점수에 softmax를 적용하면 제공된 후보들 사이의 상대적 값이 산출되며, 설명이 참일 확률이 보정되어 산출되는 것은 아닙니다. 점수와 예측 결과는 선택한 프롬프트와 대안에 따라 달라집니다. CLIP은 다음과 같은 여러 작업에 사용할 수 있습니다.

**이미지 분류**

예를 들어 이미지들을 고양이, 개, 사람으로 분류한다고 가정해 봅시다. 이 경우 모델에 이미지와 다음과 같은 텍스트 프롬프트를 입력할 수 있습니다.: "*고양이 사진*", "*개 사진*", "*사람 사진*". 유사도 점수가 가장 높은 프롬프트를 선택합니다. 단, 정답에 해당하는 설명이 선택지에 없을 수도 있다는 점을 기억하세요.

![동일한 CLIP 다이어그램: 각 이미지를 격자의 모든 텍스트 프롬프트와 비교해 점수를 매기며, 분류 시 이미지 행에서 가장 높은 점수를 선택합니다](../../../../../translated_images/ko/clip-class.3af42ef0b2b19369.webp)

> *이미지 출처: [OpenAI의 CLIP 블로그 게시물](https://openai.com/index/clip/)*

**텍스트 기반 이미지 검색**

반대 방향으로도 사용할 수 있습니다. 이미지 모음이 있다면 이 이미지 모음과 텍스트 프롬프트를 모델에 전달하여 해당 프롬프트와 가장 유사한 이미지를 찾을 수 있습니다.

## ✍️ 예: [이미지 분류 및 이미지 검색에 CLIP 사용하기](Clip.ipynb)

다음 파일을 열어 [Clip.ipynb](Clip.ipynb) CLIP의 작동 방식을 확인하세요.

## VQGAN+CLIP을 이용한 이미지 생성

CLIP은 텍스트 프롬프트로부터 **이미지를 생성** 하는 데에도 사용할 수 있습니다. 이를 위해서는 벡터 입력을 바탕으로 이미지를 생성할 수 있는 **생성 모델** 이 필요합니다. 이러한 모델 중 하나를 [VQGAN](https://compvis.github.io/taming-transformers/) (벡터 양자화 GAN).

VQGAN 방식은 합성곱 이미지 인코더 및 디코더와 학습된 <strong>코드북</strong>, 을 결합합니다. 코드북은 재사용 가능한 이미지 조각의 모음입니다. 학습 중에는 패치 기반 <strong>판별기</strong> 가 디코더가 사실적인 세부 묘사를 생성하도록 돕습니다. 판별기는 이미지의 각 패치가 실제처럼 보이는지 판단하는 네트워크입니다. 그런 다음 자기회귀 Transformer가 코드북 항목의 시퀀스를 예측하도록 학습되며, 이것이 원 논문에서 새로운 이미지를 생성하는 방식입니다. 별도의 CLIP 유도 최적화는 이 Transformer에서 샘플링하지 않고 디코더를 사용할 수 있습니다.

VQGAN에 대한 자세한 내용은 [Taming Transformers](https://compvis.github.io/taming-transformers/) 웹사이트에서 확인하세요.

VQGAN이나 기존 GAN 모두 모든 입력에 대해 일관성 있는 이미지를 보장하지는 않습니다. CLIP 유도 방식은 결과가 텍스트 설명과 일치한다고 보장하지 않으면서도, 텍스트 설명에 맞춰 생성을 유도할 수 있습니다.

![생성기가 이미지를 만들고 CLIP은 그 이미지를 텍스트 프롬프트와 비교합니다. 이 비교 결과에 따라 최적화가 진행됩니다](../../../../../translated_images/ko/vqgan.5027fe05051dfa31.webp)

텍스트 프롬프트에 해당하는 이미지를 생성하려면 먼저 무작위 인코딩 벡터를 VQGAN에 전달해 이미지를 만듭니다. 그런 다음 CLIP을 사용해 이미지가 텍스트 프롬프트에 얼마나 잘 부합하는지 나타내는 손실 함수를 구합니다. 목표는 역전파를 사용해 입력 벡터의 매개변수를 조정하면서 이 손실을 최소화하는 것입니다.

VQGAN+CLIP을 구현한 라이브러리로는 [Pixray](https://github.com/pixray/pixray)가 있습니다. 기본 브랜치는 2022년 이후 변경되지 않았으므로, 새로 사용을 시작할 도구라기보다 과거의 예시로 다루세요.

![Pixray로 생성한 이미지](../../../../../translated_images/ko/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Pixray로 생성한 이미지](../../../../../translated_images/ko/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Pixray로 생성한 이미지](../../../../../translated_images/ko/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
다음 프롬프트로 생성한 이미지 *책을 든 젊은 남성 문학 교사의 수채화 클로즈업 초상화* | 다음 프롬프트로 생성한 이미지 *컴퓨터와 함께 있는 젊은 여성 컴퓨터 과학 교사의 유화 클로즈업 초상화* | 다음 프롬프트로 생성한 이미지 *칠판 앞에 선 나이 든 남성 수학 교사의 유화 클로즈업 초상화*

> 이미지 출처: **Artificial Teachers** 컬렉션, 제작자 [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (폐기됨) 그리고 이를 대체한 모델

DALL·E는 OpenAI가 처음으로 널리 알려지게 한 텍스트-이미지 모델 제품군입니다. 현재는 <strong>폐기되어</strong>, 더 이상 실행할 수 없습니다. 그래도 두 버전이 서로 다른 아이디어를 사용했으므로 역사적 맥락에서 알아둘 가치가 있습니다.

* **DALL·E 1** ([발표 자료](https://openai.com/index/dall-e/)) 는 매개변수가 120억 개에 달하는 GPT-3 버전이었습니다. 텍스트와 이미지를 하나의 토큰 스트림으로 읽었기 때문에 텍스트 프롬프트 뒤에 이미지 토큰을 이어 생성할 수 있었습니다.
* **DALL·E 2** ([발표 자료](https://openai.com/index/dall-e-2/)) 는 하나의 토큰 스트림 대신 CLIP 이미지 임베딩으로 유도되는 **확산 모델** 을 사용했습니다. 확산 모델은 무작위 노이즈에서 시작해 이를 단계적으로 제거합니다. 자세한 내용은 [저자들의 연구 설명](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI의 [지원 종료 페이지](https://developers.openai.com/api/docs/deprecations) (를 2026-12-11에 확인한 내용에 따르면,) 다음 모델이 안내되어 있으며 `dall-e-2` 또한 `dall-e-3` 2026년 5월 12일 종료 예정일과 대체 모델인 이미지 생성 가이드를 안내합니다. Microsoft Learn의 [Azure에서 직접 판매하는 모델 목록](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (을 2026-12-11에 확인한 결과) 에는 더 이상 DALL·E 모델이 없습니다. DALL·E 1의 제공이 언제 중단되었는지는 확인할 수 없었습니다.

### 오늘날의 텍스트-이미지 모델

Microsoft Foundry에서 텍스트-이미지 모델은 현재 주로 두 가지 제품군에서 제공됩니다. OpenAI의 **gpt-image** 모델과 Microsoft의 **MAI-Image** 모델입니다. 위의 Learn 페이지에는 gpt-image 모델이 나열되어 있으며, 선택 사항인 [MAI 이미지 모델 실습](../../4-ComputerVision/X1-MAIVision/README.md) 에서는 MAI-Image API를 사용합니다.

이 모델들은 2021년과 2022년의 접근 방식과 어떻게 다를까요? DALL·E 2의 기반 아이디어인 확산 방식은 이제 이미지 생성 모델의 일반적인 기반이며, Microsoft는 MAI-Image 2.7이 확산 기반이라고 [모델 카드](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (에서 설명합니다. 확인한 PDF의 날짜는 2026년 11월입니다)gpt-image 모델에 대해서는 이에 상응하는 아키텍처 설명을 찾지 못했으므로, 이 모델에 대해서는 어떤 주장도 하지 않습니다. 실용적인 차이점 두 가지는 쉽게 확인할 수 있습니다. 현재 모델은 사용자가 제공한 이미지를 <strong>편집</strong> 할 수도 있으며, 직접 모델을 실행하는 대신 자체 배포를 통해 호스팅 서비스로 호출합니다.

모델 이름과 날짜는 빠르게 바뀌므로 이 표는 특정 시점의 현황일 뿐 권장 사항이 아닙니다. 모델을 사용하기 전에 [Foundry 모델 지원 종료 일정](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 을 확인하세요.

**2026년 12월 기준 이미지 모델** (Microsoft Learn, 2026-12-11 확인)

| 모델 | 단계 | 지원 종료일 |
|---|---|---|
| gpt-image-1 | 미리 보기 | 2026-10-28 (이미 지원 종료) |
| gpt-image-1-mini | 일반 공급 | 2027-04-07 |
| gpt-image-1.5 | 일반 공급 | 2027-06-16 |
| gpt-image-2 | 일반 공급 | 2027-10-21 |
| gpt-image-2.5-flare | 일반 공급 | 2027-09-09 |
| gpt-image-2.5-sunburst | 일반 공급 | 2027-09-09 |
| MAI-Image-2.6 및 2.6-Flash | 지원 종료 일정에서는 일반 공급, 모델 페이지에서는 미리 보기 | 2027-05-01 |
| MAI-Image-2.7 및 2.7-Flash | 미리 보기 | 목록에 없음 |

OpenAI 자체 API의 날짜는 Azure의 날짜와 다를 수 있습니다. 예를 들어 OpenAI의 지원 종료 페이지에는 `gpt-image-2` 종료일이 2027년 2월 10일로 기재되어 있으며, 이는 위의 Azure 날짜보다 빠릅니다. 사용할 플랫폼의 정보를 항상 확인하세요. 또한 모든 모델을 신규 사용자가 사용할 수 있는지, 또는 등록이 필요한지도 확인할 수 없었습니다. Microsoft의 [제한된 액세스 페이지](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) 에 따르면 제한된 액세스로 표시된 모델만 등록이 필요합니다.

### 텍스트-비디오

모델은 텍스트로부터 짧은 동영상도 생성할 수 있습니다. OpenAI의 Sora가 가장 잘 알려져 있습니다. OpenAI의 [도움말 문서](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (를 2026-12-11에 확인한 내용에 따르면, Sora 웹 및 앱 서비스는 2026년 4월 26일, Sora API는 2026년 9월 24일에 중단되었습니다. 동일한 지원 종료 페이지에는) 도 대체 모델 없이 종료된다고 나와 있습니다. 그러나 같은 날 Microsoft Learn의 모델 페이지에는 `sora-2` 가 여전히 "미리 보기"로 표시되어 있었고, Azure에서의 종료 날짜는 확인할 수 없었습니다. 출처마다 내용이 다르므로 이 단원에서는 동영상 모델을 사용하거나 추천하지 않습니다. `sora-2` 2023년의 이미지

## 이 세 이미지는 현재 지원이 종료된 DALL·E 2로 2023년 6월에 만들었습니다. 당시 이미지 생성 모델이 할 수 있었던 일을 보여줍니다. 이 실험을 다시 해보고 싶다면 현재 모델을 사용하세요.

책을 든 젊은 남성 문학 교사의 수채화 클로즈업 초상화

![컴퓨터와 함께 있는 젊은 여성 컴퓨터 과학 교사의 유화 클로즈업 초상화](../../../../../translated_images/ko/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![칠판 앞에 서 있는 나이 든 남성 수학 교사의 유화 초상화](../../../../../translated_images/ko/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![2023년 6월, DALL·E 2](../../../../../translated_images/ko/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
지원 종료 (. 프롬프트:)책을 든 젊은 남성 문학 교사의 수채화 클로즈업 초상화 *2023년 6월, DALL·E 2* | 지원 종료 (. 프롬프트:)컴퓨터와 함께 있는 젊은 여성 컴퓨터 과학 교사의 유화 클로즈업 초상화 *2023년 6월, DALL·E 2* | 지원 종료 (. 프롬프트:)칠판 앞에 있는 나이 든 남성 수학 교사의 유화 클로즈업 초상화 *생성된 이미지에는 학습 데이터의 편향이 반영되거나 사람과 세부 사항이 잘못 묘사될 수 있습니다. 의도한 용도에 맞는 결과물인지 평가하고, 이미지가 AI로 생성되었음을 알리며, 생성된 콘텐츠를 증거로 취급하지 마세요.*

호스팅 텍스트-이미지 모델 사용해 보기

## 현재 호스팅 모델로 이미지를 생성하고 편집해 보고 싶다면 선택 사항인

MAI 이미지 모델 실습 [을 참고하세요. Azure 계정이 필요하고 이미지당 비용이 발생하며, 2026-12-11에 한 모델을 실시간으로 테스트했습니다.](../../4-ComputerVision/X1-MAIVision/README.md)참고 자료

## VQGAN 논문:

* 고해상도 이미지 합성을 위한 Taming Transformers [CLIP 논문:](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* 자연어 감독을 통한 전이 가능한 시각 모델 학습 [자연어 감독을 통한 전이 가능한 시각 모델 학습](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->