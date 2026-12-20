# ಹಾಲಿವುಡ್ ಹೆಡ್ಸ್ ಡೇಟಾಸೆಟ್ ಬಳಸಿ ತಲೆಗಳನ್ನು ಪತ್ತೆಹಚ್ಚುವುದು

ಇದರಿಂದ ಲ್ಯಾಬ್ ಕಾರ್ಯ [ಆರಂಭಿಕರಿಗಾಗಿ AI ಪಠ್ಯಕ್ರಮ](https://github.com/microsoft/ai-for-beginners).

## ಕಾರ್ಯ

ವೀಡಿಯೊ ಕಣ್ಗಾವಲು ಕ್ಯಾಮೆರಾದ ಸ್ಟ್ರೀಮ್‌ನಲ್ಲಿ ಜನರ ಸಂಖ್ಯೆಯನ್ನು ಎಣಿಸುವುದು, ಅಂಗಡಿಗೆ ಬರುವ ಸಂದರ್ಶಕರ ಸಂಖ್ಯೆ, ರೆಸ್ಟೋರೆಂಟ್‌ನ ಗರಿಷ್ಠ ಜನಸಂದಣಿಯ ಸಮಯಗಳು ಇತ್ಯಾದಿಗಳನ್ನು ಅಂದಾಜಿಸಲು ನೆರವಾಗುವ ಪ್ರಮುಖ ಕಾರ್ಯವಾಗಿದೆ. ಈ ಕಾರ್ಯವನ್ನು ಪರಿಹರಿಸಲು, ವಿವಿಧ ಕೋನಗಳಿಂದ ಮಾನವ ತಲೆಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಲು ನಮಗೆ ಸಾಧ್ಯವಾಗಬೇಕು. ಮಾನವ ತಲೆಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಲು ವಸ್ತು ಪತ್ತೆ ಮಾದರಿಗೆ ತರಬೇತಿ ನೀಡಲು, ನಾವು ಇದನ್ನು ಬಳಸಬಹುದು [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## ಡೇಟಾಸೆಟ್

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) ಹಾಲಿವುಡ್ ಚಲನಚಿತ್ರಗಳ 224,740 ಫ್ರೇಮ್‌ಗಳಲ್ಲಿ ಗುರುತಿಸಲಾದ 369,846 ಮಾನವ ತಲೆಗಳನ್ನು ಒಳಗೊಂಡಿದೆ. ಇದನ್ನು [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ಸ್ವರೂಪದಲ್ಲಿ ಒದಗಿಸಲಾಗಿದೆ. ಪ್ರತಿಯೊಂದು ಚಿತ್ರಕ್ಕೂ ಈ ರೀತಿಯ XML ವಿವರಣೆ ಫೈಲ್ ಇರುತ್ತದೆ:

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

ಈ ಡೇಟಾಸೆಟ್‌ನಲ್ಲಿ, ಕೇವಲ ಒಂದು ವಸ್ತು ವರ್ಗವಿದೆ `head`, ಮತ್ತು ಪ್ರತಿಯೊಂದು ತಲೆಗೂ ಬೌಂಡಿಂಗ್ ಬಾಕ್ಸ್‌ನ ನಿರ್ದೇಶಾಂಕಗಳು ದೊರೆಯುತ್ತವೆ. ನೀವು Python ಲೈಬ್ರರಿಗಳನ್ನು ಬಳಸಿ XML ಅನ್ನು ಪಾರ್ಸ್ ಮಾಡಬಹುದು, ಅಥವಾ PASCAL VOC ಸ್ವರೂಪದೊಂದಿಗೆ ನೇರವಾಗಿ ವ್ಯವಹರಿಸಲು [ಈ ಲೈಬ್ರರಿಯನ್ನು](https://pypi.org/project/pascal-voc/) ಬಳಸಬಹುದು.

## ವಸ್ತು ಪತ್ತೆ ತರಬೇತಿ 

ಕೆಳಗಿನ ವಿಧಾನಗಳಲ್ಲಿ ಒಂದನ್ನು ಬಳಸಿಕೊಂಡು ನೀವು ವಸ್ತು ಪತ್ತೆ ಮಾದರಿಗೆ ತರಬೇತಿ ನೀಡಬಹುದು:

* ಉದಾಹರಣೆಯನ್ನು ಬಳಸಿ [Keras ಟ್ಯುಟೋರಿಯಲ್](https://keras.io/examples/vision/retinanet/) RetinaNet ಮಾದರಿಗೆ ತರಬೇತಿ ನೀಡಲು.
* ಬಳಸಿ [torchvision RetinaNet ಮಾದರಿ](https://pytorch.org/vision/stable/models/retinanet.html).
* ಇಲ್ಲಿ ವಿವರಿಸಿರುವಂತೆ, torchvision‌ನಿಂದ ಪೂರ್ವತರಬೇತಿ ಪಡೆದ ಡಿಟೆಕ್ಟರ್‌ಗೆ ಫೈನ್-ಟ್ಯೂನಿಂಗ್ ಮಾಡಿ [TorchVision ವಸ್ತು ಪತ್ತೆ ಫೈನ್-ಟ್ಯೂನಿಂಗ್ ಟ್ಯುಟೋರಿಯಲ್](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) ನೋಟ್‌ಬುಕ್‌ನಲ್ಲಿ ಪೂರ್ವತರಬೇತಿ ಪಡೆದ ಡಿಟೆಕ್ಟರ್ ಅನ್ನು ಹೇಗೆ ಲೋಡ್ ಮಾಡಿ ಚಲಾಯಿಸಬೇಕೆಂದು ತೋರಿಸಲಾಗಿದೆ.

Azure Custom Vision ಮತ್ತೊಂದು ಕ್ಲೌಡ್ ಆಯ್ಕೆಯಾಗಿತ್ತು, ಆದರೆ Microsoft ಅದನ್ನು ಸೆಪ್ಟೆಂಬರ್ 25, 2028ರಂದು ಸ್ಥಗಿತಗೊಳಿಸಲಿದೆ. ನೀವು ಈಗಾಗಲೇ ಅದನ್ನು ಬಳಸುತ್ತಿದ್ದರೆ, [ಸ್ಥಳಾಂತರ ಮಾರ್ಗದರ್ಶನವನ್ನು](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) ನೋಡಿ. ಮೇಲಿನ ಸ್ಥಳೀಯ ವಿಧಾನಗಳಿಗೆ ಕ್ಲೌಡ್ ಚಂದಾದಾರಿಕೆಯ ಅಗತ್ಯವಿಲ್ಲ.

## ಮುಖ್ಯಾಂಶ

ಉದ್ಯಮದಲ್ಲಿ ವಸ್ತು ಪತ್ತೆಯ ಅಗತ್ಯ ಆಗಾಗ್ಗೆ ಎದುರಾಗುತ್ತದೆ. ಅದು ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದರಿಂದ, ನಿಮ್ಮ ಸ್ವಂತ ಡೇಟಾಕ್ಕಾಗಿ ಮಾದರಿಗಳನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡಲು ಮತ್ತು ತರಬೇತಿ ನೀಡಲು ಸಹಾಯವಾಗುತ್ತದೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->