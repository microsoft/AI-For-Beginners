# Menyumbang kepada AI untuk Pemula

Terima kasih kerana membantu pelajar baharu. Anda boleh menambah baik pelajaran, membetulkan notebook, membaiki pautan atau menjadikan penerangan lebih jelas. Panduan ini menerangkan cara mencadangkan perubahan dan perkara yang dinilai oleh penyemak. Ejen pengekodan AI juga harus mengikuti [AGENTS.md](./AGENTS.md).

## Sebelum anda bermula

**Perjanjian Lesen Penyumbang (CLA).** Kebanyakan sumbangan memerlukan CLA yang menyatakan bahawa anda berhak memberikan kepada kami, dan memang memberikan kepada kami, hak untuk menggunakan sumbangan anda. Untuk butiran lanjut, lawati <https://cla.opensource.microsoft.com>. Apabila anda membuka pull request, bot akan menyemak sama ada anda perlu menandatangani perjanjian itu dan memberitahu anda tindakan yang perlu diambil. Anda hanya perlu menandatanganinya sekali untuk semua repositori yang menggunakan Microsoft CLA.

**Tata Kelakuan.** Projek ini mematuhi [Tata Kelakuan Sumber Terbuka Microsoft](./CODE_OF_CONDUCT.md). Hantarkan soalan atau kebimbangan kepada [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Soalan dan bantuan.** Lihat [SUPPORT.md](./SUPPORT.md). Laporkan kerentanan keselamatan secara sulit, seperti yang diterangkan dalam [SECURITY.md](./SECURITY.md) . Jangan buka isu awam mengenainya.

## Terjemahan dijana secara automatik

> **Jangan edit fail terjemahan.** Semua terjemahan disiapkan secara automatik oleh [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) daripada sumber bahasa Inggeris. Perubahan manual pada terjemahan tidak diterima dan penterjemah akan menulis ganti perubahan tersebut.

- Jangan tambah, edit, namakan semula atau padam apa-apa dalam `translations/`, `translated_images/` atau mana-mana folder lain yang bernama `translations`.
- Untuk membetulkan kesilapan yang terdapat dalam setiap bahasa, betulkan fail bahasa Inggeris dalam repositori ini. Terjemahan akan dikemas kini secara automatik.
- Untuk melaporkan masalah dalam satu bahasa, seperti ungkapan yang salah, pemformatan yang rosak atau teks yang tidak diterjemahkan, atau untuk meminta bahasa baharu, buka isu dalam [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Pull request yang mengubah fail terjemahan akan ditutup dengan rujukan kepada bahagian ini.

Maklumat lanjut terdapat dalam [dan lain-lain/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Perkara yang boleh disumbangkan

Sumbangan yang baik:

- Betulkan kesilapan taip, tatabahasa serta pautan yang rosak atau telah dialihkan.
- Baiki kod yang tidak lagi berjalan kerana pustaka telah berubah, model telah dihentikan atau set data telah dialihkan.
- Terangkan konsep dengan lebih jelas, atau tambahkan teks alt, teks pautan yang deskriptif dan kapsyen.
- Usahakan topik daripada senarai "Mencari Sumbangan" dalam [dan lain-lain/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Sila buka isu dan tunggu balasan daripada penyelenggara sebelum anda mula mengusahakan pelajaran atau projek baharu, kebergantungan atau alat baharu, perubahan pada tapak, binaan atau CI, atau penulisan semula yang merangkumi beberapa pelajaran.

## Garis panduan

### Pastikan perubahan kecil dan jelaskan sebabnya

Buat satu perubahan logik bagi setiap pull request. Nyatakan perkara yang diubah dan sebabnya ("pautan memaparkan ralat 404", "notebook gagal dijalankan dengan Keras semasa"). Penyemak membaca perihalan terlebih dahulu. Pautkan isu yang berkaitan dengannya.

### Pastikan kod dapat dijalankan

Jalankan setiap notebook atau skrip yang anda ubah dari awal hingga akhir dalam persekitaran baharu, dan nyatakan dalam pull request perkara yang anda jalankan. Gunakan Python 3.11 atau 3.12 (lihat [troubleshoot.md](./troubleshoot.md)). Labelkan setiap semakan `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` atau `NOT RUN`, namakan perintah dan persekitarannya, dan jangan anggap ujian ringkas sebagai ujian penuh. [AGENTS.md](./AGENTS.md) mentakrifkan label, manakala [dan lain-lain/notebook-tests](./etc/notebook-tests/README.md) boleh menjalankan notebook dan menyimpan buktinya.

### Gunakan model semasa yang disokong

Setiap model yang diminta oleh contoh, latihan atau makmal untuk digunakan oleh pelajar mestilah tidak ditamatkan sokongannya, dihentikan, legasi atau dalam pratonton. Sebaik-baiknya, ketersediaannya yang telah diterbitkan masih berbaki sekurang-kurangnya enam bulan.

Jika anda menemui model yang sokongannya telah ditamatkan, gantikannya. Kemudian jalankan semula dan baiki setiap contoh kod serta latihan yang menggunakannya, dan kemas kini teks, output, tangkapan skrin serta soalan kuiz yang menyebutnya. Jalankan [model preflight](./etc/model-preflight/README.md) dan tampalkan rekodnya ke dalam pull request. Sebutan yang bersifat sejarah, seperti "GPT-3 muncul pada tahun 2020", kekalkan nama asalnya. Peraturan penuh terdapat dalam [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Tetapkan dan segerakkan kebergantungan

Tetapkan pakej kepada versi tepat dalam pendaftaran awam (PyPI dan npm). Pastikan `requirements.txt` dan `.devcontainer/requirements.txt` serupa sepenuhnya. Binder mempunyai `binder/requirements.txt`tersendiri. Jelaskan sebarang kebergantungan baharu dalam pull request, dan jangan sekali-kali masukkan kelayakan atau URL sumber pakej peribadi ke dalam komit.

### Kuiz

Edit sumber kuiz bahasa Inggeris, `etc/quiz-src/questions-en.txt`. Jangan edit JSON yang dijana dalam `etc/quiz-app/src/assets/translations/`. Nyatakan dalam pull request bahawa sumber kuiz telah berubah supaya penyelenggara boleh menjana semula JSON tersebut. Sebelum anda mengubah aplikasi kuiz, jalankan `npm run lint` dalam `etc/quiz-app`.

### Pautan, imej dan kebolehcapaian

Gunakan pautan relatif dalam repositori dan teks pautan yang deskriptif. Pastikan setiap pautan yang anda tambah atau kekalkan masih boleh dicapai. Berikan teks alt pada setiap imej yang menerangkan perkara yang ditunjukkannya.

### Tiada rahsia atau data peribadi

Jangan masukkan kunci, token, titik akhir, data peribadi atau URL sumber pakej peribadi ke dalam komit, dan pastikan output notebook juga tidak mengandungi perkara tersebut.

## Senarai semak pull request

Templat [pull request](./.github/PULL_REQUEST_TEMPLATE.md) mengandungi senarai yang sama.

- [ ] Satu perubahan logik, dan perihalannya menjelaskan sebabnya.
- [ ] Fail bahasa Inggeris sahaja. Tiada perubahan dalam `translations/`, `translated_images/` atau mana-mana folder lain yang bernama `translations`.
- [ ] Saya menjalankan setiap notebook atau skrip yang saya ubah, dan saya menyatakan perkara yang dijalankan dan yang tidak.
- [ ] Setiap model dalam contoh yang diubah ialah model semasa. Jika saya menggantikan model, saya menjalankan semula semua perkara yang menggunakannya dan melampirkan rekod preflight.
- [ ] Pautan berfungsi dan imej mempunyai teks alt.
- [ ] Kebergantungan ditetapkan versinya, dan kedua-dua fail keperluan sepadan.
- [ ] Tiada rahsia, titik akhir atau data peribadi.
- [ ] Saya menambah satu baris pada [changelog.md](./changelog.md) jika pelajar akan menyedari perubahan itu.

## Skop editorial dan produk pihak ketiga

Kursus ini mengajar idea, bukan produk. Sesuatu pelajaran menamakan alat, pustaka, model atau perkhidmatan apabila hal itu membantu pelajar memahami konsep atau menyiapkan latihan, dan memautkan dokumentasi rasmi. Pull request yang mempromosikan produk, perkhidmatan, kursus, surat berita atau projek peribadi yang tidak diperlukan oleh sesuatu pelajaran adalah di luar skop, melainkan penyelenggara telah bersetuju dengannya terlebih dahulu dalam isu. Jangan tambah pautan afiliasi atau penjejakan.

## Semakan dan pemeriksaan automatik

Penyelenggara menyemak setiap pull request. Pemeriksaan automatik termasuk CodeQL, imbasan keselamatan notebook serta ujian keselamatan dan pelayar untuk aplikasi kuiz. Dependabot mencadangkan kemas kini kebergantungan. Perubahan dalam `.github/`, dan pada `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` serta `CODE_OF_CONDUCT.md`, sentiasa memerlukan semakan penyelenggara.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->