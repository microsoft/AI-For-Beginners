# 오토인코더

CNN을 학습시킬 때 문제 중 하나는 레이블이 지정된 데이터가 많이 필요하다는 것입니다. 이미지 분류의 경우 이미지를 여러 클래스로 나누어야 하며, 이를 위해 수작업이 필요합니다.

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/17)

하지만 레이블이 지정되지 않은 원시 (레이블이 지정되지 않은) 데이터를 CNN 특징 추출기 학습에 사용하고 싶을 수 있습니다. 이를 **자기 지도 학습**. 이라고 합니다. 레이블 대신 학습 이미지를 네트워크의 입력과 출력으로 모두 사용합니다. 핵심 아이디어는 <strong>오토인코더</strong> 의 경우 **인코더 네트워크** 가 입력 이미지를 어떤 **잠재 공간** (일반적으로 더 작은 크기의 벡터)으로 변환하고, 이어서 **디코더 네트워크**, 가 원본 이미지를 재구성하는 것입니다.

> ✅ [오토인코더](https://wikipedia.org/wiki/Autoencoder) 는 “레이블이 지정되지 않은 데이터의 효율적인 인코딩을 학습하는 데 사용되는 인공 신경망의 한 종류”입니다.

정확한 재구성을 위해 원본 이미지의 정보를 최대한 많이 포착하도록 오토인코더를 학습시키므로, 네트워크는 의미를 포착할 수 있는 입력 이미지의 최적 <strong>임베딩</strong> 을 찾으려고 합니다.

![오토인코더 다이어그램](../../../../../translated_images/ko/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> 이미지 출처: [Keras 블로그](https://blog.keras.io/building-autoencoders-in-keras.html)

## 오토인코더 사용 사례

원본 이미지를 재구성하는 것 자체는 유용해 보이지 않을 수 있지만, 오토인코더가 특히 유용한 몇 가지 사례가 있습니다.

* **시각화를 위해 이미지 차원 축소** 또는 **이미지 임베딩 학습**. 오토인코더는 이미지의 공간적 특성과 계층적 특징을 고려하기 때문에 일반적으로 PCA보다 더 나은 결과를 제공합니다.
* **노이즈 제거**, 즉, 이미지에서 노이즈를 제거합니다. 노이즈에는 쓸모없는 정보가 많이 들어 있으므로 오토인코더는 비교적 작은 잠재 공간에 이를 모두 맞출 수 없고, 이미지의 중요한 부분만 포착합니다. 노이즈 제거기를 학습할 때는 원본 이미지로 시작하고, 인위적으로 노이즈를 추가한 이미지를 오토인코더의 입력으로 사용합니다.
* <strong>초해상도</strong>, 이미지 해상도를 높입니다. 고해상도 이미지로 시작하고, 해상도를 낮춘 이미지를 오토인코더의 입력으로 사용합니다.
* **생성 모델**. 오토인코더를 학습시키고 나면 디코더 부분을 사용해 임의의 잠재 벡터로부터 새로운 객체를 만들 수 있습니다.

## 변분 오토인코더 (VAE)

기존 오토인코더는 입력 데이터의 차원을 어떤 방식으로든 줄여 입력 이미지의 중요한 특징을 찾아냅니다. 하지만 잠재 벡터는 종종 별다른 의미를 갖지 않습니다. 다시 말해 MNIST 데이터셋을 예로 들면, 서로 다른 잠재 벡터가 어떤 숫자에 해당하는지 알아내는 일은 쉽지 않습니다. 가까운 잠재 벡터가 반드시 같은 숫자에 대응하는 것은 아니기 때문입니다.

반면 <em>생성</em> 모델을 학습시킬 때는 잠재 공간을 어느 정도 이해하는 편이 좋습니다. 이러한 생각에서 **변분 오토인코더** (VAE).

VAE는 다음을 학습하는 오토인코더입니다. *통계적 분포* 잠재 매개변수의 이른바 **잠재 분포**. 예를 들어 잠재 벡터가 평균 z<sub>평균</sub> 와 표준편차 z<sub>시그마</sub> (를 갖는 정규 분포를 따르도록 하고 싶을 수 있습니다. 평균과 표준편차는 모두 d차원의 벡터입니다.)VAE의 인코더는 이러한 매개변수를 예측하는 법을 학습하고, 디코더는 이 분포에서 임의의 벡터를 뽑아 객체를 재구성합니다.

요약하면 다음과 같습니다.

 * 입력 벡터로부터 다음을 예측합니다. `z_mean` 그리고 `z_log_sigma` (표준편차 자체를 예측하는 대신 그 로그값을 예측합니다.)
 * 다음 분포에서 벡터 `sample` N(z<sub>평균</sub>, exp(z<sub>로그\_시그마</sub>))
 * 디코더는 다음을 입력 벡터로 사용해 원본 이미지를 디코딩합니다. `sample` 을

 <img src="../../../../../translated_images/ko/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> 이미지 출처: [이 블로그 게시물](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) Isaak Dykeman 작성

변분 오토인코더는 두 부분으로 구성된 복잡한 손실 함수를 사용합니다.

* **재구성 손실** 은 재구성한 이미지가 대상 이미지와 얼마나 비슷한지를 나타내는 손실 함수 (로, 평균 제곱 오차(MSE) 등을 사용할 수 있습니다). 일반 오토인코더에서 사용하는 손실 함수와 같습니다.
* **KL 손실**, 은 잠재 변수 분포가 정규 분포에 가깝게 유지되도록 합니다. 이는 다음 개념을 바탕으로 합니다. [쿨백-라이블러 발산](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) 은 두 통계 분포가 얼마나 비슷한지 추정하는 척도입니다.

VAE의 중요한 장점 중 하나는 잠재 벡터를 어떤 분포에서 추출할지 알고 있으므로 새로운 이미지를 비교적 쉽게 생성할 수 있다는 점입니다. 예를 들어 MNIST에 대해 2D 잠재 벡터를 사용하는 VAE를 학습시키면, 잠재 벡터의 성분을 바꾸어 서로 다른 숫자를 얻을 수 있습니다.

<img alt="vaemnist" src="../../../../../translated_images/ko/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> 이미지 작성자: [Dmitry Soshnikov](http://soshnikov.com)

잠재 매개변수 공간의 서로 다른 부분에서 잠재 벡터를 추출하기 시작하면 이미지가 서로 섞이는 모습을 확인할 수 있습니다. 이 공간을 2D로 시각화할 수도 있습니다.

<img alt="vaemnist cluster" src="../../../../../translated_images/ko/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> 이미지 작성자: [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ 연습: 오토인코더

다음 관련 노트북에서 오토인코더에 대해 자세히 알아보세요.

* [TensorFlow의 오토인코더](AutoencodersTF.ipynb)
* [PyTorch의 오토인코더](AutoEncodersPyTorch.ipynb)

TensorFlow 노트북의 VAE 섹션은 레거시 그래프 모드 API를 사용하므로 Keras 3와 호환되지 않습니다. 현재 구현을 보려면 다음을 사용하세요. [Keras VAE 예제](https://keras.io/examples/generative/vae/).

## 오토인코더의 속성

* **데이터 특화** — 학습에 사용한 이미지 유형에서만 잘 작동합니다. 예를 들어 꽃 이미지로 초해상도 네트워크를 학습시키면 인물 사진에서는 잘 작동하지 않습니다. 학습 데이터셋에서 학습한 특징의 세부 정보를 활용해 네트워크가 이미지의 해상도를 높일 수 있기 때문입니다.
* **손실이 있음** — 재구성된 이미지는 원본 이미지와 같지 않습니다. 손실의 특성은 학습 중 사용한 *손실 함수* 에 따라 결정됩니다.
* 레이블이 지정되지 않은 **데이터에서 작동**

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## 결론

이번 강의에서는 AI 연구자가 사용할 수 있는 다양한 유형의 오토인코더에 대해 배웠습니다. 오토인코더를 만들고 이를 사용해 이미지를 재구성하는 방법을 배웠습니다. 또한 VAE와 이를 사용해 새 이미지를 생성하는 방법도 배웠습니다.

## 🚀 도전 과제

이번 강의에서는 이미지에 오토인코더를 사용하는 방법을 배웠습니다. 오토인코더는 음악에도 사용할 수 있습니다! Magenta 프로젝트의 [MusicVAE](https://magenta.tensorflow.org/music-vae) 프로젝트를 확인해 보세요. 이 프로젝트는 오토인코더를 사용해 음악을 재구성하는 방법을 학습합니다. 이 라이브러리로 [실험](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) 을 진행해 무엇을 만들 수 있는지 알아보세요.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## 복습 및 자기 학습

참고 자료로 다음 리소스에서 오토인코더에 대해 더 알아보세요.

* [Keras로 오토인코더 만들기](https://blog.keras.io/building-autoencoders-in-keras.html)
* [NeuroHive 블로그 게시물](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [변분 오토인코더 설명](https://kvfrans.com/variational-autoencoders-explained/)
* [조건부 변분 오토인코더](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## 과제

의 마지막 부분에서 [TensorFlow를 사용하는 이 노트북](AutoencodersTF.ipynb)에 있는 'task'를 찾아 과제로 수행하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->