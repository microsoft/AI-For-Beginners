# Jaringan Adversarial Generatif

Pada bagian sebelumnya, kita telah mempelajari **model generatif**: model yang dapat menghasilkan gambar baru yang mirip dengan gambar dalam dataset pelatihan. VAE adalah contoh model generatif yang baik.

## [Kuis sebelum pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Namun, jika kita mencoba menghasilkan sesuatu yang benar-benar bermakna, seperti lukisan dengan resolusi yang wajar, menggunakan VAE, kita akan melihat bahwa pelatihannya tidak konvergen dengan baik. Untuk penggunaan ini, kita perlu mempelajari arsitektur lain yang secara khusus ditujukan untuk model generatif— **Jaringan Adversarial Generatif**, atau GAN.

Gagasan utama GAN adalah menggunakan dua jaringan neural yang dilatih saling berlawanan:

<img src="../../../../../translated_images/id/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Gambar oleh [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Sedikit kosakata:
> * **Generator** adalah jaringan yang menerima vektor acak dan menghasilkan gambar sebagai hasilnya
> * **Diskriminator** adalah jaringan yang menerima sebuah gambar dan harus menentukan apakah gambar tersebut asli (dari dataset pelatihan), atau dihasilkan oleh generator. Pada dasarnya, jaringan ini adalah pengklasifikasi gambar.

### Diskriminator

Arsitektur diskriminator tidak berbeda dari jaringan klasifikasi gambar biasa. Dalam kasus paling sederhana, jaringan ini dapat berupa pengklasifikasi fully-connected, tetapi kemungkinan besar berupa [jaringan konvolusional](../07-ConvNets/README.md).

