# Prasemak model

Dua semakan ringkas yang membantu penyumbang menunjukkan, dengan bukti bertarikh, bahawa sesuatu
model boleh digunakan dalam pelajaran. Jalankan satu sebelum sampel yang bergantung pada model
digabungkan atau diterbitkan, dan simpan outputnya bersama permintaan tarik.

| Alat | Soalan yang dijawab | Fail |
|---|---|---|
| Prasemak kitar hayat | Adakah model awan ini, pada versi, rantau dan jenis penggunaan yang tepat ini, masih disediakan enam bulan kalendar selepas tarikh semakan? | `lifecycle_preflight.py` |
| Prasemak Foundry Local | Bolehkah alias Foundry Local ini digunakan dalam pelajaran pada mesin dengan SDK yang dipinkan? | `foundry_local_preflight.py` |

Kedua-dua alat hanya menggunakan pustaka standard Python. Setiap satunya terdiri daripada
fungsi biasa yang menerima tarikh rujukan dan data lalu memulangkan keputusan berserta
sebab, serta antara muka baris perintah yang ringkas. Prasemak kitar hayat membaca dua fail JSON
yang anda berikan dan tidak membuat panggilan rangkaian. Prasemak Foundry Local membaca
fail katalog yang disimpan; hanya `--live` probe pilihan menggunakan SDK yang dipasang.
Kedua-dua alat tidak memuat turun model atau memulakan perkhidmatan Foundry Local.

| Kod keluar | Keputusan | Maksud |
|---|---|---|
| 0 | DITERIMA | Setiap item lulus setiap peraturan. |
| 1 | DITOLAK | Sekurang-kurangnya satu peraturan menolak item. |
| 2 | TIDAK DILAKSANAKAN | Tiada apa-apa yang dibuktikan: tiada data, alat atau log masuk. Ini bukan kegagalan dan bukan kelulusan. Baris perintah yang tidak dapat dihuraikan juga keluar dengan kod 2. |

Setiap alat mencetak hasil JSON pada stdout dan ringkasan ringkas pada stderr. Dalam
PowerShell, baca kod keluar daripada `$LASTEXITCODE`. `--output PATH` juga menulis
JSON ke fail UTF-8.

Hasil yang diterima ialah rekod bertarikh, bukannya jaminan. Penyedia boleh mengubah
jadual, termasuk melakukan penamatan kecemasan. Jalankan semula prasemak
sebelum penggabungan dan sebelum penerbitan, kemudian setiap bulan, dan serta-merta
selepas notis kitar hayat. Tiada senarai model “selamat” dengan sengaja:
buktinya ialah keputusan itu. Prasemak tidak menyemak kebenaran, kuota,
sambungan atau sokongan alat bagi penggunaan awan.

## Jalankan ujian

Dari akar repositori:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Ujian tidak memerlukan rangkaian, langganan Azure atau Foundry Local. Ujian menggunakan
fail dalam `fixtures/` dan objek olok-olok, serta akan gagal jika prasemak membuka sambungan
rangkaian. Ujian lulus pada Python 3.10, 3.11, 3.12, 3.13, 3.14 dan 3.15.2
(dijalankan hanya pada Windows, pada 2026-12-12). Sesetengah ujian menulis folder sementara `scratch-*`
di sebelah fail ujian dan menghapuskannya; padamkan mana-mana yang tertinggal selepas
pelaksanaan terganggu.

## Prasemak kitar hayat

### Perkara yang diputuskan

Bagi setiap sampel yang dihantar, prasemak mengambil tupel model, versi tepat,
lokasi, jenis penggunaan dan dasar naik taraf, lalu menyemaknya berdasarkan rekod kitar hayat.
Kebergantungan tersembunyi seperti (penggred, model alat, takrif ejen atau
penghala) tertakluk pada peraturan yang sama, dan kebergantungan yang gagal akan menolak sampel. Nama
penggunaan atau pemboleh ubah persekitaran bukan identiti model: catatkan
model yang dipetakan kepadanya.

