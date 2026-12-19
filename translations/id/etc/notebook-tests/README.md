# Eksekusi notebook yang dapat direproduksi

Runner ini membantu kontributor menunjukkan sel notebook mana yang benar-benar dijalankan, dengan menggunakan
revisi sumber dan lingkungan Python yang mana. Runner menyimpan salinan notebook yang telah dieksekusi
serta laporan JSON tanpa mengganti notebook sumber.

Eksekusi yang berhasil bukan bukti kualitas model. Tinjau tujuan pembelajaran,
metode evaluasi, dan hasil pengukuran, selain laporan
eksekusi. Folder terjemahan selalu dikecualikan.

## Siapkan lingkungan terisolasi

Gunakan versi Python yang didukung oleh pelajaran yang sedang Anda tinjau. Lingkungan
virtual memisahkan paketnya dari pelajaran lain dan dari instalasi Python
sistem Anda. Instal terlebih dahulu dependensi yang kompatibel dengan pelajaran, lalu alat
harness dari folder ini.

Contohnya, dari root repositori di PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Gunakan sumber paket atau wrapper perutean yang disetujui organisasi Anda untuk instalasi.
Jangan masukkan URL feed paket internal atau kredensial ke dalam file requirements.
Runner tidak akan menginstal paket atau mengunduh kode PR untuk Anda.

Alat harness tidak mencakup PyTorch, TensorFlow, dataset, ataupun bobot model.
Gunakan lingkungan terpisah untuk setiap tumpukan dependensi yang tidak kompatibel. Jangan mencampur
lingkungan pelajaran TensorFlow dan PyTorch hanya untuk menjalankan semua rangkaian dalam satu
perintah.

## Jalankan notebook lengkap

Tinjau kode notebook terlebih dahulu: menjalankannya dapat mengunduh data, membuat file di
direktori pelajaran, dan mengakses lingkungan Anda. Runner ini bukan sandbox.
Setiap notebook mendapat kernel baru yang menggunakan executable Python yang sama dengan yang menjalankan
runner, terlepas dari nama kernel yang tersimpan di notebook.

Root sumber dapat berupa checkout ini atau checkout terpisah dari revisi PR yang persis sama
Pilih direktori bukti baru **di luar** checkout tersebut:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Gunakan `--notebook` lebih dari sekali untuk menjalankan beberapa notebook. Sebagai alternatif, pilih
satu rangkaian yang telah ditentukan:

