# Jaringan Saraf Berulang

## [Kuis prakuliah](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Pada bagian sebelumnya, kita menggunakan representasi semantik teks yang kaya dan pengklasifikasi linear sederhana di atas embedding. Arsitektur ini menangkap makna agregat kata-kata dalam kalimat, tetapi tidak memperhitungkan **urutan** kata, karena operasi agregasi di atas embedding menghilangkan informasi ini dari teks asli. Karena model-model ini tidak mampu memodelkan urutan kata, model tersebut tidak dapat menyelesaikan tugas yang lebih kompleks atau ambigu seperti pembuatan teks atau tanya jawab.

Untuk menangkap makna urutan teks, kita perlu menggunakan arsitektur jaringan saraf lain, yang disebut **jaringan saraf berulang**, atau RNN. Dalam RNN, kita memasukkan kalimat ke dalam jaringan satu simbol setiap kali, dan jaringan menghasilkan suatu **status**, yang kemudian kita masukkan lagi ke jaringan bersama simbol berikutnya.

![RNN](../../../../../translated_images/id/rnn.27f5c29c53d727b5.webp)

> Gambar oleh penulis

Dengan urutan token masukan X<sub>0</sub>,...,X<sub>n</sub>, RNN membuat urutan blok jaringan saraf, dan melatih urutan ini secara menyeluruh menggunakan propagasi balik. Setiap blok jaringan menerima pasangan (X<sub>i</sub>,S<sub>i</sub>) sebagai masukan, dan menghasilkan S<sub>i+1</sub> sebagai hasilnya. Status akhir S<sub>n</sub> atau (keluaran Y<sub>n</sub>) masuk ke pengklasifikasi linear untuk menghasilkan hasil. Semua blok jaringan menggunakan bobot yang sama, dan dilatih secara menyeluruh dengan satu lintasan propagasi balik.

Karena vektor status S<sub>0</sub>,...,S<sub>n</sub> diteruskan melalui jaringan, jaringan dapat mempelajari ketergantungan berurutan antar kata. Misalnya, ketika kata *tidak* muncul di suatu bagian dalam urutan, jaringan dapat belajar menegasikan elemen tertentu dalam vektor status, sehingga menghasilkan negasi.

> ✅ Karena bobot semua blok RNN pada gambar di atas digunakan bersama, gambar yang sama dapat direpresentasikan sebagai satu (di sebelah kanan) dengan lingkar umpan balik berulang, yang meneruskan status keluaran jaringan kembali ke masukan.

## Anatomi Sel RNN

Mari kita lihat susunan sel RNN sederhana. Sel ini menerima status sebelumnya S<sub>i-1</sub> dan simbol saat ini X<sub>i</sub> sebagai masukan, dan harus menghasilkan status keluaran S<sub>i</sub> (dan, terkadang, kita juga tertarik pada keluaran lain Y<sub>i</sub>, seperti pada jaringan generatif).

Sel RNN sederhana memiliki dua matriks bobot di dalamnya: satu mentransformasikan simbol masukan (sebut saja W), dan satu lagi mentransformasikan status masukan (H). Dalam kasus ini, keluaran jaringan dihitung sebagai &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), dengan &sigma; adalah fungsi aktivasi dan b adalah bias tambahan.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/id/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Gambar oleh penulis

Dalam banyak kasus, token masukan dilewatkan melalui lapisan embedding sebelum masuk ke RNN untuk mengurangi dimensi. Dalam kasus ini, jika dimensi vektor masukan adalah *emb_size*, dan vektor status adalah *hid_size* - ukuran W adalah *emb_size*&times;*hid_size*, dan ukuran H adalah *hid_size*&times;*hid_size*.

## Memori Jangka Pendek Panjang (LSTM)

Salah satu masalah utama RNN klasik adalah apa yang disebut **gradien menghilang** . Karena RNN dilatih secara menyeluruh dalam satu lintasan propagasi balik, RNN sulit mempropagasikan galat ke lapisan pertama jaringan, sehingga jaringan tidak dapat mempelajari hubungan antara token yang berjauhan. Salah satu cara untuk menghindari masalah ini adalah dengan memperkenalkan **pengelolaan status secara eksplisit** dengan menggunakan apa yang disebut **gerbang**. Ada dua arsitektur terkenal untuk jenis ini: **Memori Jangka Pendek Panjang** (LSTM) dan **Unit Relai Berpagar** (GRU).

