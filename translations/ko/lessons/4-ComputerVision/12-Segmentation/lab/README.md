# 인체 분할

실습 과제 출처: [초보자를 위한 AI 커리큘럼](https://github.com/microsoft/ai-for-beginners).

## 과제

예를 들어 일기예보와 같은 영상 제작에서는 카메라로 촬영한 사람 이미지를 잘라 내어 다른 영상 위에 배치해야 하는 경우가 많습니다. 이는 일반적으로 **크로마 키** 기법을 사용해 사람을 단색 배경 앞에서 촬영한 뒤 배경을 제거합니다. 이 실습에서는 사람의 실루엣을 분할하는 신경망 모델을 학습시킵니다.

## 데이터셋

다음 데이터셋을 사용합니다: [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) Kaggle에서 제공합니다. Kaggle에서 데이터셋을 수동으로 다운로드하세요.

## 시작 노트북

다음 파일을 열어 실습을 시작하세요: [BodySegmentation.ipynb](BodySegmentation.ipynb)

## 핵심 내용

인체 분할은 사람 이미지로 수행할 수 있는 일반적인 작업 중 하나입니다. 그 밖의 중요한 작업으로는 **골격 감지** 및 **자세 추정**. 이러한 작업을 구현하는 방법을 알아보려면 [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) 라이브러리를 살펴보세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->