| Rangkaian | Cakupan sumber | PR terkait |
|---|---|---|
| `nlp` | Tujuh notebook NLP PyTorch, termasuk GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Pengantar Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Embedding Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Rangkaian ini menunjukkan jalur, bukan implementasi yang disetujui atau telah digabungkan. Notebook yang
tidak ada di checkout yang dipilih akan gagal secara eksplisit, bukan dilewati.
Arahkan `--root` ke checkout PR yang telah ditinjau dan sesuai saat menguji penambahan.
Pertahankan skrip harness di cabang ini dan jalankan terhadap sumber terpisah tersebut:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` adalah batas dalam detik **per sel**, termasuk pelatihan/pengunduhan
sel. Kesalahan atau batas waktu terlampaui membuat perintah berakhir dengan status bukan nol dan mempertahankan
notebook yang dieksekusi sebagian. Direktori bukti yang sudah ada tidak pernah ditimpa.
Tag notebook seperti `skip-execution` atau `raises-exception` tidak menyembunyikan kegagalan.

## Gunakan hasil uji cepat secara jujur

Uji cepat hanya menjalankan beberapa sel kode pertama yang tidak kosong. Uji ini dapat mengungkap
kesalahan impor atau penyiapan dengan cepat, tetapi tidak membuktikan bahwa pelatihan,
evaluasi, atau latihan berikutnya berfungsi.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Laporan menyatakan `smoke_passed`, bukan `passed`, bahkan jika notebook lebih pendek
daripada batas uji cepat. Eksekusi penuh tidak pernah menerima `--max-cells`. Kedua mode tidak
secara diam-diam menulis ulang model, mengurangi epoch, atau mengganti aset yang tidak tersedia.

## Tafsirkan bukti

Baca `report.json` bersama notebook yang telah dieksekusi di `notebooks/`.
Laporan mencakup revisi Git dan penanda perubahan lokal, hash SHA-256 sumber, versi
executable/Python, versi paket terpasang, seed yang diminta,/perangkat, jumlah sel,
waktu yang berlalu, konsistensi dependensi, dan kesalahan eksekusi.

Runner menghapus output tersimpan sebelum eksekusi, mensyaratkan `pip check` berhasil,
menggunakan pengaturan CUDA yang terlihat oleh CPU secara default, serta menetapkan seed Python dan paket
NumPy/dan PyTorch sebelum setiap notebook. Gunakan `--device auto` untuk mempertahankan visibilitas GPU di
lingkungan Anda dan `--seed` untuk mengubah seed awal. Kode notebook
dapat mengganti pengaturan tersebut; dokumentasikan perilakunya. Seed acak saja tidak
menjamin hasil yang identik di berbagai perangkat keras, versi paket, atau dataset.

Agar dapat direproduksi, gunakan checkout bersih dan simpan spesifikasi lingkungan
yang kompatibel serta inventaris versinya. Penanda perubahan lokal merupakan peringatan bahwa
commit saja tidak dapat mereproduksi sumbernya: simpan juga patch yang telah ditinjau.
Inventaris paket mencantumkan nama/dan versi, bukan URL registri privat.
Output yang dieksekusi dan pesan kesalahan mungkin masih memuat informasi sensitif;
tinjau artefak sebelum membagikannya.

Gunakan pemeriksaan tambahan berikut untuk kontribusi yang ditinjau:

| Area | Bukti yang perlu diperiksa selain keberhasilan eksekusi |
|---|---|
| Dependensi NLP | Versi Python yang didukung, resolusi dependensi yang bersih, model yang benar-benar digunakan, serta unduhan vektor pralatih yang mungkin dihilangkan. Eksekusi yang dimodifikasi atau parsial bukanlah eksekusi penuh tanpa perubahan. |
| DQN | Pelatihan/imbalan evaluasi, jumlah episode, seed, dan waktu proses CPU yang diukur. Jangan menyimpulkan konvergensi hanya karena tidak ada pengecualian. |
| NER | Penanganan yang konsisten terhadap tag BIO yang tidak valid/atau yatim antara dekoder entitas dan evaluasi; contoh eksplisit kecil beserta skor tingkat entitas pada data yang ditahan. |
| Lightning | Pemanggilan loop pelatihan, validasi, dan pengujian yang sebenarnya; output logger/plotting. `trainer.fit(...)` tidak menguji loop pengujian. |
| Gensim | Artikel yang hanya berisi token tak dikenal, batching kosong, dan embedding awal independen untuk setiap perbandingan. |

Runner mencatat apa yang terjadi; runner tidak otomatis mengesahkan pemeriksaan
ilmiah ini atau menyatakan bahwa kombinasi paket yang tidak didukung aman.

## Uji harness

Pengujian runner menjalankan notebook kecil yang dibuat secara otomatis di repositori Git sementara.
Pengujian tambahan atas logika pelajaran memuat definisi sebenarnya dari notebook pengantar
PyTorch dan algoritma genetika, dengan menggunakan pengganti tensor ringan
bila diperlukan. Pengujian ini memerlukan dependensi harness, tetapi tidak memerlukan paket ML,
dataset, atau unduhan model.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Pengujian mencakup pemeliharaan sumber, pemilihan interpreter/dan direktori kerja,
kernel baru, kegagalan dan batas waktu sel yang terlihat, notebook yang hilang, pelaporan uji cepat secara eksplisit,
konflik dependensi, serta jalur yang dikecualikan.
Pemeriksaan pelajaran mencakup pembaruan gradien/parameter, backtracking N-queens, dan
output model segmentasi PyTorch. Untuk yang terakhir, pengujian membaca
sumber notebook dan memeriksa bahwa model mengembalikan skor mentah, sebagaimana diharapkan oleh loss dan
ambang mask. Pengujian tersebut tidak membuktikan eksekusi PyTorch yang sebenarnya atau
konvergensi pelatihan.

Regresi helper NLP dan NER juga memerlukan NumPy dari dependensi pelajaran,
tetapi tidak memerlukan PyTorch, TensorFlow, dataset, atau unduhan model:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Pengujian ini memuat fungsi helper dan sel persiapan/evaluasi
yang sebenarnya dari notebook. Pengganti framework ringan memeriksa loss berbobot sampel, token tak dikenal,
pemisahan kalimat data tahan-uji, dan mask padding; eksekusi framework penuh
tetap merupakan langkah validasi terpisah.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->