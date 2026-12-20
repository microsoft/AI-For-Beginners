# การตรวจจับวัตถุ

โมเดลจำแนกภาพที่เราได้พูดถึงไปจนถึงตอนนี้ รับภาพเข้ามาแล้วสร้างผลลัพธ์แบบหมวดหมู่ เช่น คลาส 'ตัวเลข' ในปัญหา MNIST อย่างไรก็ตาม ในหลายกรณีเราไม่ได้ต้องการเพียงรู้ว่าภาพแสดงวัตถุอะไรบ้าง แต่ต้องการระบุตำแหน่งที่แน่นอนของวัตถุเหล่านั้นด้วย นี่คือจุดประสงค์ของ **การตรวจจับวัตถุ**.

## [แบบทดสอบก่อนเรียน](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![การตรวจจับวัตถุ](../../../../../translated_images/th/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> ภาพจาก [เว็บไซต์ YOLO v2](https://pjreddie.com/darknet/yolov2/)

## แนวทางแบบง่ายในการตรวจจับวัตถุ

สมมติว่าเราต้องการหาแมวในภาพ แนวทางแบบง่ายมากในการตรวจจับวัตถุคือทำดังนี้:

1. แบ่งภาพออกเป็นช่องย่อยจำนวนหนึ่ง
2. ใช้การจำแนกภาพกับแต่ละช่อง
3. ช่องที่มีการกระตุ้นสูงเพียงพออาจถือได้ว่ามีวัตถุที่ต้องการอยู่

![การตรวจจับวัตถุแบบง่าย](../../../../../translated_images/th/naive-detection.e7f1ba220ccd08c6.webp)

> *ภาพจาก [สมุดแบบฝึกหัด](ObjectDetection.ipynb)*

อย่างไรก็ตาม แนวทางนี้ยังห่างไกลจากความเหมาะสม เพราะช่วยให้อัลกอริทึมระบุกล่องขอบเขตของวัตถุได้อย่างไม่แม่นยำเท่านั้น หากต้องการระบุตำแหน่งให้แม่นยำยิ่งขึ้น เราจำเป็นต้องใช้วิธี **การถดถอย** เพื่อทำนายพิกัดของกล่องขอบเขต ซึ่งต้องใช้ชุดข้อมูลเฉพาะ

## การถดถอยสำหรับการตรวจจับวัตถุ

[บทความบล็อกนี้](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) อธิบายการตรวจจับรูปร่างได้อย่างเข้าใจง่าย

## ชุดข้อมูลสำหรับการตรวจจับวัตถุ

