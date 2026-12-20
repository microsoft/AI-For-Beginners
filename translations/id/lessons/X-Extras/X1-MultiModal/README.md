# Jaringan Multimodal

Setelah keberhasilan model transformer dalam menyelesaikan tugas NLP, arsitektur serupa diterapkan pada visi komputer. Model multimodal menggabungkan berbagai jenis data, seperti gambar dan teks. Pelajaran ini memperkenalkan CLIP, yang mencocokkan gambar dengan teks, lalu generator yang membuat gambar dari teks: DALL·E (model yang sudah dihentikan, tetapi dipertahankan sebagai catatan sejarah) serta model teks-ke-gambar terhosting yang menggantikannya.

## Pra-pelatihan Bahasa-Gambar Kontrastif (CLIP)

Gagasan utama CLIP adalah membandingkan perintah teks dengan sebuah gambar dan menentukan seberapa sesuai gambar tersebut dengan perintah itu.

![CLIP menggunakan encoder gambar dan teks yang terpisah untuk membandingkan representasi berpasangan](../../../../../translated_images/id/clip-arch.b3dbf20b4e8ed8be.webp)

> *Gambar dari [artikel blog CLIP OpenAI](https://openai.com/index/clip/)*

Model ini dilatih menggunakan gambar yang diperoleh dari Internet beserta keterangannya. Untuk setiap batch, kita mengambil N pasangan (gambar, teks), lalu mengubahnya menjadi representasi vektor I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Representasi tersebut kemudian dicocokkan satu sama lain. Fungsi loss didefinisikan untuk memaksimalkan kemiripan kosinus antara vektor yang berpasangan (mis. I<sub>i</sub> dan T<sub>i</sub>), serta meminimalkan kemiripan kosinus antara semua pasangan lainnya. Karena itulah pendekatan ini disebut **kontrastif**.

Model dan pustaka CLIP tersedia di [repositori GitHub OpenAI](https://github.com/openai/CLIP). Pendekatan ini dijelaskan dalam [artikel blog CLIP OpenAI](https://openai.com/index/clip/), dan secara lebih terperinci dalam makalah [Mempelajari Model Visual yang Dapat Ditransfer dari Supervisi Bahasa Alami](https://arxiv.org/pdf/2103.00020.pdf).

Setelah model ini menjalani prapelatihan, kita dapat memberinya gambar dan perintah teks untuk memperoleh skor kemiripan. Menerapkan softmax pada skor menghasilkan nilai relatif untuk kandidat yang diberikan, bukan probabilitas terkalibrasi bahwa suatu deskripsi benar. Skor dan prediksi bergantung pada perintah dan alternatif yang dipilih. CLIP dapat digunakan untuk beberapa tugas:

**Klasifikasi Gambar**

Misalkan kita perlu mengklasifikasikan gambar, misalnya menjadi kucing, anjing, dan manusia. Dalam hal ini, kita dapat memberikan sebuah gambar dan serangkaian perintah teks kepada model: "*gambar seekor kucing*", "*gambar seekor anjing*", "*gambar seorang manusia*". Pilih perintah dengan skor kemiripan tertinggi, sambil mengingat bahwa deskripsi yang tepat mungkin tidak termasuk dalam pilihan.

![Diagram CLIP yang sama: setiap gambar diberi skor terhadap setiap perintah teks dalam sebuah kisi; klasifikasi memilih skor tertinggi pada baris gambar tersebut](../../../../../translated_images/id/clip-class.3af42ef0b2b19369.webp)

> *Gambar dari [artikel blog CLIP OpenAI](https://openai.com/index/clip/)*

**Pencarian Gambar Berbasis Teks**

Kita juga dapat melakukan hal sebaliknya. Jika kita memiliki kumpulan gambar, kita dapat memberikan kumpulan tersebut dan sebuah perintah teks kepada model—model akan memberikan gambar yang paling mirip dengan perintah tersebut.

## ✍️ Contoh: [Menggunakan CLIP untuk Klasifikasi Gambar dan Pencarian Gambar](Clip.ipynb)

Buka [Clip.ipynb](Clip.ipynb) notebook untuk melihat CLIP beraksi.

## Pembuatan Gambar dengan VQGAN+CLIP

CLIP juga dapat digunakan untuk **pembuatan gambar** dari perintah teks. Untuk melakukannya, kita memerlukan sebuah **model generator** yang dapat menghasilkan gambar berdasarkan masukan vektor. Salah satu model tersebut disebut [VQGAN](https://compvis.github.io/taming-transformers/) (GAN Terkuantisasi Vektor).

Pendekatan VQGAN menggabungkan encoder dan decoder gambar konvolusional dengan **buku kode**, yang telah dipelajari, yakni kumpulan bagian gambar yang dapat digunakan kembali. Selama pelatihan, sebuah **diskriminator** berbasis patch membantu decoder menghasilkan detail yang realistis. Diskriminator adalah jaringan yang menilai apakah setiap patch gambar tampak nyata. Transformer autoregresif kemudian belajar memprediksi urutan entri buku kode, yang merupakan cara karya aslinya menghasilkan gambar baru. Pengoptimalan terpandu CLIP yang terpisah dapat menggunakan decoder tanpa mengambil sampel dari transformer tersebut.

Pelajari lebih lanjut tentang VQGAN di [Taming Transformers](https://compvis.github.io/taming-transformers/) situs web.

VQGAN maupun GAN konvensional tidak menjamin gambar yang koheren untuk setiap masukan. Panduan CLIP menyediakan cara untuk mengarahkan pembuatan gambar agar mendekati deskripsi teks, tetapi tidak menjamin hasilnya sesuai dengan deskripsi tersebut.

![Generator menghasilkan gambar yang dibandingkan CLIP dengan perintah teks; perbandingan tersebut memandu pengoptimalan](../../../../../translated_images/id/vqgan.5027fe05051dfa31.webp)

Untuk menghasilkan gambar yang sesuai dengan perintah teks, kita mulai dengan vektor enkode acak yang dimasukkan ke VQGAN untuk menghasilkan gambar. Kemudian CLIP digunakan untuk menghasilkan fungsi loss yang menunjukkan seberapa sesuai gambar tersebut dengan perintah teks. Tujuannya adalah meminimalkan loss ini dengan menggunakan propagasi balik untuk menyesuaikan parameter vektor masukan.

Sebuah pustaka yang mengimplementasikan VQGAN+CLIP adalah [Pixray](https://github.com/pixray/pixray). Cabang utamanya tidak berubah sejak 2022, jadi anggaplah ini sebagai contoh historis, bukan alat untuk mulai digunakan.

![Gambar yang dihasilkan oleh Pixray](../../../../../translated_images/id/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Gambar yang dihasilkan oleh Pixray](../../../../../translated_images/id/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Gambar yang dihasilkan oleh Pixray](../../../../../translated_images/id/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Gambar yang dihasilkan dari perintah *potret cat air jarak dekat seorang guru sastra muda laki-laki dengan sebuah buku* | Gambar yang dihasilkan dari perintah *potret cat minyak jarak dekat seorang guru ilmu komputer muda perempuan dengan sebuah komputer* | Gambar yang dihasilkan dari perintah *potret cat minyak jarak dekat seorang guru matematika laki-laki tua di depan papan tulis*

> Gambar dari **koleksi Artificial Teachers** oleh [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (sudah dihentikan) dan penggantinya

DALL·E adalah keluarga model teks-ke-gambar pertama dari OpenAI yang dikenal luas. Model ini **sudah dihentikan**, sehingga Anda tidak dapat menjalankannya sekarang. Namun, model ini tetap menarik untuk diketahui sebagai bagian dari sejarah, karena kedua versinya menggunakan dua gagasan yang berbeda.

* **DALL·E 1** ([pengumuman](https://openai.com/index/dall-e/)) adalah versi GPT-3 dengan 12 miliar parameter. Model ini membaca teks dan gambar sebagai satu aliran token, sehingga dapat melanjutkan perintah teks dengan token gambar.
* **DALL·E 2** ([pengumuman](https://openai.com/index/dall-e-2/)) menggunakan **model difusi** yang dipandu oleh embedding gambar CLIP, bukan satu aliran token. Model difusi dimulai dari derau acak lalu menghilangkannya secara bertahap. Lihat [deskripsi penelitian para penulis](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

Halaman OpenAI tentang [penghentian layanan](https://developers.openai.com/api/docs/deprecations) (diakses pada 2026-12-11) mencantumkan `dall-e-2` dan `dall-e-3` dengan tanggal penghentian pada 12 Mei 2026, serta merujuk ke panduan pembuatan gambarnya sebagai pengganti. Halaman [daftar model yang dijual langsung oleh Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (diakses pada 2026-12-11) tidak lagi mencantumkan model DALL·E apa pun. Kami tidak dapat memastikan kapan DALL·E 1 berhenti tersedia.

### Model teks-ke-gambar masa kini

Di Microsoft Foundry, model teks-ke-gambar kini terutama berasal dari dua keluarga: model **gpt-image** milik OpenAI dan model **MAI-Image** milik Microsoft. Halaman Learn di atas mencantumkan model gpt-image, sedangkan [lab model gambar MAI](../../4-ComputerVision/X1-MAIVision/README.md) opsional menggunakan API MAI-Image.

Apa perbedaannya dengan pendekatan tahun 2021 dan 2022? Difusi, gagasan di balik DALL·E 2, kini menjadi dasar umum bagi generator gambar, dan Microsoft menjelaskan bahwa MAI-Image 2.7 berbasis difusi dalam [kartu modelnya](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (PDF yang kami baca bertanggal November 2026). Kami tidak menemukan deskripsi arsitektur yang sebanding untuk model gpt-image, jadi kami tidak membuat klaim tentangnya. Dua perbedaan praktis lebih mudah dipastikan: model masa kini juga dapat **mengedit** gambar yang Anda berikan, dan Anda menggunakannya sebagai layanan terhosting dengan deployment Anda sendiri, bukan dengan menjalankan model sendiri.

Nama model dan tanggal dapat berubah dengan cepat, jadi tabel ini hanyalah gambaran pada saat ini, bukan rekomendasi. Periksa [jadwal penghentian model Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) sebelum menggunakan model apa pun.

**Model gambar per Desember 2026** (Microsoft Learn, diakses pada 2026-12-11)

| Model | Tahap | Tanggal penghentian |
|---|---|---|
| gpt-image-1 | Pratinjau | 2026-10-28 (sudah dihentikan) |
| gpt-image-1-mini | Ketersediaan umum | 2027-04-07 |
| gpt-image-1.5 | Ketersediaan umum | 2027-06-16 |
| gpt-image-2 | Ketersediaan umum | 2027-10-21 |
| gpt-image-2.5-flare | Ketersediaan umum | 2027-09-09 |
| gpt-image-2.5-sunburst | Ketersediaan umum | 2027-09-09 |
| MAI-Image-2.6 dan 2.6-Flash | Ketersediaan umum pada jadwal penghentian, Pratinjau pada halaman model | 2027-05-01 |
| MAI-Image-2.7 dan 2.7-Flash | Pratinjau | tidak tercantum |

Tanggal untuk API OpenAI sendiri dapat berbeda dari tanggal Azure. Misalnya, halaman penghentian layanan OpenAI mencantumkan `gpt-image-2` dengan tanggal penghentian pada 10 Februari 2027, lebih awal daripada tanggal Azure di atas. Selalu periksa platform yang akan Anda gunakan. Kami juga tidak dapat memastikan apakah setiap model terbuka untuk pengguna baru atau memerlukan pendaftaran; [halaman akses terbatas Microsoft](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) menyatakan bahwa pendaftaran hanya diperlukan untuk model yang ditandai sebagai akses terbatas.

### Teks-ke-video

Model juga dapat menghasilkan video pendek dari teks. Sora dari OpenAI adalah yang paling dikenal. Artikel bantuan [OpenAI](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (yang diakses pada 2026-12-11) menyatakan bahwa pengalaman web dan aplikasi Sora dihentikan pada 26 April 2026 dan API Sora pada 24 September 2026. Halaman penghentian layanan yang sama mencantumkan `sora-2` tanpa pengganti langsung. Namun, halaman model Microsoft Learn masih menjelaskan `sora-2` sebagai "dalam pratinjau" pada hari yang sama, dan kami tidak dapat memastikan tanggal penghentiannya di Azure. Karena sumber-sumber tersebut tidak sejalan, pelajaran ini tidak menggunakan atau merekomendasikan model video.

## Gambar dari 2023

Ketiga gambar ini dibuat pada Juni 2023 dengan DALL·E 2, yang kini sudah dihentikan. Gambar-gambar ini menunjukkan kemampuan generator gambar pada waktu itu; gunakan model terkini jika ingin mengulangi eksperimennya.

![Potret cat air jarak dekat seorang guru sastra muda laki-laki yang memegang buku](../../../../../translated_images/id/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Potret cat minyak jarak dekat seorang guru ilmu komputer muda perempuan dengan komputer](../../../../../translated_images/id/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Potret cat minyak seorang guru matematika laki-laki yang lebih tua, berdiri di depan papan tulis](../../../../../translated_images/id/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Juni 2023, DALL·E 2 (sudah dihentikan). Perintah: *potret cat air jarak dekat seorang guru sastra muda laki-laki dengan sebuah buku* | Juni 2023, DALL·E 2 (sudah dihentikan). Perintah: *potret cat minyak jarak dekat seorang guru ilmu komputer muda perempuan dengan sebuah komputer* | Juni 2023, DALL·E 2 (sudah dihentikan). Perintah: *potret cat minyak jarak dekat seorang guru matematika laki-laki tua di depan papan tulis*

Gambar yang dihasilkan dapat mencerminkan bias dalam data pelatihan atau memberikan gambaran yang keliru tentang orang dan detail. Evaluasi hasilnya sesuai tujuan penggunaan, beri tahu orang-orang ketika gambar dibuat oleh AI, dan jangan menganggap konten yang dihasilkan sebagai bukti.

## Mencoba model teks-ke-gambar terhosting

Jika Anda ingin membuat dan mengedit gambar dengan model terhosting terkini, lihat [lab model gambar MAI](../../4-ComputerVision/X1-MAIVision/README.md)opsional. Lab ini memerlukan akun Azure, mengenakan biaya untuk setiap gambar, dan diuji langsung pada satu model pada 2026-12-11.

## Referensi

* Makalah VQGAN: [Taming Transformers untuk Sintesis Gambar Resolusi Tinggi](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Makalah CLIP: [Mempelajari Model Visual yang Dapat Ditransfer dari Supervisi Bahasa Alami](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->