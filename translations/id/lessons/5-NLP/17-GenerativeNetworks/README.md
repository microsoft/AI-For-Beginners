# Jaringan generatif

## [Kuis prapelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Jaringan Saraf Berulang (RNN) dan varian sel berpagar seperti Sel Memori Jangka Pendek Panjang (LSTM) dan Unit Berulang Berpagar (GRU) menyediakan mekanisme untuk pemodelan bahasa karena dapat mempelajari urutan kata dan memprediksi kata berikutnya dalam suatu rangkaian. Hal ini memungkinkan kita menggunakan RNN untuk **tugas generatif**, seperti pembuatan teks biasa, penerjemahan mesin, dan bahkan pembuatan takarir gambar.

> ✅ Pikirkan semua saat Anda memperoleh manfaat dari tugas generatif, seperti pelengkapan teks saat mengetik. Cari tahu tentang aplikasi favorit Anda untuk mengetahui apakah aplikasi tersebut memanfaatkan RNN.

Dalam arsitektur RNN yang kita bahas pada unit sebelumnya, setiap unit RNN menghasilkan status tersembunyi berikutnya sebagai keluaran. Namun, kita juga dapat menambahkan keluaran lain ke setiap unit berulang, yang memungkinkan kita menghasilkan sebuah **rangkaian** (yang panjangnya sama dengan rangkaian asli). Selain itu, kita dapat menggunakan unit RNN yang tidak menerima masukan di setiap langkah, tetapi hanya menggunakan vektor status awal, lalu menghasilkan rangkaian keluaran.

Hal ini memungkinkan berbagai arsitektur jaringan seperti yang ditunjukkan pada gambar di bawah:

![Gambar yang menunjukkan pola umum jaringan saraf berulang.](../../../../../translated_images/id/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Gambar dari tulisan blog [Efektivitas Jaringan Saraf Berulang yang Tak Masuk Akal](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) oleh [Andrej Karpaty](http://karpathy.github.io/)

* **Satu-ke-satu** adalah jaringan saraf tradisional dengan satu masukan dan satu keluaran
* **Satu-ke-banyak** adalah arsitektur generatif yang menerima satu nilai masukan dan menghasilkan rangkaian nilai keluaran. Misalnya, jika kita ingin melatih jaringan **pembuatan takarir gambar** yang menghasilkan deskripsi tekstual suatu gambar, kita dapat memasukkan gambar, meneruskannya melalui CNN untuk memperoleh status tersembunyinya, lalu menggunakan rangkaian berulang untuk menghasilkan takarir kata demi kata
* **Banyak-ke-satu** sesuai dengan arsitektur RNN yang kita jelaskan pada unit sebelumnya, seperti klasifikasi teks
* **Banyak-ke-banyak**, atau **sequence-to-sequence** sesuai dengan tugas seperti **penerjemahan mesin**, yang prosesnya dimulai dengan RNN pertama mengumpulkan semua informasi dari rangkaian masukan ke dalam status tersembunyi, lalu rangkaian RNN lain menguraikan status ini menjadi rangkaian keluaran.

Dalam unit ini, kita akan berfokus pada model generatif sederhana yang membantu kita menghasilkan teks. Agar sederhana, kita akan menggunakan tokenisasi tingkat karakter.

Kita akan melatih RNN ini untuk menghasilkan teks selangkah demi selangkah. Pada setiap langkah, kita akan mengambil rangkaian karakter sepanjang `nchars`, lalu meminta jaringan menghasilkan karakter keluaran berikutnya untuk setiap karakter masukan:

![Gambar yang menunjukkan contoh pembuatan kata 'HELLO' oleh RNN.](../../../../../translated_images/id/rnn-generate.56c54afb52f9781d.webp)

Saat menghasilkan teks (selama inferensi), kita memulai dengan suatu **prompt**, yang diteruskan melalui sel RNN untuk menghasilkan status antara, lalu proses pembuatan dimulai dari status ini. Kita menghasilkan satu karakter setiap kali, lalu meneruskan status dan karakter yang dihasilkan ke sel RNN lain untuk menghasilkan karakter berikutnya, hingga jumlah karakter yang dihasilkan mencukupi.

<img src="../../../../../translated_images/id/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Gambar oleh penulis

## ✍️ Latihan: Jaringan Generatif

Lanjutkan pembelajaran Anda melalui notebook berikut:

* [Jaringan Generatif dengan PyTorch](GenerativePyTorch.ipynb)
* [Jaringan Generatif dengan TensorFlow](GenerativeTF.ipynb)

## Pembuatan teks lunak dan temperatur

Keluaran setiap sel RNN berupa distribusi probabilitas karakter. Jika kita selalu memilih karakter dengan probabilitas tertinggi sebagai karakter berikutnya dalam teks yang dihasilkan, teks tersebut sering kali bisa "berulang" pada rangkaian karakter yang sama berulang kali, seperti dalam contoh ini:

```
today of the second the company and a second the company ...
```

Namun, jika kita melihat distribusi probabilitas karakter berikutnya, bisa jadi perbedaan antara beberapa probabilitas tertinggi tidaklah besar, misalnya satu karakter memiliki probabilitas 0,2, karakter lain 0,19, dan seterusnya. Contohnya, saat mencari karakter berikutnya dalam rangkaian '*play*', karakter berikutnya bisa saja berupa spasi atau **e** (seperti dalam kata *player*).

Ini membawa kita pada kesimpulan bahwa memilih karakter dengan probabilitas lebih tinggi tidak selalu "adil", karena memilih karakter dengan probabilitas tertinggi kedua mungkin tetap menghasilkan teks yang bermakna. Sebaiknya kita **mengambil sampel** karakter dari distribusi probabilitas yang diberikan oleh keluaran jaringan. Kita juga dapat menggunakan parameter **temperatur**, untuk meratakan distribusi probabilitas jika ingin menambahkan lebih banyak keacakan, atau membuatnya lebih curam jika ingin lebih memilih karakter dengan probabilitas tertinggi.

Pelajari penerapan pembuatan teks lunak ini di notebook yang ditautkan di atas.

## Kesimpulan

Meskipun pembuatan teks dapat bermanfaat dengan sendirinya, manfaat utamanya adalah kemampuan menghasilkan teks menggunakan RNN dari suatu vektor fitur awal. Contohnya, pembuatan teks digunakan sebagai bagian dari penerjemahan mesin (sequence-to-sequence; dalam hal ini, vektor status dari *encoder* digunakan untuk menghasilkan atau *menguraikan* pesan yang diterjemahkan), atau untuk menghasilkan deskripsi tekstual suatu gambar (yang vektor fiturnya berasal dari ekstraktor CNN).

## 🚀 Tantangan

Ikuti beberapa pelajaran tentang topik ini di Microsoft Learn

* Pembuatan Teks dengan [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Kuis pascapelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Tinjauan & Belajar Mandiri

Berikut beberapa artikel untuk memperluas pengetahuan Anda

* Berbagai pendekatan untuk pembuatan teks menggunakan Rantai Markov, LSTM, dan GPT-2: [tulisan blog](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Contoh pembuatan teks di [dokumentasi Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Tugas](lab/README.md)

Kita telah melihat cara menghasilkan teks karakter demi karakter. Di lab, Anda akan mempelajari pembuatan teks tingkat kata.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->