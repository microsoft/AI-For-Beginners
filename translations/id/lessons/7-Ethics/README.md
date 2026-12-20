# AI yang Etis dan Bertanggung Jawab

Anda hampir menyelesaikan kursus ini, dan saya berharap kini Anda memahami dengan jelas bahwa AI didasarkan pada sejumlah metode matematika formal yang memungkinkan kita menemukan hubungan dalam data dan melatih model untuk meniru beberapa aspek perilaku manusia. Pada tahap sejarah ini, kita menganggap AI sebagai alat yang sangat ampuh untuk mengekstrak pola dari data dan menerapkan pola tersebut untuk memecahkan masalah baru.

## [Kuis sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Namun, dalam fiksi ilmiah kita sering melihat kisah tentang AI yang membahayakan umat manusia. Biasanya kisah-kisah tersebut berpusat pada semacam pemberontakan AI, ketika AI memutuskan untuk menghadapi manusia. Hal ini menyiratkan bahwa AI memiliki semacam emosi atau dapat mengambil keputusan yang tidak diperkirakan oleh para pengembangnya.

Risiko yang sebenarnya lebih lumrah. Banyak model dalam kursus ini menggunakan komputasi numerik untuk mempelajari pola, sementara sistem AI lainnya menggunakan aturan simbolis. Keduanya dapat menimbulkan bahaya jika disalahgunakan, atau akibat kesalahan dan pilihan desain, bahkan ketika tidak ada yang berniat menimbulkan bahaya.

## Prinsip AI yang Bertanggung Jawab

Untuk menghindari penyalahgunaan AI yang tidak disengaja atau disengaja ini, Microsoft menyatakan [Prinsip AI yang Bertanggung Jawab](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). Enam prinsip tersebut adalah:

* **Keadilan**: Sistem AI harus memperlakukan semua orang secara adil. Model perekrutan yang dilatih menggunakan keputusan perekrutan sebelumnya dapat mengulangi diskriminasi di masa lalu. Periksa data pelatihan dan hasilnya untuk berbagai kelompok orang, serta libatkan orang-orang yang terdampak. Menyeimbangkan data saja tidak membuat suatu sistem menjadi adil.
* **Keandalan dan keselamatan**: Sistem AI harus bekerja secara andal dan aman. Model dapat membuat kesalahan, dan perilakunya dapat berbeda pada data yang tidak serupa dengan data pengujiannya. Uji model dalam situasi tempat model itu akan digunakan. Pikirkan bagaimana model dapat gagal, lalu tambahkan perlindungan yang sesuai dengan potensi bahayanya. Skor model tidak selalu merupakan probabilitas yang sebenarnya: model yang menyatakan "90% yakin" mungkin benar kurang dari 90% dari waktu.
* **Privasi dan keamanan**: Sistem AI harus aman dan menghormati privasi. Model dapat menghafal sebagian data pelatihannya dan mengungkapkannya kemudian. Kumpulkan hanya data sensitif yang Anda perlukan, kendalikan siapa yang dapat mengaksesnya, dan tinjau risikonya sepanjang siklus hidup sistem. Melatih model dengan data tidak menjadikan data tersebut privat.
* **Inklusivitas**: Sistem AI harus memberdayakan semua orang dan melibatkan setiap orang, apa pun latar belakang mereka. Libatkan orang dengan kebutuhan dan latar belakang yang beragam, termasuk penyandang disabilitas, saat Anda merancang dan menguji sistem. Periksa apakah sistem tersebut dapat diakses dan bekerja dengan baik bagi kelompok yang jarang muncul dalam data.
* **Transparansi**: Sistem AI harus dapat dipahami. Beri tahu orang-orang ketika AI digunakan, apa tujuannya, dan apa batasannya. Model yang dapat diinterpretasikan adalah model yang keputusannya dapat dijelaskan oleh orang-orang. Hal itu membantu, tetapi dengan sendirinya tidak membuktikan bahwa suatu sistem aman atau adil.
* **Akuntabilitas**: Manusia harus bertanggung jawab atas sistem AI. Tentukan orang dan organisasi mana yang bertanggung jawab atas keputusan, pemantauan, dan penyelesaian masalah. Pengawasan manusia hanya efektif jika orang-orang tersebut memiliki wewenang untuk mempertanyakan atau mengoreksi hasil. Menambahkan seseorang ke dalam alur kerja saja tidak cukup.

## Perangkat untuk AI yang Bertanggung Jawab

Microsoft telah mengembangkan [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) yang berisi serangkaian perangkat:

* Dasbor Interpretabilitas (InterpretML)
* Dasbor Keadilan (FairLearn)
* Dasbor Analisis Kesalahan
* Dasbor Responsible AI yang mencakup

   - EconML - alat untuk Analisis Kausal, yang berfokus pada pertanyaan bagaimana jika
   - DiCE - alat untuk Analisis Kontrafaktual yang memungkinkan Anda melihat fitur mana yang perlu diubah agar keputusan model terpengaruh

Untuk informasi selengkapnya tentang Etika AI, kunjungi [pelajaran ini](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) dalam Kurikulum Pembelajaran Mesin yang mencakup tugas-tugas.

## Tinjauan & Belajar Mandiri

Ikuti [modul Learn ini](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) untuk mempelajari lebih lanjut tentang AI yang bertanggung jawab.

## [Kuis setelah kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->