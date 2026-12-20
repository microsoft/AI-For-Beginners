# การตรวจจับศีรษะโดยใช้ชุดข้อมูล Hollywood Heads

งานปฏิบัติการจาก [หลักสูตร AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## งานที่ได้รับมอบหมาย

การนับจำนวนคนจากสตรีมวิดีโอของกล้องวงจรปิดเป็นงานสำคัญที่ช่วยให้เราประเมินจำนวนผู้เข้าชมร้านค้า ช่วงเวลาที่ร้านอาหารมีลูกค้ามาก เป็นต้น เพื่อทำงานนี้ เราต้องตรวจจับศีรษะมนุษย์จากมุมต่าง ๆ ได้ ในการฝึกโมเดลตรวจจับวัตถุให้ตรวจจับศีรษะมนุษย์ เราสามารถใช้ [ชุดข้อมูล Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## ชุดข้อมูล

[ชุดข้อมูล Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) มีศีรษะมนุษย์ 369,846 ศีรษะที่มีการใส่คำอธิบายประกอบไว้ในเฟรมภาพยนตร์ 224,740 เฟรมจากภาพยนตร์ฮอลลีวูด โดยจัดทำในรูปแบบ [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ซึ่งแต่ละภาพจะมีไฟล์คำอธิบาย XML ที่มีลักษณะดังนี้:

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

ในชุดข้อมูลนี้มีคลาสของวัตถุเพียงคลาสเดียว `head`, และสำหรับศีรษะแต่ละศีรษะ คุณจะได้พิกัดของกรอบล้อมวัตถุ คุณสามารถแยกวิเคราะห์ XML โดยใช้ไลบรารี Python หรือใช้ [ไลบรารีนี้](https://pypi.org/project/pascal-voc/) เพื่อจัดการกับรูปแบบ PASCAL VOC ได้โดยตรง

## การฝึกโมเดลตรวจจับวัตถุ 

คุณสามารถฝึกโมเดลตรวจจับวัตถุได้ด้วยวิธีใดวิธีหนึ่งต่อไปนี้:

* ใช้ตัวอย่างจาก [บทแนะนำ Keras](https://keras.io/examples/vision/retinanet/) เพื่อฝึกโมเดล RetinaNet
* ใช้ [โมเดล RetinaNet ของ torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* ปรับแต่งตัวตรวจจับที่ฝึกไว้ล่วงหน้าจาก torchvision ตามที่อธิบายไว้ใน [บทแนะนำการปรับแต่งโมเดลตรวจจับวัตถุของ TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). ส่วน [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) โน้ตบุ๊กนี้แสดงวิธีโหลดและเรียกใช้ตัวตรวจจับที่ฝึกไว้ล่วงหน้า

Azure Custom Vision เป็นอีกตัวเลือกหนึ่งบนคลาวด์ แต่ Microsoft จะยุติบริการในวันที่ 25 กันยายน 2028 ดู [คำแนะนำในการย้ายข้อมูล](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) หากคุณใช้งานอยู่แล้ว วิธีการที่ทำงานบนเครื่องของคุณเองข้างต้นไม่จำเป็นต้องสมัครใช้บริการคลาวด์

## สรุป

มักมีความจำเป็นต้องใช้การตรวจจับวัตถุในภาคอุตสาหกรรม การทำความเข้าใจวิธีการทำงานจะช่วยให้คุณประเมินและฝึกโมเดลสำหรับข้อมูลของคุณเองได้

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->