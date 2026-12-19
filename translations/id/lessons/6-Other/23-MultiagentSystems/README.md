# Sistem Multi-Agen

Salah satu cara yang mungkin untuk mencapai kecerdasan adalah pendekatan yang disebut **emergen** (atau **sinergis**) yang didasarkan pada fakta bahwa perilaku gabungan banyak agen yang relatif sederhana dapat menghasilkan perilaku keseluruhan yang lebih kompleks (atau cerdas) dari sistem secara keseluruhan. Secara teoretis, pendekatan ini didasarkan pada prinsip-prinsip [Kecerdasan Kolektif](https://en.wikipedia.org/wiki/Collective_intelligence), [Emergentisme](https://en.wikipedia.org/wiki/Emergentism) dan [Sibernetika Evolusioner](https://en.wikipedia.org/wiki/Global_brain), yang menyatakan bahwa sistem tingkat tinggi memperoleh semacam nilai tambah ketika terbentuk dari gabungan sistem tingkat rendah (yang disebut *prinsip transisi metasistem*).

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Bidang **Sistem Multi-Agen** muncul dalam AI pada tahun 1990-an sebagai tanggapan terhadap perkembangan Internet dan sistem terdistribusi. Salah satu buku teks AI klasik, [Kecerdasan Buatan: Pendekatan Modern](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), membahas AI klasik dari sudut pandang sistem multiagen.

Inti dari pendekatan multiagen adalah gagasan tentang **Agen** — entitas yang hidup di suatu **lingkungan**, yang dapat diamati dan ditindaklanjutinya. Ini adalah definisi yang sangat luas, sehingga agen dapat memiliki banyak jenis dan klasifikasi yang berbeda:

* Berdasarkan kemampuan bernalar:
   - **Reaktif** agen biasanya memiliki perilaku sederhana dengan pola permintaan-tanggapan
   - **Deliberatif** agen menggunakan suatu bentuk penalaran logis dan/atau kemampuan perencanaan
* Berdasarkan lokasi tempat agen menjalankan kodenya:
   - **Statis** agen bekerja pada simpul jaringan khusus
   - **Bergerak** agen dapat memindahkan kodenya antar-simpul jaringan
* Berdasarkan perilakunya:
   - **Agen pasif** tidak memiliki tujuan khusus. Agen seperti ini dapat bereaksi terhadap rangsangan eksternal, tetapi tidak akan memulai tindakan apa pun sendiri. 
   - **Agen aktif** memiliki tujuan yang hendak dicapai
   - **Agen kognitif** melibatkan perencanaan dan penalaran yang kompleks

Saat ini, sistem multi-agen digunakan dalam berbagai aplikasi:

* Dalam gim, banyak karakter nonpemain menggunakan suatu bentuk AI dan dapat dianggap sebagai agen cerdas
* Dalam produksi video, perenderan adegan 3D kompleks yang melibatkan kerumunan biasanya dilakukan menggunakan simulasi multi-agen
* Dalam pemodelan sistem, pendekatan multi-agen digunakan untuk menyimulasikan perilaku model yang kompleks. Misalnya, pendekatan multi-agen telah berhasil digunakan untuk memprediksi penyebaran penyakit COVID-19 di seluruh dunia. Pendekatan serupa dapat digunakan untuk memodelkan lalu lintas di kota dan melihat reaksinya terhadap perubahan aturan lalu lintas.
* Dalam sistem otomasi yang kompleks, setiap perangkat dapat bertindak sebagai agen mandiri sehingga keseluruhan sistem tidak terlalu monolitik dan lebih tangguh.

Kita tidak akan membahas sistem multi-agen secara mendalam, tetapi mari kita lihat satu contoh **Pemodelan Multi-Agen**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) adalah lingkungan pemodelan multi-agen yang didasarkan pada versi modifikasi dari bahasa pemrograman [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Bahasa ini dikembangkan untuk mengajarkan konsep pemrograman kepada anak-anak dan memungkinkan Anda mengendalikan agen yang disebut **turtle**, yang dapat bergerak sambil meninggalkan jejak. Dengan demikian, kita dapat membuat bangun geometris yang kompleks, sebuah cara visual untuk memahami perilaku agen.

Di NetLogo, kita dapat membuat banyak turtle menggunakan `create-turtles` . Kemudian, kita dapat memerintahkan semua turtle untuk melakukan beberapa tindakan (dalam contoh di bawah, setiap turtle bergerak maju 10 langkah):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Tentu saja, tidak menarik jika semua turtle melakukan hal yang sama, jadi kita dapat mengelompokkan `ask` turtle, misalnya yang berada di sekitar titik tertentu. Kita juga dapat membuat turtle dengan *breed* yang berbeda menggunakan perintah `breed [cats cat]` . Di sini `cat` adalah nama breed, dan kita perlu menentukan kata bentuk tunggal dan jamak, karena perintah yang berbeda menggunakan bentuk yang berbeda agar lebih jelas.

> ✅ Kita tidak akan mempelajari bahasa NetLogo itu sendiri — Anda dapat mengunjungi sumber yang sangat bagus, yaitu [Kamus NetLogo Interaktif untuk Pemula](https://ccl.northwestern.edu/netlogo/bind/) jika Anda tertarik untuk mempelajarinya lebih lanjut.

Anda dapat [mengunduh](https://ccl.northwestern.edu/netlogo/download.shtml) dan memasang NetLogo untuk mencobanya.

### Pustaka Model

Hal hebat tentang NetLogo adalah adanya pustaka model siap pakai yang dapat Anda coba. Buka **File &rightarrow; Pustaka Model**, untuk memilih dari banyak kategori model.

<img alt="NetLogo Models Library" src="../../../../../translated_images/id/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Cuplikan layar pustaka model oleh Dmitry Soshnikov

Anda dapat membuka salah satu model, misalnya **Biologi &rightarrow; Pergerakan Berkelompok**.

### Prinsip Utama

Setelah membuka model, Anda akan dibawa ke layar utama NetLogo. Berikut contoh model yang menggambarkan populasi serigala dan domba dengan sumber daya yang terbatas (rumput).

![Layar Utama NetLogo](../../../../../translated_images/id/NetLogo-Main.32653711ec1a01b3.webp)

> Cuplikan layar oleh Dmitry Soshnikov

Di layar ini, Anda dapat melihat:

* Bagian **Antarmuka** yang berisi:
  - Area utama tempat semua agen berada
  - Berbagai kontrol: tombol, penggeser, dan sebagainya
  - Grafik yang dapat digunakan untuk menampilkan parameter simulasi
* Tab **Kode** yang berisi editor tempat Anda dapat mengetikkan program NetLogo

Dalam kebanyakan kasus, antarmuka memiliki tombol **Setup** untuk menginisialisasi keadaan simulasi dan tombol **Go** untuk memulai eksekusi. Tombol-tombol tersebut ditangani oleh penangan terkait dalam kode yang terlihat seperti ini:

```netlogo
to go
...
end
```

Dunia NetLogo terdiri atas objek-objek berikut:

* **Agen** (turtle) yang dapat bergerak melintasi area dan melakukan sesuatu. Anda memerintahkan agen menggunakan sintaks `ask turtles [...]` , dan kode di dalam tanda kurung dijalankan oleh semua agen dalam mode *turtle*.
* **Patch** adalah area persegi di lapangan tempat agen berada. Anda dapat merujuk ke semua agen yang berada di patch yang sama, atau mengubah warna patch dan beberapa properti lainnya. Anda juga dapat menggunakan `ask patches` untuk melakukan sesuatu.
* **Observer** adalah agen unik yang mengendalikan dunia. Semua penangan tombol dijalankan dalam mode *observer*.

> **Catatan:** Di NetLogo, `ask` memberikan perintah kepada setiap agen dalam suatu kelompok (seperti semua turtle) satu per satu dalam urutan acak, bukan semuanya sekaligus. Urutannya dapat memengaruhi hasil (lihat [Panduan pemrograman NetLogo](https://docs.netlogo.org/programming.html#ask)). Meskipun begitu, menulis sedikit kode untuk masing-masing agen sudah cukup untuk menciptakan perilaku kompleks dalam simulasi secara keseluruhan.

### Pergerakan Berkelompok

Sebagai contoh perilaku multi-agen, mari kita bahas **[Pergerakan Berkelompok](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Pergerakan berkelompok adalah pola kompleks yang sangat mirip dengan cara kawanan burung terbang. Saat mengamati burung-burung itu terbang, Anda mungkin berpikir bahwa mereka mengikuti semacam algoritme kolektif atau memiliki bentuk *kecerdasan kolektif*. Namun, perilaku kompleks ini muncul ketika setiap agen secara individual (dalam hal ini, seekor *burung*) hanya mengamati beberapa agen lain dalam jarak dekat, lalu mengikuti tiga aturan sederhana:

* **Keselarasan** — bergerak ke arah rata-rata arah gerak agen-agen di sekitarnya
* **Kohesi** — berusaha bergerak menuju posisi rata-rata tetangganya (*tarikan jarak jauh*)
* **Pemisahan** — ketika terlalu dekat dengan burung lain, berusaha menjauh (*tolakan jarak dekat*)

Anda dapat menjalankan contoh pergerakan berkelompok dan mengamati perilakunya. Anda juga dapat menyesuaikan parameter, seperti *tingkat pemisahan*, atau *jarak pandang*, yang menentukan seberapa jauh setiap burung dapat melihat. Perhatikan bahwa jika jarak pandang dikurangi menjadi 0, semua burung menjadi buta dan pergerakan berkelompok berhenti. Jika pemisahan dikurangi menjadi 0, semua burung berkumpul dalam satu garis lurus.

> ✅ Beralihlah ke tab **Kode** dan lihat di mana tiga aturan pergerakan berkelompok (keselarasan, kohesi, dan pemisahan) diterapkan dalam kode. Perhatikan bahwa kita hanya merujuk pada agen-agen yang berada dalam jangkauan pandang.

### Model Lain untuk Dilihat

Ada beberapa model menarik lainnya yang dapat Anda coba:

* **Seni &rightarrow; Kembang Api** menunjukkan bagaimana kembang api dapat dianggap sebagai perilaku kolektif dari aliran-aliran percikan api individual
* **Ilmu Sosial &rightarrow; Lalu Lintas Dasar** dan **Ilmu Sosial &rightarrow; Lalu Lintas Kisi** menunjukkan model lalu lintas kota pada kisi 1D dan 2D, dengan atau tanpa lampu lalu lintas. Setiap mobil dalam simulasi mengikuti aturan berikut:
   - Jika ruang di depannya kosong — percepat (hingga mencapai kecepatan maksimum tertentu)
   - Jika melihat rintangan di depan — rem (dan Anda dapat mengatur seberapa jauh pengemudi dapat melihat)
* **Ilmu Sosial &rightarrow; Pesta** menunjukkan bagaimana orang-orang membentuk kelompok selama pesta koktail. Anda dapat menemukan kombinasi parameter yang membuat kebahagiaan kelompok meningkat secepat mungkin.

Seperti yang terlihat dari contoh-contoh ini, simulasi multi-agen dapat menjadi cara yang sangat berguna untuk memahami perilaku sistem kompleks yang terdiri atas individu-individu dengan logika yang sama atau serupa. Simulasi ini juga dapat digunakan untuk mengendalikan agen virtual, seperti [NPC](https://en.wikipedia.org/wiki/NPC) dalam gim komputer atau agen dalam dunia animasi 3D.

## Agen Deliberatif

Agen yang dijelaskan di atas sangat sederhana, bereaksi terhadap perubahan lingkungan menggunakan suatu algoritme. Karena itu, mereka adalah agen **reaktif**. Namun, terkadang agen dapat bernalar dan merencanakan tindakannya; dalam hal ini, agen tersebut disebut **deliberatif**.

Contoh hipotetisnya adalah agen pribadi yang diminta merencanakan perjalanan. Agen itu dapat menghubungi agen lain yang boleh digunakannya, seperti agen maskapai penerbangan dan hotel, untuk mencari penerbangan yang tersedia dan harga hotel, lalu mencoba menegosiasikan harga yang bagus. Sebelum memesan atau membayar apa pun, agen harus menunjukkan rencana tersebut kepada pemiliknya dan menunggu persetujuan eksplisit. Akses dan tindakannya harus dibatasi sesuai kebutuhan tugas.

Untuk melakukannya, agen perlu **berkomunikasi**. Agar komunikasi berhasil, diperlukan:

* Sejumlah **bahasa standar untuk bertukar pengetahuan**, seperti [Format Pertukaran Pengetahuan](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) dan [Bahasa Kueri dan Manipulasi Pengetahuan](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Bahasa-bahasa tersebut dirancang berdasarkan [teori tindak tutur](https://en.wikipedia.org/wiki/Speech_act).
* Bahasa-bahasa tersebut juga harus mencakup sejumlah **protokol negosiasi**, yang didasarkan pada berbagai **jenis lelang**.
* Sebuah **ontologi bersama** untuk digunakan, agar mereka merujuk pada konsep yang sama dan mengetahui semantiknya
* Cara untuk **menemukan** kemampuan berbagai agen, yang juga didasarkan pada suatu bentuk ontologi

Agen deliberatif jauh lebih kompleks daripada agen reaktif, karena agen deliberatif tidak hanya bereaksi terhadap perubahan lingkungan, tetapi juga harus mampu *memulai* tindakan. Salah satu arsitektur yang diusulkan untuk agen deliberatif adalah agen Belief-Desire-Intention, yang disebut (BDI) :

* **Keyakinan** membentuk sekumpulan pengetahuan tentang lingkungan agen. Pengetahuan ini dapat disusun sebagai basis pengetahuan atau sekumpulan aturan yang dapat diterapkan agen pada situasi tertentu di lingkungan.
* **Keinginan** menentukan apa yang ingin dilakukan agen, yaitu tujuannya. Sebagai contoh, tujuan agen asisten pribadi di atas adalah merencanakan perjalanan yang disetujui pemiliknya, sedangkan tujuan agen hotel adalah memaksimalkan keuntungan.
* **Intensi** adalah tindakan spesifik yang direncanakan agen untuk mencapai tujuannya. Tindakan biasanya mengubah lingkungan dan menyebabkan komunikasi dengan agen lain.

Tersedia beberapa platform untuk membangun sistem multi-agen, seperti [JADE](https://jade.tilab.com/). [Makalah ini](https://arxiv.org/pdf/2007.08961) berisi tinjauan tentang platform multi-agen, disertai sejarah singkat sistem multi-agen dan berbagai skenario penggunaannya.

## Kesimpulan

Sistem multi-agen dapat memiliki berbagai bentuk dan digunakan dalam beragam aplikasi. 
Semuanya cenderung berfokus pada perilaku sederhana dari masing-masing agen dan menghasilkan perilaku sistem secara keseluruhan yang lebih kompleks berkat **efek sinergis**.

## 🚀 Tantangan

Terapkan pelajaran ini pada dunia nyata dan coba rancang secara konseptual sistem multi-agen yang dapat memecahkan suatu masalah. Misalnya, apa yang perlu dilakukan sistem multi-agen untuk mengoptimalkan rute bus sekolah? Bagaimana sistem seperti itu dapat bekerja di toko roti?

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Tinjauan & Belajar Mandiri

Tinjau penggunaan sistem jenis ini di industri. Pilih bidang seperti manufaktur atau industri gim video, lalu cari tahu bagaimana sistem multi-agen dapat digunakan untuk memecahkan masalah yang unik.

## [Tugas NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->