# Rangkaian Adversarial Generatif

Dalam bahagian sebelumnya, kita telah mempelajari tentang **model generatif**: model yang boleh menjana imej baharu yang serupa dengan imej dalam set data latihan. VAE ialah contoh model generatif yang baik.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Walau bagaimanapun, jika kita cuba menjana sesuatu yang benar-benar bermakna, seperti lukisan pada resolusi yang munasabah, menggunakan VAE, kita akan melihat bahawa latihan tidak menumpu dengan baik. Untuk kegunaan ini, kita harus mempelajari seni bina lain yang direka khusus untuk model generatif - **Rangkaian Adversarial Generatif**, atau GAN.

Idea utama GAN adalah menggunakan dua rangkaian neural yang dilatih secara bersaing antara satu sama lain:

<img src="../../../../../translated_images/ms/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Imej oleh [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Sedikit istilah:
> * **Penjana** ialah rangkaian yang menerima vektor rawak dan menghasilkan imej sebagai hasilnya
> * **Pembeza** ialah rangkaian yang menerima imej dan perlu menentukan sama ada imej itu imej sebenar (daripada set data latihan), atau imej itu dijana oleh penjana. Pada asasnya, ia ialah pengelas imej.

### Pembeza

Seni bina pembeza tidak berbeza daripada rangkaian pengelasan imej biasa. Dalam kes paling ringkas, ia boleh menjadi pengelas yang bersambung sepenuhnya, tetapi kemungkinan besar ia ialah [rangkaian konvolusi](../07-ConvNets/README.md).

