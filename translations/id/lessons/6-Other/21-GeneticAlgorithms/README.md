# Algoritma Genetika

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Algoritma Genetika** (GA) didasarkan pada pendekatan **evolusioner** terhadap AI, yang di dalamnya populasi solusi kandidat berevolusi untuk mencari solusi yang baik. Algoritma genetika tidak menjamin hasil yang optimal. Metode ini diusulkan pada tahun 1975 oleh [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Algoritma Genetika didasarkan pada gagasan berikut:

* Solusi valid untuk masalah dapat direpresentasikan sebagai **gen**
* **Persilangan** memungkinkan kita menggabungkan dua solusi untuk memperoleh solusi valid yang baru
* **Seleksi** digunakan untuk memilih solusi yang lebih optimal dengan menggunakan suatu **fungsi fitness**
* **Mutasi** diterapkan untuk mengganggu proses optimasi dan membantu kita keluar dari minimum lokal

Jika ingin menerapkan Algoritma Genetika, Anda memerlukan hal-hal berikut:

 * Menemukan cara untuk mengodekan solusi masalah kita menggunakan **gen** g&in;&Gamma;
 * Pada himpunan gen &Gamma; kita perlu mendefinisikan **fungsi fitness** fit: &Gamma;&rightarrow;**R**. Nilai fungsi yang lebih kecil menunjukkan solusi yang lebih baik.
 * Mendefinisikan **persilangan** mekanisme untuk menggabungkan dua gen guna memperoleh solusi valid yang baru, persilangan: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Mendefinisikan **mutasi** mekanisme mutasi: &Gamma;&rightarrow;&Gamma;.

Dalam banyak kasus, persilangan dan mutasi merupakan algoritma yang cukup sederhana untuk memanipulasi gen sebagai urutan numerik atau vektor bit.

Penerapan spesifik algoritma genetika dapat berbeda-beda untuk setiap kasus, tetapi struktur umumnya adalah sebagai berikut:

1. Pilih populasi awal G&subset;&Gamma;
2. Pilih secara acak salah satu operasi yang akan dilakukan pada langkah ini: persilangan atau mutasi
3. **Persilangan**:
  * Pilih secara acak dua gen g<sub>1</sub>, g<sub>2</sub> &in; G
  * Hitung persilangan g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Jika fit(g)<fit(g<sub>1</sub>) atau fit(g)<fit(g<sub>2</sub>) - ganti gen yang bersesuaian dalam populasi dengan g.
4. **Mutasi** - pilih gen g secara acak&in;G dan ganti dengan mutate(g)
5. Ulangi dari langkah 2 hingga kita memperoleh nilai fit yang cukup kecil, atau hingga batas jumlah langkah tercapai.

## Tugas Umum

Tugas yang biasanya diselesaikan dengan Algoritma Genetika meliputi:

1. Optimasi penjadwalan
1. Pengemasan optimal
1. Pemotongan optimal
1. Mempercepat pencarian menyeluruh

## ✍️ Latihan: Algoritma Genetika

Lanjutkan pembelajaran Anda di notebook berikut:

Buka [notebook ini](Genetic.ipynb) untuk melihat dua contoh penggunaan Algoritma Genetika:

1. Pembagian harta karun yang adil
1. Masalah 8 Ratu

## Kesimpulan

Algoritma Genetika digunakan untuk menyelesaikan banyak masalah, termasuk masalah logistik dan pencarian. Bidang ini terinspirasi oleh penelitian yang menggabungkan topik Psikologi dan Ilmu Komputer. 

## 🚀 Tantangan

"Algoritma genetika mudah diterapkan, tetapi perilakunya sulit dipahami." [sumber](https://wikipedia.org/wiki/Genetic_algorithm) Lakukan riset untuk menemukan penerapan algoritma genetika, misalnya untuk menyelesaikan teka-teki Sudoku, lalu jelaskan cara kerjanya dalam bentuk sketsa atau diagram alir.

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Tinjauan & Belajar Mandiri

Tonton [video bagus ini](https://www.youtube.com/watch?v=qv6UVOQ0F44) yang membahas cara komputer belajar memainkan Super Mario menggunakan jaringan saraf yang dilatih dengan algoritma genetika. Kita akan mempelajari lebih lanjut tentang komputer yang belajar memainkan game seperti itu [di bagian berikutnya](../22-DeepRL/README.md).

## [Tugas: Persamaan Diophantine](Diophantine.ipynb)

Tujuan Anda adalah menyelesaikan apa yang disebut **persamaan Diophantine** - persamaan dengan akar bilangan bulat. Sebagai contoh, pertimbangkan persamaan a+2b+3c+4d=30. Anda perlu mencari akar bilangan bulat yang memenuhi persamaan ini.

*Tugas ini terinspirasi oleh [postingan ini](https://habr.com/post/128704/).*

Petunjuk:

1. Anda dapat menganggap akar berada dalam interval [0;30]
1. Sebagai gen, pertimbangkan untuk menggunakan daftar nilai akar

Gunakan [Diophantine.ipynb](Diophantine.ipynb) sebagai titik awal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->