Tarikh pemutus ialah tarikh rujukan ditambah enam bulan kalendar, dihadkan kepada hari terakhir
bulan itu: 2026-12-11 memberikan 2027-06-11 dan 2026-08-31 memberikan 2027-02-28. Sesuatu
sampel hanya diterima apabila tarikh penamatan dan tarikh persaraan kedua-duanya
lebih lewat daripada tarikh pemutus. Pencapaian pada tarikh pemutus ditolak. Selepas
persaraan, permintaan kepada model itu akan memulangkan `410 Gone`.

Alat ini menolak secara lalai jika tidak dapat dipastikan. Penolakan terdiri daripada satu daripada dua jenis:

| Jenis | Bila | Tindakan yang boleh diambil oleh penyumbang |
|---|---|---|
| dikecualikan | Bukti menunjukkan model tidak sesuai: peringkat pratonton, legasi, sedang ditamatkan, ditamatkan atau dipensiunkan; pencapaian dalam tempoh semakan; atau dasar naik taraf atau penggunaan yang boleh beralih kepada versi lain. | Pilih model lain. |
| belum disahkan | Bukti tiada, lapuk, bercanggah atau merujuk rantau, jenis penggunaan atau versi lain; atau tarikh hanya had bawah yang tidak lebih lewat daripada tarikh pemutus. | Betulkan bukti atau tawarkan latihan setempat sahaja. |

### Had bawah dan peringkat

Rekod boleh menandakan tarikh sebagai had bawah, yang bermaksud “tidak lebih awal daripada”. Had bawah
yang lebih lewat daripada tarikh pemutus lulus; tarikh pada atau sebelum tarikh itu belum disahkan kerana
tarikh sebenar tidak diketahui lebih lewat daripadanya. Had bawah hanya dibenarkan apabila
rekod menyatakan `cloud` ialah `public` dan `fine_tuned` ialah `false`. Sama ada
penerbit mematuhi kitar hayat luar biasa ialah keputusan penyemak, bukan keputusan
alat.

Jangan membuat kesimpulan tentang had bawah daripada pengiraan dasar semata-mata. Tarikh persaraan yang diterbitkan bagi
versi `gpt-5.2` ialah `2025-12-11` 2027-06-08, tiga hari sebelum
tarikh versi ditambah 18 bulan (2027-06-11), jadi tarikh yang dikira daripada
dasar mungkin lebih lewat daripada tarikh sebenar. Catatkan had bawah hanya apabila
dokumen menjaminnya, dan nyatakan nama dokumen itu dalam bukti.

Hanya `GenerallyAvailable` (atau `GA`) lulus. Models API juga boleh melaporkan
`Stable`, yang dianggap belum disahkan oleh prasemak: sahkan peringkat pada jadual persaraan dan catatkan
bersama bukti. `GenerallyAvailable` dengan bukti.

### Input

Dua fail JSON. Fixture dalam `fixtures/lifecycle/` menunjukkan setiap medan.

Inventori ialah objek dengan senarai `samples` entri (senarai biasa juga boleh digunakan), satu
entri bagi setiap sampel yang dihantar:

| Medan | Maksud |
|---|---|
| `sample_path` | Fail notebook, skrip atau pelajaran yang menggunakan model itu. |
| `publisher` | Pilihan. Penerbit model. |
| `model` | Nama model seperti yang diterbitkan oleh penyedia. |
| `version` | Versi tepat yang disemak. `latest`, `default`, `auto` dan nilai kosong ditolak. |
| `location` | Rantau Azure bagi penggunaan tersebut. |
| `deployment_type` | SKU penggunaan, contohnya `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` juga diterima). Dasar yang boleh mengalihkan penggunaan kepada versi lain ditolak. |
| `resolved_version` | Pilihan. Versi yang sedang disediakan oleh penggunaan itu. Nilai yang berbeza daripada `version` ditolak kerana alias telah beralih. |
| `dependencies` | Pilihan. Kebergantungan tersembunyi, setiap satunya dengan `role` serta medan tupel yang sama, contohnya model penggred. |

Data kitar hayat ialah objek dengan senarai `records` rekod (senarai biasa juga boleh digunakan)
dan `authenticated`:

