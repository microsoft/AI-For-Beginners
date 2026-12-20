# Pengecaman Entiti Bernama

Setakat ini, kita kebanyakannya menumpukan perhatian pada satu tugas NLP - pengelasan. Walau bagaimanapun, terdapat juga tugas NLP lain yang boleh dilakukan dengan rangkaian neural. Salah satu tugas tersebut ialah **[Pengecaman Entiti Bernama](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), yang berkaitan dengan pengecaman entiti tertentu dalam teks, seperti tempat, nama orang, selang tarikh dan masa, formula kimia dan sebagainya.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Contoh penggunaan NER

Katakan anda mahu membangunkan bot sembang bahasa semula jadi, seperti pembantu suara Amazon Alexa. Cara bot sembang pintar berfungsi adalah dengan *memahami* kehendak pengguna melalui pengelasan teks pada ayat input. Hasil pengelasan ini disebut **niat**, yang menentukan tindakan yang patut dilakukan oleh bot sembang.

<img alt="Bot NER" src="../../../../../translated_images/ms/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Imej oleh penulis

Walau bagaimanapun, pengguna mungkin memberikan beberapa parameter sebagai sebahagian daripada frasa. Contohnya, apabila bertanya tentang cuaca, pengguna mungkin menyatakan lokasi atau tarikh. Bot sepatutnya dapat memahami entiti tersebut dan mengisi slot parameter yang sesuai sebelum melaksanakan tindakan. Di sinilah NER digunakan.

