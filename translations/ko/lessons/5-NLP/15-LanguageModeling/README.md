# 언어 모델링

Word2Vec 및 GloVe와 같은 의미 임베딩은 사실 **언어 모델링** —어떤 방식으로든 다음을 수행하는 모델을 만드는 것 <em>이해</em> (또는 <em>표현</em>) 언어의 본질을.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/29)

언어 모델링의 핵심 아이디어는 레이블이 없는 데이터 세트로 비지도 방식으로 모델을 학습시키는 것입니다. 레이블이 없는 텍스트는 방대한 양을 구할 수 있지만, 레이블이 있는 텍스트의 양은 레이블 지정에 들일 수 있는 노력에 따라 제한되기 때문에 이는 중요합니다. 대부분의 경우 다음과 같은 언어 모델을 만들 수 있습니다. **누락된 단어를 예측하는** 텍스트 모델. 텍스트에서 임의의 단어를 마스킹한 뒤 이를 학습 샘플로 사용하면 되므로 간단합니다.

## 임베딩 학습

앞선 예시에서는 사전 학습된 의미 임베딩을 사용했지만, 이러한 임베딩을 어떻게 학습할 수 있는지 살펴보는 것도 흥미롭습니다. 사용할 수 있는 아이디어는 몇 가지가 있습니다:

* **N-그램** 언어 모델링: 이전 N개의 토큰을 보고 토큰을 예측합니다 (N-그램)
* **연속 단어 가방** (CBoW): 가운데 토큰을 예측합니다 $W_0$ 토큰 시퀀스에서 $W_{-N}$, ..., $W_N$.
* **Skip-gram**, 여기서는 주변 토큰들의 집합을 예측합니다 {$W_{-N},\점, W_{-1}, W_1,\점, W_N$} 가운데 토큰을 기준으로 $W_0$.

![단어를 벡터로 변환하는 논문의 이미지](../../../../../translated_images/ko/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> 이미지 출처: [이 논문](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ 예제 노트북: CBoW 모델 학습

다음 노트북에서 학습을 계속해 보세요:

* [TensorFlow로 CBoW Word2Vec 학습하기](CBoW-TF.ipynb)
* [PyTorch로 CBoW Word2Vec 학습하기](CBoW-PyTorch.ipynb)

## Gensim으로 Word2Vec 및 FastText 학습하기

직접 학습 루프를 작성한 뒤에는, 학습 루프를 대신 처리해 주는 라이브러리를 사용해 보세요. [Gensim으로 Word2Vec 및 FastText 학습하기](Embeddings-Gensim.ipynb), 원래 @pravin-python이 기여한 이 노트북은 AG News에서 CBoW, skip-gram 및 FastText 임베딩을 학습합니다. 유사한 단어를 살펴보고, 벡터를 시각화하고, 저장 및 다시 불러오며, 뉴스 분류기에서 고정 임베딩과 미세 조정 임베딩을 비교합니다.

Python 3.11 또는 3.12와 Gensim 4.4.0을 사용하세요. 이 노트북의 [requirements](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) 를 별도의 환경에 설치하세요. 이 파일은 NumPy 1.26.4와 SciPy 1.17.1을 함께 사용합니다. 2026-12-12에 Linux Docker에서 CPU 전체를 사용해 실행한 결과, Python 3.11.18에서는 143초, Python 3.12.16에서는 151초가 걸렸습니다. CPU 4개 제한과 기본 데이터 및 학습 설정을 사용했습니다. 이는 측정 결과이지 시간 제한은 아니며, 다른 컴퓨터에서는 더 오래 걸릴 수 있습니다. 이 노트북에서는 알려진 단어가 없는 문서를 처리하는 방법도 설명합니다.

## 결론

이전 강의에서는 단어 임베딩이 마법처럼 작동하는 것을 살펴보았습니다! 이제 단어 임베딩을 학습하는 일이 그리 복잡하지 않다는 것을 알았으므로, 필요하다면 특정 도메인 텍스트에 맞는 단어 임베딩을 직접 학습할 수 있습니다. 

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## 복습 및 자기 학습

* [언어 모델링에 관한 PyTorch 공식 튜토리얼](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Word2Vec 모델 학습에 관한 TensorFlow 공식 튜토리얼](https://www.TensorFlow.org/tutorials/text/word2vec).
* 다음 [Gensim Word2Vec 문서](https://radimrehurek.com/gensim/models/word2vec.html) 에서 라이브러리의 학습 매개변수를 확인하세요.

## 🚀 [과제: Skip-Gram 모델 학습](lab/README.md)

실습에서는 이번 강의의 코드를 수정하여 CBoW 대신 skip-gram 모델을 학습해 봅니다. [자세한 내용 읽기](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->