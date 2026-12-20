# Pengelasan Haiwan Peliharaan Oxford menggunakan Pembelajaran Pindahan

Tugasan Makmal daripada [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugasan

Bayangkan anda perlu membangunkan aplikasi untuk pusat jagaan haiwan peliharaan bagi mengkatalogkan semua haiwan. Salah satu ciri hebat aplikasi sedemikian ialah keupayaannya mengenal pasti baka secara automatik daripada gambar. Dalam tugasan ini, kita akan menggunakan pembelajaran pindahan untuk mengelaskan imej haiwan peliharaan sebenar daripada [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) set data haiwan peliharaan.

## Set Data

Kita akan menggunakan set data asal [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) yang mengandungi 37 baka anjing dan kucing yang berbeza.

Untuk memuat turun set data, gunakan cebisan kod ini:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Memulakan Notebook

Mulakan makmal dengan membuka [OxfordPets.ipynb](OxfordPets.ipynb)

## Kesimpulan

Pembelajaran pindahan dan rangkaian pralatih membolehkan kita menyelesaikan masalah pengelasan imej dunia sebenar dengan agak mudah. Walau bagaimanapun, rangkaian pralatih berfungsi dengan baik pada imej yang sejenis, dan jika kita mula mengelaskan imej yang sangat berbeza ((cth. imej perubatan)), kemungkinan besar kita akan mendapat hasil yang jauh lebih buruk.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->