> ✅ GAN yang menggunakan jaringan konvolusional disebut [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Diskriminator CNN terdiri atas lapisan-lapisan berikut: beberapa konvolusi+pooling (dengan ukuran spasial yang makin kecil) dan satu atau lebih lapisan fully-connected untuk mendapatkan "vektor fitur", lalu pengklasifikasi biner di bagian akhir.

> ✅ 'Pooling' dalam konteks ini adalah teknik untuk mengurangi ukuran gambar. "Lapisan pooling mengurangi dimensi data dengan menggabungkan keluaran kelompok neuron pada satu lapisan menjadi satu neuron pada lapisan berikutnya." - [sumber](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generator

Generator sedikit lebih rumit. Anggap saja generator sebagai diskriminator yang dibalik. Dimulai dari vektor laten (sebagai pengganti vektor fitur), generator memiliki lapisan fully-connected untuk mengubahnya menjadi ukuran yang diperlukan/bentuk, lalu dilanjutkan dengan dekonvolusi+peningkatan skala. Ini mirip dengan bagian *dekoder* dari [autoencoder](../09-Autoencoders/README.md).

> ✅ Karena lapisan konvolusi diimplementasikan sebagai filter linear yang melintasi gambar, dekonvolusi pada dasarnya mirip dengan konvolusi dan dapat diimplementasikan menggunakan logika lapisan yang sama.

<img src="../../../../../translated_images/id/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Gambar oleh [Dmitry Soshnikov](http://soshnikov.com)

### Melatih GAN

GAN disebut **adversarial** karena terjadi persaingan terus-menerus antara generator dan diskriminator. Selama persaingan ini, generator dan diskriminator sama-sama meningkat, sehingga jaringan belajar menghasilkan gambar yang semakin baik.

Pelatihan berlangsung dalam dua tahap:

* **Melatih diskriminator**. Tugas ini cukup mudah: kita menghasilkan sekumpulan gambar dengan generator, memberinya label 0 yang berarti gambar palsu, lalu mengambil sekumpulan gambar dari dataset masukan (dengan label 1, yaitu gambar asli). Kita memperoleh *loss diskriminator*, dan melakukan propagasi balik.
* **Melatih generator**. Ini sedikit lebih rumit karena kita tidak mengetahui keluaran yang diharapkan untuk generator secara langsung. Kita menggunakan seluruh jaringan GAN yang terdiri atas generator diikuti diskriminator, memberinya beberapa vektor acak, dan mengharapkan hasilnya bernilai 1 (yang menandakan gambar asli). Kemudian, kita membekukan parameter diskriminator (karena kita tidak ingin melatihnya pada tahap ini), lalu melakukan propagasi balik.

Selama proses ini, loss generator dan diskriminator tidak banyak menurun. Dalam situasi ideal, keduanya akan berosilasi, seiring dengan peningkatan kinerja kedua jaringan.

## ✍️ Latihan: GAN

* [Notebook GAN di TensorFlow/Keras](GANTF.ipynb)
* [Notebook GAN di PyTorch](GANPyTorch.ipynb)

### Masalah dalam pelatihan GAN

GAN dikenal sangat sulit dilatih. Berikut beberapa masalahnya:

* **Mode Collapse**. Generator menghasilkan variasi gambar yang terbatas dan dapat mengecoh diskriminator, alih-alih menangkap keragaman data pelatihan.
* **Sensitivitas terhadap hiperparameter**. Sering kali GAN sama sekali tidak konvergen, lalu penurunan learning rate yang tiba-tiba membuatnya konvergen.
* Menjaga **keseimbangan** antara generator dan diskriminator. Dalam banyak kasus, loss diskriminator dapat turun ke nol dengan relatif cepat, sehingga generator tidak dapat terus dilatih. Untuk mengatasinya, kita dapat mencoba menetapkan learning rate yang berbeda untuk generator dan diskriminator, atau melewatkan pelatihan diskriminator jika loss-nya sudah terlalu rendah.
* Melatih pada **resolusi tinggi**. Seperti masalah yang sama pada autoencoder, masalah ini muncul karena merekonstruksi terlalu banyak lapisan jaringan konvolusional menghasilkan artefak. Masalah ini biasanya diatasi dengan metode yang disebut **pertumbuhan progresif**, yaitu dengan melatih beberapa lapisan terlebih dahulu pada gambar beresolusi rendah, lalu "membuka" atau menambahkan lapisan. Solusi lainnya adalah menambahkan koneksi ekstra antarlapisan dan melatih beberapa resolusi sekaligus—lihat [makalah Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) untuk detailnya.

## Transfer Gaya

GAN adalah cara yang bagus untuk menghasilkan gambar artistik. Teknik menarik lainnya disebut **transfer gaya**, yang menggunakan satu **gambar konten**, dan menggambarnya ulang dengan gaya berbeda, menerapkan filter dari **gambar gaya**. 

Cara kerjanya adalah sebagai berikut:
* Kita mulai dengan gambar berisi derau acak (atau dengan gambar konten, tetapi agar lebih mudah dipahami, kita akan mulai dari derau acak)
* Tujuan kita adalah membuat gambar yang mirip dengan gambar konten sekaligus gambar gaya. Hal ini ditentukan oleh dua fungsi loss:
   - **Loss konten** dihitung berdasarkan fitur yang diekstrak CNN dari gambar saat ini dan gambar konten pada lapisan tertentu
   - **Loss gaya** dihitung antara gambar saat ini dan gambar gaya dengan cara cerdas menggunakan matriks Gram (detail lebih lanjut ada di [notebook contoh](StyleTransfer.ipynb))
* Untuk membuat gambar lebih halus dan menghilangkan derau, kita juga menambahkan **Loss variasi**, yang menghitung jarak rata-rata antara piksel yang bersebelahan
* Siklus optimisasi utama menyesuaikan gambar saat ini menggunakan penurunan gradien (atau algoritme optimisasi lainnya) untuk meminimalkan total loss, yaitu jumlah berbobot dari ketiga loss tersebut. 

## ✍️ Contoh: [Transfer Gaya](StyleTransfer.ipynb)

## Pendekatan modern: model gambar yang di-host

Saat ini, banyak generator dan editor gambar dibuat menggunakan model difusi, bukan GAN. Model difusi dimulai dari derau acak dan menghilangkannya sedikit demi sedikit dengan panduan prompt teks. Jika ingin mencoba model sejenis yang di-host, lab opsional [lab model gambar MAI](../X1-MAIVision/README.md) menunjukkan cara menghasilkan dan mengedit gambar. Lab ini memerlukan akun Azure, dikenai biaya untuk setiap gambar, dan diuji langsung menggunakan satu model pada 2026-12-11. Lab ini tidak menggantikan pelajaran ini: di sini Anda mempelajari cara generator dan diskriminator saling berlatih.

## [Kuis setelah pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Kesimpulan

Dalam pelajaran ini, Anda telah mempelajari GAN dan cara melatihnya. Anda juga telah mempelajari tantangan khusus yang dapat dihadapi jenis jaringan neural ini serta beberapa strategi untuk mengatasinya.

## 🚀 Tantangan

Kerjakan [notebook Transfer Gaya](StyleTransfer.ipynb) menggunakan gambar Anda sendiri.

## Tinjauan & Belajar Mandiri

Sebagai referensi, pelajari lebih lanjut tentang GAN melalui sumber-sumber berikut:

* Marco Pasini, [10 Pelajaran yang Saya Petik dari Melatih GAN Selama Satu Tahun](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), sebuah arsitektur GAN *de facto* yang patut dipertimbangkan
* [Membuat Seni Generatif menggunakan GAN di Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Tugas

Buka kembali salah satu dari dua notebook yang terkait dengan pelajaran ini dan latih ulang GAN menggunakan gambar Anda sendiri. Apa yang dapat Anda buat?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->