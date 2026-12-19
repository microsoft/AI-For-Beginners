# Jalankan Model Bahasa Kecil di Komputer Anda Sendiri dengan Foundry Local

Selamat datang! Tambahan opsional ini menunjukkan cara menjalankan **model bahasa** (program yang membaca dan menulis teks) sepenuhnya **di komputer Anda sendiri**. Jalur yang diwajibkan tidak memerlukan akun, kunci, atau pembayaran, dan model tidak akan diunduh sebelum Anda menyetujuinya.

Anda akan memberi model dua tugas kecil. Pertama, model mengelompokkan 20 pertanyaan dukungan kursus rekaan ke dalam lima label, lalu Anda **menilai** jawabannya dengan aturan Python biasa. Kedua, model menjawab pertanyaan dengan meminta fungsi pencarian kecil yang hanya-baca (sebuah **alat**) yang menunjukkan pelajaran mana yang membahas suatu topik. Model yang sangat kecil sering membuat kesalahan, dan itulah inti pelajaran ini: Anda akan mengukur kesalahannya, membaca beberapa di antaranya secara manual, dan memutuskan sejauh mana model dapat dipercaya.

Pelajaran lain tidak bergantung pada pelajaran ini, jadi Anda bisa melewatinya sekarang dan kembali kapan saja.

## Yang Akan Anda Pelajari

* Apa itu Foundry Local dan cara menjalankan model dengan Python SDK-nya
* Cara melihat fakta tentang model (ukuran, lisensi, perangkat) *sebelum* Anda setuju mengunduhnya
* Cara mengirim satu pesan chat serta membaca jawaban, jumlah token, dan waktunya
* Cara menilai model dengan 20 pertanyaan berlabel, dan alasan skor memerlukan *penyebut* ("6 dari 20", bukan hanya persentase)
* Cara meninjau satu jawaban yang salah secara manual dan memutuskan apakah itu kesalahan model, label yang bisa diperdebatkan, atau masalah penilai
* Cara model dapat memanggil alat dengan aman: periksa argumennya, jalankan fungsi hanya-baca, lalu kirim hasilnya kembali

## Apa Itu Foundry Local?

**Foundry Local** adalah runtime Microsoft untuk menjalankan model AI di perangkat Anda sendiri. Foundry Local menyediakan Python **SDK** (kit pengembangan perangkat lunak: paket yang memungkinkan kode Anda menggunakannya), katalog model yang disiapkan untuk komputer sehari-hari, serta pemanfaatan perangkat keras Anda secara otomatis, dengan CPU sebagai cadangan. Setiap model mungkin tersedia dalam beberapa *varian*. Varian adalah satu versi model yang dibuat untuk satu jenis perangkat keras: prosesor (CPU)kartu grafis (GPU) atau unit pemrosesan saraf (NPU). Pelajaran ini selalu meminta varian CPU, sehingga setiap peserta didik mendapatkan jenis proses yang sama.

Dengan SDK, model berjalan **di dalam program Python Anda sendiri**, sehingga Anda tidak perlu menjalankan server terpisah. Foundry Local juga memiliki alat baris perintah (yang masih dalam pratinjau) dan server web lokal opsional. Pelajaran ini tidak menggunakan keduanya.

Apakah ini privat? Dokumentasi Microsoft menyatakan bahwa prompt dan jawaban diproses di perangkat, dan Foundry Local tetap dapat menggunakan jaringan untuk mengunduh model dan komponen serta untuk diagnostik opsional. Azure tidak diperlukan. Menjalankan model secara lokal membuat teks Anda tetap berada di komputer, tetapi tidak menjamin model benar atau tidak berbahaya, jadi baca bagian Penggunaan yang Bertanggung Jawab sebelum menggunakan model untuk hal nyata.

Beberapa istilah yang digunakan dalam pelajaran ini:

| Istilah | Maknanya di sini |
|---|---|
| model | berkas besar berisi angka yang mengubah teks Anda menjadi jawaban |
| alias | nama singkat model dalam katalog, seperti `qwen2.5-0.5b` (yang `0.5b` berarti sekitar setengah miliar angka yang dapat disesuaikan, jumlah yang sangat kecil dibandingkan dengan model di balik layanan chat yang dihoskan) |
| token | bagian kecil teks, kira-kira satu kata pendek atau sebagian kata |
| label acuan | jawaban yang kami tetapkan sebagai benar *sebelum* model mana pun melihat pertanyaannya |
| penyebut | jumlah total yang menjadi dasar skor: dalam "6 dari 20", penyebutnya adalah 20 |
| alat | fungsi biasa yang boleh diminta model *untuk* dijalankan oleh kode Anda |

## Sebelum Memulai

