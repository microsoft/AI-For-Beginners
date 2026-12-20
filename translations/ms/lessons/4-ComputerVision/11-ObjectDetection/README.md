# Pengesanan Objek

Model pengelasan imej yang telah kita pelajari setakat ini menerima imej dan menghasilkan keputusan kategorikal, seperti kelas 'nombor' dalam masalah MNIST. Namun, dalam banyak keadaan, kita bukan sekadar mahu mengetahui bahawa sesuatu gambar menggambarkan objek — kita mahu dapat menentukan lokasi tepat objek tersebut. Inilah tujuan **pengesanan objek**.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Pengesanan Objek](../../../../../translated_images/ms/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Imej daripada [laman web YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Pendekatan Naif untuk Pengesanan Objek

Andaikan kita mahu mencari kucing dalam gambar. Pendekatan yang sangat naif untuk pengesanan objek adalah seperti berikut:

1. Bahagikan gambar kepada beberapa jubin
2. Jalankan pengelasan imej pada setiap jubin.
3. Jubin yang menghasilkan pengaktifan yang cukup tinggi boleh dianggap mengandungi objek yang dimaksudkan.

![Pengesanan Objek Naif](../../../../../translated_images/ms/naive-detection.e7f1ba220ccd08c6.webp)

> *Imej daripada [Buku nota latihan](ObjectDetection.ipynb)*

Namun, pendekatan ini jauh daripada ideal kerana algoritma hanya dapat mengesan kotak pembatas objek dengan kurang tepat. Untuk menentukan lokasi dengan lebih tepat, kita perlu menjalankan sejenis **regresi** untuk meramalkan koordinat kotak pembatas — dan untuk itu, kita memerlukan set data khusus.

## Regresi untuk Pengesanan Objek

[Catatan blog ini](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) memberikan pengenalan yang mudah difahami tentang pengesanan bentuk.

## Set Data untuk Pengesanan Objek

Anda mungkin menemui set data berikut untuk tugasan ini:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 kelas
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 kelas, kotak pembatas dan topeng pembahagian

![COCO](../../../../../translated_images/ms/coco-examples.71bc60380fa6cceb.webp)

## Metrik Pengesanan Objek

### Persilangan atas Kesatuan

Untuk pengelasan imej, prestasi algoritma mudah diukur. Namun, bagi pengesanan objek, kita perlu mengukur ketepatan kelas serta kejituan lokasi kotak pembatas yang diramalkan. Untuk yang kedua, kita menggunakan ukuran yang dipanggil **Persilangan atas Kesatuan** (IoU), yang mengukur sejauh mana dua kotak (atau dua kawasan sebarang bentuk) bertindih.

![IoU](../../../../../translated_images/ms/iou_equation.9a4751d40fff4e11.webp)

> *Rajah 2 daripada [catatan blog yang sangat baik tentang IoU ini](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Konsepnya mudah — kita bahagikan luas persilangan antara dua rajah dengan luas kesatuannya. Bagi dua kawasan yang sama, IoU ialah 1, manakala bagi kawasan yang langsung tidak bertindih, nilainya ialah 0. Jika tidak, nilainya antara 0 hingga 1. Biasanya, kita hanya mengambil kira kotak pembatas yang IoU-nya melebihi nilai tertentu.

### Purata Kejituan

Katakan kita mahu mengukur sejauh mana sesuatu kelas objek $C$ dikenali. Untuk mengukurnya, kita menggunakan metrik **Purata Kejituan** , yang dikira seperti berikut:

1. Pertimbangkan lengkung Kejituan-Panggilan Semula, yang menunjukkan ketepatan bergantung pada nilai ambang pengesanan (dari 0 hingga 1).
2. Bergantung pada nilai ambang, bilangan objek yang dikesan dalam imej akan berbeza, begitu juga nilai kejituan dan panggilan semula.
3. Lengkungnya akan kelihatan seperti ini:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Imej daripada [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Purata Kejituan bagi kelas tertentu $C$ ialah luas di bawah lengkung ini. Secara lebih tepat, paksi Panggilan Semula biasanya dibahagikan kepada 10 bahagian, dan Kejituan dipuratakan merentas semua titik tersebut:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP dan IoU

Kita hanya akan mengambil kira pengesanan yang IoU-nya melebihi nilai tertentu. Contohnya, dalam set data PASCAL VOC, biasanya $\mbox{Ambang IoU} = 0.5$ diandaikan, manakala dalam COCO AP diukur pada nilai $\mbox{Ambang IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Imej daripada [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Purata Kejituan Min - mAP

Metrik utama untuk Pengesanan Objek dipanggil **Purata Kejituan Min**, atau **mAP**. Nilai Purata Kejituan yang dipuratakan merentas semua kelas objek dan kadangkala juga merentas $\mbox{Ambang IoU}$. Secara lebih terperinci, proses pengiraan **mAP** diterangkan
[dalam catatan blog ini](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), dan juga [di sini dengan contoh kod](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Penindasan Bukan Maksimum

Pengesan biasanya meramalkan beberapa kotak yang bertindih untuk objek yang sama. Untuk mengekalkan hanya satu kotak bagi setiap objek, hampir semua pengesan mengakhiri prosesnya dengan **Penindasan Bukan Maksimum** (NMS):

1. Isih kotak mengikut skor keyakinan dan kekalkan kotak yang terbaik.
2. Buang semua kotak yang selebihnya jika bertindih dengan kotak yang dikekalkan dan IoU-nya melebihi nilai ambang (contohnya 0.5) — besar kemungkinan kotak-kotak itu menggambarkan objek yang sama.
3. Ulangi proses ini dengan kotak yang masih tinggal.

Nilai **ambang skor** yang berasingan membuang kotak dengan keyakinan rendah. Kedua-dua parameter ini mengawal pertukaran antara objek yang terlepas dengan amaran palsu. Anda boleh melaksanakan IoU, NMS dan AP sendiri dalam [buku nota PyTorch](ObjectDetectionPyTorch.ipynb).

## Pendekatan Pengesanan Objek yang Berbeza

Terdapat dua kategori umum algoritma pengesanan objek:

* **Rangkaian Cadangan Kawasan** (R-CNN, Fast R-CNN, Faster R-CNN). Idea utamanya ialah menjana **Kawasan Minat** (ROI) dan menjalankan CNN padanya untuk mencari pengaktifan maksimum. Pendekatan ini agak serupa dengan pendekatan naif, kecuali ROI dijana dengan cara yang lebih bijak. Salah satu kelemahan utama kaedah ini ialah kelajuannya rendah kerana kita perlu menjalankan pengelas CNN pada imej berulang kali.
* **Satu laluan** (YOLO, SSD, RetinaNet) ialah kaedah yang mereka bentuk rangkaian untuk meramalkan kelas dan ROI dalam satu laluan.

### R-CNN: CNN Berasaskan Kawasan

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) menggunakan [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) untuk menjana struktur hierarki kawasan ROI, yang kemudiannya melalui pengekstrak ciri CNN dan pengelas SVM untuk menentukan kelas objek, serta regresi linear untuk menentukan *kotak pembatas* koordinat. [Kertas Rasmi](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/ms/rcnn1.cae407020dfb1d1f.webp)

> *Imej daripada van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/ms/rcnn2.2d9530bb83516484.webp)

> *Imej daripada [blog ini](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Pendekatan ini serupa dengan R-CNN, tetapi kawasan ditakrifkan selepas lapisan konvolusi digunakan.

![FRCNN](../../../../../translated_images/ms/f-rcnn.3cda6d9bb4188875.webp)

> Imej daripada [Kertas Rasmi](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Idea utama pendekatan ini ialah menggunakan rangkaian neural untuk meramalkan ROI — yang dipanggil *Rangkaian Cadangan Kawasan*. [Kertas](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/ms/faster-rcnn.8d46c099b87ef30a.webp)

> Imej daripada [kertas rasmi](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Rangkaian Konvolusi Penuh Berasaskan Kawasan

Algoritma ini lebih pantas daripada Faster R-CNN. Idea utamanya adalah seperti berikut:

1. Kita mengekstrak ciri menggunakan ResNet-101
1. Ciri diproses oleh **Peta Skor Sensitif Kedudukan**. Setiap objek daripada $C$ kelas dibahagikan kepada $k\kali k$ kawasan, dan kita melatih model untuk meramalkan bahagian objek.
1. Bagi setiap bahagian daripada $k\kali k$ kawasan, semua rangkaian mengundi kelas objek dan kelas objek dengan undian terbanyak dipilih.

![imej r-fcn](../../../../../translated_images/ms/r-fcn.13eb88158b99a3da.webp)

> Imej daripada [kertas rasmi](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO ialah algoritma satu laluan masa nyata. Idea utamanya adalah seperti berikut:

 * Imej dibahagikan kepada $S\kali S$ kawasan
 * Bagi setiap kawasan, **CNN** meramalkan $n$ objek yang berkemungkinan, *koordinat kotak pembatas dan* kebarangkalian *keyakinan*=*IoU.* * IoU.

 ![YOLO](../../../../../translated_images/ms/yolo.a2648ec82ee8bb4e.webp)

> Imej daripada [kertas rasmi](https://arxiv.org/abs/1506.02640)

### Algoritma Lain

* RetinaNet: [kertas rasmi](https://arxiv.org/abs/1708.02002)
   - [Pelaksanaan PyTorch dalam Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Pelaksanaan Keras](https://github.com/fizyr/keras-retinanet) (bersejarah, tidak dikemas kini sejak Mac 2023)
   - [Pengesanan Objek dengan RetinaNet](https://keras.io/examples/vision/retinanet/) dalam Keras Samples
* SSD (Single Shot Detector): [kertas rasmi](https://arxiv.org/abs/1512.02325)

### Pengesan Moden

Pengesanan objek ialah bidang yang berkembang pesat, dan seni bina di atas menjadi asas kepada kaedah yang digunakan hari ini:

* Keluarga **YOLO** terus berkembang jauh melangkaui versi asal (YOLOv2, v3, ... serta model [Ultralytics YOLO](https://docs.ultralytics.com/) yang diselenggara). Model ini popular untuk aplikasi masa nyata dan mudah digunakan dengan hanya beberapa baris Python.
* **DETR** ([kertas](https://arxiv.org/abs/2005.12872)) menggunakan transformer untuk meramalkan satu *set* kotak bersaiz tetap secara langsung, jadi ia tidak memerlukan NMS atau cadangan kawasan yang direka secara manual. Model DETR pralatih tersedia dalam pustaka [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Faster R-CNN, RetinaNet, SSD dan pengesan lain yang dilatih pada COCO tersedia sedia guna dalam [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Dalam praktiknya, anda biasanya akan bermula dengan model sedemikian dan memperhalusnya menggunakan data sendiri.

## ✍️ Latihan: Pengesanan Objek

Teruskan pembelajaran anda dalam buku nota berikut:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - pendekatan naif berasaskan jubin dan model regresi kotak pembatas ringkas dalam Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - laksanakan IoU, penindasan bukan maksimum dan Purata Kejituan dari awal, kemudian jalankan pengesan objek pralatih daripada `torchvision` pada imej sebenar.

## Kesimpulan

Dalam pelajaran ini, anda telah meninjau secara ringkas pelbagai cara untuk melaksanakan pengesanan objek!

## 🚀 Cabaran

Baca artikel dan buku nota ini tentang YOLO. Bahan-bahan ini bersifat bersejarah: kandungannya merangkumi YOLO asal dan YOLOv2 serta menggunakan kod era Keras 2 dan TensorFlow 1 yang tidak dikemas kini sejak 2023. Oleh itu, bacalah untuk memahami ideanya dan bukannya untuk menjalankannya. Untuk mencuba sendiri pengesan, gunakan model torchvision pralatih dalam [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) atau model [Ultralytics YOLO](https://docs.ultralytics.com/models/) yang diselenggara.

* [Catatan blog yang bagus](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) yang menerangkan YOLO (2018)
 * [Laman rasmi](https://pjreddie.com/darknet/yolo/)
 * Yolo: [pelaksanaan Keras](https://github.com/experiencor/keras-yolo2) (bersejarah, kali terakhir dikemas kini pada Mac 2023), [buku nota langkah demi langkah](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [pelaksanaan Keras](https://github.com/experiencor/keras-yolo2) (bersejarah), [buku nota langkah demi langkah](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Ulang Kaji & Pembelajaran Kendiri

* [Pengesanan Objek](https://tjmachinelearning.com/lectures/1718/obj/) oleh Nikhil Sardana
* [Perbandingan yang baik antara algoritma pengesanan objek](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Tinjauan Algoritma Pembelajaran Mendalam untuk Pengesanan Objek](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Pengenalan Langkah demi Langkah kepada Algoritma Asas Pengesanan Objek](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Pelaksanaan Faster R-CNN dalam Python untuk Pengesanan Objek](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Tugasan: Pengesanan Objek](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->