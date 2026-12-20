# AI yang Beretika dan Bertanggungjawab

Anda hampir menamatkan kursus ini, dan saya berharap kini anda memahami dengan jelas bahawa AI berasaskan beberapa kaedah matematik formal yang membolehkan kita menemukan hubungan dalam data dan melatih model untuk meniru beberapa aspek tingkah laku manusia. Pada tahap sejarah ini, kita menganggap AI sebagai alat yang sangat berkuasa untuk mengekstrak corak daripada data dan menggunakan corak tersebut untuk menyelesaikan masalah baharu.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Namun begitu, dalam fiksyen sains kita sering melihat kisah AI yang membahayakan manusia. Biasanya, kisah-kisah tersebut berkisar tentang pemberontakan AI, apabila AI memutuskan untuk menentang manusia. Ini membayangkan bahawa AI mempunyai sejenis emosi atau boleh membuat keputusan yang tidak dijangka oleh pembangunnya.

Risiko sebenar lebih biasa berlaku. Banyak model dalam kursus ini menggunakan pengiraan berangka untuk mempelajari corak, manakala sistem AI yang lain menggunakan peraturan simbolik. Kedua-dua jenis boleh menyebabkan kemudaratan akibat penyalahgunaan, kesilapan atau pilihan reka bentuk, walaupun tiada sesiapa berniat untuk berbuat demikian.

## Prinsip AI yang Bertanggungjawab

Untuk mengelakkan penyalahgunaan AI secara tidak sengaja atau sengaja, Microsoft menyatakan [Prinsip AI yang Bertanggungjawab](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste)yang penting. Enam prinsip tersebut ialah:

* **Keadilan**: Sistem AI harus melayan semua orang dengan adil. Model pengambilan pekerja yang dilatih menggunakan keputusan pengambilan pekerja terdahulu boleh mengulangi diskriminasi lampau. Periksa data latihan dan hasil bagi kumpulan orang yang berbeza, serta libatkan mereka yang terjejas. Mengimbangkan data sahaja tidak menjadikan sesuatu sistem itu adil.
* **Kebolehpercayaan dan keselamatan**: Sistem AI harus berfungsi dengan andal dan selamat. Model boleh melakukan kesilapan, dan mungkin berkelakuan berbeza apabila menerima data yang tidak serupa dengan data yang digunakan untuk mengujinya. Uji model dalam keadaan ia akan digunakan. Fikirkan cara model itu mungkin gagal, dan tambahkan perlindungan yang sepadan dengan potensi kemudaratan. Skor model tidak semestinya kebarangkalian sebenar: model yang mengatakan "90% yakin" mungkin betul kurang daripada 90% sepanjang masa.
* **Privasi dan keselamatan**: Sistem AI harus selamat dan menghormati privasi. Model boleh menghafal sebahagian data latihannya lalu mendedahkannya kemudian. Kumpulkan hanya data sensitif yang diperlukan, kawal pihak yang boleh mengaksesnya dan semak risiko sepanjang hayat sistem. Melatih model menggunakan data tidak menjadikan data itu sulit.
* **Keterangkuman**: Sistem AI harus memperkasakan semua orang dan melibatkan semua orang, tanpa mengira latar belakang mereka. Libatkan orang yang mempunyai keperluan dan latar belakang berbeza, termasuk orang kurang upaya, semasa mereka bentuk dan menguji sistem. Pastikan sistem itu boleh diakses dan berfungsi dengan baik untuk kumpulan yang jarang muncul dalam data.
* **Ketelusan**: Sistem AI harus mudah difahami. Maklumkan kepada orang ramai apabila AI digunakan, tujuan penggunaannya dan batasannya. Model yang boleh ditafsir ialah model yang keputusannya boleh diterangkan oleh orang ramai. Hal ini membantu, tetapi dengan sendirinya tidak membuktikan bahawa sesuatu sistem itu selamat atau adil.
* **Kebertanggungjawaban**: Manusia harus bertanggungjawab terhadap sistem AI. Tentukan individu dan organisasi yang bertanggungjawab terhadap keputusan, pemantauan dan pembetulan masalah. Pengawasan manusia hanya berkesan apabila mereka mempunyai kuasa untuk mencabar atau membetulkan hasil. Menambah seseorang ke dalam aliran kerja sahaja tidak mencukupi.

## Alat untuk AI yang Bertanggungjawab

Microsoft telah membangunkan [Kotak Alat AI Bertanggungjawab](https://github.com/microsoft/responsible-ai-toolbox) yang mengandungi sekumpulan alat:

* Papan Pemuka Kebolehfahaman (InterpretML)
* Papan Pemuka Keadilan (FairLearn)
* Papan Pemuka Analisis Ralat
* Papan Pemuka AI Bertanggungjawab yang merangkumi

   - EconML - alat untuk Analisis Sebab-Akibat, yang menumpukan pada soalan andaian "bagaimana jika"
   - DiCE - alat untuk Analisis Kontrafaktual yang membolehkan anda melihat ciri yang perlu diubah untuk mempengaruhi keputusan model

Untuk mendapatkan maklumat lanjut tentang Etika AI, sila lawati [pelajaran ini](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) dalam Kurikulum Pembelajaran Mesin yang merangkumi tugasan.

## Ulang Kaji & Pembelajaran Kendiri

Ikuti [modul Learn ini](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) untuk mengetahui lebih lanjut tentang AI yang bertanggungjawab.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->