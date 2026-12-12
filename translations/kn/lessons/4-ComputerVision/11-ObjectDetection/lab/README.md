# ಹಾಲಿವುಡ್ ಹೆಡ್ಸ್ ಡೇಟಾಸೆಟ್ ಬಳಸಿ ತಲೆಗಳ ಪತ್ತೆ

ಇವರಿಂದ ಪ್ರಯೋಗಾಲಯದ ಕಾರ್ಯ [ಆರಂಭಿಕರಿಗಾಗಿ AI ಪಠ್ಯಕ್ರಮ](https://github.com/microsoft/ai-for-beginners).

## ಕಾರ್ಯ

ವೀಡಿಯೊ ಕಣ್ಗಾವಲು ಕ್ಯಾಮೆರಾದ ಸ್ಟ್ರೀಮ್‌ನಲ್ಲಿ ಜನರ ಸಂಖ್ಯೆಯನ್ನು ಎಣಿಸುವುದು ಒಂದು ಪ್ರಮುಖ ಕಾರ್ಯ. ಇದರಿಂದ ಅಂಗಡಿಗೆ ಬರುವ ಸಂದರ್ಶಕರ ಸಂಖ್ಯೆ, ರೆಸ್ಟೋರೆಂಟ್‌ನಲ್ಲಿನ ಜನದಟ್ಟಣೆಯ ಸಮಯಗಳು ಇತ್ಯಾದಿಗಳನ್ನು ಅಂದಾಜಿಸಬಹುದು. ಈ ಕಾರ್ಯವನ್ನು ಪರಿಹರಿಸಲು, ಬೇರೆ ಬೇರೆ ಕೋನಗಳಿಂದ ಮಾನವ ತಲೆಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಲು ನಮಗೆ ಸಾಧ್ಯವಾಗಬೇಕು. ಮಾನವ ತಲೆಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಲು ವಸ್ತು ಪತ್ತೆ ಮಾದರಿಗೆ ತರಬೇತಿ ನೀಡಲು ನಾವು ಇದನ್ನು ಬಳಸಬಹುದು [ಹಾಲಿವುಡ್ ಹೆಡ್ಸ್ ಡೇಟಾಸೆಟ್](https://www.di.ens.fr/willow/research/headdetection/).

## ಡೇಟಾಸೆಟ್

[ಹಾಲಿವುಡ್ ಹೆಡ್ಸ್ ಡೇಟಾಸೆಟ್](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) ನಲ್ಲಿ ಹಾಲಿವುಡ್ ಚಲನಚಿತ್ರಗಳ 224,740 ಫ್ರೇಮ್‌ಗಳಲ್ಲಿ ಗುರುತಿಸಲಾದ 369,846 ಮಾನವ ತಲೆಗಳಿವೆ. ಇದನ್ನು [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ಸ್ವರೂಪದಲ್ಲಿ ಒದಗಿಸಲಾಗಿದೆ. ಪ್ರತಿಯೊಂದು ಚಿತ್ರಕ್ಕೂ ಈ ರೀತಿಯ XML ವಿವರಣಾ ಫೈಲ್ ಇರುತ್ತದೆ:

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

ಈ ಡೇಟಾಸೆಟ್‌ನಲ್ಲಿ ಕೇವಲ ಒಂದು ವಸ್ತು ವರ್ಗವಿದೆ `head`, ಮತ್ತು ಪ್ರತಿಯೊಂದು ತಲೆಗೂ ಬೌಂಡಿಂಗ್ ಬಾಕ್ಸ್‌ನ ನಿರ್ದೇಶಾಂಕಗಳನ್ನು ಪಡೆಯುತ್ತೀರಿ. ನೀವು Python ಲೈಬ್ರರಿಗಳನ್ನು ಬಳಸಿ XML ಅನ್ನು ಪಾರ್ಸ್ ಮಾಡಬಹುದು, ಅಥವಾ PASCAL VOC ಸ್ವರೂಪದೊಂದಿಗೆ ನೇರವಾಗಿ ಕೆಲಸ ಮಾಡಲು [ಈ ಲೈಬ್ರರಿಯನ್ನು](https://pypi.org/project/pascal-voc/) ಬಳಸಬಹುದು.

## ವಸ್ತು ಪತ್ತೆ ತರಬೇತಿ 

ಕೆಳಗಿನ ಮಾರ್ಗಗಳಲ್ಲಿ ಒಂದನ್ನು ಬಳಸಿ ವಸ್ತು ಪತ್ತೆ ಮಾದರಿಗೆ ತರಬೇತಿ ನೀಡಬಹುದು:

* ಇದನ್ನು ಬಳಸಿ [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) ಮತ್ತು ಕ್ಲೌಡ್‌ನಲ್ಲಿ ಮಾದರಿಗೆ ಪ್ರೋಗ್ರಾಮ್ಯಾಟಿಕ್ ಆಗಿ ತರಬೇತಿ ನೀಡಲು ಅದರ Python API ಬಳಸಿ. ಮಾದರಿಗೆ ತರಬೇತಿ ನೀಡಲು Custom Vision ಕೆಲವು ನೂರು ಚಿತ್ರಗಳಿಗಿಂತ ಹೆಚ್ಚಿನದನ್ನು ಬಳಸಲು ಸಾಧ್ಯವಿಲ್ಲ; ಆದ್ದರಿಂದ ನೀವು ಡೇಟಾಸೆಟ್ ಅನ್ನು ಸೀಮಿತಗೊಳಿಸಬೇಕಾಗಬಹುದು.
* ಇಲ್ಲಿರುವ ಉದಾಹರಣೆಯನ್ನು ಬಳಸಿ [Keras ಟ್ಯುಟೋರಿಯಲ್](https://keras.io/examples/vision/retinanet/) RetinaNet ಮಾದರಿಗೆ ತರಬೇತಿ ನೀಡಲು.
* ಇದರಲ್ಲಿರುವ [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision‌ನ ಅಂತರ್ನಿರ್ಮಿತ ಮಾಡ್ಯೂಲ್ ಬಳಸಿ.
* ಇಲ್ಲಿ ವಿವರಿಸಿರುವಂತೆ torchvision‌ನಿಂದ ಪೂರ್ವತರಬೇತಿ ಪಡೆದ ಪತ್ತೆಕಾರಕಕ್ಕೆ ಸೂಕ್ಷ್ಮ ಹೊಂದಾಣಿಕೆ ಮಾಡಿ [TorchVision ವಸ್ತು ಪತ್ತೆ ಸೂಕ್ಷ್ಮ ಹೊಂದಾಣಿಕೆ ಟ್ಯುಟೋರಿಯಲ್](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). ಡೇಟಾಸೆಟ್‌ನ ಸಣ್ಣ ಉಪಸಮೂಹದ ಮೇಲೆ ಉತ್ತಮ ಫಲಿತಾಂಶವನ್ನು ಪಡೆಯಲು ಇದು ಅತ್ಯಂತ ತ್ವರಿತ ಮಾರ್ಗವಾಗಿದೆ; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) ನೋಟ್‌ಬುಕ್ ಇಂತಹ ಪತ್ತೆಕಾರಕವನ್ನು ಹೇಗೆ ಲೋಡ್ ಮಾಡಿ ಚಲಾಯಿಸಬೇಕು ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ.

## ಮುಖ್ಯಾಂಶ

ವಸ್ತು ಪತ್ತೆ ಉದ್ಯಮದಲ್ಲಿ ಆಗಾಗ್ಗೆ ಅಗತ್ಯವಾಗುವ ಕಾರ್ಯವಾಗಿದೆ. ವಸ್ತು ಪತ್ತೆ ಮಾಡಲು ಬಳಸಬಹುದಾದ ಕೆಲವು ಸೇವೆಗಳಿದ್ದರೂ (ಉದಾಹರಣೆಗೆ [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), ವಸ್ತು ಪತ್ತೆ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು ಮತ್ತು ನಿಮ್ಮದೇ ಆದ ಮಾದರಿಗಳಿಗೆ ತರಬೇತಿ ನೀಡಲು ಸಾಧ್ಯವಾಗುವುದು ಮುಖ್ಯ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->