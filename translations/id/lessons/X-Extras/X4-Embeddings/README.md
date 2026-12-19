# Membandingkan Embeddings dengan Model Lokal

Selamat datang! Tambahan opsional ini menyertai [pelajaran 14, Embeddings](../../5-NLP/14-Embeddings/README.md). Ini memungkinkan Anda mencoba **model embedding** (model yang mengubah kalimat menjadi daftar angka) di komputer sendiri, menggunakan Foundry Local. Jalur yang diwajibkan tidak memerlukan akun, kunci, atau pembayaran, dan tidak ada model yang diunduh sebelum Anda menyetujuinya.

Anda akan membandingkan dua cara untuk mengukur kemiripan dua kalimat. Yang pertama adalah **kantong kata** sederhana yang hanya menghitung kata-kata yang sama. Yang kedua adalah model embedding sungguhan. Keduanya dinilai pada 20 pertanyaan dukungan kursus buatan yang sama, sehingga Anda dapat melihat sendiri kelemahan masing-masing.

Tidak ada pelajaran lain yang bergantung pada pelajaran ini, jadi Anda bisa melewatinya sekarang dan kembali kapan pun Anda mau.

## Yang Akan Anda Pelajari

* Cara mengubah teks menjadi vektor dengan model embedding lokal, dan seperti apa vektor yang terdiri dari 1024 angka
* Cara mengukur kemiripan dua teks dengan **kemiripan kosinus**
* Cara membuat baseline kantong kata dalam beberapa baris Python, sebagai pembanding bagi model embedding
* Cara menilai metode dengan **tetangga terdekat, sisihkan satu**, dan mengapa suatu skor perlu *penyebut* ("15 dari 20", bukan sekadar persentase)
* Cara membaca satu jawaban yang salah secara manual dan menentukan siapa yang keliru: metodenya, labelnya, atau datanya

## Beberapa Istilah

| Kata | Artinya di sini |
|---|---|
| embedding | daftar angka yang mewakili makna teks, dibuat oleh sebuah model |
| vektor | daftar angka apa pun; di sini, 1024 angka untuk embedding dan 232 hitungan kata untuk kantong kata |
| kemiripan kosinus | angka dari -1 hingga 1 yang menunjukkan seberapa searah dua vektor; makin tinggi berarti makin mirip |
| kantong kata | menghitung frekuensi kemunculan setiap kata dan mengabaikan urutannya |
| tetangga terdekat | item lain yang *paling* mirip |
| sisihkan satu | setiap pertanyaan dibandingkan dengan 19 pertanyaan lainnya, tidak pernah dengan dirinya sendiri |
| label acuan | jawaban yang kami putuskan benar sebelum metode mana pun melihat pertanyaannya |
| penyebut | jumlah total yang menjadi dasar skor: dalam "15 dari 20", penyebutnya adalah 20 |
| alias | nama singkat model dalam katalog Foundry Local |

## Sebelum Memulai

| Yang Anda butuhkan | Detail |
|---|---|
| Python | 3.11 hingga 3.14, rentang yang dinyatakan oleh SDK yang dipatok versinya |
| Ruang disk | sekitar 300 MB untuk paket Python, ditambah 495 MB untuk mengunduh model (dalam pengujian kami, model menggunakan 511 MB ruang disk) |
| Memori | dalam pengujian kami, skrip menggunakan sekitar 1,6 GB pada penggunaan puncaknya (1556 MB) |
| Waktu | sediakan beberapa menit. Dalam pengujian kami, penyematan 36 kalimat pada CPU memerlukan 32 hingga 53 detik, dan seluruh skrip memerlukan 37 hingga 58 detik saat model sudah diunduh |
| Akun, kunci, atau pembayaran | tidak ada |
| Diuji pada | Laptop Windows 11 x64, dengan model berjalan pada CPU (lihat Perbedaan Platform) |

Jika Anda belum menyiapkan Python untuk kursus ini, mulai dengan [Cara menjalankan kode](../../0-course-setup/how-to-run.md).

## Instalasi

