# Pengelasan Berbilang Kelas dengan Perceptron

Tugasan Makmal daripada [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugasan

Dengan menggunakan kod yang telah kita bangunkan dalam pelajaran ini untuk pengelasan binari digit tulisan tangan MNIST, bina pengelas berbilang kelas yang dapat mengecam sebarang digit. Hitung ketepatan pengelasan pada set data latihan dan ujian, kemudian cetak matriks kekeliruan.

## Petunjuk

1. Bagi setiap digit, cipta set data untuk pengelas binari bagi “digit ini berbanding semua digit lain”
1. Latih 10 perceptron berbeza untuk pengelasan binari (satu bagi setiap digit)
1. Takrifkan fungsi yang akan mengelaskan digit input

> **Petunjuk**: Jika kita menggabungkan pemberat kesemua 10 perceptron ke dalam satu matriks, kita sepatutnya dapat menggunakan kesemua 10 perceptron pada digit input dengan satu pendaraban matriks. Digit yang paling berkemungkinan kemudiannya boleh dikenal pasti hanya dengan menggunakan `argmax` operasi pada output.

## Memulakan Buku Nota

Mulakan makmal dengan membuka [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->