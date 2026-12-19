# Pengenalan Entitas Bernama

Hingga saat ini, kita sebagian besar berfokus pada satu tugas NLP—klasifikasi. Namun, ada juga tugas NLP lain yang dapat dilakukan dengan jaringan saraf. Salah satu tugas tersebut adalah **[Pengenalan Entitas Bernama](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), yang berkaitan dengan pengenalan entitas tertentu dalam teks, seperti tempat, nama orang, rentang tanggal-waktu, rumus kimia, dan sebagainya.

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Contoh Penggunaan NER

Misalkan Anda ingin mengembangkan chatbot bahasa alami, mirip dengan asisten suara seperti Amazon Alexa. Cara kerja chatbot cerdas adalah dengan *memahami* keinginan pengguna melalui klasifikasi teks pada kalimat masukan. Hasil klasifikasi ini disebut **intent**, yang menentukan tindakan yang harus dilakukan chatbot.

<img alt="Bot NER" src="../../../../../translated_images/id/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Gambar oleh penulis

Namun, pengguna mungkin menyertakan beberapa parameter sebagai bagian dari frasa. Misalnya, saat menanyakan cuaca, ia mungkin menyebutkan lokasi atau tanggal. Bot harus mampu memahami entitas tersebut dan mengisi slot parameter yang sesuai sebelum melakukan tindakan. Inilah tepatnya kegunaan NER.

