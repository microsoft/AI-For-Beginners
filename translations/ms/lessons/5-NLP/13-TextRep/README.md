# Mewakilkan Teks sebagai Tensor

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Pengelasan Teks

Sepanjang bahagian pertama seksyen ini, kita akan menumpukan perhatian pada **tugas pengelasan teks** . Kita akan menggunakan [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) Dataset, yang mengandungi artikel berita seperti yang berikut:

* Kategori: Sains/Teknologi
* Tajuk: Syarikat di Ky. Memenangi Geran untuk Mengkaji Peptida (AP)
* Isi: AP - Sebuah syarikat yang diasaskan oleh penyelidik kimia di University of Louisville memenangi geran untuk membangunkan...

Matlamat kita adalah untuk mengelaskan item berita itu ke dalam salah satu kategori berdasarkan teks.

## Mewakilkan teks

Jika kita mahu menyelesaikan tugasan Pemprosesan Bahasa Semula Jadi (NLP) dengan rangkaian neural, kita memerlukan suatu cara untuk mewakilkan teks sebagai tensor. Komputer sudah pun mewakilkan aksara teks sebagai nombor yang dipadankan dengan fon pada skrin anda menggunakan pengekodan seperti ASCII atau UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/ms/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Sumber imej](https://www.seobility.net/en/wiki/ASCII)

Sebagai manusia, kita memahami maksud setiap huruf **mewakili**, dan cara semua aksara bergabung untuk membentuk perkataan dalam ayat. Walau bagaimanapun, komputer sendiri tidak mempunyai pemahaman sedemikian, dan rangkaian neural perlu mempelajari makna semasa latihan.

Oleh itu, kita boleh menggunakan pendekatan yang berbeza semasa mewakilkan teks:

* **Perwakilan pada aras aksara**, apabila kita mewakilkan teks dengan menganggap setiap aksara sebagai nombor. Jika kita mempunyai *C* aksara yang berbeza dalam korpus teks kita, perkataan *Hello* akan diwakilkan sebagai tensor 5x*C* . Setiap huruf akan bersamaan dengan satu lajur tensor dalam pengekodan one-hot.
* **Perwakilan pada aras perkataan**, yang dengannya kita mencipta **perbendaharaan kata** yang mengandungi semua perkataan dalam teks kita, kemudian mewakilkan perkataan menggunakan pengekodan one-hot. Pendekatan ini agak lebih baik kerana setiap huruf secara bersendirian tidak begitu bermakna, maka dengan menggunakan konsep semantik aras lebih tinggi — perkataan — kita memudahkan tugas rangkaian neural. Walau bagaimanapun, memandangkan saiz kamus yang besar, kita perlu mengendalikan tensor jarang berdimensi tinggi.

Tanpa mengira perwakilan yang digunakan, kita perlu terlebih dahulu menukar teks menjadi jujukan **token**, dengan setiap token berupa aksara, perkataan atau kadangkala sebahagian daripada perkataan. Kemudian, kita menukar token itu menjadi nombor, biasanya menggunakan **perbendaharaan kata**, dan nombor ini boleh dimasukkan ke dalam rangkaian neural menggunakan pengekodan one-hot.

## N-Gram

Dalam bahasa semula jadi, makna tepat perkataan hanya dapat ditentukan berdasarkan konteks. Contohnya, makna bagi *rangkaian neural* dan *rangkaian memancing* sangat berbeza. Salah satu cara untuk mengambil kira perkara ini adalah dengan membina model berdasarkan pasangan perkataan, dan menganggap pasangan perkataan sebagai token perbendaharaan kata yang berasingan. Dengan cara ini, ayat *Saya suka pergi memancing* akan diwakilkan oleh jujukan token berikut: *Saya suka*, *suka pergi*, *pergi memancing*, *memancing*. Masalah dengan pendekatan ini ialah saiz kamus meningkat dengan ketara, dan gabungan seperti *pergi memancing* dan *pergi membeli-belah* diwakilkan oleh token yang berbeza, yang tidak berkongsi sebarang persamaan semantik walaupun menggunakan kata kerja yang sama.  

Dalam sesetengah keadaan, kita juga boleh mempertimbangkan penggunaan tri-gram — gabungan tiga perkataan. Oleh itu, pendekatan ini sering dipanggil **n-gram**. Selain itu, penggunaan n-gram dengan perwakilan pada aras aksara juga munasabah; dalam hal ini, n-gram secara kasar akan bersamaan dengan suku kata yang berbeza.

## Beg Perkataan dan TF/IDF

Semasa menyelesaikan tugasan seperti pengelasan teks, kita perlu dapat mewakilkan teks dengan satu vektor bersaiz tetap, yang akan kita gunakan sebagai input kepada pengelas padat terakhir. Salah satu cara paling mudah untuk melakukannya adalah dengan menggabungkan semua perwakilan perkataan individu, contohnya dengan menjumlahkannya. Jika kita menjumlahkan pengekodan one-hot bagi setiap perkataan, kita akan memperoleh vektor kekerapan yang menunjukkan berapa kali setiap perkataan muncul dalam teks. Perwakilan teks sedemikian dipanggil **beg perkataan** (BoW).

<img src="../../../../../translated_images/ms/bow.3811869cff59368d.webp" width="90%"/>

> Imej oleh pengarang

BoW pada asasnya mewakilkan perkataan yang muncul dalam teks serta bilangannya, dan ini sememangnya boleh menjadi petunjuk yang baik tentang perkara yang dibincangkan dalam teks. Contohnya, artikel berita tentang politik berkemungkinan mengandungi perkataan seperti *presiden* dan *negara*, manakala penerbitan saintifik mungkin mengandungi perkataan seperti *pelanggar*, *ditemui*, dan sebagainya. Oleh itu, kekerapan perkataan boleh menjadi petunjuk yang baik tentang kandungan teks dalam banyak keadaan.

Masalah dengan BoW ialah perkataan umum tertentu, seperti *dan*, *ialah*, dan sebagainya, muncul dalam kebanyakan teks dan mempunyai kekerapan tertinggi, lalu menenggelamkan perkataan yang benar-benar penting. Kita boleh mengurangkan kepentingan perkataan tersebut dengan mengambil kira kekerapan kemunculan perkataan dalam keseluruhan koleksi dokumen. Inilah idea utama di sebalik pendekatan TF/IDF, yang dibincangkan dengan lebih terperinci dalam buku nota yang disertakan bersama pelajaran ini.

Walau bagaimanapun, tiada satu pun pendekatan ini dapat mengambil kira sepenuhnya **semantik** teks. Kita memerlukan model rangkaian neural yang lebih berkuasa untuk melakukannya, dan kita akan membincangkannya kemudian dalam seksyen ini.

## ✍️ Latihan: Perwakilan Teks

Teruskan pembelajaran anda dalam buku nota berikut:

* [Perwakilan Teks dengan PyTorch](TextRepresentationPyTorch.ipynb)
* [Perwakilan Teks dengan TensorFlow](TextRepresentationTF.ipynb)

## Kesimpulan

Setakat ini, kita telah mengkaji teknik yang boleh memberikan wajaran kekerapan kepada pelbagai perkataan. Namun, teknik tersebut tidak dapat mewakilkan makna atau susunan. Seperti yang dikatakan oleh ahli bahasa terkenal J. R. Firth pada tahun 1935, "Makna lengkap sesuatu perkataan sentiasa bergantung pada konteks, dan tiada kajian makna yang terpisah daripada konteks boleh dianggap serius." Kemudian dalam kursus ini, kita akan mempelajari cara menangkap maklumat kontekstual daripada teks menggunakan pemodelan bahasa.

## 🚀 Cabaran

Cuba beberapa latihan lain menggunakan beg perkataan dan model data yang berbeza. Anda mungkin mendapat inspirasi daripada [pertandingan di Kaggle ini](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Ulang kaji & Pembelajaran Kendiri

Asah kemahiran anda menggunakan pembenaman teks dan teknik beg perkataan di [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Tugasan: Buku Nota](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->