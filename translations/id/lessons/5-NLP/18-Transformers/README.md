# Mekanisme Attention dan Transformer

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Salah satu masalah terpenting dalam ranah NLP adalah **penerjemahan mesin**, tugas penting yang mendasari alat seperti Google Translate. Pada bagian ini, kita akan berfokus pada penerjemahan mesin atau, secara lebih umum, pada tugas *sequence-to-sequence* apa pun (yang juga disebut **transduksi kalimat**).

Dengan RNN, sequence-to-sequence diimplementasikan menggunakan dua jaringan rekuren. Salah satunya, **encoder**, meringkas urutan masukan menjadi sebuah keadaan tersembunyi, sedangkan yang lain, **decoder**, menguraikan keadaan tersembunyi ini menjadi hasil terjemahan. Pendekatan ini memiliki beberapa masalah:

* Keadaan akhir jaringan encoder sulit mengingat bagian awal kalimat, sehingga kualitas model buruk untuk kalimat panjang
* Semua kata dalam suatu urutan memiliki dampak yang sama terhadap hasil. Namun, kenyataannya, kata-kata tertentu dalam urutan masukan sering kali lebih berdampak pada keluaran berurutan daripada kata-kata lainnya.

**Mekanisme attention** memberikan cara untuk memberi bobot pada dampak kontekstual setiap vektor masukan terhadap setiap prediksi keluaran RNN. Cara penerapannya adalah dengan membuat jalur pintas antara keadaan-keadaan perantara RNN masukan dan RNN keluaran. Dengan demikian, saat menghasilkan simbol keluaran y<sub>t</sub>, kita akan memperhitungkan semua keadaan tersembunyi masukan h<sub>i</sub>, dengan koefisien bobot yang berbeda &alpha;<sub>t,i</sub>.

![Gambar yang menunjukkan encoder/model decoder dengan lapisan additive attention](../../../../../translated_images/id/encoder-decoder-attention.7a726296894fb567.webp)

