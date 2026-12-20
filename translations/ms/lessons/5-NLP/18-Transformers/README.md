# Mekanisme Perhatian dan Transformer

## [Kuiz prakuliah](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Salah satu masalah paling penting dalam domain NLP ialah **terjemahan mesin**, tugas penting yang mendasari alat seperti Google Translate. Dalam bahagian ini, kita akan menumpukan pada terjemahan mesin, atau, secara lebih umum, pada mana-mana *jujukan-ke-jujukan* tugas (yang juga dipanggil **transduksi ayat**).

Dengan RNN, jujukan-ke-jujukan dilaksanakan menggunakan dua rangkaian rekuren, dengan satu rangkaian, iaitu **pengekod**, memampatkan jujukan input menjadi keadaan tersembunyi, manakala rangkaian yang lain, iaitu **penyahkod**, mengembangkan keadaan tersembunyi ini menjadi hasil terjemahan. Pendekatan ini mempunyai beberapa masalah:

* Keadaan akhir rangkaian pengekod sukar mengingati permulaan ayat, lalu menyebabkan kualiti model yang rendah untuk ayat yang panjang
* Semua perkataan dalam jujukan mempunyai kesan yang sama terhadap hasilnya. Namun, dalam realiti, perkataan tertentu dalam jujukan input selalunya lebih mempengaruhi output jujukan berbanding perkataan lain.

**Mekanisme perhatian** menyediakan cara untuk memberikan pemberat kepada kesan konteks setiap vektor input terhadap setiap ramalan output RNN. Mekanisme ini dilaksanakan dengan mewujudkan pintasan antara keadaan perantaraan RNN input dengan RNN output. Dengan cara ini, apabila menjana simbol output y<sub>t</sub>, kita akan mengambil kira semua keadaan tersembunyi input h<sub>i</sub>, dengan pekali pemberat yang berbeza &alpha;<sub>t,i</sub>.

![Imej yang menunjukkan model pengekod/penyahkod dengan lapisan perhatian aditif](../../../../../translated_images/ms/encoder-decoder-attention.7a726296894fb567.webp)