| Medan | Maksud |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Tupel yang diterangkan oleh rekod. Rekod bagi rantau atau jenis penggunaan lain bukan bukti untuk yang ini. |
| `cloud`, `fine_tuned` | Kedua-duanya diperlukan untuk membenarkan had bawah: `public` dan `false`. |
| `stage` | `GenerallyAvailable` atau `GA` lulus. `Preview` dan `Legacy` dikecualikan, begitu juga `Deprecating`, `Deprecated` dan `Retired`. |
| `deprecation_date`, `retirement_date` | Tarikh seperti `2027-06-08` atau tarikh dan masa. Nilai yang tiada atau tidak sah belum disahkan. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` apabila tarikh itu hanya had bawah. |
| `deprecation_evidence`, `retirement_evidence` | Teks yang menyatakan sumber bagi setiap tarikh. Wajib. |
| `sources` | Sekurang-kurangnya satu sumber: pautan dokumentasi atau perintah yang dijalankan. |
| `checked_utc` | Tarikh UTC data dibaca. Semakan yang lebih lama daripada satu bulan kalendar berbanding tarikh rujukan dianggap lapuk. |
| `authenticated` | Diisytiharkan sendiri: prasemak tidak dapat menyemaknya. `false` bermaksud data dieksport tanpa log masuk; ini bukan bukti dan pelaksanaan berstatus TIDAK DILAKSANAKAN. |

### Jalankannya

Berikan `--reference-date` untuk memastikan output sama setiap hari; tinggalkannya
untuk menggunakan tarikh hari ini dalam UTC.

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

Inventori regresi mengandungi `gpt-5.2` versi `2025-12-11`, `gpt-4o-mini`
versi `2024-07-18` serta model Mistral yang tarikh penamatannya hanya dinyatakan dalam nota kaki
jadual. Ketiga-tiganya ditolak pada tarikh itu:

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

Data yang dieksport tanpa log masuk bukan bukti. Pelaksanaan berstatus TIDAK
DILAKSANAKAN dan tidak membuat panggilan rangkaian:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Untuk menyemak sampel anda sendiri, arahkan perintah yang sama kepada fail anda sendiri:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Inventori kosong, fail yang tiada atau tidak boleh dibaca, dan fail kitar hayat tanpa
rekod juga berstatus TIDAK DILAKSANAKAN kerana tiada apa-apa yang disemak.

### Baca hasilnya

Setiap sampel mendapat satu rekod semakan dalam senarai JSON `review_records` . Tampalkan
rekod itu ke dalam permintaan tarik.

| Medan rekod semakan | Kunci JSON |
|---|---|
| Laluan sampel | `sample_path` |
| Model dan versi | `model`, `version` dan `resolved_version` |
| Lokasi | `location` dan `deployment_type` |
| Peringkat | `stage` |
| Bukti bagi kedua-dua pencapaian | `deprecation.evidence` dan `retirement.evidence`, masing-masing dengan `date` dan `basis` (`exact` atau `lower_bound`) |
| Sumber | `sources` |
| Tarikh semakan UTC | `checked_utc` |
| Penyemak | `reviewer` |
| Tarikh pemutus | `cutoff` |
| Keputusan | `decision`, `rejection_kind` dan `reasons` |
| Semakan seterusnya | `next_review`: sebulan selepas tarikh rujukan, atau lebih awal apabila sesuatu pencapaian hampir memasuki tempoh semakan. Hanya sampel yang diterima mempunyai tarikh ini. |

Kunci peringkat atas `network_calls` sentiasa `0`. Nilai ini tetap, bukannya
ukuran: ujian pengawal menyemak bahawa kedua-dua alat tidak mengimport modul rangkaian
dan bahawa pelaksanaan tidak membuka soket.

### Kumpulkan data secara baca sahaja

Gunakan sumber baca sahaja dan nyatakannya dalam `sources`:

- Jadual persaraan model dan dasar persaraan di Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  dan
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Senarai model serantau (Models - List, API 2024-10-01), yang melaporkan
  `lifecycleStatus` dan `deprecation.inference`, tarikh persaraan:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Pertanyaan Azure CLI `az cognitiveservices model list --location <region>`
  membaca metadata model serantau. Bentuk outputnya belum disahkan untuk
  alat ini, jadi salin nilai ke dalam JSON secara manual dan nyatakan perintah itu sebagai
  sumber.

Menurut rujukan kebenaran Learn, menyenaraikan model memerlukan
`Microsoft.CognitiveServices/locations/models/read` manakala menyenaraikan penggunaan memerlukan
. Peranan terbina dalam `Microsoft.CognitiveServices/accounts/deployments/read`Reader mempunyai
pada satah kawalan, jadi ia meliputi kedua-duanya. Maklumat ini diperoleh `*/read` daripada dokumentasi; ia tidak diuji terhadap langganan.
daripada dokumentasi; ia tidak diuji terhadap langganan.

Jangan sekali-kali letakkan kunci, token, ID penyewa atau langganan, atau titik akhir dalam fail ini.
Ujian mengimbas fail dalam folder ini untuk mencari GUID, laluan sumber Azure dan
nama hos titik akhir, token pembawa, rentetan seakan kunci dan laluan profil pengguna,
tetapi ujian tidak dapat mengimbas fail anda sendiri.

### Sahkan penggunaan kongsi (pengajar)

Penggunaan kongsi ialah penggunaan yang dicapai oleh sesebuah kelas melalui sambungan projek atau
gerbang. Langkah ini hanya membaca metadata:

1. Baca nama model, versi dan penerbit deployment (`properties.model`),
   SKU-nya (`sku.name`) dan pilihan naik tarafnya (`properties.versionUpgradeOption`).
   Rujukan Deployments - List (API 2024-10-01) menerangkannya:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Perintah Azure CLI untuk menyenaraikan deployment tidak disahkan di sini.
2. Tulis satu entri inventori. `deployment_type` ialah nama SKU. Letakkan
   versi yang anda semak dalam `version` dan versi yang disediakan oleh deployment sekarang
   dalam `resolved_version`; ketidakpadanan akan ditolak. Dasar naik taraf mestilah
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` dan
   `OnceCurrentVersionExpired` boleh mengalihkan deployment ke versi lain, manakala
   deployment tanpa versi yang dinyatakan secara jelas akan mendapat nilai lalai yang boleh berubah.
