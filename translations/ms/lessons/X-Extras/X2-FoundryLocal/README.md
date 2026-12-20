# Jalankan Model Bahasa Kecil pada Komputer Anda Sendiri dengan Foundry Local

Selamat datang! Pilihan tambahan ini menunjukkan cara menjalankan **model bahasa** (program yang membaca teks dan menghasilkan teks) sepenuhnya **pada komputer anda sendiri**. Laluan yang diperlukan tidak memerlukan akaun, kunci atau bayaran, dan tiada model akan dimuat turun sehingga anda bersetuju.

Anda akan memberikan model dua tugasan kecil. Pertama, ia mengisih 20 soalan sokongan kursus rekaan kepada lima label, kemudian anda **menilai** jawapannya menggunakan peraturan Python biasa. Kedua, ia menjawab soalan dengan memanggil fungsi carian kecil baca sahaja (sebuah **alat**) yang mengenal pasti pelajaran yang membincangkan sesuatu topik. Model yang sangat kecil ini membuat banyak kesilapan, dan itulah tujuan pelajaran ini: anda akan mengukur kesilapan tersebut, membaca sebahagiannya sendiri, dan menentukan sejauh mana anda boleh mempercayai model itu.

Tiada pelajaran lain bergantung pada pelajaran ini, jadi anda boleh melangkaunya sekarang dan kembali pada bila-bila masa yang anda mahu.

## Perkara yang Akan Anda Pelajari

* Apa itu Foundry Local, dan cara menjalankan model dengan SDK Python-nya
* Cara melihat fakta tentang model (saiz, lesen, peranti) *sebelum* anda bersetuju untuk memuat turunnya
* Cara menghantar satu mesej sembang dan membaca jawapan, jumlah token dan tempoh masa
* Cara menilai model menggunakan 20 soalan berlabel, dan sebab sesuatu skor memerlukan *penyebut* ("6 daripada 20", bukan sekadar peratusan)
* Cara menyemak sendiri satu jawapan yang salah dan menentukan sama ada ia ralat model, label yang boleh dipertikaikan atau masalah pemarkahan
* Cara model boleh memanggil alat dengan selamat: semak argumen, jalankan fungsi baca sahaja, hantar hasilnya semula

## Apakah Foundry Local?

**Foundry Local** ialah masa jalan Microsoft untuk menjalankan model AI pada peranti anda sendiri. Ia menyediakan SDK Python **SDK** (kit pembangunan perisian: pakej yang membolehkan kod anda menggunakannya), katalog model yang disediakan untuk komputer biasa, serta penggunaan perkakasan anda secara automatik, dengan CPU sebagai pilihan sandaran. Setiap model mungkin mempunyai beberapa *varian*. Varian ialah satu binaan model untuk satu jenis perkakasan: pemproses (CPU), kad grafik (GPU) atau unit pemprosesan neural (NPU). Pelajaran ini sentiasa meminta varian CPU supaya setiap pelajar mendapat jenis pelaksanaan yang sama.

Dengan SDK ini, model berjalan **di dalam program Python anda sendiri**, jadi anda tidak perlu memulakan pelayan berasingan. Foundry Local juga mempunyai alat baris perintah (yang masih dalam pratonton) dan pelayan web setempat pilihan. Pelajaran ini tidak menggunakan kedua-duanya.

Adakah ia peribadi? Dokumentasi Microsoft menyatakan bahawa gesaan dan jawapan diproses pada peranti, dan Foundry Local masih boleh menggunakan rangkaian untuk memuat turun model dan komponen serta untuk diagnostik pilihan. Ia tidak memerlukan langganan Azure. Menjalankan model secara setempat memastikan teks anda kekal pada komputer anda, tetapi ini tidak menjadikan model itu tepat atau tidak berbahaya, jadi baca bahagian Penggunaan Bertanggungjawab sebelum menggunakan model pada sesuatu yang sebenar.

Beberapa istilah yang digunakan dalam pelajaran ini:

| Istilah | Maksudnya di sini |
|---|---|
| model | fail besar yang mengandungi nombor dan menukarkan teks anda menjadi jawapan |
| alias | nama ringkas model dalam katalog, seperti `qwen2.5-0.5b` (yang `0.5b` bermaksud kira-kira setengah bilion nombor boleh laras, jumlah yang sangat kecil berbanding model di sebalik perkhidmatan sembang yang dihoskan) |
| token | bahagian kecil teks, kira-kira satu perkataan pendek atau sebahagian perkataan |
| label rujukan | jawapan yang kami putuskan sebagai betul *sebelum* mana-mana model melihat soalan itu |
| penyebut | jumlah yang menjadi asas sesuatu skor: dalam "6 daripada 20", penyebutnya ialah 20 |
| alat | fungsi biasa yang mungkin *meminta* kod anda menjalankannya |

## Sebelum Bermula

