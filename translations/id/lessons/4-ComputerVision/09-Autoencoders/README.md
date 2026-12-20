# Autoencoder

Saat melatih CNN, salah satu masalahnya adalah kita membutuhkan banyak data berlabel. Dalam klasifikasi gambar, kita perlu memisahkan gambar ke dalam kelas-kelas yang berbeda, dan ini membutuhkan upaya manual.

## [Kuis sebelum pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Namun, kita mungkin ingin menggunakan data mentah (tanpa label) untuk melatih ekstraktor fitur CNN, yang disebut **pembelajaran swa-supervisi**. Alih-alih label, kita akan menggunakan gambar pelatihan sebagai masukan sekaligus keluaran jaringan. Gagasan utama **autoencoder** adalah kita akan memiliki **jaringan encoder** yang mengubah gambar masukan menjadi suatu **ruang laten** (biasanya berupa vektor berukuran lebih kecil), lalu **jaringan decoder**, yang bertujuan merekonstruksi gambar asli.

> ✅ Sebuah [autoencoder](https://wikipedia.org/wiki/Autoencoder) adalah "jenis jaringan saraf tiruan yang digunakan untuk mempelajari pengodean data tanpa label secara efisien."

Karena kita melatih autoencoder untuk menangkap informasi sebanyak mungkin dari gambar asli agar rekonstruksinya akurat, jaringan berupaya menemukan **embedding** gambar masukan terbaik untuk menangkap maknanya.л.

![Diagram Autoencoder](../../../../../translated_images/id/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Gambar dari [blog Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Skenario penggunaan Autoencoder

Meskipun merekonstruksi gambar asli tampaknya tidak berguna dengan sendirinya, ada beberapa skenario yang membuat autoencoder sangat berguna:

* **Mengurangi dimensi gambar untuk visualisasi** atau **melatih embedding gambar**. Biasanya, autoencoder memberikan hasil yang lebih baik daripada PCA karena mempertimbangkan sifat spasial gambar dan fitur hierarkis.
* **Menghilangkan derau**, yaitu menghilangkan derau dari gambar. Karena derau membawa banyak informasi yang tidak berguna, autoencoder tidak dapat menampung semuanya dalam ruang laten yang relatif kecil, sehingga hanya menangkap bagian gambar yang penting. Saat melatih model penghilang derau, kita memulai dengan gambar asli dan menggunakan gambar yang diberi derau buatan sebagai masukan autoencoder.
* **Super-resolusi**, meningkatkan resolusi gambar. Kita memulai dengan gambar beresolusi tinggi dan menggunakan gambar beresolusi lebih rendah sebagai masukan autoencoder.
* **Model generatif**. Setelah melatih autoencoder, bagian decoder dapat digunakan untuk membuat objek baru dari vektor laten acak.

## Autoencoder Variasional (VAE)

Autoencoder tradisional mengurangi dimensi data masukan dengan cara tertentu, dengan mencari fitur penting dari gambar masukan. Namun, vektor laten sering kali tidak memiliki makna yang jelas. Dengan kata lain, jika menggunakan dataset MNIST sebagai contoh, mencari tahu digit mana yang berkaitan dengan vektor laten yang berbeda bukanlah tugas mudah, karena vektor laten yang berdekatan belum tentu berkaitan dengan digit yang sama.

Di sisi lain, untuk melatih *generatif* model, kita sebaiknya memahami ruang laten. Gagasan ini mengarahkan kita pada **autoencoder variational** (VAE).

VAE adalah autoencoder yang belajar memprediksi *distribusi statistik* parameter laten, yang disebut **distribusi laten**. Sebagai contoh, kita mungkin ingin vektor laten berdistribusi normal dengan nilai rata-rata z<sub>mean</sub> dan simpangan baku z<sub>sigma</sub> (keduanya, nilai rata-rata dan simpangan baku, adalah vektor dengan dimensi d). Encoder dalam VAE belajar memprediksi parameter tersebut, lalu decoder mengambil vektor acak dari distribusi ini untuk merekonstruksi objek.

Ringkasnya:

 * Dari vektor masukan, kita memprediksi `z_mean` dan `z_log_sigma` (alih-alih memprediksi simpangan baku itu sendiri, kita memprediksi logaritmanya)
 * Kita mengambil sampel sebuah vektor `sample` dari distribusi N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * Decoder mencoba mendekode gambar asli menggunakan `sample` sebagai vektor masukan

 <img src="../../../../../translated_images/id/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Gambar dari [artikel blog ini](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) oleh Isaak Dykeman

Autoencoder variational menggunakan fungsi kerugian kompleks yang terdiri dari dua bagian:

* **Kerugian rekonstruksi** adalah fungsi kerugian yang menunjukkan seberapa dekat gambar hasil rekonstruksi dengan gambar target (fungsi ini dapat berupa Mean Squared Error, atau MSE). Fungsi kerugiannya sama seperti pada autoencoder biasa.
* **Kerugian KL**, yang memastikan distribusi variabel laten tetap mendekati distribusi normal. Kerugian ini didasarkan pada konsep [divergensi Kullback-Leibler](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) — metrik untuk memperkirakan kemiripan dua distribusi statistik.

Salah satu keunggulan penting VAE adalah kemampuannya menghasilkan gambar baru dengan relatif mudah, karena kita tahu distribusi yang digunakan untuk mengambil sampel vektor laten. Sebagai contoh, jika kita melatih VAE dengan vektor laten 2D pada MNIST, kita dapat mengubah komponen vektor laten untuk mendapatkan digit yang berbeda:

<img alt="vaemnist" src="../../../../../translated_images/id/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Gambar oleh [Dmitry Soshnikov](http://soshnikov.com)

Perhatikan bagaimana gambar berbaur satu sama lain saat kita mulai mengambil vektor laten dari bagian-bagian ruang parameter laten yang berbeda. Kita juga dapat memvisualisasikan ruang ini dalam 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/id/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Gambar oleh [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Latihan: Autoencoder

Pelajari lebih lanjut tentang autoencoder melalui notebook terkait berikut:

* [Autoencoder di TensorFlow](AutoencodersTF.ipynb)
* [Autoencoder di PyTorch](AutoEncodersPyTorch.ipynb)

Bagian VAE pada notebook TensorFlow menggunakan API mode grafik lama dan tidak kompatibel dengan Keras 3. Untuk implementasi terkini, gunakan [contoh VAE Keras](https://keras.io/examples/generative/vae/).

## Sifat-sifat Autoencoder

* **Spesifik terhadap data** - autoencoder hanya bekerja dengan baik pada jenis gambar yang digunakan untuk melatihnya. Sebagai contoh, jika kita melatih jaringan super-resolusi pada gambar bunga, jaringan tersebut tidak akan bekerja dengan baik pada foto potret. Ini karena jaringan dapat menghasilkan gambar beresolusi lebih tinggi dengan mengambil detail halus dari fitur yang dipelajari dari dataset pelatihan.
* **Lossy** - gambar hasil rekonstruksi tidak sama dengan gambar asli. Sifat kehilangan informasi ditentukan oleh *fungsi kerugian* yang digunakan selama pelatihan
* Bekerja pada **data tanpa label**

## [Kuis setelah pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Kesimpulan

Dalam pelajaran ini, Anda telah mempelajari berbagai jenis autoencoder yang tersedia bagi ilmuwan AI. Anda telah mempelajari cara membuatnya dan menggunakannya untuk merekonstruksi gambar. Anda juga telah mempelajari VAE dan cara menggunakannya untuk menghasilkan gambar baru.

## 🚀 Tantangan

Dalam pelajaran ini, Anda telah mempelajari penggunaan autoencoder untuk gambar. Namun, autoencoder juga dapat digunakan untuk musik! Lihat proyek Magenta [MusicVAE](https://magenta.tensorflow.org/music-vae) yang menggunakan autoencoder untuk mempelajari rekonstruksi musik. Lakukan beberapa [eksperimen](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) dengan pustaka ini untuk melihat apa yang dapat Anda buat.

## [Kuis setelah pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Tinjauan & Belajar Mandiri

Sebagai referensi, pelajari lebih lanjut tentang autoencoder melalui sumber-sumber berikut:

* [Membangun Autoencoder di Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Artikel blog di NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Penjelasan Autoencoder Variasional](https://kvfrans.com/variational-autoencoders-explained/)
* [Autoencoder Variasional Kondisional](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Tugas

Di bagian akhir [notebook ini menggunakan TensorFlow](AutoencodersTF.ipynb), Anda akan menemukan sebuah 'tugas' — gunakan tugas tersebut sebagai pekerjaan Anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->