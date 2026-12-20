# Pengenalan kepada Rangkaian Neural

![Ringkasan kandungan Pengenalan Rangkaian Neural dalam bentuk doodle](../../../../translated_images/ms/ai-neuralnetworks.1c687ae40bc86e83.webp)

Seperti yang kita bincangkan dalam pengenalan, salah satu cara untuk mencapai kecerdasan adalah dengan melatih **model komputer** atau sebuah **otak buatan**. Sejak pertengahan abad ke-20, para penyelidik telah mencuba pelbagai model matematik, sehingga pendekatan ini terbukti sangat berjaya dalam beberapa tahun kebelakangan ini. Model matematik otak sedemikian dipanggil **rangkaian neural**.

> Rangkaian neural kadangkala dipanggil *Rangkaian Neural Buatan*, ANNs, untuk menunjukkan bahawa kita merujuk kepada model, bukan rangkaian neuron sebenar.

## Pembelajaran Mesin

Rangkaian Neural ialah sebahagian daripada disiplin yang lebih luas yang dipanggil **Pembelajaran Mesin**, yang matlamatnya adalah menggunakan data untuk melatih model komputer supaya dapat menyelesaikan masalah. Pembelajaran Mesin merupakan sebahagian besar daripada Kecerdasan Buatan; walau bagaimanapun, kurikulum ini tidak merangkumi ML klasik.

> Lawati kurikulum kami yang berasingan tentang **[Pembelajaran Mesin untuk Pemula](http://github.com/microsoft/ml-for-beginners)** untuk mengetahui lebih lanjut tentang Pembelajaran Mesin klasik.

Dalam Pembelajaran Mesin, kita mengandaikan bahawa kita mempunyai set data contoh **X**, serta nilai output yang sepadan **Y**. Contoh selalunya ialah vektor N dimensi yang terdiri daripada **ciri**, dan output dipanggil **label**.

Kita akan mempertimbangkan dua masalah pembelajaran mesin yang paling lazim:

* **Pengelasan**, yang memerlukan kita mengelaskan objek input kepada dua kelas atau lebih.
* **Regresi**, yang memerlukan kita meramalkan nilai berangka bagi setiap sampel input.

> Apabila mewakili input dan output sebagai tensor, set data input ialah matriks bersaiz M&times;N, dengan M ialah bilangan sampel dan N ialah bilangan ciri. Label output Y ialah vektor bersaiz M.

Dalam kurikulum ini, kita hanya akan menumpukan pada model rangkaian neural.

## Model Neuron

Daripada biologi, kita tahu bahawa otak kita terdiri daripada sel saraf (neuron), setiap satunya mempunyai berbilang “input” (dendrit) dan satu “output” (akson). Kedua-dua dendrit dan akson boleh mengalirkan isyarat elektrik, dan sambungan antara kedua-duanya — yang dikenali sebagai sinaps — boleh mempunyai tahap kekonduksian yang berbeza-beza, yang dikawal oleh neurotransmiter.

![Model Neuron](../../../../translated_images/ms/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Model Neuron](../../../../translated_images/ms/artneuron.1a5daa88d20ebe6f.webp)
----|----
Neuron Sebenar *([Imej](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) daripada Wikipedia)* | Neuron Buatan *(Imej oleh Pengarang)*

Oleh itu, model matematik neuron yang paling ringkas mengandungi beberapa input X<sub>1</sub>, ..., X<sub>N</sub> dan output Y, serta satu siri pemberat W<sub>1</sub>, ..., W<sub>N</sub>. Output dikira seperti berikut:

<img src="../../../../translated_images/ms/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

dengan f ialah suatu **fungsi pengaktifan**.

> Model awal neuron dihuraikan dalam makalah klasik [Kalkulus logik bagi idea yang terkandung dalam aktiviti saraf](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) oleh Warren McCullock dan Walter Pitts pada tahun 1943. Donald Hebb dalam bukunya “[Organisasi Tingkah Laku: Teori Neuropsikologi](https://books.google.com/books?id=VNetYrB8EBoC)” mencadangkan cara rangkaian tersebut boleh dilatih.

## Dalam Bahagian Ini

Dalam bahagian ini, kita akan mempelajari:
* [Perceptron](03-Perceptron/README.md), salah satu model rangkaian neural terawal untuk pengelasan dua kelas
* [Rangkaian berbilang lapisan](04-OwnFramework/README.md) berserta buku nota yang sepadan [cara membina rangka kerja kita sendiri](04-OwnFramework/OwnFramework.ipynb)
* [Rangka Kerja Rangkaian Neural](05-Frameworks/README.md), dengan buku nota berikut: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) dan [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Terlebih suai](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->