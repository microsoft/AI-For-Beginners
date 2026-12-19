# Klasifikasi Multi-Kelas dengan Perceptron

Tugas Lab dari [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugas

Dengan menggunakan kode yang telah kita kembangkan dalam pelajaran ini untuk klasifikasi biner digit tulisan tangan MNIST, buat pengklasifikasi multi-kelas yang dapat mengenali digit apa pun. Hitung akurasi klasifikasi pada dataset pelatihan dan pengujian, lalu cetak matriks kebingungan.

## Petunjuk

1. Untuk setiap digit, buat dataset untuk pengklasifikasi biner "digit ini vs. semua digit lainnya"
1. Latih 10 perceptron berbeda untuk klasifikasi biner (satu untuk setiap digit)
1. Definisikan fungsi yang akan mengklasifikasikan digit masukan

> **Petunjuk**: Jika kita menggabungkan bobot dari semua 10 perceptron ke dalam satu matriks, kita seharusnya dapat menerapkan semua 10 perceptron ke digit masukan dengan satu perkalian matriks. Digit yang paling mungkin kemudian dapat ditemukan hanya dengan menerapkan `argmax` operasi pada output.

## Memulai Notebook

Mulai lab dengan membuka [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->