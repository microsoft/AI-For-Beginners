# Hollywood Heads Dataset을 사용한 머리 감지

다음 과정의 실습 과제: [AI for Beginners 커리큘럼](https://github.com/microsoft/ai-for-beginners).

## 과제

영상 감시 카메라 스트림에서 사람 수를 세는 것은 상점 방문자 수나 식당의 혼잡 시간대 등을 추정할 수 있게 해주는 중요한 과제입니다. 이 과제를 해결하려면 다양한 각도에서 사람의 머리를 감지할 수 있어야 합니다. 사람의 머리를 감지하는 객체 감지 모델을 학습시키려면 [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## 데이터셋

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) 에는 할리우드 영화의 224,740개 프레임에 주석이 달린 사람 머리 369,846개가 포함되어 있습니다. 이 데이터셋은 [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) 형식으로 제공되며, 각 이미지에는 다음과 같은 XML 설명 파일도 있습니다:

```xml
<annotation>
	<folder>HollywoodHeads</folder>
	<filename>mov_021_149390.jpeg</filename>
	<source>
		<database>HollywoodHeads 2015 Database</database>
		<annotation>HollywoodHeads 2015</annotation>
		<image>WILLOW</image>
	</source>
	<size>
		<width>608</width>
		<height>320</height>
		<depth>3</depth>
	</size>
	<segmented>0</segmented>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>201</xmin>
			<ymin>1</ymin>
			<xmax>480</xmax>
			<ymax>263</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>3</xmin>
			<ymin>4</ymin>
			<xmax>241</xmax>
			<ymax>285</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
</annotation>
```

이 데이터셋에는 객체 클래스가 하나뿐입니다: `head`하나뿐이며, 각 머리의 경계 상자 좌표를 얻을 수 있습니다. Python 라이브러리를 사용해 XML을 파싱하거나, [이 라이브러리](https://pypi.org/project/pascal-voc/) 를 사용해 PASCAL VOC 형식을 직접 처리할 수 있습니다.

## 객체 감지 모델 학습 

다음 방법 중 하나를 사용해 객체 감지 모델을 학습시킬 수 있습니다:

* 다음 예제를 사용해 [Keras 튜토리얼](https://keras.io/examples/vision/retinanet/) 에 따라 RetinaNet 모델을 학습시킵니다.
* 다음 [torchvision RetinaNet 모델](https://pytorch.org/vision/stable/models/retinanet.html).
* 을 사용하거나, [TorchVision 객체 감지 파인튜닝 튜토리얼](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)에서 설명한 대로 torchvision의 사전 학습된 감지기를 미세 조정할 수 있습니다. [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) 노트북에서는 사전 학습된 감지기를 불러오고 실행하는 방법을 보여줍니다.

Azure Custom Vision도 클라우드에서 사용할 수 있는 옵션이었지만, Microsoft는 2028년 9월 25일에 서비스를 종료할 예정입니다. 이미 사용 중이라면 [마이그레이션 안내](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) 를 참조하세요. 위의 로컬 방식에는 클라우드 구독이 필요하지 않습니다.

## 요점

객체 감지는 산업 현장에서 자주 필요합니다. 작동 방식을 이해하면 자체 데이터를 위한 모델을 평가하고 학습시키는 데 도움이 됩니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->