3. Senaraikan kebergantungan tersembunyi (penggred, model alat, takrif ejen,
   penghala) sebagai `dependencies`.
4. Apabila sambungan projek atau get laluan berada di hadapan model, semak
   kedua-dua hujung dan versi bahagian belakang yang sebenar. Sambungan yang berfungsi bukan bermakna model itu
   diluluskan.
5. Jalankan semula prapenerbangan selepas sebarang perubahan versi, rantau atau SKU, selepas
   notis pembekal, dan setiap bulan.

## Prapenerbangan Foundry Local

### Perkara yang diperiksa

Pemeriksaan dijalankan mengikut turutan ini. Python dan SDK datang daripada persekitaran, pemeriksaan katalog daripada dua fail katalog yang disimpan, dan prob daripada pelaksanaan langsung:
Pemeriksaan dijalankan mengikut turutan ini. Python dan SDK datang daripada persekitaran, pemeriksaan katalog daripada dua fail katalog yang disimpan, dan prob daripada pelaksanaan langsung:

1. Python ialah versi 3.11 hingga 3.14, julat SDK yang dipinkan.
2. Versi `foundry-local-sdk` yang dipasang ialah keluaran yang dipinkan, tepat-tepat.
3. Alias tersebut terdapat dalam katalog. Tiada model lain akan menggantikannya.
4. Alias dan varian CPUnya datang daripada sumber `Public` dengan lesen
   `apache-2.0` atau `MIT` ; varian CPU itu turut menyenaraikan saiz muat turun. Saiz
   dilaporkan supaya pelajar dapat melihatnya sebelum sebarang muat turun.
5. Pelajaran ejen memerlukan bendera panggilan alat katalog bernilai benar. Bendera bernilai palsu
   dan bendera yang tidak dilaporkan oleh katalog, kedua-duanya tidak layak.
6. Prob berjaya. Kelayakan model ditentukan oleh tindakannya, bukan bendera: model
   boleh melaporkan bendera bernilai benar tetapi masih gagal dalam perjalanan pergi balik alat. Pelajaran sembang
   memerlukan balasan ringkas dan pelajaran ejen memerlukan perjalanan pergi balik alat.

