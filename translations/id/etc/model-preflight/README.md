# Pemeriksaan awal model

Dua pemeriksaan kecil yang membantu kontributor menunjukkan, dengan bukti bertanggal, bahwa
model boleh digunakan dalam pelajaran. Jalankan salah satunya sebelum contoh yang bergantung pada model
digabungkan atau diterbitkan, dan simpan hasilnya bersama pull request.

| Alat | Pertanyaan yang dijawab | File |
|---|---|---|
| Pemeriksaan awal siklus hidup | Apakah model cloud ini, pada versi, wilayah, dan jenis penerapan yang persis sama, masih tersedia enam bulan kalender setelah tanggal peninjauan? | `lifecycle_preflight.py` |
| Pemeriksaan awal Foundry Local | Bolehkah alias Foundry Local ini digunakan dalam pelajaran pada mesin dengan SDK yang dipatok versinya? | `foundry_local_preflight.py` |

Kedua alat hanya menggunakan pustaka standar Python. Masing-masing berupa sekumpulan
fungsi biasa yang menerima tanggal referensi dan data, lalu memberikan keputusan beserta
alasannya, ditambah antarmuka baris perintah sederhana. Pemeriksaan awal siklus hidup membaca dua file JSON
yang Anda berikan dan tidak melakukan panggilan jaringan. Pemeriksaan awal Foundry Local membaca
file katalog tersimpan; hanya `--live` probe opsional yang menggunakan SDK terpasang.
Kedua alat tidak mengunduh model atau memulai layanan Foundry Local.

| Kode keluar | Keputusan | Makna |
|---|---|---|
| 0 | DITERIMA | Semua item lolos setiap aturan. |
| 1 | DITOLAK | Setidaknya satu aturan menolak item. |
| 2 | TIDAK DIJALANKAN | Tidak ada yang terbukti: tidak ada data, alat, atau proses masuk. Ini bukan kegagalan dan bukan persetujuan. Baris perintah yang tidak dapat diuraikan juga keluar dengan kode 2. |

Setiap alat mencetak hasil JSON ke stdout dan ringkasan singkat ke stderr. Di
PowerShell, baca kode keluar dari `$LASTEXITCODE`. `--output PATH` juga menulis
JSON ke file UTF-8.

Hasil yang diterima adalah catatan bertanggal, bukan jaminan. Penyedia dapat mengubah
jadwal, termasuk melakukan penghentian darurat. Jalankan kembali pemeriksaan awal
sebelum penggabungan dan sebelum penerbitan, lalu setiap bulan, serta segera
setelah pemberitahuan siklus hidup. Sengaja tidak ada daftar model yang "aman":
buktinya adalah keputusan. Pemeriksaan awal tidak memeriksa izin, kuota,
koneksi, atau dukungan alat pada penerapan cloud.

## Jalankan pengujian

Dari root repositori:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Pengujian tidak memerlukan jaringan, langganan Azure, ataupun Foundry Local. Pengujian menggunakan
file di `fixtures/` dan objek tiruan, serta akan gagal jika pemeriksaan awal membuka koneksi
jaringan. Pengujian lulus pada Python 3.10, 3.11, 3.12, 3.13, 3.14, dan 3.15.2
(dijalankan hanya di Windows, pada 2026-12-12). Beberapa pengujian membuat `scratch-*`
folder sementara di samping file pengujian dan menghapusnya; hapus folder yang tersisa setelah
proses yang terhenti.

## Pemeriksaan awal siklus hidup

### Keputusan yang dibuat

Untuk setiap contoh yang disertakan, pemeriksaan awal mengambil tuple model, versi persis,
lokasi, jenis penerapan, dan kebijakan peningkatan, lalu memeriksanya terhadap catatan
siklus hidup. Dependensi tersembunyi (seperti penilai, model alat, definisi agen, atau
perute) mengikuti aturan yang sama, dan dependensi yang gagal akan menolak contoh tersebut. Nama
penerapan atau variabel lingkungan bukan identitas model: catat
hasil resolusinya.

