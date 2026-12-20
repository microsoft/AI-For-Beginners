# NER

Tugas Lab dari [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugas

Dalam lab ini, Anda perlu melatih model pengenalan entitas bernama untuk istilah medis.

## Dataset

Untuk melatih model NER, kita memerlukan dataset berlabel dengan entitas medis yang tepat. [dataset BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) berisi entitas penyakit dan bahan kimia berlabel dari lebih dari 1.500 makalah. Anda dapat mengunduh dataset setelah mendaftar di situs web mereka.

Dataset BC5CDR terlihat seperti ini:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Dalam dataset ini, dua baris pertama berisi judul dan abstrak makalah, lalu ada entitas-entitas individual, dengan posisi awal dan akhir di dalam blok judul+abstrak. Selain jenis entitas, Anda juga mendapatkan ID ontologi entitas tersebut dalam suatu ontologi medis.

Anda perlu menulis kode Python untuk mengonversinya menjadi pengodean BIO.

## Jaringan

Upaya pertama untuk melakukan NER dapat dilakukan dengan menggunakan jaringan LSTM, seperti pada contoh yang Anda lihat selama pelajaran. Namun, dalam tugas NLP, [arsitektur transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), dan khususnya [model bahasa BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) menunjukkan hasil yang jauh lebih baik. Model BERT pralatih memahami struktur umum suatu bahasa, dan dapat disempurnakan untuk tugas tertentu dengan dataset dan biaya komputasi yang relatif kecil.

Karena kami berencana menerapkan NER pada skenario medis, masuk akal untuk menggunakan model BERT yang dilatih dengan teks medis. Microsoft Research telah merilis model pralatih bernama [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) ((sebelumnya bernama *PubMedBERT*; lihat [publikasinya](https://arxiv.org/abs/2007.15779)). Model ini dipralatih dari awal menggunakan abstrak dari repositori [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

Yang *secara de facto* menjadi standar untuk melatih model transformer adalah pustaka [Hugging Face Transformers](https://huggingface.co/) . Pustaka ini juga berisi repositori model pralatih yang dikelola komunitas, termasuk BiomedBERT. Untuk memuat dan menggunakan model ini, kita hanya memerlukan beberapa baris kode:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Ini memberi kita `model` itu sendiri, yang dibuat untuk tugas klasifikasi token menggunakan `classes` jumlah kelas, serta objek `tokenizer` yang dapat membagi teks masukan menjadi token. Anda perlu mengonversi dataset ke format BIO dengan mempertimbangkan tokenisasi BiomedBERT. Anda dapat menggunakan [potongan kode Python ini](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) sebagai inspirasi.

## Kesimpulan

Tugas ini sangat mirip dengan tugas sebenarnya yang mungkin akan Anda hadapi jika ingin mendapatkan wawasan lebih banyak dari teks bahasa alami dalam jumlah besar. Dalam kasus kita, kita dapat menerapkan model yang telah dilatih pada [dataset makalah terkait COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) dan melihat wawasan apa yang dapat kita peroleh. [Tulisan blog ini](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) dan [makalah ini](https://www.mdpi.com/2504-2289/6/1/4) menguraikan penelitian yang dapat dilakukan pada korpus makalah ini menggunakan NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->