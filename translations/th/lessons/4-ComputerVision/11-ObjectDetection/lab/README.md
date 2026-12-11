# การตรวจจับศีรษะด้วยชุดข้อมูล Hollywood Heads

งานมอบหมายจาก [หลักสูตร AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## งาน

การนับจำนวนคนจากภาพวิดีโอสตรีมของกล้องวงจรปิดเป็นงานสำคัญที่ช่วยให้เราประเมินจำนวนผู้เข้าชมร้านค้า ช่วงเวลาที่ร้านอาหารมีลูกค้ามาก และอื่น ๆ ได้ ในการแก้โจทย์นี้ เราต้องตรวจจับศีรษะมนุษย์จากมุมต่าง ๆ ได้ หากต้องการฝึกโมเดลตรวจจับวัตถุให้ตรวจจับศีรษะมนุษย์ เราสามารถใช้ [ชุดข้อมูล Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## ชุดข้อมูล

[ชุดข้อมูล Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) ประกอบด้วยศีรษะมนุษย์ 369,846 หัวที่มีการกำกับข้อมูลไว้ในเฟรมภาพยนตร์ 224,740 เฟรมจากภาพยนตร์ฮอลลีวูด โดยจัดทำในรูปแบบ [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ซึ่งแต่ละภาพจะมีไฟล์คำอธิบาย XML ด้วย โดยมีหน้าตาดังนี้:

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

ในชุดข้อมูลนี้มีคลาสวัตถุเพียงคลาสเดียว `head`และสำหรับศีรษะแต่ละหัว คุณจะได้รับพิกัดของกรอบล้อมวัตถุ คุณสามารถแยกวิเคราะห์ XML ด้วยไลบรารี Python หรือใช้ [ไลบรารีนี้](https://pypi.org/project/pascal-voc/) เพื่อจัดการกับรูปแบบ PASCAL VOC ได้โดยตรง

## การฝึกโมเดลตรวจจับวัตถุ 

คุณสามารถฝึกโมเดลตรวจจับวัตถุได้ด้วยวิธีใดวิธีหนึ่งต่อไปนี้:

* ใช้ [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) และ Python API ของบริการนี้เพื่อฝึกโมเดลบนคลาวด์โดยอัตโนมัติ Custom Vision ไม่สามารถใช้ภาพฝึกโมเดลได้เกินไม่กี่ร้อยภาพ ดังนั้นคุณอาจต้องจำกัดขนาดชุดข้อมูล
* ใช้ตัวอย่างจาก [บทแนะนำ Keras](https://keras.io/examples/vision/retinanet/) เพื่อฝึกโมเดล RetinaNet
* ใช้ [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) โมดูลที่มีมาให้ใน torchvision
* ปรับแต่งตัวตรวจจับที่ฝึกไว้ล่วงหน้าจาก torchvision ตามที่อธิบายไว้ใน [บทแนะนำการปรับแต่งโมเดลตรวจจับวัตถุของ TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). วิธีนี้เป็นวิธีที่รวดเร็วที่สุดในการได้ผลลัพธ์ที่ดีจากชุดข้อมูลเพียงบางส่วน และใน [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) โน้ตบุ๊กนี้จะแสดงวิธีโหลดและเรียกใช้ตัวตรวจจับดังกล่าว

## สิ่งที่ได้เรียนรู้

การตรวจจับวัตถุเป็นงานที่ภาคอุตสาหกรรมต้องใช้บ่อย แม้จะมีบริการบางอย่างที่ใช้ตรวจจับวัตถุได้ (เช่น [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))แต่สิ่งสำคัญคือการทำความเข้าใจว่าการตรวจจับวัตถุทำงานอย่างไร และสามารถฝึกโมเดลของคุณเองได้

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->