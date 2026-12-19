# Pengantar Jaringan Saraf

![Ringkasan materi Pengantar Jaringan Saraf dalam bentuk coretan](../../../../translated_images/id/ai-neuralnetworks.1c687ae40bc86e83.webp)

Seperti yang kita bahas dalam pengantar, salah satu cara untuk mencapai kecerdasan adalah melatih **model komputer** atau **otak buatan**. Sejak pertengahan abad ke-20, para peneliti mencoba berbagai model matematika, hingga dalam beberapa tahun terakhir pendekatan ini terbukti sangat berhasil. Model matematika otak seperti ini disebut **jaringan saraf**.

> Terkadang jaringan saraf disebut *Jaringan Saraf Tiruan*, (ANN), untuk menunjukkan bahwa yang kita bicarakan adalah model, bukan jaringan neuron sungguhan.

## Pembelajaran Mesin

Jaringan Saraf merupakan bagian dari disiplin ilmu yang lebih luas bernama **Pembelajaran Mesin**, yang bertujuan menggunakan data untuk melatih model komputer agar mampu memecahkan masalah. Pembelajaran Mesin mencakup sebagian besar Kecerdasan Buatan, tetapi kita tidak membahas ML klasik dalam kurikulum ini.

> Kunjungi kurikulum terpisah kami tentang **[Pembelajaran Mesin untuk Pemula](http://github.com/microsoft/ml-for-beginners)** untuk mempelajari lebih lanjut tentang Pembelajaran Mesin klasik.

Dalam Pembelajaran Mesin, kita mengasumsikan bahwa kita memiliki suatu kumpulan data contoh **X**, dan nilai keluaran yang sesuai **Y**. Contoh sering kali berupa vektor berdimensi N yang terdiri atas **fitur**, dan keluaran disebut **label**.

Kita akan membahas dua masalah pembelajaran mesin yang paling umum:

* **Klasifikasi**, ketika kita perlu mengklasifikasikan objek masukan ke dalam dua kelas atau lebih.
* **Regresi**, ketika kita perlu memprediksi nilai numerik untuk setiap sampel masukan.

> Saat merepresentasikan masukan dan keluaran sebagai tensor, kumpulan data masukan adalah matriks berukuran M&times;N, dengan M sebagai jumlah sampel dan N sebagai jumlah fitur. Label keluaran Y adalah vektor berukuran M.

Dalam kurikulum ini, kita hanya akan berfokus pada model jaringan saraf.

## Model Neuron

Dari biologi, kita tahu bahwa otak kita terdiri atas sel-sel saraf (neuron), yang masing-masing memiliki beberapa "masukan" (dendrit) dan satu "keluaran" (akson). Dendrit dan akson dapat menghantarkan sinyal listrik, dan koneksi di antara keduanya—yang dikenal sebagai sinapsis—dapat memiliki tingkat daya hantar yang berbeda-beda, yang diatur oleh neurotransmiter.

![Model Neuron](../../../../translated_images/id/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Model Neuron](../../../../translated_images/id/artneuron.1a5daa88d20ebe6f.webp)
----|----
Neuron Sungguhan *([Gambar](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) dari Wikipedia)* | Neuron Buatan *(Gambar oleh Penulis)*

Dengan demikian, model matematika neuron yang paling sederhana memiliki beberapa masukan X<sub>1</sub>, ..., X<sub>N</sub> serta keluaran Y, dan serangkaian bobot W<sub>1</sub>, ..., W<sub>N</sub>. Keluaran dihitung sebagai berikut:

<img src="../../../../translated_images/id/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

dengan f sebagai suatu fungsi aktivasi **nonlinier**.

> Model awal neuron dijelaskan dalam makalah klasik [Kalkulus logis dari gagasan yang melekat dalam aktivitas saraf](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) oleh Warren McCullock dan Walter Pitts pada tahun 1943. Donald Hebb dalam bukunya "[Organisasi Perilaku: Teori Neuropsikologis](https://books.google.com/books?id=VNetYrB8EBoC)" mengemukakan cara melatih jaringan tersebut.

## Dalam Bagian Ini

Dalam bagian ini kita akan mempelajari:
* [Perceptron](03-Perceptron/README.md), salah satu model jaringan saraf paling awal untuk klasifikasi dua kelas
* [Jaringan berlapis-lapis](04-OwnFramework/README.md) beserta notebook pendamping [cara membangun kerangka kerja kita sendiri](04-OwnFramework/OwnFramework.ipynb)
* [Kerangka Kerja Jaringan Saraf](05-Frameworks/README.md), dengan notebook berikut: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) dan [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Overfitting](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->