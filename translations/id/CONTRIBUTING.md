# Berkontribusi pada AI for Beginners

Terima kasih telah membantu para pelajar baru. Anda dapat menyempurnakan pelajaran, memperbaiki notebook, memperbaiki tautan, atau membuat penjelasan lebih jelas. Panduan ini menjelaskan cara mengusulkan perubahan dan hal-hal yang diperhatikan peninjau. Agen pengodean AI juga harus mengikuti [AGENTS.md](./AGENTS.md).

## Sebelum memulai

**Perjanjian Lisensi Kontributor (CLA).** Sebagian besar kontribusi memerlukan CLA yang menyatakan bahwa Anda berhak memberikan kepada kami, dan memang memberikan kepada kami, hak untuk menggunakan kontribusi Anda. Untuk detailnya, kunjungi <https://cla.opensource.microsoft.com>. Saat Anda membuka pull request, bot akan memeriksa apakah Anda perlu menandatanganinya dan memberi tahu tindakan yang perlu dilakukan. Anda cukup menandatanganinya sekali untuk semua repositori yang menggunakan CLA Microsoft.

**Kode Etik.** Proyek ini mengikuti [Kode Etik Sumber Terbuka Microsoft](./CODE_OF_CONDUCT.md). Kirim pertanyaan atau masalah ke [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Pertanyaan dan bantuan.** Lihat [SUPPORT.md](./SUPPORT.md). Laporkan kerentanan keamanan secara pribadi, sebagaimana dijelaskan dalam [SECURITY.md](./SECURITY.md) . Jangan membuat issue publik untuk itu.

## Terjemahan dibuat secara otomatis

> **Jangan mengedit file terjemahan.** Semua terjemahan diselesaikan secara otomatis oleh [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) dari sumber berbahasa Inggris. Perubahan manual pada terjemahan tidak diterima, dan penerjemah akan menimpanya.

- Jangan menambahkan, mengedit, mengganti nama, atau menghapus apa pun di `translations/`, `translated_images/` atau folder lain yang bernama `translations`.
- Untuk memperbaiki kesalahan yang muncul dalam setiap bahasa, perbaiki file berbahasa Inggris di repositori ini. Terjemahan akan diperbarui secara otomatis.
- Untuk melaporkan masalah dalam satu bahasa, seperti pilihan kata yang salah, pemformatan yang rusak, atau teks yang belum diterjemahkan, atau untuk meminta bahasa baru, buka issue di [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Pull request yang mengubah file terjemahan akan ditutup dengan rujukan ke bagian ini.

Detail selengkapnya ada di [dll./TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Apa yang dapat dikontribusikan

Kontribusi yang bermanfaat:

- Perbaiki salah ketik, tata bahasa, serta tautan yang rusak atau berpindah.
- Perbaiki kode yang tidak lagi berjalan karena perubahan pustaka, model yang dihentikan, atau dataset yang dipindahkan.
- Jelaskan konsep dengan lebih jelas, atau tambahkan teks alternatif, teks tautan deskriptif, dan takarir.
- Kerjakan topik dari daftar "Looking for Contributions" di [dll./CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Silakan buka issue dan tunggu balasan dari pengelola sebelum mulai mengerjakan pelajaran atau proyek baru, dependensi atau alat baru, perubahan pada situs, build, atau CI, maupun penulisan ulang yang mencakup beberapa pelajaran.

## Panduan

### Buat perubahan kecil dan jelaskan alasannya

Buat satu perubahan logis untuk setiap pull request. Jelaskan apa yang berubah dan alasannya ("tautan menghasilkan 404", "notebook gagal dijalankan dengan Keras saat ini"). Peninjau membaca deskripsi terlebih dahulu. Tautkan issue terkait.

### Pastikan kode dapat dijalankan

Jalankan setiap notebook atau skrip yang Anda ubah dari awal hingga akhir di lingkungan baru, dan sebutkan dalam pull request apa yang Anda jalankan. Gunakan Python 3.11 atau 3.12 (lihat [troubleshoot.md](./troubleshoot.md)). Beri label pada setiap pemeriksaan `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` atau `NOT RUN`, sebutkan perintah dan lingkungannya, dan jangan menyebut uji singkat sebagai pengujian penuh. [AGENTS.md](./AGENTS.md) menentukan label-label tersebut, dan [dll./notebook-tests](./etc/notebook-tests/README.md) dapat menjalankan notebook dan menyimpan buktinya.

### Gunakan model yang masih didukung dan terkini

Setiap model yang diminta untuk digunakan oleh pelajar dalam contoh, latihan, atau lab tidak boleh berstatus deprecated, dihentikan, legacy, atau masih dalam pratinjau. Idealnya, masa ketersediaannya yang telah diumumkan masih tersisa setidaknya enam bulan.

Jika Anda menemukan model yang berstatus deprecated, gantilah. Kemudian jalankan ulang dan perbaiki setiap contoh kode dan latihan yang menggunakannya, serta perbarui teks, keluaran, tangkapan layar, dan pertanyaan kuis yang menyebutkannya. Jalankan [model preflight](./etc/model-preflight/README.md) dan tempelkan catatannya ke dalam pull request. Penyebutan dalam konteks sejarah, seperti "GPT-3 muncul pada 2020", tetap menggunakan nama aslinya. Aturan lengkapnya ada di [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Tetapkan versi dan sinkronkan dependensi

Tetapkan versi paket secara persis di registri publik (PyPI dan npm). Pastikan `requirements.txt` dan `.devcontainer/requirements.txt` identik. Binder memiliki `binder/requirements.txt`sendiri. Jelaskan setiap dependensi baru dalam pull request, dan jangan pernah melakukan commit kredensial atau URL sumber paket privat.

### Kuis

Edit sumber kuis berbahasa Inggris, `etc/quiz-src/questions-en.txt`. Jangan edit JSON yang dibuat di `etc/quiz-app/src/assets/translations/`. Sebutkan dalam pull request bahwa sumber kuis berubah agar pengelola dapat membuat ulang JSON. Sebelum mengubah aplikasi kuis, jalankan `npm run lint` di `etc/quiz-app`.

### Tautan, gambar, dan aksesibilitas

Gunakan tautan relatif di dalam repositori dan teks tautan yang deskriptif. Pastikan setiap tautan yang Anda tambahkan atau pertahankan masih dapat dibuka. Berikan setiap gambar teks alternatif yang menjelaskan isinya.

### Jangan sertakan rahasia atau data pribadi

Jangan melakukan commit kunci, token, endpoint, data pribadi, atau URL sumber paket privat, dan pastikan keluaran notebook juga tidak memuatnya.

## Daftar periksa pull request

Templat [pull request](./.github/PULL_REQUEST_TEMPLATE.md) memuat daftar yang sama.

- [ ] Satu perubahan logis, dan deskripsi menjelaskan alasannya.
- [ ] Hanya file berbahasa Inggris. Tidak ada perubahan di `translations/`, `translated_images/` atau folder lain yang bernama `translations`.
- [ ] Saya menjalankan setiap notebook atau skrip yang saya ubah, dan menyebutkan apa yang dijalankan serta apa yang tidak.
- [ ] Setiap model dalam contoh yang diubah masih terkini. Jika saya mengganti model, saya menjalankan ulang semua hal yang menggunakannya dan melampirkan catatan preflight.
- [ ] Tautan berfungsi dan gambar memiliki teks alternatif.
- [ ] Versi dependensi ditetapkan, dan kedua file requirements cocok.
- [ ] Tidak ada rahasia, endpoint, atau data pribadi.
- [ ] Saya menambahkan satu baris ke [changelog.md](./changelog.md) jika pelajar akan menyadari perubahan tersebut.

## Cakupan editorial dan produk pihak ketiga

Kursus ini mengajarkan gagasan, bukan produk. Pelajaran menyebutkan alat, pustaka, model, atau layanan ketika hal itu membantu pelajar memahami konsep atau menyelesaikan latihan, dan menyertakan tautan ke dokumentasi resmi. Pull request yang mempromosikan produk, layanan, kursus, buletin, atau proyek pribadi yang tidak diperlukan dalam pelajaran berada di luar cakupan, kecuali pengelola telah menyetujuinya terlebih dahulu melalui issue. Jangan menambahkan tautan afiliasi atau pelacakan.

## Peninjauan dan pemeriksaan otomatis

Pengelola meninjau setiap pull request. Pemeriksaan otomatis mencakup CodeQL, pemindaian keamanan notebook, serta pengujian keamanan dan browser untuk aplikasi kuis. Dependabot mengusulkan pembaruan dependensi. Perubahan di `.github/`, dan pada `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` serta `CODE_OF_CONDUCT.md`, selalu memerlukan peninjauan pengelola.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->