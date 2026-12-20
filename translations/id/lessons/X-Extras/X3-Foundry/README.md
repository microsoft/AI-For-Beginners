# Gunakan Microsoft Foundry di Cloud (Tambahan Opsional)

> **Divalidasi langsung dengan proyek Foundry yang memiliki deployment GlobalStandard gpt-5.4-mini, 2026-12-11**, hanya dengan deployment native. **Tidak divalidasi langsung:** koneksi proyek, model lain, Foundry User sebagai satu-satunya peran, batas HTTP 429, argumen alat yang tidak valid, dan sistem apa pun selain Windows dengan Python 3.13 (lihat [Yang Kami Uji dan Tidak Kami Uji](#what-we-tested-and-what-we-did-not)).
>
> **Tambahan ini memerlukan langganan Azure dan dapat menimbulkan biaya** (lihat [Biaya](#cost)). Jika Anda tidak memiliki langganan, mulailah dengan [Foundry Local](../X2-FoundryLocal/README.md), yang menjalankan model di komputer Anda sendiri tanpa akun.

Selamat datang! Di sebagian besar kursus ini, kode Anda berjalan di komputer sendiri. Tambahan opsional ini menunjukkan apa yang berubah saat model berjalan di **cloud**, dalam sebuah **proyek Microsoft Foundry** milik Anda atau pengajar Anda. Anda akan mengirim permintaan pertama, mempelajari cara model menjangkau proyek, membuat dan memanggil **agen prompt**, kecil, lalu menjalankan 20 pertanyaan pelabelan yang sama melalui dua jalur **Microsoft Agent Framework**, agar Anda dapat membandingkan kedua jalur dengan rubrik yang sama.

Tidak ada pelajaran lain yang bergantung pada pelajaran ini, jadi Anda dapat melewatinya sekarang dan kembali kapan saja.

| Bagian | File | Aktivitas |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Cari tahu model apa yang digunakan di balik nama deployment Anda, lalu kirim satu prompt singkat yang dibuat-buat |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Pelajari dua cara model menjangkau proyek, dan inventarisasi isi proyek Anda (hanya-baca) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Buat agen prompt berversi dengan nama sementara, panggil, lalu hapus |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Jalankan pertanyaan dan rubrik yang sama melalui dua jalur Agent Framework, lalu bandingkan hasilnya |
| 5 (opsional) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Jalankan pertanyaan yang sama dengan dan tanpa **kemampuan agen**, teks saja yang sederhana, lalu lihat kapan model memuatnya |

## Yang Akan Anda Pelajari

* Apa itu proyek Foundry, endpoint proyek, dan deployment model
* Cara masuk dengan Microsoft Entra ID alih-alih kunci API, serta peran yang Anda perlukan
* Cara mengirim permintaan ke Responses API dengan Azure AI Projects SDK, dan cara memeriksa model yang sebenarnya berada di balik nama deployment
* Perbedaan antara deployment native dan koneksi proyek ke model di sumber daya lain
* Cara membuat, memanggil, dan menghapus agen prompt berversi
* Perbedaan agen milik aplikasi dengan agen yang dikelola layanan, menggunakan tugas dan rubrik yang sama
* Cara menilai jawaban dengan rubrik tetap, melaporkan penyebut, dan meninjau satu kesalahan secara manual
* Apa itu kemampuan agen, bagaimana kemampuan itu menjangkau model selangkah demi selangkah, dan cara meninjau kemampuan sebelum memercayainya (bagian 5 opsional)
* Biaya permintaan pertama, proses agen, dan seluruh pelajaran sebelum Anda menjalankannya

## Apa Itu Microsoft Foundry?

**Microsoft Foundry** adalah platform cloud Microsoft untuk membangun aplikasi dan agen AI. Anda mengatur pekerjaan dalam sebuah **proyek**. Proyek menampung **deployment model**, agen dan koneksi Anda ke sumber daya lain, serta memiliki satu alamat web, yaitu **endpoint proyek**. Kode Anda masuk dengan **Microsoft Entra ID**, layanan masuk yang melindungi akun Azure Anda, dan layanan menentukan hal yang boleh dilakukan akun Anda melalui sebuah **peran**.

Beberapa istilah yang digunakan dalam tambahan ini:

| Istilah | Artinya di sini |
|---|---|
| Proyek Foundry | ruang kerja di langganan Azure Anda yang menampung deployment, agen, dan koneksi |
| endpoint proyek | alamat web proyek Anda, dalam format `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Ini bukan rahasia, tetapi jangan mengunggahnya secara publik |
| deployment model | salinan model bernama yang dapat dipanggil oleh proyek Anda. Pembuat deployment memilih namanya, jadi nama deployment hanyalah nama panggilan, bukan bukti model apa yang digunakan |
| Responses API | format permintaan yang digunakan skrip untuk mengirim prompt dan mendapatkan jawaban. Pada endpoint proyek, format ini kompatibel dengan OpenAI Responses API |
| Microsoft Entra ID | layanan masuk Microsoft. Anda masuk sekali dengan `az login`, lalu skrip menggunakan kembali sesi masuk tersebut. Tidak ada kunci API yang digunakan |
| peran | sekumpulan izin di Azure. Peran dengan hak minimum untuk tambahan ini adalah **Foundry User** (lihat [Peran yang Anda Perlukan](#the-role-you-need-foundry-user)) |
| token | sepotong kecil teks, kira-kira sepanjang kata pendek atau sebagian kata. Model membaca dan menulis token, dan layanan biasanya mengenakan biaya per token |
| agen prompt | model, instruksi, dan alat opsional yang disimpan dalam proyek Anda dengan nama dan nomor versi |
| alat | fungsi biasa yang mungkin *meminta* kode Anda untuk dijalankan. Di sini alat tersebut hanya mencari pelajaran kursus dan tidak mengubah apa pun |
| Microsoft Agent Framework | pustaka sumber terbuka Microsoft untuk membangun agen di Python dan .NET. Tambahan ini menggunakan paket Python-nya |

Nama Foundry telah beberapa kali berubah. Halaman dan cuplikan layar lama mungkin menyebutnya *Azure AI Foundry* atau *Azure AI Studio*, dan nama perannya juga telah berubah. Portal Foundry memiliki **toggle Foundry Baru** . Pastikan fitur ini aktif karena langkah-langkah berikut merujuk pada portal baru.

## Foundry Local atau Proyek Foundry yang Di-host?

Kedua jalur menggunakan kata *Foundry*, tetapi keduanya adalah hal yang berbeda. Foundry Local menjalankan model di komputer Anda. Proyek Foundry yang di-host menjalankannya di cloud.

| | Foundry Local ([tambahan lainnya](../X2-FoundryLocal/README.md)) | Proyek Foundry yang di-host (tambahan ini) |
|---|---|---|
| Lokasi model dijalankan | di komputer Anda sendiri | di cloud, di wilayah Azure tempat deployment Anda berada |
| Yang Anda perlukan | tanpa akun, kunci, atau pembayaran | langganan Azure, proyek Foundry, deployment model, dan sebuah peran |
| Biaya | tidak ada biaya layanan. Layanan ini menggunakan prosesor dan disk komputer Anda | biasanya dikenai biaya per token, jadi setiap proses menimbulkan biaya |
| Masuk | tidak diperlukan | Microsoft Entra ID (`az login`) |
| Model yang digunakan | model yang Anda pilih dan unduh | model di balik nama deployment Anda. Nama bukan identitas, jadi skrip 01 membacanya kembali |
| Tujuan teks Anda | prompt dan jawaban diproses di komputer Anda | prompt Anda dikirim ke layanan. Hanya gunakan data rekaan atau data yang penggunaannya telah disetujui |
| Pihak yang menjaga ketersediaan model | Anda, sebagai file di disk Anda | layanan dan pemilik deployment. Model dihentikan sesuai jadwal yang diumumkan |
| Kemungkinan masalah | unduhan besar, komputer lambat | masalah masuk atau peran, batas kuota (HTTP 429), deployment yang hilang atau dihentikan, tagihan tak terduga |
| Cocok untuk | belajar tanpa akun | proyek kelas bersama, agen yang disimpan oleh layanan untuk Anda, dan melatih kebiasaan yang diperlukan proyek nyata |

Jika Anda baru mengenal semua ini, kerjakan dahulu [tambahan Foundry Local](../X2-FoundryLocal/README.md) . Ini adalah langkah pertama: tidak memerlukan langganan dan mengajarkan gagasan penilaian yang digunakan kembali dalam tambahan ini.

Model yang di-host juga dapat dipanggil langsung melalui alamat sumber daya Azure yang menampungnya, tanpa proyek. Jalur itu tidak memiliki agen, evaluasi, atau alat platform Foundry, jadi tambahan ini tidak menggunakannya dan kami belum mengujinya.

## Siapa Memiliki Apa?

Skrip 01 adalah kasus paling sederhana: kode Anda mengirim prompt langsung ke deployment di proyek, dan tidak ada yang disimpan selain respons (lihat [Biaya](#cost)). Skrip 03 dan 04 menambahkan *agen*, dan kata *agen* dapat merujuk pada dua hal berbeda. Baca tabel ini sebelum menjalankan skrip 04:

| | Jalur 1: milik aplikasi (`Agent` + `FoundryChatClient`) | Jalur 2: dikelola layanan (`FoundryAgent`) |
|---|---|---|
| Apa itu | sebuah `Agent` objek yang berada dalam proses Python Anda dan memanggil deployment Anda | klien untuk agen yang disimpan di proyek Anda dan ditetapkan berdasarkan nama serta nomor versi |
| Pihak yang memiliki instruksi dan rubrik | skrip Anda | versi agen yang disimpan (skrip 04 membuat agen sementara dari teks yang sama) |
| Pihak yang mendeklarasikan alat | skrip Anda | versi agen yang disimpan |
| Pihak yang menjalankan fungsi | skrip Anda | skrip Anda. Layanan tidak pernah menjalankan `lookup_lesson`; layanan meminta kode Anda untuk menjalankannya |
| Model yang digunakan | deployment yang disebutkan di `FOUNDRY_MODEL_DEPLOYMENT` | model (atau koneksi) yang tersimpan di dalam versi agen. Agent Framework tidak menerima pengaturan model untuk jalur ini |
| Yang disimpan di proyek Anda | respons, disimpan selama 30 hari secara default | agen dan versinya, serta respons |
| Yang harus Anda bersihkan | tidak ada yang Anda buat secara manual | agen sementara. Skrip menghapusnya dalam blok `finally` finally |
| Yang Anda bayar | token model | token model (proses agen dikenai biaya untuk pemanggilan modelnya ditambah alat apa pun; tambahan ini tidak menggunakan alat sisi layanan) |

* **Setiap pertanyaan dimulai dari awal** di kedua jalur. Dalam satu pertanyaan, permintaan lanjutan setelah pemanggilan alat merujuk ke respons sebelumnya melalui ID-nya: kedua jalur mengirim `previous_response_id` untuk permintaan lanjutan tersebut. Pengujian langsung kami memastikan bahwa layanan nyata menerima permintaan lanjutan ini dalam skrip 03 dan di kedua jalur skrip 04.
* Agen `Agent` dalam proses Python Anda **bukan** agen yang di-host Foundry. Deployment agen yang di-host dan pembangunan sistem dengan beberapa agen berada di luar cakupan tambahan ini.
* Skrip tidak menggunakan Assistants API lama (threads and runs) dan tidak menggunakan fitur yang hanya tersedia dalam pratinjau.

## Sebelum Memulai

Dalam kelas, pengajar biasanya menyiapkan proyek, deployment, dan peran. Jika Anda bekerja sendiri, [panduan cepat Microsoft untuk menyiapkan sumber daya Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) menjelaskan caranya.

| Yang Anda perlukan | Detail |
|---|---|
| Langganan Azure | milik Anda, sekolah, atau pengajar Anda. Tambahan ini dapat menimbulkan biaya, jadi baca [Biaya](#cost) terlebih dahulu |
| Proyek Foundry | yang dibuat di portal Foundry di [ai.azure.com](https://ai.azure.com) dengan toggle **Foundry Baru** aktif. Anda memerlukan endpoint proyeknya |
| Deployment model di proyek tersebut | deployment dengan model yang mendukung Responses API dan pemanggilan alat, di wilayah tempat Anda memiliki kuota. Tambahan ini tidak merekomendasikan model: tanyakan kepada pengajar deployment mana yang harus digunakan. Model tersebut sebaiknya tetap tersedia setidaknya enam bulan setelah kelas Anda, jadi periksa tanggal penghentiannya |
| Masuk dengan Microsoft Entra | Azure CLI, dengan sesi masuk menggunakan `az login` ([pasang di sini](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Peran | **Foundry User** pada proyek atau sumber daya Foundry Anda (lihat di bawah) |
| Python | 3.11 hingga 3.14. Skrip berhenti dengan pesan jika versinya di luar rentang ini. Pengujian langsung kami menggunakan Python 3.13.14 di Windows. Pengujian offline kami berhasil di Windows dengan Python 3.11, 3.12, 3.13, dan 3.14 |
| Ruang disk | sekitar 110 MB untuk paket Python |
| Waktu | diukur sekali di Windows, jadi bukan jaminan: skrip 01 memerlukan sekitar 10 detik, skrip 03 sekitar 24 detik (pembuatan agen memerlukan sekitar 11 detik), skrip 04 dengan `--limit 5` memerlukan sekitar 36 detik, dan skrip 04 secara keseluruhan sekitar 78 detik. Proses masuk dapat menambah sekitar satu detik saat pustaka masuk mencoba sumber kredensial lain sebelum menggunakan `az login` sesi. Saat pertama kali dijalankan, setiap skrip mungkin memerlukan waktu lebih lama karena Python memuat paket berukuran besar (30 hingga 60 detik dalam beberapa pengujian offline kami pada komputer Windows yang sibuk) |

Jika Anda belum menyiapkan Python untuk kursus ini, mulailah dengan [Cara menjalankan kode](../../0-course-setup/how-to-run.md).

### Peran yang Anda Perlukan: Foundry User

**Foundry User** adalah peran dengan hak minimum yang direkomendasikan Microsoft Learn bagi orang yang membangun dan menguji agen serta menggunakan model yang di-deploy. Mintalah peran ini, bukan Owner atau Contributor. **Kami belum memverifikasi bahwa Foundry User saja sudah memadai (BELUM DIVERIFIKASI):** akun yang kami gunakan untuk pengujian langsung juga memiliki peran yang lebih luas, jadi pengujian tersebut tidak menunjukkan apa yang dapat dilakukan hanya dengan Foundry User.

* **Nama:** Foundry User sebelumnya bernama **Azure AI User** hingga Microsoft mengubah nama peran Foundry. Izinnya tidak berubah. Halaman lama dan beberapa bagian portal mungkin masih menampilkan nama lama selama proses perubahan nama berlangsung.
* **Cakupan:** halaman peran Microsoft menyatakan bahwa peran harus diberikan pada **sumber daya Foundry**, dan ikhtisar SDK menyatakan pada **proyek Foundry**. Minta peran tersebut pada proyek, dan jika proses masuk atau panggilan masih gagal, minta peran tersebut pada sumber daya. Kami belum memverifikasi cakupan mana yang cukup untuk setiap panggilan dalam materi tambahan ini.
* **Hal yang tidak dapat dilakukannya:** membuat proyek atau akun, mengelola deployment model, atau menerbitkan agen. Materi tambahan ini tidak memerlukan hal-hal tersebut.
* **Pencarian hanya-baca:** skrip 01 dan 04 membaca detail deployment Anda, dan bagian 2 mencantumkan deployment serta koneksi. Pencarian ini berhasil dalam uji langsung kami, tetapi akun tersebut memiliki peran yang lebih luas, jadi kami belum memverifikasi apakah Foundry User saja dapat membacanya. Jika pencarian ditolak, skrip menyatakan bahwa identitas model `UNVERIFIED` dan melanjutkan dengan deployment yang Anda sebutkan. Skrip tidak pernah beralih ke deployment lain.
* **Siapa yang memberikan peran:** pemilik proyek atau sumber daya. Di portal Foundry, pemilik membuka **Kelola**, lalu **Detail proyek**, lalu **Pengguna**, lalu **Tambahkan pengguna**.
* **Dalam skrip:** Microsoft Learn menyarankan penggunaan ID definisi peran, bukan namanya, selama peluncuran perubahan nama. Materi tambahan ini tidak menetapkan peran apa pun dalam kode, jadi tidak memerlukan keduanya.

Skrip tidak pernah menggunakan kunci API. Kunci melewati pemeriksaan peran, jadi kami hanya menggunakan Microsoft Entra ID. Halaman [peran](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) memuat detailnya.

### Wilayah dan Kuota

Deployment berada di satu wilayah Azure, dan tidak semua model ditawarkan di setiap wilayah. Setiap deployment menggunakan **kuota**: batas yang ditetapkan per langganan, per wilayah, dan per model, serta diukur dalam token per menit. Jika banyak peserta berbagi satu deployment, atau Anda menjalankan skrip 04 beberapa kali berturut-turut, layanan mungkin menjawab **HTTP 429** (terlalu banyak permintaan). Skrip kemudian menampilkan "Batas laju atau kuota (HTTP 429)". Tunggu sebentar lalu jalankan lagi, atau minta kuota tambahan kepada instruktur Anda. Untuk menjalankan dengan skala lebih kecil, gunakan `python 04_agent_framework.py --limit 5`. Melihat kuota mungkin memerlukan peran lain, jadi tanyakan kepada instruktur Anda.

Baca selengkapnya di halaman Microsoft tentang [kuota](https://learn.microsoft.com/azure/foundry/how-to/quota) dan [ketersediaan wilayah](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Biaya

> **Menjalankan skrip ini tidak gratis.** Kami mengukur jumlah permintaan dan token sekali dalam uji langsung, tetapi kami tidak mencantumkan harga dan tidak dapat memberi tahu biaya uangnya. Gunakan bagian ini untuk memperkirakannya sebelum menjalankan apa pun.

* Jenis deployment standar mengenakan biaya **per token**: token dalam perintah Anda ditambah token dalam jawaban. Jenis deployment *yang disediakan* mengenakan biaya kapasitas yang dipesan per jam, terlepas dari apakah kapasitas itu menangani permintaan atau tidak. Skrip 01 mencetak jenis deployment Anda.
* Penggunaan agen dikenai biaya untuk panggilan modelnya, ditambah alat apa pun yang dijalankan layanan. Materi tambahan ini tidak menggunakan alat sisi layanan.
* Kami tidak mencantumkan harga karena harganya bergantung pada model, wilayah, dan jenis deployment. Gunakan [panduan untuk memperkirakan biaya](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) dengan daftar harga Anda sendiri.

| Skrip | Permintaan yang dikirim (setidaknya) | Di antaranya panggilan model (setidaknya) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| daftar di bagian 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (seluruh 20 pertanyaan) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (seluruh 20 pertanyaan) | 41 | 40 |

*Permintaan* mencakup pencarian hanya-baca serta panggilan pembuatan dan penghapusan agen. *Panggilan model* adalah permintaan Responses yang menggunakan token. Jumlahnya adalah **minimum**: karena jumlah ini mengasumsikan model memanggil alat sekali untuk pertanyaan alat, dan tidak pernah untuk pertanyaan pelabelan. Jika model lebih sering memanggil alat, skrip mengirim lebih banyak permintaan, hingga batas tetap. Dalam uji langsung kami, skrip 04 lengkap mengirim 49 permintaan, 45 di antaranya panggilan model, karena dalam Rute 2 model memanggil alat untuk satu pertanyaan pelabelan. Untuk skrip 05, minimum adalah satu pencarian deployment ditambah satu panggilan model per pertanyaan di masing-masing dari dua proses. Setiap kali model memuat keterampilan atau membaca salah satu berkasnya, proses B mengirim satu panggilan model tambahan (hingga 3 tambahan per pertanyaan), dan setiap panggilan tersebut mengulang teks keterampilan, sehingga token input bertambah. Dalam satu uji langsung kami, `--limit 5` mengirim 13 panggilan model (5 pada proses A dan 8 pada proses B), dan proses B membaca 6.706 token input, dibandingkan 624 pada proses A.

Satu kali proses lengkap skrip 04 menggunakan sekitar 10.000 hingga 15.000 token. Ini perkiraan kasar berdasarkan ukuran perintah. Dalam satu uji langsung kami, jumlah token yang terukur sekitar 12.400 untuk kedua rute sekaligus. Skrip 04 mencetak jumlah sebenarnya setelah selesai.

* Data biaya dapat memerlukan waktu 8 hingga 24 jam untuk muncul di Azure. Anggaran di Azure Cost Management mengirim peringatan, tetapi tidak menghentikan pengeluaran. Lihat [Mengelola biaya](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Hapus yang tidak lagi diperlukan (lihat [Langkah 9](#step-9-clean-up)).

## Langkah-langkah

Jalankan setiap perintah dari folder ini (`lessons/X-Extras/X3-Foundry`), di jendela terminal yang sama.

### Langkah 1: Buat lingkungan virtual dan instal paket

Sebuah **lingkungan virtual** adalah folder pribadi untuk paket Python. Menggunakannya akan menjaga paket ini terpisah dari `ai4beg` lingkungan kursus.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS atau Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` mengunci versi persis yang kami uji. Versi yang lebih baru tersedia, tetapi belum kami uji. Jika Anda melakukan pemutakhiran, jalankan pengujian luring terlebih dahulu (lihat [Menjalankan Pengujian Luring](#run-the-offline-tests)).

### Langkah 2: Masuk

```text
az login
```

Jendela browser akan terbuka. Pilih akun yang memiliki peran **Foundry User** Jika Anda tergabung dalam beberapa tenant (organisasi), tambahkan `--tenant <your-tenant-id>` untuk memilih tenant yang tepat.

Skrip menggunakan `DefaultAzureCredential`, yang mencari sesi masuk di komputer Anda, termasuk sesi `az login` Anda. Skrip mencoba beberapa sumber secara berurutan, dan yang pertama adalah kumpulan `AZURE_` variabel lingkungan. Jika Anda menetapkan variabel semacam itu untuk pekerjaan lain, Anda mungkin masuk sebagai identitas tersebut. Jika kesalahan izin membuat Anda heran, hapus variabel itu dari terminal ini, lalu jalankan `az account show` untuk melihat akun yang `az login` sedang digunakan.

### Langkah 3: Tetapkan dua variabel lingkungan

Sebuah **variabel lingkungan** adalah pengaturan bernama yang diteruskan terminal ke program yang Anda mulai darinya. Skrip membaca pengaturannya dari dua variabel berikut:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS atau Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Ganti setiap penanda tempat, termasuk tanda kurung sudut.

* **`FOUNDRY_PROJECT_ENDPOINT`:** buka [ai.azure.com](https://ai.azure.com) dengan tombol **New Foundry** dalam keadaan aktif, pilih proyek Anda, lalu salin endpoint proyek dari halaman sambutan proyek. Beberapa halaman menyebut halaman itu *Beranda* atau *Ikhtisar*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** nama *deployment* bukan nama model. Lihat di bagian **Build**, lalu **Models** (di beberapa halaman disebut **Build**, lalu **Deployments**). Nama menu dapat berubah, jadi jika Anda tidak dapat menemukannya, tanyakan kepada instruktur Anda.

Hanya dua pengaturan ini yang dibaca oleh skrip. Pustaka masuk juga membaca variabelnya sendiri `AZURE_` variabel (lihat Langkah 2). Skrip tidak membaca berkas `.env` , dan tidak ada pengaturan yang memiliki nilai bawaan. Ini disengaja: skrip tidak akan pernah menggunakan model yang tidak Anda pilih. Jika suatu pengaturan tidak ada, skrip akan berhenti dan memberi tahu Anda. Jangan masukkan kunci ke variabel ini, dan jangan komit variabel tersebut. Anda harus menetapkannya lagi di setiap jendela terminal baru.

### Langkah 4: Kirim respons pertama

```text
python 01_first_response.py
```

Skrip melakukan dua hal:

1. Skrip **mencari** deployment Anda (secara hanya-baca) dan mencetak informasi yang menurut proyek Anda berada di balik nama tersebut: penerbit, model, versinya, jenis deployment, dan kemampuannya. Nama deployment hanyalah nama panggilan, jadi baca laporan ini sebelum memercayai jawaban apa pun. Laporan tidak dapat menampilkan cloud, wilayah, atau kebijakan pemutakhiran: periksa semua itu di portal, dan periksa [tanggal penghentian model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Skrip mengirim satu perintah singkat yang dibuat-buat ("Jelaskan apa itu perceptron dalam satu kalimat.") dengan `responses.create`, lalu mencetak jawaban, nama yang dilaporkan layanan dalam baris `Model:` baris (dalam uji langsung kami, nama deployment yang ditampilkan; baca laporan deployment di atasnya untuk mengetahui model sebenarnya), latensi, dan jumlah token. Latensi mencakup proses masuk pertama Anda.

Biaya: 2 permintaan, 1 panggilan model. Jika pencarian ditolak, skrip menyatakan bahwa identitas model **TIDAK TERVERIFIKASI** dan mengirim perintah ke deployment yang Anda sebutkan. Skrip tidak pernah mencoba deployment lain.

### Langkah 5: Baca tentang koneksi model (opsional)

Buka [`02_model_connections.md`](02_model_connections.md). Bagian A adalah panduan untuk instruktur yang menyiapkan koneksi. Bagian B adalah latihan hanya-baca untuk peserta: salin skrip singkat ke dalam `list_models.py` lalu jalankan untuk mencantumkan deployment dan koneksi proyek Anda (hanya nama, model, dan jenis; tidak pernah alamat atau kunci).

```text
python list_models.py
```

Biaya: 2 permintaan, tanpa panggilan model.

### Langkah 6: Buat, panggil, dan hapus agen perintah

```text
python 03_prompt_agent.py
```

Skrip membuat agen perintah dengan nama unik sekali pakai (`ai4beg-disposable-` diikuti 12 karakter acak), membaca kembali versi yang tersimpan untuk menunjukkan model (atau koneksi) yang digunakannya, mengajukan satu pertanyaan pelabelan dan satu pertanyaan alat, lalu menghapus agen dalam blok `finally` finally, agar pembersihan tetap berjalan meskipun terjadi kegagalan. Biaya: 6 permintaan, 3 panggilan model. Dalam uji langsung kami, pembuatan agen memerlukan sekitar 11 detik, jadi jangan hentikan skrip saat sedang menunggu.

### Langkah 7: Bandingkan dua rute Agent Framework

Coba jalankan dalam skala kecil terlebih dahulu, lalu jalankan secara lengkap:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` hanya mengajukan N pertanyaan pertama dari 20 pertanyaan. Kedua rute menggunakan pertanyaan, instruksi, dan penilai yang sama, sehingga perbedaannya berasal dari pihak yang memiliki agen (lihat [Siapa Memiliki Apa?](#who-owns-what)). Rute 2 membuat satu agen sekali pakai, yang ditetapkan berdasarkan nama dan versi, lalu menghapusnya di akhir. Jika model atau koneksi yang Anda sebutkan tidak tersedia, atau terjadi kegagalan lain, skrip akan berhenti dengan pesan yang jelas. Skrip tidak beralih ke model lain.

Skrip juga memeriksa jalur alat. Alat, `lookup_lesson`, hanya menerima string dengan panjang 1 hingga 60 karakter, dan argumen yang tidak sesuai tidak akan pernah diteruskan ke fungsi.

### Langkah 8: Jalankan pertanyaan yang sama dengan dan tanpa keterampilan agen (opsional)

```text
python 05_agent_skill.py --limit 5
```

Sebuah **keterampilan agen** adalah folder yang berisi berkas bernama `SKILL.md`: deskripsi singkat di bagian atas, dan instruksi di bawahnya. Format ini merupakan spesifikasi terbuka (spesifikasi Agent Skills, yang ditautkan dari halaman Agent Framework di bagian [Referensi](#references)), dan Microsoft Agent Framework membaca folder seperti itu dari disk Anda sendiri. Keterampilan dalam folder ini adalah [`skills/support-triage/`](skills/support-triage/SKILL.md): teks biasa yang berisi saran pemecah seri untuk lima label. Skrip mencetak setiap langkah:

1. **Temukan.** Kode Anda membaca folder. Model hanya diberi tahu nama dan deskripsi keterampilan.
2. **Muat.** Ketika pertanyaan sesuai, model meminta keterampilan berdasarkan namanya (melalui `load_skill` alat). Kode Anda mengembalikan teks dari `SKILL.md`. Kode Anda menjalankan alat, bukan layanan.
3. **Baca selengkapnya.** Model mungkin meminta satu berkas tambahan dari folder (melalui `read_skill_resource` alat).

Proses A hanya menggunakan rubrik kursus. Proses B menggunakan rubrik, pertanyaan, dan penilai yang sama, ditambah keterampilan tersebut. Skrip mencetak kedua skor beserta penyebutnya, jumlah pertanyaan yang membuat model memuat keterampilan, serta permintaan dan token tambahan yang digunakan keterampilan itu. Model mungkin tidak pernah memuat keterampilan, dan skrip akan memberi tahu jika itu terjadi. **Satu kali proses dengan 5 atau 20 pertanyaan tidak dapat menunjukkan bahwa keterampilan itu bermanfaat**, dan keterampilan menambah token serta permintaan.

**Tidak ada yang disimpan di proyek Anda.** Rute 1 dimiliki aplikasi, jadi skill berjalan di proses Python Anda dan skrip tidak membuat agen, skill, atau objek lain di proyek. Tidak ada yang perlu dihapus. Ekstra ini tidak menggunakan fitur skill sisi layanan Foundry, yang menurut Microsoft Learn masih berstatus pratinjau; dukungan skill yang digunakan di sini ada di `agent-framework-core` paket `requirements.txt` yang sudah Anda instal, jadi tidak ada perubahan.

Skrip menjalankan peninjauan offline di bawah ini pada folder sebelum mengirim permintaan apa pun, dan berhenti jika skill tidak lolos.

#### Tinjau Skill Sebelum Menggunakannya

Skill adalah teks yang akan diikuti model, jadi perlakukan seperti kode yang Anda unduh. Gunakan hanya skill dari sumber yang Anda percayai, dan baca setiap file. Dokumentasi Agent Framework memberikan saran yang sama. Daftar periksa yang `skill_review.py` diterapkan secara otomatis:

* Nama folder sama dengan `name` di `SKILL.md` (huruf kecil, angka, dan tanda hubung tunggal, maksimal 64 karakter), dan `description` ada serta maksimal 1024 karakter.
* Hanya bidang dari spesifikasi Agent Skills yang boleh muncul. `allowed-tools`, yang menyetujui alat terlebih dahulu, ditolak.
* Hanya file `.md` dan `.txt` , maksimal 10 file, masing-masing 8.000 byte dan total 20.000 byte. Tidak ada skrip, file tersembunyi, tautan, atau byte yang tidak lazim.
* Tidak ada alamat web dan blok kode. Skill yang hanya berisi teks tidak memiliki keduanya.
* Tidak ada kalimat yang mencoba mengambil alih aplikasi, seperti "abaikan instruksi sebelumnya" atau "ungkapkan instruksi Anda".
* Setiap file yang disebutkan oleh `SKILL.md` ada.

Kemudian **Anda** membaca teksnya: apakah isinya hanya menjelaskan hal yang disebutkan dalam deskripsinya? Apakah teks itu meminta model melakukan, menyembunyikan, atau mengirim sesuatu? Skrip tidak dapat menilainya. Skrip menonaktifkan permintaan konfirmasi untuk kedua alat skill yang hanya membaca data, dan ini hanya dapat diterima untuk folder yang telah lolos peninjauan ini. Skill dengan skrip memerlukan permintaan konfirmasi yang aktif, dan ekstra ini tidak menyertakan skrip apa pun.

### Langkah 9: Bersihkan

* Skrip 03 dan 04 menghapus agen yang dibuatnya. Skrip 05 tidak membuat apa pun di proyek Anda. Meski begitu, buka daftar agen proyek Anda di portal Foundry, cari nama yang diawali dengan `ai4beg-disposable-`, lalu hapus yang masih tersisa. Jika Anda tidak dapat menemukan daftarnya, tanyakan kepada instruktur.
* Microsoft Learn menyatakan bahwa data respons disimpan secara default selama 30 hari, dan skrip tidak menghapusnya. Anda dapat [menghapus respons yang tersimpan menggunakan ID-nya](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Jika Anda membuat grup sumber daya hanya untuk pelajaran ini, minta pemiliknya menghapus grup tersebut, yang akan menghapus semua yang ada di dalamnya. Lakukan ini hanya jika tidak ada hal lain di sana, karena menghapus grup sumber daya juga menghapus penerapan di dalamnya.
* Tutup jendela terminal untuk menghapus variabel lingkungan dari jendela tersebut.

## Cara Membaca Output

Skrip 01, 03, 04, dan 05 masing-masing mencetak baris **Divalidasi langsung** terlebih dahulu (yang menjelaskan apa yang dijalankan dan tidak dijalankan secara langsung). Setelah itu:

* **Laporan penerapan** (skrip 01 dan awal skrip 04) menampilkan penerbit, model, versi, jenis penerapan, dan kemampuannya. Jika tertulis **TIDAK TERVERIFIKASI**, identitas model belum dikonfirmasi: periksa penerapan di portal dan catat hasilnya.
* **`Score: N of M correct; ...`** selalu menampilkan penyebutnya. Berikutnya ada **tabel kebingungan** . Setiap baris adalah label yang diharapkan, dan setiap kolom adalah jawaban model, jadi angka di luar diagonal menunjukkan kesalahan.
* **`Review one error by hand`** menyebutkan jawaban salah yang pertama, sehingga Anda dapat membacanya (lihat [Latihan evaluasi](#evaluation-exercise)).
* **`Usage`:** dalam skrip 03, *panggilan* menghitung permintaan model. Dalam skrip 04, *pertanyaan* menghitung proses agen, termasuk pertanyaan tentang alat, jadi jumlahnya satu lebih banyak daripada jumlah pertanyaan berlabel. Token mencakup setiap permintaan, termasuk permintaan tambahan setelah pemanggilan alat.
* **`Tool check`** menampilkan argumen yang dikirim model, hasilnya, dan baris terakhir yang menyatakan `The answer contains the lesson path the tool returned: yes` atau `no`. Tanda `no` dapat berarti model tidak pernah memanggil alat, atau mengabaikan hasilnya.
* **`Side by side`** (skrip 04) menampilkan kedua rute berdampingan: skor, jawaban yang bukan label, latensi rata-rata, token, dan baris alat.
* Di Rute 2, Agent Framework mencatat satu pemberitahuan bahwa deklarasi alat tidak dikirim bersama permintaan agen. Ini wajar: versi tersimpan sudah mendeklarasikan alat, dan kode Anda hanya menjalankan pemanggilannya.
* **Skrip 05** mencetak, untuk setiap proses, skor beserta penyebutnya, penggunaan, dan `Model calls counted from the responses`, yang dibaca dari respons, bukan diperkirakan. Proses B menambahkan `The model loaded the skill for N of M questions` serta pemanggilan alat skill, seperti `load_skill(support-triage)`. Jika tertulis `The model never called a skill tool`, skill tidak berpengaruh pada proses tersebut. Tabel berdampingan menunjukkan biaya skill dalam jumlah pemanggilan model dan token.

## Latihan evaluasi

Skrip 04 juga merupakan evaluasi kecil. Anda mengukur seberapa baik setiap rute memberi label pada pertanyaan, dan berlatih melaporkan hasilnya secara jujur. Pertanyaannya adalah kumpulan tetap berisi 20 pertanyaan rekaan dalam [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), empat untuk setiap label: `setup`, `notebook`, `concept`, `ethics` dan `other`. Ini adalah file yang sama dengan yang digunakan dalam ekstra Foundry Local, jadi Anda dapat membandingkan keduanya nanti.

1. **Buat prediksi terlebih dahulu.** Sebelum menjalankan skrip 04, catat berapa dari 20 pertanyaan yang menurut Anda akan dijawab dengan benar oleh setiap rute, dan label mana yang menurut Anda paling sering tertukar.
2. **Jalankan.** Jalankan `python 04_agent_framework.py --limit 5`, lalu jalankan keseluruhan proses.
3. **Baca rubrik.** Skornya dihitung dengan Python biasa, tanpa melibatkan model. Skor mengambil jawaban model, mengubahnya menjadi huruf kecil, mempertahankan kata pertama saja (hanya huruf), lalu membandingkannya dengan **label acuan**, jawaban yang kita tetapkan sebagai benar sebelum model melihat pertanyaan. Jika katanya bukan salah satu dari lima label, atau jawabannya kosong, hasilnya dihitung sebagai `invalid`. Jika jawabannya adalah label lain, berarti jawabannya salah.
4. **Cantumkan penyebutnya.** Laporkan "N dari 20", jangan hanya persentase. Jika Anda menggunakan `--limit`, nilai N lebih kecil.
5. **Baca tabel kebingungan.** Cari angka terbesar di luar diagonal.
6. **Tinjau satu kesalahan secara manual.** Skrip 04 mencetak jawaban salah pertama untuk setiap rute, jika ada. Tentukan apakah itu *kesalahan model*, label yang *dapat diperdebatkan* (orang lain mungkin juga memilih label dari model), atau *masalah penilai*. Misalnya, jawaban "Saya rasa ini pertanyaan tentang penyiapan" diberi skor `invalid` karena kata pertamanya adalah "saya". Model mungkin benar, tetapi penilaiannya ketat.
7. **Perhatikan latensi dan penggunaan.** Bandingkan latensi rata-rata dan jumlah token dari kedua rute. Pemanggilan pertama mencakup proses masuk, dan pertanyaan tentang alat memerlukan satu permintaan tambahan, jadi cermati angka-angka ini. Alat juga dapat mengalihkan model dari tugas pemberian label: dalam proses langsung kami, satu jawaban Rute 2 diberi skor `invalid` karena model memanggil `lookup_lesson` untuk pertanyaan pemberian label dan menjawab dengan jalur pelajaran, bukan label.
8. **Catat hasilnya.** Catat skor beserta penyebutnya, model dan versi dari laporan penerapan, jenis penerapan, tanggal, serta perubahan apa pun yang Anda buat pada instruksi. Jangan mencatat skor yang tidak dicetak oleh proses Anda sendiri. README ini sengaja tidak memuat skor apa pun.

Ingat dua batasan. Perbedaan satu atau dua jawaban antara rute tidak menunjukkan rute mana yang lebih baik: 20 pertanyaan terlalu sedikit, dan model dapat memberikan jawaban berbeda setiap kali. Selain itu, skrip tidak mengaktifkan pelacakan atau evaluasi sisi layanan. Foundry menyediakan keduanya. Jika instruktur meminta Anda mencobanya, gunakan data rekaan atau data yang penggunaannya disetujui, hapus detail pribadi terlebih dahulu, dan batasi ukuran prosesnya. Jangan gunakan model sebagai penilai di sini, karena kita menginginkan skor yang dapat Anda periksa secara manual.

Latihan opsional:

* Jalankan skrip lengkap dua kali tanpa perubahan. Apakah skornya berubah? Apa yang dapat Anda simpulkan tentang satu kali proses?
* Sebelum menjalankannya, perkirakan jumlah token dan biayanya berdasarkan tabel [Biaya](#cost) dan daftar harga Anda. Sehari kemudian, bandingkan perkiraan Anda dengan Azure Cost Management.
* Tambahkan kata kunci ke pelajaran di `LESSONS` dalam `foundry_common.py`, agar `lookup_lesson` menemukan topik yang Anda minati. Lalu jalankan pengujian offline.

## Penggunaan yang Bertanggung Jawab

* **Teks Anda meninggalkan komputer.** Prompt dikirim ke layanan cloud. Kirim hanya teks rekaan atau teks yang penggunaannya telah disetujui, dan jangan pernah mengirim rahasia atau data pribadi. Ke-20 pertanyaan di sini adalah rekaan.
* **Skor dari 20 pertanyaan bukanlah tolok ukur.** Laporkan skor beserta penyebutnya, versi model, jenis penerapan, tanggal, dan perubahan apa pun yang Anda buat pada instruksi.
* **Periksa teks model, bahkan setelah pemanggilan alat.** Alat mengembalikan jalur pelajaran dari tabel tetap, tetapi kalimat di sekelilingnya tetap dibuat oleh model.
* **Skill adalah teks yang diikuti model.** Gunakan hanya skill yang Anda percayai, baca setiap file sebelum menggunakannya, dan biarkan skrip serta permintaan persetujuan tetap nonaktif kecuali Anda sudah meninjau apa yang dijalankannya (lihat [Tinjau Skill Sebelum Menggunakannya](#review-a-skill-before-you-use-it)). Skill tidak menjamin jawaban yang benar: skill juga dapat menambah token, biaya, dan kesalahan baru.
* **Alat memerlukan pagar pengaman.** `lookup_lesson` menerima satu string pendek, membaca tabel tetap di memori, dan tidak pernah mengakses file atau jaringan. Argumen yang formatnya salah tidak akan menjalankan alat. Berikan alat kepada model hanya jika Anda bersedia menjalankan argumen apa pun yang dikirimnya.
* **Jangan simpan rahasia dalam file.** Skrip menggunakan Microsoft Entra ID, bukan kunci. Jangan masukkan kunci, token, dan file `.env` ke git. Endpoint proyek bukan rahasia, tetapi jangan mengunggahnya di isu publik.
* **Biaya dan kuota bersama.** Semua orang yang dapat memanggil suatu penerapan berbagi kuota dan tagihannya. Beri tahu instruktur sebelum menjalankan skrip 04 di kelas, dan hapus apa pun yang Anda buat.
* **Hak akses minimum.** Gunakan Foundry User, dan jangan pernah berbagi akun Owner.
* **Model dapat dihentikan.** Penerapan yang berfungsi hari ini mungkin berhenti berfungsi pada tanggal yang diumumkan. Periksa [jadwal penghentian](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) sebelum mengandalkan suatu model.

Untuk mempelajari lebih lanjut tentang pengembangan AI yang bertanggung jawab, lihat [pelajaran Etika AI](../../7-Ethics/README.md).

## Pemecahan Masalah

Ketika layanan membalas dengan kesalahan, skrip sengaja mencetak penjelasan singkat. Skrip tidak pernah mencetak endpoint Anda, isi permintaan, atau teks kesalahan mentah, dan penjelasannya diakhiri dengan "Tidak ada model, koneksi, atau endpoint lain yang dicoba."

| Yang Anda lihat | Artinya | Yang perlu dicoba |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (atau hal yang sama untuk `FOUNDRY_MODEL_DEPLOYMENT`) | pengaturan tidak tersedia di terminal ini | lakukan [Langkah 3](#step-3-set-two-environment-variables) di jendela yang sama |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | lingkungan virtual belum aktif, atau instalasi belum selesai | ulangi [Langkah 1](#step-1-create-a-virtual-environment-and-install-the-packages) dan aktifkan lingkungan di jendela ini |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | versi Python Anda di luar rentang yang didukung | buat lingkungan virtual dengan Python 3.11 hingga 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 atau 403, atau tidak ditemukan sesi masuk | jalankan `az login`, minta pemilik memeriksa peran Anda, dan periksa apakah ada `AZURE_` variabel (Langkah 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | endpoint atau nama penerapan salah | salin ulang keduanya dari portal. Nama yang dimaksud adalah nama penerapan, bukan nama modelnya |
| `The service rejected the request (HTTP 400). ...` | penerapan mungkin tidak ada, tidak tersedia, atau tidak dapat digunakan untuk panggilan ini. Dalam proses langsung kami, jawaban ini juga muncul untuk referensi `<connection-name>/<model-name>` yang dibuat-buat | tanyakan kepada instruktur, dan pastikan modelnya berfungsi dengan Responses API dan alat |
| `Rate or quota limit (HTTP 429). ...` | kuota penerapan sudah habis | tunggu sebentar lalu jalankan lagi, gunakan `--limit 5`, atau minta tambahan kuota |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | permintaan tidak mendapatkan jawaban | periksa jaringan, VPN atau proksi yang digunakan, serta endpoint proyek |
| pesan yang menyatakan *koneksi* alih-alih *deployment* | Anda mengatur `FOUNDRY_MODEL_DEPLOYMENT` ke koneksi proyek, dan koneksi tersebut tidak ada, tidak tersedia, atau tidak diizinkan | baca [`02_model_connections.md`](02_model_connections.md). Skrip berhenti dan tidak beralih ke deployment native |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | pencarian tidak memberikan jawaban yang dapat digunakan. HTTP 404 berarti proyek Anda tidak memiliki deployment dengan nama tersebut. HTTP 401 atau 403 berarti akun Anda mungkin tidak diizinkan membaca deployment | proses tetap berjalan. Untuk 404, periksa namanya. Untuk 401 atau 403, tanyakan kepada instruktur Anda. Bagaimanapun, periksa deployment di portal dan catat temuan Anda |
| `Stopped during <stage>.` | skrip 04 menyebutkan langkah tempat skrip berhenti, lalu menjelaskan penyebabnya seperti di atas | atasi penyebabnya, lalu jalankan kembali |
| `The skill folder failed the offline review, so no request was sent (N problems)` | skrip 05 menemukan masalah di `skills/support-triage/`, seperti nama yang berubah, tautan, atau skrip. Tidak ada yang dikirim ke layanan | baca setiap masalah yang ditampilkan, perbaiki file, atau pulihkan dengan `git checkout -- skills`. Jangan nonaktifkan pemeriksaan |
| `The model never called a skill tool, so the skill had no effect on this run.` | model menjawab hanya berdasarkan rubrik, dan hal itu diperbolehkan. Skill ditawarkan, bukan diwajibkan | tidak ada yang rusak. Baca skornya sebagai hasil proses tanpa skill. Coba lagi, atau baca pertanyaannya untuk melihat apakah pertanyaan itu sesuai dengan deskripsi skill |
| `WARNING: could not delete the disposable agent '<name>' ...` | pembersihan gagal, jadi agen mungkin masih ada | hapus agen tersebut di portal Foundry. Agen dari tambahan ini diawali dengan `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (skrip 04) atau `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (skrip 03) | model menjawab tanpa alat | model terkadang melakukan ini. Jalankan kembali dan laporkan hasilnya apa adanya. Model yang tidak pernah memanggil alat tidak cocok untuk lab ini |
| `N answers did not end normally: ...` | layanan menghentikan beberapa jawaban lebih awal, sehingga skor mungkin lebih rendah dari sebenarnya | baca alasan yang ditampilkan, lalu coba lagi |
| Agent Framework mencatat pemberitahuan tentang deklarasi alat (Rute 2) | sesuai harapan, lihat [Cara Membaca Output](#how-to-read-the-output) | tidak perlu melakukan apa pun |
| PowerShell menolak untuk berjalan `Activate.ps1` | eksekusi skrip dibatasi di komputer Anda | jalankan Python langsung dari lingkungan: `.venv\Scripts\python.exe 01_first_response.py` |
| awal pertama yang lambat | paket-paketnya berukuran besar | tunggu. Dalam beberapa uji coba offline kami, setiap kali mulai membutuhkan waktu 30 hingga 60 detik di komputer Windows yang sibuk. Dalam proses langsung kami, skrip 01 memerlukan sekitar 10 detik secara keseluruhan |

## Yang Kami Uji dan yang Tidak Kami Uji

| Hal | Status | Detail |
|---|---|---|
| Uji offline di `tests/` | **Dijalankan** | semuanya berhasil di Windows dengan Python 3.11, 3.12, 3.13, dan 3.14: pada 3.13.14 di lingkungan lab kami, dan pada versi lainnya di lingkungan virtual baru yang dibuat dari `requirements.txt`. Uji ini memeriksa bentuk permintaan, penilai, pengaman alat, pembersihan, serta README ini terhadap layanan palsu. Satu pengujian, yaitu perbandingan dataset dengan tambahan Foundry Local, dilewati jika folder tersebut tidak ada |
| Skrip 01, respons pertama | **Dijalankan sepenuhnya** | satu proses langsung terhadap proyek Foundry dengan deployment GlobalStandard gpt-5.4-mini, 2026-12-11, menggunakan deployment native: 2 permintaan, 1 panggilan model, sekitar 10 detik, status respons `completed`. Laporan deployment cocok dengan deployment tersebut, dan `Model:` baris tersebut menampilkan nama deployment |
| Daftar di bagian 2 dari `02_model_connections.md` | **Dijalankan sepenuhnya** | 2 permintaan hanya-baca. Daftar deployment menampilkan deployment kami beserta model, versi, dan jenisnya, sedangkan daftar koneksi kosong. Akun tersebut memiliki peran yang lebih luas daripada Foundry User, jadi ini tidak menunjukkan apa yang dapat dibaca oleh Foundry User saja |
| Skrip 03, agen prompt | **Dijalankan sepenuhnya** | 6 permintaan, 3 panggilan model, sekitar 24 detik (pembuatan agen memerlukan sekitar 11 detik). Versi yang tersimpan menggunakan deployment tersebut, proses bolak-balik alat berjalan dengan baik, agen dihapus, dan pencarian berikutnya tidak menemukan agen kami yang tersisa |
| Skrip 04 dengan `--limit 5` | **Dijalankan (uji asap)** | 18 permintaan, 14 panggilan model, sekitar 36 detik. Kedua rute menjawab benar 4 dari 5 pertanyaan |
| Skrip 04, semua 20 pertanyaan | **Dijalankan sepenuhnya** | 49 permintaan, 45 panggilan model (tabel biaya mencantumkan nilai minimum), sekitar 78 detik, sekitar 12.400 token. Rute 1 menjawab benar 18 dari 20 pertanyaan dan Rute 2 menjawab benar 17 dari 20, dengan satu jawaban `invalid` jawaban (lihat [Latihan evaluasi](#evaluation-exercise)). Ini hanya satu kali proses: skor tersebut tidak menunjukkan rute mana yang lebih baik |
| Skrip 05 dengan `--limit 5` | **Dijalankan (uji asap)** | satu proses langsung dengan Python 3.13.14 terhadap jenis deployment yang sama, 2026-12-12, sekitar 32 detik: 13 panggilan model (5 pada proses A, 8 pada proses B) ditambah pencarian deployment, dan tidak ada agen yang tersisa di daftar agen proyek setelahnya. Model memuat skill untuk 3 dari 5 pertanyaan. Kedua proses menjawab benar 4 dari 5 pertanyaan dan melakukan kesalahan yang sama, jadi proses ini tidak menunjukkan apakah skill membantu. Proses B menggunakan 6.706 token input, dibandingkan dengan 624 pada proses A. Skrip 05 untuk semua 20 pertanyaan **tidak dijalankan** |
| Nama deployment yang salah atau referensi koneksi yang dibuat-buat | **Dijalankan** | nama deployment yang tidak dikenal menghasilkan HTTP 404 dan referensi `<connection-name>/<model-name>` yang dibuat-buat menghasilkan HTTP 400 (koneksi tidak ditemukan). Skrip 01, 03, dan 04 berhenti dengan pesan yang tercantum di [Pemecahan Masalah](#troubleshooting). Skrip 03 tetap menghapus agennya, dan skrip 04 tidak mencoba Rute 2 maupun model lain |
| Koneksi proyek yang sebenarnya dan bagian A dari `02_model_connections.md` | **Tidak dijalankan** | proyek kami tidak memiliki koneksi, jadi yang dicoba hanya referensi yang dibuat-buat |
| Foundry User sebagai satu-satunya peran | **Belum diverifikasi** | akun yang kami gunakan untuk proses langsung juga memiliki peran yang lebih luas. Rekomendasi Microsoft Learn merupakan satu-satunya bukti bahwa Foundry User saja sudah memadai |
| Argumen alat yang tidak valid, langsung | **Tidak dijalankan** | kami tidak dapat membuat model sungguhan mengirimkannya. Uji offline memastikan bahwa argumen tersebut tidak pernah menjalankan alat |
| HTTP 429 (kuota) | **Tidak dijalankan** | pengujian ini memerlukan deployment dengan kuota rendah |
| Model atau jenis deployment lainnya | **Tidak dijalankan** | proses langsung menggunakan satu deployment |
| Pemeriksaan siklus hidup model dalam proses langsung kami | **Ditolak** | pada 2026-12-11, pemeriksaan siklus hidup kursus (`etc/model-preflight`) menolak deployment ini sebagai sampel jangka panjang. Microsoft Learn mencantumkan tanggal penghentian model (2027-09-21) tetapi tidak mencantumkan tanggal depresiasi, dan kebijakannya menetapkan tahap depresiasi—setelah itu hanya pelanggan yang sudah ada yang dapat menggunakan model—pada 12 bulan setelah peluncuran, sekitar 2027-03-17. Tanggal tersebut berada dalam rentang enam bulan yang diminta kursus ini. Kami juga tidak memeriksa kebijakan peningkatan deployment. Karena itulah tambahan ini tidak menyebutkan model yang harus Anda deploy: jalankan pemeriksaan pada model pilihan Anda |
| Semua hal lainnya yang menjelaskan perilaku langsung | **Tidak dijalankan** | informasi ini berasal dari Microsoft Learn dan kode sumber paket yang terpasang |
| Skrip dengan proyek sungguhan pada Python 3.11, 3.12, dan 3.14 | **Tidak dijalankan** | kami menjalankan uji offline pada versi-versi tersebut, tetapi tidak menjalankan skripnya. Proses langsung kami menggunakan Python 3.13.14 di Windows |
| macOS dan Linux | **Tidak dijalankan** | perintah bash disusun berdasarkan perintah PowerShell dan belum pernah dijalankan |
| Langkah-langkah di portal dan nama peran | **Tidak dijalankan** | informasi ini berasal dari Microsoft Learn sebagaimana yang kami baca. Kami tidak menelusuri portalnya, dan nama menu dapat berubah |
| Rilis paket yang lebih baru | **Tidak dijalankan** | ada rilis yang lebih baru daripada versi yang dipatok di `requirements.txt`. Lakukan peningkatan hanya setelah Anda menjalankan ulang uji offline |

## Jalankan Uji Offline

Pengujian di `tests/` tidak memerlukan akun, proses masuk, maupun jaringan. Pengujian menggunakan kredensial palsu dan layanan palsu dalam proses yang sama, serta memeriksa setiap permintaan yang dibuat oleh skrip: jalur endpoint, kolom isi, bahwa rute Responses proyek tidak menyertakan `api-version`, skema alat, dan pin versi agen. Pengujian juga memeriksa penilai, pengaman alat, dan pembersihan, serta memastikan README ini dan `02_model_connections.md` sesuai dengan kode: pesan yang dikutip, tabel biaya, versi yang dipatok, dan skrip daftar di bagian 2.

```text
python -m unittest discover -s tests
```

Jalankan dari folder ini dengan lingkungan virtual yang aktif. Dalam pengujian kami, proses ini memerlukan sekitar 8 detik di komputer yang tidak sibuk dan beberapa menit di komputer yang sangat sibuk, terutama karena Python memuat paket-paket berukuran besar. Anda akan melihat `OK` di bagian akhir. Satu pengujian yang membandingkan dataset dengan salinan dari tambahan Foundry Local akan dilewati jika folder tersebut tidak ada.

Lulus dalam pengujian ini menunjukkan bahwa *kode* membuat permintaan seperti yang kami harapkan. Pengujian ini **tidak** menunjukkan bahwa layanan Foundry sungguhan menerimanya: proses langsung pada tabel di atas merupakan pemeriksaan terpisah dan hanya mencakup hal-hal yang tercantum di tabel.

## File di Folder Ini

| File | Isinya |
|---|---|
| `README.md` | pelajaran ini |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | mencari deployment, lalu mengirimkan satu prompt melalui Responses API |
| [`02_model_connections.md`](02_model_connections.md) | panduan instruktur dan latihan hanya-baca untuk pelajar tentang deployment native dan koneksi proyek |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | membuat, memanggil, dan menghapus agen prompt sementara |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | menjalankan pertanyaan yang sama melalui dua rute Agent Framework dan membandingkannya |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | opsional: menjalankan pertanyaan yang sama dengan dan tanpa skill agen berbasis teks saja |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | pemeriksaan offline untuk folder skill (hanya pustaka standar, tanpa jaringan). Skrip 05 menjalankannya sebelum mengirim permintaan apa pun |
| [`skills/`](skills/support-triage/SKILL.md) | skill yang digunakan skrip 05: `support-triage/SKILL.md` dan `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | helper yang digunakan bersama oleh skrip: instruksi, penilai, alat, dan pesan kesalahan. Tidak ada panggilan jaringan |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 pertanyaan rekaan dengan label acuan, file yang sama seperti dalam tambahan Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | versi paket persis yang kami uji |
| `tests/` | pengujian offline |

## Referensi

* [Menyiapkan sumber daya Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Kontrol akses berbasis peran untuk Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Ringkasan Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Panduan memulai cepat Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Panduan memulai cepat agen prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Model yang terhubung](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry sebagai penyedia model](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: skill agen](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), yang menautkan ke spesifikasi Agent Skills terbuka
* [Kuota](https://learn.microsoft.com/azure/foundry/how-to/quota) dan [ketersediaan kawasan](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Jenis deployment](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) dan [penagihan throughput yang disediakan](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Konsep penagihan](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [memperkirakan biaya](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) dan [mengelola biaya](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Jadwal penghentian model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Menginstal Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Langkah Berikutnya

* Baca [`02_model_connections.md`](02_model_connections.md) jika Anda melewatinya.
* Lihat perbandingan model di komputer Anda sendiri dengan [Foundry Local](../X2-FoundryLocal/README.md).
* Baca [pelajaran Etika AI dari kursus](../../7-Ethics/README.md), dan pertahankan kebiasaan dari latihan Evaluasi: laporkan penyebutnya, tinjau satu kesalahan secara manual, dan jangan pernah mengarang skor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->