# Segmentasi

Sebelumnya kita telah mempelajari Deteksi Objek, yang memungkinkan kita menemukan lokasi objek dalam gambar dengan memprediksi *kotak pembatasnya*. Namun, untuk beberapa tugas kita tidak hanya memerlukan kotak pembatas, tetapi juga pelokalan objek yang lebih presisi. Tugas ini disebut  **segmentasi**.

## [Kuis sebelum pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentasi dapat dipandang sebagai **klasifikasi piksel**, sedangkan untuk **setiap** piksel gambar kita harus memprediksi kelasnya (*latar belakang* yang merupakan salah satu kelas). Ada dua algoritme segmentasi utama:

* **Segmentasi semantik** hanya memberi tahu kelas piksel dan tidak membedakan objek-objek berbeda dari kelas yang sama
* **Segmentasi instans** membagi kelas menjadi instans-instans yang berbeda.

Misalnya, pada segmentasi instans, domba-domba ini adalah objek yang berbeda, tetapi pada segmentasi semantik semua domba direpresentasikan sebagai satu kelas.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/id/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Gambar dari [tulisan blog ini](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Ada berbagai arsitektur neural untuk segmentasi, tetapi semuanya memiliki struktur yang sama. Dalam hal tertentu, strukturnya mirip dengan autoencoder yang telah Anda pelajari sebelumnya. Namun, alih-alih menguraikan gambar asli, tujuan kita adalah menghasilkan sebuah **masker**. Dengan demikian, jaringan segmentasi memiliki bagian-bagian berikut:

* **Encoder** mengekstrak fitur dari gambar masukan
* **Decoder** mengubah fitur tersebut menjadi **gambar masker**, dengan ukuran yang sama dan jumlah kanal yang sesuai dengan jumlah kelas.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/id/segm.92442f2cb42ff4fa.webp" width="80%">

> Gambar dari [publikasi ini](https://arxiv.org/pdf/2001.05566.pdf)

Kita perlu menyebutkan secara khusus fungsi loss yang digunakan untuk segmentasi. Saat menggunakan autoencoder klasik, kita perlu mengukur kemiripan antara dua gambar, dan kita dapat menggunakan galat kuadrat rata-rata (MSE) untuk melakukannya. Dalam segmentasi, setiap piksel pada gambar masker target merepresentasikan nomor kelas (yang dienkode one-hot di sepanjang dimensi ketiga), jadi kita perlu menggunakan fungsi loss khusus untuk klasifikasi—loss cross-entropy, yang dirata-ratakan di seluruh piksel. Jika maskernya biner, gunakan **loss cross-entropy biner** (BCE) .

> ✅ Pengodean one-hot adalah cara untuk mengodekan label kelas menjadi vektor yang panjangnya sama dengan jumlah kelas. Simak [artikel ini](https://datagy.io/sklearn-one-hot-encode/) tentang teknik tersebut.

## Segmentasi untuk Pencitraan Medis

Dalam pelajaran ini, kita akan melihat segmentasi secara langsung dengan melatih jaringan untuk mengenali nevus pada manusia (yang juga dikenal sebagai tahi lalat) dalam gambar medis. Sumber gambar adalah basis data gambar dermoskopi PH², yang dijelaskan dalam [makalah Mendonça dan rekan-rekannya tahun 2013](https://doi.org/10.1109/EMBC.2013.6610779). Tautan arsip sebelumnya tidak lagi tersedia, dan unduhan resmi terkini beserta ketentuannya belum diverifikasi. Lihat catatan penyiapan dataset di salah satu notebook sebelum melanjutkan. Dataset ini berisi 200 gambar dari tiga kelas: nevus tipikal, nevus atipikal, dan melanoma. Semua gambar juga memiliki **masker** yang menandai batas nevus.

> ✅ Teknik ini sangat sesuai untuk jenis pencitraan medis ini, tetapi aplikasi dunia nyata apa lagi yang dapat Anda bayangkan?

<img alt="navi" src="../../../../../translated_images/id/navi.2f20b727910110ea.webp"/>

> Gambar dari PH<sup>2</sup> Database

Kita akan melatih model untuk mensegmentasikan nevus apa pun dari latar belakangnya.

## ✍️ Latihan: Segmentasi Semantik

Buka notebook di bawah ini untuk mempelajari lebih lanjut berbagai arsitektur segmentasi semantik, berlatih menggunakannya, dan melihat penerapannya.

* [Segmentasi Semantik PyTorch](SemanticSegmentationPytorch.ipynb)
* [Segmentasi Semantik TensorFlow](SemanticSegmentationTF.ipynb)

## [Kuis setelah pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Kesimpulan

Segmentasi adalah teknik yang sangat ampuh untuk klasifikasi gambar, yang melampaui kotak pembatas hingga klasifikasi tingkat piksel. Teknik ini digunakan dalam pencitraan medis dan berbagai aplikasi lainnya.

## 🚀 Tantangan

Segmentasi tubuh hanyalah salah satu tugas umum yang dapat kita lakukan dengan gambar orang. Tugas penting lainnya mencakup **deteksi kerangka** dan **deteksi pose**. Coba [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) untuk melihat bagaimana deteksi pose dapat digunakan.

## Tinjauan & Belajar Mandiri

Artikel [Wikipedia ini](https://wikipedia.org/wiki/Image_segmentation) memberikan gambaran umum yang baik tentang berbagai penerapan teknik ini. Pelajari lebih lanjut secara mandiri tentang subbidang segmentasi instans dan segmentasi panoptik dalam bidang kajian ini.

## [Tugas](lab/README.md)

Dalam praktikum ini, cobalah **segmentasi tubuh manusia** menggunakan [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) dari Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->