> ✅ Contoh lainnya adalah [menganalisis makalah ilmiah kedokteran](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Salah satu hal utama yang perlu kita cari adalah istilah medis tertentu, seperti penyakit dan zat medis. Beberapa penyakit mungkin dapat diekstrak dengan pencarian substring, tetapi entitas yang lebih rumit, seperti senyawa kimia dan nama obat, memerlukan pendekatan yang lebih kompleks.

## NER sebagai Klasifikasi Token

Model NER pada dasarnya adalah **model klasifikasi token**, karena untuk setiap token masukan, kita perlu menentukan apakah token tersebut termasuk dalam suatu entitas atau tidak, dan jika ya, termasuk kelas entitas yang mana.

Perhatikan judul makalah berikut:

**Regurgitasi katup trikuspid** dan **litium karbonat** **toksisitas** pada bayi yang baru lahir.

Entitasnya adalah:

* Regurgitasi katup trikuspid adalah penyakit (`DIS`)
* Litium karbonat adalah zat kimia (`CHEM`)
* Toksisitas juga merupakan penyakit (`DIS`)

Perhatikan bahwa satu entitas dapat mencakup beberapa token. Selain itu, seperti dalam kasus ini, kita perlu membedakan dua entitas yang berurutan. Karena itu, lazim digunakan dua kelas untuk setiap entitas—satu untuk menunjukkan token pertama entitas, (sering kali awalan `B-` digunakan untuk menandai **a**wal), dan satu lagi untuk kelanjutan suatu entitas, (`I-`untuk menandai token bagian **d**alam). Kita juga menggunakan `O` sebagai kelas untuk mewakili semua token **l**ainnya. Penandaan token seperti ini disebut [penandaan BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (atau IOB). Setelah diberi tag, judul kita akan terlihat seperti ini:

Token | Tag
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### Membaca dan menulis tag BIO

Awalan `B-` memungkinkan kita memisahkan dua entitas bertipe sama yang bersebelahan, karena setiap `B-` tag baru selalu memulai entitas baru. Mari kita lihat contoh umum dengan entitas orang (`PER`), organisasi (`ORG`) dan lokasi (`LOC`) :

Token | Tag | Komentar
------|-----|--------
Angela | B-PER | entitas orang baru dimulai di sini
Merkel | I-PER | ...dan berlanjut
visited | O | bukan bagian dari entitas apa pun
the | O |
United | B-ORG | organisasi baru dimulai di sini
Nations | I-ORG | ...dan berlanjut
in | O |
New | B-LOC | lokasi baru dimulai di sini
York | I-LOC | ...dan berlanjut
. | O |

Mengubah tag kembali menjadi entitas cukup dilakukan dengan perulangan sederhana: mulai entitas baru untuk setiap `B-X`, perluas entitas pada setiap `I-X` dengan tipe yang sama, dan tutup entitas pada `O` (atau saat entitas berikutnya dimulai). Model dapat menghasilkan tag yatim `I-X`: tag bagian dalam yang tidak didahului entitas dengan tipe tersebut. Seperti pada evaluasi bawaan `seqeval`, kita menganggapnya sebagai awal entitas baru, termasuk saat tipe entitas berubah:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Jika diterapkan pada tabel di atas, hasilnya adalah `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Untuk `["met", "Angela", "Merkel", "."]` dengan tag `O I-PER I-PER O`, dekoder menghasilkan `[("PER", "Angela Merkel")]`. Dibandingkan dengan tag acuan, `O B-PER I-PER O`, `seqeval` menghasilkan F1 = 1.0: entitas yang dikembalikan dan entitas yang dinilai cocok. Jika `I-ORG` diikuti oleh `I-PER`, tag tersebut memulai organisasi, bukan melanjutkan entitas orang.

Skema yang dijelaskan di atas terkadang disebut IOB2. Anda mungkin juga menjumpai *IOB1* (yang menggunakan `B-` hanya untuk memisahkan dua entitas berurutan dengan tipe yang sama) dan *BIOES* (yang menambahkan `E-` untuk menandai **a**khir suatu entitas dan `S-` untuk **e**ntitas satu token). Gagasannya sama; pastikan saja Anda menggunakan satu skema secara konsisten untuk pelatihan dan evaluasi.

Karena kita perlu membangun korespondensi satu-ke-satu antara token dan kelas, kita dapat melatih model jaringan saraf **many-to-many** paling kanan dari gambar ini:

![Gambar yang menunjukkan pola umum jaringan saraf berulang.](../../../../../translated_images/id/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Gambar dari [artikel blog ini](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) oleh [Andrej Karpathy](http://karpathy.github.io/). Model klasifikasi token NER sesuai dengan arsitektur jaringan paling kanan pada gambar ini.*

## Melatih model NER

Karena model NER pada dasarnya adalah model klasifikasi token, kita dapat menggunakan RNN yang sudah kita kenal untuk tugas ini. Dalam kasus ini, setiap blok jaringan berulang menghasilkan ID tag. Notebook [TensorFlow](NER-TF.ipynb) menunjukkan cara melatih LSTM untuk klasifikasi token.

### Penyetelan halus transformer yang telah dilatih sebelumnya

LSTM adalah titik awal yang baik, tetapi dalam praktiknya sebagian besar sistem NER modern menyetel halus transformer yang telah dilatih sebelumnya, seperti [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (lihat [pelajaran sebelumnya](../18-Transformers/README.md)). Model yang telah dilatih sebelumnya sudah memiliki banyak pengetahuan tentang bahasa, sehingga dataset berlabel yang relatif kecil dan pelatihan secukupnya sudah memadai. Langkah-langkahnya:

1. Ambil model yang telah dilatih sebelumnya dan tambahkan lapisan klasifikasi kecil di atas **setiap** vektor keluaran token (di [pustaka Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) disebut `AutoModelForTokenClassification`). Jumlah kelas keluaran adalah `2 * (number of entity types) + 1`: satu kelas `B-` dan satu `I-` kelas untuk setiap tipe entitas, ditambah `O`.
2. Ubah dataset Anda menjadi kata-kata dengan tag BIO, lalu lakukan tokenisasi menggunakan tokenizer model yang telah dilatih sebelumnya (akan dibahas lebih lanjut di bagian berikutnya).
3. Latih model dengan loss cross-entropy biasa yang dihitung untuk setiap token, menggunakan laju pembelajaran kecil (sekitar `2e-5` hingga `5e-5`) selama beberapa epoch.
4. Evaluasi model menggunakan metrik tingkat entitas (lihat di bawah) pada set yang disisihkan, lalu jalankan model pada kalimat Anda sendiri.

### Token subkata dan penyelarasan label

Ada satu komplikasi praktis. Model Transformer tidak bekerja dengan kata utuh, melainkan dengan **token subkata**: kata langka dipecah menjadi beberapa bagian, dan token khusus seperti `[CLS]` dan `[SEP]` ditambahkan ke kalimat. Akibatnya, jumlah token tidak lagi sama dengan jumlah tag tingkat kata! Sebagai contoh, tokenizer BERT serbaguna memecah kata `Tricuspid` menjadi `Tri`, `##cus` dan `##pid` (penanda `##` menunjukkan bahwa token melanjutkan sebuah kata), jadi kita perlu menentukan apa yang harus dilakukan dengan satu tag `B-DIS` yang terkait dengan kata tersebut.

Tokenizer membantu kita dalam hal ini: tokenizer dapat memberi tahu kata asal setiap token (`word_ids()` di Hugging Face tokenizers). Strategi yang paling umum adalah:

* berikan label kata tersebut kepada token subkata **pertama** ;
* berikan nilai khusus `-100` kepada semua token lainnya ((token khusus dan bagian lanjutan)). Secara bawaan, loss cross-entropy PyTorch mengabaikan nilai ini, sehingga posisi-posisi tersebut tidak berkontribusi pada loss pelatihan dan dilewati saat evaluasi.

Token | Kata | Label untuk pelatihan
------|------|------------------------
[CLS] | *(khusus)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(khusus)* | -100

Pilihan lainnya adalah memberi label pada semua bagian kata, dengan mengubah `B-DIS` menjadi `I-DIS` untuk bagian lanjutan. Apa pun pilihan Anda, saat melakukan prediksi, baca tag subkata pertama sebagai tag untuk seluruh kata. Notebook [contoh](NER-PyTorch.ipynb) menunjukkan cara menerapkan penyelarasan ini dalam praktik.

## Mengevaluasi model NER

Bagaimana kita tahu apakah model NER bekerja dengan baik? Gagasan pertama adalah mengukur **akurasi token**: yaitu persentase token dengan tag yang benar. Sayangnya, angka ini sangat menyesatkan karena dalam kebanyakan teks, sebagian besar token adalah `O` (dalam dataset CoNLL-2003 yang populer, jumlahnya lebih dari 80%). "Model" yang selalu menghasilkan `O` akan memperoleh akurasi tinggi tanpa menemukan satu entitas pun!

Hal yang sebenarnya kita pedulikan adalah apakah kita menemukan entitas secara utuh **entitas**. Dalam **evaluasi tingkat entitas** , entitas prediksi hanya dihitung benar jika batas awal dan akhirnya *serta* tipenya sama persis dengan entitas (acuan) . Selanjutnya, kita dapat menghitung:

* **Positif benar (TP)**: entitas prediksi yang sama persis dengan entitas acuan;
* **Positif palsu (FP)**: entitas prediksi yang tidak cocok dengan entitas acuan mana pun;
* **Negatif palsu (FN)**: entitas acuan yang tidak ditemukan oleh model.

Dari nilai-nilai ini, kita menghitung **presisi** = TP / (TP + FP) (berapa banyak entitas yang ditemukan yang benar), **recall** = TP / (TP + FN) (berapa banyak entitas sebenarnya yang berhasil ditemukan), dan **F1**, yang merupakan rata-rata harmonik keduanya: 2 * presisi * recall / (presisi + recall).

Mari kita lihat cara kerjanya pada kalimat pendek:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Acuan | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Prediksi | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Model memperoleh 7 dari 9 token dengan benar (akurasi token 78%). Entitas acuannya adalah `Barack Obama` (PER), `Honolulu` (LOC) dan `Hawaii` (LOC). Model menemukan `Obama` (PER), `Honolulu` dan `Hawaii`. Hanya dua entitas terakhir yang cocok persis, jadi TP = 2, FP = 1 (`Obama`, batasnya salah), FN = 1 (`Barack Obama`), dan presisi = recall = F1 = 2/3 ≈ 0.67. Kesalahan kecil pada batas dihitung sebagai kegagalan total. Karena itulah skor tingkat entitas biasanya lebih rendah daripada akurasi token—dan jauh lebih jujur.

Anda tidak perlu menerapkannya sendiri: pustaka [`seqeval`](https://github.com/chakki-works/seqeval) menghitung presisi, recall, dan F1 tingkat entitas dari daftar tag BIO, baik per tipe entitas maupun secara keseluruhan:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Jika Anda memiliki beberapa tipe entitas, skor per tipe dapat dirata-ratakan dengan beberapa cara (*rata-rata mikro* menghitung semua entitas sekaligus; *rata-rata makro* memberi bobot yang sama untuk setiap tipe). Mana yang akan Anda pilih jika satu tipe entitas langka sangat penting bagi aplikasi Anda?

## ✍️ Notebook Contoh: NER

Lanjutkan pembelajaran Anda melalui notebook berikut:

* [NER dengan TensorFlow](NER-TF.ipynb)
* [NER dengan PyTorch dan Transformers](NER-PyTorch.ipynb) - menyempurnakan transformer pralatih berukuran kecil (DistilBERT) pada subset CoNLL-2003

Untuk notebook PyTorch, gunakan Python 3.11 atau 3.12 di lingkungan terpisah dari pelajaran TensorFlow. Dari folder ini, buat lingkungan dengan `python -m venv .venv` (periksa `python --version` terlebih dahulu). Instal paket pelajaran menggunakan perintah untuk sistem operasi Anda:

| Sistem operasi | Perintah instalasi |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS atau Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Buka notebook di VS Code atau instalasi Jupyter yang sudah Anda miliki, lalu pilih kernel `.venv` lingkungan ini. Pastikan direktori kerja notebook berada di folder pelajaran ini. Sel pertama notebook juga menjalankan `%pip install -r requirements.txt`; tidak ada instalasi tersembunyi yang versinya tidak ditetapkan. Akses internet diperlukan untuk mengunduh paket, dataset, dan model untuk pertama kalinya. Eksperimen default menggunakan 2.000 kalimat pelatihan selama 3 epoch serta masing-masing 500 kalimat untuk validasi dan pengujian.

Pelajaran ini menetapkan NumPy 2 dan PyArrow secara bersamaan karena wheel PyArrow saat ini memerlukan NumPy 2. Jangan instal tumpukan ini di atas lingkungan Gensim kursus, yang memerlukan NumPy 1.

**EXECUTED-FULL, 2026-12-12:** semua 17 sel kode berhasil dijalankan dengan pengaturan default di Linux Docker menggunakan CPU, Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6, dan PyArrow 26.0.1. Notebook memerlukan waktu 630,29 detik (sekitar 10,5 menit), dengan dua thread komputasi dan batas empat CPU pada kontainer. Presisi entitas validasi/recall/F1 adalah 0.860/0.868/0.864; F1 entitas pengujian adalah 0.829. Akurasi token validasi adalah 97,7%, dibandingkan dengan 83,6% jika selalu memprediksi `O`. Ini adalah hasil dari satu kali proses dengan seed tertentu, bukan skor yang dijamin atau tolok ukur perangkat keras. Contoh kalimat kustom masih salah mengklasifikasikan `Eiffel Tower` sebagai organisasi.

Dari root repositori, jalankan pengujian regresi decoder dengan `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** keempat pengujian berhasil di lingkungan yang sama, dengan memeriksa cuplikan pelajaran ini dan notebook terhadap `seqeval`. Untuk menjalankan ulang seluruh notebook dengan salinan yang telah dieksekusi dan laporan JSON, gunakan [harness notebook](../../../etc/notebook-tests/README.md); dependensi eksekusinya terpisah dari persyaratan pelajaran ini. Pelatihan di Windows, macOS, dan GPU native **TIDAK DIJALANKAN**: pemeriksaan ini hanya menggunakan Linux Docker dengan CPU. Notebook TensorFlow dan varian tantangan opsional tidak diubah atau dijalankan ulang.

**Pemeriksaan model berbobot terbuka, 2026-12-12.** Model dan tokenizer sama-sama berhasil dimuat `distilbert/distilbert-base-cased` pada revisi `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, menggunakan bobot safetensors. Dokumentasi [kartu model yang ditetapkan penerbit](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) dan [Transformers terkini](https://huggingface.co/docs/transformers/model_doc/distilbert) menjelaskan dukungan klasifikasi token. Penerbit tidak memberikan tanggal penghentian atau penonaktifan, sehingga tanggal siklus hidup dan ketersediaan selama enam bulan **BELUM TERVERIFIKASI**. Ini adalah latihan lokal, bukan persetujuan siklus hidup model yang dihosting. Dataset juga ditetapkan ke revisi `3a0c0677d3177b6122fceed3239dda7a5de6a514`; tinjau [kartu dataset dan lisensinya](https://huggingface.co/datasets/tomaarsen/conll2003) sebelum penggunaan lain.

> **Dataset.** `NER-TF.ipynb` dilatih menggunakan Kaggle [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Berkas `ner_dataset.csv` tidak ada di repositori ini: unduh dari Kaggle dan letakkan di sebelah notebook sebelum menjalankannya.

## Kesimpulan

Model NER adalah model **klasifikasi token**, yang berarti model ini dapat digunakan untuk melakukan klasifikasi token. Ini adalah tugas yang sangat umum dalam NLP, yang membantu mengenali entitas tertentu dalam teks, termasuk tempat, nama, tanggal, dan lainnya.

## 🚀 Tantangan

Selesaikan tugas yang ditautkan di bawah untuk melatih model pengenalan entitas bernama bagi istilah medis, lalu coba model tersebut pada dataset lain.

## [Kuis pascakuliahan](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Tinjauan & Belajar Mandiri

Baca blog [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) dan ikuti bagian Bacaan Lebih Lanjut dalam artikel tersebut untuk memperdalam pengetahuan Anda.

## [Tugas](lab/README.md)

Dalam tugas pelajaran ini, Anda akan melatih model pengenalan entitas medis. Anda dapat memulai dengan melatih model LSTM seperti yang dijelaskan dalam pelajaran ini, lalu melanjutkan dengan menggunakan model transformer BERT. Baca [petunjuk](lab/README.md) untuk melihat semua detailnya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->