Batas waktunya adalah tanggal referensi ditambah enam bulan kalender, dibatasi hingga akhir
bulan: 2026-12-11 menghasilkan 2027-06-11 dan 2026-08-31 menghasilkan 2027-02-28. Sebuah
contoh diterima hanya jika tanggal penghentian dukungan dan tanggal pensiun sama-sama
setelah batas waktu. Tonggak pada batas waktu akan ditolak. Setelah
pensiun, permintaan ke model mengembalikan `410 Gone`.

Alat menerapkan kebijakan gagal-tertutup. Penolakan memiliki salah satu dari dua jenis:

| Jenis | Kapan | Yang dapat dilakukan kontributor |
|---|---|---|
| dikecualikan | Bukti menunjukkan bahwa model tidak sesuai: tahap pratinjau, lama, akan dihentikan dukungannya, sudah dihentikan dukungannya, atau sudah dipensiunkan; tonggak dalam rentang waktu; atau kebijakan peningkatan maupun penerapan yang dapat beralih ke versi lain. | Pilih model lain. |
| belum terverifikasi | Bukti tidak ada, kedaluwarsa, bertentangan, atau merujuk ke wilayah, jenis penerapan, atau versi lain; atau tanggal hanya merupakan batas bawah yang tidak berada setelah batas waktu. | Perbaiki buktinya, atau tawarkan hanya latihan lokal. |

### Batas bawah dan tahap

Catatan dapat menandai tanggal sebagai batas bawah, yang berarti "tidak lebih awal dari". Batas bawah
yang lebih akhir daripada batas waktu lolos; batas bawah pada atau sebelum batas waktu belum terverifikasi karena
tanggal sebenarnya belum diketahui lebih akhir. Batas bawah hanya diizinkan jika
catatan menyatakan `cloud` bernilai `public` dan `fine_tuned` bernilai `false`. Apakah
penerbit mematuhi siklus hidup yang luar biasa merupakan keputusan peninjau, bukan keputusan
alat.

Jangan menyimpulkan batas bawah hanya dari perhitungan kebijakan. Tanggal pensiun yang dipublikasikan untuk
versi `gpt-5.2` adalah `2025-12-11` 2027-06-08, tiga hari sebelum
tanggal versi ditambah 18 bulan (2027-06-11), jadi tanggal yang dihitung dari
kebijakan bisa lebih akhir daripada tanggal sebenarnya. Catat batas bawah hanya jika
ada dokumen yang menjaminnya, dan sebutkan dokumen tersebut dalam bukti.

Hanya `GenerallyAvailable` (atau `GA`) yang lolos. Models API juga dapat melaporkan
`Stable`, yang dianggap belum terverifikasi oleh pemeriksaan awal: konfirmasikan tahapnya pada
jadwal pensiun dan catat `GenerallyAvailable` bersama bukti.

### Masukan

Dua file JSON. Fixture di `fixtures/lifecycle/` menunjukkan setiap bidang.

Inventaris adalah objek dengan daftar `samples` list (daftar biasa juga dapat digunakan), satu
entri untuk setiap contoh yang disertakan:

| Bidang | Makna |
|---|---|
| `sample_path` | Notebook, skrip, atau file pelajaran yang menggunakan model tersebut. |
| `publisher` | Opsional. Penerbit model. |
| `model` | Nama model sebagaimana diterbitkan oleh penyedia. |
| `version` | Versi yang ditinjau secara persis. `latest`, `default`, `auto` dan nilai kosong akan ditolak. |
| `location` | Wilayah Azure tempat penerapan. |
| `deployment_type` | SKU penerapan, misalnya `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` juga diterima). Kebijakan yang dapat memindahkan penerapan ke versi lain akan ditolak. |
| `resolved_version` | Opsional. Versi yang saat ini dilayani oleh penerapan. Nilai yang berbeda dari `version` akan ditolak karena alias telah berpindah. |
| `dependencies` | Opsional. Dependensi tersembunyi, masing-masing dengan `role` serta bidang tuple yang sama, misalnya model penilai. |

Data siklus hidup adalah objek dengan daftar `records` list (daftar biasa juga dapat digunakan)
dan `authenticated`:

| Bidang | Makna |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Tuple yang dijelaskan oleh catatan. Catatan untuk wilayah atau jenis penerapan lain bukanlah bukti untuk yang ini. |
| `cloud`, `fine_tuned` | Keduanya diperlukan agar batas bawah diizinkan: `public` dan `false`. |
| `stage` | `GenerallyAvailable` atau `GA` lolos. `Preview` dan `Legacy` dikecualikan, demikian pula `Deprecating`, `Deprecated` dan `Retired`. |
| `deprecation_date`, `retirement_date` | Tanggal seperti `2027-06-08` atau tanggal dan waktu. Nilai yang tidak ada atau tidak valid belum terverifikasi. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` jika tanggal hanya merupakan batas bawah. |
| `deprecation_evidence`, `retirement_evidence` | Teks yang menjelaskan asal setiap tanggal. Wajib diisi. |
| `sources` | Setidaknya satu sumber: tautan dokumentasi atau perintah yang dijalankan. |
| `checked_utc` | Tanggal UTC saat data dibaca. Pemeriksaan yang berusia lebih dari satu bulan kalender dibandingkan tanggal referensi dianggap kedaluwarsa. |
| `authenticated` | Dinyatakan sendiri: pemeriksaan awal tidak dapat memverifikasinya. `false` berarti data diekspor tanpa masuk; ini bukan bukti dan proses berstatus TIDAK DIJALANKAN. |

### Jalankan

Berikan `--reference-date` agar hasilnya tetap sama setiap hari; hilangkan bagian ini
untuk menggunakan tanggal hari ini dalam UTC.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

Inventaris regresi memuat `gpt-5.2` versi `2025-12-11`, `gpt-4o-mini`
versi `2024-07-18` serta model Mistral yang penghentian dukungannya hanya tercantum dalam catatan kaki
jadwal. Ketiganya ditolak pada tanggal tersebut:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

Data yang diekspor tanpa masuk bukanlah bukti. Proses berstatus TIDAK
DIJALANKAN dan tidak melakukan panggilan jaringan:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Untuk meninjau contoh Anda sendiri, arahkan perintah yang sama ke file Anda:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Inventaris kosong, file yang hilang atau tidak dapat dibaca, serta file siklus hidup tanpa
catatan juga berstatus TIDAK DIJALANKAN karena tidak ada yang diperiksa.

### Baca hasilnya

Setiap contoh mendapat satu catatan peninjauan dalam daftar JSON `review_records` list. Tempelkan
catatan tersebut ke dalam pull request.

| Bidang catatan peninjauan | Kunci JSON |
|---|---|
| Jalur contoh | `sample_path` |
| Model dan versi | `model`, `version` dan `resolved_version` |
| Lokasi | `location` dan `deployment_type` |
| Tahap | `stage` |
| Bukti untuk kedua tonggak | `deprecation.evidence` dan `retirement.evidence`, masing-masing beserta `date` dan `basis` (`exact` atau `lower_bound`) |
| Sumber | `sources` |
| Tanggal pemeriksaan UTC | `checked_utc` |
| Peninjau | `reviewer` |
| Batas waktu | `cutoff` |
| Keputusan | `decision`, `rejection_kind` dan `reasons` |
| Peninjauan berikutnya | `next_review`: satu bulan setelah tanggal referensi, atau lebih awal jika suatu tonggak akan segera memasuki rentang waktu. Hanya contoh yang diterima yang memiliki nilai ini. |

Kunci tingkat teratas `network_calls` selalu bernilai `0`. Ini adalah konstanta, bukan
pengukuran: pengujian pengaman memeriksa bahwa kedua alat tidak mengimpor modul jaringan
dan bahwa proses tidak membuka soket.

### Kumpulkan data secara hanya-baca

Gunakan sumber hanya-baca dan sebutkan dalam `sources`:

- Jadwal pensiun model dan kebijakan pensiun di Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  dan
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Daftar model regional (Models - List, API 2024-10-01), yang melaporkan
  `lifecycleStatus` dan `deprecation.inference`, tanggal pensiun:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Kueri Azure CLI `az cognitiveservices model list --location <region>`
  membaca metadata model regional. Bentuk keluarannya belum diverifikasi untuk
  alat ini, jadi salin nilai ke dalam JSON secara manual dan sebutkan perintah tersebut sebagai
  sumber.

Menurut referensi izin Learn, untuk mencantumkan model diperlukan
`Microsoft.CognitiveServices/locations/models/read` dan untuk mencantumkan penerapan diperlukan
izin `Microsoft.CognitiveServices/accounts/deployments/read`. Peran bawaan
Reader memiliki `*/read` pada control plane, sehingga mencakup keduanya. Ini berasal
dari dokumentasi; perintah tersebut tidak dijalankan terhadap langganan.

Jangan pernah memasukkan kunci, token, ID penyewa atau langganan, maupun endpoint ke dalam file ini.
Pengujian memindai file di folder ini untuk mencari GUID, jalur sumber daya Azure, dan
nama host endpoint, token bearer, string yang menyerupai kunci, serta jalur profil pengguna,
tetapi tidak dapat memindai file Anda sendiri.

### Validasi penerapan bersama (instruktur)

Penerapan bersama adalah penerapan yang diakses kelas melalui koneksi proyek atau
gateway. Langkah-langkah ini hanya membaca metadata:

1. Baca nama model, versi, dan penerbit deployment (`properties.model`),
   SKU-nya (`sku.name`) dan opsi peningkatannya (`properties.versionUpgradeOption`).
   Referensi Daftar Deployment (API 2024-10-01) menjelaskannya:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Perintah Azure CLI untuk mencantumkan deployment belum diverifikasi di sini.
2. Tulis satu entri inventaris. `deployment_type` adalah nama SKU. Masukkan
   versi yang Anda tinjau di `version` dan versi yang saat ini disajikan oleh deployment
   di `resolved_version`; ketidakcocokan akan ditolak. Kebijakan peningkatan harus
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` dan
   `OnceCurrentVersionExpired` dapat memindahkan deployment ke versi lain, dan
   deployment tanpa versi eksplisit akan mendapat versi default yang dapat berubah.