> ✅ Satu lagi contoh ialah [menganalisis kertas penyelidikan perubatan](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Antara perkara utama yang perlu kita cari ialah istilah perubatan tertentu, seperti penyakit dan bahan perubatan. Walaupun sebilangan kecil penyakit mungkin boleh diekstrak menggunakan carian subrentetan, entiti yang lebih rumit seperti sebatian kimia dan nama ubat memerlukan pendekatan yang lebih kompleks.

## NER sebagai Pengelasan Token

Model NER pada asasnya ialah **model pengelasan token**, kerana bagi setiap token input, kita perlu menentukan sama ada token itu tergolong dalam sesuatu entiti atau tidak, dan jika ya - dalam kelas entiti yang mana.

Pertimbangkan tajuk kertas berikut:

**regurgitasi injap trikuspid** dan **litium karbonat** **ketoksikan** pada bayi yang baru lahir.

Entiti di sini ialah:

* Regurgitasi injap trikuspid ialah penyakit (`DIS`)
* Litium karbonat ialah bahan kimia (`CHEM`)
* Ketoksikan juga ialah penyakit (`DIS`)

Perhatikan bahawa sesuatu entiti boleh merangkumi beberapa token. Seperti dalam kes ini, kita juga perlu membezakan antara dua entiti berturutan. Oleh itu, lazimnya dua kelas digunakan bagi setiap entiti - satu untuk menandakan token pertama entiti (awalan `B-` sering digunakan untuk **b**ermula), dan satu lagi untuk menandakan sambungan entiti (`I-`, bagi **i**token dalaman). Kita juga menggunakan `O` sebagai kelas untuk mewakili semua token **l**ain. Penandaan token sedemikian dipanggil [penandaan BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (atau IOB). Apabila ditandakan, tajuk kita akan kelihatan seperti ini:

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

Awalan `B-` membolehkan kita memisahkan dua entiti daripada jenis yang sama yang bersebelahan, kerana setiap tag baharu sentiasa memulakan entiti baharu. Mari lihat contoh umum yang menggunakan entiti orang `B-` , organisasi (`PER`)dan lokasi (`ORG`) serta (`LOC`) entiti:

Token | Tag | Komen
------|-----|--------
Angela | B-PER | entiti orang baharu bermula di sini
Merkel | I-PER | ...dan bersambung
visited | O | bukan sebahagian daripada mana-mana entiti
the | O |
United | B-ORG | entiti organisasi baharu bermula di sini
Nations | I-ORG | ...dan bersambung
in | O |
New | B-LOC | entiti lokasi baharu bermula di sini
York | I-LOC | ...dan bersambung
. | O |

Menukar tag kembali kepada entiti ialah gelung yang mudah: mulakan entiti baharu pada setiap `B-X`, sambungkannya pada setiap `I-X` yang mempunyai jenis yang sama, dan tamatkan pada `O` (atau pada entiti seterusnya). Model mungkin menghasilkan tag terasing `I-X`: tag dalaman tanpa entiti terdahulu daripada jenis tersebut. Seperti penilaian lalai `seqeval`milik, kita menganggapnya sebagai permulaan entiti baharu, termasuk apabila jenis entiti berubah:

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

Memanggilnya pada jadual di atas mengembalikan `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Untuk `["met", "Angela", "Merkel", "."]` dengan tag `O I-PER I-PER O`, penyahkod mengembalikan `[("PER", "Angela Merkel")]`. Berbanding tag emas, `O B-PER I-PER O`, `seqeval` memberikan F1 = 1.0: entiti yang dikembalikan dan entiti yang dinilai sepadan. Jika `I-ORG` menyusul `I-PER`, ia memulakan organisasi dan bukannya menyambung entiti orang.

Skema yang diterangkan di atas kadangkala dipanggil IOB2. Anda juga mungkin menemui *IOB1* (yang `B-` menggunakan) hanya untuk memisahkan dua entiti bersebelahan daripada jenis yang sama *dan* (BIOES `E-` yang menambah **e**untuk penghujung entiti dan `S-` s **untuk entiti**satu token). Idea asasnya sama; cuma pastikan anda menggunakan satu skema secara konsisten untuk latihan dan penilaian.

Memandangkan kita perlu membina pemetaan satu dengan satu antara token dengan kelas, kita boleh melatih model rangkaian neural **banyak-ke-banyak** paling kanan daripada gambar ini:

![Imej yang menunjukkan corak rangkaian neural berulang yang lazim.](../../../../../translated_images/ms/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Imej daripada [catatan blog ini](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) oleh [Andrej Karpathy](http://karpathy.github.io/). Model pengelasan token NER sepadan dengan seni bina rangkaian yang paling kanan dalam gambar ini.*

## Melatih model NER

Memandangkan model NER pada asasnya ialah model pengelasan token, kita boleh menggunakan RNN yang sudah biasa kita gunakan untuk tugas ini. Dalam kes ini, setiap blok rangkaian berulang mengembalikan ID tag. Buku nota [TensorFlow](NER-TF.ipynb) menunjukkan cara melatih LSTM untuk pengelasan token.

### Penalaan halus transformer pralatih

LSTM ialah titik permulaan yang baik, tetapi dalam amalan kebanyakan sistem NER moden memperhalus transformer pralatih seperti [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (lihat [pelajaran terdahulu](../18-Transformers/README.md)). Model pralatih sudah pun “mengetahui” banyak perkara tentang bahasa tersebut, jadi set data berlabel yang agak kecil dan jumlah latihan yang sederhana sudah mencukupi. Langkahnya:

1. Ambil model pralatih dan letakkan lapisan pengelasan kecil di atas vektor output bagi **setiap** token (dalam pustaka [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) ini ialah `AutoModelForTokenClassification`). Bilangan kelas output ialah `2 * (number of entity types) + 1`: satu kelas `B-` dan satu kelas `I-` bagi setiap jenis entiti, serta kelas `O`.
2. Tukarkan set data anda kepada perkataan dengan tag BIO dan tokenisasikannya menggunakan tokenizer model pralatih (huraian lanjut dalam bahagian seterusnya).
3. Latih dengan kehilangan entropi silang biasa yang dikira bagi setiap token, menggunakan kadar pembelajaran yang kecil (sekitar `2e-5` hingga `5e-5`) untuk beberapa epoch.
4. Nilai model menggunakan metrik pada peringkat entiti (lihat di bawah) pada set yang diketepikan, dan jalankannya pada ayat anda sendiri.

### Token subperkataan dan penjajaran label

Terdapat satu kerumitan praktikal. Model transformer tidak berfungsi dengan perkataan penuh, tetapi dengan **token subperkataan**: perkataan yang jarang ditemui dipecahkan kepada beberapa bahagian, dan token khas seperti `[CLS]` dan `[SEP]` ditambahkan pada ayat. Akibatnya, bilangan token tidak lagi sepadan dengan bilangan tag pada peringkat perkataan! Contohnya, tokenizer BERT umum memecahkan perkataan `Tricuspid` kepada `Tri`, `##cus` dan `##pid` (awalan `##` menandakan sambungan sesuatu perkataan), jadi kita perlu menentukan tindakan terhadap satu tag `B-DIS` yang dikaitkan dengan perkataan itu.

Tokenizer membantu kita dalam hal ini: ia boleh memberitahu perkataan asal bagi setiap token (`word_ids()` dalam tokenizer Hugging Face). Strategi yang paling lazim ialah:

* berikan label perkataan kepada **token subperkataan** pertama;
* berikan nilai khas `-100` kepada semua token lain (token khas dan bahagian sambungan). Inilah nilai yang diabaikan secara lalai oleh kehilangan entropi silang PyTorch, jadi kedudukan ini tidak menyumbang kepada kehilangan latihan dan dilangkau semasa penilaian.

Token | Perkataan | Label yang digunakan untuk latihan
------|------|------------------------
[CLS] | *(khas)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(khas)* | -100

Pilihan lain ialah melabelkan semua bahagian perkataan, dengan menukar `B-DIS` kepada `I-DIS` bagi bahagian sambungan. Apa jua pilihan anda, pada masa membuat ramalan, baca tag subperkataan pertama sebagai tag bagi keseluruhan perkataan. Buku nota [contoh](NER-PyTorch.ipynb) menunjukkan cara melaksanakan penjajaran ini dalam amalan.

## Menilai model NER

Bagaimanakah kita tahu sama ada model NER itu bagus? Idea pertama ialah mengukur **ketepatan token**: iaitu peratusan token dengan tag yang betul. Malangnya, angka ini amat mengelirukan kerana dalam kebanyakan teks, sebahagian besar token ialah `O` (dalam set data CoNLL-2003 yang popular, jumlahnya melebihi 80%). “Model” yang sentiasa mengeluarkan `O` akan mendapat ketepatan yang tinggi tanpa mengesan satu entiti pun!

Perkara yang benar-benar kita ambil berat ialah sama ada kita menemui **entiti yang lengkap**. Dalam **penilaian** pada peringkat entiti, entiti yang diramal hanya dikira betul jika kedua-dua sempadannya *dan* jenisnya sepadan tepat dengan entiti (emas) . Kemudian kita boleh mengira:

* **Positif benar (TP)**: entiti ramalan yang sepadan tepat dengan entiti emas;
* **Positif palsu (FP)**: entiti ramalan yang tidak sepadan dengan mana-mana entiti emas;
* **Negatif palsu (FN)**: entiti emas yang terlepas daripada model.

Daripada nilai ini, kita mengira **ketepatan** = TP / (TP + FP) (berapa banyak entiti yang ditemui adalah betul), **dapatan semula** = TP / (TP + FN) (berapa banyak entiti sebenar yang ditemui), dan **F1**, iaitu min harmonik kedua-duanya: 2 * ketepatan * × dapatan semula / (ketepatan + dapatan semula).

Mari lihat cara ini berfungsi pada ayat pendek:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Emas | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Ramalan | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Model mendapat 7 daripada 9 token dengan betul (ketepatan token 78%). Entiti emas ialah `Barack Obama` (PER), `Honolulu` (LOC) dan `Hawaii` (LOC). Model menemui `Obama` (PER), `Honolulu` dan `Hawaii`. Hanya dua yang terakhir sepadan tepat, jadi TP = 2, FP = 1 (`Obama`, sempadan salah), FN = 1 (`Barack Obama`), dan ketepatan = dapatan semula = F1 = 2/3 ≈ 0.67. Kesilapan kecil pada sempadan dikira sebagai kegagalan sepenuhnya, sebab itulah skor peringkat entiti biasanya lebih rendah daripada ketepatan token - dan jauh lebih jujur.

Anda tidak perlu melaksanakannya sendiri: pustaka [`seqeval`](https://github.com/chakki-works/seqeval) mengira ketepatan, dapatan semula dan F1 pada peringkat entiti daripada senarai tag BIO, mengikut jenis entiti dan secara keseluruhan:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Jika anda mempunyai beberapa jenis entiti, anda boleh mempuratakan skor mengikut jenis dengan cara yang berbeza (*mikro* purata mengira semua entiti secara bersama; *makro* purata memberikan pemberat yang sama kepada setiap jenis). Yang manakah akan anda pilih jika satu jenis entiti yang jarang ditemui amat penting untuk aplikasi anda?

## ✍️ Buku Nota Contoh: NER

Teruskan pembelajaran anda dalam buku nota berikut:

* [NER dengan TensorFlow](NER-TF.ipynb)
* [Pengecaman entiti bernama (NER) dengan PyTorch dan Transformers](NER-PyTorch.ipynb) - penalaan halus transformer pralatih yang kecil (DistilBERT) pada subset CoNLL-2003

Untuk buku nota PyTorch, gunakan Python 3.11 atau 3.12 dalam persekitaran berasingan daripada pelajaran TensorFlow. Dari folder ini, cipta persekitaran dengan `python -m venv .venv` (semak `python --version` dahulu). Pasang pakej pelajaran menggunakan arahan untuk sistem pengendalian anda:

| Sistem pengendalian | Arahan pemasangan |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS atau Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Buka buku nota dalam VS Code atau pemasangan Jupyter sedia ada anda dan pilih kernel bagi `.venv` persekitaran ini. Kekalkan direktori kerja buku nota dalam folder pelajaran ini. Sel pertama buku nota juga menjalankan `%pip install -r requirements.txt`; tiada pemasangan tersembunyi yang versinya tidak dikunci. Akses Internet diperlukan untuk muat turun awal pakej, set data dan model. Eksperimen lalai menggunakan 2,000 ayat latihan selama 3 epoch dan masing-masing 500 ayat untuk pengesahan dan pengujian.

Pelajaran ini menetapkan NumPy 2 dan PyArrow bersama-sama kerana wheel PyArrow semasa memerlukan NumPy 2. Jangan pasang susunan ini di atas persekitaran Gensim kursus, yang memerlukan NumPy 1.

**EXECUTED-FULL, 2026-12-12:** kesemua 17 sel kod berjalan dengan tetapan lalai dalam Linux Docker pada CPU, menggunakan Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 dan PyArrow 26.0.1. Buku nota mengambil masa 630.29 saat (kira-kira 10.5 minit), dengan dua utas pengiraan dan had kontena empat CPU. Ketepatan entiti pengesahan/ingatan/F1 ialah 0.860/0.868/0.864; F1 entiti ujian ialah 0.829. Ketepatan token pengesahan ialah 97.7%, berbanding 83.6% jika sentiasa meramalkan `O`. Ini ialah hasil daripada satu larian dengan seed tertentu, bukannya skor yang dijamin atau penanda aras perkakasan. Contoh ayat tersuai masih tersalah mengelaskan `Eiffel Tower` sebagai organisasi.

Dari akar repositori, jalankan ujian regresi penyahkod dengan `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** keempat-empat ujian lulus dalam persekitaran yang sama, dengan menyemak kedua-dua petikan kod pelajaran ini dan buku nota berbanding `seqeval`. Untuk mengulang keseluruhan buku nota dengan salinan yang telah dilaksanakan dan laporan JSON, gunakan [rangka uji buku nota](../../../etc/notebook-tests/README.md); kebergantungan pelaksanaannya berasingan daripada keperluan pelajaran ini. Latihan natif pada Windows, macOS dan GPU **TIDAK DIJALANKAN**: semakan ini hanya menggunakan CPU Linux Docker. Buku nota TensorFlow dan varian cabaran pilihan tidak diubah atau dijalankan semula.

**Semakan model pemberat terbuka, 2026-12-12.** Model dan tokenizer kedua-duanya dimuatkan `distilbert/distilbert-base-cased` pada semakan `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, menggunakan pemberat safetensors. Kad model [penerbit yang ditetapkan versinya](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) dan [dokumentasi Transformers semasa](https://huggingface.co/docs/transformers/model_doc/distilbert) menyatakan sokongan pengelasan token. Penerbit tidak memberikan tarikh penamatan atau penarikan, jadi tarikh kitar hayat dan ketersediaan enam bulan **TIDAK DISAHKAN**. Ini latihan setempat, bukannya kelulusan kitar hayat model yang dihoskan. Set data juga ditetapkan pada semakan `3a0c0677d3177b6122fceed3239dda7a5de6a514`; semak [kad set data dan lesen](https://huggingface.co/datasets/tomaarsen/conll2003) sebelum kegunaan lain.

> **Set data.** `NER-TF.ipynb` digunakan untuk latihan daripada Kaggle [Korpus Beranotasi untuk Pengecaman Entiti Bernama](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Fail itu `ner_dataset.csv` tiada dalam repositori ini: muat turunnya daripada Kaggle dan letakkannya di sebelah buku nota sebelum anda menjalankannya.

## Kesimpulan

Model NER ialah model **pengelasan token**, yang bermaksud ia boleh digunakan untuk melaksanakan pengelasan token. Ini ialah tugas yang sangat lazim dalam NLP, yang membantu mengenal pasti entiti tertentu dalam teks termasuk tempat, nama, tarikh dan banyak lagi.

## 🚀 Cabaran

Selesaikan tugasan yang dipautkan di bawah untuk melatih model pengecaman entiti bernama bagi istilah perubatan, kemudian cubakannya pada set data yang berbeza.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Ulasan & Pembelajaran Kendiri

Baca blog [Keberkesanan Luar Biasa Rangkaian Neural Berulang](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) dan ikuti bahagian Bacaan Lanjut dalam artikel itu untuk mendalami pengetahuan anda.

## [Tugasan](lab/README.md)

Dalam tugasan untuk pelajaran ini, anda perlu melatih model pengecaman entiti perubatan. Anda boleh bermula dengan melatih model LSTM seperti yang diterangkan dalam pelajaran ini, kemudian teruskan dengan menggunakan model transformer BERT. Baca [arahan](lab/README.md) untuk mendapatkan semua butirannya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->