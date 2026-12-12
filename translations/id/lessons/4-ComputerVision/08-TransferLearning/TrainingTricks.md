# Trik Pelatihan Deep Learning

Seiring jaringan saraf semakin dalam, proses pelatihannya menjadi semakin menantang. Salah satu masalah utama disebut [gradien yang menghilang](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) atau [gradien yang meledak](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Tulisan ini](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) memberikan pengantar yang baik tentang masalah-masalah tersebut.

Untuk membuat pelatihan jaringan dalam lebih efisien, ada beberapa teknik yang dapat digunakan.

## Menjaga nilai dalam rentang yang wajar

Untuk membuat perhitungan numerik lebih stabil, kita ingin memastikan bahwa semua nilai di dalam jaringan saraf kita berada dalam skala yang wajar, biasanya [-1..1] atau [0..1]. Ini bukan persyaratan yang sangat ketat, tetapi sifat perhitungan titik mengambang membuat nilai dengan magnitudo berbeda tidak dapat diolah secara akurat secara bersamaan. Misalnya, jika kita menjumlahkan 10<sup>-10</sup> dan 10<sup>10</sup>, kemungkinan hasilnya adalah 10<sup>10</sup>, karena nilai yang lebih kecil akan "diubah" ke orde yang sama dengan nilai yang lebih besar, sehingga mantisanya akan hilang.

Sebagian besar fungsi aktivasi memiliki bagian nonlinear di sekitar [-1..1], sehingga masuk akal untuk menskalakan semua data masukan ke [-1..1] atau [0..1] .

## Inisialisasi Bobot Awal

Idealnya, kita ingin nilai-nilai berada dalam rentang yang sama setelah melewati lapisan-lapisan jaringan. Karena itu, penting untuk menginisialisasi bobot sedemikian rupa agar distribusi nilai tetap terjaga.

Distribusi normal **N(0,1)** bukan pilihan yang baik, karena jika kita memiliki *n* masukan, simpangan baku keluaran akan menjadi *&radic;n*, dan nilai-nilai kemungkinan akan keluar dari rentang [0..1] .

Inisialisasi berikut sering digunakan:

 * Distribusi seragam -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** menjamin bahwa untuk masukan dengan rata-rata nol dan simpangan baku 1, rata-rata yang sama serta/simpangan baku akan tetap
 * **N(0,&radic;2/(n_in+n_out))** -- yang disebut **inisialisasi Xavier** (`glorot`), yang membantu menjaga sinyal tetap dalam rentang selama propagasi maju maupun mundur

## Normalisasi Batch

Bahkan dengan inisialisasi bobot yang tepat, bobot dapat menjadi sangat besar atau kecil selama pelatihan, sehingga sinyal keluar dari rentang yang semestinya. Kita dapat mengembalikan sinyal ke rentang tersebut dengan menggunakan salah satu teknik **normalisasi** . Meskipun ada beberapa teknik (Normalisasi Bobot, Normalisasi Lapisan), yang paling sering digunakan adalah Normalisasi Batch.

Gagasan **normalisasi batch** adalah memperhitungkan semua nilai di seluruh minibatch dan melakukan normalisasi (yaitu mengurangi rata-rata dan membaginya dengan simpangan baku) berdasarkan nilai-nilai tersebut. Teknik ini diterapkan sebagai lapisan jaringan yang melakukan normalisasi setelah bobot diterapkan, tetapi sebelum fungsi aktivasi. Hasilnya, kita kemungkinan akan mendapatkan akurasi akhir yang lebih tinggi dan pelatihan yang lebih cepat.

