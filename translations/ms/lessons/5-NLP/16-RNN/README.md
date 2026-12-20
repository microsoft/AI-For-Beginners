# Rangkaian Neural Berulang

## [Kuiz prakuliah](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Dalam bahagian sebelum ini, kita telah menggunakan perwakilan semantik teks yang kaya dan pengelas linear ringkas di atas pembenaman. Seni bina ini menangkap makna terkumpul perkataan dalam ayat, tetapi tidak mengambil kira **susunan** perkataan, kerana operasi pengagregatan di atas pembenaman telah menghilangkan maklumat ini daripada teks asal. Oleh sebab model ini tidak dapat memodelkan susunan perkataan, model ini tidak dapat menyelesaikan tugasan yang lebih kompleks atau samar seperti penjanaan teks atau soal jawab.

Untuk menangkap makna jujukan teks, kita perlu menggunakan seni bina rangkaian neural yang lain, yang dipanggil **rangkaian neural berulang**, atau RNN. Dalam RNN, kita menghantar ayat melalui rangkaian satu simbol pada satu masa, dan rangkaian itu menghasilkan suatu **keadaan**, yang kemudiannya kita hantar semula ke rangkaian bersama simbol seterusnya.

![RNN](../../../../../translated_images/ms/rnn.27f5c29c53d727b5.webp)

> Imej oleh pengarang

Diberi jujukan token input X<sub>0</sub>,...,X<sub>n</sub>, RNN membentuk jujukan blok rangkaian neural dan melatih jujukan ini dari hujung ke hujung menggunakan perambatan balik. Setiap blok rangkaian menerima sepasang (X<sub>i</sub>,S<sub>i</sub>) sebagai input, lalu menghasilkan S<sub>i+1</sub> sebagai hasil. Keadaan akhir S<sub>n</sub> atau (output Y<sub>n</sub>) dimasukkan ke dalam pengelas linear untuk menghasilkan keputusan. Semua blok rangkaian berkongsi pemberat yang sama dan dilatih dari hujung ke hujung menggunakan satu laluan perambatan balik.

Oleh sebab vektor keadaan S<sub>0</sub>,...,S<sub>n</sub> dihantar melalui rangkaian, rangkaian dapat mempelajari kebergantungan berjujukan antara perkataan. Sebagai contoh, apabila perkataan *tidak* muncul di suatu tempat dalam jujukan, rangkaian boleh mempelajari cara menafikan unsur tertentu dalam vektor keadaan, lalu menghasilkan penafian.

> ✅ Memandangkan pemberat semua blok RNN dalam gambar di atas dikongsi, gambar yang sama boleh diwakili sebagai satu blok (di sebelah kanan) dengan gelung maklum balas berulang, yang menghantar keadaan output rangkaian kembali ke input.

## Anatomi Sel RNN

Mari kita lihat susunan sel RNN ringkas. Sel ini menerima keadaan sebelumnya S<sub>i-1</sub> dan simbol semasa X<sub>i</sub> sebagai input, dan perlu menghasilkan keadaan output S<sub>i</sub> (dan, kadangkala, kita juga berminat dengan output lain Y<sub>i</sub>, seperti dalam kes rangkaian generatif).

Sel RNN ringkas mempunyai dua matriks pemberat di dalamnya: satu mengubah simbol input (kita namakannya W), dan satu lagi mengubah keadaan input (H). Dalam kes ini, output rangkaian dikira sebagai &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), dengan &sigma; ialah fungsi pengaktifan dan b ialah bias tambahan.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/ms/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Imej oleh pengarang

Dalam banyak kes, token input dihantar melalui lapisan pembenaman sebelum memasuki RNN untuk mengurangkan dimensi. Dalam kes ini, jika dimensi vektor input ialah *emb_size*, dan vektor keadaan ialah *hid_size* - saiz W ialah *emb_size*&times;*hid_size*, dan saiz H ialah *hid_size*&times;*hid_size*.

## Memori Jangka Pendek Panjang (LSTM)

Salah satu masalah utama RNN klasik ialah masalah yang disebut **kecerunan lenyap** . Oleh sebab RNN dilatih dari hujung ke hujung dalam satu laluan perambatan balik, rangkaian sukar menyebarkan ralat ke lapisan pertama, lalu tidak dapat mempelajari hubungan antara token yang berjauhan. Salah satu cara untuk mengelakkan masalah ini ialah memperkenalkan **pengurusan keadaan secara eksplisit** dengan menggunakan apa yang dipanggil **pintu**. Terdapat dua seni bina terkenal daripada jenis ini: **Memori Jangka Pendek Panjang** (LSTM) dan **Unit Geganti Berpintu** (GRU).

