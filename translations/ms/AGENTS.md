# AGENTS.md

## Gambaran Keseluruhan Projek

AI untuk Pemula ialah kurikulum komprehensif selama 12 minggu dan 24 pelajaran yang merangkumi asas Kecerdasan Buatan. Repositori pendidikan ini merangkumi pelajaran praktikal menggunakan Jupyter Notebooks, kuiz dan makmal amali. Kurikulum ini merangkumi:

- AI Simbolik dengan Perwakilan Pengetahuan dan Sistem Pakar
- Rangkaian Neural dan Pembelajaran Mendalam dengan TensorFlow dan PyTorch
- Teknik dan seni bina Penglihatan Komputer
- Pemprosesan Bahasa Semula Jadi (PPS) termasuk transformer dan BERT
- Topik khusus: Algoritma Genetik, Pembelajaran Pengukuhan, Sistem Berbilang Ejen
- Etika AI dan prinsip AI Bertanggungjawab

**Teknologi Utama:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (untuk aplikasi kuiz)

**Seni Bina:** Repositori kandungan pendidikan dengan Jupyter Notebooks yang disusun mengikut bidang topik, dilengkapi aplikasi kuiz berasaskan Vue.js dan sokongan berbilang bahasa yang meluas.

## Arahan Persediaan

### Persekitaran Pembangunan Utama (Python/Jupyter)

Kurikulum ini direka untuk dijalankan dengan Python dan Jupyter Notebooks. Kaedah yang disyorkan ialah menggunakan miniconda:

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

### Persediaan Aplikasi Kuiz

