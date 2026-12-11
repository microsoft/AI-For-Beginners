# Pengesanan Objek

Model pengelasan imej yang telah kita pelajari setakat ini menerima imej dan menghasilkan keputusan kategori, seperti kelas 'nombor' dalam masalah MNIST. Walau bagaimanapun, dalam banyak keadaan kita bukan sekadar mahu mengetahui bahawa sesuatu gambar menggambarkan objek — kita mahu dapat menentukan lokasi tepatnya. Inilah tujuan **pengesanan objek**.

## [Kuiz prakuliah](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Pengesanan Objek](../../../../../translated_images/ms/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Imej daripada [laman web YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Pendekatan Naif untuk Pengesanan Objek

Andaikan kita mahu mencari kucing dalam gambar. Pendekatan naif untuk pengesanan objek adalah seperti berikut:

1. Bahagikan gambar kepada beberapa jubin
2. Jalankan pengelasan imej pada setiap jubin.
3. Jubin yang menghasilkan pengaktifan cukup tinggi boleh dianggap mengandungi objek yang dicari.

![Pengesanan Objek Naif](../../../../../translated_images/ms/naive-detection.e7f1ba220ccd08c6.webp)

> *Imej daripada [Buku nota latihan](ObjectDetection.ipynb)*

Walau bagaimanapun, pendekatan ini jauh daripada ideal kerana algoritma hanya dapat mencari kotak pembatas objek dengan kurang tepat. Untuk menentukan lokasi dengan lebih tepat, kita perlu menjalankan sejenis **regresi** untuk meramalkan koordinat kotak pembatas — dan untuk itu, kita memerlukan set data khusus.

## Regresi untuk Pengesanan Objek

[Catatan blog ini](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) memberikan pengenalan yang mudah difahami tentang pengesanan bentuk.

## Set Data untuk Pengesanan Objek

Anda mungkin menemui set data berikut untuk tugasan ini:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 kelas
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 kelas, kotak pembatas dan topeng segmentasi

![COCO](../../../../../translated_images/ms/coco-examples.71bc60380fa6cceb.webp)

## Metrik Pengesanan Objek

### Persilangan atas Kesatuan

Bagi pengelasan imej, prestasi algoritma mudah diukur. Namun, untuk pengesanan objek, kita perlu mengukur ketepatan kelas serta ketepatan lokasi kotak pembatas yang diramalkan. Untuk yang terakhir, kita menggunakan metrik yang dipanggil **Persilangan atas Kesatuan** (IoU), yang mengukur sejauh mana dua kotak (atau dua kawasan sewenang-wenangnya) bertindih.

![IoU](../../../../../translated_images/ms/iou_equation.9a4751d40fff4e11.webp)