![Gambar yang menunjukkan contoh sel memori jangka pendek panjang](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Sumber gambar belum ditentukan

Jaringan LSTM disusun dengan cara yang mirip dengan RNN, tetapi ada dua status yang diteruskan dari satu lapisan ke lapisan berikutnya: status aktual C, dan vektor tersembunyi H. Di setiap unit, vektor tersembunyi H<sub>i</sub> digabungkan dengan masukan X<sub>i</sub>, dan keduanya mengendalikan apa yang terjadi pada status C melalui **gerbang**. Setiap gerbang adalah jaringan saraf dengan aktivasi sigmoid (keluaran dalam rentang [0,1]), yang dapat dianggap sebagai mask bitwise ketika dikalikan dengan vektor status. Gerbang-gerbang berikut ada (dari kiri ke kanan pada gambar di atas):

* Gerbang **pelupaan** menerima vektor tersembunyi dan menentukan komponen mana dari vektor C yang perlu kita lupakan, dan mana yang diteruskan.
* Gerbang **masukan** mengambil sejumlah informasi dari vektor masukan dan vektor tersembunyi lalu memasukkannya ke dalam status.
* Gerbang **keluaran** mentransformasikan status melalui lapisan linear dengan aktivasi *tanh* , lalu memilih beberapa komponennya menggunakan vektor tersembunyi H<sub>i</sub> untuk menghasilkan status baru C<sub>i+1</sub>.

Komponen status C dapat dianggap sebagai sejumlah penanda yang dapat diaktifkan dan dinonaktifkan. Misalnya, ketika menemukan nama *Alice* dalam urutan tersebut, kita mungkin ingin menganggap bahwa nama itu merujuk pada tokoh perempuan, lalu mengaktifkan penanda dalam status bahwa ada nomina feminin dalam kalimat. Ketika selanjutnya menemukan frasa *dan Tom*, kita akan mengaktifkan penanda bahwa terdapat nomina jamak. Dengan demikian, dengan memanipulasi status, kita seharusnya dapat melacak sifat gramatikal bagian-bagian kalimat.

> ✅ Sumber yang sangat bagus untuk memahami bagian internal LSTM adalah artikel hebat ini [Memahami Jaringan LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) oleh Christopher Olah.

## RNN Dua Arah dan Multilapis

Kita telah membahas jaringan berulang yang beroperasi dalam satu arah, dari awal urutan hingga akhir. Hal ini tampak alami karena menyerupai cara kita membaca dan mendengarkan ujaran. Namun, karena dalam banyak kasus praktis kita memiliki akses acak ke urutan masukan, menjalankan komputasi berulang dalam kedua arah mungkin masuk akal. Jaringan seperti ini disebut **dua arah** RNN. Saat menangani jaringan dua arah, kita memerlukan dua vektor status tersembunyi, masing-masing untuk satu arah.

Jaringan berulang, baik satu arah maupun dua arah, menangkap pola tertentu dalam suatu urutan, dan dapat menyimpannya ke dalam vektor status atau meneruskannya ke keluaran. Seperti pada jaringan konvolusional, kita dapat membangun lapisan berulang lain di atas lapisan pertama untuk menangkap pola tingkat lebih tinggi dan menyusunnya berdasarkan pola tingkat rendah yang diekstrak lapisan pertama. Ini membawa kita pada gagasan tentang **RNN multilapis** yang terdiri dari dua atau lebih jaringan berulang, dengan keluaran lapisan sebelumnya diteruskan ke lapisan berikutnya sebagai masukan.

![Gambar yang menunjukkan RNN memori jangka pendek-panjang multilapis](../../../../../translated_images/id/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Gambar dari [unggahan yang luar biasa ini](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) oleh Fernando López*

## ✍️ Latihan: Embedding

Lanjutkan pembelajaran Anda di notebook berikut:

* [RNN dengan PyTorch](RNNPyTorch.ipynb)
* [RNN dengan TensorFlow](RNNTF.ipynb)

## Kesimpulan

Dalam unit ini, kita telah melihat bahwa RNN dapat digunakan untuk klasifikasi urutan, tetapi sebenarnya RNN dapat menangani lebih banyak tugas, seperti pembuatan teks, penerjemahan mesin, dan lainnya. Kita akan membahas tugas-tugas tersebut di unit berikutnya.

## 🚀 Tantangan

Bacalah beberapa literatur tentang LSTM dan pertimbangkan penerapannya:

- [Grid Long Short-Term Memory](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Show, Attend and Tell: Neural Image Caption
Generation with Visual Attention](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Kuis pascakuliahan](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Tinjauan & Belajar Mandiri

- [Memahami Jaringan LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) oleh Christopher Olah.

## [Tugas: Notebook](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->