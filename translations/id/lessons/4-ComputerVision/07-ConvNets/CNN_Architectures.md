# Arsitektur CNN yang Terkenal

### VGG-16

VGG-16 adalah jaringan yang meraih akurasi 92,7% dalam klasifikasi top-5 ImageNet pada tahun 2014. Jaringan ini memiliki struktur lapisan berikut:

![Lapisan ImageNet](../../../../../translated_images/id/vgg-16-arch1.d901a5583b3a51ba.webp)

Seperti yang Anda lihat, VGG mengikuti arsitektur piramida tradisional, yaitu rangkaian lapisan konvolusi-pooling.

![Piramida ImageNet](../../../../../translated_images/id/vgg-16-arch.64ff2137f50dd49f.webp)

> Gambar dari [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet adalah keluarga model yang diusulkan oleh Microsoft Research pada tahun 2015. Gagasan utama ResNet adalah menggunakan **blok residual**:

<img src="../../../../../translated_images/id/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Gambar dari [makalah ini](https://arxiv.org/pdf/1512.03385.pdf)

Alasan menggunakan jalur pintas identitas adalah agar lapisan kita memprediksi **perbedaan** antara hasil dari lapisan sebelumnya dan keluaran blok residual—karena itu disebut *residual*. Blok-blok tersebut jauh lebih mudah dilatih, dan kita dapat membangun jaringan yang sangat dalam dengan menumpuk banyak blok semacam itu (varian yang paling umum adalah ResNet-50, ResNet-101, dan ResNet-152, dengan angka yang menunjukkan jumlah lapisan).

Anda juga dapat menganggap jaringan ini mampu menyesuaikan kompleksitasnya dengan dataset. Pada awal pelatihan jaringan, nilai bobotnya kecil, dan sebagian besar sinyal melewati lapisan identitas jalur pintas. Seiring berjalannya pelatihan dan membesarnya bobot, signifikansi parameter jaringan meningkat, dan jaringan menyesuaikan diri untuk memenuhi daya ekspresif yang diperlukan agar dapat mengklasifikasikan gambar pelatihan dengan benar.

### Google Inception

Arsitektur Google Inception mengembangkan gagasan ini lebih jauh, dengan membangun setiap lapisan jaringan sebagai kombinasi dari beberapa jalur berbeda:

<img src="../../../../../translated_images/id/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Gambar dari [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Di sini, kita perlu menekankan peran konvolusi 1x1, karena pada awalnya konvolusi ini tampak tidak masuk akal. Mengapa kita perlu memproses gambar dengan filter 1x1? Namun, perlu diingat bahwa filter konvolusi juga bekerja dengan beberapa kanal kedalaman (awalnya berupa warna RGB, dan pada lapisan berikutnya berupa kanal untuk berbagai filter), dan konvolusi 1x1 digunakan untuk mencampur kanal masukan tersebut menggunakan bobot terlatih yang berbeda. Konvolusi ini juga dapat dipandang sebagai pengambilan sampel turun (pooling) pada dimensi kanal.

Berikut [artikel blog yang bagus](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) tentang topik ini, dan [makalah aslinya](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet adalah keluarga model berukuran lebih kecil yang cocok untuk perangkat seluler. Gunakan model ini jika sumber daya Anda terbatas dan Anda dapat mengorbankan sedikit akurasi. Gagasan utama di balik model ini adalah apa yang disebut **konvolusi separabel depthwise**, yang memungkinkan filter konvolusi direpresentasikan sebagai gabungan konvolusi spasial dan konvolusi 1x1 pada kanal kedalaman. Hal ini secara signifikan mengurangi jumlah parameter, sehingga ukuran jaringan menjadi lebih kecil dan jaringan juga lebih mudah dilatih dengan data yang lebih sedikit.

Berikut [artikel blog yang bagus tentang MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Kesimpulan

Dalam unit ini, Anda telah mempelajari konsep utama di balik jaringan saraf untuk visi komputer—jaringan konvolusional. Arsitektur di dunia nyata yang mendukung klasifikasi gambar, deteksi objek, bahkan jaringan pembuat gambar, semuanya didasarkan pada CNN, hanya saja dengan lebih banyak lapisan dan beberapa trik pelatihan tambahan.

## 🚀 Tantangan

Di buku catatan pendamping, terdapat catatan di bagian bawah tentang cara memperoleh akurasi yang lebih tinggi. Lakukan beberapa eksperimen untuk melihat apakah Anda dapat mencapai akurasi yang lebih tinggi.

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Tinjauan & Belajar Mandiri

Meskipun CNN paling sering digunakan untuk tugas visi komputer, CNN umumnya bagus untuk mengekstraksi pola berukuran tetap. Misalnya, jika kita menangani suara, kita juga dapat menggunakan CNN untuk mencari pola tertentu dalam sinyal audio—dalam hal ini, filternya akan berdimensi 1 (dan CNN ini disebut 1D-CNN). Selain itu, 3D-CNN terkadang digunakan untuk mengekstraksi fitur dalam ruang multidimensi, seperti peristiwa tertentu yang terjadi dalam video—CNN dapat menangkap pola tertentu dari perubahan fitur seiring waktu. Lakukan tinjauan dan belajar mandiri tentang tugas lain yang dapat dilakukan dengan CNN.

## [Tugas](lab/README.md)

Dalam praktikum ini, Anda diminta mengklasifikasikan berbagai ras kucing dan anjing. Gambar-gambar ini lebih kompleks daripada dataset MNIST dan memiliki dimensi yang lebih tinggi, serta jumlah kelasnya lebih dari 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->