คุณอาจพบชุดข้อมูลต่อไปนี้สำหรับงานนี้:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 คลาส
* [COCO](http://cocodataset.org/#home) - Common Objects in Context มี 80 คลาส กล่องขอบเขต และมาสก์การแบ่งส่วน

![COCO](../../../../../translated_images/th/coco-examples.71bc60380fa6cceb.webp)

## เมตริกการตรวจจับวัตถุ

### จุดตัดส่วนจุดรวม

สำหรับการจำแนกภาพ การวัดประสิทธิภาพของอัลกอริทึมทำได้ง่าย แต่สำหรับการตรวจจับวัตถุ เราต้องวัดทั้งความถูกต้องของคลาสและความแม่นยำของตำแหน่งกล่องขอบเขตที่อนุมานได้ สำหรับอย่างหลัง เราใช้สิ่งที่เรียกว่า **จุดตัดส่วนจุดรวม** (IoU)ซึ่งใช้วัดว่ากล่องสองกล่อง (หรือพื้นที่ใด ๆ สองบริเวณ) ซ้อนทับกันมากน้อยเพียงใด

![IoU](../../../../../translated_images/th/iou_equation.9a4751d40fff4e11.webp)

> *รูปที่ 2 จาก [บทความบล็อกเรื่อง IoU ที่ยอดเยี่ยมนี้](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

แนวคิดนั้นเรียบง่าย คือหารพื้นที่ส่วนตัดกันของรูปสองรูปด้วยพื้นที่ส่วนรวมของทั้งสองรูป สำหรับพื้นที่สองบริเวณที่เหมือนกันทุกประการ ค่า IoU จะเท่ากับ 1 ส่วนพื้นที่ที่ไม่ทับซ้อนกันเลยจะมีค่าเป็น 0 มิฉะนั้นค่าจะอยู่ระหว่าง 0 ถึง 1 โดยทั่วไปเราจะพิจารณาเฉพาะกล่องขอบเขตที่มีค่า IoU สูงกว่าค่าที่กำหนด

### ค่าเฉลี่ยความแม่นยำ

สมมติว่าเราต้องการวัดว่าระบบรู้จำวัตถุคลาสหนึ่ง $C$ ได้ดีเพียงใด ในการวัด เราใช้เมตริก **ค่าเฉลี่ยความแม่นยำ** ซึ่งคำนวณได้ดังนี้:

1. พิจารณาเส้นโค้ง Precision-Recall ซึ่งแสดงความแม่นยำตามค่าขีดแบ่งการตรวจจับ (ตั้งแต่ 0 ถึง 1).
2. เมื่อเปลี่ยนค่าขีดแบ่ง เราจะตรวจพบวัตถุในภาพได้มากหรือน้อยต่างกัน และได้ค่าความแม่นยำกับค่าการเรียกคืนที่แตกต่างกัน
3. เส้นโค้งจะมีลักษณะดังนี้:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *ภาพจาก [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

ค่า Precision เฉลี่ยสำหรับคลาส $C$ คือพื้นที่ใต้เส้นโค้งนี้ กล่าวให้ชัดเจนยิ่งขึ้น โดยทั่วไปแกน Recall จะแบ่งออกเป็น 10 ส่วน และคำนวณค่า Precision เฉลี่ยจากทุกจุดเหล่านั้น:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP และ IoU

เราจะพิจารณาเฉพาะการตรวจจับที่มีค่า IoU สูงกว่าค่าที่กำหนด ตัวอย่างเช่น ในชุดข้อมูล PASCAL VOC โดยทั่วไปจะกำหนดค่า $\mbox{เกณฑ์ IoU} = 0.5$ ส่วนใน COCO จะวัด AP ที่ค่าต่าง ๆ ของ $\mbox{เกณฑ์ IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *ภาพจาก [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### ค่าเฉลี่ยของค่าเฉลี่ยความแม่นยำ - mAP

เมตริกหลักสำหรับการตรวจจับวัตถุเรียกว่า **ค่าเฉลี่ยของค่าเฉลี่ยความแม่นยำ**, หรือ **mAP**. ซึ่งเป็นค่า Average Precision ที่นำมาเฉลี่ยข้ามคลาสวัตถุทั้งหมด และบางครั้งยังเฉลี่ยข้าม $\mbox{เกณฑ์ IoU}$. รายละเอียดเพิ่มเติมเกี่ยวกับกระบวนการคำนวณ **mAP** อธิบายไว้
[ในบทความบล็อกนี้](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)และยังมี [ที่นี่พร้อมตัวอย่างโค้ด](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## การระงับกรอบที่ไม่ใช่ค่าสูงสุด

โดยทั่วไปตัวตรวจจับจะทำนายกล่องหลายกล่องที่ซ้อนทับกันสำหรับวัตถุเดียวกัน ตัวตรวจจับเกือบทั้งหมดจะใช้ขั้นตอน **การระงับกรอบที่ไม่ใช่ค่าสูงสุด** (NMS):

1. เรียงกล่องตามคะแนนความเชื่อมั่น แล้วเก็บกล่องที่ดีที่สุดไว้
2. ทิ้งกล่องที่เหลือทั้งหมดซึ่งซ้อนทับกับกล่องที่เก็บไว้ โดยมีค่า IoU สูงกว่าค่าขีดแบ่ง (เช่น 0.5) เพราะกล่องเหล่านั้นน่าจะระบุถึงวัตถุเดียวกัน
3. ทำซ้ำกับกล่องที่เหลือ

ค่า **ขีดแบ่งคะแนน** จะตัดกล่องที่มีความเชื่อมั่นต่ำออก พารามิเตอร์ทั้งสองนี้ร่วมกันควบคุมจุดแลกเปลี่ยนระหว่างการพลาดวัตถุกับการแจ้งเตือนผิดพลาด คุณสามารถเขียน IoU, NMS และ AP ด้วยตนเองใน [สมุดบันทึก PyTorch](ObjectDetectionPyTorch.ipynb).

## แนวทางการตรวจจับวัตถุแบบต่าง ๆ

อัลกอริทึมการตรวจจับวัตถุแบ่งได้เป็นสองกลุ่มใหญ่:

* **เครือข่ายเสนอพื้นที่บริเวณ** (R-CNN, Fast R-CNN, Faster R-CNN). แนวคิดหลักคือสร้าง **บริเวณที่สนใจ** (ROI) แล้วใช้ CNN ประมวลผลบริเวณเหล่านั้นเพื่อค้นหาการกระตุ้นสูงสุด วิธีนี้คล้ายกับแนวทางแบบง่าย ยกเว้นว่า ROI ถูกสร้างขึ้นด้วยวิธีที่ชาญฉลาดกว่า ข้อเสียสำคัญอย่างหนึ่งของวิธีเหล่านี้คือทำงานช้า เพราะต้องประมวลผลภาพผ่านตัวจำแนก CNN หลายรอบ
* **แบบผ่านครั้งเดียว** (YOLO, SSD, RetinaNet) วิธีการ ในสถาปัตยกรรมเหล่านี้ เราออกแบบเครือข่ายให้ทำนายทั้งคลาสและ ROI ได้ในการประมวลผลครั้งเดียว

### R-CNN: CNN แบบอิงบริเวณ

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) ใช้ [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) เพื่อสร้างโครงสร้างลำดับชั้นของบริเวณ ROI จากนั้นส่งผ่านตัวดึงคุณลักษณะ CNN และตัวจำแนก SVM เพื่อระบุคลาสของวัตถุ และใช้การถดถอยเชิงเส้นเพื่อหาพิกัดของ *กล่องขอบเขต* . [บทความฉบับทางการ](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/th/rcnn1.cae407020dfb1d1f.webp)

> *ภาพจาก van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/th/rcnn2.2d9530bb83516484.webp)

> *ภาพจาก [บทความบล็อกนี้](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

แนวทางนี้คล้ายกับ R-CNN แต่กำหนดบริเวณหลังจากใช้ชั้นคอนโวลูชันแล้ว

![FRCNN](../../../../../translated_images/th/f-rcnn.3cda6d9bb4188875.webp)

> ภาพจาก [บทความฉบับทางการ](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

แนวคิดหลักของแนวทางนี้คือใช้โครงข่ายประสาทเทียมเพื่อทำนาย ROI ซึ่งเรียกว่า *เครือข่ายเสนอพื้นที่บริเวณ*. [บทความ](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/th/faster-rcnn.8d46c099b87ef30a.webp)

> ภาพจาก [บทความฉบับทางการ](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: โครงข่ายคอนโวลูชันเต็มรูปแบบแบบอิงบริเวณ

อัลกอริทึมนี้เร็วกกว่า Faster R-CNN แนวคิดหลักมีดังนี้:

1. เราดึงคุณลักษณะโดยใช้ ResNet-101
1. ประมวลผลคุณลักษณะด้วย **แผนที่คะแนนที่ไวต่อตำแหน่ง**. วัตถุแต่ละชิ้นจาก $C$ คลาสจะถูกแบ่งออกเป็น $k\คูณ k$ บริเวณ และเราฝึกโมเดลให้ทำนายส่วนต่าง ๆ ของวัตถุ
1. สำหรับแต่ละส่วนจาก $k\คูณ k$ บริเวณ ทุกเครือข่ายจะลงคะแนนให้คลาสของวัตถุ และเลือกคลาสที่ได้คะแนนสูงสุด

![ภาพ r-fcn](../../../../../translated_images/th/r-fcn.13eb88158b99a3da.webp)

> ภาพจาก [บทความฉบับทางการ](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO เป็นอัลกอริทึมแบบผ่านครั้งเดียวที่ทำงานแบบเรียลไทม์ แนวคิดหลักมีดังนี้:

 * แบ่งภาพออกเป็น $S\คูณ S$ บริเวณ
 * สำหรับแต่ละบริเวณ **CNN** ทำนาย $n$ วัตถุที่เป็นไปได้ *พิกัดกล่องขอบเขต และ* ค่าความเชื่อมั่น *ความน่าจะเป็น*=*IoU* * .

 ![YOLO](../../../../../translated_images/th/yolo.a2648ec82ee8bb4e.webp)

> ภาพจาก [บทความฉบับทางการ](https://arxiv.org/abs/1506.02640)

### อัลกอริทึมอื่น ๆ

* RetinaNet: [บทความฉบับทางการ](https://arxiv.org/abs/1708.02002)
   - [การนำไปใช้ใน PyTorch ใน Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [การนำไปใช้ใน Keras](https://github.com/fizyr/keras-retinanet) (เป็นข้อมูลในอดีต ไม่ได้อัปเดตตั้งแต่มีนาคม 2023)
   - [การตรวจจับวัตถุด้วย RetinaNet](https://keras.io/examples/vision/retinanet/) ใน Keras Samples
* SSD (ตัวตรวจจับแบบช็อตเดียว): [บทความฉบับทางการ](https://arxiv.org/abs/1512.02325)

### ตัวตรวจจับสมัยใหม่

การตรวจจับวัตถุเป็นสาขาที่พัฒนาอย่างรวดเร็ว และสถาปัตยกรรมข้างต้นเป็นพื้นฐานของสิ่งที่ใช้กันในปัจจุบัน:

* ตระกูล **YOLO** ยังคงพัฒนาต่อไปไกลเกินกว่ารุ่นดั้งเดิม (YOLOv2, v3, ... และโมเดล [Ultralytics YOLO](https://docs.ultralytics.com/) ที่ยังได้รับการดูแล). โมเดลเหล่านี้ได้รับความนิยมในแอปพลิเคชันเรียลไทม์ และใช้งานง่ายด้วยโค้ด Python เพียงไม่กี่บรรทัด
* **DETR** ([บทความ](https://arxiv.org/abs/2005.12872)) ใช้ทรานส์ฟอร์เมอร์เพื่อทำนาย *ชุด* กล่องจำนวนคงที่โดยตรง จึงไม่จำเป็นต้องใช้ NMS หรือการเสนอพื้นที่บริเวณที่ออกแบบด้วยมือ โมเดล DETR ที่ฝึกไว้ล่วงหน้ามีให้ในไลบรารี [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* โมเดล Faster R-CNN, RetinaNet, SSD และตัวตรวจจับอื่น ๆ ที่ฝึกด้วย COCO ไว้ล่วงหน้ามีให้พร้อมใช้งานใน [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). ในทางปฏิบัติ คุณมักจะเริ่มจากโมเดลลักษณะนี้แล้วปรับแต่งเพิ่มเติมด้วยข้อมูลของคุณเอง

## ✍️ แบบฝึกหัด: การตรวจจับวัตถุ

เรียนรู้ต่อในสมุดบันทึกต่อไปนี้:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - แนวทางแบบง่ายที่ใช้แบ่งภาพเป็นช่องย่อย และโมเดลการถดถอยกล่องขอบเขตอย่างง่ายใน Keras
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - เขียน IoU การระงับกรอบที่ไม่ใช่ค่าสูงสุด และ Average Precision ตั้งแต่ต้น แล้วเรียกใช้ตัวตรวจจับวัตถุที่ฝึกไว้ล่วงหน้า `torchvision` กับภาพจริง

## สรุป

ในบทเรียนนี้ คุณได้สำรวจวิธีการต่าง ๆ ที่ใช้ในการตรวจจับวัตถุอย่างรวดเร็ว!

## 🚀 โจทย์ท้าทาย

อ่านบทความและสมุดบันทึกเหล่านี้เกี่ยวกับ YOLO ซึ่งเป็นข้อมูลในอดีต โดยกล่าวถึง YOLO และ YOLOv2 รุ่นดั้งเดิม และใช้โค้ดยุค Keras 2 และ TensorFlow 1 ที่ไม่ได้รับการอัปเดตตั้งแต่ปี 2023 ดังนั้นให้อ่านเพื่อทำความเข้าใจแนวคิดแทนการนำไปรัน หากต้องการลองใช้ตัวตรวจจับด้วยตนเอง ให้ใช้โมเดล torchvision ที่ฝึกไว้ล่วงหน้าใน [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) หรือโมเดล [Ultralytics YOLO](https://docs.ultralytics.com/models/) ที่ยังได้รับการดูแล

* [บทความบล็อกที่ดี](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) อธิบาย YOLO (2018)
 * [เว็บไซต์อย่างเป็นทางการ](https://pjreddie.com/darknet/yolo/)
 * Yolo: [การนำไปใช้ใน Keras](https://github.com/experiencor/keras-yolo2) (เป็นข้อมูลในอดีต อัปเดตครั้งล่าสุดเมื่อมีนาคม 2023), [สมุดบันทึกแนะนำทีละขั้นตอน](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [การนำไปใช้ใน Keras](https://github.com/experiencor/keras-yolo2) (เป็นข้อมูลในอดีต), [สมุดบันทึกแนะนำทีละขั้นตอน](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [แบบทดสอบหลังเรียน](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## ทบทวนและศึกษาด้วยตนเอง

* [การตรวจจับวัตถุ](https://tjmachinelearning.com/lectures/1718/obj/) โดย Nikhil Sardana
* [การเปรียบเทียบอัลกอริทึมการตรวจจับวัตถุที่ดี](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [บททบทวนอัลกอริทึมการเรียนรู้เชิงลึกสำหรับการตรวจจับวัตถุ](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [บทนำสู่พื้นฐานของอัลกอริทึมการตรวจจับวัตถุแบบทีละขั้นตอน](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [การนำ Faster R-CNN มาใช้งานใน Python สำหรับการตรวจจับวัตถุ](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [งานที่ได้รับมอบหมาย: การตรวจจับวัตถุ](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->