> Model encoder-decoder dengan mekanisme additive attention dalam [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), dikutip dari [artikel blog ini](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Matriks attention {&alpha;<sub>i,j</sub>} akan menunjukkan tingkat pengaruh kata masukan tertentu terhadap pembentukan kata tertentu dalam urutan keluaran. Berikut contoh matriks seperti itu:

![Gambar yang menunjukkan contoh alignment yang ditemukan oleh RNNsearch-50, diambil dari Bahdanau - arviz.org](../../../../../translated_images/id/bahdanau-fig3.09ba2d37f202a6af.webp)

> Gambar dari [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Gbr. 3)

Mekanisme attention bertanggung jawab atas sebagian besar pencapaian mutakhir NLP saat ini. Namun, penambahan attention sangat meningkatkan jumlah parameter model, sehingga menimbulkan masalah penskalaan pada RNN. Salah satu kendala utama dalam menskalakan RNN adalah sifat rekuren model yang menyulitkan pelatihan secara batch dan paralel. Dalam RNN, setiap elemen urutan harus diproses secara berurutan, sehingga tidak mudah diparalelkan.

![Encoder membaca karakter bahasa Mandarin sementara decoder menghasilkan frasa bahasa Inggris "Knowledge is power".](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Gambar dari [Blog Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Penerapan mekanisme attention, bersama dengan kendala ini, mendorong terciptanya model Transformer yang kita kenal dan gunakan saat ini, mulai dari BERT (2018) hingga keluarga model bahasa besar GPT.

## Model Transformer

Salah satu gagasan utama di balik Transformer adalah menghindari sifat berurutan RNN dan membuat model yang dapat diparalelkan selama pelatihan. Hal ini dicapai dengan menerapkan dua gagasan:

* pengodean posisi
* menggunakan mekanisme self-attention untuk menangkap pola, bukan RNN (atau CNN) (itulah sebabnya makalah yang memperkenalkan Transformer berjudul *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Pengodean Posisi/Embedding

Gagasan pengodean posisi adalah sebagai berikut. 
1. Saat menggunakan RNN, posisi relatif token direpresentasikan oleh jumlah langkah, sehingga tidak perlu direpresentasikan secara eksplisit. 
2. Namun, saat kita beralih ke attention, kita perlu mengetahui posisi relatif token dalam suatu urutan. 
3. Untuk mendapatkan pengodean posisi, kita menambahkan urutan posisi token dalam urutan tersebut ke urutan token kita (yaitu, urutan angka 0, 1, 2, ...; gambar di bawah mulai menghitung dari 1, tetapi cara kerjanya sama).
4. Kemudian, kita menggabungkan posisi token dengan vektor embedding token. Untuk mengubah posisi (bilangan bulat) menjadi vektor, kita dapat menggunakan berbagai pendekatan:

* Embedding yang dapat dilatih, serupa dengan embedding token. Inilah pendekatan yang kita gunakan di sini. Kita menerapkan lapisan embedding pada token dan posisinya, sehingga menghasilkan vektor embedding dengan dimensi yang sama, lalu menjumlahkannya.
* Fungsi pengodean posisi tetap, seperti yang diusulkan dalam makalah aslinya.

<img src="../../../../../translated_images/id/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Gambar oleh penulis

Hasil embedding posisi merepresentasikan token asli sekaligus posisinya dalam suatu urutan.

### Self-Attention Multi-Head

Selanjutnya, kita perlu menangkap beberapa pola dalam urutan kita. Untuk melakukannya, Transformer menggunakan mekanisme **self-attention** , yang pada dasarnya adalah attention yang diterapkan pada urutan yang sama sebagai masukan dan keluaran. Penerapan self-attention memungkinkan kita memperhitungkan **konteks** dalam kalimat dan melihat kata-kata mana yang saling berkaitan. Misalnya, mekanisme ini memungkinkan kita melihat kata-kata yang dirujuk oleh koreferensi, seperti *it*, serta memperhitungkan konteks:

![Dalam "The animal didn't cross the street because it was too tired", attention dari "it" paling kuat tertuju pada "animal". Ketika "tired" diubah menjadi "wide", attention paling kuat tertuju pada "street".](../../../../../translated_images/id/CoreferenceResolution.861924d6d384a7d6.webp)

> Gambar dari [Blog Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Dalam Transformer, kita menggunakan **Multi-Head Attention** agar jaringan dapat menangkap beberapa jenis dependensi yang berbeda, misalnya hubungan kata jangka panjang dibandingkan jangka pendek, koreferensi dibandingkan jenis hubungan lainnya, dan sebagainya.

[Notebook TensorFlow](TransformersTF.ipynb) memuat detail lebih lanjut tentang implementasi lapisan Transformer.

### Attention Encoder-Decoder

Dalam Transformer, attention digunakan di dua tempat:

* Untuk menangkap pola dalam teks masukan menggunakan self-attention
* Untuk melakukan penerjemahan urutan — yaitu, lapisan attention di antara encoder dan decoder.

Attention encoder-decoder sangat mirip dengan mekanisme attention yang digunakan dalam RNN, seperti dijelaskan di awal bagian ini. Diagram animasi ini menjelaskan peran attention encoder-decoder.

![GIF animasi yang menunjukkan cara evaluasi dilakukan dalam model Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Karena setiap posisi masukan dipetakan secara independen ke setiap posisi keluaran, Transformer dapat diparalelkan dengan lebih baik daripada RNN, sehingga memungkinkan model bahasa yang jauh lebih besar dan ekspresif. Setiap attention head dapat digunakan untuk mempelajari berbagai hubungan antar kata yang meningkatkan kinerja tugas-tugas Natural Language Processing di tahap selanjutnya.

## BERT

**BERT** (Bidirectional Encoder Representations from Transformers) adalah jaringan Transformer multilapis yang sangat besar, dengan 12 lapisan untuk *BERT-base*, dan 24 lapisan untuk *BERT-large*. Model ini pertama-tama dipra-latih menggunakan korpus data teks yang besar (WikiPedia + buku) dengan pelatihan tanpa pengawasan (memprediksi kata yang disamarkan dalam kalimat). Selama prapelatihan, model menyerap pemahaman bahasa yang mendalam, yang kemudian dapat dimanfaatkan dengan kumpulan data lain melalui fine-tuning. Proses ini disebut **transfer learning**.

![BERT menerima kalimat dengan satu kata yang disamarkan dan memprediksi kata tersebut dari keluaran pada posisi yang disamarkan.](../../../../../translated_images/id/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Gambar [sumber](http://jalammar.github.io/illustrated-bert/)

## ✍️ Latihan: Transformer

Lanjutkan pembelajaran Anda melalui notebook berikut:

* [Transformer di PyTorch](TransformersPyTorch.ipynb)
* [Transformer di TensorFlow](TransformersTF.ipynb)

## Kesimpulan

Dalam pelajaran ini, Anda telah mempelajari Transformer dan mekanisme attention, yang semuanya merupakan alat penting dalam perangkat NLP. Ada banyak variasi arsitektur Transformer, termasuk BERT, DistilBERT, BigBird, GPT, dan lainnya, yang dapat disesuaikan melalui fine-tuning. Paket [HuggingFace](https://github.com/huggingface/) menyediakan repositori untuk melatih banyak arsitektur ini dengan PyTorch. Transformers v5 tidak lagi mendukung TensorFlow, sehingga [notebook TensorFlow](TransformersTF.ipynb) mengimplementasikan blok Transformer dengan Keras dan tidak menggunakan model Hugging Face.

## 🚀 Tantangan

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Tinjauan & Belajar Mandiri

* [Artikel blog](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), yang menjelaskan makalah klasik [Attention is all you need](https://arxiv.org/abs/1706.03762) tentang Transformer.
* [Serangkaian artikel blog](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) tentang Transformer, yang menjelaskan arsitekturnya secara terperinci.

## [Tugas](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->