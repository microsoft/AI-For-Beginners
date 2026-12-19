# Jaringan Pralatih dan Pembelajaran Transfer

Melatih CNN dapat memakan banyak waktu, dan tugas ini membutuhkan banyak data. Namun, sebagian besar waktu digunakan untuk mempelajari filter tingkat rendah terbaik yang dapat digunakan jaringan untuk mengekstrak pola dari gambar. Muncul pertanyaan yang wajar: dapatkah kita menggunakan jaringan saraf yang dilatih pada satu set data, lalu menyesuaikannya untuk mengklasifikasikan gambar yang berbeda tanpa perlu menjalani proses pelatihan secara penuh?

## [Kuis sebelum pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Pendekatan ini disebut **pembelajaran transfer**, karena kita memindahkan sebagian pengetahuan dari satu model jaringan saraf ke model lainnya. Dalam pembelajaran transfer, kita biasanya memulai dengan model pralatih, yang telah dilatih menggunakan set data gambar berukuran besar, seperti **ImageNet**. Model-model tersebut sudah dapat mengekstrak berbagai fitur dari gambar umum dengan baik, dan dalam banyak kasus, cukup dengan membuat pengklasifikasi di atas fitur-fitur yang diekstrak tersebut sudah dapat memberikan hasil yang baik.

> ✅ Pembelajaran transfer adalah istilah yang juga ditemukan di bidang akademis lain, seperti pendidikan. Istilah ini merujuk pada proses mengambil pengetahuan dari satu ranah dan menerapkannya ke ranah lain.

## Model Pralatih sebagai Pengekstrak Fitur

Jaringan konvolusional yang telah kita bahas di bagian sebelumnya terdiri atas sejumlah lapisan, yang masing-masing dimaksudkan untuk mengekstrak fitur tertentu dari gambar, dimulai dari kombinasi piksel tingkat rendah (seperti garis horizontal/vertikal atau goresan), hingga kombinasi fitur tingkat lebih tinggi, yang berkaitan dengan hal-hal seperti mata atau nyala api. Jika kita melatih CNN dengan set data gambar umum yang cukup besar dan beragam, jaringan tersebut semestinya dapat belajar mengekstrak fitur-fitur umum itu.

Keras dan PyTorch menyediakan fungsi untuk memuat bobot jaringan saraf pralatih dengan mudah untuk beberapa arsitektur umum; sebagian besar dilatih menggunakan gambar ImageNet. Arsitektur yang paling sering digunakan dijelaskan di halaman [Arsitektur CNN](../07-ConvNets/CNN_Architectures.md) dari pelajaran sebelumnya. Secara khusus, Anda mungkin ingin mempertimbangkan untuk menggunakan salah satu model berikut:

* **VGG-16/VGG-19** merupakan model yang relatif sederhana tetapi tetap memberikan akurasi yang baik, sehingga cocok sebagai percobaan awal untuk memahami cara kerja pembelajaran transfer. Namun, ukurannya besar (bobot VGG-16 berukuran sekitar 500 MB), jadi untuk proyek nyata, model yang lebih baru seperti ResNet sering kali memberikan akurasi lebih baik dibandingkan ukurannya.
* **ResNet** adalah keluarga model yang diusulkan oleh Microsoft Research pada tahun 2015. Model-model ini memiliki lebih banyak lapisan daripada VGG, tetapi biasanya lebih akurat dan membutuhkan lebih sedikit parameter.
* **MobileNet** adalah keluarga model berukuran lebih kecil yang cocok untuk perangkat seluler. Gunakan model ini jika sumber daya Anda terbatas dan Anda dapat mengorbankan sedikit akurasi.

Berikut adalah contoh fitur yang diekstrak dari gambar kucing oleh jaringan VGG-16:

![Fitur yang diekstrak oleh VGG-16](../../../../../translated_images/id/features.6291f9c7ba3a0b95.webp)

## Set Data Kucing vs. Anjing

Dalam contoh ini, kita akan menggunakan set data [Kucing dan Anjing](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), yang sangat mendekati skenario klasifikasi gambar di dunia nyata.

## ✍️ Latihan: Pembelajaran Transfer

Mari kita lihat penerapan pembelajaran transfer pada notebook terkait:

* [Pembelajaran Transfer - PyTorch](TransferLearningPyTorch.ipynb)
* [Pembelajaran Transfer - TensorFlow](TransferLearningTF.ipynb)

## Memvisualisasikan Kucing Adversarial

