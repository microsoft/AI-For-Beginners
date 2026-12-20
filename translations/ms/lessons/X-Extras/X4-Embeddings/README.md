# Bandingkan Embedding dengan Model Setempat

Selamat datang! Bahan tambahan pilihan ini melengkapi [Pelajaran 14, Embedding](../../5-NLP/14-Embeddings/README.md). Bahan ini membolehkan anda mencuba **model embedding** (model yang menukar ayat menjadi senarai nombor) pada komputer anda sendiri, menggunakan Foundry Local. Laluan yang diperlukan tidak memerlukan akaun, kunci atau bayaran, dan model hanya dimuat turun selepas anda bersetuju.

Anda akan membandingkan dua cara untuk mengukur persamaan antara dua ayat. Yang pertama ialah **beg perkataan** biasa yang hanya mengira perkataan yang sama. Yang kedua ialah model embedding sebenar. Kedua-duanya dinilai menggunakan 20 soalan rekaan yang sama tentang sokongan kursus, supaya anda dapat melihat sendiri kelemahan setiap kaedah.

Tiada pelajaran lain yang bergantung pada pelajaran ini, jadi anda boleh melangkaunya sekarang dan kembali pada bila-bila masa.

## Perkara yang Akan Dipelajari

* Cara menukar teks kepada vektor menggunakan model embedding setempat, dan rupa vektor yang terdiri daripada 1024 nombor
* Cara mengukur persamaan antara dua teks menggunakan **persamaan kosinus**
* Cara membina garis dasar beg perkataan dengan beberapa baris Python, supaya ada sesuatu untuk dibandingkan dengan model embedding
* Cara menilai kaedah menggunakan **jiran terdekat, tinggalkan satu**, dan sebab skor memerlukan *penyebut* ("15 daripada 20", bukan peratusan semata-mata)
* Cara membaca satu jawapan yang salah secara manual dan menentukan siapa yang membuat kesilapan: kaedah, label atau data

## Beberapa Istilah

| Perkataan | Maksudnya di sini |
|---|---|
| embedding | senarai nombor yang mewakili makna teks, yang dihasilkan oleh model |
| vektor | sebarang senarai nombor; di sini, 1024 nombor untuk embedding dan 232 kiraan perkataan untuk beg perkataan |
| persamaan kosinus | nombor dari -1 hingga 1 yang menunjukkan sejauh mana dua vektor menghala ke arah yang sama; nilai lebih tinggi bermakna lebih serupa |
| beg perkataan | mengira kekerapan setiap perkataan muncul dan mengabaikan susunannya |
| jiran terdekat | item lain yang *paling* serupa |
| tinggalkan satu | setiap soalan dibandingkan dengan 19 soalan yang lain, bukan dengan dirinya sendiri |
| label rujukan | jawapan yang kami putuskan betul sebelum sebarang kaedah melihat soalan itu |
| penyebut | jumlah keseluruhan yang menjadi asas skor: dalam "15 daripada 20", penyebutnya ialah 20 |
| alias | nama ringkas model dalam katalog Foundry Local |

## Sebelum Bermula

| Keperluan | Butiran |
|---|---|
| Python | 3.11 hingga 3.14, julat yang ditetapkan oleh SDK yang dipinkan |
| Ruang cakera | kira-kira 300 MB untuk pakej Python, ditambah 495 MB untuk memuat turun model (model menggunakan 511 MB ruang cakera dalam ujian kami) |
| Memori | skrip menggunakan kira-kira 1.6 GB pada penggunaan puncaknya dalam ujian kami (1556 MB) |
| Masa | peruntukkan beberapa minit. Dalam ujian kami, embedding 36 ayat pada CPU mengambil masa 32 hingga 53 saat, dan keseluruhan skrip mengambil masa 37 hingga 58 saat apabila model sudah dimuat turun |
| Akaun, kunci atau bayaran | tiada |
| Diuji pada | Komputer riba Windows 11 x64, dengan model dijalankan pada CPU (lihat Perbezaan Platform) |

Jika anda belum menyediakan Python untuk kursus ini, mulakan dengan [Cara menjalankan kod](../../0-course-setup/how-to-run.md).

