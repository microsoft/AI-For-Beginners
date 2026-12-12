# AGENTS.md

## Ikhtisar Proyek

AI for Beginners adalah kurikulum komprehensif selama 12 minggu dengan 24 pelajaran yang mencakup dasar-dasar Kecerdasan Buatan. Repositori edukatif ini mencakup pelajaran praktis menggunakan Jupyter Notebooks, kuis, dan lab langsung. Kurikulum ini mencakup:

- AI Simbolik dengan Representasi Pengetahuan dan Sistem Pakar
- Jaringan Saraf dan Deep Learning dengan TensorFlow dan PyTorch
- Teknik dan arsitektur Computer Vision
- Pemrosesan Bahasa Alami (NLP) termasuk transformer dan BERT
- Topik khusus: Algoritma Genetika, Reinforcement Learning, Sistem Multi-Agen
- Etika AI dan prinsip AI yang Bertanggung Jawab

**Teknologi Utama:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (untuk aplikasi kuis)

**Arsitektur:** Repositori konten edukatif dengan Jupyter Notebooks yang diatur berdasarkan topik, dilengkapi aplikasi kuis berbasis Vue.js dan dukungan multibahasa yang luas.

## Perintah Penyiapan

### Lingkungan Pengembangan Utama (Python/Jupyter)

Kurikulum ini dirancang untuk dijalankan dengan Python dan Jupyter Notebooks. Pendekatan yang disarankan adalah menggunakan miniconda:

```bash
# Clone the repository
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners

# Create and activate conda environment
conda env create --name ai4beg --file environment.yml
conda activate ai4beg

# Start Jupyter Notebook
jupyter notebook
# OR
jupyter lab
```

### Alternatif: Menggunakan devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Penyiapan Aplikasi Kuis

Aplikasi kuis adalah aplikasi Vue.js terpisah yang terletak di `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Alur Kerja Pengembangan

### Bekerja dengan Jupyter Notebooks

1. **Pengembangan Lokal:**
   - Aktifkan lingkungan conda: `conda activate ai4beg`
   - Jalankan Jupyter: `jupyter notebook` atau `jupyter lab`
   - Buka folder pelajaran dan buka `.ipynb` berkas
   - Jalankan sel secara interaktif untuk mengikuti pelajaran

2. **VS Code dengan Ekstensi Python:**
   - Buka repositori di VS Code
   - Pasang ekstensi Python
   - VS Code secara otomatis mendeteksi dan menggunakan lingkungan conda
   - Buka `.ipynb` berkas langsung di VS Code

3. **Pengembangan di Cloud:**
   - **GitHub Codespaces:** Klik "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Gunakan lencana Binder di README untuk membuka di browser
   - Catatan: Binder memiliki sumber daya terbatas dan beberapa pembatasan akses web

### Dukungan GPU untuk Pelajaran Tingkat Lanjut

Pelajaran berikutnya akan sangat terbantu oleh akselerasi GPU:

- **Azure Data Science VM:** Gunakan VM seri NC dengan dukungan GPU
- **Azure Machine Learning:** Gunakan fitur notebook dengan komputasi GPU
- **Google Colab:** Unggah notebook satu per satu (mendukung penggunaan GPU secara gratis)

### Pengembangan Aplikasi Kuis

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Petunjuk Pengujian

Ini adalah repositori edukatif yang berfokus pada materi pembelajaran, bukan pengujian perangkat lunak. Tidak ada rangkaian pengujian tradisional.

### Pendekatan Validasi:

1. **Jupyter Notebooks:** Jalankan sel secara berurutan untuk memastikan contoh kode berfungsi
2. **Pengujian Aplikasi Kuis:** Pengujian manual melalui server pengembangan
3. **Validasi Terjemahan:** Periksa konten terjemahan di folder `translations/` folder
4. **Linting Aplikasi Kuis:** `npm run lint` di `etc/quiz-app/`

### Menjalankan Contoh Kode:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Gaya Kode

### Gaya Kode Python

- Konvensi Python standar untuk kode edukatif
- Kode yang jelas dan mudah dibaca, mengutamakan pembelajaran daripada optimasi
- Komentar yang menjelaskan konsep-konsep utama
- Ramah untuk Jupyter Notebook: sel sebisa mungkin harus dapat digunakan secara mandiri
- Tidak ada persyaratan linting yang ketat untuk konten pelajaran

### JavaScript/Vue.js (Aplikasi Kuis)

- Konfigurasi ESLint di `etc/quiz-app/eslint.config.js`
- Jalankan `npm run lint` untuk memeriksa masalah atau `npm run lint -- --fix` untuk menerapkan perbaikan
- Konvensi Vue 3 Options API dengan Vite dan Node.js 24 LTS
- Arsitektur berbasis komponen

### Pengaturan Berkas

```
lessons/
  ├── 0-course-setup/          # Setup instructions
  ├── 1-Intro/                 # Introduction to AI
  ├── 2-Symbolic/              # Symbolic AI
  ├── 3-NeuralNetworks/        # Neural Networks basics
  ├── 4-ComputerVision/        # Computer Vision
  ├── 5-NLP/                   # Natural Language Processing
  ├── 6-Other/                 # Other AI techniques
  ├── 7-Ethics/                # AI Ethics
  └── X-Extras/                # Additional content

etc/
  ├── quiz-app/                # Vue.js quiz application
  └── quiz-src/                # Quiz source files

translations/                  # Multi-language translations
```

## Build dan Deployment

### Konten Jupyter

Tidak diperlukan proses build - Jupyter Notebooks dijalankan secara langsung.

### Aplikasi Kuis

```bash
cd etc/quiz-app

