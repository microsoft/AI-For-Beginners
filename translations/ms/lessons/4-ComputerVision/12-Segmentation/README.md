# Segmentasi

Sebelum ini, kita telah mempelajari Pengesanan Objek, yang membolehkan kita mencari lokasi objek dalam imej dengan meramalkan *kotak pembatas*. Walau bagaimanapun, bagi sesetengah tugas, kita bukan sahaja memerlukan kotak pembatas, tetapi juga lokasi objek yang lebih tepat. Tugas ini dipanggil  **segmentasi**.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentasi boleh dianggap sebagai **pengelasan piksel**, manakala bagi **setiap** piksel imej, kita mesti meramalkan kelasnya (*latar belakang* sebagai salah satu kelas). Terdapat dua algoritma segmentasi utama:

* **Segmentasi semantik** hanya memberitahu kelas piksel, dan tidak membezakan antara objek berlainan daripada kelas yang sama
* **Segmentasi contoh** membahagikan kelas kepada contoh yang berlainan.

Contohnya, biri-biri ini ialah objek yang berbeza dalam segmentasi contoh, tetapi semua biri-biri diwakili oleh satu kelas dalam segmentasi semantik.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/ms/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Imej daripada [catatan blog ini](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Terdapat pelbagai seni bina rangkaian neural untuk segmentasi, tetapi semuanya mempunyai struktur yang sama. Dari satu segi, ia serupa dengan pengekod auto yang anda pelajari sebelum ini, tetapi matlamat kita bukan untuk membina semula imej asal; sebaliknya, kita mahu membina semula **topeng**. Oleh itu, rangkaian segmentasi mempunyai bahagian berikut:

* **Pengekod** mengekstrak ciri daripada imej input
* **Penyahkod** menukarkan ciri tersebut kepada **imej topeng**, dengan saiz yang sama dan bilangan saluran yang sepadan dengan bilangan kelas.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/ms/segm.92442f2cb42ff4fa.webp" width="80%">

> Imej daripada [penerbitan ini](https://arxiv.org/pdf/2001.05566.pdf)

Kita perlu menyebut secara khusus fungsi kehilangan yang digunakan untuk segmentasi. Apabila menggunakan pengekod auto klasik, kita perlu mengukur keserupaan antara dua imej, dan kita boleh menggunakan ralat kuasa dua min (MSE) untuk berbuat demikian. Dalam segmentasi, setiap piksel dalam imej topeng sasaran mewakili nombor kelas yang (dikodkan satu panas sepanjang dimensi ketiga), jadi kita perlu menggunakan fungsi kehilangan khusus untuk pengelasan — kehilangan entropi silang, yang dipuratakan merentas semua piksel. Jika topeng itu binari — **kehilangan entropi silang binari** (BCE) digunakan.

> ✅ Pengekodan satu panas ialah cara untuk mengekod label kelas menjadi vektor yang panjangnya sama dengan bilangan kelas. Lihat [artikel ini](https://datagy.io/sklearn-one-hot-encode/) tentang teknik ini.

## Segmentasi untuk Pengimejan Perubatan

Dalam pelajaran ini, kita akan melihat segmentasi digunakan dengan melatih rangkaian untuk mengenali nevus manusia (juga dikenali sebagai tahi lalat) dalam imej perubatan. Sumber imej ialah pangkalan data imej dermoskopik PH², yang diterangkan dalam [kertas kerja Mendonça dan rakan-rakan pada tahun 2013](https://doi.org/10.1109/EMBC.2013.6610779). Pautan arkib terdahulu tidak lagi tersedia, dan muat turun semasa yang dibenarkan serta syaratnya belum disahkan. Sebelum meneruskan, rujuk nota persediaan set data dalam salah satu buku nota. Set data ini mengandungi 200 imej daripada tiga kelas: nevus tipikal, nevus atipikal dan melanoma. Semua imej juga mengandungi **topeng** sepadan yang menandakan garis luar nevus.

> ✅ Teknik ini amat sesuai untuk jenis pengimejan perubatan ini, tetapi apakah aplikasi dunia sebenar lain yang dapat anda bayangkan?

<img alt="navi" src="../../../../../translated_images/ms/navi.2f20b727910110ea.webp"/>

> Imej daripada pangkalan data PH<sup>2</sup> Database

Kita akan melatih model untuk mensegmentasikan mana-mana nevus daripada latar belakangnya.

## ✍️ Latihan: Segmentasi Semantik

Buka buku nota di bawah untuk mengetahui lebih lanjut tentang pelbagai seni bina segmentasi semantik, berlatih menggunakannya dan melihatnya beraksi.

* [Segmentasi Semantik Pytorch](SemanticSegmentationPytorch.ipynb)
* [Segmentasi Semantik TensorFlow](SemanticSegmentationTF.ipynb)

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Kesimpulan

Segmentasi ialah teknik yang sangat berkuasa untuk pengelasan imej, yang melangkaui kotak pembatas kepada pengelasan pada peringkat piksel. Teknik ini digunakan dalam pengimejan perubatan dan pelbagai aplikasi lain.

## 🚀 Cabaran

Segmentasi badan hanyalah salah satu tugas lazim yang boleh kita lakukan menggunakan imej manusia. Tugas penting lain termasuk **pengesanan rangka** dan **pengesanan pose**. Cuba gunakan [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) untuk melihat cara pengesanan pose boleh digunakan.

## Ulasan & Pembelajaran Kendiri

Artikel [Wikipedia ini](https://wikipedia.org/wiki/Image_segmentation) memberikan gambaran keseluruhan yang baik tentang pelbagai aplikasi teknik ini. Ketahui sendiri lebih lanjut tentang subbidang segmentasi contoh dan segmentasi panoptik dalam bidang kajian ini.

## [Tugasan](lab/README.md)

Dalam makmal ini, cuba lakukan **segmentasi badan manusia** menggunakan [Set Data MADS Segmentasi Seluruh Badan](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) daripada Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->