Jaringan saraf pralatih memiliki beragam pola di dalam *otaknya*, termasuk gagasan tentang **kucing ideal** (serta anjing ideal, zebra ideal, dan sebagainya.). Akan menarik jika kita dapat **memvisualisasikan gambar ini**. Namun, hal ini tidak sederhana, karena pola tersebar di seluruh bobot jaringan dan juga tersusun dalam struktur hierarkis.

Salah satu pendekatan yang dapat kita ambil adalah memulai dengan gambar acak, lalu mencoba menggunakan teknik **optimisasi penurunan gradien** untuk menyesuaikan gambar tersebut sedemikian rupa sehingga jaringan mulai menganggapnya sebagai kucing. 

![Siklus Optimisasi Gambar](../../../../../translated_images/id/ideal-cat-loop.999fbb8ff306e044.webp)

Namun, jika kita melakukan ini, hasilnya akan sangat mirip dengan derau acak. Ini karena *ada banyak cara untuk membuat jaringan menganggap gambar masukan sebagai kucing*, termasuk cara-cara yang tidak masuk akal secara visual. Meskipun gambar-gambar tersebut mengandung banyak pola khas kucing, tidak ada batasan yang membuatnya tampak khas secara visual.

Untuk memperbaiki hasilnya, kita dapat menambahkan suku lain ke dalam fungsi kerugian, yang disebut **kerugian variasi**. Metrik ini menunjukkan tingkat kemiripan piksel-piksel yang berdekatan dalam gambar. Meminimalkan kerugian variasi membuat gambar lebih halus dan menghilangkan derau, sehingga menampilkan pola yang lebih menarik secara visual. Berikut contoh gambar «ideal» yang diklasifikasikan sebagai kucing dan zebra dengan probabilitas tinggi:

![Kucing Ideal](../../../../../translated_images/id/ideal-cat.203dd4597643d6b0.webp) | ![Zebra Ideal](../../../../../translated_images/id/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Kucing Ideal* | *Zebra Ideal*

Pendekatan serupa dapat digunakan untuk melakukan apa yang disebut **serangan adversarial** terhadap jaringan saraf. Misalkan kita ingin mengelabui jaringan saraf agar menganggap seekor anjing sebagai kucing. Jika kita mengambil gambar anjing yang dikenali jaringan sebagai anjing, kita dapat sedikit mengubahnya menggunakan optimisasi penurunan gradien hingga jaringan mulai mengklasifikasikannya sebagai kucing:

![Gambar Anjing](../../../../../translated_images/id/original-dog.8f68a67d2fe0911f.webp) | ![Gambar anjing yang diklasifikasikan sebagai kucing](../../../../../translated_images/id/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Gambar asli anjing* | *Gambar anjing yang diklasifikasikan sebagai kucing*

Lihat kode untuk mereproduksi hasil di atas pada notebook berikut:

* [Kucing Ideal dan Adversarial - TensorFlow](AdversarialCat_TF.ipynb)
## Kesimpulan

Dengan pembelajaran transfer, Anda dapat dengan cepat membuat pengklasifikasi untuk tugas klasifikasi objek khusus dan memperoleh akurasi tinggi. Anda dapat melihat bahwa tugas yang lebih kompleks yang kini kita selesaikan membutuhkan daya komputasi lebih besar dan tidak dapat dengan mudah diselesaikan menggunakan CPU. Pada unit berikutnya, kita akan mencoba menggunakan implementasi yang lebih ringan untuk melatih model yang sama dengan sumber daya komputasi lebih sedikit, sehingga akurasinya hanya sedikit lebih rendah.

## 🚀 Tantangan

Dalam notebook yang menyertai materi ini, terdapat catatan di bagian bawah tentang bagaimana transfer pengetahuan bekerja paling baik dengan data pelatihan yang agak serupa (jenis hewan baru, misalnya). Lakukan beberapa eksperimen menggunakan jenis gambar yang benar-benar baru untuk mengetahui seberapa baik atau buruk kinerja model transfer pengetahuan Anda.

## [Kuis setelah pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Tinjauan & Belajar Mandiri

Bacalah [TrainingTricks.md](TrainingTricks.md) untuk memperdalam pengetahuan Anda tentang beberapa cara lain untuk melatih model.

## [Tugas](lab/README.md)

Dalam praktikum ini, kita akan menggunakan [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) set data hewan peliharaan dari dunia nyata yang mencakup 37 ras kucing dan anjing, lalu membuat pengklasifikasi dengan pembelajaran transfer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->