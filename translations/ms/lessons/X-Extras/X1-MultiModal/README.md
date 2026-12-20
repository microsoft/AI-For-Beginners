# Rangkaian Pelbagai Modal

Selepas kejayaan model transformer dalam menyelesaikan tugasan NLP, seni bina yang serupa telah digunakan dalam penglihatan komputer. Model multimodal menggabungkan pelbagai jenis data, seperti imej dan teks. Pelajaran ini memperkenalkan CLIP, yang memadankan imej dengan teks, kemudian penjana yang menghasilkan imej daripada teks: DALL·E (model yang telah dihentikan, dikekalkan sebagai rekod sejarah) serta model teks-ke-imej terhos yang menggantikannya.

## Prapelatihan Kontrastif Bahasa–Imej (CLIP)

Idea utama CLIP adalah untuk membandingkan gesaan teks dengan imej dan menentukan sejauh mana imej itu sepadan dengan gesaan tersebut.

![CLIP menggunakan pengekod imej dan teks yang berasingan untuk membandingkan perwakilan berpasangan](../../../../../translated_images/ms/clip-arch.b3dbf20b4e8ed8be.webp)

> *Imej daripada [catatan blog CLIP OpenAI](https://openai.com/index/clip/)*

Model ini dilatih dengan imej yang diperoleh daripada Internet berserta kapsyennya. Bagi setiap kelompok, kita mengambil N pasangan (imej, teks), lalu menukarkannya kepada beberapa perwakilan vektor I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Perwakilan itu kemudiannya dipadankan antara satu sama lain. Fungsi kehilangan ditakrifkan untuk memaksimumkan persamaan kosinus antara vektor yang sepadan dengan satu pasangan (cth. I<sub>i</sub> dan T<sub>i</sub>), serta meminimumkan persamaan kosinus antara semua pasangan yang lain. Itulah sebabnya pendekatan ini dipanggil **kontrastif**.

Model dan pustaka CLIP tersedia daripada [repositori GitHub OpenAI](https://github.com/openai/CLIP). Pendekatan ini dihuraikan dalam [catatan blog CLIP OpenAI](https://openai.com/index/clip/), dan dengan lebih terperinci dalam makalah [Mempelajari Model Visual Boleh Pindah daripada Penyeliaan Bahasa Semula Jadi](https://arxiv.org/pdf/2103.00020.pdf).

Setelah model ini diprapelatih, kita boleh memberikannya imej dan gesaan teks untuk mendapatkan skor keserupaan. Penggunaan softmax pada skor menghasilkan nilai relatif bagi pilihan yang diberikan, bukannya kebarangkalian terkalibrasi bahawa sesuatu perihalan itu benar. Skor dan ramalan bergantung pada gesaan serta pilihan alternatif yang dipilih. CLIP boleh digunakan untuk beberapa tugasan:

**Pengelasan Imej**

Katakan kita perlu mengelaskan imej kepada kategori seperti kucing, anjing dan manusia. Dalam hal ini, kita boleh memberikan imej dan beberapa gesaan teks kepada model: "*gambar seekor kucing*", "*gambar seekor anjing*", "*gambar seorang manusia*". Pilih gesaan dengan skor keserupaan tertinggi, sambil mengingati bahawa perihalan yang betul mungkin tiada dalam pilihan yang diberikan.

![Rajah CLIP yang sama: setiap imej diberi skor berbanding setiap gesaan teks dalam grid; pengelasan memilih skor tertinggi dalam baris imej berkenaan](../../../../../translated_images/ms/clip-class.3af42ef0b2b19369.webp)

> *Imej daripada [catatan blog CLIP OpenAI](https://openai.com/index/clip/)*

**Carian Imej Berasaskan Teks**

Kita juga boleh melakukan perkara sebaliknya. Jika kita mempunyai koleksi imej, kita boleh memberikan koleksi itu kepada model bersama satu gesaan teks — model akan memberikan imej yang paling serupa dengan gesaan tersebut.

## ✍️ Contoh: [Menggunakan CLIP untuk Pengelasan dan Carian Imej](Clip.ipynb)

Buka [Clip.ipynb](Clip.ipynb) notebook untuk melihat CLIP beraksi.

## Penjanaan Imej dengan VQGAN+CLIP

CLIP juga boleh digunakan untuk **penjanaan imej** daripada gesaan teks. Untuk melakukannya, kita memerlukan model **penjana** yang boleh menjana imej berdasarkan input vektor. Salah satu model sedemikian dipanggil [VQGAN](https://compvis.github.io/taming-transformers/) (GAN Terkuantum Vektor).

Pendekatan VQGAN menggabungkan pengekod dan penyahkod imej konvolusi dengan **buku kod**, yang dipelajari, iaitu koleksi bahagian imej yang boleh digunakan semula. Semasa latihan, **diskriminator** berasaskan petak membantu penyahkod menghasilkan perincian yang realistik. Diskriminator ialah rangkaian yang menilai sama ada setiap petak imej kelihatan nyata. Transformer autoregresif kemudiannya belajar meramalkan jujukan entri buku kod, iaitu cara karya asal menjana imej baharu. Pengoptimuman berasingan berpandukan CLIP boleh menggunakan penyahkod tanpa membuat pensampelan daripada transformer itu.

Ketahui lebih lanjut tentang VQGAN di [Taming Transformers](https://compvis.github.io/taming-transformers/) laman web.

VQGAN mahupun GAN konvensional tidak menjamin imej yang koheren bagi setiap input. Panduan CLIP membolehkan penjanaan diarahkan agar menghampiri perihalan teks, tetapi tidak menjamin hasilnya sepadan dengan perihalan tersebut.

![Penjana menghasilkan imej yang dibandingkan oleh CLIP dengan gesaan teks; perbandingan itu memandu pengoptimuman](../../../../../translated_images/ms/vqgan.5027fe05051dfa31.webp)

Untuk menjana imej yang sepadan dengan gesaan teks, kita bermula dengan vektor pengekodan rawak yang dihantar melalui VQGAN untuk menghasilkan imej. Kemudian CLIP digunakan untuk menghasilkan fungsi kehilangan yang menunjukkan sejauh mana imej itu sepadan dengan gesaan teks. Matlamatnya ialah meminimumkan kehilangan ini dengan menggunakan perambatan balik untuk melaraskan parameter vektor input.

Pustaka yang melaksanakan VQGAN+CLIP ialah [Pixray](https://github.com/pixray/pixray). Cabang utamanya tidak berubah sejak 2022, jadi anggaplah ia sebagai contoh sejarah dan bukannya alat untuk mula digunakan.

![Imej yang dihasilkan oleh Pixray](../../../../../translated_images/ms/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Imej yang dihasilkan oleh Pixray](../../../../../translated_images/ms/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Imej yang dihasilkan oleh Pixray](../../../../../translated_images/ms/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Imej dijana daripada gesaan *potret cat air jarak dekat seorang guru sastera lelaki muda dengan sebuah buku* | Imej dijana daripada gesaan *potret cat minyak jarak dekat seorang guru sains komputer wanita muda dengan sebuah komputer* | Imej dijana daripada gesaan *potret cat minyak jarak dekat seorang guru matematik lelaki tua di hadapan papan hitam*

> Imej daripada koleksi **Guru Buatan** oleh [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (telah dihentikan) dan perkara yang menggantikannya

DALL·E ialah keluarga teks-ke-imej OpenAI yang pertama mendapat pengiktirafan meluas. Model ini **telah dihentikan**, jadi anda tidak boleh menjalankannya hari ini. Namun, model ini masih wajar diketahui sebagai sebahagian daripada sejarah kerana kedua-dua versinya menggunakan dua idea yang berbeza.

* **DALL·E 1** ([pengumuman](https://openai.com/index/dall-e/)) ialah versi GPT-3 dengan 12 bilion parameter. Model ini membaca teks dan imej sebagai satu jujukan token, jadi ia boleh menyambung gesaan teks dengan token imej.
* **DALL·E 2** ([pengumuman](https://openai.com/index/dall-e-2/)) menggunakan **model resapan** yang dipandu oleh pembenaman imej CLIP dan bukannya satu jujukan token. Model resapan bermula daripada hingar rawak dan menyingkirkannya secara beransur-ansur. Lihat [huraian penyelidikan pengarang](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

Halaman [penamatan OpenAI](https://developers.openai.com/api/docs/deprecations) (dibaca pada 2026-12-11) menyenaraikan `dall-e-2` dan `dall-e-3` dengan tarikh penutupan 12 Mei 2026 serta merujuk kepada panduan penjanaan imejnya sebagai pengganti. Senarai model yang dijual secara langsung oleh Azure di Microsoft Learn [senarai model](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (dibaca pada 2026-12-11) tidak lagi menyenaraikan sebarang model DALL·E. Kami tidak dapat mengesahkan bila DALL·E 1 tidak lagi tersedia.

### Model teks-ke-imej masa kini

Dalam Microsoft Foundry, model teks-ke-imej kini kebanyakannya datang daripada dua keluarga: model **gpt-image** OpenAI dan model **MAI-Image** Microsoft. Halaman Learn di atas menyenaraikan model gpt-image, manakala [makmal model imej MAI](../../4-ComputerVision/X1-MAIVision/README.md) pilihan menggunakan API MAI-Image.

Apakah perbezaannya berbanding pendekatan 2021 dan 2022? Resapan, idea di sebalik DALL·E 2, kini menjadi asas lazim bagi penjana imej, dan Microsoft menyifatkan MAI-Image 2.7 sebagai berasaskan resapan dalam [kad modelnya](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (PDF yang kami baca bertarikh November 2026). Kami tidak menemui huraian seni bina yang setanding bagi model gpt-image, jadi kami tidak membuat dakwaan tentangnya. Dua perbezaan praktikal lebih mudah disahkan: model semasa juga boleh **menyunting** imej yang anda berikan, dan anda menggunakannya sebagai perkhidmatan terhos dengan penggunaan anda sendiri, bukannya menjalankan model itu sendiri.

Nama dan tarikh model berubah dengan cepat, jadi jadual ini hanyalah gambaran pada satu masa dan bukannya saranan. Semak [jadual penamatan model Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) sebelum menggunakan mana-mana model.

**Model imej setakat Disember 2026** (Microsoft Learn, dibaca pada 2026-12-11)

| Model | Peringkat | Tarikh penamatan |
|---|---|---|
| gpt-image-1 | Pratonton | 2026-10-28 (telah ditamatkan) |
| gpt-image-1-mini | GA | 2027-04-07 |
| gpt-image-1.5 | GA | 2027-06-16 |
| gpt-image-2 | GA | 2027-10-21 |
| gpt-image-2.5-flare | GA | 2027-09-09 |
| gpt-image-2.5-sunburst | GA | 2027-09-09 |
| MAI-Image-2.6 dan 2.6-Flash | GA dalam jadual penamatan, Pratonton pada halaman model | 2027-05-01 |
| MAI-Image-2.7 dan 2.7-Flash | Pratonton | tidak disenaraikan |

Tarikh bagi API OpenAI sendiri mungkin berbeza daripada tarikh Azure. Sebagai contoh, halaman penamatan OpenAI menyenaraikan `gpt-image-2` dengan tarikh penutupan 10 Februari 2027, lebih awal daripada tarikh Azure di atas. Sentiasa semak platform yang akan anda gunakan. Kami juga tidak dapat mengesahkan sama ada setiap model terbuka kepada pengguna baharu atau memerlukan pendaftaran; halaman akses terhad Microsoft [halaman akses terhad](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) menyatakan bahawa pendaftaran hanya diperlukan untuk model yang ditandakan sebagai akses terhad.

### Teks-ke-video

Model juga boleh menjana video pendek daripada teks. Sora daripada OpenAI ialah model yang paling dikenali. Artikel bantuan OpenAI [artikel bantuan](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (dibaca pada 2026-12-11) menyatakan bahawa pengalaman web dan aplikasi Sora dihentikan pada 26 April 2026, manakala API Sora dihentikan pada 24 September 2026. Halaman penamatan yang sama menyenaraikan `sora-2` tanpa pengganti yang setara secara langsung. Namun, halaman model Microsoft Learn masih menyifatkan `sora-2` sebagai “dalam pratonton” pada hari yang sama, dan kami tidak dapat mengesahkan tarikh penutupannya di Azure. Oleh sebab sumber-sumber tersebut bercanggah, pelajaran ini tidak menggunakan atau mengesyorkan model video.

## Imej dari 2023

Ketiga-tiga imej ini dihasilkan pada Jun 2023 menggunakan DALL·E 2, yang kini telah dihentikan. Imej-imej ini menunjukkan keupayaan penjana imej pada masa itu; gunakan model semasa jika anda ingin mengulangi eksperimen tersebut.

![Potret cat air jarak dekat seorang guru sastera lelaki muda yang memegang buku](../../../../../translated_images/ms/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Potret cat minyak jarak dekat seorang guru sains komputer wanita muda dengan komputer](../../../../../translated_images/ms/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Potret cat minyak seorang guru matematik lelaki lebih berusia yang berdiri di hadapan papan hitam](../../../../../translated_images/ms/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Jun 2023, DALL·E 2 (telah dihentikan). Gesaan: *potret cat air jarak dekat seorang guru sastera lelaki muda dengan sebuah buku* | Jun 2023, DALL·E 2 (telah dihentikan). Gesaan: *potret cat minyak jarak dekat seorang guru sains komputer wanita muda dengan sebuah komputer* | Jun 2023, DALL·E 2 (telah dihentikan). Gesaan: *potret cat minyak jarak dekat seorang guru matematik lelaki tua di hadapan papan hitam*

Imej yang dijana mungkin mencerminkan bias dalam data latihan atau memberikan gambaran yang salah tentang orang dan butiran. Nilai hasilnya berdasarkan tujuan penggunaan, maklumkan kepada orang ramai apabila imej dijana AI, dan jangan anggap kandungan yang dijana sebagai bukti.

## Mencuba model teks-ke-imej terhos

Jika anda ingin menjana dan menyunting imej menggunakan model terhos semasa, lihat [makmal model imej MAI](../../4-ComputerVision/X1-MAIVision/README.md)pilihan. Makmal ini memerlukan akaun Azure, mengenakan bayaran bagi setiap imej dan telah diuji secara langsung menggunakan satu model pada 2026-12-11.

## Rujukan

* Makalah VQGAN: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Makalah CLIP: [Mempelajari Model Visual Boleh Pindah daripada Penyeliaan Bahasa Semula Jadi](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->