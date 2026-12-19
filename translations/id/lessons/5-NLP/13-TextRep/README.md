# Merepresentasikan Teks sebagai Tensor

## [Kuis prapelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Klasifikasi Teks

Sepanjang bagian pertama dari bagian ini, kita akan berfokus pada **klasifikasi teks** . Kita akan menggunakan [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) Dataset, yang berisi artikel berita seperti berikut:

* Kategori: Sains/Teknologi
* Judul: Perusahaan Ky. Memenangkan Hibah untuk Meneliti Peptida (AP)
* Isi: AP - Sebuah perusahaan yang didirikan oleh peneliti kimia di University of Louisville memenangkan hibah untuk mengembangkan...

Tujuan kita adalah mengklasifikasikan berita tersebut ke dalam salah satu kategori berdasarkan teksnya.

## Merepresentasikan teks

Jika kita ingin menyelesaikan tugas Pemrosesan Bahasa Alami (NLP) dengan jaringan neural, kita memerlukan cara untuk merepresentasikan teks sebagai tensor. Komputer sudah merepresentasikan karakter tekstual sebagai angka yang dipetakan ke fon di layar menggunakan pengodean seperti ASCII atau UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/id/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Sumber gambar](https://www.seobility.net/en/wiki/ASCII)

Sebagai manusia, kita memahami apa yang direpresentasikan oleh setiap huruf **merepresentasikan**, dan bagaimana semua karakter bergabung membentuk kata-kata dalam sebuah kalimat. Namun, komputer sendiri tidak memiliki pemahaman seperti itu, sehingga jaringan neural harus mempelajari maknanya selama pelatihan.

Oleh karena itu, kita dapat menggunakan berbagai pendekatan untuk merepresentasikan teks:

* **Representasi tingkat karakter**, ketika kita merepresentasikan teks dengan memperlakukan setiap karakter sebagai angka. Jika kita memiliki *C* karakter berbeda dalam korpus teks kita, kata *Hello* akan direpresentasikan oleh tensor berukuran 5x*C* . Setiap huruf akan bersesuaian dengan satu kolom tensor dalam pengodean one-hot.
* **Representasi tingkat kata**, yang membuat sebuah **kosakata** dari semua kata dalam teks kita, lalu merepresentasikan kata menggunakan pengodean one-hot. Pendekatan ini sedikit lebih baik, karena setiap huruf sendiri tidak memiliki banyak makna, sehingga dengan menggunakan konsep semantik tingkat lebih tinggi—kata-kata—kita menyederhanakan tugas bagi jaringan neural. Namun, karena ukuran kamus yang besar, kita perlu menangani tensor renggang berdimensi tinggi.

Terlepas dari representasi yang digunakan, pertama-tama kita perlu mengubah teks menjadi urutan **token**, yang masing-masing berupa karakter, kata, atau terkadang bahkan bagian dari kata. Kemudian, kita mengubah token menjadi angka, biasanya dengan menggunakan **kosakata**, dan angka ini dapat dimasukkan ke jaringan neural menggunakan pengodean one-hot.

## N-Gram

Dalam bahasa alami, makna tepat suatu kata hanya dapat ditentukan berdasarkan konteks. Misalnya, makna dari *jaringan neural* dan *jaringan penangkapan ikan* sangat berbeda. Salah satu cara untuk memperhitungkan hal ini adalah membangun model berdasarkan pasangan kata dan menganggap setiap pasangan kata sebagai token kosakata tersendiri. Dengan demikian, kalimat *Saya suka pergi memancing* akan direpresentasikan oleh urutan token berikut: *Saya suka*, *suka pergi*, *pergi memancing*, *memancing*. Masalah dengan pendekatan ini adalah ukuran kamus bertambah secara signifikan, dan kombinasi seperti *pergi memancing* dan *pergi berbelanja* direpresentasikan sebagai token yang berbeda, tanpa kesamaan semantik meskipun menggunakan kata kerja yang sama.  

Dalam beberapa kasus, kita juga dapat mempertimbangkan penggunaan tri-gram—kombinasi tiga kata. Karena itu, pendekatan ini sering disebut **n-gram**. Selain itu, n-gram juga masuk akal digunakan dengan representasi tingkat karakter; dalam hal ini, n-gram kira-kira akan bersesuaian dengan suku kata yang berbeda.

## Kantong Kata dan TF/IDF

Saat menyelesaikan tugas seperti klasifikasi teks, kita perlu merepresentasikan teks sebagai satu vektor berukuran tetap, yang akan digunakan sebagai masukan bagi pengklasifikasi padat terakhir. Salah satu cara paling sederhana untuk melakukannya adalah menggabungkan semua representasi kata secara terpisah, misalnya dengan menjumlahkannya. Jika kita menjumlahkan pengodean one-hot untuk setiap kata, kita akan memperoleh vektor frekuensi yang menunjukkan berapa kali setiap kata muncul dalam teks. Representasi teks seperti ini disebut **kantong kata** (BoW).

<img src="../../../../../translated_images/id/bow.3811869cff59368d.webp" width="90%"/>

> Gambar oleh penulis

BoW pada dasarnya merepresentasikan kata-kata apa yang muncul dalam teks dan seberapa sering kemunculannya, yang memang dapat menjadi petunjuk bagus tentang isi teks. Misalnya, artikel berita tentang politik kemungkinan memuat kata-kata seperti *presiden* dan *negara*, sedangkan publikasi ilmiah mungkin memuat kata-kata seperti *kolider*, *ditemukan*, dan sebagainya. Jadi, frekuensi kata dalam banyak kasus dapat menjadi petunjuk yang baik tentang isi teks.

Masalah dengan BoW adalah kata-kata umum tertentu, seperti *dan*, *adalah*, dan sebagainya, muncul dalam sebagian besar teks dan memiliki frekuensi tertinggi, sehingga kata-kata yang benar-benar penting menjadi tersamarkan. Kita dapat mengurangi bobot kata-kata tersebut dengan mempertimbangkan frekuensi kemunculannya di seluruh kumpulan dokumen. Inilah gagasan utama di balik TF/Pendekatan IDF, yang dibahas lebih terperinci dalam notebook yang disertakan pada pelajaran ini.

Namun, tak satu pun dari pendekatan tersebut dapat sepenuhnya memperhitungkan **semantik** teks. Untuk melakukannya, kita memerlukan model jaringan neural yang lebih kuat, yang akan kita bahas nanti di bagian ini.

## ✍️ Latihan: Representasi Teks

Lanjutkan pembelajaran Anda melalui notebook berikut:

* [Representasi Teks dengan PyTorch](TextRepresentationPyTorch.ipynb)
* [Representasi Teks dengan TensorFlow](TextRepresentationTF.ipynb)

## Kesimpulan

Sejauh ini, kita telah mempelajari teknik yang dapat memberikan bobot frekuensi pada berbagai kata. Namun, teknik-teknik tersebut tidak mampu merepresentasikan makna atau urutan. Seperti yang dikatakan ahli bahasa terkenal J. R. Firth pada tahun 1935, "Makna lengkap suatu kata selalu bergantung pada konteks, dan kajian makna apa pun yang terlepas dari konteks tidak dapat dianggap serius." Nanti dalam kursus ini, kita akan mempelajari cara menangkap informasi kontekstual dari teks menggunakan pemodelan bahasa.

## 🚀 Tantangan

Cobalah beberapa latihan lain menggunakan kantong kata dan berbagai model data. Anda mungkin mendapat inspirasi dari [kompetisi di Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Kuis pascapelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Tinjauan & Belajar Mandiri

Latih keterampilan Anda dengan teknik penyematan teks dan kantong kata di [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Tugas: Notebook](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->