Aplikasi kuiz ialah aplikasi Vue.js yang berasingan, terletak di `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Aliran Kerja Pembangunan

### Bekerja dengan Jupyter Notebooks

1. **Pembangunan Setempat:**
   - Aktifkan persekitaran conda: `conda activate ai4beg`
   - Mulakan Jupyter: `jupyter notebook` atau `jupyter lab`
   - Pergi ke folder pelajaran dan buka `.ipynb` fail
   - Jalankan sel secara interaktif untuk mengikuti pelajaran

2. **VS Code dengan Sambungan Python:**
   - Buka repositori dalam VS Code
   - Pasang sambungan Python
   - VS Code mengesan dan menggunakan persekitaran conda secara automatik
   - Buka `.ipynb` fail terus dalam VS Code

3. **Pembangunan Awan:**
   - **GitHub Codespaces:** Klik "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Gunakan lencana Binder pada README untuk melancarkannya dalam pelayar
   - Nota: Binder mempunyai sumber yang terhad dan beberapa sekatan akses web

### Sokongan GPU untuk Pelajaran Lanjutan

Pelajaran seterusnya mendapat manfaat yang besar daripada pecutan GPU:

- **Azure Data Science VM:** Gunakan VM siri NC dengan sokongan GPU
- **Azure Machine Learning:** Gunakan ciri notebook dengan pengkomputeran GPU
- **Google Colab:** Muat naik notebook satu demi satu (menyediakan sokongan GPU percuma)

### Pembangunan Aplikasi Kuiz

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Arahan Pengujian

Repositori ini berfokus pada kandungan pembelajaran dan bukannya pengujian perisian. Tiada suite ujian tradisional.

### Kaedah Pengesahan:

1. **Jupyter Notebooks:** Jalankan sel mengikut turutan untuk mengesahkan contoh kod berfungsi
2. **Pengujian Aplikasi Kuiz:** Pengujian manual melalui pelayan pembangunan
3. **Pengesahan Terjemahan:** Semak kandungan terjemahan dalam `translations/` folder
4. **Lint Aplikasi Kuiz:** `npm run lint` dalam `etc/quiz-app/`

### Menjalankan Contoh Kod:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Gaya Kod

### Gaya Kod Python

- Amalan standard Python untuk kod pendidikan
- Kod yang jelas dan mudah dibaca, dengan keutamaan pada pembelajaran berbanding pengoptimuman
- Komen yang menerangkan konsep utama
- Mesra Jupyter Notebook: sel hendaklah kendiri jika boleh
- Tiada keperluan lint yang ketat untuk kandungan pelajaran

### JavaScript/Vue.js (Aplikasi Kuiz)

- Konfigurasi ESLint dalam `etc/quiz-app/eslint.config.js`
- Jalankan `npm run lint` untuk menyemak isu atau `npm run lint -- --fix` untuk menggunakan pembaikan
- Konvensyen Vue 3 Options API dengan Vite dan Node.js 24 LTS
- Seni bina berasaskan komponen

### Penyusunan Fail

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

## Binaan dan Pelaksanaan

### Kandungan Jupyter

Tiada proses binaan diperlukan - Jupyter Notebooks dijalankan secara langsung.

### Aplikasi Kuiz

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

### Laman Dokumentasi

Repositori ini menggunakan Docsify untuk dokumentasi:
- `index.html` berfungsi sebagai titik masuk
- Tiada binaan diperlukan - disediakan terus melalui GitHub Pages
- Akses di: https://microsoft.github.io/AI-For-Beginners/

## Garis Panduan Penyumbangan

### Proses Permintaan Tarik

1. **Format Tajuk:** Tajuk yang jelas dan deskriptif, menerangkan perubahan
2. **Keperluan CLA:** CLA Microsoft mesti ditandatangani (semakan automatik)
3. **Garis Panduan Kandungan:**
   - Kekalkan fokus pendidikan dan pendekatan yang mesra pemula
   - Uji semua contoh kod dalam notebook
   - Pastikan notebook boleh dijalankan dari mula hingga akhir
   - Kemas kini terjemahan jika kandungan bahasa Inggeris diubah
4. **Perubahan Aplikasi Kuiz:** Jalankan `npm run lint` sebelum membuat komit

### Sumbangan Terjemahan

- Terjemahan diautomasikan melalui GitHub Actions menggunakan co-op-translator
- Terjemahan manual diletakkan dalam `translations/<language-code>/`
- Terjemahan kuiz dalam `etc/quiz-app/src/assets/translations/`
- Bahasa yang disokong: lebih 40 bahasa (lihat README untuk senarai penuh)

### Bidang Sumbangan Aktif

Lihat `etc/CONTRIBUTING.md` untuk keperluan semasa:
- Bahagian Pembelajaran Pengukuhan Mendalam
- Penambahbaikan Pengesanan Objek
- Contoh Pengecaman Entiti Bernama
- Sampel latihan pembenaman tersuai

## Konfigurasi Persekitaran

### Kebergantungan yang Diperlukan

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

### Pemboleh Ubah Persekitaran

Tiada pemboleh ubah persekitaran khas diperlukan untuk penggunaan asas.

Untuk pelaksanaan Azure (aplikasi kuiz):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (ditetapkan secara automatik oleh Azure)

## Penyahpepijatan dan Penyelesaian Masalah

### Isu Lazim

**Isu:** Penciptaan persekitaran conda gagal
- **Penyelesaian:** Kemas kini conda terlebih dahulu: `conda update conda -y`
- Pastikan ruang cakera mencukupi (Disyorkan 50GB)

**Isu:** Kernel Jupyter tidak ditemui
- **Penyelesaian:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Isu:** GPU tidak dikesan dalam notebook
- **Penyelesaian:** 
  - Sahkan pemasangan CUDA: `nvidia-smi`
  - Semak GPU PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Semak GPU TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Isu:** Aplikasi kuiz tidak dapat dimulakan
- **Penyelesaian:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Isu:** Binder tamat masa atau menyekat muat turun
- **Penyelesaian:** Gunakan GitHub Codespaces atau persediaan setempat untuk akses kepada sumber yang lebih baik

### Isu Memori

Sesetengah pelajaran memerlukan RAM yang banyak (Disyorkan 8GB atau lebih):
- Gunakan VM awan untuk pelajaran yang menggunakan banyak sumber
- Tutup aplikasi lain semasa melatih model
- Kurangkan saiz kelompok dalam notebook jika kehabisan memori

## Nota Tambahan

### Untuk Pengajar Kursus

- Lihat `lessons/0-course-setup/for-teachers.md` untuk panduan pengajaran
- Pelajaran boleh berdiri sendiri dan boleh diajar mengikut turutan atau dipilih secara individu
- Anggaran tempoh: 12 minggu dengan 2 pelajaran seminggu

### Sumber Awan

- **Azure for Students:** Kredit percuma tersedia untuk pelajar
- **Microsoft Learn:** Laluan pembelajaran tambahan dipautkan di seluruh kandungan
- **Binder:** Percuma tetapi sumbernya terhad dan terdapat beberapa sekatan rangkaian

### Pilihan Pelaksanaan Kod

1. **Setempat (Disyorkan):** Kawalan penuh, prestasi terbaik, sokongan GPU
2. **GitHub Codespaces:** VS Code berasaskan awan, sesuai untuk akses pantas
3. **Binder:** Jupyter berasaskan pelayar, percuma tetapi terhad
4. **Azure ML Notebooks:** Pilihan perusahaan dengan sokongan GPU
5. **Google Colab:** Muat naik notebook satu demi satu, peringkat GPU percuma tersedia

### Bekerja dengan Notebook

- Notebook direka untuk dijalankan sel demi sel bagi tujuan pembelajaran
- Banyak notebook memuat turun set data semasa kali pertama dijalankan (mungkin mengambil masa)
- Sesetengah model memerlukan GPU untuk masa latihan yang munasabah
- Model terlatih digunakan apabila boleh untuk mengurangkan keperluan pengkomputeran

### Pertimbangan Prestasi

- Pelajaran penglihatan komputer yang seterusnya (CNN, GAN) mendapat manfaat daripada GPU
- Pelajaran transformer NLP mungkin memerlukan RAM yang banyak
- Latihan dari awal bersifat mendidik tetapi memakan masa
- Contoh pembelajaran pemindahan meminimumkan masa latihan

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->