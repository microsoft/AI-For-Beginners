# Pemrosesan Bahasa Alami

![Ringkasan tugas NLP dalam sebuah doodle](../../../../translated_images/id/ai-nlp.b22dcb8ca4707cea.webp)

Di bagian ini, kita akan berfokus pada penggunaan Jaringan Saraf untuk menangani tugas-tugas terkait **Pemrosesan Bahasa Alami (NLP)**. Ada banyak masalah NLP yang ingin kita agar dapat diselesaikan oleh komputer:

* **Klasifikasi teks** adalah masalah klasifikasi umum yang berkaitan dengan rangkaian teks. Contohnya termasuk mengklasifikasikan pesan email sebagai spam atau bukan spam, atau mengategorikan artikel sebagai olahraga, bisnis, politik, dan sebagainya. Selain itu, saat mengembangkan chatbot, kita sering perlu memahami maksud pengguna -- dalam hal ini kita menangani **klasifikasi maksud**. Sering kali, dalam klasifikasi maksud kita perlu menangani banyak kategori.
* **Analisis sentimen** mengidentifikasi sentimen suatu teks. Ini bisa menjadi tugas klasifikasi (misalnya, positif atau negatif) atau tugas regresi (memprediksi skor kontinu). Dalam **analisis sentimen berbasis aspek** (ABSA), kita mengaitkan sentimen dengan berbagai aspek, misalnya: *Di restoran ini, saya menyukai masakannya, tetapi suasananya buruk sekali*.
* **Pengenalan Entitas Bernama** (NER) mengacu pada masalah mengekstrak entitas tertentu dari teks. Misalnya, kita mungkin perlu memahami bahwa dalam frasa *Saya harus terbang ke Paris besok* kata *besok* merujuk pada DATE, dan *Paris* adalah LOCATION.  
* **Ekstraksi kata kunci** mirip dengan NER, tetapi kita perlu mengekstrak kata-kata yang penting bagi makna kalimat secara otomatis, tanpa pelatihan awal untuk jenis entitas tertentu.
* **Pengelompokan teks** dapat berguna saat kita ingin mengelompokkan kalimat-kalimat serupa, misalnya permintaan serupa dalam percakapan dukungan teknis.
* **Penjawaban pertanyaan** mengacu pada kemampuan model untuk menjawab pertanyaan tertentu. Model menerima bagian teks dan pertanyaan sebagai masukan, lalu harus menunjukkan bagian dalam teks yang memuat jawaban atas pertanyaan tersebut (atau, terkadang, menghasilkan teks jawaban).
* **Pembuatan Teks** adalah kemampuan model untuk menghasilkan teks baru. Ini dapat dianggap sebagai tugas klasifikasi yang memprediksi huruf berikutnya/kata berdasarkan suatu *prompt teks*. Model pembuatan teks tingkat lanjut, yang dikenal sebagai model bahasa besar (keluarga GPT adalah salah satu contohnya, lihat [pelajaran 20](./20-LangModels/README.md)), mampu menyelesaikan tugas NLP lainnya seperti klasifikasi menggunakan teknik yang disebut [pemrograman prompt](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) atau [rekayasa prompt](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Perangkuman teks** adalah teknik yang digunakan saat kita ingin komputer "membaca" teks panjang dan merangkumnya dalam beberapa kalimat.
* **Penerjemahan mesin** dapat dipandang sebagai gabungan pemahaman teks dalam satu bahasa dan pembuatan teks dalam bahasa lain.

Pada awalnya, sebagian besar tugas NLP diselesaikan menggunakan metode tradisional seperti tata bahasa. Misalnya, dalam penerjemahan mesin, parser digunakan untuk mengubah kalimat awal menjadi pohon sintaksis, lalu struktur semantik tingkat lebih tinggi diekstrak untuk merepresentasikan makna kalimat. Berdasarkan makna tersebut dan tata bahasa bahasa sasaran, hasilnya kemudian dihasilkan. Saat ini, banyak tugas NLP dapat diselesaikan dengan lebih efektif menggunakan jaringan saraf.

> Banyak metode NLP klasik diimplementasikan dalam [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) pustaka Python. Tersedia [Buku NLTK](https://www.nltk.org/book/) yang bagus secara daring dan membahas cara menyelesaikan berbagai tugas NLP menggunakan NLTK.

Dalam kursus ini, kita akan lebih banyak berfokus pada penggunaan Jaringan Saraf untuk NLP, dan menggunakan NLTK bila diperlukan.

Kita telah mempelajari penggunaan jaringan saraf untuk menangani data tabular dan gambar. Perbedaan utama antara jenis data tersebut dan teks adalah bahwa teks merupakan rangkaian dengan panjang yang bervariasi, sedangkan ukuran masukan untuk gambar diketahui sebelumnya. Jaringan konvolusional dapat mengekstrak pola dari data masukan, tetapi pola dalam teks lebih kompleks. Misalnya, negasi dapat dipisahkan dari subjek oleh sejumlah kata yang tidak tentu (mis. *Saya tidak suka jeruk*, vs. *Saya tidak suka jeruk besar berwarna-warni yang lezat itu*), dan kalimat itu tetap harus ditafsirkan sebagai satu pola. Jadi, untuk menangani bahasa, kita perlu memperkenalkan jenis jaringan saraf baru, seperti *jaringan rekuren* dan *transformer*.

## Instal Pustaka

persyaratan PyTorch (`requirements-pytorch.txt`) dan persyaratan TensorFlow (`requirements-tf.txt`) telah diperbarui untuk notebook saat ini. Secara khusus:

* Notebook PyTorch tidak lagi menggunakan `torchtext`, yang [pengembangannya telah dihentikan](https://docs.pytorch.org/text/stable/). Notebook tersebut memuat data dan membangun kosakata menggunakan `nlpdata.py` helper kecil di setiap folder pelajaran, dan vektor GloVe di notebook embeddings berasal dari `gensim.downloader`.
* Notebook TensorFlow menggunakan Keras 3 dengan versi yang ditetapkan dalam [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Berkas ini tidak mencantumkan Hugging Face Transformers: [Transformers v5 menghapus backend TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), sehingga notebook transformer TensorFlow membangun blok transformernya sendiri dan tidak melakukan fine-tuning pada model BERT Hugging Face; gunakan notebook PyTorch untuk itu.
* `tensorflow_text` tidak memiliki wheel untuk Windows, sehingga hanya dipasang di Linux dan macOS. Tidak ada notebook TensorFlow yang memerlukannya.
* `tensorflow-datasets` mengimpor `importlib_resources` tetapi hanya mencantumkannya untuk Python versi di bawah 3.9, sehingga berkas ini maupun persyaratan kursus mencantumkannya. Keduanya juga menetapkan PyArrow 25.0.0 untuk mempertahankan kompatibilitas dengan lingkungan NumPy 1.26 kursus. Persyaratan di direktori root kini menggunakan keluarga TensorFlow 2.21 yang sama; lingkungan TensorFlow 2.17 yang lebih lama dapat mengalami konflik protobuf (lihat [troubleshoot.md](../../troubleshoot.md)).
* Notebook pengenalan entitas bernama TensorFlow memerlukan `ner_dataset.csv` berkas dari [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), yang harus Anda unduh ke folder notebook.

Gunakan lingkungan terisolasi dan periksa dependensi untuk notebook yang Anda pilih. Kedua framework memiliki persyaratan yang terpisah.

**DIEKSEKUSI-LENGKAP:** Persyaratan TensorFlow saat ini dipasang bersama persyaratan kursus dan Binder di Docker Linux dengan Python 3.11.18 dan 3.12.16, NumPy 1.26.4, serta SciPy 1.13.1. Dari direktori root repositori, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` berhasil melewati semua delapan pemeriksaan offline, termasuk persiapan himpunan data, tokenisasi, pelatihan, dan penyimpanan model.

**DIEKSEKUSI-UJI-SINGKAT:** Versi persyaratan sebelumnya dipasang pada Python 3.13. Enam notebook TensorFlow Datasets dan tujuh notebook PyTorch berhasil menjalankan enam sel kode pertama.

**TIDAK DIJALANKAN:** Notebook NLP tidak dijalankan ulang secara menyeluruh pada stack yang diperbarui. Beberapa notebook mengunduh himpunan data atau model pralatih (notebook embeddings mengunduh sekitar 1,7 GB), yang mungkin memerlukan ruang disk dan akses jaringan yang cukup besar.

> Anda dapat mencoba NLP dengan TensorFlow di [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Catatan tentang kode helper PyTorch

Helper PyTorch menggunakan indeks 0 untuk padding dan indeks 1 untuk kata yang tidak dikenal dalam kosakata himpunan datanya. Saat menggunakan kosakata eksternal tanpa `<unk>`, berikan `unk` indeks ke `encode` dan pastikan model memiliki baris embedding yang sesuai. Loss epoch yang dilaporkan adalah rata-rata tertimbang sampel dari loss skalar tiap batch; loss dengan reduksi sum dibagi dengan jumlah contoh.

## Peringatan GPU

Di bagian ini, dalam beberapa contoh kita akan melatih model yang cukup besar.
* **Gunakan Komputer dengan GPU**: Sebaiknya jalankan notebook Anda di komputer yang dilengkapi GPU untuk mengurangi waktu tunggu saat bekerja dengan model besar.
* **Batasan Memori GPU**: Menjalankan program di GPU dapat menyebabkan memori GPU habis, terutama saat melatih model besar.
* **Penggunaan Memori GPU**: Jumlah memori GPU yang digunakan selama pelatihan bergantung pada berbagai faktor, termasuk ukuran minibatch.
* **Perkecil Ukuran Minibatch**: Jika mengalami masalah memori GPU, pertimbangkan untuk mengurangi ukuran minibatch dalam kode sebagai solusi yang mungkin.
* **Pelepasan Memori GPU TensorFlow**: Versi TensorFlow yang lebih lama mungkin tidak melepaskan memori GPU dengan benar saat melatih beberapa model dalam satu kernel Python. Untuk mengelola penggunaan memori GPU secara efektif, Anda dapat mengatur TensorFlow agar mengalokasikan memori GPU hanya sesuai kebutuhan.
* **Penyertaan Kode**: Agar TensorFlow hanya menambah alokasi memori GPU saat diperlukan, sertakan kode berikut dalam notebook Anda:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Jika Anda tertarik mempelajari NLP dari sudut pandang ML klasik, kunjungi [rangkaian pelajaran ini](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Di Bagian Ini
Di bagian ini kita akan mempelajari:

* [Merepresentasikan teks sebagai tensor](13-TextRep/README.md)
* [Embedding Kata](14-Embeddings/README.md)
* [Pemodelan Bahasa](15-LanguageModeling/README.md)
* [Jaringan Saraf Rekuren](16-RNN/README.md)
* [Jaringan Generatif](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)
* [Pengenalan Entitas Bernama](19-NER/README.md)
* [Model Bahasa Besar Pralatih](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->