Tanpa `--live` tiada prob, jadi hasil terbaik ialah NOT EXECUTED
(`probe_not_run`, atau `sdk_not_installed` apabila SDK tiada). Hanya
prob yang lulus berstatus ACCEPTED. Penolakan sentiasa mengatasi sebab NOT EXECUTED, dan kedua-duanya
disenaraikan.

Alias yang tiada akan ditolak di sini. Dalam pelajaran, selesaikan alias dalam kod pada
masa jalan dan langkau dengan mesej yang jelas; jangan sekali-kali menggantikannya dengan model lain.

### Simpan katalog

Alat ini membaca katalog daripada dua fail yang disimpan daripada Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Pelaksanaan pertama CLI itu memulakan perkhidmatan Foundry Local dan mungkin memuat turun
pembekal pelaksanaan. Prapenerbangan tidak pernah menjalankan CLI. Windows PowerShell 5.1
menulis UTF-16 apabila anda mengubah hala dengan `>`; alat ini hanya membaca UTF-8 dan melaporkan
`catalog_unreadable` dan bukannya membuat tekaan.

### Jalankannya

Pelajaran ejen dengan alias yang bendera katalognya bernilai palsu:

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

Tarikh yang disemak ialah tarikh hari ini dalam UTC. Mesin ini tiada Foundry Local, jadi
penolakan disenaraikan bersama sebab NOT EXECUTED. Alias yang lulus
semua pemeriksaan katalog pada mesin tanpa Foundry Local berstatus NOT EXECUTED, yang
tidak sekali-kali menandakan kegagalan dan tidak sekali-kali mencetuskan muat turun:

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

| Python | SDK yang dipasang | Hasil |
|---|---|---|
| 3.11 hingga 3.14 | `foundry-local-sdk` 2.4.1 | Teruskan dengan pemeriksaan katalog. |
| 3.11 hingga 3.14 | Sebarang versi lain | REJECTED, `sdk_outside_pin`. |
| 3.11 hingga 3.14 | Tiada | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 atau lebih baharu, atau lebih lama daripada 3.11 | Apa-apa sahaja | REJECTED, `python_version_unsupported`. |

Pin SDK dalam fail requirements pelajaran seperti ini:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Wheel 2.4.1 dan 2.5.0 mengisytiharkan `Requires-Python: <3.15,>=3.11`. Tanpa
penanda itu, pip pada Python 3.15 secara senyap menyelesaikan ke baris lama 1.2.x (1.2.4 telah
dikesan) dan bukannya gagal. Dengan penanda itu, pip akan gagal dengan jelas. Jangan sekali-kali jalankan
`pip install foundry-local`: nama itu ialah pemegang tempat pihak ketiga yang tidak berkaitan.
Pasang daripada sumber pakej yang diluluskan oleh organisasi anda. Prapenerbangan ini lebih
ketat daripada `==`pip: versi prakeluar, pascakeluaran atau setempat seperti
`2.4.1+cpu` akan `sdk_outside_pin`.

Ujian asap yang direkodkan semasa pin dipilih menunjukkan aliran alat cuaca rasmi
menjawab dengan betul menggunakan `qwen2.5-0.5b` pada SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
dan 2.4.1, manakala SDK 2.5.0 menolaknya. Jalankan prob langsung sebelum anda menukar
pin.

### Prob langsung

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Dengan `--live` dan tanpa fail katalog, senarai alias dan varian datang daripada
SDK yang dipasang. Dengan kedua-dua fail katalog, fail itu membekalkan katalog dan SDK
hanya digunakan untuk prob. `--cache-dir` mengarahkan SDK ke cache model.

- Varian itu mesti sudah ada dalam cache setempat. Varian yang tiada dalam cache akan
  dilangkau (NOT EXECUTED, `probe_skipped`) dan tidak akan dimuat turun.
- Pelajaran sembang lulus dengan balasan sepanjang 1 hingga 40 patah perkataan.
- Pelajaran ejen lulus dengan perjalanan pergi balik menggunakan alat baca sahaja,
  `lookup_course_topic`: model mesti memanggil alat itu, menggunakan nama yang betul dan
  argumen yang sah, carian mesti menemui topik, dan jawapan akhir mesti
  menggunakan hasilnya.
