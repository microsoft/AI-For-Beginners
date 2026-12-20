# Pelaksanaan notebook yang boleh dihasilkan semula

Runner ini membantu penyumbang menunjukkan sel notebook yang benar-benar dijalankan, dengan menggunakan
revisi sumber dan persekitaran Python yang mana. Ia menyimpan salinan notebook yang telah dijalankan
serta laporan JSON tanpa menggantikan notebook sumber.

Pelaksanaan yang berjaya bukan bukti kualiti model. Semak objektif pembelajaran,
kaedah penilaian dan hasil yang diukur selain
laporan pelaksanaan. Folder terjemahan sentiasa dikecualikan.

## Sediakan persekitaran terpencil

Gunakan versi Python yang disokong oleh pelajaran yang sedang anda semak. Persekitaran maya
memisahkan pakejnya daripada pelajaran lain dan daripada Python sistem anda.
Pasang dahulu kebergantungan yang serasi dengan pelajaran itu, kemudian alat
harness daripada folder ini.

Contohnya, dari akar repositori dalam PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Gunakan sumber pakej atau pembungkus penghalaan yang diluluskan oleh organisasi anda untuk pemasangan.
Jangan letakkan URL suapan pakej dalaman atau kelayakan dalam fail requirements.
Runner ini tidak memasang pakej atau memuat turun kod PR untuk anda.

Alat harness tidak merangkumi PyTorch, TensorFlow, set data atau pemberat model.
Gunakan persekitaran berasingan untuk setiap susunan kebergantungan yang tidak serasi. Jangan campurkan
persekitaran pelajaran TensorFlow dan PyTorch semata-mata untuk menjalankan semua suite dengan satu
arahan.

## Jalankan notebook sepenuhnya

Semak dahulu kod notebook: pelaksanaannya boleh memuat turun data, mencipta fail dalam
direktori pelajaran dan mengakses persekitaran anda. Runner ini bukan kotak pasir.
Setiap notebook mendapat kernel baharu yang menggunakan boleh laksana Python yang sama untuk melancarkan
runner, tanpa mengira nama kernel yang disimpan dalam notebook.

Akar sumber boleh berupa checkout ini atau checkout berasingan bagi revisi PR yang tepat.
Pilih direktori bukti baharu **di luar** checkout tersebut:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Gunakan `--notebook` lebih daripada sekali untuk menjalankan beberapa notebook. Sebagai alternatif, pilih
satu suite yang dipratentukan:

