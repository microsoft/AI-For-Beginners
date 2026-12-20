# Rangkaian Pralatih dan Pembelajaran Pemindahan

Melatih CNN boleh mengambil masa yang lama, dan tugas ini memerlukan banyak data. Walau bagaimanapun, sebahagian besar masa digunakan untuk mempelajari penapis peringkat rendah terbaik yang boleh digunakan oleh rangkaian untuk mengekstrak corak daripada imej. Timbul persoalan semula jadi — bolehkah kita menggunakan rangkaian neural yang dilatih pada satu set data dan menyesuaikannya untuk mengelaskan imej yang berbeza tanpa memerlukan proses latihan penuh?

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Pendekatan ini dipanggil **pembelajaran pemindahan**, kerana kita memindahkan sebahagian pengetahuan daripada satu model rangkaian neural kepada model yang lain. Dalam pembelajaran pemindahan, kita biasanya bermula dengan model pralatih, yang telah dilatih menggunakan set data imej yang besar seperti **ImageNet**. Model-model tersebut sudah mampu mengekstrak pelbagai ciri daripada imej umum dengan baik, dan dalam banyak keadaan, membina pengelas di atas ciri yang diekstrak itu sahaja sudah boleh memberikan hasil yang baik.

> ✅ Pembelajaran Pemindahan ialah istilah yang ditemui dalam bidang akademik lain, seperti Pendidikan. Istilah ini merujuk kepada proses mengambil pengetahuan daripada satu bidang dan menerapkannya pada bidang yang lain.

## Model Pralatih sebagai Pengekstrak Ciri

Rangkaian konvolusi yang telah kita bincangkan dalam bahagian sebelumnya mengandungi beberapa lapisan, yang setiap satunya sepatutnya mengekstrak ciri tertentu daripada imej, bermula dengan gabungan piksel peringkat rendah (seperti garisan mendatar/garisan atau coretan menegak), hinggalah gabungan ciri peringkat lebih tinggi yang sepadan dengan perkara seperti mata atau nyalaan api. Jika kita melatih CNN dengan set data imej umum dan pelbagai yang cukup besar, rangkaian itu sepatutnya dapat mempelajari cara mengekstrak ciri umum tersebut.

Keras dan PyTorch kedua-duanya mempunyai fungsi untuk memuatkan pemberat rangkaian neural pralatih bagi beberapa seni bina umum dengan mudah; kebanyakannya dilatih menggunakan imej ImageNet. Seni bina yang paling kerap digunakan diterangkan pada halaman [Seni Bina CNN](../07-ConvNets/CNN_Architectures.md) daripada pelajaran sebelumnya. Khususnya, anda mungkin ingin mempertimbangkan untuk menggunakan salah satu daripada yang berikut:

* **VGG-16/VGG-19** merupakan model yang agak ringkas tetapi masih memberikan ketepatan yang baik, jadi model ini sesuai sebagai percubaan pertama untuk melihat cara pembelajaran pemindahan berfungsi. Namun, saiznya besar (pemberat VGG-16 berukuran kira-kira 500 MB), jadi untuk projek sebenar, anda selalunya akan mendapat ketepatan yang lebih baik bagi saiz model yang sama dengan menggunakan model lebih baharu seperti ResNet.
* **ResNet** ialah keluarga model yang dicadangkan oleh Microsoft Research pada tahun 2015. Model-model ini mempunyai lebih banyak lapisan berbanding VGG, tetapi biasanya lebih tepat dan memerlukan lebih sedikit parameter.
* **MobileNet** ialah keluarga model bersaiz lebih kecil yang sesuai untuk peranti mudah alih. Gunakannya jika sumber anda terhad dan anda sanggup mengorbankan sedikit ketepatan.

Berikut ialah contoh ciri yang diekstrak daripada gambar kucing oleh rangkaian VGG-16:

![Ciri yang diekstrak oleh VGG-16](../../../../../translated_images/ms/features.6291f9c7ba3a0b95.webp)

## Set Data Kucing lawan Anjing

Dalam contoh ini, kita akan menggunakan set data [Cats and Dogs](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), yang hampir menyerupai senario pengelasan imej dunia sebenar.

## ✍️ Latihan: Pembelajaran Pemindahan

Mari lihat pembelajaran pemindahan dalam tindakan melalui buku nota yang berkaitan:

* [Pembelajaran Pemindahan - PyTorch](TransferLearningPyTorch.ipynb)
* [Pembelajaran Pemindahan - TensorFlow](TransferLearningTF.ipynb)

## Memvisualisasikan Kucing Adversarial

