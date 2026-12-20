# Framework Jaringan Saraf

Seperti yang telah kita pelajari, agar dapat melatih jaringan saraf secara efisien, kita perlu melakukan dua hal:

* Mengoperasikan tensor, misalnya mengalikan, menjumlahkan, dan menghitung beberapa fungsi seperti sigmoid atau softmax
* Menghitung gradien semua ekspresi untuk melakukan optimisasi penurunan gradien

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Meskipun `numpy` pustaka dapat melakukan bagian pertama, kita memerlukan mekanisme untuk menghitung gradien. Dalam [framework kita](../04-OwnFramework/OwnFramework.ipynb) yang telah kita kembangkan di bagian sebelumnya, kita harus memprogram semua fungsi turunan secara manual di dalam `backward` metode, yang melakukan propagasi balik. Idealnya, framework memberi kita kesempatan untuk menghitung gradien dari *ekspresi apa pun* yang dapat kita definisikan.

Hal penting lainnya adalah kemampuan melakukan komputasi di GPU, atau unit komputasi khusus lainnya, seperti [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Pelatihan jaringan saraf dalam memerlukan *banyak sekali* komputasi, dan kemampuan untuk memparalelkan komputasi tersebut di GPU sangatlah penting.

> ✅ Mem **paralelkan** komputasi berarti menjalankan bagian-bagian yang independen secara bersamaan, misalnya pada banyak unit pemrosesan di dalam GPU atau di beberapa perangkat.

Dua framework jaringan saraf yang banyak digunakan adalah [TensorFlow](https://www.tensorflow.org/) dan [PyTorch](https://pytorch.org/). Keduanya menyediakan operasi tensor dan diferensiasi otomatis. [Keras](https://keras.io/keras_3/) menawarkan API tingkat lebih tinggi untuk membangun dan melatih model; Keras 3 dapat menggunakan TensorFlow, PyTorch, atau JAX sebagai backend-nya. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) menyediakan alat pelatihan tingkat lebih tinggi untuk PyTorch.

API tingkat rendah | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API tingkat tinggi| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 juga dapat dijalankan dengan PyTorch atau JAX, jadi tabel ini menunjukkan pasangan yang umum, bukan satu-satunya pilihan.

**API tingkat rendah** di kedua framework memungkinkan Anda membangun apa yang disebut **graf komputasi**. Graf ini menentukan cara menghitung keluaran (biasanya fungsi kerugian) dengan parameter masukan yang diberikan, dan dapat dijalankan untuk komputasi di GPU, jika tersedia. Terdapat fungsi untuk mendiferensiasikan graf komputasi ini dan menghitung gradien, yang kemudian dapat digunakan untuk mengoptimalkan parameter model.

**API tingkat tinggi** mempermudah pembuatan dan pelatihan jaringan saraf. Model sederhana dapat berupa rangkaian lapisan, sedangkan model yang lebih kompleks dapat memiliki cabang atau lapisan bersama. Keras menyediakan `fit` metode; pustaka lain mungkin mengatur antarmuka pelatihannya dengan cara yang berbeda.

API tingkat tinggi memungkinkan Anda membangun jaringan saraf umum dengan sangat cepat tanpa perlu mencemaskan banyak detail. Sementara itu, API tingkat rendah menawarkan kendali yang jauh lebih besar atas proses pelatihan, sehingga banyak digunakan dalam penelitian, saat Anda menangani arsitektur jaringan saraf yang baru.

Penting juga untuk memahami bahwa Anda dapat menggunakan kedua API secara bersamaan. Misalnya, Anda dapat mengembangkan arsitektur lapisan jaringan sendiri menggunakan API tingkat rendah, lalu menggunakannya di dalam jaringan yang lebih besar yang dibuat dan dilatih dengan API tingkat tinggi. Atau, Anda dapat mendefinisikan jaringan menggunakan API tingkat tinggi sebagai rangkaian lapisan, lalu menggunakan loop pelatihan tingkat rendah buatan sendiri untuk melakukan optimisasi. Kedua API menggunakan konsep dasar yang sama dan dirancang agar dapat bekerja sama dengan baik.

## Pembelajaran

Dalam kursus ini, sebagian besar materi tersedia untuk PyTorch dan TensorFlow. Anda dapat memilih framework yang diinginkan dan hanya mempelajari notebook yang sesuai. Jika Anda belum yakin framework mana yang akan dipilih, bacalah beberapa diskusi di internet tentang **PyTorch vs. TensorFlow**. Anda juga dapat mencoba kedua framework untuk mendapatkan pemahaman yang lebih baik.

Jika memungkinkan, kita akan menggunakan API tingkat tinggi agar lebih sederhana. Namun, kami yakin penting untuk memahami cara kerja jaringan saraf dari dasar. Karena itu, pada awalnya kita akan menggunakan API tingkat rendah dan tensor. Namun, jika Anda ingin segera mulai dan tidak ingin menghabiskan banyak waktu mempelajari detail ini, Anda dapat melewatinya dan langsung membuka notebook API tingkat tinggi.

## ✍️ Latihan: Framework

Lanjutkan pembelajaran Anda dengan notebook berikut:

API tingkat rendah | [Notebook TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API tingkat tinggi| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Setelah menguasai framework-framework tersebut, mari kita mengulas kembali konsep overfitting.

# Overfitting

Overfitting adalah konsep yang sangat penting dalam pembelajaran mesin, dan sangat penting untuk memahaminya dengan benar!

Perhatikan masalah berikut: mendekati 5 titik (yang direpresentasikan oleh `x` pada grafik di bawah):

![linear](../../../../../translated_images/id/overfit1.f24b71c6f652e59e.webp) | ![terlalu sesuai](../../../../../translated_images/id/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Model linear, 2 parameter** | **Model nonlinier, 7 parameter**
Kesalahan pelatihan = 5.3 | Kesalahan pelatihan = 0
Kesalahan validasi = 5.1 | Kesalahan validasi = 20

* Di sebelah kiri, kita melihat pendekatan garis lurus yang baik. Karena jumlah parameternya memadai, model dapat menangkap pola distribusi titik dengan tepat.
* Di sebelah kanan, model terlalu kompleks. Karena kita hanya memiliki 5 titik sementara model memiliki 7 parameter, model dapat menyesuaikan diri sedemikian rupa hingga melewati semua titik, sehingga kesalahan pelatihan menjadi 0. Namun, akibatnya model tidak dapat memahami pola yang tepat di balik data, sehingga kesalahan validasinya sangat tinggi.

Sangat penting untuk menemukan keseimbangan yang tepat antara kompleksitas model (jumlah parameter) dan jumlah sampel pelatihan.

## Penyebab terjadinya overfitting

  * Data pelatihan tidak cukup
  * Model terlalu kompleks
  * Terlalu banyak derau pada data masukan

## Cara mendeteksi overfitting

Seperti yang dapat Anda lihat pada grafik di atas, overfitting dapat dideteksi dari kesalahan pelatihan yang sangat rendah dan kesalahan validasi yang tinggi. Biasanya selama pelatihan, kita akan melihat kesalahan pelatihan dan validasi mulai menurun, lalu pada suatu titik kesalahan validasi mungkin berhenti menurun dan mulai meningkat. Ini menandakan terjadinya overfitting dan menunjukkan bahwa kita sebaiknya menghentikan pelatihan pada titik ini (atau setidaknya menyimpan snapshot model).

![overfitting](../../../../../translated_images/id/Overfitting.408ad91cd90b4371.webp)

## Cara mencegah overfitting

Jika Anda melihat overfitting terjadi, Anda dapat melakukan salah satu hal berikut:

 * Menambah jumlah data pelatihan
 * Mengurangi kompleksitas model
 * Menggunakan suatu [teknik regularisasi](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), seperti [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), yang akan kita bahas nanti.

## Overfitting dan Trade-off Bias-Varians

Overfitting sebenarnya merupakan kasus dari masalah yang lebih umum dalam statistika, yang disebut [Trade-off Bias-Varians](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Jika kita mempertimbangkan berbagai sumber kesalahan pada model, kita dapat melihat dua jenis kesalahan:

* **Kesalahan bias** disebabkan oleh algoritme kita yang tidak mampu menangkap hubungan antara data pelatihan dengan benar. Hal ini dapat terjadi karena model kita tidak cukup kompleks (**underfitting**).
* **Kesalahan varians**, disebabkan oleh model yang mendekati derau pada data masukan, alih-alih hubungan yang bermakna (**overfitting**).

Dalam kerangka bias-varians, model dengan varians tinggi menyesuaikan diri dengan derau dalam data pelatihan. Akibatnya, kesalahan pelatihan dapat terus menurun sementara kesalahan validasi mulai meningkat. **Penghentian dini** berarti mengakhiri pelatihan saat kesalahan validasi tidak lagi membaik. Regularisasi adalah cara lain untuk mengurangi overfitting. Keduanya tidak menjamin bahwa model akan mampu melakukan generalisasi dengan baik.

## Kesimpulan

Dalam pelajaran ini, Anda telah mempelajari perbedaan antara berbagai API untuk dua framework AI terpopuler, TensorFlow dan PyTorch. Selain itu, Anda juga mempelajari topik yang sangat penting, yaitu overfitting.

## 🚀 Tantangan

Di notebook yang disertakan, Anda akan menemukan 'tugas' di bagian bawah; kerjakan notebook tersebut dan selesaikan tugas-tugasnya.

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Tinjauan & Belajar Mandiri

Cari tahu lebih lanjut tentang topik berikut:

- TensorFlow
- PyTorch
- Overfitting

Ajukan pertanyaan berikut kepada diri sendiri:

- Apa perbedaan antara TensorFlow dan PyTorch?
- Apa perbedaan antara overfitting dan underfitting?

## [Tugas](lab/README.md)

Dalam praktikum ini, Anda diminta menyelesaikan dua masalah klasifikasi menggunakan jaringan fully connected satu lapis dan multilapis dengan PyTorch atau TensorFlow.

* [Petunjuk](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->