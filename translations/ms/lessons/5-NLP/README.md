# Pemprosesan Bahasa Semula Jadi

![Ringkasan tugasan NLP dalam ilustrasi](../../../../translated_images/ms/ai-nlp.b22dcb8ca4707cea.webp)

Dalam bahagian ini, kita akan menumpukan perhatian pada penggunaan Rangkaian Neural untuk menangani tugasan yang berkaitan dengan **Pemprosesan Bahasa Semula Jadi (NLP)**. Terdapat banyak masalah NLP yang kita mahu komputer dapat selesaikan:

* **Pengelasan teks** ialah masalah pengelasan biasa yang berkaitan dengan jujukan teks. Contohnya termasuk mengelaskan mesej e-mel sebagai spam atau bukan spam, atau mengkategorikan artikel sebagai sukan, perniagaan, politik dan sebagainya. Selain itu, semasa membangunkan bot sembang, kita sering perlu memahami maksud yang ingin disampaikan oleh pengguna -- dalam hal ini, kita berhadapan dengan **pengelasan niat**. Dalam pengelasan niat, kita sering perlu mengendalikan banyak kategori.
* **Analisis sentimen** mengenal pasti sentimen sesuatu teks. Ini boleh menjadi tugasan pengelasan (contohnya, positif atau negatif) atau tugasan regresi (meramalkan skor berterusan). Dalam **analisis sentimen berasaskan aspek** (ABSA), kita mengaitkan sentimen dengan aspek yang berbeza, contohnya: *Di restoran ini, saya suka masakannya, tetapi suasananya teruk*.
* **Pengecaman Entiti Bernama** (NER) merujuk kepada masalah mengekstrak entiti tertentu daripada teks. Contohnya, kita mungkin perlu memahami bahawa dalam frasa *Saya perlu terbang ke Paris esok* perkataan *esok* merujuk kepada DATE, manakala *Paris* ialah LOCATION.  
* **Pengekstrakan kata kunci** serupa dengan NER, tetapi kita perlu mengekstrak perkataan yang penting kepada makna ayat secara automatik, tanpa latihan awal untuk jenis entiti tertentu.
* **Pengelompokan teks** berguna apabila kita mahu mengumpulkan ayat yang serupa, contohnya permintaan yang serupa dalam perbualan sokongan teknikal.
* **Penjawab soalan** merujuk kepada keupayaan model menjawab soalan tertentu. Model menerima petikan teks dan soalan sebagai input, lalu perlu menunjukkan bahagian dalam teks yang mengandungi jawapan kepada soalan tersebut (atau kadangkala menjana teks jawapan).
* **Penjanaan Teks** ialah keupayaan model untuk menjana teks baharu. Ia boleh dianggap sebagai tugasan pengelasan yang meramalkan huruf seterusnya/perkataan berdasarkan sesuatu *prompt teks*. Model penjanaan teks lanjutan, yang dikenali sebagai model bahasa besar (keluarga GPT ialah satu contoh, lihat [pelajaran 20](./20-LangModels/README.md)), mampu menyelesaikan tugasan NLP lain seperti pengelasan menggunakan teknik yang dipanggil [pengaturcaraan prompt](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) atau [kejuruteraan prompt](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Peringkasan teks** ialah teknik yang digunakan apabila kita mahu komputer “membaca” teks yang panjang dan meringkaskannya dalam beberapa ayat.
* **Terjemahan mesin** boleh dianggap sebagai gabungan pemahaman teks dalam satu bahasa dengan penjanaan teks dalam bahasa yang lain.

Pada mulanya, kebanyakan tugasan NLP diselesaikan menggunakan kaedah tradisional seperti tatabahasa. Contohnya, dalam terjemahan mesin, penghurai digunakan untuk menukarkan ayat asal kepada pepohon sintaks, kemudian struktur semantik peringkat lebih tinggi diekstrak untuk mewakili makna ayat. Berdasarkan makna ini dan tatabahasa bahasa sasaran, hasil terjemahan dijana. Pada masa kini, banyak tugasan NLP dapat diselesaikan dengan lebih berkesan menggunakan rangkaian neural.

> Banyak kaedah NLP klasik dilaksanakan dalam [Toolkit Pemprosesan Bahasa Semula Jadi (NLTK)](https://www.nltk.org) pustaka Python. Terdapat [Buku NLTK](https://www.nltk.org/book/) yang hebat dan tersedia dalam talian, yang menerangkan cara pelbagai tugasan NLP boleh diselesaikan menggunakan NLTK.

Dalam kursus ini, kita akan menumpukan perhatian terutamanya pada penggunaan Rangkaian Neural untuk NLP, dan akan menggunakan NLTK apabila perlu.

Kita telah pun mempelajari penggunaan rangkaian neural untuk mengendalikan data berjadual dan imej. Perbezaan utama antara jenis data tersebut dengan teks ialah teks merupakan jujukan yang panjangnya berubah-ubah, manakala saiz input bagi imej diketahui lebih awal. Rangkaian konvolusi boleh mengekstrak corak daripada data input, tetapi corak dalam teks lebih kompleks. Contohnya, penafian boleh dipisahkan daripada subjek oleh bilangan perkataan yang tidak tetap (cth. *Saya tidak suka oren*, berbanding *Saya tidak suka oren besar yang berwarna-warni dan enak itu*), namun kedua-duanya masih perlu ditafsirkan sebagai satu corak. Oleh itu, untuk mengendalikan bahasa, kita perlu memperkenalkan jenis rangkaian neural baharu seperti *rangkaian berulang* dan *transformer*.

## Pasang Pustaka

Keperluan PyTorch (`requirements-pytorch.txt`) dan keperluan TensorFlow (`requirements-tf.txt`) telah dikemas kini untuk buku nota semasa. Khususnya:

* Buku nota PyTorch tidak lagi menggunakan `torchtext`, yang [pembangunannya telah dihentikan](https://docs.pytorch.org/text/stable/). Buku nota itu memuatkan data dan membina perbendaharaan kata menggunakan `nlpdata.py` pembantu dalam folder setiap pelajaran, manakala vektor GloVe dalam buku nota embeddings diperoleh daripada `gensim.downloader`.
* Buku nota TensorFlow menggunakan Keras 3 dengan versi yang ditetapkan dalam [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Fail itu tidak menyenaraikan Hugging Face Transformers: [Transformers v5 menggugurkan bahagian belakang TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), jadi buku nota transformer TensorFlow membina blok transformer sendiri dan tidak melatih lanjut model BERT Hugging Face; gunakan buku nota PyTorch untuk tujuan itu.
* `tensorflow_text` tidak mempunyai pakej roda Windows, jadi ia dipasang pada Linux dan macOS sahaja. Tiada buku nota TensorFlow yang memerlukannya.
* `tensorflow-datasets` mengimport `importlib_resources` tetapi mengisytiharkannya hanya untuk Python versi lebih rendah daripada 3.9, jadi fail ini dan keperluan kursus kedua-duanya menyenaraikannya. Kedua-duanya juga menetapkan PyArrow 25.0.0 untuk mengekalkan keserasian dengan persekitaran NumPy 1.26 kursus ini. Keperluan peringkat akar kini menggunakan keluarga TensorFlow 2.21 yang sama; persekitaran TensorFlow 2.17 yang lebih lama mungkin mengalami konflik protobuf (lihat [troubleshoot.md](../../troubleshoot.md)).
* Buku nota pengecaman entiti bernama TensorFlow memerlukan fail `ner_dataset.csv` daripada [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), yang perlu anda muat turun ke dalam folder buku nota.

Gunakan persekitaran terpencil dan semak kebergantungan bagi buku nota yang anda pilih. Kedua-dua rangka kerja mempunyai keperluan yang berasingan.

**DILAKSANAKAN-PENUH:** Keperluan TensorFlow semasa dipasang bersama keperluan kursus dan Binder dalam Docker Linux menggunakan Python 3.11.18 dan 3.12.16, dengan NumPy 1.26.4 dan SciPy 1.13.1. Dari akar repositori, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` berjaya melepasi kesemua lapan pemeriksaan luar talian, termasuk penyediaan set data, penokenan, latihan dan penyimpanan model.

**DILAKSANAKAN-UJIAN RINGKAS:** Versi terdahulu keperluan ini dipasang pada Python 3.13. Enam buku nota TensorFlow Datasets dan tujuh buku nota PyTorch berjaya menjalankan enam sel kod pertama masing-masing.

**TIDAK DIJALANKAN:** Buku nota NLP tidak dijalankan semula sepenuhnya pada susunan perisian yang dikemas kini. Sesetengahnya memuat turun set data atau model pralatih (buku nota embeddings memuat turun kira-kira 1.7 GB), yang mungkin memerlukan ruang cakera dan akses rangkaian yang banyak.

> Anda boleh mencuba NLP dengan TensorFlow di [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Nota tentang kod pembantu PyTorch

Pembantu PyTorch menetapkan indeks 0 untuk padding dan indeks 1 untuk perkataan yang tidak diketahui dalam perbendaharaan kata set data. Apabila menggunakan perbendaharaan kata luaran tanpa `<unk>`, berikan `unk` indeks kepada `encode` dan pastikan model mempunyai baris embeddings yang sepadan. Kehilangan epoch yang dilaporkan ialah purata berwajaran sampel bagi kehilangan skalar kelompok; kehilangan yang dijumlahkan dibahagikan dengan bilangan contoh.

## Amaran GPU

Dalam bahagian ini, sesetengah contoh akan melibatkan latihan model yang agak besar.
* **Gunakan Komputer dengan GPU**: Anda disarankan menjalankan buku nota pada komputer yang dilengkapi GPU untuk mengurangkan masa menunggu semasa bekerja dengan model besar.
* **Had Memori GPU**: Penggunaan GPU boleh menyebabkan memori GPU kehabisan, terutamanya semasa melatih model besar.
* **Penggunaan Memori GPU**: Jumlah memori GPU yang digunakan semasa latihan bergantung pada pelbagai faktor, termasuk saiz kelompok mini.
* **Kurangkan Saiz Kelompok Mini**: Jika anda menghadapi masalah memori GPU, pertimbangkan untuk mengurangkan saiz kelompok mini dalam kod sebagai salah satu penyelesaian.
* **Pembebasan Memori GPU TensorFlow**: Versi TensorFlow yang lebih lama mungkin tidak membebaskan memori GPU dengan betul apabila melatih berbilang model dalam satu kernel Python. Untuk mengurus penggunaan memori GPU dengan berkesan, anda boleh menetapkan TensorFlow supaya memperuntukkan memori GPU hanya apabila diperlukan.
* **Penyertaan Kod**: Untuk menetapkan TensorFlow supaya memperuntukkan memori GPU secara beransur-ansur hanya apabila diperlukan, sertakan kod berikut dalam buku nota anda:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Jika anda berminat mempelajari NLP daripada perspektif ML klasik, lawati [rangkaian pelajaran ini](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Dalam Bahagian Ini
Dalam bahagian ini kita akan mempelajari:

* [Mewakilkan teks sebagai tensor](13-TextRep/README.md)
* [Pembenaman Perkataan](14-Embeddings/README.md)
* [Pemodelan Bahasa](15-LanguageModeling/README.md)
* [Rangkaian Neural Berulang](16-RNN/README.md)
* [Rangkaian Generatif](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)
* [Pengecaman Entiti Bernama](19-NER/README.md)
* [Model Bahasa Besar Pralatih](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->