> Model pengekod-penyahkod dengan mekanisme perhatian aditif dalam [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), dipetik daripada [catatan blog ini](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Matriks perhatian {&alpha;<sub>i,j</sub>} mewakili tahap pengaruh perkataan input tertentu terhadap penjanaan perkataan tertentu dalam jujukan output. Berikut ialah contoh matriks sedemikian:

![Imej yang menunjukkan penjajaran sampel yang ditemui oleh RNNsearch-50, diambil daripada Bahdanau - arviz.org](../../../../../translated_images/ms/bahdanau-fig3.09ba2d37f202a6af.webp)

> Rajah daripada [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Rajah 3)

Mekanisme perhatian bertanggungjawab terhadap sebahagian besar pencapaian terkini atau hampir terkini dalam NLP. Namun, penambahan perhatian meningkatkan bilangan parameter model dengan ketara, lalu menyebabkan masalah penskalaan bagi RNN. Kekangan utama penskalaan RNN ialah sifat rekuren model ini menyukarkan latihan secara kelompok dan selari. Dalam RNN, setiap unsur dalam jujukan perlu diproses mengikut tertib jujukan, yang bermakna pemprosesannya tidak mudah dilakukan secara selari.

![Pengekod membaca aksara Cina manakala penyahkod menghasilkan frasa bahasa Inggeris "Knowledge is power".](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Rajah daripada [Blog Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Penggunaan mekanisme perhatian bersama kekangan ini membawa kepada penciptaan model Transformer yang kita kenali dan gunakan hari ini, daripada BERT (2018) hingga keluarga model bahasa besar GPT.

## Model Transformer

Salah satu idea utama di sebalik Transformer adalah untuk mengelakkan sifat berjujukan RNN dan membina model yang boleh diproses secara selari semasa latihan. Hal ini dicapai dengan melaksanakan dua idea:

* pengekodan kedudukan
* menggunakan mekanisme perhatian kendiri untuk menangkap corak dan bukannya RNN (atau CNN) (sebab itulah makalah yang memperkenalkan Transformer dinamakan *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Pengekodan Kedudukan/Pembenaman

Idea pengekodan kedudukan adalah seperti berikut. 
1. Apabila menggunakan RNN, kedudukan relatif token diwakili oleh bilangan langkah, jadi kedudukan itu tidak perlu diwakili secara eksplisit. 
2. Namun, apabila kita beralih kepada perhatian, kita perlu mengetahui kedudukan relatif token dalam sesuatu jujukan. 
3. Untuk mendapatkan pengekodan kedudukan, kita menambah jujukan token dengan jujukan kedudukan token dalam jujukan tersebut (iaitu, jujukan nombor 0, 1, 2, ...; rajah di bawah mula mengira daripada 1, yang memberikan kesan yang sama).
4. Kemudian, kita gabungkan kedudukan token dengan vektor pembenaman token. Untuk menukarkan kedudukan (integer) kepada vektor, kita boleh menggunakan pendekatan yang berbeza:

* Pembenaman boleh latih, serupa dengan pembenaman token. Inilah pendekatan yang kita gunakan di sini. Kita menggunakan lapisan pembenaman pada token dan kedudukannya, lalu menghasilkan vektor pembenaman dengan dimensi yang sama, kemudian menjumlahkannya.
* Fungsi pengekodan kedudukan tetap, seperti yang dicadangkan dalam makalah asal.

<img src="../../../../../translated_images/ms/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Imej oleh pengarang

Hasil yang diperoleh dengan pembenaman kedudukan membenamkan kedua-dua token asal dan kedudukannya dalam sesuatu jujukan.

### Perhatian Kendiri Berbilang Kepala

Seterusnya, kita perlu menangkap beberapa corak dalam jujukan kita. Untuk melakukan ini, Transformer menggunakan mekanisme **perhatian kendiri** yang pada asasnya ialah perhatian yang digunakan pada jujukan yang sama sebagai input dan output. Penggunaan perhatian kendiri membolehkan kita mengambil kira **konteks** dalam ayat dan melihat perkataan yang saling berkaitan. Contohnya, mekanisme ini membolehkan kita melihat perkataan yang dirujuk oleh koreferens, seperti *it*, dan turut mengambil kira konteks:

![Dalam "The animal didn't cross the street because it was too tired", perhatian daripada "it" paling kuat tertumpu pada "animal". Apabila "tired" ditukar kepada "wide", perhatian paling kuat tertumpu pada "street".](../../../../../translated_images/ms/CoreferenceResolution.861924d6d384a7d6.webp)

> Imej daripada [Blog Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Dalam Transformer, kita menggunakan **Perhatian Berbilang Kepala** untuk membolehkan rangkaian menangkap beberapa jenis kebergantungan yang berbeza, contohnya hubungan perkataan jangka panjang berbanding jangka pendek, koreferens berbanding perkara lain, dan sebagainya.

[Buku Nota TensorFlow](TransformersTF.ipynb) mengandungi butiran lanjut tentang pelaksanaan lapisan Transformer.

### Perhatian Pengekod-Penyahkod

Dalam Transformer, perhatian digunakan di dua tempat:

* Untuk menangkap corak dalam teks input menggunakan perhatian kendiri
* Untuk melaksanakan terjemahan jujukan — iaitu lapisan perhatian antara pengekod dengan penyahkod.

Perhatian pengekod-penyahkod sangat serupa dengan mekanisme perhatian yang digunakan dalam RNN, seperti yang diterangkan pada awal bahagian ini. Rajah animasi ini menerangkan peranan perhatian pengekod-penyahkod.

![GIF animasi yang menunjukkan cara penilaian dilakukan dalam model Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Memandangkan setiap kedudukan input dipetakan secara bebas kepada setiap kedudukan output, Transformer boleh memproses secara selari dengan lebih baik berbanding RNN, sekali gus membolehkan pembinaan model bahasa yang jauh lebih besar dan berkeupayaan tinggi. Setiap kepala perhatian boleh digunakan untuk mempelajari hubungan yang berbeza antara perkataan, yang meningkatkan prestasi tugasan Pemprosesan Bahasa Semula Jadi hiliran.

## BERT

**BERT** (Perwakilan Pengekod Dwihala daripada Transformer) ialah rangkaian Transformer berbilang lapisan yang sangat besar, dengan 12 lapisan untuk *BERT-base*, dan 24 untuk *BERT-large*. Model ini mula-mula dilatih terlebih dahulu menggunakan korpus data teks yang besar (Wikipedia + buku) dengan latihan tanpa penyeliaan (meramalkan perkataan yang disembunyikan dalam ayat). Semasa latihan prapelatihan, model menyerap pemahaman bahasa yang mendalam, yang kemudiannya boleh dimanfaatkan dengan set data lain melalui penalaan halus. Proses ini dipanggil **pembelajaran pemindahan**.

![BERT menerima ayat dengan satu perkataan yang disembunyikan dan meramalkan perkataan itu berdasarkan output pada kedudukan perkataan tersembunyi tersebut.](../../../../../translated_images/ms/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Imej [sumber](http://jalammar.github.io/illustrated-bert/)

## ✍️ Latihan: Transformer

Teruskan pembelajaran anda dalam buku nota berikut:

* [Transformer dalam PyTorch](TransformersPyTorch.ipynb)
* [Transformer dalam TensorFlow](TransformersTF.ipynb)

## Kesimpulan

Dalam pelajaran ini, anda telah mempelajari Transformer dan Mekanisme Perhatian, yang semuanya merupakan alat penting dalam peralatan NLP. Terdapat banyak variasi seni bina Transformer, termasuk BERT, DistilBERT, BigBird, GPT dan banyak lagi, yang boleh ditala halus. Pakej [HuggingFace](https://github.com/huggingface/) menyediakan repositori untuk melatih banyak seni bina ini dengan PyTorch. Transformers v5 tidak lagi menyokong TensorFlow, jadi [buku nota TensorFlow](TransformersTF.ipynb) melaksanakan blok Transformer dengan Keras dan tidak menggunakan model Hugging Face.

## 🚀 Cabaran

## [Kuiz pascakuliahan](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Ulasan & Pembelajaran Kendiri

* [Catatan blog](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), yang menerangkan makalah klasik [Attention is all you need](https://arxiv.org/abs/1706.03762) tentang Transformer.
* [Siri catatan blog](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) tentang Transformer, yang menerangkan seni binanya secara terperinci.

## [Tugasan](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->