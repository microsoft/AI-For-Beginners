# Panduan Belajar

Panduan ini membantu anda merancang perjalanan mengikuti kursus AI for Beginners. Panduan ini menunjukkan tempat untuk bermula, perkara yang perlu dilakukan dalam setiap pelajaran, tempoh masa yang perlu diperuntukkan dan cara mengetahui bahawa anda sudah bersedia untuk peringkat seterusnya. Panduan ini tidak menggantikan pelajaran. Halaman dan buku nota setiap pelajaran kekal sebagai sumber rujukan utama.

Semakan pautan: pautan dalam panduan ini disemak pada 11 Disember 2026.

Halaman berkaitan: [README kursus](./README.md), [panduan penyelesaian masalah](./troubleshoot.md)dan [panduan persediaan](./lessons/0-course-setup/setup.md).

## Kandungan

- [Pilih laluan anda](#choose-your-path)
- [Sebelum anda bermula](#before-you-begin)
- [Laluan pembelajaran](#learning-path)
- [Petua belajar](#study-tips)
- [Teruskan pembelajaran](#keep-learning)
- [Masalah lazim](#common-problems)

## Pilih laluan anda

Pilih baris yang paling menggambarkan keadaan anda. Anda boleh menukar laluan pada bila-bila masa.

| Jika anda... | Mulakan di sini | Kemudian |
| -- | -- | -- |
| Baharu dalam AI | [Pelajaran 1](./lessons/1-Intro/README.md), kemudian ikuti [Laluan pembelajaran](#learning-path) mengikut susunan | Buat satu pelajaran pada satu masa. Jawab kuiz dan buat satu buku nota bagi setiap pelajaran. |
| Kekurangan masa | Ikuti [laluan pantas](#fast-track) di bawah | Kembali kemudian untuk mengikuti pelajaran yang anda langkau. |
| Sudah biasa dengan pembelajaran mesin | [Sudah tahu ML?](#already-know-ml) di bawah | Teliti sepintas lalu pelajaran yang anda sudah tahu. Berhenti untuk membuat buku nota yang baharu bagi anda. |
| Tanpa GPU atau akaun awan | [Tiada GPU atau akaun awan](#no-gpu-no-cloud-account) di bawah | Mulakan secara setempat. Anda tidak memerlukan akaun untuk bermula. |
| Memilih antara TensorFlow dengan PyTorch | [TensorFlow atau PyTorch?](#tensorflow-or-pytorch) di bawah | Pilih satu dan terus gunakannya. |
| Ingin tahu tentang model bahasa yang dihoskan | [Model setempat atau dihoskan](#local-or-hosted-ai-models) di bawah | Selesaikan pelajaran teras dahulu. Model yang dihoskan adalah pilihan. |

### Baharu dalam AI

1. Baca bahagian [Sebelum anda bermula](#before-you-begin) dalam panduan ini.
2. Persediaan pilihan: [contoh mesra pemula](./examples/README.md) ialah program kendiri yang ringkas. Semak halaman itu untuk mengetahui versi Python yang diperlukan. Buku nota kursus memerlukan Python 3.11 atau 3.12.
3. Ikuti [Laluan pembelajaran](#learning-path) bermula dengan Pelajaran 1. Kursus ini dirancang untuk 12 minggu dengan kira-kira dua pelajaran seminggu, tetapi anda boleh mengambil masa yang lebih lama.

### Laluan pantas

Urutan ini mengekalkan satu jalur pembelajaran sepanjang kursus: asas rangkaian neural, penglihatan, teks, model bahasa dan etika. Urutan ini melangkau pelajaran simbolik, pelajaran membina rangka kerja sendiri dan pelajaran penglihatan yang lebih lanjut.

| Turutan | Pelajaran | Sebab pelajaran ini disertakan dalam laluan pantas |
| -- | -- | -- |
| 1 | [Pelajaran 1: Pengenalan dan Sejarah AI](./lessons/1-Intro/README.md) | Memperkenalkan istilah yang digunakan dalam perkara-perkara seterusnya. |
| 2 | [Pelajaran 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Model pertama anda yang boleh dilatih. |
| 3 | [Pelajaran 5: Pengenalan kepada Rangka Kerja dan Terlebih Suai](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Memperkenalkan rangka kerja pilihan anda dan terlebih suai. |
| 4 | [Pelajaran 7: Rangkaian Neural Konvolusi](./lessons/4-ComputerVision/07-ConvNets/README.md) | Idea teras di sebalik model imej moden. |
| 5 | [Pelajaran 8: Rangkaian Pralatih dan Pembelajaran Pemindahan](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Menggunakan semula model sedia ada ialah cara kebanyakan projek bermula. |
| 6 | [Pelajaran 13: Perwakilan Teks](./lessons/5-NLP/13-TextRep/README.md) | Cara teks ditukarkan kepada nombor. |
| 7 | [Pelajaran 14: Pembenaman](./lessons/5-NLP/14-Embeddings/README.md) | Perkataan sebagai vektor. |
| 8 | [Pelajaran 16: Rangkaian Neural Berulang](./lessons/5-NLP/16-RNN/README.md) | Model untuk jujukan. |
| 9 | [Pelajaran 18: Transformer](./lessons/5-NLP/18-Transformers/README.md) | Seni bina di sebalik model bahasa semasa. |
| 10 | [Pelajaran 20: Model Bahasa Besar Pralatih](./lessons/5-NLP/20-LangModels/README.md) | Menggunakan model bahasa pralatih. |
| 11 | [Pelajaran 24: Etika AI dan AI Bertanggungjawab](./lessons/7-Ethics/README.md) | Jangan langkau pelajaran ini. |

Anggaran masa untuk keseluruhan urutan: kira-kira 12 hingga 21 jam, tidak termasuk makmal. Anggaran ini diterangkan dalam [Sebelum anda bermula](#before-you-begin).

### Sudah tahu ML?

Anda boleh menyertai kursus ini di pertengahan. Pelajaran dibina berdasarkan idea dalam Seksyen III (rangkaian neural), jadi teliti sepintas lalu Pelajaran 3 hingga 5 dahulu. Pelajaran 5 memperkenalkan buku nota rangka kerja, supaya anda dapat memahami gaya TensorFlow atau PyTorch kursus ini dengan cepat.

| Matlamat anda | Mulakan di | Catatan |
| -- | -- | -- |
| Penglihatan komputer | [Pelajaran 7: Rangkaian Neural Konvolusi](./lessons/4-ComputerVision/07-ConvNets/README.md) | Pelajaran 6 merangkumi pemprosesan imej OpenCV. Ikuti pelajaran itu jika anda belum pernah menggunakan OpenCV. |
| Pemprosesan bahasa semula jadi | [Pelajaran 13: Perwakilan Teks](./lessons/5-NLP/13-TextRep/README.md) | Baca [README bahagian NLP](./lessons/5-NLP/README.md) dahulu. README itu menyenaraikan perkara yang perlu diketahui tentang pustaka. |
| Model bahasa | [Pelajaran 18: Transformer](./lessons/5-NLP/18-Transformers/README.md), kemudian [Pelajaran 20](./lessons/5-NLP/20-LangModels/README.md) | Pelajaran 14 dan Pelajaran 16 memberikan latar belakang yang berguna. |
| Pembelajaran pengukuhan, algoritma genetik atau ejen | [Seksyen VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Pelajaran ini sebahagian besarnya tidak bergantung pada pelajaran lain. |

### Tiada GPU atau akaun awan

Anda boleh mengikuti keseluruhan kursus pada komputer sendiri. Halaman [Cara menjalankan kod](./lessons/0-course-setup/how-to-run.md) menyatakan bahawa anda boleh mengikutinya tanpa akaun Azure, langganan atau kunci API model.

- Mulakan dengan pelajaran awal. Pelajaran ini menggunakan contoh kecil.
- Pelajaran penglihatan dan NLP yang lebih lanjut melatih model yang lebih besar. Teks pelajaran menyatakan bahawa sesetengah tugasan “tidak dapat diselesaikan dengan mudah menggunakan CPU” (Pelajaran 8), dan README bahagian NLP mengesyorkan GPU untuk model besar. Jika latihan mengambil masa terlalu lama, gunakan pilihan yang lebih kecil (lihat [Petua belajar](#study-tips)) atau baca output tersimpan buku nota itu dan bukannya menjalankannya semula.
- Pada Windows asli, TensorFlow 2.11 dan versi lebih baharu tidak menyokong GPU CUDA. Halaman cara menjalankan kod mencadangkan WSL2, Linux atau menjalankannya pada CPU.
- Binder mengehadkan sesetengah akses web, jadi buku nota yang memuat turun set data atau model mungkin gagal di situ.
- Terdapat pilihan GPU percuma seperti Google Colab, tetapi anda tidak memerlukannya untuk bermula.

### TensorFlow atau PyTorch?

Kebanyakan pelajaran menyediakan kedua-dua versi buku nota. Pelajaran 5 menyatakan bahawa anda boleh memilih rangka kerja yang digemari dan hanya mengikuti buku nota yang sepadan. Pastikan anda membaca sekurang-kurangnya satu versi sepenuhnya kerana buku nota itu turut menyampaikan teori.

| Pelajaran | Perkara yang tersedia |
| -- | -- |
| 2, 3, 4, 6, 21 | Tiada pembahagian PyTorch atau TensorFlow. Buku nota ini tidak mengimport mana-mana rangka kerja tersebut. |
| 5 | PyTorch, TensorFlow dengan Keras (aras rendah)dan Keras (aras tinggi). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Satu buku nota PyTorch dan satu buku nota TensorFlow. |
| 8 | Pembelajaran pemindahan menggunakan PyTorch dan TensorFlow. Buku nota “Adversarial Cat” hanya tersedia untuk TensorFlow. |
| 11 | Dua buku nota yang mengajar perkara berbeza. Buku nota TensorFlow merangkumi pendekatan jubin naif dan regresi kotak pembatas dalam Keras. Buku nota PyTorch membina IoU, penindasan bukan maksimum dan Purata Ketepatan serta menjalankan pengesan pralatih. Baca kedua-duanya. |
| 19 | TensorFlow sahaja. |
| 20 | PyTorch sahaja. |
| 23, 24 | Tiada rangka kerja. Pelajaran 23 menggunakan NetLogo. Pelajaran 24 ialah bacaan. |

Semak halaman pelajaran sebelum memasang apa-apa. Contohnya, pelajaran NLP mempunyai satu fail requirements untuk buku nota PyTorch dan satu lagi untuk buku nota TensorFlow, dan buku nota pengecaman entiti bernama TensorFlow memerlukan set data yang perlu dimuat turun daripada Kaggle terlebih dahulu.

### Model AI setempat atau dihoskan

Ini sepadan dengan bahagian “Pilih laluan anda” dalam [README kursus](./README.md).

| | Laluan setempat (mulakan di sini) | Laluan dihoskan (pilihan) |
| -- | -- | -- |
| Tempat model dijalankan | Pada komputer anda | Dalam projek Microsoft Foundry anda sendiri |
| Keperluan | Tiada akaun Azure, langganan atau kunci API | Langganan Azure dan log masuk Microsoft Entra ID |
| Kos | Perkakasan sendiri | Penggunaan mungkin dikenakan bayaran |
| Pihak yang mengurus model | Anda | Perkhidmatan tersebut. Model dinyahaktifkan mengikut jadual yang diterbitkan. |

Pelajaran teras tidak memerlukan laluan dihoskan. Buku nota contoh dalam Pelajaran 20 menjalankan model secara setempat. Pelajaran model dihoskan adalah pilihan: [makmal model imej MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) memerlukan akaun Azure, dikenakan bayaran bagi setiap imej dan belum diuji dengan perkhidmatan langsung. Jika anda mencuba model yang dihoskan, semak [jadual penamatan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) dahulu dan rujuk pelajaran untuk model semasa.

## Sebelum anda bermula

### Perkara yang perlu anda ketahui

- **Asas Python.** Anda sepatutnya boleh membaca skrip ringkas: pemboleh ubah, gelung, fungsi dan senarai. Anda tidak perlu menjadi pakar.
- **Matematik peringkat sekolah.** Purata, kebarangkalian mudah dan konsep graf sudah memadai untuk bermula. Pelajaran akan menerangkan perkara selebihnya secara beransur-ansur, termasuk penurunan kecerunan.
- **Sifat ingin tahu.** Anda akan mengubah kod dan melihat hasilnya.

Kursus ini tidak mengajar matematik lanjutan. README mencadangkan sebuah buku teks untuk tujuan itu.

### Sediakan komputer anda

1. Baca [Bermula dengan Kurikulum Ini](./lessons/0-course-setup/setup.md).
2. Ikuti [Cara menjalankan kod](./lessons/0-course-setup/how-to-run.md). Laluan setempat menggunakan miniconda dan persekitaran bernama `ai4beg`.
3. Gunakan Python 3.11 atau 3.12. Panduan [penyelesaian masalah](./troubleshoot.md) menyatakan bahawa versi Keras, TensorFlow dan Gensim yang ditetapkan tidak dapat dipasang pada keluaran Python yang lebih lama atau lebih baharu.
4. Asingkan kebergantungan pelajaran yang tidak serasi dalam persekitaran berlainan, seperti yang disarankan oleh halaman cara menjalankan kod.

Jika anda belum mahu memasang apa-apa, anda boleh membaca pelajaran di GitHub dan melihat output tersimpan dalam buku nota.

### Maksud tahap dalam panduan ini

Pelajaran tidak mengelaskan tahapnya sendiri. Panduan ini menggunakan tiga label sebagai panduan perancangan:

| Label | Maksud |
| -- | -- |
| Pemula | Kebanyakannya membaca dan membuat perubahan kod kecil. Berjalan dengan pantas pada komputer riba. |
| Pertengahan | Anda melatih model atau menggunakan set data yang lebih besar. Jangkakan masa menunggu. |
| Lanjutan | Pustaka tambahan, muat turun besar atau GPU amat membantu. |

### Tentang anggaran masa

Semua masa dalam panduan ini ialah anggaran untuk perancangan, bukan jaminan. Anggaran ini berupa julat berdasarkan jumlah bacaan dan bilangan buku nota dalam sesuatu pelajaran. Anggaran ini mengandaikan:

- Membaca halaman pelajaran dan menjawab kuiz: 20 hingga 40 minit.
- Mengikuti satu buku nota: 45 hingga 90 minit.
- Makmal: tambah 1 hingga 3 jam.

Anggaran ini tidak termasuk persediaan, muat turun set data dan model serta latihan yang mengambil masa lama. Tempoh anda bergantung pada perkakasan.

### Kuiz

Setiap pelajaran mempunyai kuiz sebelum kuliah dan kuiz selepas kuliah. Kuiz ini tidak berisiko tinggi. Kuiz pertama menyediakan anda untuk topik tersebut, manakala kuiz kedua membantu anda mengingatinya. Semua kuiz terdapat dalam [aplikasi kuiz dalam talian](https://ff-quizzes.netlify.app/), dan setiap pelajaran memautkan kepada kuiznya sendiri. Anda juga boleh menjalankan aplikasi kuiz secara setempat daripada `etc/quiz-app` folder itu, seperti yang diterangkan dalam [README kursus](./README.md#quizzes) .

### Perkara yang mungkin dikenakan bayaran

- Kursus teras pada komputer sendiri tidak memerlukan perkhidmatan berbayar.
- Laluan menggunakan model dihoskan adalah pilihan dan mungkin mengenakan caj kepada langganan Azure anda. Makmal imej MAI mengenakan bayaran bagi setiap imej.
- Mesin GPU awan (contohnya, mesin maya Azure) juga boleh mengenakan caj kepada anda. Semak harga dan hentikan mesin selepas selesai.

## Laluan pembelajaran

Laluan ini mengikut bahagian kursus. Dalam setiap jadual, “Lakukan ini” menyenaraikan aktiviti daripada folder pelajaran. Item yang ditandai **Pilihan** atau **Tambahan** boleh dilangkau.

Bagi setiap pelajaran, rutin dalam [langkah belajar kendiri](./lessons/0-course-setup/setup.md) berkesan:

1. Ambil kuiz sebelum kuliah.
2. Baca halaman pelajaran.
3. Jalankan buku nota dan cuba cabaran di dalamnya.
4. Ambil kuiz selepas kuliah.
5. Buat makmal atau tugasan, jika ada.

### Peringkat 1: Asas (Pelajaran 1 dan 2)

**Matlamat:** Fahami maksud AI, perkembangannya dan cara AI simbolik mewakili pengetahuan.

**Persediaan:** Tiada persediaan diperlukan untuk membaca Pelajaran 1. Pelajaran 2 mempunyai buku nota, jadi selesaikan [persediaan](#set-up-your-computer) dahulu.

| Turutan | Pelajaran | Perkara yang perlu dibuat | Rangka kerja | Anggaran masa |
| -- | -- | -- | -- | -- |
| 1 | [Pengenalan dan Sejarah AI](./lessons/1-Intro/README.md) | Kuiz, bacaan, cabaran. Tugasan (pilihan): [Game Jam](./lessons/1-Intro/assignment.md), esei pendek. | Tiada | 20 hingga 40 minit, ditambah kira-kira 1 jam untuk esei |
| 2 | [Perwakilan Pengetahuan dan Sistem Pakar](./lessons/2-Symbolic/README.md) | Kuiz, bacaan. Buku nota: [Haiwan](./lessons/2-Symbolic/Animals.ipynb) (sistem pakar), [Ontologi Keluarga](./lessons/2-Symbolic/FamilyOntology.ipynb), [Graf Konsep](./lessons/2-Symbolic/MSConceptGraph.ipynb). Tugasan (pilihan): [Bina Ontologi](./lessons/2-Symbolic/assignment.md). | Tiada | 2 hingga 4 jam untuk ketiga-tiga buku nota |

**Titik semakan.** Anda bersedia untuk meneruskan apabila dapat:

- Terangkan perbezaan antara AI lemah dengan AI kuat, dan huraikan Ujian Turing.
- Bezakan pendekatan atas-ke-bawah dengan pendekatan bawah-ke-atas dalam AI.
- Terangkan perbezaan antara inferens ke hadapan dengan inferens ke belakang dalam sistem pakar.
- Huraikan maksud ontologi dan berikan contoh ringkas.

### Peringkat 2: Rangkaian neural (Pelajaran 3 hingga 5)

**Matlamat:** Bina rangkaian neural secara manual, kemudian lihat bagaimana rangka kerja memudahkannya. Pelajari cara mengesan pemadanan berlebihan.

**Persediaan:** Python dan Jupyter berfungsi pada komputer anda. Pilih TensorFlow atau PyTorch sekarang.

| Turutan | Pelajaran | Perkara yang perlu dibuat | Rangka kerja | Anggaran masa |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Kuiz, bacaan, [buku nota Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Makmal: [pengelasan berbilang kelas](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Satu buku nota | 1 hingga 2 jam, makmal +1 hingga 3 jam |
| 4 | [Perceptron Berbilang Lapisan dan Membina Rangka Kerja Sendiri](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Kuiz, bacaan, [buku nota OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Makmal: [MNIST dengan rangka kerja sendiri](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Satu buku nota | 1 hingga 2 jam, makmal +1 hingga 3 jam |
| 5 | [Pengenalan kepada Rangka Kerja dan Pemadanan Berlebihan](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Kuiz, bacaan. Pilih satu: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow dengan Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), atau [Keras (aras tinggi)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Makmal: [pengelasan dengan PyTorch atau TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1.5 hingga 3 jam, makmal +1 hingga 3 jam |

Gambaran keseluruhan [bahagian](./lessons/3-NeuralNetworks/README.md) memperkenalkan model neuron. Jika anda mahu bergerak pantas, Pelajaran 5 menyatakan bahawa anda boleh melangkau buku nota aras rendah dan terus ke buku nota aras tinggi.

**Titik semakan.** Anda bersedia untuk meneruskan apabila dapat:

- Huraikan neuron buatan sebagai input, pemberat dan fungsi pengaktifan.
- Terangkan dengan kata-kata sendiri fungsi penurunan kecerunan dan perambatan balik.
- Latih model pada digit MNIST dan laporkan ketepatannya.
- Nyatakan cara mengesan pemadanan berlebihan dan satu cara untuk mengurangkannya.

### Peringkat 3: Penglihatan komputer (Pelajaran 6 hingga 12, serta bahan tambahan)

**Matlamat:** Bekerja dengan imej: memproses, mengelaskan, menjana dan mengesan objek dalam imej serta melabel piksel.

**Persediaan:** Selesaikan titik semakan Peringkat 2 dengan yakin. Beberapa buku nota di sini memuat turun set data atau model terlatih.

| Turutan | Pelajaran | Perkara yang perlu dibuat | Rangka kerja | Anggaran masa |
| -- | -- | -- | -- | -- |
| 6 | [Pengenalan kepada Penglihatan Komputer. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [buku nota OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Makmal: [kesan pergerakan dengan aliran optik](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 hingga 2 jam, makmal +1 hingga 3 jam |
| 7 | [Rangkaian Neural Konvolusi](./lessons/4-ComputerVision/07-ConvNets/README.md) | Satu buku nota: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) atau [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Bacaan: [seni bina CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Makmal: [muka haiwan peliharaan](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 hingga 2 jam, makmal +1 hingga 3 jam |
| 8 | [Rangkaian Terlatih dan Pembelajaran Pemindahan](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Satu buku nota: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) atau [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Bacaan: [Teknik Latihan](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Tambahan: [Kucing Adversarial](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Makmal: [haiwan peliharaan Oxford](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1.5 hingga 3 jam, makmal +1 hingga 3 jam |
| 9 | [Pengekod Auto dan VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Satu buku nota: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) atau [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Tugasan ialah aktiviti di penghujung buku nota TensorFlow. | PyTorch, TensorFlow | 1 hingga 2 jam |
| 10 | [Rangkaian Adversarial Generatif dan Pemindahan Gaya](./lessons/4-ComputerVision/10-GANs/README.md) | Satu buku nota: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) atau [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Pilihan: [Pemindahan Gaya](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1.5 hingga 3 jam |
| 11 | [Pengesanan Objek](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Kedua-dua buku nota mengajar perkara yang berbeza: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) dan [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Makmal: [pengesanan kepala](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 hingga 2 jam setiap buku nota, makmal +1 hingga 3 jam |
| 12 | [Pembahagian Semantik. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Satu buku nota: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) atau [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Makmal: [pembahagian tubuh](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), yang memerlukan muat turun set data secara manual daripada Kaggle. | PyTorch, TensorFlow | 1 hingga 2 jam, makmal +1 hingga 3 jam |
| Pilihan | [Jana dan sunting imej dengan model imej MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [buku nota MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Dihoskan, memerlukan akaun Azure, dikenakan bayaran bagi setiap imej dan belum disahkan secara langsung. Rujuk pelajaran untuk model terkini. | Model dihoskan | 1 hingga 2 jam, ditambah persediaan Azure |
| Tambahan | [Rangkaian Berbilang Modal, CLIP dan VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [buku nota CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Rujuk pelajaran | 1 hingga 2 jam |

Nota untuk peringkat ini:

- Pelajaran 15 juga menawarkan [latihan Word2Vec dan FastText dengan Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Ia melatih vektor anda sendiri dan membandingkannya dalam pengelas berita. Gunakan [keperluan berasingan](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) dengan Python 3.11 atau 3.12.
- Fail [README Pelajaran 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) menyatakan bahawa bahagian VAE dalam buku nota TensorFlow menggunakan API lama yang tidak disokong oleh Keras 3, dan merujuk kepada contoh Keras sebagai ganti.
- Fail [README Pelajaran 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) menandakan artikel YOLO sebagai bahan sejarah. Baca artikel tersebut untuk memahami idea-ideanya.
- Makmal MAI menjana dan menyunting imej. Ia tidak mengelaskan atau mengesan, jadi ia bukan pengganti Pelajaran 7 hingga 12.

**Titik semakan.** Anda bersedia untuk meneruskan apabila dapat:

- Muatkan imej dengan OpenCV dan gunakan penapis atau operasi ringkas.
- Terangkan fungsi penapis dalam rangkaian konvolusi dan maksud seni bina piramid.
- Huraikan pembelajaran pemindahan dan gunakan rangkaian terlatih sebagai pengekstrak ciri.
- Terangkan cara penjana dan pembeza dilatih untuk saling menentang.
- Takrifkan IoU dan penindasan bukan maksimum, dan nyatakan perkara tambahan yang diberikan oleh pembahagian berbanding pengesanan.

### Peringkat 4: Pemprosesan bahasa semula jadi (Pelajaran 13 hingga 20)

**Matlamat:** Tukarkan teks kepada nombor, pelajari pembenaman perkataan, kemudian beralih daripada rangkaian berulang kepada transformer dan model bahasa.

**Persediaan:** Baca [README bahagian NLP](./lessons/5-NLP/README.md) sebelum memasang apa-apa. Fail ini menerangkan batasan pustaka dan petua memori GPU. Ia menyatakan bahawa fail keperluan pelajaran adalah bahan lama dan tidak patut dipasang tanpa perubahan.

| Turutan | Pelajaran | Perkara yang perlu dibuat | Rangka kerja | Anggaran masa |
| -- | -- | -- | -- | -- |
| 13 | [Perwakilan Teks. BoW dan TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Satu buku nota: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) atau [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Tugasan: [buku nota](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 hingga 2 jam |
| 14 | [Pembenaman. Word2Vec dan GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Satu buku nota: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) atau [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Tugasan: [buku nota](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 hingga 2 jam |
| 15 | [Pemodelan Bahasa](./lessons/5-NLP/15-LanguageModeling/README.md) | Satu buku nota CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) atau [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Makmal: [latih model skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 hingga 2 jam, makmal +1 hingga 3 jam |
| 16 | [Rangkaian Neural Berulang](./lessons/5-NLP/16-RNN/README.md) | Satu buku nota: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) atau [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Tugasan: [buku nota](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 hingga 2 jam |
| 17 | [Rangkaian Berulang Generatif](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Satu buku nota: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) atau [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Makmal: [penjanaan teks peringkat perkataan](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 hingga 2 jam, makmal +1 hingga 3 jam |
| 18 | [Transformer dan BERT](./lessons/5-NLP/18-Transformers/README.md) | Satu buku nota: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) atau [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Tugasan: [rujuk pelajaran](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 hingga 2 jam |
| 19 | [Pengecaman Entiti Bernama](./lessons/5-NLP/19-NER/README.md) | [buku nota NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Makmal: [entiti perubatan](./lessons/5-NLP/19-NER/lab/README.md), yang memerlukan set data yang anda muat turun selepas mendaftar. | TensorFlow sahaja | 1 hingga 2 jam, makmal +1 hingga 3 jam |
| 20 | [Model Bahasa Besar Terlatih](./lessons/5-NLP/20-LangModels/README.md) | [buku nota GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Model ini dijalankan secara setempat. Pilihan yang dihoskan dalam pelajaran adalah pilihan sahaja. | PyTorch sahaja | 1 hingga 2 jam |

Nota untuk peringkat ini:

- Pelajaran 20 menyebut beberapa model sebagai sejarah. Model tersebut menunjukkan perkembangan bidang ini. Untuk model dihoskan yang terkini, rujuk pelajaran dan jadual penamatan sokongan yang dipautkan.
- README bahagian NLP mengesyorkan GPU untuk model besar dan memberikan petua bagi masalah memori GPU.

**Semakan.** Anda bersedia untuk meneruskan apabila anda boleh:

- Menukarkan ayat kepada vektor bag-of-words atau TF-IDF dan menerangkan sebab TF-IDF mengurangkan pemberat perkataan yang lazim.
- Menerangkan maksud pembenaman perkataan dan menggunakan pembenaman pralatih.
- Menghuraikan cara sel berulang dan LSTM mengingati perkataan terdahulu.
- Menerangkan self-attention secara umum dan menyatakan perbezaan BERT daripada rangkaian berulang.
- Menyatakan perkara yang diukur oleh perplexity serta perbezaan antara model setempat dengan model yang dihoskan.

### Peringkat 5: Teknik lain (Pelajaran 21 hingga 23)

**Matlamat:** Melihat pendekatan di luar arus perdana rangkaian neural: evolusi, pembelajaran berasaskan ganjaran dan kumpulan ejen.

**Prasyarat:** Pelajaran 21 dan 23 tidak banyak memerlukan pengetahuan daripada peringkat terdahulu. Pelajaran 22 dibina berdasarkan pelajaran rangkaian neural.

| Susunan | Pelajaran | Lakukan ini | Rangka kerja | Anggaran masa |
| -- | -- | -- | -- | -- |
| 21 | [Algoritma Genetik](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Buku nota genetik](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Tugasan: [Persamaan Diophantine](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Satu buku nota | 1 hingga 2 jam |
| 22 | [Pembelajaran Pengukuhan Mendalam](./lessons/6-Other/22-DeepRL/README.md) | Satu buku nota CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) atau [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Makmal: [latih Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1.5 hingga 3 jam, makmal tambahan 1 hingga 3 jam |
| 23 | [Sistem Berbilang Ejen](./lessons/6-Other/23-MultiagentSystems/README.md) | Bacaan dan model NetLogo. Tugasan: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Tiada | 1 hingga 2 jam |

Pelajaran 22 menggunakan Gymnasium. Selepas mencuba buku nota kecerunan dasar atau pelakon-pengkritik, bandingkannya dengan [Deep Q-Networks dalam PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), yang mempelajari nilai setiap tindakan. Peruntukkan masa tambahan untuk 400 episod latihannya. Melukis persekitaran pada skrin memerlukan pustaka tambahan dan paparan. Keputusan daripada satu larian dengan benih tetap tidak membuktikan kebolehpercayaan merentas beberapa larian.

**Semakan.** Anda bersedia untuk meneruskan apabila anda boleh:

- Menghuraikan langkah algoritma genetik: populasi, pemilihan, silang ganti dan mutasi.
- Menerangkan dengan kata-kata sendiri maksud dasar dan ganjaran dalam pembelajaran pengukuhan.
- Menjalankan persekitaran Gymnasium dan menghuraikan perkara yang diperhatikan dan dilakukan oleh ejen.
- Menghuraikan perkara yang disimulasikan oleh model NetLogo dan batasannya.

### Peringkat 6: Etika (Pelajaran 24)

**Matlamat:** Mempelajari prinsip AI yang bertanggungjawab dan sebab prinsip itu penting untuk perkara yang anda bina.

**Prasyarat:** Teks pelajaran menyatakan bahawa pada tahap ini anda hampir selesai mengikuti kursus, jadi pelajaran ini paling sesuai dijadikan pelajaran terakhir. Anda boleh membacanya lebih awal jika mahu.

| Susunan | Pelajaran | Lakukan ini | Rangka kerja | Anggaran masa |
| -- | -- | -- | -- | -- |
| 24 | [Etika AI dan AI Bertanggungjawab](./lessons/7-Ethics/README.md) | Kuiz, bacaan dan laluan Microsoft Learn yang dipautkan untuk pembelajaran kendiri. | Tiada | 20 hingga 40 minit |

**Semakan.** Anda bersedia untuk menamatkan kursus apabila anda boleh:

- Menyenaraikan enam prinsip AI bertanggungjawab dalam pelajaran dan memberikan contoh bagi setiap satu.
- Menerangkan sebab mengimbangkan data sahaja tidak menjamin keadilan.
- Menyenaraikan dua alat daripada Responsible AI Toolbox.

## Petua belajar

1. **Mulakan semula dan jalankan semua.** Sebelum mempercayai buku nota, mulakan semula kernel dan jalankan setiap sel dari awal. Halaman cara menjalankan mengesyorkan langkah ini kerana output lama tidak menunjukkan sama ada kod semasa berfungsi.
2. **Ubah satu perkara pada satu masa.** Banyak buku nota mempunyai cabaran yang meminta anda mengubah suai kod. Ubah satu tetapan, jalankannya dan catat perubahan yang berlaku.
3. **Simpan log pembelajaran.** Selepas setiap pelajaran, tulis tiga perkara: perkara yang dipelajari, perkara yang mengelirukan anda dan perkara yang ingin dicuba seterusnya.
4. **Jawab kuiz.** Kuiz pertama memberitahu perkara yang perlu diperhatikan. Kuiz kedua menunjukkan perkara yang telah anda ingat.
5. **Pilih satu rangka kerja.** Pelajaran menyatakan bahawa anda boleh mengikuti satu rangka kerja. Bertukar rangka kerja di tengah jalan menyukarkan perbandingan.
6. **Gunakan pilihan yang lebih kecil jika latihan berjalan perlahan.** Panduan penyelesaian masalah mencadangkan penggunaan data sampel, manakala README NLP mencadangkan saiz kelompok mini yang lebih kecil apabila memori habis. Baca output yang disimpan dalam buku nota jika anda tidak dapat menunggu.
7. **Baca sebelum menjalankan.** Semak kod sebelum menjalankannya dan jangan muatkan buku nota atau fail model daripada sumber yang tidak dipercayai.
8. **Asingkan persekitaran.** Jika pelajaran memerlukan versi pustaka yang berbeza, cipta persekitaran baharu. Jangan naik taraf semuanya dalam persekitaran kursus anda.

## Teruskan pembelajaran

### Microsoft Learn

README kursus memautkan modul dan koleksi ini:

- [Koleksi Microsoft Learn untuk kursus ini](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Pengenalan kepada penglihatan komputer dengan TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Pengenalan kepada pemprosesan bahasa semula jadi dengan TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Hayati prinsip dan amalan AI yang bertanggungjawab](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Mulakan penggunaan aplikasi dan ejen AI di Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Bangunkan aplikasi AI generatif dalam Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Kurikulum lain

README kursus menyenaraikan kursus berkaitan daripada pasukan yang sama. Kursus ini ialah langkah seterusnya yang baik:

| Jika anda ingin mempelajari... | Cuba |
| -- | -- |
| Pembelajaran mesin klasik | [ML untuk Pemula](https://aka.ms/ml-beginners) |
| Bekerja dengan data | [Sains Data untuk Pemula](https://aka.ms/datascience-beginners) |
| Aplikasi AI generatif | [AI Generatif untuk Pemula](https://github.com/microsoft/generative-ai-for-beginners) |
| Ejen | [Ejen AI untuk Pemula](https://github.com/microsoft/ai-agents-for-beginners) |
| Protokol Konteks Model | [MCP untuk Pemula](https://github.com/microsoft/mcp-for-beginners) |

Lihat bahagian "Kurikulum Lain" dalam [README kursus](./README.md) untuk senarai penuh.

### Komuniti

- Sertai [pelayan Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) untuk berkenalan dengan pelajar lain.
- Ajukan soalan tentang produk di [Forum Pembangun Microsoft Foundry](https://aka.ms/foundry/forum).
- Sertai [perbincangan kursus](https://github.com/microsoft/AI-For-Beginners/discussions) atau [laporkan isu](https://github.com/microsoft/AI-For-Beginners/issues) jika anda menemui kesilapan.

## Masalah lazim

Entri ini terdapat dalam [panduan penyelesaian masalah](./troubleshoot.md). Mulakan di situ untuk melihat langkah-langkahnya.

| Jika anda melihat... | Baca |
| -- | -- |
| `ModuleNotFoundError` atau ralat import, atau versi Python yang salah | Masalah Persekitaran Python (butiran 2) |
| `jupyter: command not found` | Jupyter Tidak Dipasang (butiran 3) |
| Konflik versi atau amaran tentang pakej yang tidak serasi | Konflik Versi Kebergantungan (butiran 4) |
| Konfigurasi yang tiada atau `KeyError` untuk sesuatu tetapan | Pemboleh Ubah Persekitaran Tidak Ditetapkan (butiran 5) |
| Buku nota yang tidak dapat dibuka | Buku Nota Tidak Dapat Dibuka atau Dijalankan (butiran 6) |
| Kernel terhenti atau dimulakan semula, atau kehabisan memori | Kernel Terhenti atau Beku (butiran 7) |
| Buku nota yang perlahan | Buku Nota Berjalan Perlahan (butiran 8) |
| Pengklonan gagal | Repositori Tidak Dapat Diklon dengan Betul (butiran 1) |

Masih menghadapi masalah? Cari dalam [isu sedia ada](https://github.com/microsoft/AI-For-Beginners/issues) dahulu, kemudian laporkan isu baharu dengan nama pelajaran dan mesej ralat penuh.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->