3. Cantumkan dependensi tersembunyi (penilai, model alat, definisi agen,
   router) sebagai `dependencies`.
4. Jika koneksi proyek atau gateway berada di depan model, periksa
   kedua ujungnya dan versi backend yang sebenarnya. Koneksi yang berfungsi bukan berarti model telah
   disetujui.
5. Jalankan kembali preflight setelah perubahan versi, wilayah, atau SKU, setelah ada
   pemberitahuan dari penyedia, dan setiap bulan.

## Preflight Foundry Local

### Yang diperiksa

Pemeriksaan dijalankan dalam urutan ini. Python dan SDK berasal dari lingkungan,
pemeriksaan katalog dari dua file katalog tersimpan, dan probe dari eksekusi langsung:

1. Python adalah versi 3.11 hingga 3.14, rentang SDK yang dipatok.
2. Versi terpasang `foundry-local-sdk` persis sama dengan rilis yang dipatok.
3. Alias tercantum dalam katalog. Tidak ada model lain yang digunakan sebagai pengganti.
4. Alias dan varian CPU-nya berasal dari sumber `Public` dengan lisensi
   `apache-2.0` atau `MIT` dan varian CPU mencantumkan ukuran unduhan. Ukuran
   dilaporkan agar peserta pelatihan dapat melihatnya sebelum unduhan apa pun.
5. Pelajaran agen memerlukan flag pemanggilan alat di katalog bernilai true. Flag bernilai false
   dan flag yang tidak dilaporkan katalog sama-sama membuatnya tidak memenuhi syarat.
6. Probe berhasil. Model diterima berdasarkan perilakunya, bukan flag: model
   dapat melaporkan flag bernilai true tetapi tetap gagal dalam alur bolak-balik alat. Pelajaran chat
   memerlukan balasan singkat, sedangkan pelajaran agen memerlukan alur bolak-balik alat.

Tanpa `--live` tidak ada probe, jadi hasil terbaik adalah TIDAK DIJALANKAN
(`probe_not_run`, atau `sdk_not_installed` jika SDK tidak tersedia). Hanya probe yang
lulus yang berstatus DITERIMA. Penolakan selalu mengungguli alasan TIDAK DIJALANKAN, dan keduanya
dicantumkan.

