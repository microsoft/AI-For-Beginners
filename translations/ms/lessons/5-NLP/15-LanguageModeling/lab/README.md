# Melatih Model Skip-Gram

Tugasan Makmal daripada [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugasan

Dalam makmal ini, anda akan dicabar untuk melatih model Word2Vec menggunakan teknik Skip-Gram. Latih rangkaian dengan embedding untuk meramal perkataan bersebelahan dalam tetingkap Skip-Gram selebar $N$-token. Anda boleh menggunakan [kod daripada pelajaran ini](../CBoW-TF.ipynb), dan mengubah suainya sedikit.

## Set Data

Anda boleh menggunakan mana-mana buku. Anda boleh menemukan banyak teks percuma di [Project Gutenberg](https://www.gutenberg.org/), sebagai contoh, berikut ialah pautan terus ke [Pengembaraan Alice di Alam Ajaib](https://www.gutenberg.org/files/11/11-0.txt)) karya Lewis Carroll. Atau, anda boleh menggunakan karya Shakespeare, yang boleh diperoleh dengan menggunakan kod berikut:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Teroka!

Jika anda mempunyai masa dan ingin mendalami perkara ini, cuba teroka beberapa perkara:

* Bagaimanakah saiz embedding mempengaruhi hasil?
* Bagaimanakah gaya teks yang berbeza mempengaruhi hasil?
* Pilih beberapa jenis perkataan yang sangat berbeza berserta sinonimnya, dapatkan perwakilan vektornya, gunakan PCA untuk mengurangkan dimensinya kepada 2, kemudian plotkannya dalam ruang 2D. Adakah anda melihat sebarang corak?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->