| Suite | Liputan sumber | PR berkaitan |
|---|---|---|
| `nlp` | Tujuh notebook NLP PyTorch, termasuk GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Pengenalan Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Pembenaman Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Suite ini mengenal pasti laluan, bukannya pelaksanaan yang diluluskan atau digabungkan. Notebook yang
tiada daripada checkout yang dipilih akan gagal secara jelas dan bukannya dilangkau.
Halakan `--root` ke checkout PR yang telah disemak dan sesuai apabila menguji penambahan.
Kekalkan skrip harness pada cabang ini dan jalankannya terhadap sumber berasingan itu:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` ialah had dalam saat **bagi setiap sel**, termasuk latihan/muat turun
sel. Ralat atau tamat masa menyebabkan arahan keluar dengan kod bukan sifar dan mengekalkan notebook yang telah dilaksanakan sebahagiannya. Direktori bukti sedia ada tidak akan ditulis ganti.
Direktori bukti sedia ada tidak akan ditulis ganti.
Tag notebook seperti `skip-execution` atau `raises-exception` tidak menyembunyikan kegagalan.

## Gunakan hasil ujian ringkas dengan jujur

Larian ujian ringkas hanya melaksanakan beberapa sel kod pertama yang tidak kosong. Ia boleh mengesan
ralat import atau persediaan dengan pantas, tetapi tidak membuktikan bahawa latihan,
penilaian atau latihan kemudian berfungsi.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Laporan menyatakan `smoke_passed`bukan `passed`, walaupun notebook itu lebih pendek
daripada had ujian ringkas. Larian penuh tidak pernah menerima `--max-cells`. Kedua-dua mod
tidak menulis semula model secara senyap, mengurangkan epoch atau menggantikan aset yang tidak tersedia.

## Tafsirkan bukti

Baca `report.json` bersama notebook yang telah dilaksanakan di bawah `notebooks/`.
Laporan merangkumi revisi Git dan tanda perubahan, cincangan SHA-256 sumber,
versi boleh laksana/Python, versi pakej yang dipasang, benih yang diminta/peranti, kiraan sel
masa berlalu, konsistensi kebergantungan dan ralat pelaksanaan.

Runner mengosongkan output yang disimpan sebelum pelaksanaan, memerlukan `pip check` berjaya,
menggunakan tetapan CUDA yang kelihatan CPU secara lalai, serta menetapkan benih untuk Python dan mana-mana pakej
NumPy/PyTorch yang dipasang sebelum setiap notebook. Gunakan `--device auto` untuk mengekalkan keterlihatan GPU bagi
persekitaran anda dan `--seed` untuk menukar benih awal. Kod notebook
boleh mengatasi tetapan tersebut; dokumentasikan kelakuannya. Benih rawak sahaja tidak
menjamin hasil yang sama merentas perkakasan, versi pakej atau set data.

Untuk kebolehulangan, gunakan checkout yang bersih dan simpan spesifikasi persekitaran yang serasi
serta inventori versi. Tanda perubahan ialah amaran bahawa
komit sahaja tidak dapat menghasilkan semula sumber: simpan juga tampalan yang telah disemak.
Inventori pakej mengandungi nama/dan versi, bukannya URL pendaftaran peribadi.
Output yang dilaksanakan dan mesej ralat mungkin masih mengandungi maklumat sensitif;
semak artifak sebelum berkongsinya.

Gunakan pemeriksaan tambahan ini untuk sumbangan yang disemak:

| Bidang | Bukti yang perlu diperiksa selain pelaksanaan yang berjaya |
|---|---|
| Kebergantungan NLP | Versi Python yang disokong, penyelesaian kebergantungan yang bersih, model sebenar yang digunakan, dan sebarang muat turun vektor pralatih yang ditinggalkan. Larian yang diubah suai atau separa bukan larian penuh yang tidak diubah. |
| DQN | Ganjaran latihan/dan penilaian, bilangan episod, benih dan masa jalan CPU yang diukur. Jangan membuat kesimpulan bahawa latihan telah menumpu hanya kerana tiada pengecualian berlaku. |
| NER | Pengendalian yang konsisten bagi tag BIO yang tidak sah/atau yatim antara penyahkod entiti dengan penilaian; contoh kecil yang jelas serta skor peringkat entiti pada data tertahan. |
| Lightning | Panggilan gelung latihan, pengesahan dan ujian yang sebenar; pengelogan/output pemplotan. `trainer.fit(...)` tidak melaksanakan gelung ujian. |
| Gensim | Artikel yang hanya mengandungi perkataan tidak diketahui, pengumpulan kelompok kosong dan pembenaman awal yang bebas bagi setiap perbandingan. |

Runner merekodkan perkara yang berlaku; ia tidak memperakui secara automatik pemeriksaan
saintifik ini atau mengisytiharkan gabungan pakej yang tidak disokong sebagai selamat.

## Uji harness

Ujian runner melaksanakan notebook kecil yang dijana dalam repositori Git sementara.
Ujian logik pelajaran tambahan memuatkan definisi sebenar daripada notebook pengenalan
PyTorch dan algoritma genetik, menggunakan pengganti tensor ringan
apabila perlu. Ujian ini memerlukan kebergantungan harness, tetapi tiada pakej ML,
set data atau muat turun model.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Ujian ini merangkumi pemeliharaan sumber, pemilihan/direktori kerja pentafsir,
kernel baharu, kegagalan dan tamat masa sel yang kelihatan, notebook yang tiada, pelaporan ujian ringkas yang jelas, konflik kebergantungan dan laluan yang dikecualikan.
pelaporan ujian ringkas yang jelas, konflik kebergantungan dan laluan yang dikecualikan.
Pemeriksaan pelajaran merangkumi kemas kini kecerunan/parameter, pengunduran semula N-queens dan
output model segmentasi PyTorch. Untuk yang terakhir, ujian membaca
sumber notebook dan memeriksa bahawa model memulangkan skor mentah, seperti yang dijangkakan oleh fungsi kehilangan dan
ambang topeng. Ujian ini tidak membuktikan pelaksanaan PyTorch sebenar atau
penumpuan latihan.

Regresi pembantu NLP dan NER turut memerlukan NumPy daripada kebergantungan pelajaran,
tetapi bukan PyTorch, TensorFlow, set data atau muat turun model:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Ujian ini memuatkan fungsi pembantu sebenar dan sel persediaan/penilaian
notebook. Pengganti rangka kerja ringan memeriksa kehilangan berpemberat sampel, token tidak diketahui,
pemisahan ayat data tertahan dan topeng padding; pelaksanaan rangka kerja penuh
kekal sebagai langkah pengesahan yang berasingan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->