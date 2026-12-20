# Panduan Pemecahan Masalah AI-For-Beginners

Panduan ini membantu Anda mengatasi masalah umum yang ditemui saat menggunakan atau berkontribusi pada [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) repositori. Setiap masalah mencakup latar belakang, gejala, penjelasan, dan solusi langkah demi langkah.

---

## Daftar Isi

- [Masalah Umum](#general-issues)
- [Masalah Instalasi](#installation-issues)
- [Masalah Konfigurasi](#configuration-issues)
- [Menjalankan Notebook](#running-notebooks)
- [Masalah Performa](#performance-problems)
- [Masalah Situs Web Buku Teks](#textbook-website-problems)
- [Masalah Kontribusi](#contributing-issues)
- [FAQ](#faq)
- [Mendapatkan Bantuan](#getting-help)

---

## Masalah Umum

### 1. Repositori Tidak Berhasil Dikloning

**Latar Belakang:** Kloning memungkinkan Anda menyalin repositori ke komputer Anda.

**Gejala:**
- Kesalahan: `fatal: repository not found`
- Kesalahan: `Permission denied (publickey)`

**Kemungkinan Penyebab:**
- URL repositori salah
- Izin tidak memadai
- Kunci SSH belum dikonfigurasi

**Solusi:**
1. **Periksa URL repositori.**  
   Gunakan URL HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Beralih ke HTTPS jika SSH gagal.**  
   Jika Anda melihat `Permission denied (publickey)`, gunakan tautan HTTPS di atas alih-alih SSH.
3. **Konfigurasikan kunci SSH (opsional).**  
   Jika Anda ingin menggunakan SSH, ikuti [panduan SSH GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Masalah Instalasi

### 2. Masalah Lingkungan Python

**Latar Belakang:** Repositori ini bergantung pada Python dan berbagai pustaka.

**Gejala:**
- Kesalahan: `ModuleNotFoundError: No module named '<package>'`
- Kesalahan impor saat menjalankan skrip atau notebook

**Kemungkinan Penyebab:**
- Dependensi belum diinstal
- Versi Python yang salah

**Solusi:**
1. **Siapkan lingkungan virtual.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Instal dependensi.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Periksa versi Python.**  
   Gunakan Python 3.11 atau 3.12. Keras 3.15 dan Transformers 5.27 memerlukan Python 3.11 atau yang lebih baru. Versi NumPy 1.26, SciPy 1.13, dan pandas 2.2.2 yang ditetapkan untuk kursus ini tidak menyediakan paket siap pakai untuk Python 3.13 atau yang lebih baru, meskipun rilis TensorFlow yang lebih baru mendukungnya.
   ```bash
   python --version
   ```

### 3. Jupyter Belum Diinstal

**Latar Belakang:** Notebook merupakan sumber belajar utama.

**Gejala:**
- Kesalahan: `jupyter: command not found`
- Notebook gagal dijalankan

**Kemungkinan Penyebab:**
- Jupyter belum diinstal

**Solusi:**
1. **Instal Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   atau, jika menggunakan Anaconda:
   ```bash
   conda install notebook
   ```
2. **Jalankan Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Konflik Versi Dependensi

**Latar Belakang:** Proyek dapat bermasalah jika versi paket tidak cocok.

**Gejala:**
- Kesalahan atau peringatan tentang versi yang tidak kompatibel

**Kemungkinan Penyebab:**
- Paket Python lama atau saling bertentangan

**Solusi:**
1. **Instal di lingkungan yang bersih.**  
   Hapus venv lama/conda dan buat lingkungan baru.
2. **Gunakan versi yang tepat.**  
   Selalu jalankan:
   ```bash
   pip install -r requirements.txt
   ```
   Jika cara ini gagal, instal paket yang hilang secara manual seperti yang dijelaskan di README.
3. **`No module named 'importlib_resources'` saat notebook memanggil `tfds.load`.**
   `tensorflow-datasets` mengimpor paket ini, tetapi hanya mencantumkannya untuk Python versi di bawah 3.9. Persyaratan TensorFlow untuk kursus yang diperbarui dan NLP sama-sama mencantumkannya. Instal ulang persyaratan tersebut atau jalankan:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` saat Anda mengimpor `tensorflow_datasets`.**
   Lingkungan kursus yang lebih lama menggunakan TensorFlow 2.17, yang mempertahankan protobuf di bawah versi 5 dan bertentangan dengan metadata TensorFlow Datasets yang lebih baru. Buat lingkungan baru dengan `requirements.txt`, alih-alih hanya meningkatkan versi protobuf. TensorFlow kini tetap di versi 2.21 agar sesuai dengan Binder `tensorflow-text==2.21.1`; persyaratan NLP yang terpisah juga mempertahankan `tf-keras` di versi 2.21. Jangan perbarui salah satunya ke versi 2.22 secara terpisah.
5. **`ValueError: NoneType copy mode not allowed` saat menyimpan model Keras.**
   Keras 3.16 meneruskan `copy=None` ke NumPy saat menyimpan bobot, tetapi NumPy 1.26 yang digunakan kursus ini tidak mendukung nilai argumen tersebut. Persyaratan menetapkan Keras 3.15, yang dapat menyimpan dan memuat ulang model dengan NumPy 1.26. Instal ulang persyaratan yang telah diperbarui, alih-alih mengubah NumPy di lingkungan kursus yang sudah ada.

---

## Masalah Konfigurasi

### 5. Variabel Lingkungan Belum Ditetapkan

**Latar Belakang:** Beberapa modul mungkin memerlukan kunci, token, atau pengaturan konfigurasi.

**Gejala:**
- Kesalahan: `KeyError` atau peringatan tentang konfigurasi yang belum ditetapkan

**Kemungkinan Penyebab:**
- Variabel lingkungan yang diperlukan belum ditetapkan

**Solusi:**
1. **Periksa keberadaan file `.env.example` atau file serupa.**
2. **Buat file `.env` dan isi nilai yang diperlukan.**
3. **Muat ulang terminal atau IDE setelah menetapkan variabel lingkungan.**

---

## Menjalankan Notebook

### 6. Notebook Tidak Bisa Dibuka atau Dijalankan

**Latar Belakang:** Notebook Jupyter memerlukan penyiapan yang tepat.

**Gejala:**
- Notebook gagal dijalankan
- Peramban tidak terbuka secara otomatis

**Kemungkinan Penyebab:**
- Jupyter belum diinstal
- Masalah konfigurasi peramban

**Solusi:**
1. **Instal Jupyter (lihat bagian Masalah Instalasi di atas).**
2. **Buka notebook secara manual.**
   - Salin URL dari terminal (misalnya, `http://localhost:8888/?token=...`) lalu tempelkan ke peramban Anda.

### 7. Kernel Macet atau Membeku

**Latar Belakang:** Kernel notebook dapat berhenti karena keterbatasan sumber daya atau kesalahan kode.

**Gejala:**
- Kernel mati atau berulang kali dimulai ulang
- Kesalahan kehabisan memori

**Kemungkinan Penyebab:**
- Kumpulan data berukuran besar
- Kode atau paket yang tidak kompatibel

**Solusi:**
1. **Mulai ulang kernel.**  
   Gunakan tombol "Restart Kernel" di Jupyter.
2. **Periksa penggunaan memori.**  
   Tutup aplikasi yang tidak digunakan.
3. **Jalankan notebook di platform cloud.**  
   Gunakan [Google Colab](https://colab.research.google.com/) atau [notebook di Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Masalah Performa

### 8. Notebook Berjalan Lambat

**Latar Belakang:** Beberapa tugas AI membutuhkan memori dan CPU yang besar.

**Gejala:**
- Eksekusi lambat
- Kipas laptop berputar kencang

**Kemungkinan Penyebab:**
- Kumpulan data atau model berukuran besar
- Sumber daya sistem terbatas

**Solusi:**
1. **Gunakan platform cloud.**
   - Unggah notebook ke Colab, atau jalankan di notebook Azure Machine Learning.
2. **Kurangi ukuran kumpulan data.**
   - Gunakan data sampel untuk berlatih.
3. **Tutup program yang tidak diperlukan.**
   - Kosongkan RAM sistem.

### 9. Notebook TensorFlow Tampak Macet Saat Menjalankan Konvolusi

**Latar Belakang:** TensorFlow dapat menggunakan pustaka oneDNN dari Intel untuk mempercepat beberapa operasi pada CPU. Fitur ini aktif secara default, dan TensorFlow mencetak baris yang diawali dengan `oneDNN custom operations are on` saat dijalankan.

**Gejala:**
- Sel yang menjalankan jaringan konvolusional pada CPU, misalnya prediksi pertama VGG16 dalam `AdversarialCat_TF` notebook pada pelajaran transfer learning, berjalan selama beberapa menit dengan satu atau dua inti CPU sibuk
- Sel yang sama selesai dalam hitungan detik di komputer lain

**Kemungkinan Penyebab:**
- Pada satu komputer Windows yang kami uji, TensorFlow 2.22.0 memerlukan 281 detik untuk prediksi VGG16 pertama dengan pengaturan default, dan 0,5 detik saat oneDNN dinonaktifkan. Kami tidak mengetahui prosesor dan versi TensorFlow mana yang terdampak, jadi anggap ini sebagai hal yang patut dicoba, bukan aturan umum.
- Impor pertama yang lambat atau model yang masih diunduh. Ini masalah yang berbeda: tunggu hingga pengunduhan selesai terlebih dahulu.

**Solusi:**
1. **Hentikan notebook dan mulai ulang kernel.**
2. **Nonaktifkan oneDNN sebelum TensorFlow diimpor.** Letakkan baris-baris ini di sel pertama, sebelum pemanggilan `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Jika TensorFlow sudah diimpor di kernel ini, mulai ulang kernel terlebih dahulu karena pengaturan ini hanya dibaca sekali.
3. **Biarkan saja jika notebook Anda berjalan dengan kecepatan normal.** Kedua pengaturan menjalankan kalkulasi dengan urutan berbeda, sehingga angka yang Anda lihat mungkin sedikit berbeda.

---

## Masalah Situs Web Buku Teks

### 10. Bab Tidak Dimuat

**Latar Belakang:** Buku teks daring menampilkan pelajaran dan bab.

**Gejala:**
- Sebuah bab (misalnya, Transformers/BERT) tidak ada atau tidak dapat dibuka

**Masalah yang Diketahui:**  
- [Masalah #303](https://github.com/microsoft/AI-For-Beginners/issues/303): “18 Transformers. BERT. tidak dapat dibuka di situs web buku teks.” Disebabkan oleh kesalahan nama berkas (`READMEtransformers.md` alih-alih `README.md`).

**Solusi:**
1. **Periksa kesalahan penggantian nama berkas.**  
   Jika Anda berkontribusi, pastikan nama berkas bab adalah `README.md`.
2. **Laporkan berkas yang hilang.**  
   Buka issue GitHub dengan nama bab dan detail kesalahannya.

---

## Masalah Kontribusi

### 11. PR Tidak Diterima atau Proses Build Gagal

**Latar Belakang:** Kontribusi harus lolos pengujian dan mengikuti pedoman.

**Gejala:**
- Pull request ditolak
- Kesalahan pipeline/CI/CD

**Kemungkinan Penyebab:**
- Pengujian gagal
- Tidak mengikuti standar pengodean

**Solusi:**
1. **Baca pedoman kontribusi.**
   - Ikuti pedoman repositori di [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Jalankan pengujian secara lokal sebelum melakukan push.**
3. **Periksa aturan linting atau persyaratan pemformatan.**

---

## FAQ

### Di mana saya bisa mendapatkan bantuan untuk modul tertentu?
- Setiap modul biasanya memiliki README sendiri. Mulailah dari sana untuk mengetahui kiat penyiapan dan penggunaan.

### Bagaimana cara melaporkan bug atau meminta fitur?
- [Buat GitHub Issue](https://github.com/microsoft/AI-For-Beginners/issues/new) dengan deskripsi yang jelas dan langkah-langkah untuk mereproduksinya.

### Bisakah saya meminta bantuan jika masalah saya tidak tercantum?
- Ya! Cari issue yang sudah ada terlebih dahulu. Jika masalah Anda tidak ditemukan, buat issue baru.

---

## Mendapatkan Bantuan

- **Periksa Issue:** [GitHub Issues](https://github.com/microsoft/AI-For-Beginners/issues)
- **Ajukan Pertanyaan:** Gunakan GitHub Discussions atau buka issue.
- **Komunitas:** Lihat tautan repositori untuk opsi/obrolan/forum.

---

_Terakhir Diperbarui: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->