# Pemeriksa kompatibilitas Python

Gunakan folder ini untuk menjawab satu pertanyaan sebelum Anda mengubah versi Python di
kursus: **apakah setiap file requirement dalam satu jalur dapat dipasang dari wheel pada
Python tersebut?**

Pemeriksa ini menggunakan resolver pip. Pemeriksa tidak pernah memasang paket, membangun
apa pun dari kode sumber, atau menjalankan kode notebook. Jadi, laptop dengan satu Python
dapat memeriksa Python 3.11, 3.12, 3.13, 3.14, dan 3.15 di Windows dan
Linux. Python target hanya berupa angka yang diberikan kepada pip.

> **Draf untuk ditinjau oleh pengelola.** Tidak ada apa pun di folder ini yang dijalankan di CI. File
> alur kerja di `ci-draft/` disimpan di luar `.github/` dengan sengaja.

## Isi folder ini

| Path | Tujuan |
|---|---|
| `check_lane.py` | Pemeriksa. Hanya menggunakan pustaka standar Python. |
| `lanes.json` | Definisi jalur, kumpulan requirement, platform, dan daftar kegagalan yang diharapkan. |
| `fixtures/` | Hasil resolver yang direkam, sehingga pengujian dan `--from-fixtures` dapat dijalankan secara luring. |
| `tests/` | Pengujian unit luring. Tidak pernah menjalankan pip. |
| `ci-draft/lane-checks.yml` | Draf alur kerja GitHub Actions, belum aktif. |

## Jalankan satu jalur

1. Dari root repositori, buat lingkungan kecil untuk pemeriksa. Gunakan
   Python 3.10 atau yang lebih baru: pengujian unit lulus pada 3.10, 3.11, 3.12, 3.13, 3.14
   dan 3.15; versi yang lebih lama belum dicoba. Python untuk jalur tersebut tidak perlu
   diinstal.

   ```powershell
   python -m venv .venv-compat
   ```

   Di Linux atau macOS, gunakan `python3 -m venv .venv-compat`, lalu jalankan
   `./.venv-compat/bin/python` di mana pun perintah di bawah ini menampilkan
   `.\.venv-compat\Scripts\python.exe`. Pemeriksa memerlukan opsi `--report`
   milik pip dan hanya diuji dengan pip 26.1 dan 26.3, jadi gunakan pip 26 atau yang lebih baru.

2. Periksa satu jalur atau semuanya:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Baca baris status untuk setiap file requirement (lihat tabel di bawah). Kode
   keluar bernilai `0` jika setiap file berhasil diselesaikan atau merupakan kegagalan yang diharapkan, `1`
   jika pemeriksaan jalur gagal, dan `2` jika ada masalah dengan alat,
   indeks, atau `lanes.json`. Nilai `2` bukan bukti tentang jalur tersebut: jalankan lagi.

pip membaca indeks paket dari **konfigurasi pip Anda sendiri**. Pemeriksa
tidak menerima opsi indeks, tidak pernah mencetak alamat indeks, dan tidak pernah
menuliskannya ke file. Jangan tambahkan alamat indeks, token, atau kredensial ke file mana pun
di folder ini.

## Baca hasilnya

| Status | Arti |
|---|---|
| `RESOLVES` | pip menemukan wheel untuk setiap paket pada versi Python dan platform ini. |
| `NO WHEEL FOR <platform>` | Setidaknya satu requirement tidak memiliki wheel yang dapat dipasang. Baris penghambat mencantumkan nama paket, versinya, dan alasannya (misalnya `Requires-Python`, tidak ada wheel untuk tag ini, atau hanya ada kandidat rilis). |
| `CONFLICT` | Semua paket memiliki wheel, tetapi pin tidak dapat dipenuhi secara bersamaan. Paket yang bertentangan akan disebutkan. |
| `EXPECTED-FAIL` | Kumpulan ini gagal sebagaimana `lanes.json` mestinya, dan alasannya dicetak. |
| `UNEXPECTED-PASS` | Kumpulan yang tercantum sebagai kegagalan yang diharapkan kini berhasil diselesaikan. Hapus dari `expected_fail` dan rayakan. |
| `ERROR` | Ada masalah dengan alat atau indeks (waktu habis, kesalahan HTTP). Jalankan lagi. |