Alias yang tidak ditemukan akan ditolak di sini. Dalam pelajaran, selesaikan alias dalam kode saat
runtime dan lewati dengan pesan yang jelas; jangan pernah menggantinya dengan model lain.

### Simpan katalog

Alat ini membaca katalog dari dua file yang disimpan dari CLI Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Eksekusi pertama CLI tersebut memulai layanan Foundry Local dan mungkin mengunduh
penyedia eksekusi. Preflight tidak pernah menjalankan CLI. Windows PowerShell 5.1
menulis UTF-16 saat Anda mengalihkan keluaran dengan `>`; alat ini hanya membaca UTF-8 dan melaporkan
`catalog_unreadable` alih-alih menebak.

### Jalankan

Pelajaran agen dengan alias yang flag katalognya bernilai false:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

Tanggal pemeriksaan adalah tanggal hari ini dalam UTC. Mesin ini tidak memiliki Foundry Local, jadi
penolakan dicantumkan bersama alasan TIDAK DIJALANKAN. Alias yang lolos
semua pemeriksaan katalog pada mesin tanpa Foundry Local berstatus TIDAK DIJALANKAN, yang
tidak pernah berarti kegagalan dan tidak pernah memicu unduhan:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python dan SDK

| Python | SDK Terpasang | Hasil |
|---|---|---|
| 3.11 hingga 3.14 | `foundry-local-sdk` 2.4.1 | Lanjutkan dengan pemeriksaan katalog. |
| 3.11 hingga 3.14 | Versi lainnya | DITOLAK, `sdk_outside_pin`. |
| 3.11 hingga 3.14 | Tidak ada | TIDAK DIJALANKAN, `sdk_not_installed`. |
| 3.15 atau lebih baru, atau di bawah 3.11 | Apa pun | DITOLAK, `python_version_unsupported`. |

Patok SDK dalam requirements pelajaran seperti ini:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Wheel 2.4.1 dan 2.5.0 mendeklarasikan `Requires-Python: <3.15,>=3.11`. Tanpa penanda
pip pada Python 3.15 diam-diam menggunakan lini lama 1.2.x (1.2.4 pernah
terlihat) alih-alih gagal. Dengan penanda itu, pip gagal dengan jelas. Jangan pernah menjalankan
`pip install foundry-local`: nama tersebut adalah placeholder pihak ketiga yang tidak terkait.
Instal dari sumber paket yang disetujui organisasi Anda. Preflight lebih
ketat daripada `==`pip: versi prarilis, pascarilis, atau lokal seperti
`2.4.1+cpu` akan `sdk_outside_pin`.

Uji asap yang direkam saat pin dipilih menunjukkan alur alat cuaca resmi
berfungsi dengan benar menggunakan `qwen2.5-0.5b` pada SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
dan 2.4.1, sedangkan SDK 2.5.0 menolaknya. Jalankan probe langsung sebelum Anda mengubah
pin.

### Probe langsung

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Dengan `--live` dan tanpa file katalog, daftar alias dan varian berasal dari
SDK terpasang. Jika kedua file katalog tersedia, file tersebut menyediakan katalog dan SDK
hanya digunakan untuk probe. `--cache-dir` mengarahkan SDK ke cache model.

- Varian harus sudah ada di cache lokal. Varian yang belum di-cache akan
  dilewati (dengan status TIDAK DIJALANKAN, `probe_skipped`) dan tidak pernah diunduh.
- Pelajaran chat dinyatakan lulus jika balasannya terdiri dari 1 hingga 40 kata.
- Pelajaran agen lulus setelah alur bolak-balik dengan alat hanya-baca,
  `lookup_course_topic`: model harus memanggil alat, menggunakan nama yang benar dan
  argumen yang valid, pencarian harus menemukan topik, dan jawaban akhir harus
  menggunakan hasilnya.
- Teks kesalahan probe dipotong menjadi 500 karakter. Teks tersebut dapat memuat jalur lokal, jadi
  bacalah sebelum membagikannya.
