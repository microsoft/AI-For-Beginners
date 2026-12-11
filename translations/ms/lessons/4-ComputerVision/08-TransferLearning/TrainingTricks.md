# Petua Latihan Pembelajaran Mendalam

Apabila rangkaian neural menjadi lebih dalam, proses latihannya menjadi semakin mencabar. Satu masalah utama yang dipanggil [kecerunan lenyap](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) atau [kecerunan meletup](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Catatan ini](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) memberikan pengenalan yang baik tentang masalah tersebut.

Untuk menjadikan latihan rangkaian mendalam lebih cekap, terdapat beberapa teknik yang boleh digunakan.

## Mengekalkan nilai dalam julat yang munasabah

Untuk menjadikan pengiraan berangka lebih stabil, kita mahu memastikan bahawa semua nilai dalam rangkaian neural kita berada dalam skala yang munasabah, biasanya [-1..1] atau [0..1]. Ini bukan syarat yang sangat ketat, tetapi sifat pengiraan titik apung adalah sedemikian rupa sehingga nilai dengan magnitud yang berbeza tidak dapat dikendalikan bersama dengan tepat. Contohnya, jika kita menambah 10<sup>-10</sup> dan 10<sup>10</sup>, kemungkinan besar kita akan mendapat 10<sup>10</sup>, kerana nilai yang lebih kecil akan "ditukarkan" kepada tertib magnitud yang sama dengan nilai yang lebih besar, lalu mantisa akan hilang.

Kebanyakan fungsi pengaktifan mempunyai ketaklinearan sekitar [-1..1], maka wajar untuk menskalakan semua data input kepada julat [-1..1] atau [0..1] .

## Pemulaan Berat Awal

Sebaik-baiknya, kita mahu nilai berada dalam julat yang sama selepas melalui lapisan rangkaian. Oleh itu, penting untuk memulakan berat dengan cara yang mengekalkan taburan nilai.

Taburan normal **N(0,1)** bukanlah idea yang baik, kerana jika kita mempunyai *n* input, sisihan piawai output ialah *&radic;n*, dan nilai berkemungkinan terkeluar daripada julat [0..1] .

Pemulaan berikut sering digunakan:

 * Taburan seragam -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** menjamin bahawa bagi input dengan min sifar dan sisihan piawai 1, min yang sama/dan sisihan piawai akan kekal
 * **N(0,&radic;2/(n_in+n_out))** -- yang dipanggil **pemulaan Xavier** (`glorot`), ia membantu mengekalkan isyarat dalam julat semasa perambatan ke hadapan dan ke belakang

## Normalisasi Batch

Walaupun pemulaan berat yang betul digunakan, berat boleh menjadi terlalu besar atau terlalu kecil semasa latihan, lalu menyebabkan isyarat terkeluar daripada julat yang sesuai. Kita boleh mengembalikan isyarat kepada julat yang sesuai dengan menggunakan salah satu teknik **normalisasi** . Terdapat beberapa teknik (Normalisasi Berat, Normalisasi Lapisan), tetapi yang paling kerap digunakan ialah Normalisasi Batch.

Idea di sebalik **normalisasi batch** adalah dengan mengambil kira semua nilai merentas kelompok mini dan melakukan normalisasi (iaitu menolak min dan membahagikannya dengan sisihan piawai) berdasarkan nilai tersebut. Ia dilaksanakan sebagai lapisan rangkaian yang melakukan normalisasi ini selepas berat digunakan, tetapi sebelum fungsi pengaktifan. Hasilnya, kita berkemungkinan memperoleh ketepatan akhir yang lebih tinggi dan latihan yang lebih pantas.

