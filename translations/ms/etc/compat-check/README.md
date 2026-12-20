# Pemeriksa keserasian Python

Gunakan folder ini untuk menjawab satu soalan sebelum anda menukar versi Python dalam
kursus: **bolehkah setiap fail keperluan dalam satu lorong dipasang daripada wheel pada
Python tersebut?**

Pemeriksa ini meminta penyelesai pip membuat penilaian. Ia tidak pernah memasang pakej, membina
apa-apa daripada sumber atau menjalankan kod notebook. Oleh itu, komputer riba dengan satu Python
boleh menilai Python 3.11, 3.12, 3.13, 3.14 dan 3.15 pada Windows dan
Linux. Python sasaran hanyalah nombor yang diberikan kepada pip.

> **Draf untuk semakan penyelenggara.** Tiada apa-apa dalam folder ini dijalankan dalam CI. Aliran kerja
> dalam `ci-draft/` dikekalkan di luar `.github/` dengan sengaja.

## Kandungan folder ini

| Laluan | Tujuan |
|---|---|
| `check_lane.py` | Pemeriksa. Ia hanya menggunakan pustaka standard Python. |
| `lanes.json` | Takrif lorong, set keperluan, platform dan senarai kegagalan yang dijangka. |
| `fixtures/` | Rekod pelaksanaan penyelesai, supaya ujian dan `--from-fixtures` boleh dijalankan di luar talian. |
| `tests/` | Ujian unit luar talian. Ujian ini tidak pernah memulakan pip. |
| `ci-draft/lane-checks.yml` | Draf aliran kerja GitHub Actions, tidak aktif. |

## Jalankan satu lorong

1. Dari akar repositori, cipta persekitaran kecil untuk pemeriksa. Gunakan
   Python 3.10 atau lebih baharu: ujian unit lulus pada 3.10, 3.11, 3.12, 3.13, 3.14
   dan 3.15, manakala versi lebih lama belum diuji. Python bagi lorong itu tidak perlu
   dipasang.

   ```powershell
   python -m venv .venv-compat
   ```

   Pada Linux atau macOS gunakan `python3 -m venv .venv-compat`, dan jalankan
   `./.venv-compat/bin/python` di mana-mana arahan di bawah menunjukkan
   `.\.venv-compat\Scripts\python.exe`. Pemeriksa memerlukan pilihan pip `--report`
   dan hanya diuji dengan pip 26.1 dan 26.3, jadi gunakan pip 26 atau lebih baharu.

2. Semak satu lorong atau kesemuanya:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Baca baris status bagi setiap fail keperluan (lihat jadual di bawah). Kod
   keluar ialah `0` apabila setiap fail berjaya diselesaikan atau merupakan kegagalan yang dijangka, `1`
   apabila pemeriksaan lorong gagal, dan `2` apabila terdapat masalah dengan alat itu,
   indeks atau `lanes.json`. A `2` bukan bukti tentang lorong itu: jalankannya sekali lagi.

pip membaca indeks pakej daripada **konfigurasi pip anda sendiri**. Pemeriksa ini
tidak menerima pilihan indeks, tidak pernah mencetak alamat indeks dan tidak pernah
menulisnya ke fail. Jangan tambah alamat indeks, token atau kelayakan akses pada mana-mana
fail dalam folder ini.

## Baca hasilnya

| Status | Maksud |
|---|---|
| `RESOLVES` | pip menemui wheel untuk setiap pakej pada Python dan platform ini. |
| `NO WHEEL FOR <platform>` | Sekurang-kurangnya satu keperluan tidak mempunyai wheel yang boleh dipasang. Baris penghalang menyatakan nama pakej, versi dan sebabnya (contohnya `Requires-Python`, tiada wheel untuk tag ini atau hanya keluaran calon). |
| `CONFLICT` | Setiap pakej mempunyai wheel, tetapi semua pin tidak dapat dipenuhi serentak. Nama pakej yang bercanggah akan dinyatakan. |
| `EXPECTED-FAIL` | Set ini gagal seperti yang `lanes.json` dinyatakan, dan sebabnya dicetak. |
| `UNEXPECTED-PASS` | Set yang disenaraikan sebagai kegagalan dijangka kini berjaya diselesaikan. Keluarkannya daripada `expected_fail` dan raikannya. |
| `ERROR` | Alat atau indeks menghadapi masalah (tamat masa, ralat HTTP). Cuba lagi. |

