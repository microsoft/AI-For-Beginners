# Embedding

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Saat melatih pengklasifikasi berdasarkan BoW atau TF/-IDF, kita bekerja dengan vektor bag-of-words berdimensi tinggi yang panjangnya `vocab_size`, dan secara eksplisit mengonversi vektor representasi posisi berdimensi rendah menjadi representasi one-hot yang jarang. Namun, representasi one-hot ini tidak hemat memori. Selain itu, setiap kata diperlakukan secara terpisah, yaitu vektor yang dikodekan one-hot tidak menunjukkan kemiripan semantik antar kata.

Gagasan **embedding** adalah merepresentasikan kata dengan vektor padat berdimensi lebih rendah, yang entah bagaimana mencerminkan makna semantik sebuah kata. Nanti kita akan membahas cara membangun embedding kata yang bermakna, tetapi untuk saat ini, anggap saja embedding sebagai cara untuk mengurangi dimensi vektor kata.

Jadi, lapisan embedding akan menerima sebuah kata sebagai masukan dan menghasilkan vektor keluaran dengan ukuran yang ditentukan `embedding_size`. Dalam arti tertentu, lapisan ini sangat mirip dengan lapisan `Linear` , tetapi alih-alih menerima vektor yang dikodekan one-hot, lapisan ini dapat menerima nomor kata sebagai masukan sehingga kita tidak perlu membuat vektor besar yang dikodekan one-hot.

Dengan menggunakan lapisan embedding sebagai lapisan pertama dalam jaringan pengklasifikasi, kita dapat beralih dari bag-of-words ke model **embedding bag** , yang mula-mula mengonversi setiap kata dalam teks kita menjadi embedding yang sesuai, lalu menghitung fungsi agregat atas semua embedding tersebut, seperti `sum`, `average` atau `max`.  

![Gambar yang menunjukkan pengklasifikasi embedding untuk lima kata dalam urutan.](../../../../../translated_images/id/embedding-classifier-example.b77f021a7ee67eee.webp)

> Gambar oleh penulis

## ✍️ Latihan: Embedding

Lanjutkan pembelajaran Anda di notebook berikut:
* [Embedding dengan PyTorch](EmbeddingsPyTorch.ipynb)
* [Embedding dengan TensorFlow](EmbeddingsTF.ipynb)

## Embedding Semantik: Word2Vec

Meskipun lapisan embedding mempelajari pemetaan kata ke representasi vektor, representasi ini belum tentu memiliki makna semantik yang berarti. Akan lebih baik jika kita mempelajari representasi vektor sedemikian rupa sehingga kata-kata serupa atau sinonim memiliki vektor yang berdekatan berdasarkan suatu jarak vektor (misalnya jarak Euclidean).

Untuk melakukannya, kita perlu melakukan prapelatihan pada model embedding menggunakan kumpulan teks yang besar dengan cara tertentu. Salah satu cara untuk melatih embedding semantik disebut [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Metode ini didasarkan pada dua arsitektur utama yang digunakan untuk menghasilkan representasi terdistribusi dari kata:

 - **Continuous bag-of-words** (CBoW) — dalam arsitektur ini, kita melatih model untuk memprediksi sebuah kata dari konteks di sekitarnya. Dengan n-gram $(W_{-2},W_{-1},W_0,W_1,W_2)$, tujuan model adalah memprediksi $W_0$ dari $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** membalik tugas CBoW: metode ini menggunakan kata saat ini untuk memprediksi kata-kata dalam konteks di sekitarnya.

CBoW lebih cepat, sedangkan skip-gram lebih lambat, tetapi lebih baik dalam merepresentasikan kata-kata yang jarang muncul.

![Gambar yang menunjukkan algoritme CBoW dan Skip-Gram untuk mengonversi kata menjadi vektor.](../../../../../translated_images/id/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Gambar dari [makalah ini](https://arxiv.org/pdf/1301.3781.pdf)

Embedding pralatih Word2Vec (serta model serupa lainnya, seperti GloVe,) juga dapat digunakan sebagai pengganti lapisan embedding dalam jaringan neural. Namun, kita perlu menangani kosakata, karena kosakata yang digunakan untuk melatih Word2Vec sebelumnya/dan GloVe kemungkinan berbeda dari kosakata dalam korpus teks kita. Lihat Notebook di atas untuk mengetahui cara mengatasi masalah ini.

## Embedding Kontekstual

Salah satu keterbatasan utama representasi embedding pralatih tradisional seperti Word2Vec adalah masalah disambiguasi makna kata. Meskipun embedding pralatih dapat menangkap sebagian makna kata dalam konteks, semua kemungkinan makna suatu kata dikodekan dalam embedding yang sama. Hal ini dapat menimbulkan masalah pada model lanjutan, karena banyak kata—seperti kata 'play'—memiliki makna berbeda bergantung pada konteks penggunaannya.

Sebagai contoh, kata 'play' dalam kedua kalimat berikut memiliki makna yang cukup berbeda:

- Saya pergi menonton **pertunjukan** di teater.
- John ingin **bermain** bersama teman-temannya.

Embedding pralatih di atas merepresentasikan kedua makna kata 'play' ini dalam embedding yang sama. Untuk mengatasi keterbatasan ini, kita perlu membangun embedding berdasarkan **model bahasa**, yang dilatih menggunakan korpus teks yang besar dan *memahami* bagaimana kata-kata dapat dirangkai dalam berbagai konteks. Pembahasan tentang embedding kontekstual berada di luar cakupan tutorial ini, tetapi kita akan membahasnya kembali saat mempelajari model bahasa nanti dalam kursus ini.

## Kesimpulan

Dalam pelajaran ini, Anda telah mempelajari cara membangun dan menggunakan lapisan embedding di TensorFlow dan PyTorch untuk merepresentasikan makna semantik kata dengan lebih baik.

## 🚀 Tantangan

Word2Vec telah digunakan dalam berbagai penerapan menarik, termasuk membuat lirik lagu dan puisi. Lihat [artikel ini](https://www.politetype.com/blog/word2vec-color-poems) yang menjelaskan cara penulis menggunakan Word2Vec untuk membuat puisi. Tonton juga [video ini oleh Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) untuk mengetahui penjelasan lain tentang teknik ini. Kemudian, cobalah menerapkan teknik-teknik ini pada korpus teks Anda sendiri, mungkin yang bersumber dari Kaggle.

## Tambahan Opsional: Bandingkan Embedding di Komputer Anda Sendiri

Jika Anda ingin membandingkan model embedding modern dengan bag of words biasa, cobalah [lab Bandingkan Embedding dengan Model Lokal](../../X-Extras/X4-Embeddings/README.md) opsional ini. Lab ini menjalankan model kecil dengan Foundry Local di komputer Anda sendiri, tidak memerlukan akun atau kunci, dan hanya mengunduh sekitar 495 MB jika Anda menyetujuinya. Bagian lain dari kursus ini tidak bergantung padanya.

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Tinjauan & Belajar Mandiri

Baca makalah tentang Word2Vec ini: [Estimasi Efisien Representasi Kata dalam Ruang Vektor](https://arxiv.org/pdf/1301.3781.pdf)

## [Tugas: Notebook](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->