Tabel paket mencantumkan setiap paket yang berhasil diselesaikan beserta versi dan tag wheel-nya.
Tanda `*` menunjukkan paket yang tercantum dalam file requirement. Paket lainnya
ditarik sebagai dependensi.

Penghambat bertanda `(needed by <package>)` adalah dependensi yang dipenuhi pip melalui
paket lain. Catatan pip tentang rilis yang dilewati tidak menyebutkan proyek asal
setiap rilis, sehingga pemeriksa tidak menggunakan catatan tersebut untuk penghambat seperti itu,
atau untuk penghambat mana pun yang ditemukan dalam pemeriksaan beberapa requirement. Pemeriksa melaporkan
`no-wheel` kecuali pip sendiri menyatakan bahwa paket tersebut memerlukan versi
Python yang berbeda. Pemeriksa hanya menggunakan catatan itu saat menanyakan satu requirement
secara terpisah kepada pip. Itulah sebabnya `--no-diagnose`, yang melewati pemeriksaan satu requirement tersebut,
menampilkan paket yang rilis terbarunya memerlukan versi Python lain sebagai `no-wheel`.

Untuk melihat gambaran lengkap bagi satu versi Python, periksa file requirement secara langsung:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Untuk mengisi matriks beberapa versi Python dan platform (ini memerlukan waktu;
`--record` menyimpan setiap sel, dan `--reuse` melewati sel yang sudah tersimpan):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Gunakan `--list` untuk melihat setiap kumpulan requirement, platform, dan jalur.

## Cara kerjanya

Untuk setiap sel (satu kumpulan requirement, satu versi Python, satu platform) pemeriksa menjalankan

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

dan membaca laporan JSON dari keluaran pip. Tidak ada yang dipasang, dan
laporan (yang memuat alamat unduhan) dipangkas di memori, sehingga
alamat tersebut tidak pernah masuk ke file.

- **Mengapa proses ini ringan:** indeks menyajikan metadata paket, sehingga pip tidak
  mengunduh wheel berukuran besar untuk menyelesaikan dependensinya.
- **Mengapa `--only-binary=:all:`:** kursus tidak seharusnya mengompilasi paket di
  laptop pelajar. Paket yang hanya memiliki rilis sumber dihitung sebagai "tidak ada wheel".
- **Penanda lingkungan:** pemeriksa memberi tahu pip nilai `sys_platform`,
  `os_name` dan nilai serupa yang berlaku untuk platform target. Hanya penanda yang
  tercantum di `allowed_marker_overrides` yang dapat diganti.
- **Baris yang dilewati:** jika penanda milik suatu baris bernilai salah pada versi Python target (misalnya
  contoh `foundry-local-sdk>=2.5.0; python_version < "3.15"` diperiksa pada 3.15),
  pip melewati baris tersebut tanpa kesalahan. Pemeriksa mencetak `note:` untuk setiap
  baris yang dilewati, sehingga penanda tidak dapat tanpa sengaja menyembunyikan wheel yang hilang. Agar
  pip gagal dengan jelas, gunakan batas bawah biasa dan jangan sertakan penanda.
- **Menemukan penyebabnya:** saat seluruh file gagal, pemeriksa menguji setiap
  requirement secara terpisah, menghapus yang gagal, lalu menyelesaikan sisanya lagi.
  Dengan cara itulah satu kali pemeriksaan jalur dapat menyebutkan beberapa penghambat (dan konflik yang sebenarnya
  dapat dibedakan dari wheel yang hilang).
- **Kandidat rilis:** jika hanya prarilis yang dapat dipasang, statusnya
  adalah `NO WHEEL` kecuali kumpulan tersebut meminta `pre` di `lanes.json`.

### Platform