## Pasang

Buka terminal dalam folder ini (`lessons/X-Extras/X4-Embeddings`) dan cipta **persekitaran maya**, folder pakej peribadi.

Pada Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

Pada macOS atau Linux (kami hanya menguji arahan Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` mengandungi satu baris: `foundry-local-sdk==2.4.1; python_version < "3.15"`. SDK `==` memastikan satu versi tertentu digunakan dengan sengaja: versi inilah yang kami uji, dan [pelajaran X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) menerangkan sebab versi yang lebih baharu tidak semestinya lebih baik. Kami tidak menguji makmal ini dengan SDK 2.5.0. Penanda `python_version < "3.15"` menghentikan pip pada versi Python yang tidak disokong oleh SDK, kemudian skrip berhenti dengan mesej yang jelas. Pakej itu ialah `foundry-local-sdk`; pakej yang dipanggil `foundry-local` ialah perkara yang berbeza.

## Semak Sebelum Memuat Turun

Model ialah fail besar, jadi makmal ini tidak akan memuat turunnya tanpa pengetahuan anda. Mula-mula, lihat pilihan dalam katalog anda (ini tidak memuat turun apa-apa):

```powershell
python 01_compare_embeddings.py --list
```

*Contoh ujian pada 2026-12-12, komputer riba Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Gunakan model yang lebih kecil. Model 8b lebih daripada sepuluh kali lebih besar dan kami tidak menjalankannya. Tiada alias lalai dengan sengaja: anda memilih modelnya.

Kemudian jalankan skrip menggunakan alias itu. Jika model tiada dan anda belum bersetuju, skrip akan memaparkan butiran, menyatakan bahawa tiada apa-apa dimuat turun dan berhenti dengan kod keluar 2:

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

Untuk bersetuju, tambah bendera itu. Muat turun berlaku sekali sahaja:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Catatan tentang semakan model kursus

Kursus ini mempunyai [semakan awal model](../../../etc/model-preflight/README.md) yang menyemak model sebelum sesuatu pelajaran menggunakannya. Untuk `qwen3-embedding-0.6b` semakan itu menerima butiran katalog (varian CPU, 495 MB, `apache-2.0`, sumber awam), tetapi semakan langsungnya hanya tahu menguji model sembang atau model yang memanggil alat. Semakan itu tidak dapat menguji model embedding dan tidak pernah memuat turun model. Jadi, semakan langsung untuk makmal ini ialah makmal itu sendiri: skrip ini menolak model yang tugasnya bukan `embeddings` atau lesennya bukan `apache-2.0` atau `mit`, dan kami menjalankannya sekali dengan model sebenar (lihat Perkara yang Kami Uji).

## Langkah 1: Buat Ramalan Dahulu

Buka `support_questions.json`. Fail ini mengandungi 20 soalan rekaan, setiap satunya dengan label rujukan: `setup`, `notebook`, `concept`, `ethics` atau `other`. Contohnya, "Apakah perbezaan antara overfitting dengan underfitting?" ialah `concept`.

Sebelum menjalankan apa-apa, tuliskan tekaan anda: daripada 20 soalan, berapa banyak yang akan mempunyai jiran terdekat dengan label yang *sama* untuk beg perkataan dan model embedding? Kemudian jalankan makmal dan bandingkan hasilnya.

## Langkah 2: Jalankannya

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Skrip melakukan lima perkara mengikut urutan ini:

1. memaparkan butiran model dan menyemaknya;
2. membuat embedding untuk 20 soalan dan 16 ayat daripada `pairs.json` dalam satu permintaan, kemudian memaparkan bentuk dan masanya;
3. membina vektor beg perkataan untuk teks yang sama (perbendaharaan kata yang mengandungi 232 perkataan);
4. bagi setiap soalan, mencari soalan lain yang paling *serupa* menggunakan setiap kaedah dan menyemak label rujukannya;
5. memaparkan skor setiap kaedah, jadual pasangan dan soalan yang perlu disemak.

Pilihan yang berguna: `--limit 10` hanya menggunakan 10 soalan pertama (skor dikira daripada 10), dan `--results-json out.json` menyimpan skor dan masa, tanpa vektor.

*Contoh ujian (petikan), komputer riba Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Dalam empat ujian pada komputer yang sama, kedua-dua skor adalah sama (7 daripada 20 dan 15 daripada 20); hanya masanya berubah. Ini ialah **satu** eksperimen kecil: lihat Batasan yang Jujur.

## Langkah 3: Makna Sama atau Perkataan Sama?

`pairs.json` mengandungi 8 pasangan ayat rekaan. Empat pasangan berkongsi makna tetapi hanya sedikit perkataan (`same_meaning`), manakala empat lagi berkongsi perkataan tetapi bukan makna (`shared_words`). Skrip memaparkan persamaan kosinus setiap pasangan bagi kedua-dua kaedah:

| Pasangan | Jenis | Beg perkataan | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Bagi empat pasangan `same_meaning` yang berkongsi makna, embedding memberikan nilai lebih tinggi daripada beg perkataan setiap kali. Bagi p05 dan p06, beg perkataan memberikan nilai lebih tinggi, walaupun maknanya berbeza. Teliti p07 dan p08: embedding memberikan skor 0.964 kepada p07, iaitu nilai yang tinggi bagi pasangan yang kami labelkan sebagai *tidak* berkongsi makna. Hasil ini wajar diteliti, bukan disembunyikan: buka `pairs.json` dan tentukan sama ada pasangan, label kami atau model yang bersalah. Selain itu, nilai kosinus daripada model yang berlainan menggunakan skala yang berbeza, jadi 0.6 daripada satu model tidak bermaksud sama dengan 0.6 daripada model lain.

## Langkah 4: Teliti Satu Kesilapan Secara Manual

Dalam ujian kami, kaedah embedding mempunyai 5 kesilapan: q03↔q04, q06, q08 dan q10. Contohnya, q03 ("Apakah perbezaan antara overfitting dengan underfitting?", label rujukan `concept`) mempunyai q04 ("Bagaimanakah set latihan yang kurang mewakili sesetengah kumpulan boleh membawa kepada hasil yang tidak adil?", label rujukan `ethics`) sebagai jiran terdekatnya, dengan kosinus 0.581, dan q04 pula menunjuk kembali kepada q03. Kedua-duanya ialah soalan tentang cara model belajar daripada data, jadi pembaca mungkin mempertikaikan labelnya.

Pilih satu kesilapan anda sendiri dan tanya tiga soalan: adakah *model* itu salah, adakah *label* itu boleh dipertikaikan, atau adakah *data* terlalu sedikit untuk kaedah mencari jiran yang lebih baik? Tulis satu ayat bagi setiap soalan. Hanya yang pertama ialah kesilapan model.

## Cara Membaca Output

* **Skor ialah kiraan daripada penyebut.** "15 daripada 20" bermaksud 15 daripada 20 soalan mempunyai jiran terdekat dengan label yang sama.
* **Setiap `ERR` baris** menunjukkan soalan, jiran terdekatnya dan nilai kosinus. Semak label rujukan jiran itu.
* **Skrip sengaja berakhir dengan amaran:** ini ialah satu ujian pada set yang kecil, dan tidak menunjukkan kaedah mana yang lebih baik.

## Latihan

1. **Ubah perbendaharaan kata.** Dalam `embedding_tools.py`, cari `tokenize` dan jadikannya supaya membuang perkataan `the`, `a`, `is`, `how` dan `i`. Jalankan ujian luar talian, kemudian makmal. Adakah skor beg perkataan berubah? Laporkan skor bersama penyebutnya.
2. **Tulis pasangan baharu.** Tambah pasangan kesembilan kepada `pairs.json` yang anda jangka akan menyebabkan beg perkataan tersilap tetapi embedding betul. Jalankan makmal. Adakah ramalan anda betul?
3. **Ubah label.** Salin `support_questions.json` ke fail baharu, ubah satu label rujukan yang anda rasa boleh dipertikaikan, kemudian jalankan dengan `--questions your-file.json`. Bagaimanakah skor berubah, dan apakah yang diberitahu oleh perubahan itu tentang skor daripada 20 item?
4. **Gunakan `--limit`.** Jalankan dengan `--limit 10`. Mengapakah skor daripada 10 tidak boleh dibandingkan dengan skor daripada 20?
5. **Cuba model yang satu lagi.** Jika anda mempunyai ruang cakera sebanyak 5773 MB, jalankan `--list` kemudian alias 8b dengan `--consent-download`. Bandingkan *jenis* kesilapannya. Jangan sekali-kali membandingkan vektor daripada satu model dengan vektor daripada model lain.

## Batasan yang Jujur

* **20 soalan terlalu sedikit untuk penanda aras.** Satu jawapan betul lebih atau kurang mengubah skor sebanyak 5 mata peratusan. Soalan dan label ditulis oleh pengarang yang sama.
* **Satu ujian tidak membuktikan kaedah mana yang lebih baik.** Hasilnya khusus untuk model, data dan komputer ini.
* **Beg perkataan di sini ialah garis dasar paling ringkas.** Garis dasar yang lebih baik (contohnya, yang memberikan wajaran kepada perkataan yang jarang muncul) mungkin memberikan hasil lebih baik, tetapi kami tidak mengujinya.
* **Vektor daripada model yang berlainan tidak boleh dibandingkan** antara satu sama lain kerana nombor-nombor itu membawa maksud yang berbeza.
* **Data rekaan sahaja.** Jangan tampal mesej pelajar sebenar atau apa-apa yang sulit ke dalam model melainkan anda berhak berbuat demikian. Gesaan kekal pada komputer anda kerana skrip ini tidak menggunakan panggilan rangkaian untuk membenamkan teks. Memuat turun model menggunakan rangkaian, dan SDK mungkin masih menghubungi rangkaian untuk komponennya sendiri. Kami tidak memeriksa trafik rangkaian.
* **Semak lesen.** Makmal ini hanya menerima model yang metadatanya menyatakan `apache-2.0` atau `mit`. Metadata ialah dakwaan penerbit.

## Kos dan Keselamatan

| Perkara | Perkara yang dijangka |
|---|---|
| Kos | tiada. Tiada akaun, tiada kunci, tiada perkhidmatan hos |
| Muat turun | sekali, kira-kira 495 MB untuk `qwen3-embedding-0.6b` (kira-kira 511 MB pada cakera dalam ujian kami) |
| Memori | kira-kira 1.6 GB pada penggunaan puncak dalam ujian kami |
| Masa CPU | 32 hingga 53 saat untuk membenamkan 36 ayat dalam empat ujian kami |
| Lokasi model disimpan | dalam folder cache yang dinamakan sempena makmal: `.ai-for-beginners-x4` dalam folder pengguna anda, jika anda tidak memberikan `--cache-dir` |
| Cara memadamkannya | tutup sebarang program yang menggunakannya, kemudian padam folder itu. Pada Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. Pada macOS atau Linux: `rm -rf ~/.ai-for-beginners-x4`. Semak laluan dahulu kerana pemadaman ini tidak boleh dibuat asal |

## Penyelesaian Masalah

| Perkara yang anda lihat | Sebabnya | Tindakan yang perlu diambil |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Atau pip memaparkan `Ignoring foundry-local-sdk: markers ...` | Versi Python anda lebih baharu daripada versi yang disokong SDK | Cipta persekitaran maya dengan Python 3.11 hingga 3.14 dan pasang semula |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK tiada dalam persekitaran yang menjalankan skrip | Pasang keperluan ke dalam persekitaran itu |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias tersalah eja, atau katalog anda tidak menyenaraikannya | Jalankan `--list` dan salin alias daripadanya. Tiada apa-apa yang dimuat turun |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Ini langkah persetujuan, bukannya ralat | Bersetuju dengan `--consent-download` |
| `cached: False` walaupun anda sudah memuat turun model itu | SDK mencari dalam folder yang berbeza | Tambah `--cache-dir <folder with your downloaded models>` |
| Proses mengambil masa seminit atau lebih | Pembenaman pada CPU berjalan perlahan, dan komputer yang sibuk lebih perlahan lagi | Tunggu dan tutup program yang tidak diperlukan |
| Skor anda berbeza daripada contoh | Versi SDK, fail model atau perkakasan yang berbeza | Bandingkan nombor *dengan penyebutnya* serta jenis kesilapan |

## Perbezaan Platform

Foundry Local menyokong Windows, macOS (cip Apple) dan Linux, menurut dokumentasi Microsoft. **Kami menjalankan makmal ini pada komputer riba Windows 11 x64, dengan model pada CPU.** Kami tidak menjalankannya pada macOS atau Linux, dan tidak menggunakan varian GPU atau NPU. Makmal ini sengaja meminta varian CPU supaya setiap pelajar mendapat jenis pelaksanaan yang sama.

Halaman Microsoft Learn "Generate text embeddings with Foundry Local" menunjukkan cara yang kelihatan lebih baharu untuk membaca pembenaman (satu `embedding.dimensions` sifat). Sifat itu tidak wujud dalam SDK 2.4.1 yang dipinkan, jadi makmal ini menyahkod nombor mentah itu sendiri, dalam `01_compare_embeddings.py`. Jika anda beralih kepada SDK yang lebih baharu, jalankan ujian luar talian dan makmal ini sekali lagi.

## Perkara yang Kami Uji dan Tidak Uji

| Perkara | Cara | Status |
|---|---|---|
| Matematik, beg perkataan, jiran terdekat, pemarkahan, pemformatan, penyesuai SDK dengan SDK palsu, aliran persetujuan, dokumen | Ujian luar talian, tanpa SDK dan tanpa model: `python -W error -m unittest discover -s tests`, pada Windows 11 x64 | Dilaksanakan: 70 ujian lulus pada Python 3.11.18, 3.12.16, 3.13.14 dan 3.14.10 |
| Model sebenar | Skrip, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: empat pelaksanaan, yang pertama termasuk muat turun | Dilaksanakan |
| `--list`, alias yang tidak diketahui dan cabang persetujuan (folder cache kosong, tiada apa-apa yang dimuat turun) | Python 3.13.14 | Dilaksanakan |
| Model 8b | | **Tidak dijalankan** |
| macOS, Linux, GPU dan NPU | | **Tidak dijalankan** |
| SDK 2.5.0 | | **Tidak dijalankan** |
| Arahan bash dalam README ini | | **Tidak dijalankan** |
| Pemeriksaan prapelaksanaan kursus pada model ini | Semakan katalog lulus; pemeriksaan langsung tidak terpakai pada model pembenaman (lihat nota di atas) | Dijalankan sebahagiannya |

## Jalankan Ujian Luar Talian

```powershell
python -W error -m unittest discover -s tests
```

Ujian ini tidak memerlukan SDK atau model dan mengambil masa kurang daripada satu saat.

## Langkah Seterusnya

Jika anda mahu mencuba model hos, lihat [sumber tambahan Microsoft Foundry](../X3-Foundry/README.md). Laluan itu memerlukan langganan Azure dan mungkin dikenakan bayaran, dan makmal ini tidak bergantung padanya. Untuk menjalankan model sembang kecil secara setempat, lihat [sumber tambahan Foundry Local](../X2-FoundryLocal/README.md).

## Fail dalam Folder Ini

| Fail | Kegunaannya |
|---|---|
| `README.md` | Makmal ini |
| `01_compare_embeddings.py` | Skrip baris perintah dan penyesuai Foundry Local |
| `embedding_tools.py` | Kod pembantu: kosinus, beg perkataan, jiran terdekat, pemarkahan, pemformatan |
| `support_questions.json` | 20 soalan rekaan berserta label rujukannya (fail yang sama seperti dalam X2) |
| `pairs.json` | 8 pasangan ayat rekaan |
| `requirements.txt` | SDK yang dipinkan |
| `tests/test_tools.py` | Ujian luar talian untuk kod pembantu dan data |
| `tests/test_lab.py` | Ujian luar talian untuk skrip, menggunakan SDK palsu |
| `tests/test_docs.py` | Ujian luar talian yang memastikan README ini dan kod sepadan |

## Rujukan

* [Generate text embeddings with Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [What is Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Rujukan SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Pelajaran 14: Pembenaman](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->