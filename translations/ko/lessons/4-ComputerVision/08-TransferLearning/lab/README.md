# 전이 학습을 사용한 Oxford 반려동물 분류

실습 과제 출처: [AI for Beginners 커리큘럼](https://github.com/microsoft/ai-for-beginners).

## 과제

모든 반려동물을 목록화하는 반려동물 보육원용 애플리케이션을 개발해야 한다고 상상해 보세요. 이러한 애플리케이션의 유용한 기능 중 하나는 사진에서 품종을 자동으로 알아내는 것입니다. 이 과제에서는 [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) 반려동물 데이터 세트에서 가져온 실제 반려동물 이미지를 분류하는 데 전이 학습을 사용합니다.

## 데이터 세트

원본 [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) 반려동물 데이터 세트를 사용할 것입니다. 이 데이터 세트에는 개와 고양이의 서로 다른 품종 37종이 포함되어 있습니다.

데이터 세트를 다운로드하려면 다음 코드 조각을 사용하세요:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## 노트북 시작하기

다음을 열어 실습을 시작하세요: [OxfordPets.ipynb](OxfordPets.ipynb)

## 핵심 요점

전이 학습과 사전 학습된 네트워크를 사용하면 실제 이미지 분류 문제를 비교적 쉽게 해결할 수 있습니다. 그러나 사전 학습된 네트워크는 비슷한 종류의 이미지에서 잘 작동하며, 매우 다른 이미지를 분류하기 시작하면 (예: 의료 이미지), 훨씬 더 나쁜 결과를 얻을 가능성이 큽니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->