| Nama di `lanes.json` | Makna |
|---|---|
| `win_amd64` | Windows pada x86-64. |
| `manylinux2014_x86_64` | Linux dengan tag wheel umum tertua. |
| `manylinux_2_28_x86_64` | Linux dengan glibc terkini. Gunakan ini untuk jalur Linux: NumPy 2.3 dan yang lebih baru hanya menerbitkan wheel `manylinux_2_27` dan `manylinux_2_28` , sehingga `manylinux2014_x86_64` menampilkan hasil "tidak ada wheel" yang keliru untuknya. |
| `macosx_14_0_arm64` | macOS pada Apple silicon. |

## Mengubah jalur

Semua konfigurasi berada di `lanes.json`.

1. Untuk menambahkan kumpulan requirement, tambahkan entri di bawah `requirement_sets`. Arahkan entri tersebut
   ke sebuah file (`"file": "requirements.txt"`), ke `pip:` daftar dari file conda
   (`"file": "environment.yml", "section": "pip"`), atau cantumkan barisnya secara langsung
   (`"inline": ["numpy>=2"]`).
2. Untuk menggunakannya dalam jalur, tambahkan namanya ke `sets`jalur tersebut. Kumpulan itu harus berhasil diselesaikan.
3. Untuk mencatat masalah yang diketahui, pindahkan kumpulan tersebut ke `expected_fail` beserta
   paket-paket dan alasan yang panjangnya minimal satu kalimat:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Jalankan kembali jalurnya. Saat penghambat sudah teratasi, Anda akan melihat `UNEXPECTED-PASS`,
   yang menandakan bahwa `lanes.json` dan rencana perlu diperbarui.

## Rekam hasil pemeriksaan untuk pengujian

Fixture adalah jawaban resolver dengan semua alamat dihapus. Untuk setiap proses
pip, fixture menyimpan baris requirement, kode keluar, teks kesalahan pip, dan
laporan yang dipangkas: nama paket, versi, nama file wheel, serta apakah paket tersebut
diminta, ditarik, atau dibatasi oleh `Requires-Python`. Fixture tidak menyimpan alamat
unduhan, hash file, alamat indeks, atau path lokal. Rekam ulang fixture
setelah Anda mengubah `lanes.json` atau file requirement:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Putar ulang tanpa pip atau jaringan:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Fixture dianggap "kedaluwarsa" jika baris requirement, versi Python,
platform, atau penggantian penanda telah berubah. Pemeriksa akan memberi tahu, alih-alih
menebak.

## Jalankan pengujian

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Pengujian ini luring. Pengujian juga memeriksa bahwa tidak ada file yang disertakan berisi URL,
tautan unduhan, hash file, atau path lokal.

## Hal yang tidak dapat diketahui pemeriksa

- **Paket Conda.** `pytorch`, `torchvision` dan `opencv` di file conda
  bukan paket pip dan tidak diperiksa. Kumpulan
  `conda-pins-proxy` hanya menanyakan pin versi yang sama kepada pip
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` dan seterusnya). Paket conda
  dibangun secara terpisah, jadi anggap kumpulan tersebut sebagai petunjuk, bukan bukti.
- **Apakah kode dapat berjalan.** Kumpulan yang berhasil diselesaikan tetap dapat gagal saat diimpor atau dijalankan
  saat proses. Gunakan `etc/notebook-tests` untuk menjalankan notebook.
- **Sumber kebenaran di hulu.** Hasil ini menjelaskan indeks paket yang dikonfigurasi untuk digunakan oleh pip
  Anda. Wheel yang lebih baru mungkin tersedia di indeks lain, dan suatu indeks
  mungkin tertinggal dari registri publik.
- **CI publik.** Runner yang di-host GitHub menggunakan registri publik. Hasil lulus di
  sana menunjukkan apa yang disediakan registri publik. Hasil itu tidak membuktikan bahwa indeks
  di mesin Anda menyediakan file yang sama.
- **Paket yang dipasang dari Git.** Baris requirement yang berisi URL atau path
  sengaja ditolak, sehingga file requirement tidak dapat mengarahkan pemeriksa ke indeks lain.

Jika Anda menghentikan proses sebelum selesai, hapus folder `.compat-check-work` yang ditinggalkannya
atau pilih lokasi lain dengan `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->