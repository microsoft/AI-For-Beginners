# Panduan Penyelesaian Masalah AI-For-Beginners

Panduan ini membantu anda menyelesaikan masalah lazim yang dihadapi semasa menggunakan atau menyumbang kepada repositori [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) Setiap masalah merangkumi latar belakang, gejala, penjelasan dan penyelesaian langkah demi langkah.

---

## Kandungan

- [Masalah Umum](#general-issues)
- [Masalah Pemasangan](#installation-issues)
- [Masalah Konfigurasi](#configuration-issues)
- [Menjalankan Notebook](#running-notebooks)
- [Masalah Prestasi](#performance-problems)
- [Masalah Laman Web Buku Teks](#textbook-website-problems)
- [Masalah Penyumbangan](#contributing-issues)
- [Soalan Lazim](#faq)
- [Mendapatkan Bantuan](#getting-help)

---

## Masalah Umum

### 1. Repositori Tidak Dapat Diklon dengan Betul

**Latar belakang:** Pengklonan membolehkan anda menyalin repositori ke komputer anda.

**Gejala:**
- Ralat: `fatal: repository not found`
- Ralat: `Permission denied (publickey)`

**Kemungkinan Punca:**
- URL repositori tidak betul
- Kebenaran tidak mencukupi
- Kunci SSH belum dikonfigurasi

**Penyelesaian:**
1. **Semak URL repositori.**  
   Gunakan URL HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Beralih kepada HTTPS jika SSH gagal.**  
   Jika anda melihat `Permission denied (publickey)`, gunakan pautan HTTPS di atas dan bukannya SSH.
3. **Konfigurasikan kunci SSH (pilihan).**  
   Jika anda ingin menggunakan SSH, ikuti [Panduan SSH GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Masalah Pemasangan

### 2. Masalah Persekitaran Python

**Latar belakang:** Repositori ini bergantung pada Python dan pelbagai pustaka.

**Gejala:**
- Ralat: `ModuleNotFoundError: No module named '<package>'`
- Ralat import semasa menjalankan skrip atau notebook

**Kemungkinan Punca:**
- Kebergantungan belum dipasang
- Versi Python yang salah

**Penyelesaian:**
1. **Sediakan persekitaran maya.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Pasang kebergantungan.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Semak versi Python.**  
   Gunakan Python 3.11 atau 3.12. Keras 3.15 dan Transformers 5.27 memerlukan Python 3.11 atau yang lebih baharu. Pin NumPy 1.26, SciPy 1.13 dan pandas 2.2.2 yang digunakan kursus ini tidak menyediakan pakej sedia guna untuk Python 3.13 atau yang lebih baharu, walaupun keluaran TensorFlow yang lebih baharu menyokongnya.
   ```bash
   python --version
   ```

### 3. Jupyter Belum Dipasang

**Latar belakang:** Notebook ialah sumber pembelajaran teras.

**Gejala:**
- Ralat: `jupyter: command not found`
- Notebook gagal dilancarkan

**Kemungkinan Punca:**
- Jupyter belum dipasang

**Penyelesaian:**
1. **Pasang Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   atau, jika menggunakan Anaconda:
   ```bash
   conda install notebook
   ```
2. **Mulakan Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Konflik Versi Kebergantungan

**Latar belakang:** Projek boleh rosak jika versi pakej tidak sepadan.

**Gejala:**
- Ralat atau amaran tentang versi yang tidak serasi

**Kemungkinan Punca:**
- Pakej Python lama atau bercanggah

**Penyelesaian:**
1. **Pasang dalam persekitaran yang bersih.**  
   Padam venv lama/persekitaran conda dan cipta yang baharu.
2. **Gunakan versi yang tepat.**  
   Sentiasa jalankan:
   ```bash
   pip install -r requirements.txt
   ```
   Jika ini gagal, pasang pakej yang tiada secara manual seperti yang diterangkan dalam README.
3. **`No module named 'importlib_resources'` apabila notebook memanggil `tfds.load`.**
   `tensorflow-datasets` mengimport pakej ini tetapi mengisytiharkannya hanya untuk Python di bawah 3.9. Keperluan kursus yang dikemas kini dan keperluan TensorFlow NLP kedua-duanya menyenaraikannya. Pasang semula keperluan tersebut atau jalankan:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` apabila anda mengimport `tensorflow_datasets`.**
   Persekitaran kursus yang lebih lama menggunakan TensorFlow 2.17, yang mengehadkan protobuf kepada versi di bawah 5 dan bercanggah dengan metadata TensorFlow Datasets yang lebih baharu. Cipta persekitaran baharu dengan `requirements.txt`, bukannya menaik taraf protobuf sahaja. TensorFlow kini kekal pada 2.21 agar sepadan dengan `tensorflow-text==2.21.1`Binder; keperluan NLP yang berasingan juga mengekalkan `tf-keras` pada 2.21. Jangan naik taraf salah satu daripadanya kepada 2.22 secara berasingan.
5. **`ValueError: NoneType copy mode not allowed` apabila menyimpan model Keras.**
   Keras 3.16 menghantar `copy=None` kepada NumPy semasa menyimpan pemberat, tetapi NumPy 1.26 yang digunakan kursus ini tidak menyokong nilai argumen tersebut. Keperluan menetapkan Keras 3.15, yang menyimpan dan memuatkan semula model dengan NumPy 1.26. Pasang semula keperluan yang dikemas kini dan bukannya mengubah NumPy dalam persekitaran kursus sedia ada.

---

## Masalah Konfigurasi

### 5. Pemboleh Ubah Persekitaran Tidak Ditetapkan

**Latar belakang:** Sesetengah modul mungkin memerlukan kunci, token atau tetapan konfigurasi.

**Gejala:**
- Ralat: `KeyError` atau amaran tentang konfigurasi yang tiada

**Kemungkinan Punca:**
- Pemboleh ubah persekitaran yang diperlukan belum ditetapkan

**Penyelesaian:**
1. **Semak sama ada terdapat fail `.env.example` atau fail seumpamanya.**
2. **Cipta fail `.env` dan isikan nilai yang diperlukan.**
3. **Muat semula terminal atau IDE anda selepas menetapkan pemboleh ubah persekitaran.**

---

## Menjalankan Notebook

### 6. Notebook Tidak Dapat Dibuka atau Dijalankan

**Latar belakang:** Notebook Jupyter memerlukan persediaan yang betul.

**Gejala:**
- Notebook gagal dilancarkan
- Pelayar tidak dibuka secara automatik

**Kemungkinan Punca:**
- Jupyter belum dipasang
- Masalah konfigurasi pelayar

**Penyelesaian:**
1. **Pasang Jupyter (lihat bahagian Masalah Pemasangan di atas).**
2. **Buka notebook secara manual.**
   - Salin URL daripada terminal (contohnya, `http://localhost:8888/?token=...`) dan tampalkannya ke dalam pelayar anda.

### 7. Kernel Ranap atau Terhenti

**Latar belakang:** Kernel notebook boleh ranap disebabkan had sumber atau ralat kod.

**Gejala:**
- Kernel mati atau dimulakan semula berulang kali
- Ralat kehabisan memori

**Kemungkinan Punca:**
- Set data yang besar
- Kod atau pakej yang tidak serasi

**Penyelesaian:**
1. **Mulakan semula kernel.**  
   Gunakan butang "Mulakan Semula Kernel" dalam Jupyter.
2. **Semak penggunaan memori.**  
   Tutup aplikasi yang tidak digunakan.
3. **Jalankan notebook pada platform awan.**  
   Gunakan [Google Colab](https://colab.research.google.com/) atau [notebook dalam Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Masalah Prestasi

### 8. Notebook Berjalan Perlahan

**Latar belakang:** Sesetengah tugasan AI memerlukan memori dan CPU yang banyak.

**Gejala:**
- Pelaksanaan perlahan
- Kipas komputer riba berbunyi kuat

**Kemungkinan Punca:**
- Set data atau model yang besar
- Sumber sistem yang terhad

**Penyelesaian:**
1. **Gunakan platform awan.**
   - Muat naik notebook ke Colab, atau jalankannya dalam notebook Azure Machine Learning.
2. **Kurangkan saiz set data.**
   - Gunakan data sampel untuk latihan.
3. **Tutup program yang tidak diperlukan.**
   - Kosongkan RAM sistem.

### 9. Notebook TensorFlow Kelihatan Tersekat Semasa Konvolusi

**Latar belakang:** TensorFlow boleh menggunakan pustaka oneDNN Intel untuk mempercepat sesetengah operasi pada CPU. Ciri ini dihidupkan secara lalai, dan TensorFlow mencetak baris yang bermula dengan `oneDNN custom operations are on` semasa ia dimulakan.

**Gejala:**
- Sel yang menjalankan rangkaian konvolusi pada CPU, contohnya ramalan VGG16 yang pertama dalam `AdversarialCat_TF` notebook dalam pelajaran pembelajaran pindahan, mengambil masa beberapa minit dengan satu atau dua teras CPU digunakan sepenuhnya
- Sel yang sama selesai dalam beberapa saat pada komputer lain

**Kemungkinan Punca:**
- Pada satu komputer Windows yang kami uji, TensorFlow 2.22.0 mengambil masa 281 saat untuk ramalan VGG16 pertama dengan tetapan lalai, dan 0.5 saat apabila oneDNN dimatikan. Kami tidak tahu pemproses dan versi TensorFlow yang terjejas, jadi anggap ini sebagai sesuatu yang boleh dicuba, bukannya peraturan.
- Import pertama yang perlahan atau model yang masih dimuat turun. Itu masalah yang berbeza: tunggu sehingga muat turun selesai dahulu.

**Penyelesaian:**
1. **Hentikan notebook dan mulakan semula kernel.**
2. **Matikan oneDNN sebelum TensorFlow diimport.** Letakkan baris ini dalam sel pertama, sebelum `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Jika TensorFlow sudah diimport dalam kernel ini, mulakan semula kernel dahulu kerana tetapan ini hanya dibaca sekali.
3. **Biarkan sahaja jika notebook anda berjalan pada kelajuan biasa.** Kedua-dua tetapan menjalankan pengiraan dalam susunan yang berbeza, jadi nombor yang anda lihat mungkin berbeza sedikit.

---

## Masalah Laman Web Buku Teks

### 10. Bab Tidak Dimuatkan

**Latar belakang:** Buku teks dalam talian memaparkan pelajaran dan bab.

**Gejala:**
- Bab (contohnya, Transformers/BERT) tiada atau tidak dapat dibuka

**Isu Diketahui:**  
- [Isu #303](https://github.com/microsoft/AI-For-Beginners/issues/303): “18 Transformers. BERT. tidak dapat dibuka pada laman web buku teks.” Disebabkan oleh ralat nama fail (`READMEtransformers.md` dan bukannya `README.md`).

**Penyelesaian:**
1. **Semak jika terdapat ralat penamaan semula fail.**  
   Jika anda penyumbang, pastikan fail bab dinamakan `README.md`.
2. **Laporkan fail yang tiada.**  
   Buka isu GitHub dengan nama bab dan butiran ralat.

---

## Masalah Penyumbangan

### 11. PR Tidak Diterima atau Binaan Gagal

**Latar belakang:** Sumbangan mesti lulus ujian dan mematuhi garis panduan.

**Gejala:**
- Permintaan tarik ditolak
- Ralat saluran paip/CI/CD

**Kemungkinan Punca:**
- Ujian gagal
- Tidak mematuhi piawaian pengekodan

**Penyelesaian:**
1. **Baca garis panduan penyumbangan.**
   - Ikuti panduan repositori [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Jalankan ujian secara setempat sebelum menghantar perubahan.**
3. **Semak peraturan lint atau keperluan pemformatan.**

---

## Soalan Lazim

### Di manakah saya boleh mendapatkan bantuan untuk modul tertentu?
- Setiap modul biasanya mempunyai README sendiri. Mulakan di situ untuk mendapatkan petua persediaan dan penggunaan.

### Bagaimanakah cara melaporkan pepijat atau meminta ciri baharu?
- [Buka Isu GitHub](https://github.com/microsoft/AI-For-Beginners/issues/new) dengan penerangan yang jelas dan langkah untuk menghasilkan semula masalah.

### Bolehkah saya meminta bantuan jika masalah saya tiada dalam senarai?
- Ya! Cari isu sedia ada dahulu, dan jika masalah anda tiada, cipta isu baharu.

---

## Mendapatkan Bantuan

- **Semak Isu:** [Isu GitHub](https://github.com/microsoft/AI-For-Beginners/issues)
- **Tanya Soalan:** Gunakan Perbincangan GitHub atau buka isu.
- **Komuniti:** Lihat pautan repositori untuk pilihan sembang/dan forum.

---

_Kemas Kini Terakhir: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->