Buka terminal di folder ini (`lessons/X-Extras/X4-Embeddings`) dan buat **lingkungan virtual**, folder pribadi untuk paket.

Di Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

Di macOS atau Linux (kami hanya menguji perintah Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` berisi satu baris: `foundry-local-sdk==2.4.1; python_version < "3.15"`. Versi `==` dipatok secara sengaja: ini versi yang kami uji, dan [pelajaran X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) menjelaskan mengapa versi yang lebih baru tidak otomatis lebih baik. Kami tidak mencoba lab ini dengan SDK 2.5.0. Penanda `python_version < "3.15"` menghentikan pip pada Python yang tidak didukung SDK, lalu skrip berhenti dengan pesan yang jelas. Paket ini adalah `foundry-local-sdk`; paket bernama `foundry-local` adalah hal yang berbeda.

## Periksa Sebelum Mengunduh

Model adalah file berukuran besar, jadi lab ini tidak pernah mengunduhnya tanpa sepengetahuan Anda. Pertama, lihat apa yang tersedia di katalog Anda (ini tidak mengunduh apa pun):

```powershell
python 01_compare_embeddings.py --list
```

*Contoh eksekusi pada 2026-12-12, laptop Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Gunakan yang lebih kecil. Model 8b berukuran lebih dari sepuluh kali lipat, dan kami tidak menjalankannya. Tidak ada alias default karena Anda yang memilih modelnya.

Lalu jalankan skrip dengan alias tersebut. Jika model tidak tersedia dan Anda belum menyetujuinya, skrip akan mencetak informasi, menyatakan bahwa tidak ada yang diunduh, lalu berhenti dengan kode keluar 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Untuk menyetujuinya, tambahkan flag. Pengunduhan hanya dilakukan sekali:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Catatan tentang pemeriksaan model kursus

Kursus ini memiliki [pemeriksaan awal model](../../../etc/model-preflight/README.md) yang memeriksa model sebelum digunakan oleh pelajaran. Untuk `qwen3-embedding-0.6b` pemeriksaan itu menerima informasi katalog (varian CPU, 495 MB, `apache-2.0`, sumber publik), tetapi pemeriksaan langsungnya hanya dapat menguji model chat atau model pemanggil alat. Pemeriksaan tersebut tidak dapat menguji model embedding dan tidak pernah mengunduh model. Jadi, pemeriksaan langsung untuk lab ini adalah lab itu sendiri: skrip ini menolak model yang tugasnya bukan `embeddings` atau yang lisensinya bukan `apache-2.0` atau `mit`, dan kami menjalankannya sekali dengan model sungguhan (lihat Yang Kami Uji).

## Langkah 1: Buat Prediksi Terlebih Dahulu

Buka `support_questions.json`. File itu berisi 20 pertanyaan buatan, masing-masing dengan label acuan: `setup`, `notebook`, `concept`, `ethics` atau `other`. Misalnya, "Apa perbedaan antara overfitting dan underfitting?" berlabel `concept`.

Sebelum menjalankan apa pun, tuliskan tebakan Anda: dari 20 pertanyaan, berapa banyak yang tetangga terdekatnya memiliki label yang *sama* untuk kantong kata dan model embedding? Lalu jalankan lab dan bandingkan.

## Langkah 2: Jalankan

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Skrip melakukan lima hal, secara berurutan:

1. mencetak informasi model dan memeriksanya;
2. menyematkan 20 pertanyaan dan 16 kalimat dari `pairs.json` dalam satu permintaan, lalu mencetak bentuk dan waktunya;
3. membuat vektor kantong kata untuk teks yang sama (kosakata sebanyak 232 kata);
4. untuk setiap pertanyaan, menemukan pertanyaan *lainnya yang* paling mirip dengan setiap metode, lalu memeriksa label acuannya;
5. mencetak skor setiap metode, tabel pasangan, dan pertanyaan yang perlu ditinjau.

Opsi yang berguna: `--limit 10` hanya menggunakan 10 pertanyaan pertama (skor kemudian dihitung dari 10), dan `--results-json out.json` menyimpan skor dan waktu, tanpa vektor.

*Contoh eksekusi (cuplikan), laptop Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Dalam empat kali pengujian pada komputer yang sama, kedua skor selalu sama (7 dari 20 dan 15 dari 20); hanya waktunya yang berubah. Ini adalah **satu** eksperimen kecil: lihat Batasan yang Jujur.

## Langkah 3: Makna Sama atau Kata Sama?

`pairs.json` berisi 8 pasangan kalimat buatan. Empat memiliki makna yang sama tetapi sedikit kata yang sama (`same_meaning`), dan empat memiliki kata yang sama tetapi maknanya berbeda (`shared_words`). Skrip mencetak kemiripan kosinus setiap pasangan untuk kedua metode:

| Pasangan | Jenis | Kantong kata | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Untuk empat pasangan `same_meaning` dengan makna yang sama, embedding menghasilkan nilai lebih tinggi daripada kantong kata setiap kalinya. Untuk p05 dan p06, kantong kata menghasilkan nilai lebih tinggi, meskipun maknanya berbeda. Perhatikan p07 dan p08 dengan saksama: embedding memberi p07 skor 0.964, yang tinggi untuk pasangan yang kami beri label *tidak* memiliki makna yang sama. Hasil ini patut dibaca, bukan disembunyikan: buka `pairs.json` dan tentukan apakah pasangan, label kami, atau model yang keliru. Perhatikan juga bahwa nilai kosinus dari model yang berbeda menggunakan skala yang berbeda, jadi 0.6 dari satu model tidak berarti sama dengan 0.6 dari model lain.

## Langkah 4: Baca Satu Kesalahan Secara Manual

Dalam pengujian kami, metode embedding memiliki 5 kesalahan: q03↔q04, q06, q08, dan q10. Misalnya, q03 ("Apa perbedaan antara overfitting dan underfitting?", berlabel acuan `concept`) memiliki q04 ("Bagaimana set pelatihan yang kurang mewakili beberapa kelompok dapat menyebabkan hasil yang tidak adil?", berlabel acuan `ethics`) sebagai tetangga terdekatnya, dengan nilai kosinus 0.581, dan q04 menunjuk kembali ke q03. Keduanya adalah pertanyaan tentang cara model belajar dari data, sehingga pembaca bisa memperdebatkan labelnya.

Pilih satu kesalahan Anda sendiri dan ajukan tiga pertanyaan: apakah *modelnya* keliru, apakah *labelnya* dapat diperdebatkan, atau apakah *datanya* terlalu sedikit sehingga metode tidak dapat menemukan tetangga yang lebih baik? Tuliskan satu kalimat untuk masing-masing. Hanya yang pertama merupakan kesalahan model.

## Cara Membaca Output

* **Skor adalah hitungan dengan suatu penyebut.** "15 dari 20" berarti 15 dari 20 pertanyaan memiliki tetangga terdekat dengan label yang sama.
* **Setiap `ERR` baris** menampilkan pertanyaan, tetangga terdekatnya, dan nilai kosinus. Periksa label acuan tetangganya.
* **Skrip sengaja diakhiri dengan peringatan:** ini adalah satu pengujian pada kumpulan data kecil, dan tidak menunjukkan metode mana yang lebih baik.

## Latihan

1. **Ubah kosakatanya.** Di `embedding_tools.py`, temukan `tokenize` dan buat agar kata-kata `the`, `a`, `is`, `how` dan `i`dihapus. Jalankan pengujian offline, lalu jalankan lab. Apakah skor kantong kata berubah? Laporkan skornya beserta penyebutnya.
2. **Tulis pasangan baru.** Tambahkan pasangan kesembilan ke `pairs.json` yang menurut Anda akan membuat kantong kata keliru dan embedding benar. Jalankan lab. Apakah prediksi Anda benar?
3. **Ubah label.** Salin `support_questions.json` ke file baru, ubah satu label acuan yang menurut Anda dapat diperdebatkan, lalu jalankan dengan `--questions your-file.json`. Bagaimana perubahan skornya, dan apa yang diberitahukan hal itu tentang skor dari 20 item?
4. **Gunakan `--limit`.** Jalankan dengan `--limit 10`. Mengapa skor dari 10 tidak dapat dibandingkan dengan skor dari 20?
5. **Coba model lainnya.** Jika ruang disk 5773 MB tersedia, jalankan `--list` lalu alias 8b dengan `--consent-download`. Bandingkan *jenis* kesalahannya. Jangan pernah membandingkan vektor dari satu model dengan vektor dari model lain.

## Batasan yang Jujur

* **20 pertanyaan terlalu sedikit untuk dijadikan tolok ukur.** Satu jawaban benar lebih banyak atau lebih sedikit mengubah skor sebesar 5 poin persentase. Pertanyaan dan labelnya ditulis oleh penulis yang sama.
* **Satu kali pengujian tidak membuktikan metode mana yang lebih baik.** Hasilnya berlaku untuk model ini, data ini, dan komputer ini.
* **Kantong kata di sini adalah baseline sesederhana mungkin.** Baseline yang lebih baik (misalnya, yang memberi bobot pada kata-kata langka) mungkin bisa memberikan hasil lebih baik, dan kami tidak mengujinya.
* **Vektor dari model yang berbeda tidak dapat dibandingkan** satu sama lain, karena angka-angkanya memiliki makna yang berbeda.
* **Hanya data rekaan.** Jangan menempelkan pesan pelajar sungguhan atau informasi rahasia ke dalam model kecuali Anda berhak melakukannya. Prompt tetap berada di komputer Anda karena skrip tidak menggunakan panggilan jaringan untuk menyematkan teks. Mengunduh model memerlukan jaringan, dan SDK mungkin tetap menghubungi jaringan untuk komponennya sendiri. Kami tidak memeriksa lalu lintas jaringan.
* **Periksa lisensinya.** Lab hanya menerima model yang metadatanya menyatakan `apache-2.0` atau `mit`. Metadata adalah klaim dari penerbit.

## Biaya dan Keamanan

| Item | Yang dapat diharapkan |
|---|---|
| Biaya | tidak ada. Tanpa akun, kunci, atau layanan yang dihosting |
| Unduhan | sekali, sekitar 495 MB untuk `qwen3-embedding-0.6b` (sekitar 511 MB di disk dalam pengujian kami) |
| Memori | sekitar 1,6 GB pada penggunaan puncak dalam pengujian kami |
| Waktu CPU | 32 hingga 53 detik untuk menyematkan 36 kalimat dalam empat pengujian kami |
| Lokasi penyimpanan model | di folder cache yang namanya sesuai dengan lab: `.ai-for-beginners-x4` di folder pengguna Anda, jika Anda tidak memberikan `--cache-dir` |
| Cara menghapusnya | tutup program apa pun yang menggunakannya, lalu hapus folder tersebut. Di Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. Di macOS atau Linux: `rm -rf ~/.ai-for-beginners-x4`. Periksa jalurnya terlebih dahulu karena penghapusan tidak dapat dibatalkan |

## Pemecahan Masalah

| Yang Anda lihat | Penyebabnya | Yang harus dilakukan |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Atau pip menampilkan `Ignoring foundry-local-sdk: markers ...` | Versi Python Anda lebih baru daripada yang didukung SDK | Buat lingkungan virtual dengan Python 3.11 hingga 3.14, lalu instal ulang |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK tidak ada di lingkungan tempat skrip dijalankan | Instal persyaratan ke lingkungan tersebut |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias salah eja, atau katalog Anda tidak mencantumkannya | Jalankan `--list` lalu salin alias dari sana. Tidak ada yang diunduh |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Ini adalah langkah persetujuan, bukan kesalahan | Setujui dengan `--consent-download` |
| `cached: False` meskipun Anda sudah mengunduh model | SDK mencari di folder lain | Tambahkan `--cache-dir <folder with your downloaded models>` |
| Proses berjalan selama satu menit atau lebih | Penyematan di CPU berlangsung lambat, dan komputer yang sibuk akan lebih lambat | Tunggu, dan tutup program yang tidak diperlukan |
| Skor Anda berbeda dari contoh | Versi SDK, file model, atau perangkat keras yang berbeda | Bandingkan angkanya *dengan penyebutnya* serta jenis kesalahannya |

## Perbedaan Platform

Foundry Local mendukung Windows, macOS (Apple silicon) dan Linux, menurut dokumentasi Microsoft. **Kami menjalankan lab ini di laptop Windows 11 x64, dengan model di CPU.** Kami tidak menjalankannya di macOS atau Linux, dan tidak menggunakan varian GPU atau NPU. Lab ini sengaja meminta varian CPU agar setiap pelajar mendapatkan jenis proses yang sama.

Halaman Microsoft Learn "Generate text embeddings with Foundry Local" menunjukkan cara yang tampak lebih baru untuk membaca sebuah embedding (sebuah `embedding.dimensions` properti). Properti tersebut tidak tersedia di SDK 2.4.1 yang dipatok, jadi lab ini mendekode angka mentahnya sendiri, di `01_compare_embeddings.py`. Jika Anda beralih ke SDK yang lebih baru, jalankan kembali pengujian offline dan lab ini.

## Yang Kami Uji dan Tidak Kami Uji

| Yang diuji | Bagaimana | Status |
|---|---|---|
| Matematika, bag of words, tetangga terdekat, penilaian, pemformatan, adaptor SDK dengan SDK tiruan, alur persetujuan, dokumen | Pengujian offline, tanpa SDK dan tanpa model: `python -W error -m unittest discover -s tests`, di Windows 11 x64 | Dijalankan: 70 pengujian lulus pada Python 3.11.18, 3.12.16, 3.13.14, dan 3.14.10 |
| Model sesungguhnya | Skrip, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: empat kali pengujian, yang pertama disertai unduhan | Dijalankan |
| `--list`, alias yang tidak dikenal, dan cabang persetujuan (folder cache kosong, tidak ada yang diunduh) | Python 3.13.14 | Dijalankan |
| Model 8b | | **Tidak dijalankan** |
| macOS, Linux, GPU, dan NPU | | **Tidak dijalankan** |
| SDK 2.5.0 | | **Tidak dijalankan** |
| Perintah bash dalam README ini | | **Tidak dijalankan** |
| Pemeriksaan awal kursus pada model ini | Pemeriksaan katalog berhasil; pemeriksaan langsung tidak berlaku untuk model embedding (lihat catatan di atas) | Dijalankan sebagian |

## Jalankan Pengujian Offline

```powershell
python -W error -m unittest discover -s tests
```

Pengujian ini tidak memerlukan SDK atau model, dan selesai dalam waktu kurang dari satu detik.

## Langkah Selanjutnya

Jika Anda ingin mencoba model yang dihosting, lihat [Microsoft Foundry extra](../X3-Foundry/README.md). Cara tersebut memerlukan langganan Azure dan mungkin berbayar, serta tidak menjadi prasyarat lab ini. Untuk menjalankan model obrolan kecil secara lokal, lihat [Foundry Local extra](../X2-FoundryLocal/README.md).

## File di Folder Ini

| File | Keterangan |
|---|---|
| `README.md` | Lab ini |
| `01_compare_embeddings.py` | Skrip baris perintah dan adaptor Foundry Local |
| `embedding_tools.py` | Kode pembantu: cosine, bag of words, tetangga terdekat, penilaian, pemformatan |
| `support_questions.json` | 20 pertanyaan rekaan beserta label acuannya (file yang sama seperti di X2) |
| `pairs.json` | 8 pasang kalimat rekaan |
| `requirements.txt` | SDK yang dipatok |
| `tests/test_tools.py` | Pengujian offline untuk kode pembantu dan data |
| `tests/test_lab.py` | Pengujian offline skrip dengan SDK tiruan |
| `tests/test_docs.py` | Pengujian offline untuk menjaga agar README dan kode ini tetap selaras |

## Referensi

* [Generate text embeddings with Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [What is Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lesson 14: Embeddings](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->