# Cara Menjalankan Kode

Kurikulum ini berisi banyak contoh dan latihan yang dapat dieksekusi dan mungkin ingin Anda jalankan. Untuk melakukannya, Anda perlu menjalankan kode Python di Jupyter Notebook yang disediakan sebagai bagian dari kurikulum ini. Ada beberapa opsi untuk menjalankan kode:

## Jalankan secara lokal di komputer Anda

Untuk menjalankan kode secara lokal di komputer, Anda perlu memasang Python. Salah satu rekomendasinya adalah memasang **[miniconda](https://conda.io/en/latest/miniconda.html)** —ini merupakan instalasi yang cukup ringan dan mendukung `conda` pengelola paket untuk berbagai **lingkungan virtual**.

Setelah memasang miniconda, klon repositori dan buat lingkungan virtual untuk digunakan dalam kursus ini:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Kursus ini menggunakan TensorFlow 2.21 dengan NumPy 1.26, SciPy 1.13, dan pandas 2.2.2. Berkas `environment.yml` menetapkan Python 3.12, sedangkan lingkungan Binder menggunakan 3.11. Jika Anda membuat lingkungan sendiri, gunakan Python 3.11 atau 3.12 agar seluruh paket yang versinya ditetapkan dapat dipasang bersama-sama.

Beberapa pelajaran dibuat untuk versi TensorFlow atau PyTorch yang lain, dan beberapa di antaranya menyebutkannya di README atau notebook. Baca catatan tersebut sebelum memasang paket tambahan. Jika suatu pelajaran memerlukan versi yang berbeda, buat lingkungan terpisah untuknya alih-alih memutakhirkan paket di `ai4beg`.

> **Catatan untuk Windows**: Jika pembuatan lingkungan gagal saat memasang `gdk-pixbuf` dengan `UnicodeDecodeError` yang menyebutkan `gbk` codec, aktifkan mode UTF-8 Python di terminal, lalu coba lagi. Gunakan sintaks untuk terminal yang Anda pakai:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Command Prompt (`cmd.exe`) atau Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, termasuk Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Jika percobaan yang gagal meninggalkan lingkungan `ai4beg` tersebut, nonaktifkan dan hapus lingkungan itu sebelum mencoba lagi. Gunakan `conda deactivate` terlebih dahulu jika suatu lingkungan sedang aktif:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Menggunakan Visual Studio Code dengan Ekstensi Python

Buka kurikulum ini di [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) dengan [ekstensi Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) dan [ekstensi Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Buka notebook, lalu gunakan **Pilih Kernel** di pojok kanan atasnya untuk memilih
lingkungan `ai4beg` Anda. Kernel adalah proses Python yang menjalankan sel
notebook; memilih kernel yang tepat akan membuat paket yang Anda pasang tersedia.
Lihat [panduan notebook VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) jika lingkungan tersebut tidak muncul.

> **Catatan**: Jika VS Code menyarankan agar Anda membuka kembali repositori di dalam kontainer, tolak saran tersebut agar dapat menggunakan instalasi Python lokal. 

### Menggunakan Jupyter di Browser

Anda juga dapat menggunakan Jupyter Notebook atau JupyterLab di browser pada komputer sendiri.
Keduanya menyediakan lingkungan interaktif untuk mengedit dan menjalankan sel notebook.

Untuk memulai Jupyter secara lokal, aktifkan lingkungan Anda dengan `conda activate ai4beg`, buka direktori kursus, lalu jalankan:

```bash
jupyter notebook
```
atau
```bash
jupyter lab
```
Setelah itu, Anda dapat membuka salah satu `.ipynb` berkas, lalu mulai bekerja.

Jalankan sel dari atas ke bawah di kernel baru saat memeriksa contoh. Keluaran lama tidak menunjukkan apakah kode saat ini dapat dijalankan. Tinjau kode sebelum menjalankannya, dan jangan buka notebook atau model yang diunduh dari sumber yang tidak Anda percayai.

> **Untuk kontributor**: yang ingin menguji notebook dan mencatat hasilnya, lihat [panduan eksekusi notebook](../../etc/notebook-tests/README.md).

### Menjalankan dalam kontainer

Alternatif untuk memasang Python adalah menjalankan kode di dalam kontainer. Karena repositori kami menyediakan folder khusus `.devcontainer` yang berisi petunjuk untuk membuat kontainer bagi repositori ini, VS Code menawarkan opsi untuk membuka kembali kode di dalam kontainer. Opsi ini memerlukan instalasi Docker dan juga lebih rumit, jadi kami merekomendasikannya bagi pengguna yang lebih berpengalaman.

## Menjalankan di Cloud

Jika Anda tidak ingin memasang Python secara lokal dan memiliki akses ke sumber daya cloud, menjalankan kode di cloud bisa menjadi alternatif yang baik. Ada beberapa cara untuk melakukannya:

* Menggunakan **[GitHub Codespaces](https://github.com/features/codespaces)**, yang merupakan lingkungan virtual yang dibuat untuk Anda di GitHub dan dapat diakses melalui antarmuka browser VS Code. Jika Anda memiliki akses ke Codespaces, cukup klik tombol **Kode** di repositori, mulai codespace, dan Anda bisa langsung menggunakannya.
* Menggunakan **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) menyediakan sumber daya komputasi gratis di cloud bagi siapa pun, termasuk Anda, untuk mencoba menjalankan kode di GitHub. Ada tombol di halaman depan untuk membuka repositori di Binder—tombol ini akan membawa Anda ke situs Binder dengan cepat, yang kemudian akan membuat kontainer dan memulai antarmuka web Jupyter secara otomatis.

> **Catatan**: Binder memblokir akses ke sejumlah sumber daya web, sehingga notebook yang mengunduh model atau set data mungkin tidak berfungsi di sana. Gunakan lingkungan lokal yang kompatibel atau layanan cloud yang dapat Anda akses, alih-alih mencoba mengakali pembatasan tersebut. Sumber daya komputasi Binder juga terbatas, sehingga pelatihan mungkin berjalan lambat pada pelajaran-pelajaran berikutnya.

## Menjalankan di Cloud dengan GPU

Beberapa pelajaran selanjutnya dalam kurikulum ini akan sangat terbantu oleh dukungan GPU. Misalnya, pelatihan model bisa sangat lambat tanpanya. Ada beberapa opsi yang dapat Anda ikuti, terutama jika Anda memiliki akses ke cloud melalui [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), atau melalui institusi Anda:

* Buat [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) dan hubungkan ke mesin tersebut melalui Jupyter. Anda kemudian dapat mengklon repositori langsung ke mesin itu dan mulai belajar. VM seri NC mendukung GPU.

> **Catatan**: Beberapa langganan, termasuk Azure for Students, tidak menyediakan dukungan GPU secara bawaan. Anda mungkin perlu meminta tambahan inti GPU melalui permintaan dukungan teknis.

* Buat [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) lalu gunakan fitur Notebook di sana. [Video ini](https://azure-for-academics.github.io/quickstart/azureml-papers/) menunjukkan cara mengklon repositori ke notebook Azure ML dan mulai menggunakannya.

Anda juga dapat menggunakan Google Colab, yang menyediakan dukungan GPU gratis dalam jumlah tertentu, dan mengunggah Jupyter Notebook ke sana untuk menjalankannya satu per satu.

**Sebelum mengandalkan GPU**

* Ketersediaan GPU bergantung pada perangkat keras, kuota layanan, dan langganan Anda. Periksa harga, lalu hentikan komputasi cloud setelah selesai.
* TensorFlow 2.11 dan versi yang lebih baru tidak dapat menggunakan GPU CUDA di Windows native. Gunakan WSL2 atau Linux, atau jalankan di CPU.
* Ikuti [panduan instalasi TensorFlow](https://www.tensorflow.org/install/pip) atau [pemilih instalasi PyTorch](https://pytorch.org/get-started/locally/) untuk platform Anda. Jangan mencampur versi paket CUDA.

## Opsional: tambahan model bahasa

Tempat Jupyter dijalankan dan tempat model bahasa dijalankan merupakan dua pilihan yang terpisah. Anda dapat mengikuti kursus inti di komputer sendiri tanpa akun Azure, langganan, atau kunci API model. Jika ingin mencoba model bahasa yang berkaitan dengan pelajaran, tersedia dua tambahan opsional: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) menjalankan model di komputer Anda, sedangkan [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) menggunakan penerapan model dalam langganan Azure Anda sendiri, yang mungkin dikenai biaya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->