- Preflight tidak pernah memanggil fungsi SDK yang mengunduh model atau
  penyedia eksekusi, mendaftarkan model, atau memulai layanan web. Pengujian gagal jika
  salah satu nama tersebut muncul dalam kode.
- Jalur langsung belum dijalankan dengan SDK sungguhan. Lihat bagian akhir file ini.

### Siklus hidup model lokal

Tidak ditemukan kebijakan siklus hidup atau penghentian Foundry Local. Catat "tidak ada pemberitahuan
yang ditemukan" beserta tanggal dan sumber yang Anda periksa dalam pull request, lalu
periksa kembali sebelum publikasi dan setiap bulan. Preflight tidak dapat melakukannya untuk
Anda. Preflight hanya dapat mendeteksi bahwa alias sudah tidak ada dalam katalog (`alias_missing`).

Alias `phi-3` menambahkan peringatan `older_family`: utamakan keluarga yang lebih baru dalam
sampel baru. Ini adalah preferensi kemutakhiran, bukan pemberitahuan penghentian, dan peringatan
tidak pernah mengubah keputusan.

## Aturan dan pengujiannya

Setiap aturan, alasan TIDAK DIJALANKAN, dan peringatan memiliki pengujian bernama `test_` beserta
kodenya. Pengujian penjaga di `tests/test_guards.py` akan gagal jika tabel-tabel ini dan
kode tidak sesuai.

### Aturan siklus hidup

| Aturan | Jenis | Maknanya | Pengujian |
|---|---|---|---|
| `inventory_incomplete` | belum diverifikasi | Jalur sampel, model, lokasi, atau jenis deployment tidak dicantumkan. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | belum diverifikasi | Versi kosong, latest, default, atau auto, bukan versi persis yang telah ditinjau. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | dikecualikan | Versi yang digunakan deployment berbeda dari versi yang ditinjau. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | dikecualikan | Kebijakan peningkatan dapat memindahkan deployment ke versi lain. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | belum diverifikasi | Tidak ada kebijakan peningkatan yang tercatat. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | belum diverifikasi | Tidak ada catatan siklus hidup untuk model dan versi tersebut. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | belum diverifikasi | Catatan mencakup lokasi lain, sehingga tidak ada bukti untuk lokasi ini. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | belum diverifikasi | Catatan mencakup jenis deployment lain, sehingga tidak ada bukti untuk jenis ini. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | belum diverifikasi | Dua catatan untuk tuple yang sama tidak sepakat mengenai tahap atau tanggal. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | dikecualikan | Tahapnya adalah pratinjau. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | dikecualikan | Tahapnya adalah warisan. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | dikecualikan | Tahapnya sedang dihentikan, sudah tidak digunakan, atau sudah dihentikan. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | belum diverifikasi | Tahapnya bukan ketersediaan umum dan bukan tahap yang dikenali preflight (misalnya Stabil). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | belum diverifikasi | Tanggal penghentian tidak dicantumkan atau bukan tanggal yang valid. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | belum diverifikasi | Tanggal pensiun tidak dicantumkan atau bukan tanggal yang valid. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | dikecualikan | Penghentian terjadi pada atau sebelum tanggal batas (belum diverifikasi jika tanggal tersebut merupakan batas bawah). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | dikecualikan | Pensiun terjadi pada atau sebelum tanggal batas (belum diverifikasi jika tanggal tersebut merupakan batas bawah). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | belum diverifikasi | Batas bawah hanya valid untuk cloud publik dan model yang tidak disetel lebih lanjut. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | belum diverifikasi | Tonggak pencapaian tidak memiliki teks bukti yang menyebutkan asal tanggalnya. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | belum diverifikasi | Catatan tidak mencantumkan sumber. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | belum diverifikasi | Tanggal pemeriksaan UTC tidak dicantumkan, bukan tanggal yang valid, atau lebih baru daripada tanggal referensi. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | belum diverifikasi | Pemeriksaan berusia lebih dari satu bulan kalender dibandingkan tanggal referensi. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | dikecualikan, atau belum diverifikasi jika dependensi | Dependensi tersembunyi (penilai, model alat, definisi agen, router) gagal memenuhi aturan yang sama. | `LifecycleRuleTests.test_ineligible_dependency` |

