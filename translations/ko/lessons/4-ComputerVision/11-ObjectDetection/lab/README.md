# Hollywood Heads Dataset을 사용한 헤드 탐지

다음 교육과정의 실습 과제: [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## 과제

감시 카메라 영상 스트림에서 사람 수를 세는 것은 매장의 방문객 수나 식당의 혼잡 시간대를 추정하는 데 도움이 되는 중요한 과제입니다. 이 과제를 해결하려면 다양한 각도에서 사람의 머리를 탐지할 수 있어야 합니다. 사람의 머리를 탐지하도록 객체 탐지 모델을 학습시키려면 다음을 사용할 수 있습니다. [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## 데이터셋

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) 에는 할리우드 영화의 224,740개 프레임에 주석이 달린 사람 머리 369,846개가 포함되어 있습니다. 이 데이터셋은 [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) 형식으로 제공되며, 각 이미지에는 다음과 같은 XML 설명 파일도 있습니다.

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

이 데이터셋에는 객체 클래스가 하나뿐입니다 `head`, 각 머리의 경계 상자 좌표를 확인할 수 있습니다. Python 라이브러리를 사용해 XML을 파싱하거나 [이 라이브러리](https://pypi.org/project/pascal-voc/) 를 사용해 PASCAL VOC 형식을 직접 처리할 수 있습니다.

## 객체 탐지 학습 

다음 방법 중 하나를 사용해 객체 탐지 모델을 학습시킬 수 있습니다.

* 사용 [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) 과 Python API를 통해 클라우드에서 프로그래밍 방식으로 모델을 학습시킵니다. Custom Vision은 모델 학습에 수백 장이 넘는 이미지를 사용할 수 없으므로 데이터셋의 크기를 제한해야 할 수 있습니다.
* 다음의 예제를 사용 [Keras 튜토리얼](https://keras.io/examples/vision/retinanet/) 에서 RetinaNet 모델을 학습시킵니다.
* 사용 [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision에 내장된 모듈입니다.
* 다음에 설명된 대로 torchvision의 사전 학습된 탐지기를 미세 조정합니다: [TorchVision 객체 탐지 미세 조정 튜토리얼](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). 이 방법은 데이터셋의 작은 하위 집합으로 좋은 결과를 얻는 가장 빠른 방법입니다. 다음 [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) 노트북에서 이러한 탐지기를 불러와 실행하는 방법을 확인할 수 있습니다.

## 핵심 내용

객체 탐지는 산업 현장에서 자주 필요한 작업입니다. 객체 탐지에 사용할 수 있는 서비스도 몇 가지 있습니다 (예를 들면 [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))가 있지만, 객체 탐지가 어떻게 작동하는지 이해하고 직접 모델을 학습시킬 수 있는 능력을 갖추는 것이 중요합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->