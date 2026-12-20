# Pembenaman

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Semasa melatih pengelas berasaskan BoW atau TF/IDF, kami menggunakan vektor beg perkataan berdimensi tinggi dengan panjang `vocab_size`, dan secara jelas menukar vektor perwakilan kedudukan berdimensi rendah kepada perwakilan satu panas yang jarang. Walau bagaimanapun, perwakilan satu panas ini tidak cekap dari segi penggunaan memori. Selain itu, setiap perkataan dianggap secara berasingan, iaitu vektor berkod satu panas tidak menunjukkan sebarang persamaan semantik antara perkataan.

Idea **pembenaman** adalah untuk mewakili perkataan dengan vektor padat berdimensi lebih rendah, yang sedikit sebanyak mencerminkan makna semantik sesuatu perkataan. Kita akan membincangkan cara membina pembenaman perkataan yang bermakna kemudian, tetapi buat masa ini, anggap sahaja pembenaman sebagai cara mengurangkan dimensi vektor perkataan.

Oleh itu, lapisan pembenaman akan menerima perkataan sebagai input dan menghasilkan vektor output dengan dimensi yang ditentukan `embedding_size`. Dari satu segi, ia sangat serupa dengan lapisan `Linear` , tetapi bukannya menerima vektor berkod satu panas, lapisan ini boleh menerima nombor perkataan sebagai input, sekali gus membolehkan kita mengelakkan penciptaan vektor berkod satu panas yang besar.

Dengan menggunakan lapisan pembenaman sebagai lapisan pertama dalam rangkaian pengelas kita, kita boleh beralih daripada beg perkataan kepada model **beg pembenaman** , yang mula-mula menukar setiap perkataan dalam teks kita kepada pembenaman yang sepadan, kemudian mengira fungsi agregat terhadap semua pembenaman tersebut, seperti `sum`, `average` atau `max`.  

![Imej yang menunjukkan pengelas pembenaman untuk lima perkataan dalam jujukan.](../../../../../translated_images/ms/embedding-classifier-example.b77f021a7ee67eee.webp)

> Imej oleh pengarang

## ✍️ Latihan: Pembenaman

Teruskan pembelajaran anda dalam buku nota berikut:
* [Pembenaman dengan PyTorch](EmbeddingsPyTorch.ipynb)
* [Pembenaman dengan TensorFlow](EmbeddingsTF.ipynb)

## Pembenaman Semantik: Word2Vec

Walaupun lapisan pembenaman mempelajari cara memetakan perkataan kepada perwakilan vektor, perwakilan ini tidak semestinya mempunyai makna semantik yang ketara. Alangkah baiknya jika kita dapat mempelajari perwakilan vektor yang menjadikan perkataan serupa atau sinonim sepadan dengan vektor yang berdekatan antara satu sama lain berdasarkan suatu jarak vektor (contohnya jarak Euclidean).

Untuk berbuat demikian, kita perlu melatih awal model pembenaman kita pada himpunan teks yang besar dengan cara tertentu. Salah satu cara untuk melatih pembenaman semantik dipanggil [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Kaedah ini berasaskan dua seni bina utama yang digunakan untuk menghasilkan perwakilan taburan bagi perkataan:

 - **Beg perkataan berterusan** (CBoW) — dalam seni bina ini, kita melatih model untuk meramal perkataan berdasarkan konteks sekeliling. Diberikan ngram $(W_{-2},W_{-1},W_0,W_1,W_2)$, matlamat model ini adalah untuk meramal $W_0$ daripada $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** membalikkan tugas CBoW: kaedah ini menggunakan perkataan semasa untuk meramal perkataan dalam konteks sekelilingnya.

CBoW lebih pantas, manakala skip-gram lebih perlahan tetapi lebih baik dalam mewakili perkataan yang jarang ditemui.

![Imej yang menunjukkan algoritma CBoW dan Skip-Gram untuk menukar perkataan kepada vektor.](../../../../../translated_images/ms/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Imej daripada [kertas ini](https://arxiv.org/pdf/1301.3781.pdf)

Pembenaman pralatih Word2Vec (serta model lain yang serupa, seperti GloVe,) juga boleh digunakan sebagai ganti lapisan pembenaman dalam rangkaian neural. Walau bagaimanapun, kita perlu menangani perbendaharaan kata kerana perbendaharaan kata yang digunakan untuk melatih awal Word2Vec/dan GloVe mungkin berbeza daripada perbendaharaan kata dalam korpus teks kita. Lihat buku nota di atas untuk mengetahui cara menyelesaikan masalah ini.

## Pembenaman Kontekstual

Satu batasan utama perwakilan pembenaman pralatih tradisional seperti Word2Vec ialah masalah penyahkekaburan makna perkataan. Walaupun pembenaman pralatih dapat menangkap sebahagian makna perkataan dalam konteks, setiap makna yang mungkin bagi sesuatu perkataan dikodkan dalam pembenaman yang sama. Hal ini boleh menimbulkan masalah dalam model hiliran, kerana banyak perkataan seperti 'play' mempunyai makna yang berbeza bergantung pada konteks penggunaannya.

Sebagai contoh, perkataan 'play' dalam dua ayat berikut mempunyai makna yang agak berbeza:

- Saya pergi menonton sebuah **persembahan** di teater.
- John mahu **bermain** dengan rakan-rakannya.

Pembenaman pralatih di atas mewakili kedua-dua makna perkataan 'play' ini dalam pembenaman yang sama. Untuk mengatasi batasan ini, kita perlu membina pembenaman berdasarkan **model bahasa**, yang dilatih menggunakan korpus teks yang besar dan *mengetahui* cara perkataan boleh digabungkan dalam konteks yang berbeza. Perbincangan tentang pembenaman kontekstual di luar skop tutorial ini, tetapi kita akan membincangkannya semula apabila mempelajari model bahasa kemudian dalam kursus ini.

## Kesimpulan

Dalam pelajaran ini, anda telah mempelajari cara membina dan menggunakan lapisan pembenaman dalam TensorFlow dan Pytorch untuk mencerminkan makna semantik perkataan dengan lebih baik.

## 🚀 Cabaran

Word2Vec telah digunakan dalam beberapa aplikasi yang menarik, termasuk menjana lirik lagu dan puisi. Lihat [artikel ini](https://www.politetype.com/blog/word2vec-color-poems) yang menerangkan cara pengarang menggunakan Word2Vec untuk menjana puisi. Tonton juga [video ini oleh Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) untuk mengetahui penjelasan lain tentang teknik ini. Kemudian cuba gunakan teknik ini pada korpus teks anda sendiri, mungkin daripada Kaggle.

## Tambahan Pilihan: Bandingkan Pembenaman pada Komputer Anda Sendiri

Jika anda ingin melihat model pembenaman moden berbanding beg perkataan biasa, cuba [makmal Bandingkan Pembenaman dengan Model Tempatan](../../X-Extras/X4-Embeddings/README.md) pilihan ini. Ia menjalankan model kecil dengan Foundry Local pada komputer anda sendiri, tidak memerlukan akaun atau kunci, dan hanya memuat turun kira-kira 495 MB jika anda bersetuju. Tiada bahagian lain dalam kursus ini bergantung padanya.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Ulang Kaji & Pembelajaran Kendiri

Baca kertas ini tentang Word2Vec: [Anggaran Cekap bagi Perwakilan Perkataan dalam Ruang Vektor](https://arxiv.org/pdf/1301.3781.pdf)

## [Tugasan: Buku Nota](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->