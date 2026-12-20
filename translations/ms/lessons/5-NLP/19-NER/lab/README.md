# NER

Tugasan Makmal daripada [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugasan

Dalam makmal ini, anda perlu melatih model pengecaman entiti bernama untuk istilah perubatan.

## Set Data

Untuk melatih model NER, kita memerlukan set data berlabel yang sesuai dengan entiti perubatan. [set data BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) mengandungi entiti penyakit dan bahan kimia berlabel daripada lebih 1500 makalah. Anda boleh memuat turun set data itu selepas mendaftar di laman web mereka.

Set Data BC5CDR kelihatan seperti ini:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Dalam set data ini, dua baris pertama mengandungi tajuk dan abstrak makalah, kemudian diikuti entiti individu berserta kedudukan permulaan dan penghujungnya dalam blok tajuk+abstrak. Selain jenis entiti, anda juga mendapat ID ontologi entiti ini dalam sesuatu ontologi perubatan.

Anda perlu menulis kod Python untuk menukarkannya kepada pengekodan BIO.

## Rangkaian

Percubaan pertama untuk melakukan NER boleh dibuat dengan menggunakan rangkaian LSTM, seperti dalam contoh yang anda lihat semasa pelajaran. Walau bagaimanapun, dalam tugasan NLP, [seni bina transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), dan khususnya [model bahasa BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) menunjukkan hasil yang jauh lebih baik. Model BERT pralatih memahami struktur umum bahasa dan boleh ditala halus untuk tugasan tertentu dengan set data dan kos pengiraan yang agak kecil.

Memandangkan kita bercadang untuk menggunakan NER dalam bidang perubatan, adalah wajar untuk menggunakan model BERT yang dilatih menggunakan teks perubatan. Microsoft Research telah mengeluarkan model pralatih yang dipanggil [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (yang sebelum ini dinamakan *PubMedBERT*; lihat [penerbitan](https://arxiv.org/abs/2007.15779)). Model ini dipralatih dari awal menggunakan abstrak daripada repositori [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

Piawaian *de facto* untuk melatih model transformer ialah pustaka [Hugging Face Transformers](https://huggingface.co/) . Pustaka ini juga mengandungi repositori model pralatih yang diselenggara oleh komuniti, termasuk BiomedBERT. Untuk memuatkan dan menggunakan model ini, kita hanya memerlukan beberapa baris kod:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Ini memberikan kita `model` itu sendiri, yang dibina untuk tugasan pengelasan token menggunakan `classes` bilangan kelas, serta objek `tokenizer` yang boleh memisahkan teks input kepada token. Anda perlu menukar set data kepada format BIO dengan mengambil kira tokenisasi BiomedBERT. Anda boleh menggunakan [sedikit kod Python ini](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) sebagai inspirasi.

## Inti pati

Tugasan ini sangat hampir dengan tugasan sebenar yang mungkin anda hadapi jika ingin mendapatkan lebih banyak cerapan daripada sejumlah besar teks bahasa semula jadi. Dalam kes kita, kita boleh menggunakan model terlatih kita pada [set data makalah berkaitan COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) dan melihat cerapan yang dapat kita peroleh. [Hantaran blog ini](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) dan [makalah ini](https://www.mdpi.com/2504-2289/6/1/4) menghuraikan penyelidikan yang boleh dilakukan terhadap korpus makalah ini dengan menggunakan NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->