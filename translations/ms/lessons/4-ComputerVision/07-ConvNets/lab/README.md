# Pengelasan Wajah Haiwan Peliharaan

Tugasan Makmal daripada [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugasan

Bayangkan anda perlu membangunkan aplikasi untuk pusat jagaan haiwan peliharaan bagi mengkatalogkan semua haiwan. Salah satu ciri hebat aplikasi sedemikian ialah keupayaannya mengenal pasti baka secara automatik daripada gambar. Hal ini boleh dilakukan dengan jayanya menggunakan rangkaian neural.

Anda perlu melatih rangkaian neural konvolusi untuk mengelaskan pelbagai baka kucing dan anjing menggunakan **Pet Faces** set data.

## Set Data

Kita akan menggunakan [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), yang mengandungi imej 37 baka anjing dan kucing yang berbeza.

![Set data yang akan kita gunakan](../../../../../../translated_images/ms/data.50b2a9d5484bdbf0.webp)

Untuk memuat turun set data, gunakan cebisan kod ini:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Nota:** Imej Oxford-IIIT Pet Dataset disusun mengikut nama fail (cth., `Abyssinian_1.jpg`, `Bengal_2.jpg`). Buku nota ini mengandungi kod untuk menyusun imej ini ke dalam subdirektori khusus mengikut baka supaya lebih mudah dikelaskan.

## Memulakan Buku Nota

Mulakan makmal dengan membuka [PetFaces.ipynb](PetFaces.ipynb)

## Kesimpulan

Anda telah menyelesaikan masalah pengelasan imej yang agak rumit dari awal! Terdapat agak banyak kelas, namun anda masih berjaya memperoleh ketepatan yang munasabah! Mengukur ketepatan top-k juga munasabah kerana sesetengah kelas mudah dikelirukan, walaupun oleh manusia, jika perbezaannya tidak jelas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->