# Rangkaian Generatif

## [Kuiz prakuliah](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Rangkaian Neural Berulang (RNN) dan varian sel berpagar seperti Sel Memori Jangka Pendek Panjang (LSTM) dan Unit Berulang Berpagar (GRU) menyediakan mekanisme untuk pemodelan bahasa kerana rangkaian ini boleh mempelajari susunan perkataan dan memberikan ramalan bagi perkataan seterusnya dalam jujukan. Ini membolehkan kita menggunakan RNN untuk **tugas generatif**, seperti penjanaan teks biasa, terjemahan mesin malah penerangan imej.

> ✅ Fikirkan semua keadaan anda mendapat manfaat daripada tugas generatif seperti pelengkapan teks semasa menaip. Buat kajian tentang aplikasi kegemaran anda untuk mengetahui sama ada aplikasi itu menggunakan RNN.

Dalam seni bina RNN yang kita bincangkan dalam unit sebelumnya, setiap unit RNN menghasilkan keadaan tersembunyi seterusnya sebagai output. Walau bagaimanapun, kita juga boleh menambahkan satu lagi output kepada setiap unit berulang, yang membolehkan kita mengeluarkan satu **jujukan** (yang sama panjang dengan jujukan asal). Selain itu, kita boleh menggunakan unit RNN yang tidak menerima input pada setiap langkah, sebaliknya hanya mengambil vektor keadaan awal, kemudian menghasilkan jujukan output.

Ini membolehkan pelbagai seni bina neural seperti yang ditunjukkan dalam gambar di bawah:

![Imej yang menunjukkan corak rangkaian neural berulang yang lazim.](../../../../../translated_images/ms/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Imej daripada catatan blog [Keberkesanan Rangkaian Neural Berulang yang Luar Biasa](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) oleh [Andrej Karpaty](http://karpathy.github.io/)

* **Satu-ke-satu** ialah rangkaian neural tradisional dengan satu input dan satu output
* **Satu-ke-banyak** ialah seni bina generatif yang menerima satu nilai input dan menjana jujukan nilai output. Contohnya, jika kita mahu melatih rangkaian **penerangan imej** yang menghasilkan penerangan teks bagi sesuatu gambar, kita boleh menggunakan gambar sebagai input, memprosesnya melalui CNN untuk mendapatkan keadaan tersembunyinya, kemudian membiarkan rantaian berulang menjana kapsyen perkataan demi perkataan
* **Banyak-ke-satu** sepadan dengan seni bina RNN yang kita huraikan dalam unit sebelumnya, seperti pengelasan teks
* **Banyak-ke-banyak**, atau **jujukan-ke-jujukan** sepadan dengan tugas seperti **terjemahan mesin**, yang menggunakan RNN pertama untuk mengumpulkan semua maklumat daripada jujukan input ke dalam keadaan tersembunyi, manakala rantaian RNN lain membuka lipatan keadaan ini menjadi jujukan output.

Dalam unit ini, kita akan menumpukan perhatian pada model generatif ringkas yang membantu kita menjana teks. Untuk memudahkan penerangan, kita akan menggunakan tokenisasi pada aras aksara.

Kita akan melatih RNN ini untuk menjana teks langkah demi langkah. Pada setiap langkah, kita akan mengambil jujukan aksara sepanjang `nchars`, lalu meminta rangkaian menjana aksara output seterusnya bagi setiap aksara input:

![Imej yang menunjukkan contoh penjanaan RNN bagi perkataan 'HELLO'.](../../../../../translated_images/ms/rnn-generate.56c54afb52f9781d.webp)

Apabila menjana teks (semasa inferens), kita bermula dengan **prompt**, yang diproses melalui sel RNN untuk menjana keadaan perantaranya, kemudian penjanaan bermula daripada keadaan ini. Kita menjana satu aksara pada satu masa, lalu menghantar keadaan dan aksara yang dijana kepada sel RNN yang lain untuk menjana aksara seterusnya, sehingga bilangan aksara yang mencukupi dijana.

<img src="../../../../../translated_images/ms/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Imej oleh pengarang

## ✍️ Latihan: Rangkaian Generatif

Teruskan pembelajaran anda dalam buku nota berikut:

* [Rangkaian Generatif dengan PyTorch](GenerativePyTorch.ipynb)
* [Rangkaian Generatif dengan TensorFlow](GenerativeTF.ipynb)

## Penjanaan teks lembut dan suhu

Output setiap sel RNN ialah taburan kebarangkalian aksara. Jika kita sentiasa memilih aksara yang mempunyai kebarangkalian tertinggi sebagai aksara seterusnya dalam teks yang dijana, teks itu sering boleh menjadi "berulang-ulang" antara jujukan aksara yang sama, seperti dalam contoh ini:

```
today of the second the company and a second the company ...
```

Walau bagaimanapun, jika kita melihat taburan kebarangkalian bagi aksara seterusnya, perbezaan antara beberapa kebarangkalian tertinggi mungkin tidak besar, contohnya satu aksara mungkin mempunyai kebarangkalian 0.2, manakala satu lagi 0.19 dan sebagainya. Sebagai contoh, apabila mencari aksara seterusnya dalam jujukan '*play*', aksara seterusnya boleh jadi sama ada ruang, atau **e** (seperti dalam perkataan *player*).

Ini membawa kita kepada kesimpulan bahawa memilih aksara yang mempunyai kebarangkalian lebih tinggi tidak semestinya "adil", kerana pilihan kedua tertinggi mungkin masih menghasilkan teks yang bermakna. Lebih baik kita **membuat pensampelan** aksara daripada taburan kebarangkalian yang diberikan oleh output rangkaian. Kita juga boleh menggunakan parameter **suhu**, yang akan meratakan taburan kebarangkalian jika kita mahu menambahkan unsur rawak, atau menjadikannya lebih curam jika kita mahu lebih mengutamakan aksara yang mempunyai kebarangkalian tertinggi.

Terokai cara penjanaan teks lembut ini dilaksanakan dalam buku nota yang dipautkan di atas.

## Kesimpulan

Walaupun penjanaan teks berguna dengan sendirinya, manfaat utamanya ialah keupayaan menjana teks menggunakan RNN daripada vektor ciri awal. Contohnya, penjanaan teks digunakan sebagai sebahagian daripada terjemahan mesin (jujukan-ke-jujukan; dalam kes ini, vektor keadaan daripada *pengekod* digunakan untuk menjana atau *menyahkod* mesej yang diterjemahkan), atau untuk menjana penerangan teks bagi imej (yang menggunakan vektor ciri daripada pengekstrak CNN).

## 🚀 Cabaran

Ikuti beberapa pelajaran di Microsoft Learn tentang topik ini

* Penjanaan Teks dengan [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Kuiz pascakelas](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Ulasan & Pembelajaran Kendiri

Berikut ialah beberapa artikel untuk menambah pengetahuan anda

* Pelbagai pendekatan penjanaan teks menggunakan Rantaian Markov, LSTM dan GPT-2: [catatan blog](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Contoh penjanaan teks dalam [dokumentasi Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Tugasan](lab/README.md)

Kita telah melihat cara menjana teks aksara demi aksara. Dalam makmal, anda akan meneroka penjanaan teks pada aras perkataan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->