Rangkaian neural pralatih mengandungi pelbagai corak di dalam *otaknya*, termasuk gambaran tentang **kucing ideal** (serta anjing ideal, zebra ideal dan sebagainya.)Menarik juga jika kita dapat **memvisualisasikan imej ini**. Namun begitu, hal ini tidak mudah kerana corak tersebar di seluruh pemberat rangkaian dan juga tersusun dalam struktur hierarki.

Satu pendekatan yang boleh kita ambil ialah bermula dengan imej rawak, kemudian cuba menggunakan teknik **pengoptimuman penurunan kecerunan** untuk melaraskan imej itu supaya rangkaian mula menganggapnya sebagai kucing. 

![Gelung Pengoptimuman Imej](../../../../../translated_images/ms/ideal-cat-loop.999fbb8ff306e044.webp)

Namun, jika kita berbuat demikian, kita akan mendapat sesuatu yang sangat menyerupai hingar rawak. Hal ini kerana *terdapat banyak cara untuk membuatkan rangkaian menganggap imej input sebagai kucing*, termasuk cara yang tidak masuk akal dari segi visual. Walaupun imej-imej ini mengandungi banyak corak lazim bagi kucing, tiada apa-apa yang memastikan imej itu kelihatan tersendiri.

Untuk menambah baik hasilnya, kita boleh menambah satu lagi sebutan pada fungsi kehilangan, yang dipanggil **kehilangan variasi**. Ini ialah metrik yang menunjukkan sejauh mana piksel yang berjiran dalam imej adalah serupa. Meminimumkan kehilangan variasi menjadikan imej lebih licin dan menghilangkan hingar — lalu menonjolkan corak yang lebih menarik dari segi visual. Berikut ialah contoh imej “ideal” seperti itu, yang dikelaskan sebagai kucing dan zebra dengan kebarangkalian yang tinggi:

![Kucing Ideal](../../../../../translated_images/ms/ideal-cat.203dd4597643d6b0.webp) | ![Zebra Ideal](../../../../../translated_images/ms/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Kucing Ideal* | *Zebra Ideal*

Pendekatan serupa boleh digunakan untuk melakukan apa yang dipanggil **serangan adversarial** terhadap rangkaian neural. Katakan kita mahu memperdaya rangkaian neural dan membuatkan anjing kelihatan seperti kucing. Jika kita mengambil imej anjing yang dikenal pasti oleh rangkaian sebagai anjing, kita boleh mengubah suainya sedikit menggunakan pengoptimuman penurunan kecerunan sehingga rangkaian mula mengelaskannya sebagai kucing:

![Gambar Anjing](../../../../../translated_images/ms/original-dog.8f68a67d2fe0911f.webp) | ![Gambar anjing yang dikelaskan sebagai kucing](../../../../../translated_images/ms/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Gambar asal seekor anjing* | *Gambar anjing yang dikelaskan sebagai kucing*

Lihat kod untuk menghasilkan semula hasil di atas dalam buku nota berikut:

* [Kucing Ideal dan Adversarial - TensorFlow](AdversarialCat_TF.ipynb)
## Kesimpulan

Dengan menggunakan pembelajaran pemindahan, anda dapat membina pengelas dengan cepat untuk tugas pengelasan objek tersuai dan mencapai ketepatan yang tinggi. Anda dapat melihat bahawa tugas yang lebih kompleks yang sedang kita selesaikan kini memerlukan kuasa pengkomputeran yang lebih tinggi dan tidak dapat diselesaikan dengan mudah menggunakan CPU. Dalam unit seterusnya, kita akan cuba menggunakan pelaksanaan yang lebih ringan untuk melatih model yang sama dengan sumber pengkomputeran yang lebih rendah, dengan hasil ketepatan yang hanya sedikit lebih rendah.

## 🚀 Cabaran

Dalam buku nota yang disertakan, terdapat nota di bahagian bawah tentang cara pemindahan pengetahuan berfungsi paling baik dengan data latihan yang agak serupa (jenis haiwan baharu, barangkali). Lakukan beberapa eksperimen dengan jenis imej yang benar-benar baharu untuk melihat sejauh mana model pemindahan pengetahuan anda berfungsi.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Ulasan & Pembelajaran Kendiri

Baca [TrainingTricks.md](TrainingTricks.md) untuk mendalami pengetahuan anda tentang beberapa cara lain untuk melatih model anda.

## [Tugasan](lab/README.md)

Dalam makmal ini, kita akan menggunakan set data sebenar [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pets yang mengandungi 37 baka kucing dan anjing, lalu membina pengelas pembelajaran pemindahan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->