![Imej yang menunjukkan contoh sel memori jangka pendek panjang](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Sumber imej belum ditentukan

Rangkaian LSTM disusun dengan cara yang serupa dengan RNN, tetapi terdapat dua keadaan yang dihantar dari satu lapisan ke lapisan seterusnya: keadaan sebenar C dan vektor tersembunyi H. Pada setiap unit, vektor tersembunyi H<sub>i</sub> digabungkan dengan input X<sub>i</sub>, dan kedua-duanya mengawal apa yang berlaku kepada keadaan C melalui **pintu**. Setiap pintu ialah rangkaian neural dengan pengaktifan sigmoid (output dalam julat [0,1]), yang boleh dianggap sebagai topeng bit demi bit apabila didarab dengan vektor keadaan. Pintu-pintu berikut ialah (dari kiri ke kanan dalam gambar di atas):

* Pintu **lupa** menerima vektor tersembunyi dan menentukan komponen vektor C yang perlu dilupakan dan yang perlu dikekalkan.
* Pintu **input** mengambil sebahagian maklumat daripada vektor input dan vektor tersembunyi lalu memasukkannya ke dalam keadaan.
* Pintu **output** mengubah keadaan melalui lapisan linear dengan pengaktifan *tanh* , kemudian memilih sebahagian komponennya menggunakan vektor tersembunyi H<sub>i</sub> untuk menghasilkan keadaan baharu C<sub>i+1</sub>.

Komponen keadaan C boleh dianggap sebagai bendera yang boleh dihidupkan dan dimatikan. Sebagai contoh, apabila kita menemui nama *Alice* dalam jujukan, kita mungkin mahu menganggapnya sebagai watak perempuan, lalu menaikkan bendera dalam keadaan yang menunjukkan bahawa terdapat kata nama feminin dalam ayat. Apabila kita kemudian menemui frasa *dan Tom*, kita akan menaikkan bendera yang menunjukkan bahawa terdapat kata nama jamak. Oleh itu, dengan memanipulasi keadaan, kita boleh menjejaki sifat tatabahasa bahagian-bahagian ayat.

> ✅ Sumber yang sangat baik untuk memahami cara dalaman LSTM ialah rencana hebat ini [Memahami Rangkaian LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) oleh Christopher Olah.

## RNN Dwiarah dan Berbilang Lapisan

Kita telah membincangkan rangkaian berulang yang beroperasi dalam satu arah, dari awal jujukan hingga ke penghujungnya. Ini kelihatan semula jadi kerana menyerupai cara kita membaca dan mendengar pertuturan. Walau bagaimanapun, memandangkan dalam banyak situasi praktikal kita mempunyai capaian rawak kepada jujukan input, pengiraan berulang dalam kedua-dua arah mungkin lebih sesuai. Rangkaian sedemikian dipanggil **dwiarah** RNN. Apabila berurusan dengan rangkaian dwiarah, kita memerlukan dua vektor keadaan tersembunyi, satu bagi setiap arah.

Rangkaian berulang, sama ada sehala atau dwiarah, menangkap corak tertentu dalam jujukan dan boleh menyimpannya dalam vektor keadaan atau menghantarnya ke output. Seperti rangkaian konvolusi, kita boleh membina satu lagi lapisan berulang di atas lapisan pertama untuk menangkap corak peringkat lebih tinggi dan membinanya daripada corak peringkat rendah yang diekstrak oleh lapisan pertama. Ini membawa kita kepada konsep **RNN berbilang lapisan** yang terdiri daripada dua atau lebih rangkaian berulang, dengan output lapisan sebelumnya dihantar sebagai input kepada lapisan seterusnya.

![Imej yang menunjukkan RNN memori jangka pendek panjang berbilang lapisan](../../../../../translated_images/ms/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Gambar daripada [hantaran yang hebat ini](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) oleh Fernando López*

## ✍️ Latihan: Pembenaman

Teruskan pembelajaran anda dalam buku nota berikut:

* [RNN dengan PyTorch](RNNPyTorch.ipynb)
* [RNN dengan TensorFlow](RNNTF.ipynb)

## Kesimpulan

Dalam unit ini, kita telah melihat bahawa RNN boleh digunakan untuk pengelasan jujukan, tetapi sebenarnya RNN boleh menangani banyak lagi tugasan seperti penjanaan teks, terjemahan mesin dan sebagainya. Kita akan meneliti tugasan tersebut dalam unit seterusnya.

## 🚀 Cabaran

Baca beberapa bahan tentang LSTM dan teliti aplikasinya:

- [Memori Jangka Pendek Panjang Grid](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Tunjuk, Beri Perhatian dan Ceritakan: Kapsyen Imej Neural
Penjanaan dengan Perhatian Visual](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Ulasan & Pembelajaran Kendiri

- [Memahami Rangkaian LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) oleh Christopher Olah.

## [Tugasan: Buku Nota](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->