# Cara Menjalankan Kod

Kurikulum ini mengandungi banyak contoh dan latihan makmal yang boleh dilaksanakan dan mungkin anda mahu jalankan. Untuk berbuat demikian, anda perlu boleh melaksanakan kod Python dalam Jupyter Notebooks yang disediakan sebagai sebahagian daripada kurikulum ini. Terdapat beberapa pilihan untuk menjalankan kod:

## Jalankan secara setempat pada komputer anda

Untuk menjalankan kod secara setempat pada komputer anda, Python perlu dipasang. Satu cadangan ialah memasang **[miniconda](https://conda.io/en/latest/miniconda.html)** - pemasangannya agak ringan dan menyokong `conda` pengurus pakej untuk pelbagai persekitaran maya Python **persekitaran maya**.

Selepas memasang miniconda, klon repositori dan cipta persekitaran maya untuk digunakan bagi kursus ini:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Kursus ini menggunakan TensorFlow 2.21 dengan NumPy 1.26, SciPy 1.13 dan pandas 2.2.2. Fail `environment.yml` tersebut menetapkan Python 3.12, manakala persekitaran Binder menggunakan versi 3.11. Jika anda mencipta persekitaran sendiri, gunakan Python 3.11 atau 3.12 supaya keseluruhan set pakej yang ditetapkan boleh dipasang bersama-sama.

Sesetengah pelajaran ditulis untuk versi TensorFlow atau PyTorch yang lain, dan beberapa daripadanya menyatakan perkara itu dalam README atau buku nota masing-masing. Baca sebarang nota sedemikian sebelum memasang pakej tambahan. Jika sesuatu pelajaran memerlukan versi yang berbeza, cipta persekitaran berasingan untuknya dan bukannya menaik taraf pakej dalam `ai4beg`.

> **Nota Windows**: Jika penciptaan persekitaran gagal semasa memasang `gdk-pixbuf` dengan `UnicodeDecodeError` yang menyebut `gbk` codec, dayakan mod UTF-8 Python dalam terminal anda dan cuba semula. Gunakan sintaks yang sesuai dengan terminal yang anda gunakan:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Prompt Perintah (`cmd.exe`) atau Anaconda Prompt:**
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
> Jika percubaan yang gagal meninggalkan persekitaran `ai4beg` tersebut, nyahaktifkannya dan padamkan persekitaran itu sebelum mencuba semula. Gunakan `conda deactivate` dahulu jika persekitaran sedang aktif:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Menggunakan Visual Studio Code dengan Sambungan Python

Buka kurikulum ini dalam [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) dengan [sambungan Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) dan [sambungan Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Buka buku nota dan gunakan **Pilih Kernel** di penjuru kanan atas untuk memilih
persekitaran anda `ai4beg` . Kernel ialah proses Python yang menjalankan
sel; memilih kernel yang betul akan menjadikan pakej yang telah dipasang tersedia.
Lihat [panduan buku nota VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) jika persekitaran itu tidak muncul.

> **Nota**: Jika VS Code mencadangkan agar anda membuka semula repositori dalam bekas, tolak cadangan itu supaya anda boleh menggunakan pemasangan Python setempat. 

### Menggunakan Jupyter dalam Pelayar

Anda juga boleh menggunakan Jupyter Notebook atau JupyterLab dalam pelayar pada komputer sendiri.
Kedua-duanya menyediakan persekitaran interaktif untuk mengedit dan menjalankan sel buku nota.

Untuk memulakan Jupyter secara setempat, aktifkan persekitaran anda menggunakan `conda activate ai4beg`, pergi ke direktori kursus dan jalankan:

```bash
jupyter notebook
```
atau
```bash
jupyter lab
```
Anda kemudian boleh pergi ke mana-mana fail `.ipynb` , membukanya dan mula bekerja.

Jalankan sel dari atas ke bawah dalam kernel baharu apabila menyemak contoh. Output lama tidak menunjukkan sama ada kod semasa boleh dijalankan. Semak kod sebelum menjalankannya, dan jangan buka buku nota atau model yang dimuat turun daripada sumber yang tidak dipercayai.

> **Untuk penyumbang**: yang ingin menguji buku nota dan merekodkan hasilnya, lihat [panduan pelaksanaan buku nota](../../etc/notebook-tests/README.md).

### Menjalankan dalam bekas

Satu alternatif kepada pemasangan Python ialah menjalankan kod dalam bekas. Memandangkan repositori kami menyediakan folder khas `.devcontainer` yang memberikan arahan untuk membina bekas bagi repositori ini, VS Code menawarkan pilihan untuk membuka semula kod dalam bekas. Pilihan ini memerlukan pemasangan Docker dan juga lebih rumit, jadi kami mengesyorkannya kepada pengguna yang lebih berpengalaman.

## Menjalankan dalam Awan

Jika anda tidak mahu memasang Python secara setempat dan mempunyai akses kepada sumber awan, menjalankan kod dalam awan ialah alternatif yang baik. Terdapat beberapa cara untuk berbuat demikian:

* Menggunakan **[GitHub Codespaces](https://github.com/features/codespaces)**, yang merupakan persekitaran maya yang dicipta untuk anda di GitHub dan boleh diakses melalui antara muka pelayar VS Code. Jika anda mempunyai akses kepada Codespaces, anda hanya perlu mengklik butang **Kod** dalam repositori, mulakan codespace dan anda boleh mula bekerja dengan segera.
* Menggunakan **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) menawarkan sumber pengkomputeran percuma dalam awan untuk orang seperti anda mencuba kod di GitHub. Terdapat butang pada halaman utama untuk membuka repositori dalam Binder — tindakan ini akan membawa anda ke tapak Binder dengan cepat, yang akan membina bekas asas dan memulakan antara muka web Jupyter untuk anda dengan lancar.

> **Nota**: Binder menyekat akses kepada sesetengah sumber web, jadi buku nota yang memuat turun model atau set data mungkin tidak dapat berfungsi di sana. Gunakan persekitaran setempat yang serasi atau perkhidmatan awan yang boleh anda akses, bukannya cuba memintas sekatan tersebut. Sumber pengkomputeran Binder juga terhad, jadi latihan model mungkin berjalan perlahan dalam pelajaran yang lebih lanjut.

## Menjalankan dalam Awan dengan GPU

Sesetengah pelajaran yang lebih lanjut dalam kurikulum ini akan mendapat banyak manfaat daripada sokongan GPU. Contohnya, latihan model boleh menjadi sangat perlahan tanpanya. Terdapat beberapa pilihan yang boleh anda ikuti, terutamanya jika anda mempunyai akses kepada awan melalui [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), atau melalui institusi anda:

* Cipta [Mesin Maya Sains Data](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) dan sambungkannya melalui Jupyter. Anda kemudian boleh mengklon repositori terus ke mesin tersebut dan mula belajar. VM siri NC menyokong GPU.

> **Nota**: Sesetengah langganan, termasuk Azure for Students, tidak menyediakan sokongan GPU secara lalai. Anda mungkin perlu memohon teras GPU tambahan melalui permintaan sokongan teknikal.

* Cipta [Ruang Kerja Azure Machine Learning](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) kemudian gunakan ciri Notebook di situ. [Video ini](https://azure-for-academics.github.io/quickstart/azureml-papers/) menunjukkan cara mengklon repositori ke dalam buku nota Azure ML dan mula menggunakannya.

Anda juga boleh menggunakan Google Colab, yang menyediakan sokongan GPU percuma, dan memuat naik Jupyter Notebooks ke situ untuk melaksanakannya satu demi satu.

**Sebelum bergantung pada GPU**

* Ketersediaan GPU bergantung pada perkakasan, kuota perkhidmatan dan langganan anda. Semak harga dan hentikan pengkomputeran awan apabila selesai.
* TensorFlow 2.11 dan versi lebih baharu tidak dapat menggunakan GPU CUDA pada Windows natif. Gunakan WSL2 atau Linux, atau jalankan pada CPU.
* Ikuti [panduan pemasangan TensorFlow](https://www.tensorflow.org/install/pip) atau [pemilih pemasangan PyTorch](https://pytorch.org/get-started/locally/) untuk platform anda. Jangan campurkan versi pakej CUDA.

## Pilihan: tambahan model bahasa

Tempat Jupyter dijalankan dan tempat model bahasa dijalankan ialah dua pilihan yang berasingan. Anda boleh mengikuti kursus teras pada komputer sendiri tanpa akaun Azure, langganan atau kunci API model. Jika anda ingin mencuba model bahasa bersama pelajaran, terdapat dua tambahan pilihan: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) menjalankan model pada komputer anda, manakala [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) menggunakan penggunaan model yang ditempatkan dalam langganan Azure anda sendiri, yang mungkin dikenakan bayaran.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->