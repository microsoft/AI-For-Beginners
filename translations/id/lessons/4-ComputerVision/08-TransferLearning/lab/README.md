# Klasifikasi Hewan Peliharaan Oxford menggunakan Transfer Learning

Tugas Lab dari [Kurikulum AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Tugas

Bayangkan Anda perlu mengembangkan aplikasi untuk penitipan hewan peliharaan guna mengatalogkan semua hewan. Salah satu fitur hebat aplikasi semacam itu adalah kemampuannya menemukan ras secara otomatis dari sebuah foto. Dalam tugas ini, kita akan menggunakan transfer learning untuk mengklasifikasikan gambar hewan peliharaan di dunia nyata dari [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) dataset hewan peliharaan.

## Dataset

Kita akan menggunakan [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pets dataset asli, yang berisi 37 ras anjing dan kucing yang berbeda.

Untuk mengunduh dataset, gunakan cuplikan kode ini:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Memulai Notebook

Mulai lab dengan membuka [OxfordPets.ipynb](OxfordPets.ipynb)

## Kesimpulan

Transfer learning dan jaringan yang telah dilatih sebelumnya memungkinkan kita menyelesaikan masalah klasifikasi gambar di dunia nyata dengan relatif mudah. Namun, jaringan yang telah dilatih sebelumnya bekerja dengan baik pada gambar dengan jenis yang serupa, dan jika kita mulai mengklasifikasikan gambar yang sangat berbeda (misalnya gambar medis), kemungkinan besar kita akan mendapatkan hasil yang jauh lebih buruk.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->