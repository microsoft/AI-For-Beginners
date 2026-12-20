# Algoritma Genetik

## [Kuiz pra-kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Algoritma Genetik** (GA) berasaskan pendekatan **evolusi** terhadap AI, yang membolehkan sekumpulan penyelesaian calon berkembang untuk mencari penyelesaian yang baik. Algoritma genetik tidak menjamin hasil yang optimum. Kaedah ini dicadangkan pada tahun 1975 oleh [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Algoritma Genetik berasaskan idea berikut:

* Penyelesaian yang sah bagi masalah boleh diwakili sebagai **gen**
* **Persilangan** membolehkan kita menggabungkan dua penyelesaian untuk mendapatkan penyelesaian baharu yang sah
* **Pemilihan** digunakan untuk memilih penyelesaian yang lebih optimum dengan menggunakan suatu **fungsi kecergasan**
* **Mutasi** diperkenalkan untuk mengganggu pengoptimuman dan membantu kita keluar daripada minimum setempat

Jika anda ingin melaksanakan Algoritma Genetik, anda memerlukan perkara berikut:

 * Mencari kaedah untuk mengekod penyelesaian masalah kita menggunakan **gen** g&in;&Gamma;
 * Pada set gen &Gamma; kita perlu mentakrifkan **fungsi kecergasan** fit: &Gamma;&rightarrow;**R**. Nilai fungsi yang lebih kecil sepadan dengan penyelesaian yang lebih baik.
 * Mentakrifkan **persilangan** mekanisme untuk menggabungkan dua gen bagi mendapatkan penyelesaian baharu yang sah, persilangan: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Mentakrifkan **mutasi** mekanisme mutasi: &Gamma;&rightarrow;&Gamma;.

Dalam banyak keadaan, persilangan dan mutasi ialah algoritma yang agak mudah untuk memanipulasi gen sebagai jujukan angka atau vektor bit.

Pelaksanaan khusus algoritma genetik boleh berbeza mengikut keadaan, tetapi struktur keseluruhannya adalah seperti berikut:

1. Pilih populasi awal G&subset;&Gamma;
2. Pilih secara rawak salah satu operasi yang akan dilakukan pada langkah ini: persilangan atau mutasi
3. **Persilangan**:
  * Pilih secara rawak dua gen g<sub>1</sub>, g<sub>2</sub> &in; G
  * Kira persilangan g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Jika fit(g)<fit(g<sub>1</sub>) atau fit(g)<fit(g<sub>2</sub>) - gantikan gen yang sepadan dalam populasi dengan g.
4. **Mutasi** - pilih gen g secara rawak&in;G dan gantikannya dengan mutate(g)
5. Ulang dari langkah 2 sehingga kita memperoleh nilai fit yang cukup kecil, atau sehingga had bilangan langkah dicapai.

## Tugasan Lazim

Tugasan yang lazim diselesaikan menggunakan Algoritma Genetik termasuk:

1. Pengoptimuman jadual
1. Pembungkusan optimum
1. Pemotongan optimum
1. Mempercepat carian menyeluruh

## ✍️ Latihan: Algoritma Genetik

Teruskan pembelajaran anda dalam buku nota berikut:

Pergi ke [buku nota ini](Genetic.ipynb) untuk melihat dua contoh penggunaan Algoritma Genetik:

1. Pembahagian harta karun yang adil
1. Masalah 8 Ratu

## Kesimpulan

Algoritma Genetik digunakan untuk menyelesaikan banyak masalah, termasuk masalah logistik dan carian. Bidang ini diinspirasikan oleh penyelidikan yang menggabungkan bidang Psikologi dan Sains Komputer. 

## 🚀 Cabaran

"Algoritma genetik mudah dilaksanakan, tetapi tingkah lakunya sukar difahami." [sumber](https://wikipedia.org/wiki/Genetic_algorithm) Buat kajian untuk mencari pelaksanaan algoritma genetik, seperti untuk menyelesaikan teka-teki Sudoku, dan terangkan cara ia berfungsi dalam bentuk lakaran atau carta alir.

## [Kuiz pascakuliahan](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Ulang Kaji & Pembelajaran Kendiri

Tonton [video hebat ini](https://www.youtube.com/watch?v=qv6UVOQ0F44) yang membincangkan cara komputer boleh belajar bermain Super Mario menggunakan rangkaian neural yang dilatih oleh algoritma genetik. Kita akan mengetahui lebih lanjut tentang komputer yang belajar bermain permainan seperti itu [dalam bahagian seterusnya](../22-DeepRL/README.md).

## [Tugasan: Persamaan Diophantine](Diophantine.ipynb)

Matlamat anda adalah untuk menyelesaikan apa yang dipanggil **persamaan Diophantine** - persamaan dengan punca integer. Sebagai contoh, pertimbangkan persamaan a+2b+3c+4d=30. Anda perlu mencari punca integer yang memenuhi persamaan ini.

*Tugasan ini diinspirasikan oleh [catatan ini](https://habr.com/post/128704/).*

Petunjuk:

1. Anda boleh menganggap punca berada dalam selang [0;30]
1. Sebagai gen, pertimbangkan untuk menggunakan senarai nilai punca

Gunakan [Diophantine.ipynb](Diophantine.ipynb) sebagai titik permulaan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->