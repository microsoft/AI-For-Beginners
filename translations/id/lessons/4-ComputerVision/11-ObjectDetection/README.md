# Deteksi Objek

Model klasifikasi gambar yang telah kita bahas sejauh ini menerima sebuah gambar dan menghasilkan hasil kategoris, seperti kelas 'angka' dalam masalah MNIST. Namun, dalam banyak kasus kita tidak hanya ingin mengetahui bahwa sebuah gambar menampilkan objek — kita ingin dapat menentukan lokasi tepatnya. Inilah tujuan dari **deteksi objek**.

## [Kuis sebelum pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Deteksi Objek](../../../../../translated_images/id/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Gambar dari [situs web YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Pendekatan Naif untuk Deteksi Objek

Jika kita ingin menemukan kucing dalam sebuah gambar, pendekatan yang sangat naif untuk deteksi objek adalah sebagai berikut:

1. Bagi gambar menjadi sejumlah petak
2. Jalankan klasifikasi gambar pada setiap petak.
3. Petak yang menghasilkan aktivasi cukup tinggi dapat dianggap memuat objek yang dimaksud.

![Deteksi Objek Naif](../../../../../translated_images/id/naive-detection.e7f1ba220ccd08c6.webp)

> *Gambar dari [Buku Catatan Latihan](ObjectDetection.ipynb)*

Namun, pendekatan ini jauh dari ideal karena algoritma hanya dapat menemukan kotak pembatas objek dengan sangat tidak akurat. Untuk menentukan lokasi dengan lebih tepat, kita perlu menjalankan semacam **regresi** untuk memprediksi koordinat kotak pembatas — dan untuk itu, kita memerlukan kumpulan data khusus.

## Regresi untuk Deteksi Objek

[Tulisan blog ini](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) memberikan pengantar yang bagus dan mudah dipahami tentang deteksi bentuk.

## Kumpulan Data untuk Deteksi Objek

Anda mungkin akan menjumpai kumpulan data berikut untuk tugas ini:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 kelas
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 kelas, kotak pembatas, dan mask segmentasi

![COCO](../../../../../translated_images/id/coco-examples.71bc60380fa6cceb.webp)

## Metrik Deteksi Objek

### Intersection over Union

Dalam klasifikasi gambar, kinerja algoritma mudah diukur. Namun, untuk deteksi objek, kita perlu mengukur ketepatan kelas sekaligus ketepatan lokasi kotak pembatas yang diperkirakan. Untuk yang terakhir, kita menggunakan metrik yang disebut **Intersection over Union** (IoU), yang mengukur seberapa besar dua kotak (atau dua area sembarang) saling tumpang tindih.

![IoU](../../../../../translated_images/id/iou_equation.9a4751d40fff4e11.webp)

