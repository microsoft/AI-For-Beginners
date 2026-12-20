# Gunakan Microsoft Foundry dalam Cloud (Tambahan Pilihan)

> **Disahkan secara langsung menggunakan projek Foundry dengan penggunaan GlobalStandard gpt-5.4-mini, 2026-12-11**, dengan penggunaan natif sahaja. **Tidak disahkan secara langsung:** sambungan projek, model lain, Foundry User sebagai satu-satunya peranan, had HTTP 429, argumen alat yang cacat format dan mana-mana sistem selain Windows dengan Python 3.13 (lihat [Perkara yang Kami Uji dan yang Tidak Kami Uji](#what-we-tested-and-what-we-did-not)).
>
> **Tambahan ini memerlukan langganan Azure dan mungkin melibatkan kos** (lihat [Kos](#cost)). Jika anda tidak mempunyai langganan, mulakan dengan [Foundry Local](../X2-FoundryLocal/README.md), yang menjalankan model pada komputer anda sendiri tanpa akaun.

Selamat datang! Dalam kebanyakan kursus ini, kod anda berjalan pada komputer anda sendiri. Tambahan pilihan ini menunjukkan perubahan yang berlaku apabila model berjalan dalam **awan**, dalam **projek Microsoft Foundry** milik anda atau pengajar anda. Anda akan menghantar permintaan pertama, mempelajari cara model mencapai projek, mencipta dan memanggil **ejen prompt**, yang kecil, kemudian menjalankan 20 soalan pelabelan yang sama melalui dua laluan **Microsoft Agent Framework**, supaya anda boleh membandingkan laluan tersebut menggunakan rubrik tetap yang sama.

Tiada pelajaran lain bergantung pada pelajaran ini, jadi anda boleh melangkaunya sekarang dan kembali pada bila-bila masa.

| Bahagian | Fail | Perkara yang anda lakukan |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Kenal pasti model di sebalik nama penggunaan anda, kemudian hantar satu prompt rekaan yang ringkas |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Pelajari dua cara model mencapai projek dan senaraikan perkara yang dimiliki oleh projek anda (baca sahaja) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Cipta ejen prompt berversi dengan nama sementara, panggilnya dan padamkannya |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Jalankan soalan dan rubrik yang sama melalui dua laluan Agent Framework, kemudian bandingkan hasilnya |
| 5 (pilihan) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Jalankan soalan yang sama dengan dan tanpa **kemahiran ejen**, teks sahaja yang kecil, dan lihat bila model memuatkannya |

## Perkara yang Akan Anda Pelajari

* Maksud projek Foundry, titik akhir projek dan penggunaan model
* Cara log masuk dengan Microsoft Entra ID dan bukannya kunci API, serta peranan yang anda perlukan
* Cara menghantar permintaan kepada Responses API menggunakan Azure AI Projects SDK, dan cara menyemak model sebenar di sebalik nama penggunaan
* Perbezaan antara penggunaan natif dengan sambungan projek kepada model dalam sumber lain
* Cara mencipta, memanggil dan memadam ejen prompt berversi
* Perbezaan ejen milik aplikasi dengan ejen terurus perkhidmatan, menggunakan tugas dan rubrik yang sama
* Cara memberikan markah pada jawapan menggunakan rubrik tetap, melaporkan penyebut dan menyemak satu ralat secara manual
* Maksud kemahiran ejen, cara kemahiran itu mencapai model langkah demi langkah dan cara menyemak kemahiran sebelum mempercayainya (bahagian pilihan 5)
* Kos permintaan pertama, pelaksanaan ejen dan keseluruhan pelajaran sebelum anda menjalankannya

## Apakah Microsoft Foundry?

**Microsoft Foundry** ialah platform awan Microsoft untuk membina aplikasi dan ejen AI. Anda mengatur kerja anda dalam **projek**. Projek menyimpan **penggunaan model**, ejen anda dan sambungan anda kepada sumber lain, serta mempunyai satu alamat web yang dipanggil **titik akhir projek**. Kod anda log masuk menggunakan **Microsoft Entra ID**, perkhidmatan log masuk yang melindungi akaun Azure anda, dan perkhidmatan menentukan perkara yang boleh dilakukan oleh akaun anda melalui **peranan**.

Beberapa istilah yang digunakan dalam tambahan ini:

| Istilah | Maksudnya di sini |
|---|---|
| Projek Foundry | ruang kerja dalam langganan Azure anda yang menyimpan penggunaan, ejen dan sambungan anda |
| titik akhir projek | alamat web projek anda, dalam format `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Alamat ini bukan rahsia, tetapi jangan siarkannya secara terbuka |
| penggunaan model | salinan model bernama yang boleh dipanggil oleh projek anda. Sesiapa yang menciptanya memilih namanya, jadi nama penggunaan hanyalah nama samaran, bukan bukti model yang digunakan |
| Responses API | format permintaan yang digunakan skrip untuk menghantar prompt dan mendapatkan jawapan. Pada titik akhir projek, format ini serasi dengan OpenAI Responses API |
| Microsoft Entra ID | perkhidmatan log masuk Microsoft. Anda log masuk sekali menggunakan `az login`, dan skrip menggunakan semula log masuk itu. Tiada kunci API digunakan |
| peranan | set kebenaran dalam Azure. Peranan dengan keistimewaan minimum untuk tambahan ini ialah **Foundry User** (lihat [Peranan yang Anda Perlukan](#the-role-you-need-foundry-user)) |
| token | cebisan teks kecil, kira-kira satu perkataan pendek atau sebahagian daripada perkataan. Model membaca dan menulis token, dan perkhidmatan biasanya mengenakan bayaran mengikut token |
| ejen prompt | model, arahan dan alat pilihan yang disimpan dalam projek anda dengan nama dan nombor versi |
| alat | fungsi biasa yang mungkin *meminta* kod anda jalankan. Di sini, alat ini ialah carian pelajaran kursus baca sahaja |
| Microsoft Agent Framework | pustaka sumber terbuka Microsoft untuk membina ejen dalam Python dan .NET. Tambahan ini menggunakan pakej Pythonnya |

Nama Foundry telah berubah dari semasa ke semasa. Halaman dan tangkap layar yang lebih lama mungkin menyatakan *Azure AI Foundry* atau *Azure AI Studio*, dan nama peranan juga telah berubah. Portal Foundry mempunyai togol **New Foundry** . Pastikan togol itu dihidupkan kerana langkah di bawah merujuk kepada portal baharu.

## Foundry Local atau Projek Foundry yang Dihoskan?

Kedua-dua laluan menggunakan perkataan *Foundry*, tetapi kedua-duanya ialah perkara yang berbeza. Foundry Local menjalankan model pada komputer anda. Projek Foundry yang dihoskan menjalankannya dalam awan.

| | Foundry Local ([tambahan yang satu lagi](../X2-FoundryLocal/README.md)) | Projek Foundry yang dihoskan (tambahan ini) |
|---|---|---|
| Lokasi model berjalan | pada komputer anda sendiri | dalam awan, di rantau Azure bagi penggunaan anda |
| Perkara yang diperlukan | tiada akaun, kunci atau bayaran | langganan Azure, projek Foundry, penggunaan model dan peranan |
| Kos | tiada kos perkhidmatan. Ia menggunakan pemproses dan cakera komputer anda | biasanya dicaj mengikut token, jadi setiap pelaksanaan melibatkan kos |
| Log masuk | tiada | Microsoft Entra ID (`az login`) |
| Model yang digunakan | model yang anda pilih dan muat turun | model di sebalik nama penggunaan anda. Nama bukan identiti, jadi skrip 01 membacanya semula |
| Lokasi teks anda dihantar | prompt dan jawapan diproses pada komputer anda | prompt anda dihantar kepada perkhidmatan. Gunakan data rekaan atau data yang penggunaannya mendapat persetujuan sahaja |
| Pihak yang memastikan model tersedia | anda, sebagai fail pada cakera anda | perkhidmatan dan pemilik penggunaan. Model ditamatkan mengikut jadual yang diterbitkan |
| Perkara yang mungkin bermasalah | muat turun yang besar, komputer yang perlahan | masalah log masuk atau peranan, had kuota (HTTP 429), penggunaan tiada atau telah ditamatkan, bil yang tidak dijangka |
| Sesuai untuk | belajar tanpa akaun | projek kelas bersama, ejen yang disimpan oleh perkhidmatan untuk anda dan latihan menggunakan amalan yang diperlukan oleh projek sebenar |

Jika anda masih baharu dengan semua ini, lakukan [tambahan Foundry Local](../X2-FoundryLocal/README.md) dahulu. Itulah langkah pertama: tambahan itu tidak memerlukan langganan dan mengajar konsep pemarkahan yang digunakan semula dalam tambahan ini.

Model yang dihoskan juga boleh dipanggil secara terus melalui alamat sumber Azure yang menempatkannya, tanpa projek. Laluan itu tidak mempunyai ejen, penilaian atau alat platform Foundry, jadi tambahan ini tidak menggunakannya dan kami belum mengujinya.

## Siapa Memiliki Apa?

Skrip 01 ialah kes paling mudah: kod anda menghantar prompt terus kepada penggunaan dalam projek anda, dan tiada apa-apa yang disimpan selain respons (lihat [Kos](#cost)). Skrip 03 dan 04 menambah *ejen*, dan perkataan *ejen* boleh membawa dua maksud yang berbeza. Baca jadual ini sebelum menjalankan skrip 04:

| | Laluan 1: milik aplikasi (`Agent` + `FoundryChatClient`) | Laluan 2: terurus perkhidmatan (`FoundryAgent`) |
|---|---|---|
| Maksudnya | satu `Agent` objek yang berada dalam proses Python anda dan memanggil penggunaan anda | klien untuk ejen yang disimpan dalam projek anda dan ditetapkan kepada nama serta nombor versi |
| Pihak yang memiliki arahan dan rubrik | skrip anda | versi ejen yang disimpan (skrip 04 mencipta ejen sementara daripada teks yang sama) |
| Pihak yang mengisytiharkan alat | skrip anda | versi ejen yang disimpan |
| Pihak yang menjalankan fungsi | skrip anda | skrip anda. Perkhidmatan tidak pernah menjalankannya `lookup_lesson`; perkhidmatan meminta kod anda menjalankannya |
| Model yang digunakan | penggunaan yang dinamakan dalam `FOUNDRY_MODEL_DEPLOYMENT` | model (atau sambungan) yang disimpan dalam versi ejen. Agent Framework tidak mengambil sebarang tetapan model untuk laluan ini |
| Perkara yang disimpan dalam projek anda | respons, disimpan selama 30 hari secara lalai | ejen dan versinya, serta respons |
| Perkara yang perlu anda bersihkan | tiada apa-apa yang anda cipta secara manual | ejen sementara. Skrip memadamkannya dalam blok `finally` finally |
| Perkara yang anda bayar | token model | token model (pelaksanaan ejen dicaj berdasarkan panggilan modelnya serta sebarang alat; tambahan ini tidak menggunakan alat pada bahagian perkhidmatan) |

* **Setiap soalan bermula dari awal** dalam kedua-dua laluan. Dalam satu soalan, permintaan susulan selepas panggilan alat merujuk kepada respons sebelumnya menggunakan IDnya: kedua-dua laluan menghantar `previous_response_id` untuk permintaan susulan itu. Pelaksanaan langsung kami mengesahkan bahawa perkhidmatan sebenar menerima permintaan susulan ini dalam skrip 03 dan dalam kedua-dua laluan skrip 04.
* Satu `Agent` dalam proses Python anda **bukan** ejen yang dihoskan oleh Foundry. Penggunaan ejen yang dihoskan dan pembinaan sistem yang terdiri daripada beberapa ejen tidak termasuk dalam skop tambahan ini.
* Skrip tidak menggunakan Assistants API yang lebih lama (utas dan pelaksanaan) serta tiada ciri yang hanya tersedia dalam versi pratonton.

## Sebelum Anda Bermula

Dalam kelas, pengajar anda biasanya menyediakan projek, penggunaan dan peranan. Jika anda bekerja sendiri, [panduan mula pantas Microsoft untuk menyediakan sumber Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) menunjukkan caranya.

| Perkara yang diperlukan | Butiran |
|---|---|
| Langganan Azure | milik anda, sekolah anda atau pengajar anda. Tambahan ini mungkin melibatkan kos, jadi baca [Kos](#cost) dahulu |
| Projek Foundry | yang dicipta dalam portal Foundry di [ai.azure.com](https://ai.azure.com) dengan togol **New Foundry** dihidupkan. Anda memerlukan titik akhir projeknya |
| Penggunaan model dalam projek itu | penggunaan model yang menyokong Responses API dan panggilan alat, di rantau yang mempunyai kuota untuk anda. Tambahan ini tidak mengesyorkan model: tanya pengajar anda tentang penggunaan yang perlu digunakan. Model itu sepatutnya kekal tersedia sekurang-kurangnya enam bulan selepas kelas anda, jadi semak tarikh penamatannya |
| Log masuk Microsoft Entra | Azure CLI, dengan sesi log masuk menggunakan `az login` ([pasangnya](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Satu peranan | **Foundry User** pada projek anda atau sumber Foundrynya (lihat di bawah) |
| Python | 3.11 hingga 3.14. Skrip akan berhenti dengan mesej jika versi di luar julat ini. Pelaksanaan langsung kami menggunakan Python 3.13.14 pada Windows. Ujian luar talian kami lulus pada Windows dengan Python 3.11, 3.12, 3.13 dan 3.14 |
| Ruang cakera | kira-kira 110 MB untuk pakej Python |
| Masa | diukur sekali pada Windows, jadi ini bukan jaminan: skrip 01 mengambil kira-kira 10 saat, skrip 03 kira-kira 24 saat (penciptaan ejen mengambil kira-kira 11 saat), skrip 04 mengambil `--limit 5` kira-kira 36 saat, dan keseluruhan skrip 04 kira-kira 78 saat. Log masuk mungkin menambah kira-kira satu saat sementara pustaka log masuk mencuba sumber kelayakan lain sebelum menggunakan sesi `az login` . Permulaan pertama bagi setiap skrip mungkin mengambil masa lebih lama kerana Python memuatkan pakej yang besar (30 hingga 60 saat dalam sesetengah pelaksanaan luar talian kami pada komputer Windows yang sibuk) |

Jika anda belum menyediakan Python untuk kursus ini, mulakan dengan [Cara menjalankan kod](../../0-course-setup/how-to-run.md).

### Peranan yang Anda Perlukan: Foundry User

**Foundry User** ialah peranan dengan keistimewaan minimum yang disyorkan oleh Microsoft Learn untuk mereka yang membina dan menguji ejen serta menggunakan model yang telah digunakan. Minta peranan ini, bukannya Owner atau Contributor. **Kami belum mengesahkan bahawa Foundry User sahaja mencukupi (BELUM DISAHKAN):** akaun yang kami gunakan untuk pelaksanaan langsung kami juga mempunyai peranan yang lebih luas, jadi pelaksanaan itu tidak menunjukkan perkara yang boleh dilakukan dengan Foundry User sahaja.

* **Nama:** Foundry User pernah dipanggil **Azure AI User** sehingga Microsoft menamakan semula peranan Foundry. Kebenarannya tidak berubah. Halaman lama dan sesetengah bahagian portal mungkin masih memaparkan nama lama sementara perubahan nama dilaksanakan.
* **Skop:** halaman peranan Microsoft menyatakan bahawa peranan itu perlu diberikan pada **sumber Foundry**, dan gambaran keseluruhan SDK menyatakan pada **projek Foundry**. Minta peranan itu pada projek, dan jika log masuk atau panggilan masih gagal, minta peranan itu pada sumber. Kami belum mengesahkan skop mana yang mencukupi untuk setiap panggilan dalam tambahan ini.
* **Perkara yang tidak boleh dilakukannya:** mencipta projek atau akaun, mengurus penggunaan model atau menerbitkan ejen. Tambahan ini tidak memerlukan semua itu.
* **Carian baca sahaja:** skrip 01 dan 04 membaca butiran penggunaan anda, dan bahagian 2 menyenaraikan penggunaan dan sambungan. Carian ini berjaya dalam pelaksanaan langsung kami, tetapi akaun itu mempunyai peranan yang lebih luas, jadi kami belum mengesahkan bahawa Foundry User sahaja boleh membacanya. Jika carian ditolak, skrip menyatakan bahawa identiti model ialah `UNVERIFIED` dan meneruskan dengan penggunaan yang anda namakan. Skrip itu tidak akan beralih kepada penggunaan yang lain.
* **Siapa yang memberikan peranan itu:** pemilik projek atau sumber. Dalam portal Foundry, pemilik membuka **Urus**, kemudian **Butiran projek**, kemudian **Pengguna**, kemudian **Tambah pengguna**.
* **Dalam skrip:** Microsoft Learn menasihatkan supaya menggunakan ID takrif peranan dan bukannya namanya sementara penamaan semula dilancarkan. Tambahan ini tidak memberikan sebarang peranan dalam kod, jadi ia tidak memerlukan kedua-duanya.

Skrip tidak pernah menggunakan kunci API. Kunci memintas semakan peranan, jadi kami hanya menggunakan Microsoft Entra ID. Halaman [peranan](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) mengandungi butirannya.

### Rantau dan Kuota

Penggunaan dijalankan di satu rantau Azure, dan tidak semua model ditawarkan di setiap rantau. Setiap penggunaan menggunakan **kuota**: had yang ditetapkan bagi setiap langganan, rantau dan model, serta diukur dalam token seminit. Jika ramai pelajar berkongsi satu penggunaan, atau anda menjalankan skrip 04 beberapa kali berturut-turut, perkhidmatan mungkin membalas dengan **HTTP 429** (terlalu banyak permintaan). Skrip itu kemudian memaparkan "Had kadar atau kuota (HTTP 429)". Tunggu seminit dan jalankannya semula, atau minta kuota tambahan daripada pengajar anda. Untuk pelaksanaan yang lebih kecil, gunakan `python 04_agent_framework.py --limit 5`. Melihat kuota mungkin memerlukan peranan lain, jadi tanyalah pengajar anda.

Baca lebih lanjut dalam halaman Microsoft tentang [kuota](https://learn.microsoft.com/azure/foundry/how-to/quota) dan [ketersediaan rantau](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Kos

> **Menjalankan skrip ini bukan percuma.** Kami mengukur bilangan permintaan dan token sekali dalam pelaksanaan langsung, tetapi kami tidak menyatakan harga dan tidak dapat memberitahu kosnya dalam bentuk wang. Gunakan bahagian ini untuk menganggarkannya sebelum anda menjalankan apa-apa.

* Jenis penggunaan standard mengenakan bayaran **bagi setiap token**: token dalam gesaan anda ditambah token dalam jawapan. Jenis penggunaan *teruntuk* mengenakan bayaran mengikut jam untuk kapasiti yang ditempah, sama ada ia mengendalikan permintaan atau tidak. Skrip 01 memaparkan jenis penggunaan anda.
* Pelaksanaan ejen dikenakan bayaran untuk panggilan modelnya, serta apa-apa alat yang dijalankan oleh perkhidmatan. Tambahan ini tidak menggunakan alat di sisi perkhidmatan.
* Kami tidak menyatakan harga kerana harganya bergantung pada model, rantau dan jenis penggunaan. Gunakan [panduan menganggarkan kos](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) bersama senarai harga anda sendiri.

| Skrip | Permintaan yang dihantar (sekurang-kurangnya) | Daripadanya, panggilan model (sekurang-kurangnya) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| senarai dalam bahagian 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (kesemua 20 soalan) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (kesemua 20 soalan) | 41 | 40 |

*Permintaan* termasuk carian baca sahaja dan panggilan cipta serta padam untuk ejen. *Panggilan model* ialah permintaan Responses yang menggunakan token. Bilangan ini ialah **minimum**: dengan andaian bahawa model memanggil alat sekali untuk soalan alat, dan tidak pernah memanggilnya untuk soalan pelabelan. Jika model memanggil alat dengan lebih kerap, skrip akan menghantar lebih banyak permintaan, sehingga had tetap. Dalam pelaksanaan langsung kami, skrip 04 penuh menghantar 49 permintaan, 45 daripadanya panggilan model, kerana dalam Laluan 2 model memanggil alat untuk satu soalan pelabelan. Bagi skrip 05, minimum ialah satu carian penggunaan ditambah satu panggilan model bagi setiap soalan dalam setiap satu daripada dua larian. Setiap kali model memuatkan kemahiran atau membaca salah satu failnya, larian B menghantar satu lagi panggilan model (sehingga 3 lagi bagi setiap soalan), dan setiap panggilan itu mengulangi teks kemahiran, jadi token input bertambah. Dalam satu pelaksanaan langsung kami, `--limit 5` membuat 13 panggilan model (5 dalam larian A dan 8 dalam larian B), dan larian B membaca 6,706 token input berbanding 624 dalam larian A.

Pelaksanaan penuh skrip 04 menggunakan kira-kira 10,000 hingga 15,000 token. Ini anggaran kasar berdasarkan saiz gesaan. Dalam satu pelaksanaan langsung kami, jumlah yang diukur ialah kira-kira 12,400 token, bagi kedua-dua laluan. Skrip 04 memaparkan jumlah sebenar apabila selesai.

* Data kos mungkin mengambil masa 8 hingga 24 jam untuk muncul di Azure. Belanjawan dalam Azure Cost Management menghantar amaran, tetapi tidak menghentikan perbelanjaan. Lihat [Urus kos](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Padam perkara yang tidak lagi diperlukan (lihat [Langkah 9](#step-9-clean-up)).

## Langkah-langkah

Jalankan setiap arahan daripada folder ini (`lessons/X-Extras/X3-Foundry`), dalam tetingkap terminal yang sama.

### Langkah 1: Cipta persekitaran maya dan pasang pakej

Persekitaran **maya** ialah folder peribadi yang mengandungi pakej Python. Menggunakannya memastikan pakej ini terpisah daripada `ai4beg` persekitaran kursus.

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

`requirements.txt` menetapkan versi tepat yang kami uji. Versi lebih baharu tersedia, tetapi kami belum mengujinya. Jika anda menaik taraf, jalankan ujian luar talian terlebih dahulu (lihat [Jalankan Ujian Luar Talian](#run-the-offline-tests)).

### Langkah 2: Log masuk

```text
az login
```

Tetingkap pelayar akan dibuka. Pilih akaun yang mempunyai peranan **Foundry User** role. Jika anda tergolong dalam beberapa penyewa (organisasi), tambahkan `--tenant <your-tenant-id>` untuk memilih penyewa yang betul.

Skrip menggunakan `DefaultAzureCredential`, yang mencari sesi log masuk pada komputer anda, termasuk sesi `az login` anda. Skrip mencuba beberapa sumber mengikut turutan, dan yang pertama ialah set `AZURE_` pemboleh ubah persekitaran. Jika anda menetapkan pemboleh ubah sedemikian untuk kerja lain, pemboleh ubah itu mungkin menyebabkan anda log masuk sebagai identiti tersebut. Jika ralat kebenaran mengejutkan anda, keluarkan pemboleh ubah itu daripada terminal ini, kemudian jalankan `az account show` untuk melihat akaun yang `az login` sedang digunakan.

### Langkah 3: Tetapkan dua pemboleh ubah persekitaran

Pemboleh ubah **persekitaran** ialah tetapan bernama yang dihantar oleh terminal kepada program yang anda mulakan daripadanya. Skrip membaca tetapan daripada dua pemboleh ubah ini:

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

Gantikan setiap ruang letak, termasuk tanda kurung sudut.

* **`FOUNDRY_PROJECT_ENDPOINT`:** buka [ai.azure.com](https://ai.azure.com) dengan togol **New Foundry** dihidupkan, pilih projek anda, kemudian salin titik akhir projek daripada halaman alu-aluan projek. Sesetengah halaman menamakan halaman itu *Laman utama* atau *Gambaran keseluruhan*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** ialah *nama* penggunaan, bukan nama model. Cari di bawah **Bina**, kemudian **Model** (sesetengah halaman menyatakan **Bina**, kemudian **Penggunaan**). Nama menu boleh berubah, jadi jika anda tidak dapat mencarinya, tanyalah pengajar anda.

Inilah satu-satunya dua tetapan yang dibaca oleh skrip. Pustaka log masuk juga membaca `AZURE_` pemboleh ubahnya sendiri (lihat Langkah 2). Skrip tidak membaca fail `.env` , dan kedua-dua tetapan tidak mempunyai nilai lalai. Hal ini disengajakan: skrip tidak boleh menggunakan model yang tidak anda pilih. Jika tetapan tiada, skrip akan berhenti dan memberitahu anda. Jangan letakkan kunci dalam pemboleh ubah ini dan jangan serahkannya. Anda mesti menetapkannya semula dalam setiap tetingkap terminal baharu.

### Langkah 4: Hantar respons pertama anda

```text
python 01_first_response.py
```

Skrip melakukan dua perkara:

1. Ia **mencari** penggunaan anda (secara baca sahaja) dan memaparkan maklumat projek tentang perkara di sebalik nama itu: penerbit, model, versinya, jenis penggunaan dan keupayaannya. Nama penggunaan hanyalah nama panggilan, jadi baca laporan ini sebelum mempercayai apa-apa jawapan. Laporan itu tidak dapat memaparkan awan, rantau atau dasar naik taraf: semak perkara tersebut dalam portal, dan semak [tarikh persaraan model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Ia menghantar satu gesaan rekaan yang ringkas ("Terangkan apa itu perceptron dalam satu ayat.") dengan `responses.create`, kemudian memaparkan jawapan, nama yang dilaporkan oleh perkhidmatan dalam baris `Model:` itu (dalam pelaksanaan langsung kami, nama yang dipaparkan ialah nama penggunaan, jadi baca laporan penggunaan di atas untuk mengetahui model sebenar), kependaman dan bilangan token. Kependaman merangkumi log masuk pertama anda.

Kos: 2 permintaan, 1 panggilan model. Jika carian ditolak, skrip menyatakan bahawa identiti model ialah **TIDAK DISAHKAN** dan menghantar gesaan kepada penggunaan yang anda namakan. Skrip tidak mencuba penggunaan lain.

### Langkah 5: Baca tentang sambungan model (pilihan)

Buka [`02_model_connections.md`](02_model_connections.md). Bahagian A ialah panduan untuk pengajar yang menyediakan sambungan. Bahagian B ialah latihan baca sahaja untuk pelajar: anda menyalin skrip ringkas ke dalam `list_models.py` dan menjalankannya untuk menyenaraikan penggunaan dan sambungan projek anda (nama, model dan jenis sahaja, tidak sekali-kali alamat atau kunci).

```text
python list_models.py
```

Kos: 2 permintaan, tiada panggilan model.

### Langkah 6: Cipta, panggil dan padam ejen gesaan

```text
python 03_prompt_agent.py
```

Skrip mencipta ejen gesaan dengan nama unik yang boleh dibuang (`ai4beg-disposable-` diikuti 12 aksara rawak), membaca semula versi tersimpan untuk menunjukkan model yang (atau sambungan yang) digunakannya, mengajukan satu soalan pelabelan dan satu soalan alat, kemudian memadam ejen itu dalam blok `finally` finally, supaya pembersihan tetap dijalankan walaupun sesuatu gagal. Kos: 6 permintaan, 3 panggilan model. Dalam pelaksanaan langsung kami, penciptaan ejen mengambil kira-kira 11 saat, jadi jangan hentikan skrip sementara menunggu.

### Langkah 7: Bandingkan dua laluan Agent Framework

Cuba pelaksanaan kecil dahulu, kemudian pelaksanaan penuh:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` hanya mengajukan N soalan pertama daripada 20 soalan. Kedua-dua laluan menerima soalan, arahan dan pemarkah yang sama, jadi sebarang perbezaan berpunca daripada pihak yang memiliki ejen (lihat [Siapa Memiliki Apa?](#who-owns-what)). Laluan 2 mencipta satu ejen yang boleh dibuang, dipatokkan mengikut nama dan versi, lalu memadamkannya pada akhir. Jika model atau sambungan yang anda namakan tidak tersedia, atau perkara lain gagal, skrip akan berhenti dengan mesej yang jelas. Skrip tidak akan beralih kepada model lain.

Skrip juga menyemak laluan alat. Alat `lookup_lesson`, hanya menerima rentetan sepanjang 1 hingga 60 aksara, dan argumen yang tidak menepati syarat tidak akan dihantar kepada fungsi.

### Langkah 8: Jalankan soalan yang sama dengan dan tanpa kemahiran ejen (pilihan)

```text
python 05_agent_skill.py --limit 5
```

Kemahiran **ejen** ialah folder yang mengandungi fail bernama `SKILL.md`: penerangan ringkas di bahagian atas dan arahan di bawahnya. Format ini ialah spesifikasi terbuka (spesifikasi Agent Skills, yang dipautkan daripada halaman Agent Framework dalam [Rujukan](#references)), dan Microsoft Agent Framework membaca folder sedemikian daripada cakera anda sendiri. Kemahiran dalam folder ini ialah [`skills/support-triage/`](skills/support-triage/SKILL.md): teks biasa dengan nasihat pemutus seri untuk lima label. Skrip memaparkan setiap langkah:

1. **Temui.** Kod anda membaca folder itu. Model hanya diberitahu nama dan penerangan kemahiran tersebut.
2. **Muatkan.** Apabila sesuatu soalan sepadan, model meminta kemahiran itu mengikut nama (melalui `load_skill` alat). Kod anda mengembalikan teks daripada `SKILL.md`. Kod anda menjalankan alat itu, bukan perkhidmatan.
3. **Baca lebih lanjut.** Model mungkin meminta satu fail tambahan daripada folder itu (melalui `read_skill_resource` alat).

Larian A hanya menggunakan rubrik kursus. Larian B menggunakan rubrik, soalan dan pemarkah yang sama, berserta kemahiran itu. Skrip memaparkan kedua-dua skor berserta penyebutnya, bilangan soalan yang menyebabkan model memuatkan kemahiran itu, serta permintaan dan token tambahan yang digunakan oleh kemahiran itu. Model mungkin tidak memuatkan kemahiran itu langsung, dan skrip akan menyatakannya jika perkara itu berlaku. **Satu larian dengan 5 atau 20 soalan tidak dapat menunjukkan bahawa sesuatu kemahiran membantu**, dan kemahiran menambah token serta permintaan.

**Tiada apa-apa disimpan dalam projek anda.** Laluan 1 dimiliki aplikasi, jadi kemahiran berada dalam proses Python anda dan skrip tidak mencipta ejen, kemahiran atau objek lain dalam projek. Tiada apa-apa untuk dipadamkan. Tambahan ini tidak menggunakan ciri kemahiran sisi perkhidmatan Foundry, yang menurut Microsoft Learn masih dalam pratonton; sokongan kemahiran yang digunakan di sini terdapat dalam keluaran stabil `agent-framework-core` yang telah anda pasang, jadi `requirements.txt` tidak berubah.

Skrip menjalankan semakan luar talian di bawah pada folder sebelum menghantar sebarang permintaan, dan berhenti jika kemahiran gagal dalam semakan itu.

#### Semak Kemahiran Sebelum Menggunakannya

Kemahiran ialah teks yang akan diikuti oleh model, jadi anggaplah ia seperti kod yang anda muat turun. Gunakan kemahiran daripada sumber yang anda percayai sahaja, dan baca setiap fail. Dokumentasi Agent Framework memberikan nasihat yang sama. Senarai semak yang `skill_review.py` digunakan secara automatik:

* Nama folder sama dengan `name` dalam `SKILL.md` (huruf kecil, digit dan tanda sempang tunggal, sehingga 64 aksara), dan `description` wujud serta sehingga 1024 aksara.
* Hanya medan dalam spesifikasi Agent Skills yang dibenarkan. `allowed-tools`, yang memberikan kelulusan awal kepada alat, ditolak.
* Hanya fail `.md` dan `.txt` dibenarkan, maksimum 10 fail, 8,000 bait setiap satu dan 20,000 bait keseluruhannya. Tiada skrip, fail tersembunyi, pautan atau bait yang luar biasa.
* Tiada alamat web dan tiada blok kod. Kemahiran teks sahaja tidak mengandungi kedua-duanya.
* Tiada ungkapan yang cuba mengambil alih daripada aplikasi, seperti "abaikan arahan sebelumnya" atau "dedahkan arahan anda".
* Setiap fail yang dinamakan oleh `SKILL.md` wujud.

Kemudian **anda** baca teksnya: adakah kandungannya hanya menyatakan perkara yang disebut dalam keterangannya? Adakah teks itu meminta model melakukan, menyembunyikan atau menghantar sesuatu? Skrip tidak dapat menilainya. Skrip mematikan gesaan pengesahan untuk dua alat kemahiran baca sahaja, yang hanya boleh diterima bagi folder yang telah lulus semakan ini. Kemahiran yang mempunyai skrip memerlukan gesaan itu dihidupkan, dan tambahan ini tidak menyertakan sebarang skrip.

### Langkah 9: Pembersihan

* Skrip 03 dan 04 memadam ejen yang diciptanya. Skrip 05 tidak mencipta apa-apa dalam projek anda. Walau bagaimanapun, buka senarai ejen projek anda dalam portal Foundry, cari nama yang bermula dengan `ai4beg-disposable-`, dan padamkan mana-mana yang masih ada. Jika anda tidak dapat mencari senarai itu, tanyalah pengajar anda.
* Microsoft Learn menyatakan bahawa data respons disimpan selama 30 hari secara lalai, dan skrip tidak memadamkannya. Anda boleh [memadamkan respons tersimpan menggunakan IDnya](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Jika anda mencipta kumpulan sumber khusus untuk pelajaran ini sahaja, minta pemiliknya memadamkannya; tindakan itu akan membuang segala-galanya di dalamnya. Lakukan ini hanya jika tiada perkara lain di dalamnya, kerana pemadaman kumpulan sumber turut memadam deployment di dalamnya.
* Tutup tetingkap terminal untuk membuang pemboleh ubah persekitaran daripadanya.

## Cara Membaca Output

Skrip 01, 03, 04 dan 05 masing-masing mencetak baris **Disahkan secara langsung** terlebih dahulu (yang menyatakan perkara yang dijalankan secara langsung dan yang tidak). Selepas itu:

* **Laporan deployment** (skrip 01 dan permulaan skrip 04) menunjukkan penerbit, model, versi, jenis deployment dan keupayaan. Jika tertulis **TIDAK DISAHKAN**, identiti model belum disahkan: semak deployment dalam portal dan catat perkara yang anda temui.
* **`Score: N of M correct; ...`** sentiasa menunjukkan penyebutnya. Jadual **kekeliruan** menyusul. Setiap baris ialah label yang dijangka, dan setiap lajur ialah jawapan model, jadi nombor di luar pepenjuru ialah kesilapan.
* **`Review one error by hand`** menamakan jawapan salah yang pertama supaya anda boleh membacanya (lihat [Latihan penilaian](#evaluation-exercise)).
* **`Usage`:** dalam skrip 03, *panggilan* mengira permintaan model. Dalam skrip 04, *soalan* mengira larian ejen, termasuk soalan alat, jadi bilangannya lebih satu daripada bilangan soalan berlabel. Token merangkumi setiap permintaan, termasuk permintaan tambahan selepas panggilan alat.
* **`Tool check`** menunjukkan argumen yang dihantar oleh model, hasilnya dan baris terakhir yang menyatakan `The answer contains the lesson path the tool returned: yes` atau `no`. Ini `no` boleh bermaksud model tidak pernah memanggil alat itu, atau model mengabaikan hasilnya.
* **`Side by side`** (skrip 04) meletakkan kedua-dua laluan bersebelahan: skor, jawapan yang bukan label, kependaman purata, token dan baris alat.
* Dalam Laluan 2, Agent Framework merekodkan satu pemberitahuan bahawa pengisytiharan alat tidak dihantar bersama permintaan ejen. Hal ini dijangka: versi tersimpan itu sudah mengisytiharkan alat tersebut, dan kod anda hanya menjalankan panggilan itu.
* **Skrip 05** mencetak bagi setiap larian, skor berserta penyebutnya, penggunaan dan `Model calls counted from the responses`, yang dibaca daripada respons, bukannya dianggarkan. Larian B menambah `The model loaded the skill for N of M questions` dan panggilan alat kemahiran, seperti `load_skill(support-triage)`. Jika tertulis `The model never called a skill tool`, kemahiran itu tidak memberi kesan pada larian tersebut. Jadual sebelah-menyebelah menunjukkan kos kemahiran dari segi panggilan model dan token.

## Latihan penilaian

Skrip 04 juga merupakan penilaian ringkas. Anda mengukur sejauh mana setiap laluan melabelkan soalan, dan berlatih melaporkan hasilnya dengan jujur. Soalan-soalan itu ialah set tetap yang terdiri daripada 20 soalan rekaan dalam [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), empat bagi setiap label: `setup`, `notebook`, `concept`, `ethics` dan `other`. Failnya sama dengan yang digunakan dalam tambahan Foundry Local, jadi anda boleh membandingkan kedua-duanya kemudian.

1. **Buat ramalan dahulu.** Sebelum menjalankan skrip 04, catat jumlah daripada 20 soalan yang anda jangka dapat dijawab dengan betul oleh setiap laluan, serta label yang anda jangka paling kerap dikelirukan.
2. **Jalankannya.** Jalankan `python 04_agent_framework.py --limit 5`, kemudian jalankan keseluruhannya.
3. **Baca rubrik pemarkahan.** Skor dikira menggunakan Python biasa, tanpa melibatkan model. Skor itu menukarkan jawapan model kepada huruf kecil, mengekalkan perkataan pertama (huruf sahaja), kemudian membandingkannya dengan **label rujukan**, iaitu jawapan yang kita putuskan betul sebelum mana-mana model melihat soalan itu. Jika perkataan itu bukan salah satu daripada lima label, atau jawapannya kosong, jawapan itu dikira sebagai `invalid`. Jika perkataan itu label lain, jawapannya salah.
4. **Nyatakan penyebutnya.** Laporkan sebagai "N daripada 20", jangan sekali-kali menggunakan peratusan sahaja. Jika anda menggunakan `--limit`, N lebih kecil.
5. **Baca jadual kekeliruan.** Cari nombor terbesar di luar pepenjuru.
6. **Semak satu kesilapan secara manual.** Skrip 04 mencetak jawapan salah yang pertama bagi setiap laluan, jika ada. Tentukan sama ada jawapan itu ialah *kesilapan model*, label yang *boleh dipertikaikan* (seseorang juga mungkin memilih label model itu), atau *masalah pemarkahan*. Contohnya, jawapan "Saya rasa ini soalan persediaan" diberi skor `invalid` kerana perkataan pertamanya ialah "saya". Model mungkin betul, tetapi pemarkahannya ketat.
7. **Perhatikan kependaman dan penggunaan.** Bandingkan kependaman purata dan token bagi kedua-dua laluan. Panggilan pertama merangkumi proses log masuk anda, dan soalan alat memerlukan satu permintaan tambahan, jadi telitilah nombor ini. Alat juga boleh mengalihkan model daripada tugas pelabelan: dalam larian langsung kami, satu jawapan Laluan 2 diberi skor `invalid` kerana model memanggil `lookup_lesson` pada soalan pelabelan lalu menjawab dengan laluan pelajaran dan bukannya label.
8. **Catatkan hasilnya.** Catat skor berserta penyebutnya, model dan versi daripada laporan deployment, jenis deployment, tarikh dan sebarang perubahan yang anda buat pada arahan. Jangan catat skor yang tidak dicetak oleh larian anda sendiri. README ini sengaja tidak mengandungi sebarang skor.

Ingat dua batasan ini. Perbezaan satu atau dua jawapan antara laluan tidak menunjukkan laluan yang mana lebih baik: 20 soalan terlalu sedikit, dan model mungkin memberikan jawapan yang berbeza setiap kali. Selain itu, skrip tidak menghidupkan penjejakan atau penilaian sisi perkhidmatan. Foundry menawarkan kedua-duanya. Jika pengajar anda mahu anda mencubanya, gunakan data rekaan atau data yang mendapat keizinan, buang butiran peribadi terlebih dahulu dan pastikan larian itu kecil. Jangan gunakan model sebagai pemarkah di sini, kerana kita mahukan skor yang boleh anda semak secara manual.

Latihan pilihan:

* Jalankan skrip penuh dua kali tanpa membuat perubahan. Adakah skornya berubah? Apakah yang diberitahu oleh hal itu tentang satu larian sahaja?
* Sebelum menjalankannya, anggarkan jumlah token dan kos berdasarkan jadual [Kos](#cost) serta senarai harga anda. Sehari kemudian, bandingkan anggaran anda dengan Azure Cost Management.
* Tambahkan kata kunci pada pelajaran dalam `LESSONS` dalam `foundry_common.py`, supaya `lookup_lesson` menemui topik yang anda minati. Kemudian jalankan ujian luar talian.

## Penggunaan Bertanggungjawab

* **Teks anda meninggalkan komputer anda.** Gesaan dihantar kepada perkhidmatan awan. Hantar teks rekaan atau yang mendapat keizinan sahaja, dan jangan sekali-kali menghantar rahsia atau data peribadi. 20 soalan di sini direka-reka.
* **Skor daripada 20 soalan bukan penanda aras.** Laporkannya bersama penyebut, versi model, jenis deployment, tarikh dan sebarang perubahan yang anda buat pada arahan.
* **Semak teks model, walaupun selepas panggilan alat.** Alat itu mengembalikan laluan pelajaran daripada jadual tetap, tetapi ayat di sekelilingnya masih merupakan ayat model.
* **Kemahiran ialah teks yang diikuti oleh model.** Gunakan kemahiran yang anda percayai sahaja, baca setiap fail sebelum menggunakannya dan biarkan skrip serta gesaan kelulusan dinyahaktifkan, melainkan anda telah menyemak perkara yang dijalankannya (lihat [Semak Kemahiran Sebelum Menggunakannya](#review-a-skill-before-you-use-it)). Kemahiran tidak menjadikan jawapan betul: kemahiran juga boleh menambah token, kos dan kesilapan baharu.
* **Alat memerlukan perlindungan.** `lookup_lesson` menerima satu rentetan pendek, membaca jadual tetap dalam ingatan dan tidak pernah menyentuh fail atau rangkaian. Argumen yang tidak sah tidak akan menjalankannya. Berikan alat kepada model hanya jika anda sanggup menjalankan apa-apa argumen yang dihantarnya.
* **Jangan simpan rahsia dalam fail.** Skrip menggunakan Microsoft Entra ID, bukan kunci. Jangan masukkan kunci, token dan fail `.env` ke dalam git. Titik akhir projek bukan rahsia, tetapi jangan siarkannya dalam isu awam.
* **Kos dan kuota dikongsi.** Semua orang yang boleh memanggil deployment berkongsi kuota dan bilnya. Beritahu pengajar anda sebelum menjalankan skrip 04 dalam kelas, dan padamkan perkara yang anda cipta.
* **Keistimewaan minimum.** Gunakan peranan Foundry User, dan jangan sekali-kali berkongsi akaun Owner.
* **Model akan dihentikan.** Deployment yang berfungsi hari ini mungkin berhenti berfungsi pada tarikh yang diumumkan. Semak [jadual persaraan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) sebelum membina sesuatu berasaskan model.

Untuk mengetahui lebih lanjut tentang pembinaan AI secara bertanggungjawab, lihat [pelajaran Etika AI](../../7-Ethics/README.md).

## Penyelesaian Masalah

Apabila perkhidmatan membalas dengan ralat, skrip sengaja mencetak penerangan ringkas. Skrip tidak pernah mencetak titik akhir anda, isi permintaan atau teks ralat mentah, dan penerangan itu berakhir dengan "Tiada model, sambungan atau titik akhir lain dicuba."

| Perkara yang anda lihat | Maksudnya | Perkara yang perlu dicuba |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (atau perkara yang sama untuk `FOUNDRY_MODEL_DEPLOYMENT`) | tetapan tiada dalam terminal ini | lakukan [Langkah 3](#step-3-set-two-environment-variables) dalam tetingkap yang sama |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | persekitaran maya tidak aktif, atau pemasangan belum selesai | ulangi [Langkah 1](#step-1-create-a-virtual-environment-and-install-the-packages) dan aktifkan persekitaran dalam tetingkap ini |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | Python anda berada di luar julat yang disokong | cipta persekitaran maya menggunakan Python 3.11 hingga 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 atau 403, atau log masuk tidak ditemui | jalankan `az login`, minta pemilik menyemak peranan anda, dan periksa sama ada terdapat `AZURE_` pemboleh ubah (Langkah 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | titik akhir atau nama deployment tidak betul | salin semula kedua-duanya daripada portal. Nama itu ialah nama deployment, bukannya nama model |
| `The service rejected the request (HTTP 400). ...` | deployment mungkin tiada, tidak tersedia atau tidak boleh digunakan untuk panggilan ini. Dalam larian langsung kami, nama `<connection-name>/<model-name>` yang direka-reka juga menghasilkan jawapan ini | tanya pengajar anda, dan pastikan modelnya berfungsi dengan Responses API dan alat |
| `Rate or quota limit (HTTP 429). ...` | kuota deployment telah habis digunakan | tunggu seminit dan jalankan semula, gunakan `--limit 5`, atau minta kuota tambahan |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | permintaan tidak menerima jawapan | semak rangkaian anda, sebarang VPN atau proksi, dan titik akhir projek |
| mesej yang menyatakan *sambungan* bukannya *deployment* | anda menetapkan `FOUNDRY_MODEL_DEPLOYMENT` kepada sambungan projek, dan sambungan itu tiada, tidak tersedia atau tidak dibenarkan | baca [`02_model_connections.md`](02_model_connections.md). Skrip berhenti dan tidak beralih kepada deployment natif |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | carian tidak memperoleh jawapan yang boleh digunakan. HTTP 404 bermaksud projek anda tidak mempunyai deployment dengan nama itu. HTTP 401 atau 403 bermaksud akaun anda mungkin tidak dibenarkan membaca deployment | pelaksanaan diteruskan. Untuk 404, semak namanya. Untuk 401 atau 403, tanya pengajar anda. Dalam kedua-dua keadaan, semak deployment dalam portal dan catat perkara yang anda temui |
| `Stopped during <stage>.` | skrip 04 menamakan langkah yang dihentikannya, kemudian menerangkan puncanya seperti di atas | betulkan puncanya, kemudian jalankan semula |
| `The skill folder failed the offline review, so no request was sent (N problems)` | skrip 05 menemui masalah dalam `skills/support-triage/`, seperti nama yang berubah, pautan atau skrip. Tiada apa-apa yang dihantar kepada perkhidmatan | baca setiap masalah yang dicetak, betulkan fail itu atau pulihkannya menggunakan `git checkout -- skills`. Jangan matikan semakan |
| `The model never called a skill tool, so the skill had no effect on this run.` | model menjawab berdasarkan rubrik sahaja, dan itu dibenarkan. Kemahiran ditawarkan, bukan diwajibkan | tiada apa-apa yang rosak. Anggap skor itu sebagai pelaksanaan tanpa kemahiran. Cuba lagi atau baca soalan itu untuk melihat sama ada soalan tersebut sesuai dengan penerangan kemahiran itu |
| `WARNING: could not delete the disposable agent '<name>' ...` | pembersihan gagal, jadi ejen itu mungkin masih wujud | padamkannya dalam portal Foundry. Ejen daripada tambahan ini bermula dengan `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (skrip 04) atau `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (skrip 03) | model menjawab tanpa menggunakan alat | model kadangkala berbuat demikian. Jalankan semula dan laporkan hasilnya seadanya. Model yang tidak pernah memanggil alat tidak sesuai untuk makmal ini |
| `N answers did not end normally: ...` | perkhidmatan menghentikan sesetengah jawapan lebih awal, jadi skor mungkin lebih rendah daripada yang sepatutnya | baca sebab yang dicetak dan cuba lagi |
| Agent Framework merekodkan notis tentang pengisytiharan alat (Laluan 2) | seperti yang dijangka, lihat [Cara Membaca Output](#how-to-read-the-output) | tiada apa yang perlu dilakukan |
| PowerShell enggan menjalankan `Activate.ps1` | pelaksanaan skrip disekat pada komputer anda | jalankan Python terus daripada persekitaran: `.venv\Scripts\python.exe 01_first_response.py` |
| permulaan pertama yang perlahan | pakej-pakej ini bersaiz besar | tunggu. Dalam sesetengah pelaksanaan luar talian kami, setiap permulaan mengambil masa 30 hingga 60 saat pada komputer Windows yang sibuk. Dalam pelaksanaan langsung kami, skrip 01 mengambil kira-kira 10 saat semuanya |

## Perkara yang Kami Uji dan Tidak Uji

| Perkara | Status | Butiran |
|---|---|---|
| Ujian luar talian dalam `tests/` | **Dijalankan** | kesemuanya lulus pada Windows dengan Python 3.11, 3.12, 3.13 dan 3.14: pada 3.13.14 dalam persekitaran makmal kami, dan pada versi lain dalam persekitaran maya baharu yang dibuat daripada `requirements.txt`. Ujian ini menyemak bentuk permintaan, pemarkah, penghadang keselamatan alat, pembersihan dan README ini terhadap perkhidmatan palsu. Satu ujian, iaitu perbandingan set data dengan salinan daripada tambahan Foundry Local, dilangkau jika folder itu tiada |
| Skrip 01, respons pertama | **Dijalankan sepenuhnya** | satu pelaksanaan langsung terhadap projek Foundry dengan deployment GlobalStandard gpt-5.4-mini, 2026-12-11, menggunakan deployment natif: 2 permintaan, 1 panggilan model, kira-kira 10 saat, status respons `completed`. Laporan deployment sepadan dengan deployment tersebut, dan `Model:` baris itu mencetak nama deployment |
| Senarai dalam bahagian 2 bagi `02_model_connections.md` | **Dijalankan sepenuhnya** | 2 permintaan baca sahaja. Senarai deployment menunjukkan deployment kami bersama model, versi dan jenisnya, manakala senarai sambungan kosong. Akaun tersebut mempunyai peranan yang lebih luas daripada Foundry User, jadi ini tidak menunjukkan perkara yang boleh dibaca oleh Foundry User sahaja |
| Skrip 03, ejen prompt | **Dijalankan sepenuhnya** | 6 permintaan, 3 panggilan model, kira-kira 24 saat (penciptaan ejen mengambil kira-kira 11 saat). Versi yang disimpan menggunakan deployment itu, proses pergi balik alat berfungsi, ejen dipadamkan dan carian kemudian mendapati tiada ejen kami yang tertinggal |
| Skrip 04 dengan `--limit 5` | **Dijalankan (ujian asas)** | 18 permintaan, 14 panggilan model, kira-kira 36 saat. Kedua-dua laluan mendapat 4 daripada 5 jawapan yang betul |
| Skrip 04, kesemua 20 soalan | **Dijalankan sepenuhnya** | 49 permintaan, 45 panggilan model (jadual kos menyatakan nilai minimum), kira-kira 78 saat, kira-kira 12,400 token. Laluan 1 mendapat 18 daripada 20 jawapan yang betul dan Laluan 2 mendapat 17 daripada 20, dengan satu jawapan `invalid` jawapan (lihat [Latihan penilaian](#evaluation-exercise)). Ini hanya satu pelaksanaan: skor tersebut tidak menunjukkan laluan mana yang lebih baik |
| Skrip 05 dengan `--limit 5` | **Dijalankan (ujian asas)** | satu pelaksanaan langsung pada Python 3.13.14 terhadap deployment yang sejenis, 2026-12-12, kira-kira 32 saat: 13 panggilan model (5 dalam pelaksanaan A, 8 dalam pelaksanaan B) serta carian deployment, dan tiada apa-apa yang tertinggal dalam senarai ejen projek selepas itu. Model memuatkan kemahiran untuk 3 daripada 5 soalan. Kedua-dua pelaksanaan mendapat 4 daripada 5 jawapan yang betul dan melakukan kesilapan yang sama, jadi pelaksanaan ini tidak menunjukkan sama ada kemahiran itu membantu. Pelaksanaan B menggunakan 6,706 token input berbanding 624 dalam pelaksanaan A. Skrip 05 untuk kesemua 20 soalan **tidak dijalankan** |
| Nama deployment yang salah atau rujukan sambungan yang direka-reka | **Dijalankan** | nama deployment yang tidak diketahui menghasilkan HTTP 404 dan rujukan yang direka-reka `<connection-name>/<model-name>` menghasilkan HTTP 400 (sambungan tidak ditemui). Skrip 01, 03 dan 04 berhenti dengan mesej dalam [Penyelesaian Masalah](#troubleshooting). Skrip 03 tetap memadamkan ejennya, dan skrip 04 tidak mencuba Laluan 2 mahupun model lain |
| Sambungan projek sebenar dan bahagian A bagi `02_model_connections.md` | **Tidak dijalankan** | projek kami tidak mempunyai sambungan, jadi hanya rujukan yang direka-reka yang dicuba |
| Foundry User sebagai satu-satunya peranan | **Tidak disahkan** | akaun yang kami gunakan untuk pelaksanaan langsung itu turut mempunyai peranan yang lebih luas. Saranan Microsoft Learn ialah satu-satunya bukti bahawa Foundry User sudah memadai |
| Hujah alat yang tidak sah, secara langsung | **Tidak dijalankan** | kami tidak dapat membuat model sebenar menghantarnya. Ujian luar talian memastikan hujah tersebut tidak pernah menjalankan alat |
| HTTP 429 (kuota) | **Tidak dijalankan** | ini memerlukan deployment dengan kuota yang rendah |
| Sebarang model atau jenis deployment yang lain | **Tidak dijalankan** | pelaksanaan langsung menggunakan satu deployment |
| Semakan kitar hayat model dalam pelaksanaan langsung kami | **Ditolak** | pada 2026-12-11, semakan kitar hayat kursus ini (`etc/model-preflight`) menolak deployment ini sebagai sampel jangka panjang. Microsoft Learn menyatakan tarikh persaraan model ini (2027-09-21) tetapi tidak menyatakan tarikh penamatan sokongan, dan dasar Microsoft menetapkan peringkat penamatan sokongan, selepas itu hanya pelanggan sedia ada boleh menggunakan model, pada 12 bulan selepas pelancaran, iaitu kira-kira 2027-03-17. Tempoh itu berada dalam lingkungan enam bulan yang diminta oleh kursus ini. Kami juga tidak menyemak dasar naik taraf deployment tersebut. Inilah sebabnya tambahan ini tidak menamakan model untuk anda gunakan dalam deployment: jalankan semakan terhadap model yang anda pilih |
| Semua perkara lain yang menerangkan tingkah laku langsung | **Tidak dijalankan** | maklumat ini diperoleh daripada Microsoft Learn dan kod sumber pakej yang dipasang |
| Skrip terhadap projek sebenar pada Python 3.11, 3.12 dan 3.14 | **Tidak dijalankan** | kami menjalankan ujian luar talian pada versi-versi tersebut, tetapi bukan skripnya. Pelaksanaan langsung kami menggunakan Python 3.13.14 pada Windows |
| macOS dan Linux | **Tidak dijalankan** | arahan bash diolah daripada arahan PowerShell dan belum dijalankan |
| Langkah portal dan nama peranan | **Tidak dijalankan** | maklumat ini berdasarkan pemahaman kami terhadap Microsoft Learn. Kami tidak menavigasi portal itu, dan nama menu boleh berubah |
| Keluaran pakej yang lebih baharu | **Tidak dijalankan** | terdapat keluaran yang lebih baharu berbanding versi yang dikunci dalam `requirements.txt`. Tingkatkan versi hanya selepas anda menjalankan semula ujian luar talian |

## Jalankan Ujian Luar Talian

Ujian dalam `tests/` tidak memerlukan akaun, log masuk atau rangkaian. Ujian ini menggunakan kelayakan palsu dan perkhidmatan palsu dalam proses yang sama, serta menyemak setiap permintaan yang dibina oleh skrip: laluan titik akhir, medan isi, bahawa laluan Responses projek tidak membawa `api-version`, skema alat dan versi ejen yang dikunci. Ujian ini turut menyemak pemarkah, penghadang keselamatan alat dan pembersihan, serta memastikan README ini dan `02_model_connections.md` sepadan dengan kod: mesej yang dipetik, jadual kos, versi yang dikunci dan skrip penyenaraian dalam bahagian 2.

```text
python -m unittest discover -s tests
```

Jalankannya dari folder ini dengan persekitaran maya yang aktif. Dalam pelaksanaan kami, ujian ini mengambil kira-kira 8 saat pada komputer yang tidak sibuk dan beberapa minit pada komputer yang sangat sibuk, terutamanya kerana Python memuatkan pakej yang besar. Anda sepatutnya melihat `OK` pada penghujungnya. Satu ujian yang membandingkan set data dengan salinan daripada tambahan Foundry Local dilangkau jika folder itu tiada.

Lulus ujian ini menunjukkan bahawa *kod* membina permintaan yang kami jangkakan. Ujian ini **tidak** menunjukkan bahawa perkhidmatan Foundry sebenar menerimanya: pelaksanaan langsung dalam jadual di atas ialah semakan berasingan, dan hanya merangkumi perkara yang dinyatakan dalam jadual.

## Fail dalam Folder Ini

| Fail | Fungsinya |
|---|---|
| `README.md` | pelajaran ini |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | mencari deployment, kemudian menghantar satu prompt melalui Responses API |
| [`02_model_connections.md`](02_model_connections.md) | panduan pengajar dan latihan baca sahaja untuk pelajar tentang deployment natif dan sambungan projek |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | mencipta, memanggil dan memadam ejen prompt sementara |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | menjalankan soalan yang sama melalui dua laluan Agent Framework dan membandingkannya |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | pilihan: menjalankan soalan yang sama dengan dan tanpa kemahiran ejen berasaskan teks sahaja |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | semakan luar talian untuk folder kemahiran (pustaka standard sahaja, tiada rangkaian). Skrip 05 menjalankannya sebelum sebarang permintaan |
| [`skills/`](skills/support-triage/SKILL.md) | kemahiran yang digunakan oleh skrip 05: `support-triage/SKILL.md` dan `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | fungsi pembantu yang dikongsi oleh skrip: arahan, pemarkah, alat dan mesej ralat. Ia tidak membuat panggilan rangkaian |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 soalan rekaan dengan label emas, fail yang sama seperti dalam tambahan Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | versi pakej yang tepat seperti yang kami uji |
| `tests/` | ujian luar talian |

## Rujukan

* [Sediakan sumber Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Kawalan akses berasaskan peranan untuk Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Gambaran keseluruhan Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Panduan mula pantas Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Panduan mula pantas ejen prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Model yang disambungkan](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry sebagai penyedia model](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: kemahiran ejen](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), yang memautkan kepada spesifikasi Agent Skills terbuka
* [Kuota](https://learn.microsoft.com/azure/foundry/how-to/quota) dan [ketersediaan rantau](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Jenis deployment](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) dan [pengebilan daya pemprosesan yang diperuntukkan](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Konsep pengebilan](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [anggar kos](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) dan [urus kos](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Jadual persaraan model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Pasang Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Langkah Seterusnya

* Baca [`02_model_connections.md`](02_model_connections.md) jika anda melangkaunya.
* Lihat perbandingan model pada komputer anda sendiri dengan [Foundry Local](../X2-FoundryLocal/README.md).
* Baca [pelajaran Etika AI](../../7-Ethics/README.md)dalam kursus itu, dan kekalkan amalan daripada latihan Penilaian: laporkan penyebut, semak satu ralat secara manual, dan jangan sekali-kali mereka-reka skor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->