- Teks ralat prob dipendekkan kepada 500 aksara. Teks itu mungkin mengandungi laluan setempat, jadi
  semak sebelum berkongsinya.
- Prapenerbangan tidak pernah memanggil fungsi SDK yang memuat turun model atau
  pembekal pelaksanaan, mendaftarkan model atau memulakan perkhidmatan web. Ujian gagal jika
  mana-mana nama tersebut muncul dalam kod.
- Laluan langsung belum dijalankan terhadap SDK sebenar. Lihat penghujung fail ini.

### Kitar hayat model setempat

Tiada dasar kitar hayat atau persaraan Foundry Local ditemui. Catat "tiada notis ditemui" berserta tarikh dan sumber yang anda semak dalam permintaan tarik, dan
semak semula sebelum penerbitan dan setiap bulan. Prapenerbangan tidak dapat melakukan perkara ini
untuk anda. Ia hanya dapat mengesan jika alias telah tiada daripada katalog
dengan melihat alias yang tiada daripada katalog (`alias_missing`).

Alias `phi-3` menambah amaran `older_family`: utamakan keluarga yang lebih baharu dalam
sampel baharu. Ini ialah keutamaan kesegaran, bukan notis persaraan, dan amaran
tidak sekali-kali mengubah keputusan.

## Peraturan dan ujiannya

Setiap peraturan, sebab NOT EXECUTED dan amaran mempunyai ujian bernama `test_` serta kod
Ujian pengawal dalam `tests/test_guards.py` gagal apabila jadual ini dan
kod tidak sepadan.

### Peraturan kitar hayat