> *Gambar 2 dari [tulisan blog yang sangat bagus tentang IoU ini](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Gagasannya sederhana — kita membagi luas irisan dua bangun dengan luas gabungannya. Untuk dua area yang identik, IoU bernilai 1, sedangkan untuk area yang sama sekali tidak beririsan, nilainya 0. Selain itu, nilainya berkisar dari 0 hingga 1. Biasanya, kita hanya mempertimbangkan kotak pembatas yang nilai IoU-nya melebihi nilai tertentu.

### Average Precision

Misalkan kita ingin mengukur seberapa baik suatu kelas objek $C$ dikenali. Untuk mengukurnya, kita menggunakan metrik **Average Precision** yang dihitung sebagai berikut:

1. Perhatikan kurva Precision-Recall yang menunjukkan ketepatan berdasarkan nilai ambang deteksi (dari 0 hingga 1).
2. Bergantung pada nilai ambangnya, jumlah objek yang terdeteksi dalam gambar serta nilai precision dan recall akan berbeda.
3. Kurvanya akan tampak seperti ini:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Gambar dari [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Average Precision untuk suatu kelas $C$ adalah luas di bawah kurva ini. Lebih tepatnya, sumbu Recall biasanya dibagi menjadi 10 bagian, lalu Precision dirata-ratakan pada semua titik tersebut:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP dan IoU

Kita hanya akan mempertimbangkan deteksi yang nilai IoU-nya melampaui nilai tertentu. Misalnya, dalam kumpulan data PASCAL VOC, biasanya $\mbox{IoU Threshold} = 0.5$ diasumsikan, sedangkan dalam COCO, AP diukur untuk berbagai nilai $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Gambar dari [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Mean Average Precision - mAP

Metrik utama untuk Deteksi Objek disebut **Mean Average Precision**, atau **mAP**. Nilainya adalah Average Precision yang dirata-ratakan untuk semua kelas objek, dan terkadang juga untuk berbagai $\mbox{IoU Threshold}$. Secara lebih terperinci, proses penghitungan **mAP** dijelaskan
[dalam tulisan blog ini](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), dan juga [di sini dengan contoh kode](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Non-Maximum Suppression

Detektor biasanya memprediksi beberapa kotak yang saling tumpang tindih untuk objek yang sama. Agar hanya tersisa satu kotak per objek, hampir semua detektor mengakhiri prosesnya dengan **Non-Maximum Suppression** (NMS):

1. Urutkan kotak berdasarkan skor keyakinan, lalu pertahankan kotak dengan skor tertinggi.
2. Buang semua kotak tersisa yang tumpang tindih dengan kotak yang dipertahankan dengan nilai IoU di atas ambang batas (misalnya 0.5) — kemungkinan besar kotak-kotak itu menggambarkan objek yang sama.
3. Ulangi proses untuk kotak-kotak yang tersisa.

Ambang batas **skor** terpisah membuang kotak dengan tingkat keyakinan rendah. Kedua parameter ini bersama-sama mengendalikan kompromi antara objek yang terlewat dan alarm palsu. Anda dapat mengimplementasikan IoU, NMS, dan AP sendiri di [buku catatan PyTorch](ObjectDetectionPyTorch.ipynb).

## Berbagai Pendekatan Deteksi Objek

Ada dua kelompok besar algoritma deteksi objek:

* **Jaringan Pengusul Region** (R-CNN, Fast R-CNN, Faster R-CNN). Gagasan utamanya adalah menghasilkan **Region of Interest** (ROI) lalu menjalankan CNN pada region tersebut untuk mencari aktivasi maksimum. Pendekatan ini agak mirip dengan pendekatan naif, kecuali ROI dihasilkan dengan cara yang lebih cerdas. Salah satu kelemahan utama metode ini adalah kecepatannya rendah karena kita perlu menjalankan pengklasifikasi CNN pada gambar berulang kali.
* **Satu lintasan** (YOLO, SSD, RetinaNet) Metode. Dalam arsitektur ini, jaringan dirancang untuk memprediksi kelas dan ROI dalam satu lintasan.

### R-CNN: CNN Berbasis Region

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) menggunakan [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) untuk menghasilkan struktur hierarkis region ROI, yang kemudian dilewatkan melalui ekstraktor fitur CNN dan pengklasifikasi SVM untuk menentukan kelas objek, serta regresi linear untuk menentukan *kotak pembatas* koordinat. [Makalah Resmi](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/id/rcnn1.cae407020dfb1d1f.webp)

> *Gambar dari van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/id/rcnn2.2d9530bb83516484.webp)

> *Gambar dari [blog ini](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Pendekatan ini mirip dengan R-CNN, tetapi region ditentukan setelah lapisan konvolusi diterapkan.

![FRCNN](../../../../../translated_images/id/f-rcnn.3cda6d9bb4188875.webp)

> Gambar dari [Makalah Resmi](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Gagasan utama pendekatan ini adalah menggunakan jaringan saraf untuk memprediksi ROI — yang disebut *Region Proposal Network*. [Makalah](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/id/faster-rcnn.8d46c099b87ef30a.webp)

> Gambar dari [makalah resmi](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Jaringan Konvolusional Penuh Berbasis Region

Algoritma ini bahkan lebih cepat daripada Faster R-CNN. Gagasan utamanya adalah sebagai berikut:

1. Kita mengekstrak fitur menggunakan ResNet-101
1. Fitur diproses oleh **Peta Skor Sensitif Posisi**. Setiap objek dari $C$ kelas dibagi menjadi $k\kali k$ region, dan kita melatih model untuk memprediksi bagian-bagian objek.
1. Untuk setiap bagian dari $k\kali k$ region, semua jaringan memberikan suara untuk kelas objek, lalu kelas objek dengan suara terbanyak dipilih.

![gambar r-fcn](../../../../../translated_images/id/r-fcn.13eb88158b99a3da.webp)

> Gambar dari [makalah resmi](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO adalah algoritma satu lintasan waktu nyata. Gagasan utamanya adalah sebagai berikut:

 * Gambar dibagi menjadi $S\kali S$ region
 * Untuk setiap region, **CNN** memprediksi $n$ objek yang mungkin, *koordinat kotak pembatas dan* probabilitas *keyakinan*=*confidence* * IoU.

 ![YOLO](../../../../../translated_images/id/yolo.a2648ec82ee8bb4e.webp)

> Gambar dari [makalah resmi](https://arxiv.org/abs/1506.02640)

### Algoritma Lain

* RetinaNet: [makalah resmi](https://arxiv.org/abs/1708.02002)
   - [Implementasi PyTorch di Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementasi Keras](https://github.com/fizyr/keras-retinanet) (historis, tidak diperbarui sejak Maret 2023)
   - [Deteksi Objek dengan RetinaNet](https://keras.io/examples/vision/retinanet/) dalam Keras Samples
* SSD (Single Shot Detector): [makalah resmi](https://arxiv.org/abs/1512.02325)

### Detektor Modern

Deteksi objek adalah bidang yang berkembang pesat, dan arsitektur di atas menjadi dasar bagi metode yang digunakan saat ini:

* Keluarga **YOLO** terus berkembang jauh melampaui versi aslinya (YOLOv2, v3, ... dan model [Ultralytics YOLO](https://docs.ultralytics.com/) yang terus dipelihara). Model-model ini populer untuk aplikasi waktu nyata dan mudah digunakan hanya dengan beberapa baris Python.
* **DETR** ([makalah](https://arxiv.org/abs/2005.12872)) menggunakan transformer untuk memprediksi *sekumpulan* kotak berukuran tetap secara langsung, sehingga tidak memerlukan NMS atau pengusulan region yang dirancang secara manual. Model DETR pralatih tersedia di pustaka [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Faster R-CNN, RetinaNet, SSD, dan detektor lain yang dilatih menggunakan COCO tersedia langsung di [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Dalam praktiknya, Anda biasanya akan memulai dengan model semacam itu lalu melakukan fine-tuning menggunakan data Anda sendiri.

## ✍️ Latihan: Deteksi Objek

Lanjutkan pembelajaran Anda melalui buku catatan berikut:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - pendekatan naif berbasis petak dan model regresi kotak pembatas sederhana di Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - implementasikan IoU, non-maximum suppression, dan Average Precision dari awal, lalu jalankan detektor objek pralatih `torchvision` pada gambar nyata.

## Kesimpulan

Dalam pelajaran ini, Anda telah meninjau secara singkat berbagai cara untuk melakukan deteksi objek!

## 🚀 Tantangan

Baca artikel dan buku catatan tentang YOLO berikut. Materi ini bersifat historis: isinya membahas YOLO asli dan YOLOv2 serta menggunakan kode era Keras 2 dan TensorFlow 1 yang tidak diperbarui sejak 2023. Jadi, bacalah untuk memahami gagasannya, bukan untuk menjalankannya. Untuk mencoba detektor sendiri, gunakan model torchvision pralatih di [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) atau model [Ultralytics YOLO](https://docs.ultralytics.com/models/) yang terus dipelihara.

* [Tulisan blog yang bagus](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) yang menjelaskan YOLO (2018)
 * [Situs resmi](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementasi Keras](https://github.com/experiencor/keras-yolo2) (historis, terakhir diperbarui Maret 2023), [buku catatan langkah demi langkah](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementasi Keras](https://github.com/experiencor/keras-yolo2) (historis), [buku catatan langkah demi langkah](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Kuis setelah pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Tinjauan & Belajar Mandiri

* [Deteksi Objek](https://tjmachinelearning.com/lectures/1718/obj/) oleh Nikhil Sardana
* [Perbandingan yang bagus antara algoritma deteksi objek](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Tinjauan Algoritma Deep Learning untuk Deteksi Objek](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Pengantar Langkah demi Langkah untuk Algoritma Dasar Deteksi Objek](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementasi Faster R-CNN dalam Python untuk Deteksi Objek](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Tugas: Deteksi Objek](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->