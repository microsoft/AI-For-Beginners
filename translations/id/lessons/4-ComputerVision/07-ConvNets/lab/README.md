# Klasifikasi Wajah Hewan Peliharaan

Tugas Lab dari [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugas

Bayangkan Anda perlu mengembangkan aplikasi untuk tempat penitipan hewan peliharaan guna mengatalogkan semua hewan. Salah satu fitur hebat aplikasi semacam ini adalah kemampuannya menemukan ras hewan secara otomatis dari sebuah foto. Hal ini dapat dilakukan dengan baik menggunakan jaringan saraf.

Anda perlu melatih jaringan saraf konvolusional untuk mengklasifikasikan berbagai ras kucing dan anjing menggunakan **Wajah Hewan Peliharaan** dataset.

## Dataset

Kita akan menggunakan [Dataset Hewan Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/), yang berisi gambar 37 ras anjing dan kucing yang berbeda.

![Dataset yang akan kita gunakan](../../../../../../translated_images/id/data.50b2a9d5484bdbf0.webp)

Untuk mengunduh dataset, gunakan cuplikan kode ini:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Catatan:** Gambar dalam Dataset Hewan Oxford-IIIT disusun berdasarkan nama file (misalnya, `Abyssinian_1.jpg`, `Bengal_2.jpg`). Notebook ini menyertakan kode untuk menyusun gambar-gambar tersebut ke dalam subdirektori khusus ras agar lebih mudah diklasifikasikan.

## Memulai Notebook

Mulai lab dengan membuka [PetFaces.ipynb](PetFaces.ipynb)

## Kesimpulan

Anda telah menyelesaikan masalah klasifikasi gambar yang relatif kompleks dari awal! Jumlah kelasnya cukup banyak, tetapi Anda tetap berhasil mendapatkan akurasi yang cukup baik! Mengukur akurasi top-k juga masuk akal, karena beberapa kelas mudah tertukar, terutama jika perbedaannya tidak jelas bahkan bagi manusia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->