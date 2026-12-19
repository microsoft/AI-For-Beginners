# Melatih Model Skip-Gram

Tugas Lab dari [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugas

Dalam lab ini, kami menantang Anda untuk melatih model Word2Vec menggunakan teknik Skip-Gram. Latih jaringan dengan embedding untuk memprediksi kata-kata di sekitar dalam jendela Skip-Gram selebar $N$token. Anda dapat menggunakan [kode dari pelajaran ini](../CBoW-TF.ipynb), lalu sedikit memodifikasinya.

## Dataset

Anda boleh menggunakan buku apa pun. Anda dapat menemukan banyak teks gratis di [Project Gutenberg](https://www.gutenberg.org/), misalnya, berikut tautan langsung ke [Alice's Adventures in Wonderland](https://www.gutenberg.org/files/11/11-0.txt)) karya Lewis Carroll. Atau, Anda dapat menggunakan drama Shakespeare, yang bisa Anda dapatkan dengan kode berikut:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Jelajahi!

Jika Anda punya waktu dan ingin mendalami topik ini, cobalah menjelajahi beberapa hal berikut:

* Bagaimana ukuran embedding memengaruhi hasil?
* Bagaimana gaya teks yang berbeda memengaruhi hasil?
* Pilih beberapa jenis kata yang sangat berbeda beserta sinonimnya, dapatkan representasi vektornya, gunakan PCA untuk mengurangi dimensinya menjadi 2, lalu plot dalam ruang 2D. Apakah Anda melihat pola tertentu?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->