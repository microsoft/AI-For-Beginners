# Pemodelan Bahasa

Embedding semantik, seperti Word2Vec dan GloVe, sebenarnya merupakan langkah pertama ke arah **pemodelan bahasa** — iaitu mencipta model yang entah bagaimana *memahami* (atau *mewakili*) sifat bahasa.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Idea utama di sebalik pemodelan bahasa ialah melatihnya pada set data tanpa label secara tidak terselia. Ini penting kerana kita mempunyai jumlah teks tanpa label yang sangat banyak, manakala jumlah teks berlabel sentiasa terhad oleh usaha yang dapat kita luangkan untuk pelabelan. Selalunya, kita boleh membina model bahasa yang boleh **meramalkan perkataan yang hilang** dalam teks, kerana mudah untuk menyamarkan perkataan rawak dalam teks dan menggunakannya sebagai sampel latihan.

## Melatih Embedding

Dalam contoh terdahulu, kita menggunakan embedding semantik pralatih, tetapi menarik untuk melihat cara embedding tersebut boleh dilatih. Terdapat beberapa idea yang boleh digunakan:

* **N-Gram** pemodelan bahasa, apabila kita meramalkan token dengan melihat N token sebelumnya (N-gram)
* **Beg Kata Berterusan** (CBoW), apabila kita meramalkan token di tengah $W_0$ dalam jujukan token $W_{-N}$, ..., $W_N$.
* **Skip-gram**, apabila kita meramalkan satu set token bersebelahan {$W_{-N},\titik-titik, W_{-1}, W_1,\titik-titik, W_N$} daripada token di tengah $W_0$.

![imej daripada kertas kerja tentang menukar perkataan kepada vektor](../../../../../translated_images/ms/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Imej daripada [kertas ini](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Buku Nota Contoh: Melatih model CBoW

Teruskan pembelajaran anda dalam buku nota berikut:

* [Melatih CBoW Word2Vec dengan TensorFlow](CBoW-TF.ipynb)
* [Melatih CBoW Word2Vec dengan PyTorch](CBoW-PyTorch.ipynb)

## Melatih Word2Vec dan FastText dengan Gensim

Selepas menulis gelung latihan sendiri, cuba gunakan pustaka yang mengendalikan gelung itu untuk anda. [Melatih Word2Vec dan FastText dengan Gensim](Embeddings-Gensim.ipynb), yang pada asalnya disumbangkan oleh @pravin-python, melatih embedding CBoW, skip-gram dan FastText pada AG News. Ia meneroka perkataan serupa, memvisualisasikan vektor, menyimpan dan memuatkannya semula, serta membandingkan embedding beku dan ditala halus dalam pengelas berita.

Gunakan Python 3.11 atau 3.12 dengan Gensim 4.4.0. Pasang [keperluan](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) buku nota ini dalam persekitaran berasingan; fail ini memastikan NumPy 1.26.4 dan SciPy 1.17.1 digunakan bersama. Pelaksanaan penuh menggunakan CPU di Linux Docker pada 2026-12-12 mengambil masa 143 saat dengan Python 3.11.18 dan 151 saat dengan Python 3.12.16, menggunakan had empat CPU serta tetapan data dan latihan lalai. Ini ialah ukuran, bukannya had masa; mesin lain mungkin mengambil masa lebih lama. Buku nota ini menerangkan cara ia mengendalikan artikel yang tiada perkataan yang diketahui.

## Kesimpulan

Dalam pelajaran sebelumnya, kita telah melihat bahawa embedding perkataan berfungsi seperti sihir! Kini kita tahu bahawa melatih embedding perkataan bukan tugas yang terlalu rumit, dan kita sepatutnya dapat melatih embedding perkataan kita sendiri untuk teks khusus domain jika perlu. 

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Ulasan & Pembelajaran Kendiri

* [Tutorial rasmi PyTorch tentang Pemodelan Bahasa](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Tutorial rasmi TensorFlow tentang melatih model Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Lihat [dokumentasi Gensim Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) untuk parameter latihan pustaka tersebut.

## 🚀 [Tugasan: Latih Model Skip-Gram](lab/README.md)

Dalam makmal, kami mencabar anda untuk mengubah suai kod daripada pelajaran ini untuk melatih model skip-gram dan bukannya CBoW. [Baca butirannya](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->