| Peraturan | Jenis | Maksudnya | Ujian |
|---|---|---|---|
| `inventory_incomplete` | belum disahkan | Laluan sampel, model, lokasi atau jenis deployment tiada. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | belum disahkan | Versi kosong, latest, default atau auto, bukannya versi tepat yang telah disemak. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | dikecualikan | Versi yang ditentukan untuk deployment berbeza daripada versi yang disemak. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | dikecualikan | Dasar naik taraf boleh mengalihkan deployment ke versi lain. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | belum disahkan | Tiada dasar naik taraf direkodkan. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | belum disahkan | Tiada rekod kitar hayat untuk model dan versi tersebut. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | belum disahkan | Rekod merangkumi lokasi lain, jadi tiada bukti untuk lokasi ini. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | belum disahkan | Rekod merangkumi jenis deployment lain, jadi tiada bukti untuk jenis ini. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | belum disahkan | Dua rekod bagi tuple yang sama tidak sependapat tentang peringkat atau tarikh. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | dikecualikan | Peringkatnya ialah pratonton. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | dikecualikan | Peringkatnya ialah legasi. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | dikecualikan | Peringkatnya sedang ditamatkan, telah ditamatkan atau telah dilupuskan. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | belum disahkan | Peringkatnya bukan tersedia umum dan bukan peringkat yang diketahui oleh prapenerbangan (contohnya Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | belum disahkan | Tarikh penamatan tiada atau bukan tarikh yang sah. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | belum disahkan | Tarikh persaraan tiada atau bukan tarikh yang sah. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | dikecualikan | Penamatan berlaku pada atau sebelum tarikh pemutus (belum disahkan apabila tarikh itu ialah had bawah). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | dikecualikan | Persaraan berlaku pada atau sebelum tarikh pemutus (belum disahkan apabila tarikh itu ialah had bawah). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | belum disahkan | Had bawah hanya sah untuk awan awam dan model yang tidak ditala halus. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | belum disahkan | Bukti teks yang menyatakan dari mana tarikh itu diperoleh tiada bagi satu pencapaian. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | belum disahkan | Rekod tidak menyenaraikan sumber. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | belum disahkan | Tarikh semakan UTC tiada, bukan tarikh yang sah atau lebih lewat daripada tarikh rujukan. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | belum disahkan | Semakan itu lebih lama daripada satu bulan kalendar berbanding tarikh rujukan. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | dikecualikan, atau belum disahkan apabila kebergantungan itu | Kebergantungan tersembunyi (penggred, model alat, takrif ejen, penghala) gagal dalam peraturan yang sama. | `LifecycleRuleTests.test_ineligible_dependency` |

### Kitar hayat: NOT EXECUTED

| Sebab | Jenis | Maksudnya | Ujian |
|---|---|---|---|
| `no_inventory` | tidak dilaksanakan | Inventori tidak menyenaraikan sampel yang dihantar, jadi tiada apa-apa yang diperiksa. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | tidak dilaksanakan | Tiada rekod kitar hayat, jadi tiada apa-apa yang dapat dibuktikan. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | tidak dilaksanakan | Data kitar hayat dieksport tanpa mendaftar masuk; data itu bukan bukti. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | tidak dilaksanakan | Fail data tiada, bukan JSON UTF-8 atau mempunyai bentuk yang salah. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Peraturan Foundry Local

| Peraturan | Jenis | Maksudnya | Ujian |
|---|---|---|---|
| `python_version_unsupported` | ditolak | Python di luar versi 3.11 hingga 3.14, julat SDK yang dipinkan. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | ditolak | foundry-local-sdk yang dipasang bukan keluaran yang dipinkan, tepat-tepat. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | ditolak | Alias tiada dalam katalog. Tiada model lain akan menggantikannya. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | ditolak | Rekod alias atau varian CPU-nya bukan daripada sumber Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | ditolak | Lesen tiada atau bukan apache-2.0 atau MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | ditolak | Alias itu tiada varian CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | ditolak | Varian CPU tidak menyenaraikan saiz muat turun. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | ditolak | Pelajaran agen memerlukan panggilan alat dan flag katalog bernilai false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | ditolak | Pelajaran agen memerlukan panggilan alat dan katalog tiada flag. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | ditolak | Probe telah dijalankan dan model tidak lulus, tanpa mengira nilai flag. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: TIDAK DILAKSANAKAN

| Sebab | Jenis | Maksudnya | Ujian |
|---|---|---|---|
| `sdk_not_installed` | tidak dilaksanakan | foundry-local-sdk tidak dipasang, jadi Foundry Local tiada di sini. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | tidak dilaksanakan | Tiada data katalog diberikan. Berikan kedua-dua fail katalog atau gunakan --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | tidak dilaksanakan | Fail katalog tiada, bukan JSON UTF-8 atau mempunyai struktur yang salah. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | tidak dilaksanakan | Tiada probe langsung diminta. Berikan --live dengan varian yang dicache. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | tidak dilaksanakan | Varian tiada dalam cache model setempat; prapenerbangan ini tidak pernah memuat turun. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | tidak dilaksanakan | Waktu jalan langsung tidak dapat dibuka. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: amaran

| Amaran | Jenis | Maksudnya | Ujian |
|---|---|---|---|
| `older_family` | amaran | Keluarga phi-3 lebih lama; sampel baharu sepatutnya mengutamakan keluarga yang lebih baharu. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | amaran | Probe selesai tetapi SDK gagal ditutup. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Kes lain dan ujiannya

| Kes | Ujian |
|---|---|
| Tuple layak yang disokong bukti dengan kedua-dua pencapaian yang lebih lewat diterima | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Pencapaian pada tarikh ambang ditolak | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Had bawah sehari selepas tarikh ambang diterima | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Salah satu pencapaian dalam tempoh itu menyebabkan sampel ditolak | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Tarikh ambang dihadkan kepada penghujung bulan | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` versi 2025-12-11 ditamatkan pada 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` versi 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Penamatan yang hanya dinyatakan dalam nota kaki | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Setiap data ujian penolakan mencetuskan peraturannya sendiri | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Penggred yang telah ditamatkan menolak sampel | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Eksport tanpa pengesahan TIDAK DILAKSANAKAN | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Setiap hasil kitar hayat melaporkan sifar panggilan rangkaian | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Pelajaran sembang diterima hanya selepas probe lulus | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Pelajaran agen diterima hanya selepas perjalanan pergi balik alat yang berjaya | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Mesin tanpa Foundry Local TIDAK DILAKSANAKAN dan tiada apa-apa yang dibuka | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Larian langsung membiarkan varian yang tidak dicache tanpa diusik | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Data ujian

Semua data ujian ialah JSON luar talian dengan `description`. Tiada satu pun mengandungi tenant,
langganan, nama deployment, kunci atau titik akhir.

| Data ujian | Kandungan |
|---|---|
| `lifecycle/records.json` | Rekod kitar hayat. Rekod `gpt-5.2`, `gpt-4o-mini` dan `mistral-document-ai-2512` mengandungi nilai yang dibaca daripada senarai model serantau dan jadual penamatan pada 2026-12-11 (yang `gpt-5.2` penamatannya ialah had bawah). Setiap `example-*` rekod adalah SINTETIK. |
| `lifecycle/records_unauthenticated.json` | Eksport yang dicuba tanpa log masuk. |
| `lifecycle/inventory_eligible.json` | Sampel SINTETIK yang diterima pada 2026-12-11. |
| `lifecycle/inventory_regression.json` | Tiga sampel regresi, semuanya ditolak pada 2026-12-11. |
| `lifecycle/inventory_rejections.json` | Sampel SINTETIK yang setiap satunya mencetuskan satu peraturan. |
| `lifecycle/inventory_empty.json` | Tiada sampel: TIDAK DILAKSANAKAN. |
| `foundry_local/aliases.json` | Struktur bagi `foundry model list -o json`: sembilan rekod yang disalin daripada eksport sebenar dan tiga rekod SINTETIK `example-*` bagi peraturan sumber, lesen dan saiz. |
| `foundry_local/variants.json` | Struktur bagi `foundry model list --variants -o json`, dengan pecahan sebenar dan SINTETIK yang sama. |
| `foundry_local/environments.json` | Gabungan Python dan SDK yang dinamakan, termasuk Python 3.15 serta SDK 2.5.0 dan 1.2.4. Ini ialah perihalan, bukan penterjemah sebenar. |
| `foundry_local/probe_results.json` | Hasil probe yang digunakan sebagai pengganti ujian. Dua kegagalan direkodkan daripada SDK 2.5.0; bentuk lulus dan tidak dicache dibina. |

Laluan dalam inventori ialah pemegang tempat, bukannya fail dalam repositori ini.
Tarikh dalam rekod sebenar dibaca pada 2026-12-11 dan akan menjadi lapuk: segarkan
daripadanya daripada sumber sebelum anda bergantung padanya untuk membuat keputusan baharu.

## Perkara yang belum disahkan

- Probe Foundry Local langsung belum dijalankan menggunakan SDK sebenar. Ujian
  menguji probe itu hanya melalui SDK palsu (`tests/_fake_sdk.py`).
- Belum disahkan sama ada pemulaan SDK atau penyenaraian katalognya membuat
  permintaan rangkaian. Anggap `--live` mungkin menggunakan rangkaian.
- Cara katalog SDK dipetakan kepada `Public` sumber belum disahkan. Dalam satu
  larian yang direkodkan, SDK menyenaraikan 52 alias manakala CLI menyenaraikan 53, tanpa
  `deepseek-r1-1.5b`. Katalog langsung melaporkan alias itu sebagai `alias_missing` dan eksport
  CLI sebagai `no_cpu_variant`. Kedua-duanya ditolak.
- Bentuk output bagi `az cognitiveservices model list` dan bagi perintah yang
  menyenaraikan deployment belum disahkan.
- Kegagalan yang direkodkan menggunakan SDK 2.5.0, bukannya 2.4.1 yang dipinkan. Probe
  `lookup_course_topic` belum dijalankan pada 2.4.1.
- Satu varian CPU bagi setiap alias dianggap tersedia: yang pertama disenaraikan.
- Tarikh dan masa tanpa ofset dianggap sebagai UTC.
- Ujian pengawal ialah pencetus amaran, bukannya bukti. Ujian itu memeriksa import dan nama serta
  tidak dapat menunjukkan bahawa tiada laluan kod yang mencapai rangkaian.
- Ujian dijalankan hanya pada Windows, menggunakan Python 3.10 hingga 3.15.2. Kes Python 3.15
  bagi prapenerbangan Foundry Local diperiksa dengan persekitaran yang dihuraikan,
  bukan dengan SDK pada penterjemah Python 3.15 sebenar, kerana SDK yang dipinkan tidak
  menyokong 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->