> ✅ GAN yang berasaskan rangkaian konvolusi dipanggil [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Pembeza CNN terdiri daripada lapisan berikut: beberapa lapisan konvolusi+pengumpulan (dengan saiz ruang yang semakin kecil) dan satu atau lebih lapisan bersambung sepenuhnya untuk mendapatkan "vektor ciri", diikuti pengelas binari akhir.

> ✅ 'Pengumpulan' dalam konteks ini ialah teknik yang mengurangkan saiz imej. "Lapisan pengumpulan mengurangkan dimensi data dengan menggabungkan output gugusan neuron pada satu lapisan menjadi satu neuron pada lapisan seterusnya." - [sumber](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Penjana

Penjana agak lebih rumit. Anda boleh menganggapnya sebagai pembeza terbalik. Bermula dengan vektor pendam (sebagai ganti vektor ciri), ia mempunyai lapisan bersambung sepenuhnya untuk menukarkannya kepada saiz yang diperlukan/dan bentuk yang diperlukan, diikuti dekonvolusi+peningkatan skala. Ini serupa dengan bahagian *penyahkod* dalam [pengekod auto](../09-Autoencoders/README.md).

> ✅ Oleh sebab lapisan konvolusi dilaksanakan sebagai penapis linear yang bergerak merentasi imej, dekonvolusi pada asasnya serupa dengan konvolusi dan boleh dilaksanakan menggunakan logik lapisan yang sama.

<img src="../../../../../translated_images/ms/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Imej oleh [Dmitry Soshnikov](http://soshnikov.com)

### Melatih GAN

GAN dipanggil **adversarial** kerana terdapat persaingan berterusan antara penjana dengan pembeza. Dalam persaingan ini, kedua-dua penjana dan pembeza bertambah baik, lalu rangkaian belajar menghasilkan gambar yang semakin baik.

Latihan dilakukan dalam dua peringkat:

* **Melatih pembeza**. Tugas ini agak mudah: kita menjana sekumpulan imej menggunakan penjana, melabelkannya sebagai 0, yang menandakan imej palsu, dan mengambil sekumpulan imej daripada set data input (dengan label 1, imej sebenar). Kita mendapatkan suatu *rugi pembeza*, dan melakukan rambatan balik.
* **Melatih penjana**. Ini agak lebih rumit kerana kita tidak mengetahui output yang dijangka bagi penjana secara langsung. Kita mengambil keseluruhan rangkaian GAN yang terdiri daripada penjana diikuti pembeza, memberikannya beberapa vektor rawak sebagai input, dan menjangkakan hasilnya ialah 1 (yang sepadan dengan imej sebenar). Kemudian kita membekukan parameter pembeza (kerana kita tidak mahu pembeza dilatih pada peringkat ini), lalu melakukan rambatan balik.

Sepanjang proses ini, rugi penjana dan pembeza tidak banyak berkurang. Dalam keadaan ideal, nilainya sepatutnya berayun, seiring dengan peningkatan prestasi kedua-dua rangkaian.

## ✍️ Latihan: GAN

* [Buku nota GAN dalam TensorFlow/Keras](GANTF.ipynb)
* [Buku nota GAN dalam PyTorch](GANPyTorch.ipynb)

### Masalah dalam latihan GAN

GAN diketahui amat sukar untuk dilatih. Berikut ialah beberapa masalah yang mungkin timbul:

* **Keruntuhan mod**. Penjana menghasilkan variasi imej yang terhad, yang dapat memperdaya pembeza, dan bukannya menangkap kepelbagaian data latihan.
* **Kepekaan terhadap hiperparameter**. Anda mungkin sering melihat GAN langsung tidak menumpu, kemudian kadar pembelajaran tiba-tiba menurun lalu menyebabkan penumpuan.
* Mengekalkan **keseimbangan** antara penjana dengan pembeza. Dalam banyak kes, rugi pembeza boleh turun ke sifar dengan agak cepat, menyebabkan penjana tidak dapat meneruskan latihan. Untuk mengatasinya, kita boleh cuba menetapkan kadar pembelajaran yang berbeza untuk penjana dan pembeza, atau melangkau latihan pembeza jika nilai ruginya sudah terlalu rendah.
* Melatih pada **resolusi tinggi**. Seperti masalah yang sama pada pengekod auto, masalah ini berpunca daripada pembinaan semula terlalu banyak lapisan rangkaian konvolusi yang menyebabkan artifak. Masalah ini biasanya diatasi dengan kaedah yang dikenali sebagai **pertumbuhan progresif**, iaitu beberapa lapisan pertama dilatih pada imej beresolusi rendah, kemudian lapisan lain "dibuka sekatannya" atau ditambahkan. Penyelesaian lain ialah menambahkan sambungan tambahan antara lapisan dan melatih beberapa resolusi serentak - lihat [kertas kerja Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) untuk maklumat lanjut.

## Pemindahan Gaya

GAN ialah cara yang bagus untuk menjana imej artistik. Satu lagi teknik menarik dikenali sebagai **pemindahan gaya**, yang mengambil satu **imej kandungan**, dan melukisnya semula dalam gaya yang berbeza, dengan menggunakan penapis daripada **imej gaya**. 

Cara teknik ini berfungsi adalah seperti berikut:
* Kita bermula dengan imej hingar rawak (atau imej kandungan, tetapi untuk memudahkan pemahaman, lebih mudah jika kita bermula dengan hingar rawak)
* Matlamat kita ialah menghasilkan imej yang hampir dengan imej kandungan dan imej gaya. Hal ini ditentukan oleh dua fungsi rugi:
   - **Rugi kandungan** dikira berdasarkan ciri yang diekstrak oleh CNN daripada imej semasa dan imej kandungan pada lapisan tertentu
   - **Rugi gaya** dikira antara imej semasa dengan imej gaya menggunakan matriks Gram dengan cara yang bijak (maklumat lanjut dalam [buku nota contoh](StyleTransfer.ipynb))
* Untuk menjadikan imej lebih licin dan mengurangkan hingar, kita juga memperkenalkan **Rugi variasi**, yang mengira jarak purata antara piksel yang bersebelahan
* Gelung pengoptimuman utama melaraskan imej semasa menggunakan penurunan kecerunan (atau algoritma pengoptimuman yang lain) untuk meminimumkan jumlah rugi, iaitu jumlah berwajaran bagi ketiga-tiga rugi. 

## ✍️ Contoh: [Pemindahan Gaya](StyleTransfer.ipynb)

## Pendekatan moden: model imej terhos

Pada masa ini, banyak penjana dan penyunting imej dibina menggunakan model resapan dan bukannya GAN. Model resapan bermula dengan hingar rawak dan menghapuskannya langkah demi langkah, berpandukan gesaan teks. Jika anda ingin mencuba model seumpama ini yang dihoskan, pilihan [makmal model imej MAI](../X1-MAIVision/README.md) menunjukkan cara menjana dan menyunting imej. Anda memerlukan akaun Azure, setiap imej dikenakan bayaran, dan model ini telah diuji secara langsung pada 2026-12-11. Ia tidak menggantikan pelajaran ini: di sini anda mempelajari cara penjana dan pembeza dilatih secara bersaing antara satu sama lain.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Kesimpulan

Dalam pelajaran ini, anda telah mempelajari tentang GAN dan cara melatihnya. Anda juga telah mempelajari cabaran khusus yang mungkin dihadapi oleh jenis Rangkaian Neural ini serta beberapa strategi untuk mengatasinya.

## 🚀 Cabaran

Ikuti [buku nota Pemindahan Gaya](StyleTransfer.ipynb) dengan menggunakan imej anda sendiri.

## Ulang Kaji & Pembelajaran Kendiri

Sebagai rujukan, baca lebih lanjut tentang GAN dalam sumber berikut:

* Marco Pasini, [10 Lessons I Learned Training GANs for one Year](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), sebuah *de facto* seni bina GAN untuk dipertimbangkan
* [Creating Generative Art using GANs on Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Tugasan

Kaji semula salah satu daripada dua buku nota yang dikaitkan dengan pelajaran ini dan latih semula GAN menggunakan imej anda sendiri. Apakah yang boleh anda hasilkan?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->