# Development
npm run serve

# Production build
npm run build  # Outputs to etc/quiz-app/dist/

# Deploy to Azure Static Web Apps
# Azure automatically creates GitHub Actions workflow
# See etc/quiz-app/README.md for detailed deployment instructions
```

### Situs Dokumentasi

Repositori ini menggunakan Docsify untuk dokumentasi:
- `index.html` berfungsi sebagai titik masuk
- Tidak perlu build - disajikan langsung melalui GitHub Pages
- Akses di: https://microsoft.github.io/AI-For-Beginners/

## Panduan Kontribusi

### Proses Pull Request

1. **Format Judul:** Judul yang jelas dan deskriptif yang menjelaskan perubahan
2. **Persyaratan CLA:** CLA Microsoft harus ditandatangani (pemeriksaan otomatis)
3. **Panduan Konten:**
   - Pertahankan fokus edukatif dan pendekatan yang ramah bagi pemula
   - Uji semua contoh kode di notebook
   - Pastikan notebook berjalan dari awal hingga akhir
   - Perbarui terjemahan jika mengubah konten berbahasa Inggris
4. **Perubahan Aplikasi Kuis:** Jalankan `npm run lint` sebelum melakukan commit

### Kontribusi Terjemahan

- Terjemahan diotomatisasi melalui GitHub Actions menggunakan co-op-translator
- Terjemahan manual ditempatkan di `translations/<language-code>/`
- Terjemahan kuis di `etc/quiz-app/src/assets/translations/`
- Bahasa yang didukung: lebih dari 40 bahasa (lihat daftar lengkap di README)

### Area Kontribusi Aktif

Lihat `etc/CONTRIBUTING.md` untuk kebutuhan terkini:
- Bagian Deep Reinforcement Learning
- Peningkatan Object Detection
- Contoh Named Entity Recognition
- Contoh pelatihan embedding khusus

## Konfigurasi Lingkungan

### Dependensi yang Diperlukan

```bash
# Core Python packages (from requirements.txt)
tensorflow==2.17.0
torch (via conda)
torchvision (via conda)
keras==3.5.0
opencv (via conda)
scikit-learn
numpy==1.26
pandas==2.2.2
matplotlib==3.9
jupyter
```

### Variabel Lingkungan

Tidak diperlukan variabel lingkungan khusus untuk penggunaan dasar.

Untuk deployment Azure (aplikasi kuis):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (ditetapkan secara otomatis oleh Azure)

## Debugging dan Pemecahan Masalah

### Masalah Umum

**Masalah:** Pembuatan lingkungan conda gagal
- **Solusi:** Perbarui conda terlebih dahulu: `conda update conda -y`
- Pastikan ruang disk mencukupi (Disarankan 50 GB)

**Masalah:** Kernel Jupyter tidak ditemukan
- **Solusi:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Masalah:** GPU tidak terdeteksi di notebook
- **Solusi:** 
  - Verifikasi instalasi CUDA: `nvidia-smi`
  - Periksa GPU PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Periksa GPU TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Masalah:** Aplikasi kuis tidak dapat dijalankan
- **Solusi:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Masalah:** Binder kehabisan waktu atau memblokir unduhan
- **Solusi:** Gunakan GitHub Codespaces atau penyiapan lokal untuk akses sumber daya yang lebih baik

### Masalah Memori

Beberapa pelajaran membutuhkan RAM yang cukup besar (Disarankan 8 GB atau lebih):
- Gunakan VM cloud untuk pelajaran yang membutuhkan banyak sumber daya
- Tutup aplikasi lain saat melatih model
- Kurangi ukuran batch di notebook jika kehabisan memori

## Catatan Tambahan

### Untuk Instruktur Kursus

- Lihat `lessons/0-course-setup/for-teachers.md` untuk panduan pengajaran
- Pelajaran bersifat mandiri dan dapat diajarkan secara berurutan atau dipilih satu per satu
- Perkiraan waktu: 12 minggu dengan 2 pelajaran per minggu

### Sumber Daya Cloud

- **Azure for Students:** Kredit gratis tersedia untuk pelajar
- **Microsoft Learn:** Jalur pembelajaran tambahan ditautkan di seluruh materi
- **Binder:** Gratis, tetapi sumber dayanya terbatas dan memiliki beberapa pembatasan jaringan

### Opsi Eksekusi Kode

1. **Lokal (Disarankan):** Kontrol penuh, performa terbaik, dukungan GPU
2. **GitHub Codespaces:** VS Code berbasis cloud, cocok untuk akses cepat
3. **Binder:** Jupyter berbasis browser, gratis tetapi terbatas
4. **Azure ML Notebooks:** Opsi perusahaan dengan dukungan GPU
5. **Google Colab:** Unggah notebook satu per satu, tersedia tingkat penggunaan GPU gratis

### Bekerja dengan Notebook

- Notebook dirancang untuk dijalankan sel demi sel sebagai sarana pembelajaran
- Banyak notebook mengunduh kumpulan data saat pertama kali dijalankan (mungkin memerlukan waktu)
- Beberapa model membutuhkan GPU agar waktu pelatihannya wajar
- Model yang telah dilatih sebelumnya digunakan jika memungkinkan untuk mengurangi kebutuhan komputasi

### Pertimbangan Performa

- Pelajaran computer vision tingkat lanjut (CNN, GAN) mendapat manfaat dari GPU
- Pelajaran transformer NLP mungkin membutuhkan RAM yang cukup besar
- Pelatihan dari awal bersifat edukatif, tetapi memerlukan waktu
- Contoh transfer learning meminimalkan waktu pelatihan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->