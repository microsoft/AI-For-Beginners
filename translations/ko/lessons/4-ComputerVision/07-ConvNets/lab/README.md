# 반려동물 얼굴 분류

다음 과제 [초보자를 위한 AI 커리큘럼](https://github.com/microsoft/ai-for-beginners).

## 과제

모든 반려동물을 목록화하는 반려동물 보육 시설용 애플리케이션을 개발해야 한다고 상상해 보세요. 이러한 애플리케이션의 훌륭한 기능 중 하나는 사진에서 품종을 자동으로 알아내는 것입니다. 이는 신경망을 사용하면 성공적으로 구현할 수 있습니다.

다음을 사용하여 **Pet Faces** 데이터 세트

## 데이터 세트

다음 [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/)를 사용합니다. 이 데이터 세트에는 서로 다른 개와 고양이 품종 37종의 이미지가 포함되어 있습니다.

![여기서 다룰 데이터 세트](../../../../../../translated_images/ko/data.50b2a9d5484bdbf0.webp)

데이터 세트를 다운로드하려면 다음 코드 조각을 사용하세요:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**참고:** Oxford-IIIT Pet Dataset 이미지는 파일 이름을 기준으로 구성되어 있습니다 (예: `Abyssinian_1.jpg`, `Bengal_2.jpg`). 노트북에는 더 쉽게 분류할 수 있도록 이러한 이미지를 품종별 하위 디렉터리로 정리하는 코드가 포함되어 있습니다.

## 노트북 시작하기

다음 파일을 열어 실습을 시작하세요: [PetFaces.ipynb](PetFaces.ipynb)

## 정리

비교적 복잡한 이미지 분류 문제를 처음부터 해결했습니다! 클래스가 상당히 많았지만, 여전히 합리적인 정확도를 얻을 수 있었습니다! 일부 클래스는 사람의 눈으로도 뚜렷하게 구분하기 어려우므로, top-k 정확도를 측정하는 것도 합리적입니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->