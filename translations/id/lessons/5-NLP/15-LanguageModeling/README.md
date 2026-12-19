# Pemodelan Bahasa

Embedding semantik, seperti Word2Vec dan GloVe, sebenarnya merupakan langkah awal menuju **pemodelan bahasa** — membuat model yang entah bagaimana *memahami* (atau *merepresentasikan*) hakikat bahasa.

## [Kuis prakuliah](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Gagasan utama di balik pemodelan bahasa adalah melatih model menggunakan kumpulan data tanpa label secara tidak terawasi. Ini penting karena kita memiliki sangat banyak teks tanpa label, sementara jumlah teks berlabel akan selalu terbatas oleh upaya yang dapat kita curahkan untuk memberi label. Sering kali, kita dapat membangun model bahasa yang mampu **memprediksi kata yang hilang** dalam teks, karena kita dapat dengan mudah menyamarkan kata acak dalam teks dan menggunakannya sebagai sampel pelatihan.

## Melatih Embedding

Dalam contoh-contoh sebelumnya, kita menggunakan embedding semantik yang telah dilatih sebelumnya, tetapi menarik untuk melihat bagaimana embedding tersebut dapat dilatih. Ada beberapa gagasan yang dapat digunakan:

* **N-Gram** pemodelan bahasa, saat kita memprediksi sebuah token dengan melihat N token sebelumnya (N-gram)
* **Continuous Bag-of-Words** (CBoW), saat kita memprediksi token di tengah $W_0$ dalam urutan token $W_{-N}$, ..., $W_N$.
* **Skip-gram**, saat kita memprediksi sekumpulan token tetangga {$W_{-N},\titik-titik, W_{-1}, W_1,\titik-titik, W_N$} dari token di tengah $W_0$.

![gambar dari makalah tentang mengubah kata menjadi vektor](../../../../../translated_images/id/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Gambar dari [makalah ini](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Notebook Contoh: Melatih model CBoW

Lanjutkan pembelajaran Anda di notebook berikut:

* [Melatih Word2Vec CBoW dengan TensorFlow](CBoW-TF.ipynb)
* [Melatih Word2Vec CBoW dengan PyTorch](CBoW-PyTorch.ipynb)

## Melatih Word2Vec dan FastText dengan Gensim

Setelah menulis sendiri loop pelatihan, coba gunakan pustaka yang menangani loop tersebut untuk Anda. [Melatih Word2Vec dan FastText dengan Gensim](Embeddings-Gensim.ipynb), yang awalnya dikontribusikan oleh @pravin-python, melatih embedding CBoW, skip-gram, dan FastText pada AG News. Notebook ini mengeksplorasi kata-kata yang mirip, memvisualisasikan vektor, menyimpan dan memuatnya kembali, serta membandingkan embedding yang dibekukan dan yang disetel lebih lanjut dalam pengklasifikasi berita.

Gunakan Python 3.11 atau 3.12 dengan Gensim 4.4.0. Pasang [dependensi](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) notebook ini di lingkungan terpisah; berkas ini mempertahankan NumPy 1.26.4 dan SciPy 1.17.1 agar tetap digunakan bersama. Eksekusi penuh di CPU pada Linux Docker tanggal 2026-12-12 memerlukan waktu 143 detik dengan Python 3.11.18 dan 151 detik dengan Python 3.12.16, menggunakan batas empat CPU serta pengaturan data dan pelatihan bawaan. Ini adalah hasil pengukuran, bukan batas waktu; mesin lain mungkin memerlukan waktu lebih lama. Notebook ini menjelaskan cara menangani artikel yang tidak memiliki kata yang dikenal.

## Kesimpulan

Pada pelajaran sebelumnya, kita telah melihat bahwa embedding kata bekerja seperti sulap! Sekarang kita tahu bahwa melatih embedding kata bukanlah tugas yang terlalu rumit, dan bila diperlukan, kita seharusnya dapat melatih embedding kata sendiri untuk teks khusus domain. 

## [Kuis pascakuliahan](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Tinjauan & Belajar Mandiri

* [Tutorial resmi PyTorch tentang Pemodelan Bahasa](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Tutorial resmi TensorFlow tentang melatih model Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Lihat [dokumentasi Gensim Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) untuk parameter pelatihan pustaka tersebut.

## 🚀 [Tugas: Melatih Model Skip-Gram](lab/README.md)

Di lab, kami menantang Anda untuk mengubah kode dari pelajaran ini agar melatih model skip-gram, bukan CBoW. [Baca detailnya](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->