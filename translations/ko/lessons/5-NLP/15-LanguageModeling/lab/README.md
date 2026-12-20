# Skip-Gram 모델 학습

다음에서 제공하는 실습 과제: [초보자를 위한 AI 교육과정](https://github.com/microsoft/ai-for-beginners).

## 과제

이 실습에서는 Skip-Gram 기법을 사용해 Word2Vec 모델을 학습해 봅니다. 임베딩이 포함된 네트워크를 학습시켜 다음과 같은 폭의 Skip-Gram 윈도우에서 주변 단어를 예측하세요. $N$개 토큰 폭의 Skip-Gram 윈도우입니다. 이때 다음을 사용할 수 있습니다. [이 강의의 코드](../CBoW-TF.ipynb)를 약간 수정하면 됩니다.

## 데이터 세트

어떤 책이든 사용해도 좋습니다. 다음에서 무료 텍스트를 많이 찾을 수 있습니다. [구텐베르크 프로젝트](https://www.gutenberg.org/)예를 들어, 다음은 [이상한 나라의 앨리스](https://www.gutenberg.org/files/11/11-0.txt)) 루이스 캐럴의 작품으로 연결되는 직접 링크입니다. 또는 다음 코드를 사용해 셰익스피어의 희곡을 가져와도 됩니다.

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## 탐구해 보기!

시간이 있고 주제를 더 깊이 알아보고 싶다면, 다음 몇 가지를 탐구해 보세요.

* 임베딩 크기는 결과에 어떤 영향을 미칠까요?
* 텍스트 스타일에 따라 결과는 어떻게 달라질까요?
* 서로 매우 다른 유형의 단어와 그 동의어를 몇 가지 골라 벡터 표현을 구한 다음, PCA를 적용해 차원을 2로 줄이고 2D 공간에 표시해 보세요. 어떤 패턴이 보이나요?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->