### Siklus hidup: TIDAK DIJALANKAN

| Alasan | Jenis | Maknanya | Pengujian |
|---|---|---|---|
| `no_inventory` | tidak dijalankan | Inventaris tidak mencantumkan sampel yang disertakan, sehingga tidak ada yang diperiksa. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | tidak dijalankan | Tidak ada catatan siklus hidup, sehingga tidak ada yang dapat dibuktikan. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | tidak dijalankan | Data siklus hidup diekspor tanpa masuk, sehingga bukan merupakan bukti. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | tidak dijalankan | File data tidak ada, bukan JSON UTF-8, atau bentuknya salah. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Aturan Foundry Local

| Aturan | Jenis | Maknanya | Pengujian |
|---|---|---|---|
| `python_version_unsupported` | ditolak | Versi Python di luar 3.11 hingga 3.14, rentang SDK yang dipatok. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | ditolak | foundry-local-sdk yang terpasang tidak persis sama dengan rilis yang dipatok. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | ditolak | Alias tidak tercantum dalam katalog. Tidak ada model lain yang digunakan sebagai pengganti. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | ditolak | Catatan alias atau varian CPU-nya bukan berasal dari sumber Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | ditolak | Lisensi tidak ada atau bukan apache-2.0 atau MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | ditolak | Alias tidak memiliki varian CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | ditolak | Varian CPU tidak mencantumkan ukuran unduhan. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | ditolak | Pelajaran agen memerlukan pemanggilan alat, tetapi tanda katalog bernilai false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | ditolak | Pelajaran agen memerlukan pemanggilan alat, tetapi katalog tidak memiliki tanda. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | ditolak | Probe dijalankan dan model tidak lulus, apa pun nilai tandanya. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: TIDAK DIJALANKAN

| Alasan | Jenis | Maknanya | Pengujian |
|---|---|---|---|
| `sdk_not_installed` | tidak dijalankan | foundry-local-sdk tidak terpasang, jadi Foundry Local tidak tersedia di sini. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | tidak dijalankan | Data katalog tidak diberikan. Berikan kedua file katalog atau gunakan --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | tidak dijalankan | File katalog tidak ada, bukan JSON UTF-8, atau bentuknya salah. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | tidak dijalankan | Probe langsung tidak diminta. Gunakan --live dengan varian yang sudah di-cache. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | tidak dijalankan | Varian tidak ada di cache model lokal; pemeriksaan awal ini tidak pernah mengunduh. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | tidak dijalankan | Runtime langsung tidak dapat dibuka. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: peringatan

| Peringatan | Jenis | Maknanya | Pengujian |
|---|---|---|---|
| `older_family` | peringatan | Keluarga phi-3 sudah lebih lama; sampel baru sebaiknya memilih keluarga yang lebih baru. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | peringatan | Probe selesai, tetapi penutupan SDK gagal. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Kasus lain dan pengujiannya

| Kasus | Pengujian |
|---|---|
| Tuple yang memenuhi syarat dan didukung bukti, dengan kedua tonggak setelah batas waktu, diterima | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Tonggak yang tepat pada batas waktu ditolak | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Batas bawah satu hari setelah batas waktu diterima | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Sampel ditolak jika salah satu tonggak berada dalam rentang waktu | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Batas waktu disesuaikan ke akhir bulan | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` versi 2025-12-11 dihentikan pada 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` versi 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Penghentian yang hanya ditunjukkan oleh catatan kaki | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Setiap fixture penolakan memicu aturannya sendiri | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Sampel ditolak jika grader sudah tidak digunakan lagi | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Ekspor tanpa autentikasi TIDAK DIJALANKAN | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Setiap hasil siklus hidup melaporkan nol panggilan jaringan | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Pelajaran chat diterima hanya setelah probe lulus | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Pelajaran agen diterima hanya setelah pertukaran bolak-balik alat berhasil | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Mesin tanpa Foundry Local berstatus TIDAK DIJALANKAN dan tidak ada apa pun yang dibuka | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Proses langsung tidak menyentuh varian yang belum di-cache | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixture

Semua fixture adalah JSON offline dengan sebuah `description`. Tidak satu pun berisi tenant,
langganan, nama deployment, kunci, atau endpoint.

| Fixture | Konten |
|---|---|
| `lifecycle/records.json` | Catatan siklus hidup. File `gpt-5.2`, `gpt-4o-mini` dan `mistral-document-ai-2512` berisi nilai yang dibaca dari daftar model regional dan jadwal penghentian pada 2026-12-11 (yang `gpt-5.2` penghentiannya merupakan batas bawah). Setiap `example-*` catatan bersifat SINTETIS. |
| `lifecycle/records_unauthenticated.json` | Ekspor yang dicoba tanpa masuk. |
| `lifecycle/inventory_eligible.json` | Sampel SINTETIS yang diterima pada 2026-12-11. |
| `lifecycle/inventory_regression.json` | Tiga sampel regresi, semuanya ditolak pada 2026-12-11. |
| `lifecycle/inventory_rejections.json` | Sampel SINTETIS yang masing-masing memicu satu aturan. |
| `lifecycle/inventory_empty.json` | Tidak ada sampel: TIDAK DIJALANKAN. |
| `foundry_local/aliases.json` | Bentuk `foundry model list -o json`: sembilan catatan yang disalin dari ekspor asli dan tiga catatan SINTETIS `example-*` untuk aturan sumber, lisensi, dan ukuran. |
| `foundry_local/variants.json` | Bentuk `foundry model list --variants -o json`, dengan pembagian yang sama antara catatan asli dan SINTETIS. |
| `foundry_local/environments.json` | Kombinasi Python dan SDK yang disebutkan namanya, termasuk Python 3.15 serta SDK 2.5.0 dan 1.2.4. Ini adalah deskripsi, bukan interpreter sungguhan. |
| `foundry_local/probe_results.json` | Hasil probe yang digunakan sebagai pengganti pengujian. Dua kegagalan dicatat dari SDK 2.5.0; bentuk yang lulus dan tidak di-cache dibuat secara khusus. |

Path dalam inventaris adalah placeholder, bukan file di repositori ini.
Tanggal pada catatan asli dibaca pada 2026-12-11 dan akan kedaluwarsa: perbarui
dari sumber sebelum mengandalkannya untuk keputusan baru.

## Hal yang belum diverifikasi

- Probe langsung Foundry Local belum dijalankan menggunakan SDK sungguhan. Pengujian
  hanya mengujinya melalui SDK palsu (`tests/_fake_sdk.py`).
- Belum diverifikasi apakah inisialisasi SDK atau pencantuman katalognya membuat
  permintaan jaringan. Anggap `--live` mungkin menggunakan jaringan.
- Pemetaan katalog SDK ke `Public` sumber belum diverifikasi. Dalam satu
  proses yang dicatat, SDK menampilkan 52 alias sementara CLI menampilkan 53, tanpa
  `deepseek-r1-1.5b`. Katalog langsung melaporkan alias itu sebagai `alias_missing` dan ekspor
  CLI sebagai `no_cpu_variant`. Keduanya menolak.
- Bentuk keluaran dari `az cognitiveservices model list` dan perintah yang
  mencantumkan deployment belum diverifikasi.
- Kegagalan yang dicatat menggunakan SDK 2.5.0, bukan versi yang dipatok, 2.4.1. Probe
  `lookup_course_topic` belum dijalankan pada 2.4.1.
- Diasumsikan ada satu varian CPU per alias: varian pertama yang tercantum.
- Tanggal dan waktu tanpa offset dibaca sebagai UTC.
- Pengujian pengaman adalah pemicu, bukan bukti. Pengujian tersebut memeriksa impor dan nama, serta
  tidak dapat menunjukkan bahwa tidak ada jalur kode yang mengakses jaringan.
- Pengujian hanya dijalankan di Windows, pada Python 3.10 hingga 3.15.2. Kasus Python 3.15
  untuk pemeriksaan awal Foundry Local diperiksa dengan lingkungan yang dideskripsikan,
  bukan dengan SDK pada interpreter 3.15 sungguhan, karena SDK yang dipatok tidak
  mendukung 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->