Berikut [makalah asli](https://arxiv.org/pdf/1502.03167.pdf) tentang normalisasi batch, [penjelasan di Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization), dan [tulisan blog pengantar yang bagus](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (serta tulisan [dalam bahasa Rusia](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** adalah teknik menarik yang menghilangkan persentase tertentu dari neuron secara acak selama pelatihan. Teknik ini juga diterapkan sebagai lapisan dengan satu parameter (persentase neuron yang akan dihilangkan, biasanya 10%-50%), dan selama pelatihan, teknik ini membuat elemen-elemen masukan vektor yang dipilih secara acak menjadi nol sebelum meneruskannya ke lapisan berikutnya.

Meskipun mungkin terdengar seperti gagasan yang aneh, Anda dapat melihat efek dropout pada pelatihan pengklasifikasi digit MNIST di [`Dropout.ipynb`](Dropout.ipynb) notebook. Teknik ini mempercepat pelatihan dan memungkinkan kita mencapai akurasi yang lebih tinggi dengan jumlah epoch pelatihan yang lebih sedikit.

Efek ini dapat dijelaskan dengan beberapa cara:

 * Teknik ini dapat dianggap sebagai faktor pengguncang acak bagi model, yang membantu optimisasi keluar dari minimum lokal
 * Teknik ini dapat dianggap sebagai *perataan model implisit*, karena kita dapat mengatakan bahwa selama dropout, kita melatih model yang sedikit berbeda

> *Ada yang mengatakan bahwa ketika seseorang yang mabuk mencoba mempelajari sesuatu, ia akan mengingatnya lebih baik keesokan paginya dibandingkan orang yang tidak mabuk, karena otak dengan beberapa neuron yang tidak berfungsi berusaha beradaptasi lebih baik untuk memahami maknanya. Kami belum pernah menguji sendiri apakah hal ini benar atau tidak*

## Mencegah overfitting

Salah satu aspek yang sangat penting dalam deep learning adalah kemampuan untuk mencegah [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Meskipun kita mungkin tergoda untuk menggunakan model jaringan saraf yang sangat kuat, kita harus selalu menyeimbangkan jumlah parameter model dengan jumlah sampel pelatihan.

> Pastikan Anda memahami konsep [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) yang telah kita bahas sebelumnya!

Ada beberapa cara untuk mencegah overfitting:

 * Penghentian dini -- pantau terus galat pada set validasi dan hentikan pelatihan ketika galat validasi mulai meningkat.
 * Peluruhan Bobot Eksplisit / Regularisasi -- menambahkan penalti ekstra pada fungsi loss untuk nilai absolut bobot yang besar, sehingga model tidak menghasilkan keluaran yang sangat tidak stabil
 * Perataan Model -- melatih beberapa model lalu merata-ratakan hasilnya. Ini membantu meminimalkan varians.
 * Dropout (Perataan Model Implisit)

## Pengoptimal / Algoritma Pelatihan

Aspek penting lainnya dalam pelatihan adalah memilih algoritma pelatihan yang baik. Meskipun **penurunan gradien** merupakan pilihan yang wajar, terkadang metode ini terlalu lambat atau menimbulkan masalah lain.

Dalam deep learning, kita menggunakan **Stochastic Gradient Descent** (SGD), yaitu penurunan gradien yang diterapkan pada minibatch yang dipilih secara acak dari set pelatihan. Bobot disesuaikan menggunakan rumus berikut:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Dalam **SGD momentum**, kita mempertahankan sebagian gradien dari langkah-langkah sebelumnya. Ini mirip dengan bergerak ke suatu tempat karena inersia, lalu menerima pukulan dari arah berbeda: lintasan kita tidak langsung berubah, tetapi tetap mempertahankan sebagian gerakan awal. Di sini kita memperkenalkan vektor lain, v, untuk merepresentasikan *kecepatan*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Di sini parameter &gamma; menunjukkan sejauh mana kita memperhitungkan inersia: &gamma;=0 sesuai dengan SGD klasik; &gamma;=1 adalah persamaan gerak murni.

### Adam, Adagrad, dll.

Karena di setiap lapisan kita mengalikan sinyal dengan suatu matriks W<sub>i</sub>, bergantung pada ||W<sub>i</sub>||, gradien dapat menyusut hingga mendekati 0 atau meningkat tanpa batas. Inilah inti dari masalah Gradien yang Meledak dan/Menghilang.

Salah satu solusi untuk masalah ini adalah hanya menggunakan arah gradien dalam persamaan dan mengabaikan nilai absolutnya, yaitu

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), dengan ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Algoritma ini disebut **Adagrad**. Algoritma lain yang menggunakan gagasan serupa: **RMSProp**, **Adam**

> **Adam** dianggap sebagai algoritma yang sangat efisien untuk banyak penerapan. Jadi, jika Anda tidak yakin harus menggunakan yang mana, gunakan Adam.

### Pemotongan gradien

Pemotongan gradien merupakan pengembangan dari gagasan di atas. Ketika ||&nabla;&lagran;|| &le; &theta;, kita menggunakan gradien asli dalam optimisasi bobot, dan ketika ||&nabla;&lagran;|| > &theta; , kita membagi gradien dengan normanya. Di sini &theta; adalah parameter; dalam kebanyakan kasus, kita dapat menggunakan &theta;=1 atau &theta;=10.

### Penurunan laju pembelajaran

Keberhasilan pelatihan sering kali bergantung pada parameter laju pembelajaran &eta;. Masuk akal untuk menganggap bahwa nilai &eta; yang lebih besar menghasilkan pelatihan yang lebih cepat, sesuatu yang biasanya kita inginkan pada awal pelatihan, sedangkan nilai &eta; yang lebih kecil memungkinkan kita menyempurnakan jaringan. Karena itu, dalam kebanyakan kasus, kita ingin mengurangi &eta; selama proses pelatihan.

Hal ini dapat dilakukan dengan mengalikan &eta; dengan suatu angka (misalnya 0.98) setelah setiap epoch pelatihan, atau dengan menggunakan **jadwal laju pembelajaran**.

## Arsitektur Jaringan yang Berbeda

Memilih arsitektur jaringan yang tepat untuk masalah Anda bisa jadi sulit. Biasanya, kita akan memilih arsitektur yang telah terbukti berhasil untuk tugas spesifik kita (atau tugas serupa). Berikut [ikhtisar yang bagus](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) tentang arsitektur jaringan saraf untuk visi komputer.

> Penting untuk memilih arsitektur yang cukup kuat untuk jumlah sampel pelatihan yang kita miliki. Memilih model yang terlalu kuat dapat menyebabkan [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Cara lain yang baik adalah menggunakan arsitektur yang dapat menyesuaikan diri secara otomatis dengan kompleksitas yang diperlukan. Sampai batas tertentu, **ResNet** dan arsitektur **Inception** dapat menyesuaikan diri. [Informasi lebih lanjut tentang arsitektur visi komputer](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->