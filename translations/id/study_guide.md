# Panduan Belajar

Panduan ini membantu Anda merencanakan perjalanan belajar melalui kursus AI for Beginners. Panduan ini menunjukkan dari mana harus memulai, apa yang perlu dilakukan di setiap pelajaran, berapa lama waktu yang perlu dialokasikan, dan cara mengetahui bahwa Anda siap melanjutkan ke tahap berikutnya. Panduan ini tidak menggantikan pelajaran. Halaman dan notebook setiap pelajaran tetap menjadi sumber informasi utama.

Pemeriksaan tautan: tautan dalam panduan ini diperiksa pada 11 Desember 2026.

Halaman terkait: [README kursus](./README.md), [panduan pemecahan masalah](./troubleshoot.md), dan [panduan penyiapan](./lessons/0-course-setup/setup.md).

## Daftar Isi

- [Pilih jalur Anda](#choose-your-path)
- [Sebelum memulai](#before-you-begin)
- [Jalur belajar](#learning-path)
- [Tips belajar](#study-tips)
- [Terus belajar](#keep-learning)
- [Masalah umum](#common-problems)

## Pilih jalur Anda

Pilih baris yang paling sesuai dengan Anda. Anda dapat mengubah jalur kapan saja.

| Jika Anda... | Mulai di sini | Lalu |
| -- | -- | -- |
| Baru mengenal AI | [Pelajaran 1](./lessons/1-Intro/README.md), lalu ikuti [Jalur belajar](#learning-path) secara berurutan | Kerjakan satu pelajaran sekaligus. Kerjakan kuis dan satu notebook untuk setiap pelajaran. |
| Waktu terbatas | Rute [kilat](#fast-track) di bawah | Kembali nanti untuk pelajaran yang Anda lewati. |
| Sudah cukup memahami machine learning | [Sudah mengenal ML?](#already-know-ml) di bawah | Baca sekilas pelajaran yang sudah Anda kuasai. Berhenti untuk mengerjakan notebook yang masih baru bagi Anda. |
| Tanpa GPU atau akun cloud | [Tanpa GPU, tanpa akun cloud](#no-gpu-no-cloud-account) di bawah | Mulailah secara lokal. Anda tidak memerlukan akun untuk memulai. |
| Memilih antara TensorFlow dan PyTorch | [TensorFlow atau PyTorch?](#tensorflow-or-pytorch) di bawah | Pilih salah satu dan tetap gunakan pilihan itu. |
| Penasaran dengan model bahasa yang dihosting | [Model lokal atau yang dihosting](#local-or-hosted-ai-models) di bawah | Selesaikan pelajaran inti terlebih dahulu. Model yang dihosting bersifat opsional. |

### Baru mengenal AI

1. Baca bagian [Sebelum memulai](#before-you-begin) dalam panduan ini.
2. Pemanasan opsional: [contoh ramah bagi pemula](./examples/README.md) adalah program mandiri yang singkat. Periksa halaman tersebut untuk mengetahui versi Python yang diperlukan. Notebook kursus membutuhkan Python 3.11 atau 3.12.
3. Ikuti [Jalur belajar](#learning-path) mulai dari Pelajaran 1. Kursus ini direncanakan berlangsung selama 12 minggu dengan sekitar dua pelajaran per minggu, tetapi Anda dapat mempelajarinya dengan lebih santai.

### Rute kilat

Urutan ini mempertahankan satu alur sepanjang kursus: dasar-dasar jaringan saraf, visi, teks, model bahasa, dan etika. Urutan ini melewati pelajaran simbolik, pelajaran membuat framework sendiri, dan pelajaran visi lanjutan.

| Urutan | Pelajaran | Alasan pelajaran ini disertakan dalam rute kilat |
| -- | -- | -- |
| 1 | [Pelajaran 1: Pengantar dan Sejarah AI](./lessons/1-Intro/README.md) | Memberikan kosakata untuk memahami semua materi lainnya. |
| 2 | [Pelajaran 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Model pertama Anda yang dapat dilatih. |
| 3 | [Pelajaran 5: Pengantar Framework dan Overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Memperkenalkan framework pilihan Anda dan overfitting. |
| 4 | [Pelajaran 7: Jaringan Saraf Konvolusional](./lessons/4-ComputerVision/07-ConvNets/README.md) | Gagasan inti di balik model gambar modern. |
| 5 | [Pelajaran 8: Jaringan Pra-latih dan Transfer Learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Sebagian besar proyek dimulai dengan menggunakan kembali model yang sudah ada. |
| 6 | [Pelajaran 13: Representasi Teks](./lessons/5-NLP/13-TextRep/README.md) | Cara teks diubah menjadi angka. |
| 7 | [Pelajaran 14: Embedding](./lessons/5-NLP/14-Embeddings/README.md) | Kata-kata sebagai vektor. |
| 8 | [Pelajaran 16: Jaringan Saraf Berulang](./lessons/5-NLP/16-RNN/README.md) | Model untuk urutan. |
| 9 | [Pelajaran 18: Transformer](./lessons/5-NLP/18-Transformers/README.md) | Arsitektur di balik model bahasa saat ini. |
| 10 | [Pelajaran 20: Model Bahasa Besar Pra-latih](./lessons/5-NLP/20-LangModels/README.md) | Menggunakan model bahasa yang telah dilatih sebelumnya. |
| 11 | [Pelajaran 24: Etika AI dan AI yang Bertanggung Jawab](./lessons/7-Ethics/README.md) | Jangan lewatkan pelajaran ini. |

Perkiraan waktu untuk seluruh rangkaian: sekitar 12 hingga 21 jam, tidak termasuk lab. Penjelasan tentang perkiraan ini tersedia di bagian [Sebelum memulai](#before-you-begin).

### Sudah mengenal ML?

Anda dapat memulai kursus dari bagian tengah. Pelajaran-pelajaran ini dibangun berdasarkan gagasan di Bagian III (jaringan saraf), jadi baca sekilas Pelajaran 3 sampai 5 terlebih dahulu. Pelajaran 5 memperkenalkan notebook framework, sehingga Anda dapat dengan cepat memahami gaya TensorFlow atau PyTorch yang digunakan dalam kursus.

| Tujuan Anda | Mulai dari | Catatan |
| -- | -- | -- |
| Visi komputer | [Pelajaran 7: Jaringan Saraf Konvolusional](./lessons/4-ComputerVision/07-ConvNets/README.md) | Pelajaran 6 membahas pemrosesan gambar dengan OpenCV. Kerjakan pelajaran ini jika Anda belum pernah menggunakan OpenCV. |
| Pemrosesan bahasa alami | [Pelajaran 13: Representasi Teks](./lessons/5-NLP/13-TextRep/README.md) | Baca [README bagian NLP](./lessons/5-NLP/README.md) terlebih dahulu. README tersebut mencantumkan catatan tentang pustaka. |
| Model bahasa | [Pelajaran 18: Transformer](./lessons/5-NLP/18-Transformers/README.md), lalu [Pelajaran 20](./lessons/5-NLP/20-LangModels/README.md) | Pelajaran 14 dan Pelajaran 16 memberikan latar belakang yang berguna. |
| Pembelajaran penguatan, algoritme genetika, atau agen | [Bagian VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Pelajaran-pelajaran ini sebagian besar tidak bergantung pada pelajaran lainnya. |

### Tanpa GPU, tanpa akun cloud

Anda dapat mengikuti seluruh kursus di komputer sendiri. Halaman [Cara menjalankan kode](./lessons/0-course-setup/how-to-run.md) menyatakan bahwa Anda dapat mengikutinya tanpa akun Azure, langganan, atau kunci API model.

- Mulailah dengan pelajaran awal. Pelajaran tersebut menggunakan contoh-contoh kecil.
- Pelajaran visi dan NLP selanjutnya melatih model yang lebih besar. Teks pelajaran menyebutkan bahwa beberapa tugas "tidak mudah diselesaikan dengan CPU" (Pelajaran 8), dan README bagian NLP merekomendasikan GPU untuk model berukuran besar. Jika pelatihan berjalan lambat, gunakan opsi yang lebih kecil (lihat [Tips belajar](#study-tips)) atau baca keluaran tersimpan notebook alih-alih menjalankannya kembali.
- Di Windows bawaan, TensorFlow 2.11 dan versi lebih baru tidak mendukung GPU CUDA. Halaman cara menjalankan kode menyarankan WSL2, Linux, atau penggunaan CPU.
- Binder membatasi sebagian akses web, sehingga notebook yang mengunduh kumpulan data atau model mungkin gagal dijalankan di sana.
- Tersedia opsi GPU gratis, seperti Google Colab, tetapi Anda tidak membutuhkannya untuk memulai.

### TensorFlow atau PyTorch?

Sebagian besar pelajaran menyediakan dua versi notebook. Pelajaran 5 menyatakan bahwa Anda dapat memilih framework yang diinginkan dan hanya mengerjakan notebook yang sesuai. Namun, bacalah setidaknya satu versi secara menyeluruh karena notebook juga memuat teori.

| Pelajaran | Yang tersedia |
| -- | -- |
| 2, 3, 4, 6, 21 | Tidak ada pemisahan PyTorch atau TensorFlow. Notebook ini tidak mengimpor salah satu framework tersebut. |
| 5 | PyTorch, TensorFlow dengan Keras (tingkat rendah), dan Keras (tingkat tinggi). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Satu notebook PyTorch dan satu notebook TensorFlow. |
| 8 | Transfer learning PyTorch dan TensorFlow. Notebook "Adversarial Cat" hanya tersedia untuk TensorFlow. |
| 11 | Dua notebook yang mengajarkan hal berbeda. Notebook TensorFlow membahas pendekatan petak naif dan regresi kotak pembatas di Keras. Notebook PyTorch membuat IoU, non-maximum suppression, dan Average Precision, lalu menjalankan detektor yang telah dilatih sebelumnya. Baca keduanya. |
| 19 | Hanya TensorFlow. |
| 20 | Hanya PyTorch. |
| 23, 24 | Tanpa framework. Pelajaran 23 menggunakan NetLogo. Pelajaran 24 berupa bacaan. |

Periksa halaman pelajaran sebelum memasang apa pun. Misalnya, pelajaran NLP memiliki satu berkas persyaratan untuk notebook PyTorch dan berkas lain untuk notebook TensorFlow. Notebook pengenalan entitas bernama TensorFlow juga memerlukan kumpulan data yang harus Anda unduh dari Kaggle terlebih dahulu.

### Model AI lokal atau yang dihosting

Ini sesuai dengan bagian "Pilih jalur Anda" di [README kursus](./README.md).

| | Jalur lokal (mulai di sini) | Jalur yang dihosting (opsional) |
| -- | -- | -- |
| Lokasi model dijalankan | Di komputer Anda | Di proyek Microsoft Foundry milik Anda |
| Yang Anda perlukan | Tanpa akun Azure, langganan, atau kunci API | Langganan Azure dan autentikasi masuk Microsoft Entra ID |
| Biaya | Perangkat keras Anda sendiri | Penggunaan dapat dikenai biaya |
| Pihak yang mengelola model | Anda | Layanan tersebut. Model dipensiunkan sesuai jadwal yang dipublikasikan. |

Pelajaran inti tidak memerlukan jalur yang dihosting. Notebook contoh Pelajaran 20 menjalankan model secara lokal. Pelajaran tentang model yang dihosting bersifat opsional: [lab model gambar MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) memerlukan akun Azure, dikenai biaya per gambar, dan belum diuji dengan layanan aktif. Jika mencoba model yang dihosting, periksa [jadwal penghentian](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) terlebih dahulu dan lihat pelajaran untuk mengetahui model yang digunakan saat ini.

## Sebelum memulai

### Yang perlu Anda ketahui

- **Dasar-dasar Python.** Anda sebaiknya mampu membaca skrip pendek: variabel, perulangan, fungsi, dan daftar. Anda tidak perlu menjadi ahli.
- **Matematika tingkat sekolah.** Rata-rata, probabilitas sederhana, dan gagasan tentang grafik sudah cukup untuk memulai. Pelajaran akan menjelaskan sisanya sambil berjalan, termasuk gradient descent.
- **Rasa ingin tahu.** Anda akan mengubah kode dan melihat apa yang terjadi.

Kursus ini tidak mengajarkan matematika tingkat lanjut. README menyarankan buku teks untuk mempelajarinya.

### Siapkan komputer Anda

1. Baca [Memulai Kurikulum Ini](./lessons/0-course-setup/setup.md).
2. Ikuti [Cara menjalankan kode](./lessons/0-course-setup/how-to-run.md). Jalur lokal menggunakan miniconda dan lingkungan bernama `ai4beg`.
3. Gunakan Python 3.11 atau 3.12. Panduan [pemecahan masalah](./troubleshoot.md) menyebutkan bahwa versi Keras, TensorFlow, dan Gensim yang dipatok tidak dapat dipasang pada rilis Python yang lebih lama atau lebih baru.
4. Pisahkan dependensi pelajaran yang tidak kompatibel ke dalam lingkungan berbeda, seperti yang disarankan halaman cara menjalankan kode.

Jika belum ingin memasang apa pun, Anda dapat membaca pelajaran di GitHub dan melihat keluaran tersimpan di notebook.

### Arti tingkat dalam panduan ini

Pelajaran tidak diberi label tingkat. Panduan ini menggunakan tiga label sebagai bantuan perencanaan:

| Label | Arti |
| -- | -- |
| Pemula | Sebagian besar berupa bacaan dan sedikit perubahan kode. Dapat dijalankan dengan cepat di laptop. |
| Menengah | Anda melatih model atau bekerja dengan kumpulan data yang lebih besar. Bersiaplah untuk menunggu. |
| Lanjutan | Pustaka tambahan dan unduhan berukuran besar diperlukan; GPU sangat membantu. |

### Tentang perkiraan waktu

Semua waktu dalam panduan ini adalah perkiraan untuk perencanaan, bukan jaminan. Rentang waktu didasarkan pada banyaknya bacaan dan notebook dalam sebuah pelajaran. Perkiraan ini mengasumsikan:

- Membaca halaman pelajaran dan mengerjakan kuis: 20 hingga 40 menit.
- Mengerjakan satu notebook: 45 hingga 90 menit.
- Lab: tambahkan 1 hingga 3 jam.

Waktu tersebut tidak termasuk penyiapan, pengunduhan kumpulan data dan model, serta proses pelatihan yang lama. Waktu yang Anda perlukan bergantung pada perangkat keras Anda.

### Kuis

Setiap pelajaran memiliki kuis sebelum kuliah dan kuis setelah kuliah. Kuis tersebut tidak berisiko tinggi. Kuis pertama mempersiapkan Anda untuk topik yang akan dipelajari, sedangkan kuis kedua membantu Anda mengingatnya. Semua kuis tersedia di [aplikasi kuis daring](https://ff-quizzes.netlify.app/), dan setiap pelajaran memiliki tautan ke kuisnya sendiri. Anda juga dapat menjalankan aplikasi kuis secara lokal dari `etc/quiz-app` folder tersebut, seperti yang dijelaskan oleh [README kursus](./README.md#quizzes) .

### Hal-hal yang dapat dikenai biaya

- Kursus inti di komputer Anda sendiri tidak memerlukan layanan berbayar.
- Jalur model yang dihosting bersifat opsional dan dapat membebankan biaya ke langganan Azure Anda. Lab gambar MAI dikenai biaya per gambar.
- Mesin GPU cloud (misalnya, mesin virtual Azure) juga dapat dikenai biaya. Periksa harga dan matikan mesin setelah selesai.

## Jalur belajar

Jalur ini mengikuti bagian-bagian kursus. Di setiap tabel, "Lakukan ini" mencantumkan kegiatan dari folder pelajaran. Item yang ditandai **Opsional** atau **Tambahan** dapat dilewati.

Untuk setiap pelajaran, rutinitas dalam [langkah belajar mandiri](./lessons/0-course-setup/setup.md) dapat digunakan dengan baik:

1. Ikuti kuis sebelum kuliah.
2. Baca halaman pelajaran.
3. Jalankan notebook dan coba tantangannya.
4. Ikuti kuis setelah kuliah.
5. Kerjakan lab atau tugas, jika ada.

### Tahap 1: Dasar-dasar (Pelajaran 1 dan 2)

**Tujuan:** Memahami apa itu AI, bagaimana perkembangannya, dan bagaimana AI simbolik merepresentasikan pengetahuan.

**Persiapan:** Tidak perlu menyiapkan apa pun untuk membaca Pelajaran 1. Pelajaran 2 memiliki notebook, jadi selesaikan [penyiapan](#set-up-your-computer) terlebih dahulu.

| Urutan | Pelajaran | Yang harus dilakukan | Framework | Perkiraan waktu |
| -- | -- | -- | -- | -- |
| 1 | [Pengantar dan Sejarah AI](./lessons/1-Intro/README.md) | Kuis, bacaan, tantangan. Tugas (opsional): [Game Jam](./lessons/1-Intro/assignment.md), esai singkat. | Tidak ada | 20 hingga 40 menit, ditambah sekitar 1 jam untuk esai |
| 2 | [Representasi Pengetahuan dan Sistem Pakar](./lessons/2-Symbolic/README.md) | Kuis, bacaan. Notebook: [Animals](./lessons/2-Symbolic/Animals.ipynb) (sistem pakar), [Family Ontology](./lessons/2-Symbolic/FamilyOntology.ipynb), [Concept Graph](./lessons/2-Symbolic/MSConceptGraph.ipynb). Tugas (opsional): [Build an Ontology](./lessons/2-Symbolic/assignment.md). | Tidak ada | 2 hingga 4 jam untuk ketiga notebook |

**Pemeriksaan.** Anda siap melanjutkan jika dapat:

- Menjelaskan perbedaan antara AI lemah dan AI kuat, serta mendeskripsikan Uji Turing.
- Membedakan pendekatan top-down dengan pendekatan bottom-up dalam AI.
- Menjelaskan perbedaan antara inferensi maju dan mundur dalam sistem pakar.
- Mendeskripsikan ontologi dan memberikan contoh sederhana.

### Tahap 2: Jaringan saraf (Pelajaran 3 hingga 5)

**Tujuan:** Membangun jaringan saraf secara manual, lalu melihat bagaimana framework mempermudahnya. Belajar mengenali overfitting.

**Persiapan:** Python dan Jupyter sudah berfungsi di komputer Anda. Pilih TensorFlow atau PyTorch sekarang.

| Urutan | Pelajaran | Yang harus dilakukan | Framework | Perkiraan waktu |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Kuis, bacaan, [notebook Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Lab: [klasifikasi multikelas](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Satu notebook | 1 hingga 2 jam, lab +1 hingga 3 jam |
| 4 | [Perceptron Berlapis dan Membuat Framework Sendiri](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Kuis, bacaan, [notebook OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Lab: [MNIST dengan framework Anda sendiri](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Satu notebook | 1 hingga 2 jam, lab +1 hingga 3 jam |
| 5 | [Pengantar Framework dan Overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Kuis, bacaan. Salah satu: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow dengan Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), atau [Keras (tingkat tinggi)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Lab: [klasifikasi dengan PyTorch atau TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 hingga 3 jam, lab +1 hingga 3 jam |

Gambaran umum [bagian](./lessons/3-NeuralNetworks/README.md) memperkenalkan model neuron. Jika ingin belajar dengan cepat, Pelajaran 5 menyebutkan bahwa Anda dapat melewati notebook tingkat rendah dan langsung beralih ke notebook tingkat tinggi.

**Pemeriksaan.** Anda siap melanjutkan jika dapat:

- Mendeskripsikan neuron buatan sebagai masukan, bobot, dan fungsi aktivasi.
- Menjelaskan dengan kata-kata sendiri fungsi gradient descent dan backpropagation.
- Melatih model pada digit MNIST dan melaporkan akurasinya.
- Menjelaskan cara mendeteksi overfitting dan menyebutkan satu cara untuk menguranginya.

### Tahap 3: Visi komputer (Pelajaran 6 hingga 12, ditambah materi tambahan)

**Tujuan:** Bekerja dengan gambar: memproses, mengklasifikasikan, membuat, menemukan objek di dalamnya, dan memberi label pada piksel.

**Persiapan:** Nyaman dengan materi pemeriksaan Tahap 2. Beberapa notebook di sini mengunduh kumpulan data atau model terlatih.

| Urutan | Pelajaran | Yang harus dilakukan | Framework | Perkiraan waktu |
| -- | -- | -- | -- | -- |
| 6 | [Pengantar Visi Komputer. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [notebook OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Lab: [mendeteksi gerakan dengan aliran optik](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 hingga 2 jam, lab +1 hingga 3 jam |
| 7 | [Jaringan Saraf Konvolusional](./lessons/4-ComputerVision/07-ConvNets/README.md) | Satu notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) atau [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Bacaan: [arsitektur CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Lab: [wajah hewan peliharaan](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 hingga 2 jam, lab +1 hingga 3 jam |
| 8 | [Jaringan Terlatih dan Transfer Learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Satu notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) atau [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Bacaan: [Trik Pelatihan](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Tambahan: [Kucing Adversarial](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Lab: [hewan peliharaan Oxford](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 hingga 3 jam, lab +1 hingga 3 jam |
| 9 | [Autoencoder dan VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Satu notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) atau [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Tugasnya adalah aktivitas di bagian akhir notebook TensorFlow. | PyTorch, TensorFlow | 1 hingga 2 jam |
| 10 | [Generative Adversarial Networks dan Transfer Gaya](./lessons/4-ComputerVision/10-GANs/README.md) | Satu notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) atau [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Opsional: [Transfer Gaya](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 hingga 3 jam |
| 11 | [Deteksi Objek](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Kedua notebook mengajarkan hal yang berbeda: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) dan [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Lab: [deteksi kepala](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 hingga 2 jam per notebook, lab +1 hingga 3 jam |
| 12 | [Segmentasi Semantik. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Satu notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) atau [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Lab: [segmentasi tubuh](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), yang memerlukan pengunduhan kumpulan data secara manual dari Kaggle. | PyTorch, TensorFlow | 1 hingga 2 jam, lab +1 hingga 3 jam |
| Opsional | [Membuat dan menyunting gambar dengan model gambar MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [notebook MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Dihosting, memerlukan akun Azure, dikenakan biaya per gambar, dan belum divalidasi secara langsung. Lihat pelajaran untuk model terkini. | Model yang dihosting | 1 hingga 2 jam, ditambah penyiapan Azure |
| Tambahan | [Jaringan Multimodal, CLIP, dan VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [notebook CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Lihat pelajaran | 1 hingga 2 jam |

Catatan untuk tahap ini:

- Pelajaran 15 juga menawarkan [pelatihan Word2Vec dan FastText dengan Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Pelajaran ini melatih vektor Anda sendiri dan membandingkannya dalam pengklasifikasi berita. Gunakan [persyaratan terpisah](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) dengan Python 3.11 atau 3.12.
- README [Pelajaran 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) menyebutkan bahwa bagian VAE pada notebook TensorFlow menggunakan API lama yang tidak didukung Keras 3, dan mengarahkan ke contoh Keras sebagai gantinya.
- README [Pelajaran 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) menandai artikel YOLO sebagai materi historis. Bacalah untuk memahami gagasannya.
- Lab MAI membuat dan menyunting gambar. Lab ini tidak mengklasifikasikan atau mendeteksi, jadi tidak menggantikan Pelajaran 7 hingga 12.

**Pemeriksaan.** Anda siap melanjutkan jika dapat:

- Memuat gambar dengan OpenCV dan menerapkan filter atau operasi sederhana.
- Menjelaskan fungsi filter pada jaringan konvolusional dan arti arsitektur piramida.
- Mendeskripsikan transfer learning dan menggunakan jaringan terlatih sebagai ekstraktor fitur.
- Menjelaskan cara generator dan diskriminator saling berlatih.
- Mendefinisikan IoU dan penekanan nonmaksimum, serta menjelaskan apa yang ditambahkan segmentasi pada deteksi.

### Tahap 4: Pemrosesan bahasa alami (Pelajaran 13 hingga 20)

**Tujuan:** Mengubah teks menjadi angka, mempelajari embedding kata, lalu beralih dari jaringan berulang ke transformer dan model bahasa.

**Persiapan:** Baca [README bagian NLP](./lessons/5-NLP/README.md) sebelum memasang apa pun. README ini menjelaskan catatan tentang pustaka dan kiat memori GPU. Disebutkan bahwa berkas persyaratan pelajaran sudah usang dan tidak boleh dipasang tanpa perubahan.

| Urutan | Pelajaran | Yang harus dilakukan | Framework | Perkiraan waktu |
| -- | -- | -- | -- | -- |
| 13 | [Representasi Teks. BoW dan TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Satu notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) atau [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Tugas: [notebook](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 hingga 2 jam |
| 14 | [Embedding. Word2Vec dan GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Satu notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) atau [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Tugas: [notebook](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 hingga 2 jam |
| 15 | [Pemodelan Bahasa](./lessons/5-NLP/15-LanguageModeling/README.md) | Satu notebook CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) atau [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Lab: [melatih model skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 hingga 2 jam, lab +1 hingga 3 jam |
| 16 | [Jaringan Saraf Berulang](./lessons/5-NLP/16-RNN/README.md) | Satu notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) atau [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Tugas: [notebook](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 hingga 2 jam |
| 17 | [Jaringan Berulang Generatif](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Satu notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) atau [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Lab: [pembuatan teks tingkat kata](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 hingga 2 jam, lab +1 hingga 3 jam |
| 18 | [Transformer dan BERT](./lessons/5-NLP/18-Transformers/README.md) | Satu notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) atau [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Tugas: [lihat pelajaran](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 hingga 2 jam |
| 19 | [Pengenalan Entitas Bernama](./lessons/5-NLP/19-NER/README.md) | [notebook NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Lab: [entitas medis](./lessons/5-NLP/19-NER/lab/README.md), yang memerlukan kumpulan data yang diunduh setelah mendaftar. | Hanya TensorFlow | 1 hingga 2 jam, lab +1 hingga 3 jam |
| 20 | [Model Bahasa Besar Terlatih](./lessons/5-NLP/20-LangModels/README.md) | [notebook GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Model dijalankan secara lokal. Opsi yang dihosting dalam pelajaran bersifat opsional. | Hanya PyTorch | 1 hingga 2 jam |

Catatan untuk tahap ini:

- Pelajaran 20 menyebut beberapa model sebagai bagian dari sejarah. Model-model tersebut menunjukkan perkembangan bidang ini. Untuk model terkini yang dihosting, lihat pelajaran dan jadwal penghentian dukungan yang ditautkan di dalamnya.
- README bagian NLP merekomendasikan GPU untuk model besar, dan memberikan tips untuk mengatasi masalah memori GPU.

**Titik pemeriksaan.** Siap melanjutkan jika Anda dapat:

- Mengubah kalimat menjadi vektor bag-of-words atau TF-IDF dan menjelaskan mengapa TF-IDF mengurangi bobot kata-kata umum.
- Menjelaskan apa itu embedding kata dan menggunakan embedding pralatih.
- Menjelaskan bagaimana sel rekuren dan LSTM mengingat kata-kata sebelumnya.
- Menjelaskan self-attention secara umum dan menyebutkan perbedaan BERT dari jaringan rekuren.
- Menyebutkan apa yang diukur oleh perplexity, serta perbedaan antara model lokal dan model yang dihosting.

### Tahap 5: Teknik lainnya (Pelajaran 21 hingga 23)

**Tujuan:** Mengenal pendekatan di luar arus utama jaringan neural: evolusi, pembelajaran berbasis reward, dan kelompok agen.

**Prasyarat:** Pelajaran 21 dan 23 hanya membutuhkan sedikit pengetahuan dari tahap sebelumnya. Pelajaran 22 dibangun berdasarkan pelajaran jaringan neural.

| Urutan | Pelajaran | Yang perlu dilakukan | Framework | Perkiraan waktu |
| -- | -- | -- | -- | -- |
| 21 | [Algoritma Genetika](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Notebook genetika](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Tugas: [Persamaan Diofantin](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Satu notebook | 1–2 jam |
| 22 | [Pembelajaran Penguatan Mendalam](./lessons/6-Other/22-DeepRL/README.md) | Satu notebook CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) atau [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Praktik: [melatih Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5–3 jam, praktik tambahan 1–3 jam |
| 23 | [Sistem Multi-Agen](./lessons/6-Other/23-MultiagentSystems/README.md) | Bacaan dan model NetLogo. Tugas: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Tidak ada | 1–2 jam |

Pelajaran 22 menggunakan Gymnasium. Setelah mencoba notebook policy-gradient atau actor-critic, bandingkan dengan [Deep Q-Networks di PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), yang mempelajari nilai setiap tindakan. Sediakan waktu tambahan untuk 400 episode pelatihannya. Menggambar lingkungan di layar membutuhkan pustaka tambahan dan layar. Hasil dari satu proses yang di-seed tidak membuktikan keandalan pada berbagai proses.

**Titik pemeriksaan.** Siap melanjutkan jika Anda dapat:

- Menjelaskan langkah-langkah algoritma genetika: populasi, seleksi, persilangan, dan mutasi.
- Menjelaskan dengan kata-kata sendiri apa itu kebijakan dan reward dalam pembelajaran penguatan.
- Menjalankan lingkungan Gymnasium dan menjelaskan apa yang diamati dan dilakukan agen.
- Menjelaskan apa yang disimulasikan oleh model NetLogo dan apa batasannya.

### Tahap 6: Etika (Pelajaran 24)

**Tujuan:** Mempelajari prinsip-prinsip AI yang bertanggung jawab dan alasan prinsip-prinsip tersebut penting bagi hal yang Anda buat.

**Prasyarat:** Teks pelajaran menyebutkan bahwa pada tahap ini Anda hampir menyelesaikan kursus, jadi pelajaran ini paling baik diikuti sebagai pelajaran terakhir. Anda boleh membacanya lebih awal jika mau.

| Urutan | Pelajaran | Yang perlu dilakukan | Framework | Perkiraan waktu |
| -- | -- | -- | -- | -- |
| 24 | [Etika AI dan AI yang Bertanggung Jawab](./lessons/7-Ethics/README.md) | Kuis, bacaan, dan jalur Microsoft Learn tertaut untuk belajar mandiri. | Tidak ada | 20–40 menit |

**Titik pemeriksaan.** Siap menyelesaikan kursus jika Anda dapat:

- Menyebutkan enam prinsip AI yang bertanggung jawab dalam pelajaran dan memberikan contoh untuk masing-masing prinsip.
- Menjelaskan mengapa menyeimbangkan data saja tidak menjamin keadilan.
- Menyebutkan dua alat dari Responsible AI Toolbox.

## Tips belajar

1. **Mulai ulang dan jalankan semua.** Sebelum mempercayai notebook, mulai ulang kernel dan jalankan setiap sel dari awal. Halaman cara menjalankan merekomendasikan hal ini, karena keluaran lama tidak menunjukkan apakah kode saat ini berfungsi.
2. **Ubah satu hal setiap kali.** Banyak notebook memiliki tantangan yang meminta Anda mengubah kode. Ubah satu pengaturan, jalankan, lalu catat apa yang berubah.
3. **Buat catatan belajar.** Setelah setiap pelajaran, tulis tiga baris: apa yang Anda pelajari, apa yang membingungkan, dan apa yang ingin Anda coba selanjutnya.
4. **Kerjakan kuis.** Kuis pertama memberi tahu apa yang perlu diperhatikan. Kuis kedua menunjukkan apa yang melekat dalam ingatan.
5. **Pilih satu framework.** Pelajaran menyebutkan bahwa Anda dapat mengikuti satu framework. Beralih di tengah jalan akan menyulitkan perbandingan.
6. **Gunakan opsi yang lebih kecil jika pelatihan berjalan lambat.** Panduan pemecahan masalah menyarankan penggunaan data sampel, dan README NLP menyarankan ukuran minibatch yang lebih kecil saat memori habis. Baca keluaran tersimpan di notebook jika Anda tidak bisa menunggu.
7. **Baca sebelum menjalankan.** Tinjau kode sebelum menjalankannya, dan jangan memuat notebook atau berkas model dari sumber yang tidak Anda percayai.
8. **Pisahkan lingkungan.** Jika pelajaran memerlukan versi pustaka yang berbeda, buat lingkungan baru. Jangan memutakhirkan semuanya di lingkungan kursus Anda.

## Terus belajar

### Microsoft Learn

README kursus menautkan modul dan koleksi berikut:

- [Koleksi Microsoft Learn untuk kursus ini](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Pengantar visi komputer dengan TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Pengantar pemrosesan bahasa alami dengan TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Menerapkan prinsip dan praktik AI yang bertanggung jawab](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Memulai aplikasi dan agen AI di Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Mengembangkan aplikasi AI generatif di Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Kurikulum lainnya

README kursus mencantumkan kursus terkait dari tim yang sama. Kursus-kursus ini merupakan langkah selanjutnya yang bagus:

| Jika Anda ingin mempelajari... | Coba |
| -- | -- |
| Pembelajaran mesin klasik | [ML untuk Pemula](https://aka.ms/ml-beginners) |
| Bekerja dengan data | [Ilmu Data untuk Pemula](https://aka.ms/datascience-beginners) |
| Aplikasi AI generatif | [AI Generatif untuk Pemula](https://github.com/microsoft/generative-ai-for-beginners) |
| Agen | [Agen AI untuk Pemula](https://github.com/microsoft/ai-agents-for-beginners) |
| Model Context Protocol | [MCP untuk Pemula](https://github.com/microsoft/mcp-for-beginners) |

Lihat bagian "Kurikulum Lainnya" di [README kursus](./README.md) untuk daftar lengkapnya.

### Komunitas

- Bergabunglah dengan [server Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) untuk bertemu dengan pelajar lain.
- Ajukan pertanyaan tentang produk di [Forum Pengembang Microsoft Foundry](https://aka.ms/foundry/forum).
- Bergabunglah dalam [diskusi kursus](https://github.com/microsoft/AI-For-Beginners/discussions) atau [laporkan masalah](https://github.com/microsoft/AI-For-Beginners/issues) jika Anda menemukan kesalahan.

## Masalah umum

Entri ini tersedia di [panduan pemecahan masalah](./troubleshoot.md). Lihat panduan tersebut terlebih dahulu untuk mengetahui langkah-langkahnya.

| Jika Anda melihat... | Baca |
| -- | -- |
| `ModuleNotFoundError` atau kesalahan impor, atau versi Python yang salah | Masalah Lingkungan Python (butir 2) |
| `jupyter: command not found` | Jupyter Belum Terpasang (butir 3) |
| Konflik versi atau peringatan tentang paket yang tidak kompatibel | Konflik Versi Dependensi (butir 4) |
| Konfigurasi yang hilang atau `KeyError` untuk suatu pengaturan | Variabel Lingkungan Belum Diatur (butir 5) |
| Notebook yang tidak bisa dibuka | Notebook Tidak Bisa Dibuka atau Dijalankan (butir 6) |
| Kernel berhenti atau dimulai ulang, atau memori Anda habis | Kernel Rusak atau Macet (butir 7) |
| Notebook lambat | Notebook Berjalan Lambat (butir 8) |
| Kloning gagal | Repositori Tidak Bisa Dikloning dengan Benar (butir 1) |

Masih mengalami kendala? Cari di [masalah yang sudah ada](https://github.com/microsoft/AI-For-Beginners/issues) terlebih dahulu, lalu buka masalah baru dengan menyertakan nama pelajaran dan pesan kesalahan lengkap.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->