Jadual pakej menyenaraikan setiap pakej yang berjaya diselesaikan berserta versi dan tag wheelnya.
A `*` menandakan pakej yang ditulis dalam fail keperluan. Pakej lain
ditarik masuk sebagai kebergantungan.

Penghalang yang ditandakan `(needed by <package>)` ialah kebergantungan yang dipenuhi oleh pip melalui
pakej lain. Catatan pip tentang keluaran yang dilangkau tidak menyatakan projek milik setiap keluaran itu,
jadi pemeriksa tidak menggunakan catatan tersebut untuk penghalang seperti itu,
atau untuk mana-mana penghalang yang ditemuinya dalam pelaksanaan berbilang keperluan. Ia melaporkan
`no-wheel` melainkan pip sendiri menyatakan bahawa pakej itu memerlukan versi Python yang berbeza.
Pemeriksa menggunakan catatan itu hanya apabila ia meminta pip menyemak satu keperluan
sahaja. Itulah sebabnya `--no-diagnose`, yang melangkau pelaksanaan satu keperluan tersebut,
menunjukkan pakej yang keluaran terbaharunya memerlukan Python lain sebagai `no-wheel`.

Untuk mendapatkan gambaran penuh bagi satu Python, semak fail keperluan secara terus:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Untuk mengisi matriks beberapa versi Python dan platform (ini mengambil masa;
`--record` menyimpan setiap sel, dan `--reuse` melangkau sel yang telah disimpan):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Gunakan `--list` untuk melihat setiap set keperluan, platform dan lorong.

## Cara ia berfungsi

Bagi setiap sel (satu set keperluan, satu Python, satu platform) pemeriksa menjalankan

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

dan membaca laporan JSON daripada output pip. Tiada apa-apa dipasang, dan
laporan (yang mengandungi alamat muat turun) dipangkas dalam ingatan, jadi alamat tersebut
tidak akan disimpan dalam fail.

- **Mengapa ia tidak membebankan:** indeks menyediakan metadata pakej, jadi pip tidak
  memuat turun wheel yang besar untuk menyelesaikan keperluan.
- **Mengapa `--only-binary=:all:`:** kursus ini tidak sepatutnya menyusun pakej pada komputer riba
  pelajar. Pakej yang hanya mempunyai keluaran sumber dikira sebagai "tiada wheel".
- **Penanda persekitaran:** pemeriksa memberitahu pip nilai `sys_platform`,
  `os_name` dan nilai seumpamanya yang terpakai pada platform sasaran. Hanya penanda
  yang disenaraikan dalam `allowed_marker_overrides` boleh ditindih.
- **Baris yang dilangkau:** jika penanda pada sesuatu baris itu sendiri bernilai palsu untuk Python sasaran (contohnya
  contoh `foundry-local-sdk>=2.5.0; python_version < "3.15"` disemak pada 3.15),
  pip melangkau baris itu tanpa sebarang ralat. Pemeriksa mencetak `note:` bagi setiap
  baris yang dilangkau, supaya penanda tidak boleh menyembunyikan wheel yang tiada secara tidak sengaja. Untuk membuatkan
  pip gagal dengan jelas, kekalkan had minimum biasa dan jangan letakkan penanda padanya.
- **Mencari punca:** apabila seluruh fail gagal, pemeriksa menguji setiap
  keperluan secara berasingan, membuang yang gagal, kemudian menyelesaikan yang selebihnya sekali lagi.
  Begitulah satu pelaksanaan lorong boleh menamakan beberapa penghalang (dan konflik sebenar
  dapat dibezakan daripada wheel yang tiada).
- **Keluaran calon:** jika hanya keluaran prapelancaran boleh dipasang, statusnya
  ialah `NO WHEEL` melainkan set itu meminta `pre` dalam `lanes.json`.

### Platform