| Yang diperlukan | Detail |
|---|---|
| Python | 3.11 hingga 3.14, rentang yang dinyatakan oleh SDK yang dipatok versinya. Kami menjalankan pelajaran ini dengan model sebenarnya di Python 3.13.14, dan pengujian unit pada setiap versi dalam rentang tersebut (lihat [Yang Kami Uji dan Tidak Kami Uji](#what-we-tested-and-what-we-did-not)) |
| Ruang disk | sekitar 300 MB untuk paket Python, ditambah 822 MB untuk model yang kami uji, setelah Anda menyetujui pengunduhannya |
| Memori | dalam pengujian kami, skrip menggunakan sekitar 1,6 GB pada puncaknya |
| Waktu | sediakan beberapa menit. Dalam pengujian kami, SDK membutuhkan 20 hingga 36 detik untuk memulai, dan seluruh pelajaran membutuhkan 97 detik (proses skrip tercepat kami) hingga 213 detik (proses notebook) di komputer yang sedang sibuk |
| Akun, kunci, atau pembayaran | tidak ada |
| Diuji di | Laptop Windows 11 x64, dengan model berjalan di CPU (lihat Perbedaan Platform) |

Jika Anda belum menyiapkan Python untuk kursus ini, mulailah dengan [Cara menjalankan kode](../../0-course-setup/how-to-run.md).

## Instal

Buka terminal di folder ini (`lessons/X-Extras/X2-FoundryLocal`) lalu buat **lingkungan virtual**. Ini adalah folder paket pribadi, sehingga pelajaran ini tidak mengubah lingkungan Python Anda yang lain.

Di Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

Di macOS atau Linux (kami hanya menguji perintah Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` harus menampilkan versi dari 3.11 hingga 3.14. Jika Anda menggunakan lingkungan conda kursus ini, jalankan `python --version` di sana terlebih dahulu, karena SDK ini tidak dapat diinstal pada versi yang lebih lama atau lebih baru. `pip install -r requirements.txt` kemudian menginstal SDK dan semua kebutuhannya; inilah satu-satunya langkah instalasi. Anda tidak perlu menginstal alat baris perintah Foundry Local.

Skrip tidak memerlukan hal lain. Untuk menjalankan **notebook** dari lingkungan virtual baru, lingkungan tersebut juga memerlukan kernel notebook: jalankan `pip install ipykernel` di sana (kami menjalankan notebook dengan `ipykernel` 7.4.0), atau gunakan lingkungan conda kursus ini yang sudah menyertakannya.

### Mengapa Menggunakan Versi SDK yang Persis Ini?

`requirements.txt` berisi satu baris: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** mematok satu versi dengan sengaja. Kami memilih versi terbaru yang lolos pemeriksaan, bukan versi terbaru yang tersedia: pada 2026-12-11, 2.5.0 adalah versi terbaru di indeks paket yang kami gunakan. Dalam pengujian kecil alat yang tidak termasuk dalam folder ini (satu alat cuaca, lalu permintaan kedua yang mengirim hasil alat kembali), 2.4.1 menggunakan hasil tersebut dalam jawabannya, tetapi 2.5.0 melakukan pemanggilan alat yang sama lalu menjawab "Maaf, tetapi saya tidak dapat membantu permintaan itu." Kami menjalankan pengujian tersebut pada 2.4.1 dan 2.5.0 pada 2026-12-11. Pemeriksaan sebelumnya pada 2.2.1, 2.3.0, 2.3.1, dan 2.4.0 juga menghasilkan jawaban yang benar, dan kami tidak mengulanginya. Chat biasa berfungsi pada 2.5.0. Pengujian ini menggunakan satu model yang sangat kecil, jadi kami tidak dapat memastikan apakah model yang lebih besar juga terdampak, dan kami tidak menjalankan skrip pelajaran ini sendiri pada 2.5.0. Kami mematok versi 2.4.1. Jika nanti Anda ingin menggunakan SDK yang lebih baru, jalankan kembali pengujian unit dan langkah alat sebelum memercayainya.
* **`; python_version < "3.15"`** adalah sebuah *penanda*. Ini memberi tahu pip agar menggunakan baris ini hanya pada Python yang lebih lama dari 3.15, karena metadata SDK itu sendiri menyatakan dukungan untuk Python 3.11 hingga 3.14. Pada Python 3.15, pip menampilkan `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` dan tidak menginstal apa pun, lalu skrip berhenti dengan pesan yang jelas (lihat Pemecahan Masalah).
* Nama paketnya adalah **`foundry-local-sdk`**. Paket bernama `foundry-local` (tanpa `-sdk`) bukan SDK ini, jadi jangan menginstalnya.

### Periksa Instalasi (Tidak Ada Model yang Diunduh)

```powershell
python foundry_local_labeller.py --list
```

Ini memulai Foundry Local, menampilkan model yang dapat digunakan dalam pelajaran ini, dan tidak mengunduh model apa pun. Dalam pengujian kami, proses mulai pertama membutuhkan 20 hingga 36 detik. Daftarnya sengaja dibatasi: lisensi model harus menyatakan `apache-2.0` atau `mit`, harus memiliki varian CPU, dan harus berupa model teks untuk chat atau coding.

*Contoh proses pada 2026-12-11, laptop Windows 11 x64, Python 3.13.14, SDK 2.4.1 (cuplikan: tiga baris keluaran nyata dari perintah `--list` , dengan baris lainnya dihilangkan):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Setiap baris menampilkan alias, ukuran unduhan, apakah SDK menemukan model di folder yang diperiksanya (`downloaded`), dan apakah katalog menyatakan bahwa model mendukung pemanggilan alat. Jawaban terakhir itu adalah klaim penerbit, bukan bukti, jadi pelajaran ini mengujinya dengan proses bolak-balik nyata di bagian "Biarkan Model Memanggil Alat". Kami hanya menguji `qwen2.5-0.5b`. Baris lainnya disertakan agar Anda dapat melihat pilihan yang tersedia dalam katalog Anda sendiri.

Di sini `downloaded=no` ditampilkan meskipun model sudah ada di komputer tersebut, karena kami belum memberi tahu skrip lokasi model. Bagian "Periksa Sebelum Mengunduh" dan Pemecahan Masalah menjelaskan alasannya.

## Periksa Sebelum Mengunduh

Model adalah berkas besar, jadi pelajaran tidak boleh mengunduhnya tanpa sepengetahuan Anda. Pelajaran ini tidak pernah melakukannya. Jika model belum tersedia, skrip akan terlebih dahulu menampilkan fakta-faktanya lalu berhenti, dan hanya akan mengunduhnya jika Anda menambahkan `--consent-download` (di notebook, jika Anda mengubah `I_CONSENT_TO_DOWNLOAD` menjadi `True`).

| Situasi | Yang terjadi |
|---|---|
| Model sudah ada di komputer Anda | Tidak ada yang perlu diunduh, dan pelajaran berlanjut |
| Model belum tersedia dan Anda belum menyetujuinya | Skrip menampilkan fakta-faktanya, menyatakan bahwa tidak ada yang diunduh, lalu berhenti dengan kode keluar 2 |
| Model belum tersedia dan Anda menambahkan `--consent-download` | Skrip mengunduhnya, menampilkan satu baris setiap 10 persen, lalu melanjutkan |

Fakta-faktanya meliputi alias, varian persis, perangkat, ukuran unduhan, lisensi, dan folder tempat berkas akan disimpan. Berikut yang kami lihat di komputer dengan folder model default SDK yang kosong:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Contoh proses pada 2026-12-11, laptop Windows 11 x64, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (keluaran nyata, kode keluar 2, tidak ada yang diunduh):*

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

Baca fakta-fakta ini sebelum menyetujuinya. Pastikan ruang disk Anda mencukupi dan koneksi yang akan digunakan sesuai bagi Anda, lalu baca lisensi model. Lisensi yang tercantum merupakan klaim penerbit, jadi baca lisensi yang sebenarnya sebelum membuat apa pun berdasarkan model tersebut. Untuk menyetujuinya:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Kami tidak menjalankan proses pengunduhan itu sendiri, karena modelnya sudah ada di komputer yang kami gunakan, jadi tidak ada keluaran unduhan nyata yang dapat ditampilkan. Logika keputusan dicakup oleh pengujian unit yang menggunakan model tiruan.

Jika Anda sudah mengunduh model dengan alat baris perintah Foundry Local, SDK mungkin mencari di folder yang berbeda dari folder yang digunakan alat tersebut. Di komputer kami memang begitu: SDK menampilkan `cached: False` sampai kami menambahkan `--cache-dir <folder with your downloaded models>`. Alat baris perintah `foundry cache location` menampilkan foldernya.

## ✍️ Contoh: [Memberi Label pada Pertanyaan dan Memanggil Alat dengan Foundry Local](X2-FoundryLocal.ipynb)

Buka [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notebook dan jalankan sel demi sel. Pilih kernel (lingkungan Python) tempat Anda menjalankan `pip install -r requirements.txt`. Notebook menjelaskan setiap langkah saat dijalankan dan menyertakan keluaran dari satu proses nyata yang tersimpan di dalamnya, sehingga Anda dapat membandingkan hasil Anda. Model tidak akan diunduh kecuali Anda mengubah `I_CONSENT_TO_DOWNLOAD`.

Lebih suka menggunakan terminal? Jalankan pelajaran yang sama sebagai skrip dari folder ini:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Opsi | Fungsinya |
|---|---|
| `--alias` | Alias model yang akan digunakan. Wajib diisi dan tidak memiliki nilai default. `qwen2.5-0.5b` adalah alias yang kami *uji*, bukan rekomendasi |
| `--list` | Mencantumkan model yang dapat digunakan dalam pelajaran ini, lalu berhenti |
| `--cache-dir` | Folder tempat model yang Anda unduh disimpan. Biarkan kosong untuk menggunakan folder default SDK |
| `--consent-download` | Menyetujui pengunduhan model jika model belum tersedia |
| `--system-prompt-file` | Menggunakan prompt sistem Anda sendiri dari berkas teks, bukan prompt bawaan |
| `--limit N` | Hanya menggunakan N pertanyaan pertama. Skor kemudian menggunakan N sebagai penyebut |
| `--skip-tool` | Melewati proses bolak-balik alat |
| `--results-json` | Menulis jawaban mentah, waktu, dan skor ke file JSON |
| `--questions` | Menggunakan file pertanyaan berlabel yang lain |

Skrip keluar dengan kode 0 jika selesai, 1 jika terjadi kegagalan, dan 2 jika dilewati (misalnya, alias yang tidak ada di katalog, atau model yang belum diunduh tanpa persetujuan untuk mengunduhnya).

`qwen2.5-0.5b` adalah model yang sangat kecil dari keluarga lama. Model kecil yang lebih baru mungkin bekerja lebih baik, tetapi kami tidak menguji model lain, dan setiap model baru memerlukan keputusan pengunduhan serta pemeriksaannya sendiri.

Output di bawah ini berasal dari eksekusi skrip dan notebook kami. Semuanya nyata, dan tidak ada yang disunting kecuali jika suatu blok menyatakan "kutipan".

> **Contoh eksekusi pada 2026-12-11, laptop Windows 11 x64 (Intel Core Ultra 9 285H, memori 63 GB; model dijalankan di CPU; komputer digunakan bersama program lain dan sedang sibuk saat itu), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Model tersebut sudah ada di komputer ini dan kami mengarahkannya `--cache-dir` ke model itu. Waktu Anda akan berbeda.

## Satu Chat Completion

Satu **chat completion** adalah satu pertanyaan dan satu jawaban. Skrip memuat model ke memori (9,2 detik dalam eksekusi notebook) lalu memintanya menjelaskan perceptron dalam satu kalimat, dengan jawaban dibatasi hingga 80 token agar komputer yang lambat tidak harus menunggu esai panjang.

*Contoh eksekusi pada 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (eksekusi skrip, kutipan):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Hal yang perlu diperhatikan:

* Jawabannya terhenti di tengah kalimat. `finish: length` menunjukkan bahwa batas 80 token yang mengakhirinya, bukan modelnya. `finish: stop` berarti model menyelesaikannya sendiri.
* Kami meminta *satu* kalimat, tetapi mendapat beberapa kalimat. Model kecil sering mengabaikan instruksi panjang jawaban.
* Lancar bukan berarti benar. "Klasifikasi biner" berarti dua kelas, tetapi jawabannya menyebut "dua kelompok atau lebih". Teks yang mulus dapat menyembunyikan kesalahan, itulah sebabnya bagian pelajaran selanjutnya menilai jawaban alih-alih memercayai kelancarannya.
* Temperaturnya 0, yang berarti model selalu memilih token berikutnya yang paling mungkin, sehingga pertanyaan yang sama seharusnya menghasilkan jawaban yang sama. Ini membuat hasilnya *dapat diulang*. Namun, itu tidak membuatnya benar.

## Memberi Label pada Pertanyaan dan Menilai Jawaban

`support_questions.json` berisi 20 **rekaan** pertanyaan yang mungkin diajukan peserta didik dalam kursus ini, tanpa menggunakan data peserta didik sungguhan. Masing-masing memiliki label acuan. Ada lima label (`setup`, `notebook`, `concept`, `ethics` dan `other`) serta empat pertanyaan untuk setiap label. Program yang selalu menebak *label yang sama* akan menjawab 4 dari 20 dengan benar, begitu pula tebakan acak secara rata-rata (satu dari lima). Model harus mengungguli angka tersebut agar terbukti melakukan sesuatu yang berguna.

Prompt **sistem** adalah instruksi yang dibaca model sebelum setiap pertanyaan. Berikut prompt bawaan:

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

Setiap pertanyaan dikirim ke model sebagai `Question: <the question>` diikuti oleh `Label:`, dalam sesi obrolan baru, sehingga satu pertanyaan tidak pernah melihat pertanyaan lain. Setiap jawaban dibatasi hingga 16 token.

Model tidak selalu membalas dengan satu kata yang rapi, jadi penilainya dibuat sederhana dan ketat. `normalise_answer` menghapus spasi di kedua ujung, mengubah jawaban menjadi huruf kecil, dan mempertahankan **rangkaian huruf pertama**. Jadi `Setup.` dan `**Setup**` menjadi `setup`, dan `I think this is about ethics` menjadi `i`, yang bukan label. Jawaban kosong atau bukan salah satu dari lima label dihitung sebagai **tidak valid**. Jawaban itu salah, dan tetap dihitung dalam total 20. Anda mungkin tidak setuju dengan aturan ini. Ini adalah aturan yang *kami* tulis, dan aturan yang berbeda akan menghasilkan skor yang berbeda.

`score_labels` membandingkan jawaban yang dinormalisasi dengan label acuan. Hasilnya berupa jumlah jawaban benar, total (penyebutnya), jumlah jawaban tidak valid, dan sebuah **tabel kebingungan**: satu baris untuk setiap label acuan, satu kolom untuk setiap jawaban, sehingga jawaban yang benar berada pada diagonal. Tabel ini tidak mencetak persentase karena persentase dari 20 pertanyaan tampak lebih presisi daripada kenyataannya.

*Contoh eksekusi pada 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (eksekusi skrip dengan prompt bawaan, kutipan):*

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

* Model menjawab benar **6 dari 20** pertanyaan, dibandingkan 4 dari 20 jika selalu menebak satu label. Dua pertanyaan lebih baik **bukan** bukti bahwa model ini pengklasifikasi yang baik, dan dengan hanya 20 pertanyaan, satu atau dua jawaban saja dapat mengubah hasilnya.
* Model **tidak pernah** menjawab `concept` atau `other`. Model menjawab `notebook` sebanyak 8 kali dan `ethics` 7 kali, jadi 15 dari 20 jawaban hanya menggunakan dua kata tersebut.
* 3 dari 20 jawaban **tidak valid**: `activation`, `convolutions` dan `language` adalah kata-kata yang disalin dari pertanyaan, bukan label.
* Jawabannya singkat (37 token penyelesaian untuk semua 20 jawaban), tetapi instruksi dan pertanyaan dikirim ulang setiap kali pemanggilan. Itulah asal 2636 token prompt.
* Waktu tersebut diukur pada komputer bersama yang sedang sibuk. Dua puluh pertanyaan yang sama memerlukan 70,21 detik dalam eksekusi skrip ini dan 84,74 detik dalam eksekusi notebook, yang juga menghasilkan 20 jawaban mentah yang sama.

### Uraian Jujur tentang Satu Perubahan Prompt

Setelah eksekusi pertama, kami mencoba **satu** perubahan pada prompt: baris terakhir, `Reply with the label only: one lowercase word and nothing else.`, diubah menjadi `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Berikut semua eksekusi yang kami lakukan:

| Eksekusi (skrip atau notebook) | Prompt | Benar | Tidak valid | Waktu untuk 20 pemanggilan |
|---|---|---|---|---|
| Skrip | Bawaan | 6 dari 20 | 3 dari 20 | 70,21 dtk |
| Notebook | Bawaan | 6 dari 20 | 3 dari 20 | 84,74 dtk |
| Skrip | Baris terakhir diubah | 7 dari 20 | 4 dari 20 | 47,83 dtk |

* Baris yang diubah mengubah **15 dari 20 jawaban** (hanya 5 yang tetap sama setelah dinormalisasi), tetapi skornya berubah sebanyak satu pertanyaan (dari 6 menjadi 7 dari 20) dan jumlah jawaban tidak valid naik dari 3 menjadi 4. Perubahan skor sebanyak satu pertanyaan dari 20 adalah derau, bukan kemajuan.
* Titik lemah model bergeser. Dengan prompt bawaan, model tidak pernah menjawab `concept` atau `other`. Dengan baris yang diubah, model tidak pernah menjawab `setup` atau `notebook`.
* Kami menyunting prompt *setelah* membaca kesalahan model pada 20 pertanyaan yang sama ini, jadi skor 7 dari 20 **bukan perkiraan yang adil** tentang kinerja prompt yang diubah pada pertanyaan baru. Pertanyaan dan prompt itu juga dibuat oleh orang yang sama. Anggap semua angka ini sebagai latihan di kelas, bukan tolok ukur.

## Tinjau Satu Kesalahan Secara Manual

Skor tidak menjelaskan *mengapa* jawaban salah, jadi skrip mengakhiri proses pelabelan dengan daftar setiap pertanyaan yang tidak dihitung benar (14 dari 20 pada eksekusi di atas), beserta jawaban mentahnya. Tugas Anda adalah membaca beberapa di antaranya sendiri. Berikut satu tinjauan langkah demi langkah.

*Contoh eksekusi pada 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (eksekusi skrip, kutipan: 2 dari 14 entri):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Tinjauan lengkap q17**

1. **Baca pertanyaannya.** Pertanyaan itu menyebut notebook pelajaran tertentu dan sebuah sel di dalamnya. Prompt menyatakan bahwa `notebook` berarti "masalah atau pertanyaan tentang menjalankan notebook pelajaran tertentu", sehingga label acuannya sesuai dengan prompt.
2. **Baca definisi lain dalam prompt.** `setup` berarti "memasang atau mengonfigurasi perangkat lunak, lingkungan, kernel, perangkat keras, atau ruang kerja cloud". Definisi itu menyebut *kernel*, dan kernel yang terus memulai ulang saat memuat gambar bisa jadi mengalami masalah memori, yang merupakan masalah perangkat keras. Prompt mengarah ke kedua label.
3. **Berikan penilaian.** Ini adalah **label acuan yang dapat diperdebatkan** serta definisi label yang saling tumpang tindih. Ini bukan kesalahan model yang jelas: pembaca kedua dapat memilih dengan alasan yang masuk akal `setup`.
4. **Tentukan tindakan.** Pertahankan label acuan seperti yang tertulis. Mengubah label setelah melihat jawaban model akan menaikkan skor dengan alasan yang keliru. Jika ingin mengubah label atau definisi, lakukan *sebelum* eksekusi, lalu nilai kembali semua 20 pertanyaan.

**Tidak semua kesalahan seperti ini.** Baca q03, "Apa perbedaan antara overfitting dan underfitting?", yang mendapat jawaban `ethics`. Tidak ada penafsiran atas pertanyaan itu yang membuat `ethics` benar, jadi itu merupakan kesalahan model yang jelas. Mengelompokkan kesalahan berdasarkan jenisnya memberi tahu Anda lebih banyak daripada skor saja. Dan jika label acuan q17 adalah `setup`, skor eksekusi pertama akan menjadi 7 dari 20, bukan 6: satu label yang dapat diperdebatkan bisa mengubah skor sebanyak satu pertanyaan penuh, yang menunjukkan betapa sedikitnya informasi dari 20 pertanyaan.

## Biarkan Model Memanggil Alat

Sebuah **alat** (yang juga disebut *pemanggilan fungsi*) adalah fungsi Python biasa yang dapat diminta model untuk dijalankan oleh kode Anda. Model tidak pernah menjalankan apa pun sendiri: model menuliskan nama alat dan beberapa argumen, lalu **kode Anda yang memutuskan** apakah alat itu akan dijalankan. Alat dalam pelajaran ini adalah `lookup_lesson(topic)`. Alat ini sengaja dibuat kecil dan aman: hanya membaca tabel yang ditulis di dalam `foundry_local_labeller.py`, tidak membuka file, tidak menggunakan jaringan, dan mengembalikan judul serta jalur pelajaran atau `error`.

Proses bolak-balik ini memiliki empat langkah:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Jangan pernah memercayai argumen yang berasal dari model.** Argumen tersebut datang sebagai teks, dan teks bisa kosong, terlalu panjang, bertipe salah, atau bahkan bukan JSON. `run_tool_call` memeriksa nama alat dan argumennya *sebelum* pencarian dilakukan: tepat satu kunci, `topic`, yang berisi string sepanjang 1 hingga 60 karakter. Pemanggilan ini kami buat sendiri (bukan keluaran model):

*Contoh eksekusi pada 2026-12-11, SDK 2.4.1 (eksekusi notebook; blok ini tidak melibatkan model):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Sekarang proses bolak-balik yang sebenarnya dengan model. Kami *memaksa* langkah pertama menggunakan `ToolChoice.REQUIRED`, agar demo selalu menampilkan pemanggilan alat.

*Contoh eksekusi pada 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (eksekusi skrip):*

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

Hal yang perlu diperhatikan:

* **Proses bolak-baliknya berhasil.** Model menuliskan `{"topic":"perceptron"}`, kode kami memeriksanya, menjalankan pencarian, lalu mengirimkan hasilnya kembali. Karena kami memaksa langkah pertama, eksekusi ini tidak memberi tahu apakah model akan memilih menggunakan alat itu dengan sendirinya. Kami tidak mengujinya.
* **Bandingkan teks akhir dengan hasil alat.** Kalimat pertama sesuai dengan judul `Perceptron` dan foldernya `lessons/3-NeuralNetworks/03-Perceptron/` (model tidak menyertakan nama file `README.md`). Kalimat kedua **tidak** berasal dari alat, yang hanya mengembalikan judul dan jalur. Model menambahkannya sendiri, dan isinya tidak banyak berarti. Hasil alat dapat mendukung sebagian jawaban tanpa mendukung keseluruhannya.
* **`True` pada baris terakhir merupakan pemeriksaan yang lemah.** Pemeriksaan itu hanya menyatakan bahwa jawaban menyebut folder atau jalur pelajaran. Pemeriksaan itu tidak menyatakan bahwa setiap klaim dalam jawaban didukung bukti.

## Latihan

Setiap latihan hanya menggunakan notebook, skrip, dan folder ini, tanpa memerlukan unduhan tambahan.

1. **Tinjau satu kesalahan secara manual.** Pilih satu pertanyaan dari daftar kesalahan Anda yang *bukan* q17. Catat pertanyaannya, label acuan, jawaban mentah, dan penilaian Anda: *kesalahan model*, *label acuan yang dapat diperdebatkan*, *penilai terlalu ketat* atau *prompt tidak jelas*. Jika memilih "label acuan yang dapat diperdebatkan", sebutkan label yang akan Anda berikan dan alasannya. Templat:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Lampaui tolok ukur dasar?** Bandingkan skor model dengan skor "selalu menebak satu label", yaitu 4 dari 20. Dengan hanya 20 pertanyaan, apakah selisihnya cukup besar untuk berarti? Apa yang perlu Anda cari tahu?
3. **Ubah prompt, lalu lakukan pemeriksaan secara adil.** Salin prompt sistem ke berkas teks Anda sendiri, ubah susunan katanya, lalu jalankan skrip dengan `--system-prompt-file`. Catat setiap susunan kata yang Anda coba. Jika Anda menyempurnakan susunan kata sambil melihat 20 pertanyaan ini, skor baru tersebut tidak lagi menjadi perkiraan yang adil. Tulis 5 hingga 10 **pertanyaan baru** dengan label acuan *sebelum* Anda menjalankannya, dan laporkan kedua skor beserta penyebutnya.
4. **Ajarkan kata baru kepada alat.** Alat ini belum mengenal kata "neuron", jadi `lookup_lesson("neuron")` menghasilkan galat. Di `foundry_local_labeller.py`, tambahkan `"neuron"` ke kata kunci entri Perceptron di `LESSONS` tabel, panggil `lookup_lesson("neuron")` dan pastikan sekarang alat mengembalikan pelajaran Perceptron. Lalu jalankan pengujian unit dari folder ini: `python -m unittest discover -s tests`. Pengujian tersebut tidak memerlukan SDK maupun model. Terakhir, ubah kata kunci Anda menjadi `"Neuron"` dengan huruf kapital, lalu jalankan kembali pengujian. Pengujian mana yang gagal, dan mengapa pencarian juga gagal? (Petunjuk: pencarian mengubah topik menjadi huruf kecil sebelum membandingkannya.)

## Penggunaan yang Bertanggung Jawab

* **Model dengan setengah miliar parameter bukan pengklasifikasi yang baik.** Skor di atas menjadi bukti untuk hal itu. Skor tersebut juga didasarkan pada 20 pertanyaan rekaan yang ditulis oleh penulis prompt yang sama, jadi anggaplah ini sebagai latihan di kelas, bukan tolok ukur. Jangan gunakan model seperti ini untuk memutuskan apa pun tentang orang sungguhan, termasuk pesan dari pelajar sungguhan.
* **Periksa keluaran model, bahkan setelah pemanggilan alat.** Teks akhir dalam "Biarkan Model Memanggil Alat" memuat klaim yang tidak pernah diberikan oleh alat. Bandingkan jawaban dengan hasil alat sebelum mengulanginya.
* **Gunakan data rekaan atau data yang penggunaannya telah disetujui.** Jangan tempelkan pesan dari pelajar sungguhan, data pribadi, atau informasi rahasia apa pun ke dalam model, kecuali Anda berhak melakukannya dan tahu ke mana teks tersebut dikirim. Menjalankan model secara lokal membuat *model* tetap berada di komputer Anda. Pelajaran ini menginstruksikan SDK agar tidak mengirim telemetri yang tidak penting, tetapi kami tidak memeriksa lalu lintas jaringan, jadi kami tidak dapat menjamin bahwa tidak ada apa pun yang keluar dari komputer Anda. Mengunduh model memang menggunakan jaringan.
* **Pasang pengaman pada alat.** Validasi apa yang dikirim model, tampilkan hanya yang diperlukan, pastikan alat hanya dapat membaca kecuali disetujui seseorang, dan catat apa yang dijalankan. `lookup_lesson` membaca tabel tetap dan tidak melakukan hal lain.
* **Periksa lisensinya.** Pelajaran ini hanya menerima model yang metadatanya menyatakan `apache-2.0` atau `mit`. Metadata adalah klaim dari penerbit, jadi bacalah lisensi model apa pun sebelum menggunakannya sebagai dasar.
* **Jelaskan apa yang Anda ukur.** Selalu laporkan skor beserta penyebut, model, versi SDK, dan prompt-nya, serta nyatakan apakah prompt diubah setelah Anda melihat kesalahannya.

## Pemecahan Masalah

Semua hal di bawah ini merupakan sesuatu yang wajar saat mencoba hal baru, dan tidak satu pun merupakan kesalahan Anda.

| Yang Anda lihat | Penyebabnya | Tindakan yang perlu dilakukan |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Atau pip menampilkan `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Versi Python Anda lebih baru daripada rentang yang didukung SDK | Buat lingkungan virtual baru dengan Python 3.11 hingga 3.14, lalu instal kembali |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK tidak tersedia di lingkungan yang menjalankan kode. Di notebook, lingkungan tersebut adalah lingkungan kernel, bukan terminal Anda | Instal persyaratan ke lingkungan itu, lalu mulai ulang kernel |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias salah eja, atau katalog Anda tidak mencantumkannya | Jalankan `--list` dan salin alias darinya. Tidak ada model yang diunduh |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Ini adalah langkah persetujuan, bukan galat | Setujui dengan `--consent-download`, atau baca baris berikutnya |
| `cached: False` atau `downloaded=no`, tetapi modelnya sudah Anda unduh | SDK mencari di folder yang berbeda dari lokasi model | Tambahkan `--cache-dir <folder with your downloaded models>` (di notebook, atur `CACHE_DIR`) |
| Anda mengubah `CACHE_DIR` di notebook, tetapi tidak terjadi perubahan | SDK sudah berjalan di kernel ini dan tetap menggunakan pengaturan awalnya | Mulai ulang kernel dan jalankan kembali sel-selnya dari awal |
| Pemulaannya lambat, atau seluruh proses memerlukan beberapa menit | SDK membutuhkan 20 hingga 36 detik untuk mulai dalam pengujian kami, dan komputer yang sibuk akan lebih lambat | Tunggu, lalu tutup program yang tidak diperlukan. Dalam pengujian kami, skrip menggunakan memori sekitar 1,6 GB pada titik tertingginya |
| Jawaban terhenti di tengah kalimat dan menampilkan `finish: length` | Batas token tercapai | Naikkan `max_output_tokens`, atau terima saja, seperti yang memang dilakukan langkah pelabelan |
| Skor Anda berbeda dari contoh di sini | Versi SDK, berkas model, perangkat keras, atau prompt yang berbeda menghasilkan jawaban lain | Bandingkan angkanya *beserta penyebutnya*, dan bandingkan jenis kesalahannya, bukan skor persisnya |
| Setelah Anda meningkatkan SDK sendiri, langkah alat menjawab "I'm sorry, but I can't assist with that request." | Itulah yang kami lihat pada SDK 2.5.0 dalam pengujian kecil alat (lihat "Mengapa Versi SDK yang Persis Ini?") | Kembali ke versi yang dipatok, atau jalankan kembali langkah alat dan pengujian unit sebelum mempercayai versi baru |
| Langkah alat berhenti dengan galat yang menyebutkan `multi-call assistant turn` (skrip menampilkan `FAILED: FoundryLocalException: ...`) | Model meminta dua pemanggilan alat dalam satu jawaban, tetapi `ask_with_tool` hanya mengirimkan hasil untuk pemanggilan pertama, sedangkan SDK menginginkan hasil untuk setiap pemanggilan. Kami tidak melihat hal ini dalam tiga kali pengujian pelajaran ini (dua kali menjalankan skrip dan satu kali menjalankan notebook) | Lewati langkah tersebut dengan `--skip-tool`, atau ubah `ask_with_tool` agar menjawab setiap pemanggilan: satu `ToolResultItem` untuk setiap ID pemanggilan, semuanya dalam permintaan tindak lanjut yang sama |

## Perbedaan Platform

Menurut dokumentasi Microsoft, Foundry Local mendukung Windows, macOS (Apple silicon) dan Linux. **Kami menjalankan pelajaran ini di laptop Windows 11 x64, dengan model yang berjalan pada CPU.** Laptop tersebut juga memiliki prosesor grafis (GPU) dan unit pemrosesan neural (NPU), tetapi kami tidak menggunakannya. Kami tidak menjalankannya di macOS atau Linux, jadi kami tidak dapat memastikan bahwa SDK yang dipatok dapat dipasang di sana, atau bahwa alias dan varian CPU yang sama tersedia di katalog Anda. Jalankan `--list` untuk melihat apa yang tersedia di komputer Anda. Jika alias tidak ditemukan, skrip berhenti dengan pesan yang jelas dan tidak mengunduh apa pun.

Pelajaran ini meminta **varian CPU** model dengan sengaja agar setiap pelajar mendapatkan jenis proses yang sama. Katalog juga dapat menawarkan varian GPU dan NPU. Kami tidak mengujinya, dan varian tersebut mungkin lebih cepat atau berperilaku berbeda. Perintah untuk membuat dan mengaktifkan lingkungan virtual berbeda antara Windows dan macOS atau Linux (lihat Instalasi), dan folder bawaan untuk model yang diunduh bergantung pada sistem Anda, jadi tambahkan `--cache-dir` jika skrip tidak dapat menemukan model yang sudah Anda unduh.

## Yang Kami Uji dan yang Tidak Kami Uji

| Yang diuji | Caranya | Status |
|---|---|---|
| Pemberi skor, alat pencarian, pemeriksaan argumen, normalisasi jawaban, keputusan persetujuan | 62 pengujian unit dengan model tiruan, tanpa SDK dan model: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Dijalankan |
| 62 pengujian unit yang sama pada versi lain dalam rentang tersebut | Perintah yang sama di Windows 11 x64 dengan Python 3.11.18, 3.12.16, 3.14.10, dan 3.15.2, dalam lingkungan tanpa SDK (pengujian tidak memerlukannya) | Dijalankan |
| Menginstal SDK di Python 3.14 | Di lingkungan virtual baru dengan Python 3.14.10, `pip install -r requirements.txt` menginstal `foundry-local-sdk` 2.4.1 dan `onnxruntime` 1.31.0, dan keduanya berhasil diimpor. Ke-62 pengujian juga lulus di sana. Tidak ada model yang dimuat | Dijalankan (uji singkat) |
| Penyelesaian obrolan, pelabelan 20 pertanyaan, dan siklus bolak-balik alat dengan model sebenarnya | Skrip, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (dua kali dijalankan, salah satunya dengan prompt yang diubah) | Dijalankan |
| Notebook | Dijalankan dari awal hingga akhir sekali, di kernel baru, dengan model yang sudah ada di komputer | Dijalankan |
| Cabang persetujuan | Skrip di komputer yang folder bawaan SDK-nya tidak berisi model | Dijalankan |
| Pesan lewati | Alias yang tidak ada (Python 3.13.14) dan Python 3.15.2 (simulasi pip dan skrip, tanpa SDK) | Dijalankan |
| Proses pengunduhan itu sendiri | | **Tidak dijalankan** (model sudah ada di komputer) |
| Skrip dengan model sebenarnya di Python 3.11, 3.12, dan 3.14, serta instalasi SDK di 3.11 dan 3.12 | | **Tidak dijalankan** |
| macOS, Linux, varian GPU dan NPU | | **Tidak dijalankan** |
| Model apa pun selain `qwen2.5-0.5b`; membiarkan model memilih alat sendiri | | **Tidak dijalankan** |
| Pengujian kecil alat pada SDK 2.4.1 dan 2.5.0, bukan bagian dari folder ini | Satu alat cuaca, lalu permintaan kedua yang mengirimkan kembali hasilnya: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Dijalankan |
| SDK 2.5.0 dengan skrip pelajaran ini sendiri | | **Tidak dijalankan** (lihat "Mengapa Versi SDK yang Persis Ini?") |

## Langkah Selanjutnya

Jika Anda ingin mencoba model yang dihosting, lihat [materi tambahan Microsoft Foundry](../X3-Foundry/README.md). Cara tersebut memerlukan langganan Azure dan mungkin dikenai biaya, sedangkan pelajaran ini tidak bergantung padanya. Untuk melihat cara model lokal mengubah kalimat menjadi vektor, cobalah [materi tambahan embeddings](../X4-Embeddings/README.md).

## Berkas di Folder Ini

| Berkas | Isinya |
|---|---|
| `README.md` | Pelajaran ini |
| `X2-FoundryLocal.ipynb` | Notebook, dengan keluaran dari satu proses nyata yang disimpan di dalamnya |
| `foundry_local_labeller.py` | Kode pembantu dan skrip baris perintah: pemberi skor, alat pencarian, dan adaptor Foundry Local |
| `support_questions.json` | 20 pertanyaan rekaan beserta label acuannya |
| `requirements.txt` | SDK yang dipatok versinya |
| `tests/test_scorer.py` | Pengujian unit luring |

## Referensi

* [Apa itu Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Memulai dengan Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Referensi SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Referensi CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (alat baris perintah ini masih dalam pratinjau)
* [Foundry Local di GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->