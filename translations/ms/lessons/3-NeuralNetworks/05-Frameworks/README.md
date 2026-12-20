# Rangka Kerja Rangkaian Neural

Seperti yang telah kita pelajari, untuk melatih rangkaian neural dengan cekap, kita perlu melakukan dua perkara:

* Melakukan operasi pada tensor, contohnya mendarab, menambah dan mengira beberapa fungsi seperti sigmoid atau softmax
* Mengira kecerunan bagi semua ungkapan, untuk melaksanakan pengoptimuman penurunan kecerunan

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Walaupun `numpy` pustaka boleh melakukan bahagian pertama, kita memerlukan mekanisme untuk mengira kecerunan. Dalam [rangka kerja kita](../04-OwnFramework/OwnFramework.ipynb) yang telah kita bangunkan dalam bahagian sebelumnya, kita perlu memprogramkan semua fungsi terbitan secara manual di dalam `backward` kaedah, yang melakukan perambatan balik. Sebaik-baiknya, rangka kerja sepatutnya membolehkan kita mengira kecerunan bagi *sebarang ungkapan* yang boleh kita takrifkan.

Satu lagi perkara penting ialah keupayaan untuk melakukan pengiraan pada GPU atau unit pengkomputeran khusus yang lain, seperti [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Latihan rangkaian neural mendalam memerlukan *banyak* pengiraan, dan keupayaan untuk memparalelkan pengiraan tersebut pada GPU amat penting.

> ✅ Untuk **memparalelkan** pengiraan bermaksud melaksanakan bahagian-bahagian yang tidak bergantung antara satu sama lain pada masa yang sama, contohnya pada banyak unit pemprosesan dalam GPU atau merentasi berbilang peranti.

Dua rangka kerja rangkaian neural yang digunakan secara meluas ialah [TensorFlow](https://www.tensorflow.org/) dan [PyTorch](https://pytorch.org/). Kedua-duanya menyediakan operasi tensor dan pembezaan automatik. [Keras](https://keras.io/keras_3/) menyediakan API pembinaan model dan latihan pada aras lebih tinggi; Keras 3 boleh menggunakan TensorFlow, PyTorch atau JAX sebagai bahagian belakangnya. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) menyediakan alat latihan pada aras lebih tinggi untuk PyTorch.

API aras rendah | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API aras tinggi| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 juga boleh dijalankan menggunakan PyTorch atau JAX, jadi jadual ini menunjukkan gandingan yang lazim, bukannya satu-satunya pilihan.

**API aras rendah** dalam kedua-dua rangka kerja membolehkan anda membina apa yang dipanggil **graf pengiraan**. Graf ini mentakrifkan cara mengira output (biasanya fungsi kehilangan) dengan parameter input yang diberikan, dan boleh dihantar untuk pengiraan pada GPU, jika tersedia. Terdapat fungsi untuk membezakan graf pengiraan ini dan mengira kecerunan, yang kemudiannya boleh digunakan untuk mengoptimumkan parameter model.

**API aras tinggi** memudahkan pembinaan dan latihan rangkaian neural. Model ringkas boleh terdiri daripada jujukan lapisan, manakala model yang lebih kompleks boleh mempunyai cabang atau lapisan kongsi. Keras menyediakan `fit` kaedah; pustaka lain mungkin menyusun antara muka latihan mereka dengan cara yang berbeza.

API aras tinggi membolehkan anda membina rangkaian neural biasa dengan sangat pantas tanpa perlu bimbang tentang banyak perincian. Pada masa yang sama, API aras rendah menawarkan lebih banyak kawalan terhadap proses latihan, oleh itu ia banyak digunakan dalam penyelidikan apabila anda mengendalikan seni bina rangkaian neural yang baharu.

Penting juga untuk memahami bahawa anda boleh menggunakan kedua-dua API bersama-sama; contohnya, anda boleh membangunkan seni bina lapisan rangkaian anda sendiri menggunakan API aras rendah, kemudian menggunakannya dalam rangkaian lebih besar yang dibina dan dilatih dengan API aras tinggi. Atau anda boleh mentakrifkan rangkaian menggunakan API aras tinggi sebagai jujukan lapisan, kemudian menggunakan gelung latihan aras rendah anda sendiri untuk melaksanakan pengoptimuman. Kedua-dua API menggunakan konsep asas yang sama dan direka bentuk supaya berfungsi dengan baik bersama-sama.

## Pembelajaran

Dalam kursus ini, kebanyakan kandungan disediakan untuk PyTorch dan TensorFlow. Anda boleh memilih rangka kerja pilihan anda dan hanya mengikuti buku nota yang sepadan. Jika anda tidak pasti rangka kerja yang patut dipilih, baca beberapa perbincangan di Internet tentang **PyTorch berbanding TensorFlow**. Anda juga boleh mencuba kedua-dua rangka kerja untuk memahaminya dengan lebih baik.

Jika boleh, kita akan menggunakan API aras tinggi demi kesederhanaan. Walau bagaimanapun, kami percaya bahawa penting untuk memahami cara rangkaian neural berfungsi dari asasnya. Oleh itu, pada mulanya kita akan menggunakan API aras rendah dan tensor. Namun, jika anda mahu terus bermula dengan pantas dan tidak mahu menghabiskan banyak masa mempelajari perincian ini, anda boleh melangkau bahagian tersebut dan terus mengikuti buku nota API aras tinggi.

## ✍️ Latihan: Rangka Kerja

Teruskan pembelajaran anda dalam buku nota berikut:

API aras rendah | [Buku Nota TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API aras tinggi| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Setelah menguasai rangka kerja ini, mari kita imbas semula konsep terlebih suai.

# Terlebih Suai

Terlebih suai ialah konsep yang amat penting dalam pembelajaran mesin, dan sangat penting untuk memahaminya dengan betul!

Pertimbangkan masalah berikut, iaitu menganggarkan 5 titik (yang diwakili oleh `x` pada graf di bawah):

![linear](../../../../../translated_images/ms/overfit1.f24b71c6f652e59e.webp) | ![terlebih suai](../../../../../translated_images/ms/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Model linear, 2 parameter** | **Model bukan linear, 7 parameter**
Ralat latihan = 5.3 | Ralat latihan = 0
Ralat pengesahan = 5.1 | Ralat pengesahan = 20

* Di sebelah kiri, kita melihat anggaran garis lurus yang baik. Oleh sebab bilangan parameternya sesuai, model ini menangkap pola taburan titik dengan betul.
* Di sebelah kanan, model ini terlalu berkuasa. Oleh sebab kita hanya mempunyai 5 titik dan model ini mempunyai 7 parameter, model ini boleh dilaraskan supaya melalui semua titik, menjadikan ralat latihan 0. Namun, hal ini menghalang model daripada memahami pola sebenar di sebalik data, lalu menyebabkan ralat pengesahan sangat tinggi.

Sangat penting untuk mencari keseimbangan yang tepat antara kerumitan model (bilangan parameter) dengan bilangan sampel latihan.

## Sebab terlebih suai berlaku

  * Data latihan tidak mencukupi
  * Model terlalu berkuasa
  * Terlalu banyak hingar dalam data input

## Cara mengesan terlebih suai

Seperti yang dapat dilihat daripada graf di atas, terlebih suai boleh dikesan apabila ralat latihan sangat rendah dan ralat pengesahan tinggi. Biasanya semasa latihan, kita akan melihat ralat latihan dan pengesahan mula menurun, kemudian pada suatu ketika ralat pengesahan mungkin berhenti menurun dan mula meningkat. Ini menandakan berlakunya terlebih suai dan menunjukkan bahawa kita mungkin patut menghentikan latihan pada ketika ini (atau sekurang-kurangnya menyimpan petikan model).

![terlebih suai](../../../../../translated_images/ms/Overfitting.408ad91cd90b4371.webp)

## Cara mencegah terlebih suai

Jika anda melihat bahawa terlebih suai berlaku, anda boleh melakukan salah satu perkara berikut:

 * Tambah jumlah data latihan
 * Kurangkan kerumitan model
 * Gunakan beberapa [teknik pengregularan](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), seperti [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), yang akan kita pelajari kemudian.

## Terlebih Suai dan Pertukaran Bias-Varians

Terlebih suai sebenarnya merupakan satu kes bagi masalah yang lebih umum dalam statistik, yang dipanggil [Pertukaran Bias-Varians](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Jika kita mempertimbangkan kemungkinan punca ralat dalam model kita, kita dapat melihat dua jenis ralat:

* **Ralat bias** berpunca daripada algoritma kita yang tidak dapat menangkap hubungan antara data latihan dengan betul. Hal ini boleh berlaku kerana model kita tidak cukup berkuasa (**terkurang suai**).
* **Ralat varians**, berpunca daripada model yang menganggarkan hingar dalam data input dan bukannya hubungan yang bermakna (**terlebih suai**).

Dari segi bias-varians, model dengan varians tinggi memadankan hingar dalam data latihan. Oleh itu, ralat latihan boleh terus menurun sementara ralat pengesahan mula meningkat. **Pemberhentian awal** bermaksud menamatkan latihan apabila ralat pengesahan tidak lagi bertambah baik. Pengregularan ialah satu lagi cara untuk mengurangkan terlebih suai. Kedua-duanya tidak menjamin bahawa model akan dapat menggeneralisasi dengan baik.

## Kesimpulan

Dalam pelajaran ini, anda telah mempelajari perbezaan antara pelbagai API bagi dua rangka kerja AI paling popular, TensorFlow dan PyTorch. Selain itu, anda juga telah mempelajari topik yang sangat penting, iaitu terlebih suai.

## 🚀 Cabaran

Dalam buku nota yang disertakan, anda akan menemukan 'tugasan' di bahagian bawah; ikuti buku nota tersebut dan selesaikan tugasan-tugasan itu.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Ulang Kaji & Pembelajaran Kendiri

Buat kajian tentang topik berikut:

- TensorFlow
- PyTorch
- Terlebih suai

Tanyakan soalan berikut kepada diri sendiri:

- Apakah perbezaan antara TensorFlow dengan PyTorch?
- Apakah perbezaan antara terlebih suai dengan terkurang suai?

## [Tugasan](lab/README.md)

Dalam makmal ini, anda diminta menyelesaikan dua masalah pengelasan menggunakan rangkaian neural bersambung penuh satu lapisan dan berbilang lapisan dengan PyTorch atau TensorFlow.

* [Arahan](lab/README.md)
* [Buku Nota](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->