| Keperluan | Butiran |
|---|---|
| Python | 3.11 hingga 3.14, julat yang diisytiharkan oleh SDK yang dikunci versinya. Kami menjalankan pelajaran ini dengan model sebenar pada Python 3.13.14, dan ujian unit pada setiap versi dalam julat tersebut (lihat [Perkara yang Kami Uji dan Tidak Kami Uji](#what-we-tested-and-what-we-did-not)) |
| Ruang cakera | kira-kira 300 MB untuk pakej Python, serta 822 MB untuk model yang kami uji, selepas anda bersetuju untuk memuat turunnya |
| Memori | skrip menggunakan kira-kira 1.6 GB pada penggunaan puncak dalam ujian kami |
| Masa | peruntukkan beberapa minit. Dalam ujian kami, SDK mengambil masa 20 hingga 36 saat untuk dimulakan, dan seluruh pelajaran mengambil masa 97 saat (pelaksanaan skrip kami yang terpantas) hingga 213 saat (pelaksanaan buku nota) pada komputer yang sibuk |
| Akaun, kunci atau bayaran | tiada |
| Diuji pada | Komputer riba Windows 11 x64, dengan model dijalankan pada CPU (lihat Perbezaan Platform) |

Jika anda belum menyediakan Python untuk kursus ini, mulakan dengan [Cara menjalankan kod](../../0-course-setup/how-to-run.md).

## Pemasangan

Buka terminal dalam folder ini (`lessons/X-Extras/X2-FoundryLocal`) dan cipta **persekitaran maya**. Ini ialah folder pakej peribadi supaya pelajaran ini tidak mengubah persekitaran Python anda yang lain.

Pada Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

Pada macOS atau Linux (kami hanya menguji arahan Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` mesti memaparkan versi dari 3.11 hingga 3.14. Jika sebaliknya anda menggunakan persekitaran conda kursus ini, jalankan `python --version` di sana dahulu kerana SDK ini tidak dipasang pada versi yang lebih lama atau lebih baharu. `pip install -r requirements.txt` kemudian memasang SDK dan semua keperluannya, iaitu satu-satunya langkah pemasangan. Anda tidak perlu memasang alat baris perintah Foundry Local.

Skrip ini tidak memerlukan apa-apa lagi. Untuk menjalankan **buku nota** daripada persekitaran maya yang baharu, persekitaran itu juga memerlukan kernel buku nota: jalankan `pip install ipykernel` di sana (kami menjalankan buku nota menggunakan `ipykernel` 7.4.0), atau gunakan persekitaran conda kursus ini yang sudah menyertakannya.

### Mengapa Versi SDK yang Khusus Ini?

`requirements.txt` mengandungi satu baris: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** mengunci satu versi dengan sengaja. Kami memilih versi terbaharu yang lulus pemeriksaan kami, bukannya versi terbaharu yang tersedia: pada 2026-12-11, 2.5.0 ialah versi terbaharu pada indeks pakej yang kami gunakan. Dalam ujian kecil alat yang bukan sebahagian daripada folder ini (satu alat cuaca, kemudian permintaan kedua yang menghantar hasil alat itu semula), versi 2.4.1 menggunakan hasil itu dalam jawapannya, tetapi versi 2.5.0 membuat panggilan alat yang sama lalu menjawab "Maaf, tetapi saya tidak dapat membantu dengan permintaan itu." Kami menjalankan ujian tersebut pada versi 2.4.1 dan 2.5.0 pada 2026-12-11. Pemeriksaan terdahulu terhadap versi 2.2.1, 2.3.0, 2.3.1 dan 2.4.0 juga memberikan jawapan yang betul, dan kami tidak mengulanginya. Sembang biasa berfungsi pada versi 2.5.0. Ujian itu menggunakan satu model yang sangat kecil, jadi kami tidak dapat menyatakan sama ada model yang lebih besar turut terjejas, dan kami tidak menjalankan skrip pelajaran ini sendiri pada versi 2.5.0. Kami mengunci versi 2.4.1. Jika anda mahu menggunakan SDK yang lebih baharu kemudian, jalankan semula ujian unit dan langkah alat sebelum mempercayainya.
* **`; python_version < "3.15"`** ialah *penanda*. Ia memberitahu pip supaya menggunakan baris ini hanya pada Python yang lebih lama daripada 3.15, kerana metadata SDK itu sendiri menyatakan sokongan untuk Python 3.11 hingga 3.14. Pada Python 3.15, pip memaparkan `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` dan tidak memasang apa-apa, lalu skrip berhenti dengan mesej yang jelas (lihat Penyelesaian Masalah).
* Nama pakejnya ialah **`foundry-local-sdk`**. Pakej yang bernama `foundry-local` (tanpa `-sdk`) bukan SDK ini, jadi jangan pasangnya.

### Semak Pemasangan (Tiada Model Dimuat Turun)

```powershell
python foundry_local_labeller.py --list
```

Ini memulakan Foundry Local, memaparkan model yang boleh digunakan oleh pelajaran ini, dan tidak memuat turun sebarang model. Dalam ujian kami, permulaan pertama mengambil masa 20 hingga 36 saat. Senarai ini sengaja dihadkan: lesen model mesti dinyatakan sebagai `apache-2.0` atau `mit`, mesti mempunyai varian CPU, dan mestilah model teks untuk sembang atau pengekodan.

*Contoh pelaksanaan pada 2026-12-11, komputer riba Windows 11 x64, Python 3.13.14, SDK 2.4.1 (petikan: tiga baris daripada output sebenar arahan `--list` , baris lain tidak disertakan):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Setiap baris menunjukkan alias, saiz muat turun, sama ada SDK menemui model dalam folder yang diperiksanya (`downloaded`), dan sama ada katalog menyatakan bahawa model itu menyokong panggilan alat. Pernyataan terakhir itu ialah dakwaan penerbit, bukannya bukti, jadi pelajaran ini mengujinya dengan perjalanan pergi balik sebenar dalam bahagian "Biarkan Model Memanggil Alat". Kami hanya menguji `qwen2.5-0.5b`. Baris lain disertakan supaya anda dapat melihat pilihan yang ditawarkan oleh katalog anda sendiri.

Di sini `downloaded=no` dipaparkan walaupun model itu sudah ada pada komputer tersebut, kerana kami belum memberitahu skrip lokasi model. Bahagian "Semak Sebelum Memuat Turun" dan Penyelesaian Masalah menerangkan sebabnya.

## Semak Sebelum Memuat Turun

Model ialah fail besar, jadi pelajaran tidak sepatutnya memuat turunnya tanpa pengetahuan anda. Pelajaran ini tidak pernah berbuat demikian. Apabila model tiada, skrip memaparkan faktanya terlebih dahulu lalu berhenti, dan hanya memuat turunnya jika anda menambahkan `--consent-download` (dalam buku nota, jika anda menukar `I_CONSENT_TO_DOWNLOAD` kepada `True`).

| Situasi | Perkara yang berlaku |
|---|---|
| Model sudah ada pada komputer anda | Tiada apa-apa yang perlu dimuat turun, dan pelajaran diteruskan |
| Model tiada dan anda belum bersetuju | Skrip memaparkan fakta, menyatakan bahawa tiada apa-apa yang dimuat turun, lalu berhenti dengan kod keluar 2 |
| Model tiada dan anda menambahkan `--consent-download` | Skrip memuat turunnya, memaparkan satu baris bagi setiap 10 peratus kemajuan, lalu meneruskan |

Fakta tersebut ialah alias, varian yang tepat, peranti, saiz muat turun, lesen dan folder tempat fail akan disimpan. Berikut ialah perkara yang kami lihat pada komputer yang folder model lalai SDK-nya kosong:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Contoh pelaksanaan pada 2026-12-11, komputer riba Windows 11 x64, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (output sebenar, kod keluar 2, tiada apa-apa dimuat turun):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Baca fakta ini sebelum bersetuju. Pastikan ruang cakera dan sambungan yang anda sanggup gunakan mencukupi, dan baca lesen model. Lesen yang disenaraikan ialah dakwaan penerbit, jadi baca lesen sebenar sebelum membina apa-apa menggunakan model itu. Untuk bersetuju:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Kami tidak menjalankan proses muat turun itu sendiri kerana model sudah ada pada komputer yang kami gunakan, jadi tiada output muat turun sebenar untuk dipaparkan. Logik keputusan diliputi oleh ujian unit yang menggunakan model palsu.

Jika anda sudah memuat turun model menggunakan alat baris perintah Foundry Local, SDK mungkin mencari dalam folder yang berbeza daripada folder yang digunakan oleh alat itu. Pada komputer kami, memang begitu: SDK menyatakan `cached: False` sehingga kami menambahkan `--cache-dir <folder with your downloaded models>`. Alat baris perintah `foundry cache location` menunjukkan foldernya.

## ✍️ Contoh: [Melabel Soalan dan Memanggil Alat dengan Foundry Local](X2-FoundryLocal.ipynb)

Buka [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) buku nota dan jalankannya sel demi sel. Pilih kernel (persekitaran Python) tempat anda menjalankan `pip install -r requirements.txt`. Buku nota ini menerangkan setiap langkah semasa anda melakukannya, dan menyimpan output daripada satu pelaksanaan sebenar supaya anda dapat membandingkan hasil anda. Tiada model dimuat turun melainkan anda menukar `I_CONSENT_TO_DOWNLOAD`.

Lebih suka menggunakan terminal? Jalankan pelajaran yang sama sebagai skrip dari folder ini:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Pilihan | Fungsinya |
|---|---|
| `--alias` | Alias model yang hendak digunakan. Wajib diisi dan tiada nilai lalai. `qwen2.5-0.5b` ialah alias yang kami *uji*, bukan cadangan |
| `--list` | Menyenaraikan model yang boleh digunakan oleh pelajaran ini, kemudian berhenti |
| `--cache-dir` | Folder yang menyimpan model yang anda muat turun. Biarkan kosong untuk menggunakan folder lalai SDK |
| `--consent-download` | Bersetuju untuk memuat turun model jika tiada |
| `--system-prompt-file` | Menggunakan gesaan sistem anda sendiri daripada fail teks, bukannya gesaan terbina dalam |
| `--limit N` | Hanya menggunakan N soalan pertama. Skor kemudiannya menggunakan N sebagai penyebut |
| `--skip-tool` | Melangkau perjalanan pergi balik alat |
| `--results-json` | Menulis jawapan mentah, masa dan skor ke fail JSON |
| `--questions` | Menggunakan fail soalan berlabel yang lain |

Skrip keluar dengan kod 0 apabila selesai, 1 apabila berlaku kegagalan dan 2 apabila dilangkau (contohnya, alias yang tiada dalam katalog, atau model yang belum dimuat turun dan tiada kebenaran diberikan).

`qwen2.5-0.5b` ialah model yang sangat kecil daripada keluarga yang lebih lama. Model kecil yang lebih baharu mungkin memberikan hasil yang lebih baik, tetapi kami tidak menguji model lain, dan setiap model baharu memerlukan keputusan muat turun serta semakannya sendiri.

Output di bawah datang daripada pelaksanaan skrip dan notebook kami. Semuanya benar-benar diperoleh, dan tiada yang disunting kecuali apabila sesuatu blok menyatakan “petikan”.

> **Contoh pelaksanaan pada 2026-12-11, komputer riba Windows 11 x64 (Intel Core Ultra 9 285H, memori 63 GB; model dijalankan pada CPU; dikongsi dengan program lain dan sibuk pada masa itu), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Model itu sudah ada pada komputer ini dan kami menghalakan `--cache-dir` kepadanya. Masa anda mungkin berbeza.

## Satu Pelengkapan Sembang

Satu **pelengkapan sembang** ialah satu soalan dan satu jawapan. Skrip memuatkan model ke dalam memori (9.2 saat dalam pelaksanaan notebook) dan memintanya menerangkan perceptron dalam satu ayat, dengan jawapan dihadkan kepada 80 token supaya komputer yang perlahan tidak perlu menunggu esei yang panjang.

*Contoh pelaksanaan pada 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (pelaksanaan skrip, petikan):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Perkara yang perlu diperhatikan:

* Jawapan terhenti di tengah-tengah ayat. `finish: length` menunjukkan bahawa had 80 token yang menamatkannya, bukannya model. `finish: stop` bermaksud model selesai menjawab dengan sendirinya.
* Kami meminta *satu* ayat tetapi mendapat beberapa ayat. Model kecil sering mengabaikan arahan panjang jawapan.
* Fasih tidak semestinya betul. “Pengelasan binari” bermaksud dua kelas, tetapi jawapan itu menyebut “dua atau lebih kumpulan”. Teks yang lancar boleh menyembunyikan kesilapan, sebab itulah pelajaran selebihnya memberikan skor kepada jawapan dan bukannya mempercayai cara jawapan itu dibaca.
* Suhunya ialah 0, yang bermaksud model sentiasa memilih token seterusnya yang paling berkemungkinan, jadi soalan yang sama sepatutnya memberikan jawapan yang sama. Ini menjadikan hasil *boleh diulang*. tetapi tidak menjadikannya betul.

## Labelkan Soalan dan Berikan Skor kepada Jawapan

`support_questions.json` mengandungi 20 **rekaan** soalan yang mungkin ditanya oleh pelajar kepada kursus ini, tanpa menggunakan data pelajar sebenar. Setiap soalan mempunyai label emas. Terdapat lima label (`setup`, `notebook`, `concept`, `ethics` dan `other`) serta empat soalan bagi setiap label. Program yang sentiasa meneka *label yang sama* akan mendapat 4 daripada 20 jawapan yang betul, begitu juga tekaan rawak secara purata (satu daripada lima). Itulah skor yang perlu dilepasi oleh model untuk menunjukkan bahawa ia melakukan sesuatu yang berguna.

Gesaan **sistem** ialah arahan yang dibaca oleh model sebelum setiap soalan. Inilah arahan terbina dalam:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Setiap soalan dihantar kepada model sebagai `Question: <the question>` diikuti dengan `Label:`, dalam sesi sembang baharu, jadi sesuatu soalan tidak pernah melihat soalan lain. Setiap jawapan dihadkan kepada 16 token.

Model tidak sentiasa membalas dengan satu perkataan yang kemas, jadi pemarkahannya ringkas dan tegas. `normalise_answer` membuang ruang di kedua-dua hujung, menukar jawapan kepada huruf kecil dan mengekalkan **rentetan huruf pertamanya**. Jadi `Setup.` dan `**Setup**` menjadi `setup`, manakala `I think this is about ethics` menjadi `i`, yang bukan label. Jawapan kosong atau jawapan yang bukan salah satu daripada lima label dikira sebagai **tidak sah**. Jawapan itu salah, dan tetap dikira dalam jumlah 20. Anda mungkin tidak bersetuju dengan peraturan ini. Ini ialah peraturan yang *kami* tetapkan, dan peraturan yang berbeza akan memberikan skor yang berbeza.

`score_labels` membandingkan jawapan yang dinormalkan dengan label emas. Ia memulangkan bilangan jawapan betul, jumlah keseluruhan (penyebut), bilangan jawapan tidak sah dan **jadual kekeliruan**: satu baris bagi setiap label emas, satu lajur bagi setiap jawapan, supaya jawapan yang betul terletak pada pepenjuru. Ia tidak mencetak peratusan kerana peratusan daripada 20 soalan kelihatan lebih tepat daripada yang sebenarnya.

*Contoh pelaksanaan pada 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (pelaksanaan skrip dengan gesaan terbina dalam, petikan):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Cara membaca hasil ini:

* Model mendapat **6 daripada 20** jawapan betul, berbanding 4 daripada 20 jika sentiasa meneka satu label. Dua soalan lebih baik **bukan** bukti bahawa pengelas itu baik, dan dengan hanya 20 soalan, satu atau dua jawapan boleh mengubah hasilnya.
* Model itu **tidak pernah** menjawab `concept` atau `other`. Sebaliknya, ia menjawab `notebook` sebanyak 8 kali dan `ethics` sebanyak 7 kali, jadi 15 daripada 20 jawapan hanya menggunakan dua perkataan itu.
* 3 daripada 20 jawapan **tidak sah**: `activation`, `convolutions` dan `language` ialah perkataan yang disalin daripada soalan, bukannya label.
* Jawapannya pendek (37 token pelengkapan bagi kesemua 20 jawapan), tetapi arahan dan soalan dihantar semula pada setiap panggilan. Itulah punca 2636 token gesaan.
* Masa yang dicatat adalah untuk komputer yang sibuk dan dikongsi. 20 soalan yang sama mengambil masa 70.21 saat dalam pelaksanaan skrip ini dan 84.74 saat dalam pelaksanaan notebook, yang turut memberikan 20 jawapan mentah yang sama.

### Catatan Jujur tentang Satu Perubahan Gesaan

Selepas pelaksanaan pertama, kami mencuba **satu** perubahan pada gesaan: baris terakhir, `Reply with the label only: one lowercase word and nothing else.`, menjadi `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Berikut ialah semua pelaksanaan yang kami lakukan:

| Pelaksanaan (skrip atau notebook) | Gesaan | Betul | Tidak sah | Masa untuk 20 panggilan |
|---|---|---|---|---|
| Skrip | Terbina dalam | 6 daripada 20 | 3 daripada 20 | 70.21 s |
| Notebook | Terbina dalam | 6 daripada 20 | 3 daripada 20 | 84.74 s |
| Skrip | Baris terakhir diubah | 7 daripada 20 | 4 daripada 20 | 47.83 s |

* Baris yang diubah itu mengubah **15 daripada 20 jawapan** (hanya 5 kekal sama selepas dinormalkan), namun skornya berubah sebanyak satu soalan (daripada 6 kepada 7 daripada 20) dan bilangan jawapan tidak sah meningkat daripada 3 kepada 4. Perubahan yang menggerakkan skor sebanyak satu soalan daripada 20 ialah hingar, bukannya kemajuan.
* Titik buta model itu berubah. Dengan gesaan terbina dalam, ia tidak pernah menjawab `concept` atau `other`. Dengan baris yang diubah, ia tidak pernah menjawab `setup` atau `notebook`.
* Kami menyunting gesaan itu *selepas* membaca kesilapan model pada 20 soalan yang sama ini, jadi skor 7 daripada 20 **bukan anggaran yang adil** tentang prestasi gesaan yang diubah pada soalan baharu. Soalan dan gesaan itu juga dihasilkan oleh penulis yang sama. Anggap semua angka ini sebagai latihan dalam kelas, bukannya penanda aras.

## Semak Satu Kesilapan Secara Manual

Skor tidak menunjukkan *sebab* sesuatu jawapan salah, jadi skrip menamatkan pelabelan dengan menyenaraikan setiap soalan yang tidak dikira betul (14 daripada 20 dalam pelaksanaan di atas), bersama jawapan mentahnya. Tugas anda ialah membaca sebahagiannya sendiri. Berikut ialah satu semakan langkah demi langkah.

*Contoh pelaksanaan pada 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (pelaksanaan skrip, petikan: 2 daripada 14 entri):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Semakan terperinci bagi q17**

1. **Baca soalan.** Soalan itu menyebut buku nota pelajaran tertentu serta sel di dalamnya. Gesaan menyatakan bahawa `notebook` bermaksud “masalah atau soalan tentang menjalankan buku nota pelajaran tertentu”, jadi label emas itu menepati gesaan.
2. **Baca takrif lain dalam gesaan.** `setup` bermaksud “memasang atau mengkonfigurasi perisian, persekitaran, kernel, perkakasan atau ruang kerja awan”. Ia menyenaraikan *kernel*, dan kernel yang terus dimulakan semula semasa memuatkan imej mungkin mengalami masalah memori, iaitu isu perkakasan. Gesaan itu menunjukkan kedua-dua kemungkinan.
3. **Buat keputusan.** Ini ialah label emas yang **boleh dipertikaikan** bersama takrif label yang bertindih. Ini bukan kesilapan model yang jelas: pembaca kedua boleh memilih `setup`.
4. **dengan munasabah.** Tentukan tindakan *Kekalkan label emas seperti yang ditulis. Mengubah label selepas melihat jawapan model akan menaikkan skor atas sebab yang salah. Jika anda mahu mengubah label atau takrif, lakukannya* sebelum

**pelaksanaan, kemudian berikan skor semula kepada kesemua 20 soalan..** Tidak semua kesilapan seperti yang ini `ethics`Baca q03, “Apakah perbezaan antara terlebih suai dan terkurang suai?”, yang mendapat `ethics` . Tiada cara membaca soalan itu yang menjadikan `setup`betul, jadi itu ialah kesilapan model yang nyata. Mengelaskan kesilapan mengikut jenis memberikan lebih banyak maklumat daripada skor sahaja. Jika label emas q17 ialah

## , skor pelaksanaan pertama akan menjadi 7 daripada 20 dan bukannya 6: satu label yang boleh dipertikaikan boleh mengubah skor sebanyak satu soalan penuh, menunjukkan betapa sedikitnya maklumat yang boleh diberikan oleh 20 soalan.

Benarkan Model Memanggil Alat **Alat** (yang juga dipanggil *panggilan fungsi*) ialah fungsi Python biasa yang mungkin diminta oleh model untuk dijalankan oleh kod anda. Model tidak menjalankan apa-apa sendiri: ia menulis nama alat dan beberapa argumen, lalu **kod anda menentukan** sama ada hendak menjalankannya. Alat dalam pelajaran ini ialah `lookup_lesson(topic)`. Alat ini sengaja dibuat kecil dan selamat: ia hanya membaca jadual yang ditulis di dalam `foundry_local_labeller.py`, tidak membuka fail, tidak menggunakan rangkaian, dan memulangkan tajuk serta laluan pelajaran atau `error`.

Kitaran ini mempunyai empat langkah:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Jangan sekali-kali mempercayai argumen daripada model.** Argumen itu tiba sebagai teks, dan teks boleh kosong, terlalu panjang, daripada jenis yang salah atau langsung bukan JSON. `run_tool_call` menyemak nama alat dan argumennya *sebelum* carian dijalankan: tepat satu kunci, `topic`, yang mengandungi rentetan sepanjang 1 hingga 60 aksara. Panggilan ini direka oleh kami (dan bukan output model):

*Contoh pelaksanaan pada 2026-12-11, SDK 2.4.1 (pelaksanaan notebook; tiada model terlibat dalam blok ini):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Sekarang kitaran sebenar bersama model. Kami *memaksa* langkah pertama dengan `ToolChoice.REQUIRED`, supaya demo sentiasa menunjukkan panggilan alat.

*Contoh pelaksanaan pada 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (pelaksanaan skrip):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Perkara yang perlu diperhatikan:

* **Kitaran itu berjaya.** Model menulis `{"topic":"perceptron"}`, kod kami menyemaknya, menjalankan carian dan menghantar hasilnya semula. Oleh sebab kami memaksa langkah pertama, pelaksanaan ini tidak memberitahu sama ada model akan memilih untuk menggunakan alat itu sendiri. Kami tidak mengujinya.
* **Bandingkan teks akhir dengan hasil alat.** Ayat pertama sepadan dengan tajuk `Perceptron` dan folder `lessons/3-NeuralNetworks/03-Perceptron/` (model itu tidak menyertakan nama fail `README.md`). Ayat kedua pula **tidak** berasal daripada alat, yang hanya memulangkan tajuk dan laluan. Model menambahkannya, dan maklumatnya sangat sedikit. Hasil alat boleh menyokong sebahagian jawapan tanpa menyokong keseluruhan jawapan.
* **`True` pada baris terakhir ialah semakan yang lemah.** Ia hanya menyatakan bahawa jawapan itu menyebut folder atau laluan pelajaran. Ia tidak menyatakan bahawa setiap dakwaan dalam jawapan itu disokong.

## Latihan

Setiap latihan hanya menggunakan notebook, skrip dan folder ini, tanpa memerlukan muat turun tambahan.

1. **Semak satu kesilapan secara manual.** Pilih satu soalan daripada senarai kesilapan anda yang *bukan* q17. Catatkan soalan, label emas, jawapan mentah dan keputusan anda: *kesilapan model*, *label emas yang boleh dipertikaikan*, *pemarkah terlalu tegas* atau *gesaan tidak jelas*. Jika anda memilih “label emas yang boleh dipertikaikan”, nyatakan label yang akan anda berikan dan sebabnya. Templat:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Atasi garis dasar?** Bandingkan skor model dengan skor “sentiasa meneka satu label”, iaitu 4 daripada 20. Dengan hanya 20 soalan, adakah perbezaan itu cukup besar untuk membawa makna? Apakah yang perlu anda ketahui?
3. **Ubah prompt, kemudian semak secara adil.** Salin prompt sistem ke dalam fail teks anda sendiri, ubah perkataannya dan jalankan skrip dengan `--system-prompt-file`. Catat setiap perkataan yang anda cuba. Jika anda mengubah perkataan sambil melihat 20 soalan ini, skor baharu itu bukan lagi anggaran yang adil. Tulis 5 hingga 10 **baharu** soalan dengan label jawapan yang betul *sebelum* anda menjalankannya, dan laporkan kedua-dua skor berserta penyebutnya.
4. **Ajarkan perkataan baharu kepada alat.** Alat itu belum mengetahui perkataan "neuron", jadi `lookup_lesson("neuron")` mengembalikan ralat. Dalam `foundry_local_labeller.py`, tambahkan `"neuron"` pada kata kunci entri Perceptron dalam `LESSONS` jadual, panggil `lookup_lesson("neuron")` dan pastikan ia kini mengembalikan pelajaran Perceptron. Kemudian jalankan ujian unit dari folder ini: `python -m unittest discover -s tests`. Ujian ini tidak memerlukan SDK atau model. Akhir sekali, ubah kata kunci anda kepada `"Neuron"` dengan huruf besar dan jalankan ujian sekali lagi. Ujian yang manakah gagal, dan mengapakah carian itu turut gagal? (Petunjuk: carian menukarkan topik kepada huruf kecil sebelum membandingkannya.)

## Penggunaan Bertanggungjawab

* **Model dengan setengah bilion parameter bukan pengelas yang baik.** Skor di atas membuktikannya. Skor itu juga berdasarkan 20 soalan rekaan yang ditulis oleh pengarang prompt yang sama, jadi anggaplah ia sebagai latihan dalam kelas dan bukannya penanda aras. Jangan gunakan model seperti ini untuk membuat sebarang keputusan tentang orang sebenar, termasuk mesej daripada pelajar sebenar.
* **Semak perkara yang dikatakan model, walaupun selepas panggilan alat.** Teks akhir dalam "Biarkan Model Memanggil Alat" mengandungi dakwaan yang tidak pernah diberikan oleh alat itu. Bandingkan jawapan dengan hasil alat sebelum mengulanginya.
* **Gunakan data rekaan atau data yang penggunaannya dipersetujui.** Jangan tampal mesej pelajar sebenar, data peribadi atau apa-apa yang sulit ke dalam model melainkan anda berhak berbuat demikian dan tahu ke mana teks itu dihantar. Menjalankannya secara setempat memastikan *model* berada pada komputer anda. Pelajaran ini mengarahkan SDK supaya tidak menghantar telemetri yang tidak penting, tetapi kami tidak memeriksa trafik rangkaian, jadi kami tidak dapat menjamin bahawa tiada apa-apa yang meninggalkan komputer anda. Memuat turun model memang menggunakan rangkaian.
* **Letakkan kawalan keselamatan pada alat.** Sahkan perkara yang dihantar oleh model, dedahkan hanya perkara yang diperlukan, jadikan alat baca sahaja melainkan seseorang meluluskan tindakan, dan catat perkara yang dijalankan. `lookup_lesson` membaca jadual tetap dan tiada yang lain.
* **Semak lesen.** Pelajaran ini hanya menerima model yang metadatanya menyatakan `apache-2.0` atau `mit`. Metadata ialah dakwaan penerbit, jadi baca lesen mana-mana model sebelum menggunakannya sebagai asas kerja anda.
* **Nyatakan perkara yang anda ukur.** Sentiasa laporkan skor bersama penyebutnya, model, versi SDK dan prompt, serta nyatakan sama ada prompt diubah selepas anda melihat ralat.

## Penyelesaian Masalah

Semua perkara di bawah adalah biasa apabila anda mencuba sesuatu yang baharu, dan tiada satu pun daripadanya berpunca daripada kesilapan anda.

| Perkara yang anda lihat | Sebab ia berlaku | Perkara yang perlu dilakukan |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Atau pip memaparkan `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Versi Python anda lebih baharu daripada julat yang disokong oleh SDK | Cipta persekitaran maya baharu dengan Python 3.11 hingga 3.14 dan pasang semula |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK tiada dalam persekitaran yang menjalankan kod. Dalam buku nota, itu ialah persekitaran kernel, bukannya terminal anda | Pasang keperluan dalam persekitaran tersebut dan mulakan semula kernel |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias tersalah eja, atau katalog anda tidak menyenaraikannya | Jalankan `--list` dan salin alias daripadanya. Tiada model dimuat turun |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Ini langkah persetujuan, bukannya ralat | Setuju dengan `--consent-download`, atau baca baris seterusnya |
| `cached: False` atau `downloaded=no`, tetapi anda telah pun memuat turun model itu | SDK mencari dalam folder yang berbeza daripada folder tempat model berada | Tambahkan `--cache-dir <folder with your downloaded models>` (dalam buku nota, tetapkan `CACHE_DIR`) |
| Anda mengubah `CACHE_DIR` dalam buku nota tetapi tiada apa-apa yang berubah | SDK sudah berjalan dalam kernel ini dan terus menggunakan tetapan pertamanya | Mulakan semula kernel dan jalankan sel sekali lagi dari awal |
| Permulaan pertama mengambil masa yang lama, atau keseluruhan proses mengambil masa beberapa minit | Dalam ujian kami, permulaan SDK mengambil masa 20 hingga 36 saat, dan komputer yang sibuk mengambil masa lebih lama | Tunggu dan tutup program yang tidak diperlukan. Dalam ujian kami, skrip menggunakan kira-kira 1.6 GB memori pada penggunaan puncaknya |
| Jawapan terhenti di tengah-tengah ayat dan memaparkan `finish: length` | Had token telah menamatkannya | Tingkatkan `max_output_tokens`, atau terima jawapan itu, seperti yang memang dilakukan oleh langkah pelabelan |
| Skor anda berbeza daripada contoh di sini | Versi SDK, fail model, perkakasan atau prompt yang berbeza menghasilkan jawapan yang berlainan | Bandingkan nombor *berserta penyebutnya*, dan bandingkan jenis kesilapan, bukan skor tepatnya |
| Selepas anda menaik taraf SDK sendiri, langkah alat menjawab "I'm sorry, but I can't assist with that request." | Itulah yang kami lihat pada SDK 2.5.0 dalam ujian alat kecil (lihat "Mengapa Versi SDK Ini Secara Tepat?") | Kembali kepada versi yang dikunci, atau jalankan semula langkah alat dan ujian unit sebelum mempercayai versi baharu itu |
| Langkah alat terhenti dengan ralat yang menyebut `multi-call assistant turn` (skrip memaparkan `FAILED: FoundryLocalException: ...`) | Model meminta dua panggilan alat dalam satu jawapan, tetapi `ask_with_tool` hanya menghantar kembali hasil untuk panggilan pertama, sedangkan SDK memerlukan hasil bagi setiap panggilan. Kami tidak melihat perkara ini dalam tiga kali kami menjalankan pelajaran ini (dua kali menjalankan skrip dan sekali menjalankan buku nota) | Langkau langkah itu dengan `--skip-tool`, atau ubah `ask_with_tool` supaya menjawab setiap panggilan: satu `ToolResultItem` bagi setiap id panggilan, semuanya dalam permintaan susulan yang sama |

## Perbezaan Platform

Foundry Local menyokong Windows, macOS (Apple silicon) dan Linux, menurut dokumentasi Microsoft. **Kami menjalankan pelajaran ini pada komputer riba Windows 11 x64, dengan model berjalan pada CPU.** Komputer riba itu juga mempunyai pemproses grafik (GPU) dan unit pemprosesan neural (NPU), dan kami tidak menggunakannya. Kami tidak menjalankannya pada macOS atau Linux, jadi kami tidak dapat memastikan bahawa SDK yang dikunci boleh dipasang di sana, atau alias dan varian CPU yang sama tersedia dalam katalog anda. Jalankan `--list` untuk melihat pilihan yang tersedia pada komputer anda. Jika alias tiada, skrip akan berhenti dengan mesej yang jelas dan tidak memuat turun apa-apa.

Pelajaran ini meminta **varian CPU** bagi sesuatu model dengan sengaja, supaya setiap pelajar mendapat jenis pelaksanaan yang sama. Katalog juga mungkin menawarkan varian GPU dan NPU. Kami tidak mengujinya, dan varian tersebut mungkin lebih pantas atau berfungsi secara berbeza. Perintah untuk mencipta dan mengaktifkan persekitaran maya berbeza antara Windows dengan macOS atau Linux (lihat Pemasangan), dan folder lalai untuk model yang dimuat turun bergantung pada sistem anda, jadi tambahkan `--cache-dir` jika skrip tidak dapat mencari model yang telah anda muat turun.

## Perkara yang Kami Uji dan Tidak Uji

| Perkara | Cara | Status |
|---|---|---|
| Pemarkah, alat carian, semakan argumen, penyeragaman jawapan, keputusan persetujuan | 62 ujian unit dengan model olok-olok, tanpa SDK dan tanpa model: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Dijalankan |
| 62 ujian unit yang sama pada versi lain dalam julat tersebut | Perintah yang sama pada Windows 11 x64 dengan Python 3.11.18, 3.12.16, 3.14.10 dan 3.15.2, dalam persekitaran tanpa SDK (ujian tidak memerlukannya) | Dijalankan |
| Memasang SDK pada Python 3.14 | Dalam persekitaran maya baharu pada Python 3.14.10, `pip install -r requirements.txt` memasang `foundry-local-sdk` 2.4.1 dan `onnxruntime` 1.31.0, dan kedua-duanya berjaya diimport. 62 ujian itu juga lulus di sana. Tiada model dimuatkan | Dijalankan (ujian ringkas) |
| Pelengkapan sembang, pelabelan 20 soalan dan proses ulang alik alat dengan model sebenar | Skrip, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (dua kali dijalankan, satu daripadanya dengan prompt yang diubah) | Dijalankan |
| Buku nota | Dijalankan dari awal hingga akhir sekali, dalam kernel baharu, dengan model yang sudah berada pada komputer | Dijalankan |
| Cabang persetujuan | Skrip pada komputer yang folder lalai SDK-nya tidak mengandungi model | Dijalankan |
| Mesej langkau | Alias yang tidak wujud (Python 3.13.14) dan Python 3.15.2 (simulasi pip dan skrip, tanpa SDK) | Dijalankan |
| Muat turun itu sendiri | | **Tidak dijalankan** (model sudah berada pada komputer) |
| Skrip dengan model sebenar pada Python 3.11, 3.12 dan 3.14, serta pemasangan SDK pada 3.11 dan 3.12 | | **Tidak dijalankan** |
| macOS, Linux, varian GPU dan NPU | | **Tidak dijalankan** |
| Mana-mana model selain `qwen2.5-0.5b`; membiarkan model memilih alat sendiri | | **Tidak dijalankan** |
| Ujian alat kecil pada SDK 2.4.1 dan 2.5.0, bukan sebahagian daripada folder ini | Satu alat cuaca, kemudian permintaan kedua yang menghantar semula hasilnya: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Dijalankan |
| SDK 2.5.0 dengan skrip pelajaran ini sendiri | | **Tidak dijalankan** (lihat "Mengapa Versi SDK Ini Secara Tepat?") |

## Langkah Seterusnya

Jika anda mahu mencuba model yang dihoskan, lihat [tambahan Microsoft Foundry](../X3-Foundry/README.md). Cara itu memerlukan langganan Azure dan mungkin melibatkan kos, dan pelajaran ini tidak bergantung padanya. Untuk melihat cara model setempat menukarkan ayat kepada vektor, cuba [tambahan embeddings](../X4-Embeddings/README.md).

## Fail dalam Folder Ini

| Fail | Kandungannya |
|---|---|
| `README.md` | Pelajaran ini |
| `X2-FoundryLocal.ipynb` | Buku nota, dengan output daripada satu pelaksanaan sebenar yang disimpan di dalamnya |
| `foundry_local_labeller.py` | Kod pembantu dan skrip baris perintah: pemarkah, alat carian dan penyesuai Foundry Local |
| `support_questions.json` | 20 soalan rekaan berserta label jawapan yang betul |
| `requirements.txt` | SDK yang dikunci |
| `tests/test_scorer.py` | Ujian unit luar talian |

## Rujukan

* [Apakah itu Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Mulakan penggunaan Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Rujukan SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Rujukan CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (alat baris perintah itu dalam pratonton)
* [Foundry Local di GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->