| Nama dalam `lanes.json` | Maksudnya |
|---|---|
| `win_amd64` | Windows pada x86-64. |
| `manylinux2014_x86_64` | Linux dengan tag wheel umum yang paling lama. |
| `manylinux_2_28_x86_64` | Linux dengan glibc semasa. Gunakan yang ini untuk lorong Linux: NumPy 2.3 dan yang lebih baharu hanya menerbitkan wheel `manylinux_2_27` dan `manylinux_2_28` , jadi `manylinux2014_x86_64` memberikan hasil "tiada wheel" yang salah untuknya. |
| `macosx_14_0_arm64` | macOS pada Apple silicon. |

## Ubah lorong

Segala-galanya terdapat dalam `lanes.json`.

1. Untuk menambah set keperluan, tambah entri di bawah `requirement_sets`. Tetapkan ia
   kepada fail (`"file": "requirements.txt"`), kepada `pip:` senarai daripada fail conda
   (`"file": "environment.yml", "section": "pip"`)atau senaraikan baris secara sebaris
   (`"inline": ["numpy>=2"]`).
2. Untuk menggunakannya dalam lorong, tambah namanya pada `sets`lorong itu. Set tersebut mesti berjaya diselesaikan.
3. Untuk merekodkan masalah yang diketahui, pindahkan set itu ke `expected_fail` berserta
   pakej dan sebab yang sekurang-kurangnya sepanjang satu ayat:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Jalankan lorong itu sekali lagi. Apabila penghalang diatasi, anda akan melihat `UNEXPECTED-PASS`,
   yang menjadi petunjuk untuk mengemas kini `lanes.json` dan pelan tersebut.

## Rekod pelaksanaan untuk ujian

Fixture ialah jawapan penyelesai dengan semua alamat dibuang. Bagi setiap pelaksanaan pip,
fixture menyimpan baris keperluan, kod keluar, teks ralat pip dan
laporan yang dipangkas: nama pakej, versi, nama fail wheel dan sama ada ia
diminta, ditarik balik atau dihadkan oleh `Requires-Python`. Ia tidak pernah menyimpan alamat muat turun,
hash fail, alamat indeks atau laluan setempat. Rekodkan semula semuanya
selepas anda mengubah `lanes.json` atau fail keperluan:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Mainkan semula tanpa pip atau rangkaian:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Fixture dianggap "lapuk" apabila baris keperluan, versi Python,
platform atau penindihan penanda telah berubah. Pemeriksa akan memaklumkan hal itu dan bukannya
membuat tekaan.

## Jalankan ujian

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Ujian ini di luar talian. Ujian ini juga menyemak bahawa tiada fail yang diedarkan mengandungi URL,
pautan muat turun, hash fail atau laluan setempat.

## Perkara yang tidak dapat diketahui oleh pemeriksa

- **Pakej Conda.** `pytorch`, `torchvision` dan `opencv` dalam fail conda
  bukan pakej pip dan tidak disemak. Set
  `conda-pins-proxy` itu hanya meminta pip menyemak pin versi yang sama
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` dan sebagainya). Binaan conda
  adalah berasingan, jadi anggap set itu sebagai petunjuk, bukan bukti.
- **Sama ada kod berjalan.** Set yang berjaya diselesaikan masih boleh gagal ketika import atau semasa
  dijalankan. Gunakan `etc/notebook-tests` untuk menjalankan notebook.
- **Keadaan sebenar di hulu.** Hasilnya menerangkan indeks pakej yang telah dikonfigurasikan untuk digunakan oleh pip anda.
  Wheel yang lebih baharu mungkin wujud pada indeks lain, dan indeks
  mungkin ketinggalan berbanding pendaftaran awam.
- **CI awam.** Pelaksana yang dihoskan GitHub menggunakan pendaftaran awam. Pelaksanaan yang berjaya
  di sana menunjukkan perkara yang disediakan oleh pendaftaran awam. Ia tidak membuktikan bahawa indeks
  pada komputer anda menyediakan fail yang sama.
- **Pakej yang dipasang daripada Git.** Baris keperluan yang mengandungi URL atau laluan
  ditolak dengan sengaja, jadi fail keperluan tidak boleh mengarahkan pemeriksa ke indeks lain.

Jika anda menghentikan pelaksanaan lebih awal, padamkan folder `.compat-check-work` yang ditinggalkannya
atau pilih lokasi lain dengan `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->