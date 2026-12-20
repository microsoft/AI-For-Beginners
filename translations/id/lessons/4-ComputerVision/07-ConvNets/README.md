# Jaringan Saraf Konvolusional

Kita telah melihat sebelumnya bahwa jaringan saraf cukup baik dalam menangani gambar, dan bahkan perceptron satu lapis mampu mengenali angka tulisan tangan dari dataset MNIST dengan akurasi yang cukup baik. Namun, dataset MNIST sangat khusus, dan semua angka berada di tengah gambar, sehingga tugasnya lebih sederhana.

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Dalam kehidupan nyata, kita ingin dapat mengenali objek pada gambar tanpa bergantung pada lokasi persisnya. Visi komputer berbeda dari klasifikasi umum, karena ketika kita mencoba menemukan objek tertentu dalam gambar, kita memindai gambar untuk mencari **pola** tertentu dan kombinasinya. Misalnya, saat mencari kucing, pertama-tama kita mungkin mencari garis horizontal yang dapat membentuk kumis, lalu kombinasi kumis tertentu dapat memberi tahu kita bahwa gambar tersebut memang gambar kucing. Posisi relatif dan keberadaan pola tertentu itu penting, bukan posisi persisnya pada gambar.

Untuk mengekstrak pola, kita akan menggunakan konsep **filter konvolusional**. Seperti yang Anda ketahui, gambar direpresentasikan sebagai matriks 2D atau tensor 3D dengan kedalaman warna. Menerapkan filter berarti kita mengambil matriks **kernel filter** yang relatif kecil, lalu untuk setiap piksel pada gambar asli, kita menghitung rata-rata berbobot dengan titik-titik di sekitarnya. Kita dapat membayangkannya sebagai jendela kecil yang bergeser melintasi seluruh gambar dan merata-ratakan semua piksel sesuai bobot dalam matriks kernel filter.

![Filter Tepi Vertikal](../../../../../translated_images/id/filter-vert.b7148390ca0bc356.webp) | ![Filter Tepi Horizontal](../../../../../translated_images/id/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Gambar oleh Dmitry Soshnikov

Sebagai contoh, jika kita menerapkan filter tepi vertikal dan horizontal 3x3 pada angka MNIST, kita bisa mendapatkan sorotan (misalnya, nilai tinggi) di bagian yang terdapat tepi vertikal dan horizontal pada gambar asli kita. Dengan demikian, kedua filter tersebut dapat digunakan untuk "mencari" tepi. Demikian pula, kita dapat merancang berbagai filter untuk mencari pola tingkat rendah lainnya:

<img src="../../../../../translated_images/id/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Gambar [Bank Filter Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Namun, meskipun kita dapat merancang filter secara manual untuk mengekstrak pola tertentu, kita juga dapat merancang jaringan sedemikian rupa sehingga jaringan tersebut mempelajari pola secara otomatis. Inilah salah satu gagasan utama di balik CNN.

## Gagasan utama di balik CNN

Cara kerja CNN didasarkan pada gagasan-gagasan penting berikut:

* Filter konvolusional dapat mengekstrak pola
* Kita dapat merancang jaringan sedemikian rupa sehingga filter dilatih secara otomatis
* Kita dapat menggunakan pendekatan yang sama untuk menemukan pola dalam fitur tingkat tinggi, bukan hanya pada gambar asli. Dengan demikian, ekstraksi fitur CNN bekerja pada hierarki fitur, mulai dari kombinasi piksel tingkat rendah hingga kombinasi bagian gambar tingkat lebih tinggi.

![Ekstraksi Fitur Hierarkis](../../../../../translated_images/id/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Gambar dari [makalah oleh Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), berdasarkan [penelitian mereka](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Latihan: Jaringan Saraf Konvolusional

Mari kita lanjutkan menjelajahi cara kerja jaringan saraf konvolusional dan cara membuat filter yang dapat dilatih dengan mengerjakan notebook terkait:

* [Jaringan Saraf Konvolusional - PyTorch](ConvNetsPyTorch.ipynb)
* [Jaringan Saraf Konvolusional - TensorFlow](ConvNetsTF.ipynb)

## Arsitektur Piramida

Sebagian besar CNN yang digunakan untuk pemrosesan gambar mengikuti apa yang disebut arsitektur piramida. Lapisan konvolusional pertama yang diterapkan pada gambar asli biasanya memiliki jumlah filter yang relatif sedikit (8-16), yang berkorespondensi dengan berbagai kombinasi piksel, seperti garis horizontal/dan vertikal dari guratan. Pada tingkat berikutnya, kita mengurangi dimensi spasial jaringan dan menambah jumlah filter, yang berkorespondensi dengan lebih banyak kemungkinan kombinasi fitur sederhana. Di setiap lapisan, saat bergerak menuju pengklasifikasi akhir, dimensi spasial gambar berkurang dan jumlah filter bertambah.

Sebagai contoh, mari kita lihat arsitektur VGG-16, jaringan yang mencapai akurasi 92,7% pada klasifikasi top-5 ImageNet pada tahun 2014:

![Lapisan ImageNet](../../../../../translated_images/id/vgg-16-arch1.d901a5583b3a51ba.webp)

![Piramida ImageNet](../../../../../translated_images/id/vgg-16-arch.64ff2137f50dd49f.webp)

> Gambar dari [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Arsitektur CNN yang Paling Terkenal

[Lanjutkan mempelajari arsitektur CNN yang paling terkenal](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->