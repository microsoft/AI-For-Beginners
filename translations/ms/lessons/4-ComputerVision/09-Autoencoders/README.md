# Autoenkoder

Semasa melatih CNN, salah satu masalahnya ialah kita memerlukan banyak data berlabel. Dalam kes pengelasan imej, kita perlu mengasingkan imej kepada kelas yang berbeza, dan ini memerlukan usaha manual.

## [Kuiz prakuliah](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Namun, kita mungkin mahu menggunakan data mentah (tanpa label) untuk melatih pengekstrak ciri CNN, yang dikenali sebagai **pembelajaran terselia kendiri**. Daripada menggunakan label, kita akan menggunakan imej latihan sebagai input dan output rangkaian. Idea utama **autoenkoder** ialah kita akan mempunyai **rangkaian pengekod** yang menukarkan imej input kepada suatu **ruang pendam** (biasanya hanya vektor yang lebih kecil saiznya), kemudian **rangkaian penyahkod**, yang bertujuan membina semula imej asal.

> ✅ [autoenkoder](https://wikipedia.org/wiki/Autoencoder) ialah “sejenis rangkaian neural buatan yang digunakan untuk mempelajari pengekodan cekap bagi data tidak berlabel.”

Oleh sebab kita melatih autoenkoder untuk menangkap sebanyak mungkin maklumat daripada imej asal demi pembinaan semula yang tepat, rangkaian ini cuba mencari **benaman** terbaik bagi imej input untuk menangkap maknanya.

![Rajah Autoenkoder](../../../../../translated_images/ms/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Imej daripada [blog Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Senario penggunaan autoenkoder

Walaupun membina semula imej asal mungkin tidak kelihatan berguna dengan sendirinya, terdapat beberapa senario yang menjadikan autoenkoder sangat berguna:

* **Mengurangkan dimensi imej untuk visualisasi** atau **melatih benaman imej**. Biasanya, autoenkoder memberikan hasil yang lebih baik daripada PCA kerana ia mengambil kira sifat ruang imej dan ciri hierarki.
* **Penyingkiran hingar**, iaitu membuang hingar daripada imej. Oleh sebab hingar membawa banyak maklumat yang tidak berguna, autoenkoder tidak dapat memuatkan semuanya ke dalam ruang pendam yang agak kecil, lalu hanya menangkap bahagian penting imej. Semasa melatih model penyahhingar, kita bermula dengan imej asal dan menggunakan imej yang ditambah hingar secara buatan sebagai input untuk autoenkoder.
* **Peningkatan resolusi**, meningkatkan resolusi imej. Kita bermula dengan imej beresolusi tinggi dan menggunakan imej beresolusi lebih rendah sebagai input autoenkoder.
* **Model generatif**. Setelah kita melatih autoenkoder, bahagian penyahkod boleh digunakan untuk mencipta objek baharu bermula daripada vektor pendam rawak.

## Autoenkoder Variasi (VAE)

Autoenkoder tradisional mengurangkan dimensi data input dengan cara tertentu, sambil mengenal pasti ciri penting imej input. Walau bagaimanapun, vektor pendam selalunya tidak begitu bermakna. Dalam erti kata lain, jika kita mengambil set data MNIST sebagai contoh, bukan mudah untuk mengetahui digit yang sepadan dengan vektor pendam yang berbeza, kerana vektor pendam yang berdekatan tidak semestinya sepadan dengan digit yang sama.

Sebaliknya, untuk melatih *generatif* model, kita perlu memahami ruang pendam. Idea ini membawa kita kepada **autoenkoder variasi** (VAE).

VAE ialah autoenkoder yang belajar meramal *taburan statistik* parameter pendam, yang dipanggil **taburan pendam**. Sebagai contoh, kita mungkin mahu vektor pendam bertaburan secara normal dengan min z<sub>min</sub> dan sisihan piawai z<sub>sigma</sub> (min dan sisihan piawai kedua-duanya ialah vektor dengan dimensi d). Pengekod dalam VAE belajar meramal parameter tersebut, kemudian penyahkod mengambil vektor rawak daripada taburan ini untuk membina semula objek.

Ringkasnya:

 * Daripada vektor input, kita meramal `z_mean` dan `z_log_sigma` (bukannya meramal sisihan piawai itu sendiri, kita meramal logaritmanya)
 * Kita mengambil sampel vektor `sample` daripada taburan N(z<sub>min</sub>,exp(z<sub>log\_sigma</sub>))
 * Penyahkod cuba menyahkod imej asal menggunakan `sample` sebagai vektor input

 <img src="../../../../../translated_images/ms/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Imej daripada [catatan blog ini](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) oleh Isaak Dykeman

Autoenkoder variasi menggunakan fungsi kehilangan kompleks yang terdiri daripada dua bahagian:

* **Kehilangan pembinaan semula** ialah fungsi kehilangan yang menunjukkan sejauh mana imej yang dibina semula menghampiri imej sasaran (ia boleh berupa Ralat Kuasa Dua Min, atau MSE). Fungsi kehilangan ini sama seperti dalam autoenkoder biasa.
* **Kehilangan KL**, yang memastikan taburan pemboleh ubah pendam kekal hampir dengan taburan normal. Ia berasaskan konsep [divergence Kullback-Leibler](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) - metrik untuk menganggarkan keserupaan antara dua taburan statistik.

Satu kelebihan penting VAE ialah ia membolehkan kita menjana imej baharu dengan agak mudah, kerana kita mengetahui taburan untuk mengambil sampel vektor pendam. Sebagai contoh, jika kita melatih VAE dengan vektor pendam 2D pada MNIST, kita boleh mengubah komponen vektor pendam untuk mendapatkan digit yang berbeza:

<img alt="vaemnist" src="../../../../../translated_images/ms/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Imej oleh [Dmitry Soshnikov](http://soshnikov.com)

Perhatikan bagaimana imej beralih antara satu sama lain apabila kita mula mengambil vektor pendam daripada bahagian ruang parameter pendam yang berbeza. Kita juga boleh menggambarkan ruang ini dalam 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/ms/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Imej oleh [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Latihan: Autoenkoder

Ketahui lebih lanjut tentang autoenkoder dalam buku nota yang berkaitan ini:

* [Autoenkoder dalam TensorFlow](AutoencodersTF.ipynb)
* [Autoenkoder dalam PyTorch](AutoEncodersPyTorch.ipynb)

Bahagian VAE dalam buku nota TensorFlow menggunakan API mod graf legasi dan tidak serasi dengan Keras 3. Untuk pelaksanaan terkini, gunakan [contoh VAE Keras](https://keras.io/examples/generative/vae/).

## Sifat Autoenkoder

* **Khusus kepada data** - ia hanya berfungsi dengan baik pada jenis imej yang digunakan untuk melatihnya. Sebagai contoh, jika kita melatih rangkaian peningkatan resolusi menggunakan imej bunga, rangkaian itu tidak akan berfungsi dengan baik pada potret. Ini kerana rangkaian boleh menghasilkan imej beresolusi lebih tinggi dengan mengambil butiran halus daripada ciri yang dipelajari daripada set data latihan.
* **Berloss** - imej yang dibina semula tidak sama dengan imej asal. Sifat kehilangan ditentukan oleh *fungsi kehilangan* yang digunakan semasa latihan
* Berfungsi pada **data tidak berlabel**

## [Kuiz pascakelas](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Kesimpulan

Dalam pelajaran ini, anda telah mempelajari pelbagai jenis autoenkoder yang tersedia kepada saintis AI. Anda telah mempelajari cara membinanya dan menggunakannya untuk membina semula imej. Anda juga telah mempelajari tentang VAE dan cara menggunakannya untuk menjana imej baharu.

## 🚀 Cabaran

Dalam pelajaran ini, anda telah mempelajari penggunaan autoenkoder untuk imej. Namun, autoenkoder juga boleh digunakan untuk muzik! Lihat [MusicVAE](https://magenta.tensorflow.org/music-vae) projek Magenta, yang menggunakan autoenkoder untuk mempelajari cara membina semula muzik. Lakukan beberapa [eksperimen](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) dengan pustaka ini untuk melihat perkara yang boleh anda cipta.

## [Kuiz pascakelas](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Ulang Kaji & Pembelajaran Kendiri

Sebagai rujukan, baca lebih lanjut tentang autoenkoder dalam sumber berikut:

* [Membina Autoenkoder dalam Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Catatan blog di NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Autoenkoder Variasi Diterangkan](https://kvfrans.com/variational-autoencoders-explained/)
* [Autoenkoder Variasi Bersyarat](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Tugasan

Pada penghujung [buku nota ini menggunakan TensorFlow](AutoencodersTF.ipynb), anda akan menemui satu 'tugasan' - gunakannya sebagai tugasan anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->