> *Rajah 2 daripada [catatan blog yang sangat baik tentang IoU ini](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Konsepnya mudah — kita bahagikan luas persilangan antara dua bentuk dengan luas kesatuannya. Bagi dua kawasan yang serupa, IoU ialah 1, manakala bagi kawasan yang langsung tidak bertindih, nilainya ialah 0. Jika tidak, nilainya antara 0 hingga 1. Biasanya, kita hanya mengambil kira kotak pembatas yang IoU-nya melebihi nilai tertentu.

### Purata Ketepatan

Andaikan kita mahu mengukur sejauh mana sesuatu kelas objek $C$ dikenali. Untuk mengukurnya, kita menggunakan metrik **Purata Ketepatan** yang dikira seperti berikut:

1. Pertimbangkan lengkung Ketepatan-Ingat Semula yang menunjukkan ketepatan mengikut nilai ambang pengesanan (daripada 0 hingga 1).
2. Bergantung pada nilai ambang, kita akan mengesan lebih banyak atau lebih sedikit objek dalam imej, dengan nilai ketepatan dan ingat semula yang berbeza.
3. Lengkungnya akan kelihatan seperti ini:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Imej daripada [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Purata Ketepatan bagi kelas tertentu $C$ ialah luas di bawah lengkung ini. Secara lebih tepat, paksi Ingat Semula biasanya dibahagikan kepada 10 bahagian, dan Ketepatan dipuratakan pada semua titik tersebut:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP dan IoU

Kita hanya akan mengambil kira pengesanan yang IoU-nya melebihi nilai tertentu. Sebagai contoh, dalam set data PASCAL VOC, biasanya $\mbox{IoU Threshold} = 0.5$ diandaikan, manakala dalam COCO, AP diukur untuk nilai yang berbeza bagi $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Imej daripada [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Purata Ketepatan Min - mAP

Metrik utama untuk Pengesanan Objek dipanggil **Purata Ketepatan Min**, atau **mAP**. Nilai Purata Ketepatan yang dipuratakan merentas semua kelas objek, dan kadangkala juga merentas $\mbox{IoU Threshold}$. Proses pengiraan **mAP** dihuraikan
[dalam catatan blog ini](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), dan juga [di sini dengan contoh kod](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Penindasan Bukan Maksimum

Pengesan biasanya meramalkan beberapa kotak bertindih untuk objek yang sama. Untuk mengekalkan satu kotak sahaja bagi setiap objek, hampir setiap pengesan akan mengakhiri prosesnya dengan **Penindasan Bukan Maksimum** (NMS):

1. Isih kotak mengikut skor keyakinan dan kekalkan yang terbaik.
2. Singkirkan semua kotak yang selebihnya jika bertindih dengan kotak yang dikekalkan dengan IoU melebihi nilai ambang (contohnya 0.5) — besar kemungkinan kotak-kotak itu menggambarkan objek yang sama.
3. Ulangi proses ini dengan kotak yang masih berbaki.

Nilai ambang **skor** yang berasingan menyingkirkan kotak yang mempunyai keyakinan rendah. Bersama-sama, kedua-dua parameter ini mengawal imbangan antara objek yang terlepas dengan amaran palsu. Anda boleh melaksanakan IoU, NMS dan AP sendiri dalam [buku nota PyTorch](ObjectDetectionPyTorch.ipynb).

## Pendekatan Pengesanan Objek yang Berbeza

Terdapat dua kategori besar algoritma pengesanan objek:

* **Rangkaian Cadangan Kawasan** (R-CNN, Fast R-CNN, Faster R-CNN). Idea utamanya adalah untuk menjana **Kawasan Minat** (ROI) dan menjalankan CNN padanya untuk mencari pengaktifan maksimum. Kaedah ini agak serupa dengan pendekatan naif, kecuali ROI dijana dengan cara yang lebih bijak. Salah satu kelemahan utama kaedah ini ialah kelajuannya yang rendah kerana kita perlu menjalankan pengelas CNN pada imej berulang kali.
* **Satu laluan** (YOLO, SSD, RetinaNet) Kaedah. Dalam seni bina ini, kita mereka bentuk rangkaian supaya dapat meramalkan kelas dan ROI dalam satu laluan.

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
1. Ciri diproses oleh **Peta Skor Sensitif Kedudukan**. Setiap objek daripada $C$ kelas dibahagikan kepada $k\kali k$ kawasan, dan kita melatih model untuk meramalkan bahagian-bahagian objek.
1. Bagi setiap bahagian daripada $k\kali k$ kawasan, semua rangkaian mengundi untuk kelas objek, dan kelas objek dengan undian terbanyak dipilih.

![imej r-fcn](../../../../../translated_images/ms/r-fcn.13eb88158b99a3da.webp)

> Imej daripada [kertas rasmi](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO ialah algoritma satu laluan masa nyata. Idea utamanya adalah seperti berikut:

 * Imej dibahagikan kepada $S\kali S$ kawasan
 * Bagi setiap kawasan, **CNN** meramalkan $n$ objek yang mungkin, *koordinat* kotak pembatas dan *kebarangkalian*=*keyakinan* * IoU.

 ![YOLO](../../../../../translated_images/ms/yolo.a2648ec82ee8bb4e.webp)

> Imej daripada [kertas rasmi](https://arxiv.org/abs/1506.02640)

### Algoritma Lain

* RetinaNet: [kertas rasmi](https://arxiv.org/abs/1708.02002)
   - [Pelaksanaan PyTorch dalam Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Pelaksanaan Keras](https://github.com/fizyr/keras-retinanet)
   - [Pengesanan Objek dengan RetinaNet](https://keras.io/examples/vision/retinanet/) dalam Keras Samples
* SSD (Pengesan Satu Syot): [kertas rasmi](https://arxiv.org/abs/1512.02325)

### Pengesan Moden

Pengesanan objek ialah bidang yang berkembang pesat, dan seni bina di atas menjadi asas kepada kaedah yang digunakan pada masa kini:

* Keluarga **YOLO** terus berkembang jauh melangkaui versi asal (YOLOv2, v3, ... serta model [Ultralytics YOLO](https://docs.ultralytics.com/) yang diselenggara). Model ini popular untuk aplikasi masa nyata dan mudah digunakan hanya dengan beberapa baris Python.
* **DETR** ([kertas](https://arxiv.org/abs/2005.12872)) menggunakan transformer untuk meramalkan *set* kotak bersaiz tetap secara langsung, jadi ia tidak memerlukan NMS atau cadangan kawasan yang direka secara manual. Model DETR pralatih tersedia dalam pustaka [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Faster R-CNN, RetinaNet, SSD dan pengesan lain pralatih yang dilatih menggunakan COCO tersedia terus dalam [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Dalam amalan, anda biasanya akan bermula dengan model sedemikian dan memperhalusnya menggunakan data anda sendiri.

## ✍️ Latihan: Pengesanan Objek

Teruskan pembelajaran anda dalam buku nota berikut:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - pendekatan naif berasaskan jubin dan model regresi kotak pembatas ringkas dalam Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - laksanakan IoU, penindasan bukan maksimum dan Purata Ketepatan dari awal, kemudian jalankan pengesan objek pralatih `torchvision` pada imej sebenar.

## Kesimpulan

Dalam pelajaran ini, anda telah meninjau secara ringkas pelbagai cara untuk melaksanakan pengesanan objek!

## 🚀 Cabaran

Baca artikel dan buku nota tentang YOLO ini, kemudian cuba sendiri

* [Catatan blog yang bagus](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) yang menerangkan YOLO
 * [Laman rasmi](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Pelaksanaan Keras](https://github.com/experiencor/keras-yolo2), [buku nota langkah demi langkah](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Pelaksanaan Keras](https://github.com/experiencor/keras-yolo2), [buku nota langkah demi langkah](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Kuiz pascakelas](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Ulang Kaji & Pembelajaran Kendiri

* [Pengesanan Objek](https://tjmachinelearning.com/lectures/1718/obj/) oleh Nikhil Sardana
* [Perbandingan algoritma pengesanan objek yang baik](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Ulasan Algoritma Pembelajaran Mendalam untuk Pengesanan Objek](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Pengenalan Langkah demi Langkah kepada Algoritma Asas Pengesanan Objek](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Pelaksanaan Faster R-CNN dalam Python untuk Pengesanan Objek](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Tugasan: Pengesanan Objek](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->