Berikut ialah [kertas asal](https://arxiv.org/pdf/1502.03167.pdf) tentang normalisasi batch, [penerangan di Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)dan [catatan blog pengenalan yang baik](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (serta satu lagi [dalam bahasa Rusia](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** ialah teknik menarik yang menggugurkan peratusan neuron rawak tertentu semasa latihan. Teknik ini juga dilaksanakan sebagai lapisan dengan satu parameter (peratusan neuron yang hendak digugurkan, biasanya 10%-50%), dan semasa latihan, unsur rawak dalam vektor input ditetapkan kepada sifar sebelum vektor itu dihantar ke lapisan seterusnya.

Walaupun idea ini mungkin kedengaran pelik, anda boleh melihat kesan dropout terhadap latihan pengelas digit MNIST dalam [`Dropout.ipynb`](Dropout.ipynb) buku nota. Ia mempercepat latihan dan membolehkan kita mencapai ketepatan yang lebih tinggi dengan kurang epok latihan.

Kesan ini boleh dijelaskan melalui beberapa cara:

 * Ia boleh dianggap sebagai faktor kejutan rawak kepada model, yang mengeluarkan pengoptimuman daripada minimum setempat
 * Ia boleh dianggap sebagai *pemurataan model tersirat*, kerana semasa dropout, kita boleh mengatakan bahawa kita sedang melatih model yang sedikit berbeza

> *Sesetengah orang mengatakan bahawa apabila seseorang yang mabuk cuba mempelajari sesuatu, dia akan mengingatinya dengan lebih baik pada keesokan paginya berbanding orang yang sedar, kerana otak dengan beberapa neuron yang tidak berfungsi cuba menyesuaikan diri dengan lebih baik untuk memahami maksudnya. Kami tidak pernah menguji sendiri sama ada perkara ini benar atau tidak*

## Mencegah pemadanan berlebihan

Salah satu aspek pembelajaran mendalam yang sangat penting ialah keupayaan untuk mencegah [pemadanan berlebihan](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Walaupun penggunaan model rangkaian neural yang sangat berkuasa mungkin menggoda, kita harus sentiasa mengimbangkan bilangan parameter model dengan bilangan sampel latihan.

> Pastikan anda memahami konsep [pemadanan berlebihan](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) yang telah kita perkenalkan sebelum ini!

Terdapat beberapa cara untuk mencegah pemadanan berlebihan:

 * Pemberhentian awal -- pantau ralat pada set pengesahan secara berterusan dan hentikan latihan apabila ralat pengesahan mula meningkat.
 * Susutan Berat Eksplisit / Pengregularan -- menambah penalti tambahan pada fungsi kehilangan bagi nilai mutlak berat yang tinggi, yang menghalang model daripada menghasilkan keputusan yang sangat tidak stabil
 * Pemurataan Model -- melatih beberapa model kemudian memuratakan hasilnya. Ini membantu meminimumkan varians.
 * Dropout (Pemurataan Model Tersirat)

## Pengoptimum / Algoritma Latihan

Satu lagi aspek penting dalam latihan ialah memilih algoritma latihan yang baik. Walaupun kaedah klasik **penurunan kecerunan** merupakan pilihan yang munasabah, kadangkala kaedah ini terlalu perlahan atau mengakibatkan masalah lain.

Dalam pembelajaran mendalam, kita menggunakan **Penurunan Kecerunan Stokastik** (SGD), iaitu penurunan kecerunan yang digunakan pada kelompok mini yang dipilih secara rawak daripada set latihan. Berat dilaraskan menggunakan formula ini:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Dalam **SGD momentum**, kita mengekalkan sebahagian daripada kecerunan langkah sebelumnya. Ini serupa dengan keadaan apabila kita bergerak ke suatu tempat dengan inersia, kemudian ditumbuk ke arah yang berbeza; trajektori kita tidak berubah serta-merta, tetapi masih mengekalkan sebahagian daripada gerakan asal. Di sini kita memperkenalkan satu lagi vektor v untuk mewakili *kelajuan*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Di sini parameter &gamma; menunjukkan sejauh mana kita mengambil kira inersia: &gamma;=0 sepadan dengan SGD klasik; &gamma;=1 ialah persamaan gerakan tulen.

### Adam, Adagrad dan sebagainya

Memandangkan dalam setiap lapisan kita mendarabkan isyarat dengan suatu matriks W<sub>i</sub>, bergantung pada ||W<sub>i</sub>||, kecerunan boleh sama ada berkurang sehingga hampir 0 atau meningkat tanpa had. Inilah asas masalah Kecerunan Meletup/dan Kecerunan Lenyap.

Salah satu penyelesaian kepada masalah ini ialah menggunakan arah kecerunan sahaja dalam persamaan dan mengabaikan nilai mutlaknya, iaitu

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), dengan ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Algoritma ini dipanggil **Adagrad**. Algoritma lain yang menggunakan idea yang sama ialah: **RMSProp**, **Adam**

> **Adam** dianggap sebagai algoritma yang sangat cekap untuk banyak aplikasi, jadi jika anda tidak pasti yang mana hendak digunakan, gunakan Adam.

### Pemotongan kecerunan

Pemotongan kecerunan ialah pengembangan idea di atas. Apabila ||&nabla;&lagran;|| &le; &theta;, kita menggunakan kecerunan asal dalam pengoptimuman berat, dan apabila ||&nabla;&lagran;|| > &theta; - kita membahagikan kecerunan dengan normanya. Di sini &theta; ialah parameter; dalam kebanyakan kes kita boleh memilih &theta;=1 atau &theta;=10.

### Penyusutan kadar pembelajaran

Kejayaan latihan selalunya bergantung pada parameter kadar pembelajaran &eta;. Wajar untuk mengandaikan bahawa nilai &eta; yang lebih besar menghasilkan latihan yang lebih pantas, sesuatu yang biasanya kita inginkan pada awal latihan, manakala nilai &eta; yang lebih kecil membolehkan kita memperhalus rangkaian. Oleh itu, dalam kebanyakan kes, kita mahu mengurangkan &eta; sepanjang proses latihan.

Ini boleh dilakukan dengan mendarabkan &eta; dengan suatu nombor (contohnya 0.98) selepas setiap epok latihan, atau dengan menggunakan **jadual kadar pembelajaran**.

## Seni Bina Rangkaian yang Berbeza

Memilih seni bina rangkaian yang sesuai untuk masalah anda mungkin sukar. Biasanya, kita akan memilih seni bina yang telah terbukti berkesan untuk tugas khusus kita (atau tugas yang serupa). Berikut ialah [gambaran keseluruhan yang baik](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) tentang seni bina rangkaian neural untuk penglihatan komputer.

> Penting untuk memilih seni bina yang cukup berkuasa bagi bilangan sampel latihan yang kita miliki. Memilih model yang terlalu berkuasa boleh mengakibatkan [pemadanan berlebihan](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Satu lagi cara yang baik ialah menggunakan seni bina yang akan melaraskan dirinya secara automatik kepada kerumitan yang diperlukan. Pada tahap tertentu, seni bina **ResNet** dan seni bina **Inception** boleh melaraskan dirinya sendiri. [Maklumat lanjut tentang seni bina penglihatan komputer](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->