# Perwakilan Pengetahuan dan Sistem Pakar

![Ringkasan kandungan AI Simbolik](../../../../translated_images/ms/ai-symbolic.715a30cb610411a6.webp)

> Lakaran nota oleh [Tomomi Imura](https://twitter.com/girlie_mac)

Usaha mencari kecerdasan buatan berasaskan pencarian pengetahuan untuk memahami dunia seperti yang dilakukan manusia. Tetapi bagaimanakah anda boleh melakukannya?

## [Kuiz pr kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Pada peringkat awal AI, pendekatan atas-bawah untuk mencipta sistem pintar (yang dibincangkan dalam pelajaran sebelumnya) amat popular. Ideanya adalah untuk mengekstrak pengetahuan daripada manusia ke dalam bentuk yang boleh dibaca mesin, kemudian menggunakannya untuk menyelesaikan masalah secara automatik. Pendekatan ini berasaskan dua idea utama:

* Perwakilan Pengetahuan
* Penaakulan

## Perwakilan Pengetahuan

Salah satu konsep penting dalam AI Simbolik ialah **pengetahuan**. Penting untuk membezakan pengetahuan daripada *maklumat* atau *data*. Contohnya, kita boleh mengatakan bahawa buku mengandungi pengetahuan kerana kita boleh mengkaji buku dan menjadi pakar. Namun, kandungan buku sebenarnya dipanggil *data*, dan dengan membaca buku serta mengintegrasikan data ini ke dalam model dunia kita, kita menukarkan data ini kepada pengetahuan.

> ✅ **Pengetahuan** ialah sesuatu yang terkandung dalam fikiran kita dan mewakili pemahaman kita tentang dunia. Pengetahuan diperoleh melalui proses **pembelajaran** aktif, yang mengintegrasikan cebisan maklumat yang kita terima ke dalam model dunia aktif kita.

Selalunya, kita tidak mentakrifkan pengetahuan dengan ketat, tetapi mengaitkannya dengan konsep berkaitan yang lain menggunakan [Piramid DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Piramid ini mengandungi konsep berikut:

* **Data** ialah sesuatu yang diwakili dalam media fizikal, seperti teks bertulis atau kata-kata yang diucapkan. Data wujud secara bebas daripada manusia dan boleh disampaikan antara orang.
* **Maklumat** ialah cara kita mentafsir data dalam fikiran. Contohnya, apabila kita mendengar perkataan *komputer*, kita mempunyai pemahaman tentang maksudnya.
* **Pengetahuan** ialah maklumat yang diintegrasikan ke dalam model dunia kita. Contohnya, apabila kita mengetahui apa itu komputer, kita mula mendapat idea tentang cara komputer berfungsi, harganya dan kegunaannya. Rangkaian konsep yang saling berkaitan ini membentuk pengetahuan kita.
* **Kebijaksanaan** ialah satu lagi tahap pemahaman kita tentang dunia, dan mewakili *meta-pengetahuan*, contohnya, suatu pemahaman tentang bagaimana dan bila pengetahuan patut digunakan.

<img src="../../../../translated_images/ms/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Imej [daripada Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), Oleh Longlivetheux - Karya sendiri, CC BY-SA 4.0*

Oleh itu, masalah **perwakilan pengetahuan** adalah untuk mencari cara yang berkesan bagi mewakili pengetahuan dalam komputer dalam bentuk data, supaya pengetahuan itu boleh digunakan secara automatik. Hal ini boleh dilihat sebagai suatu spektrum:

![Spektrum perwakilan pengetahuan](../../../../translated_images/ms/knowledge-spectrum.b60df631852c0217.webp)

> Imej oleh [Dmitry Soshnikov](http://soshnikov.com)

* Di sebelah kiri, terdapat jenis perwakilan pengetahuan yang sangat ringkas dan boleh digunakan dengan berkesan oleh komputer. Jenis yang paling ringkas ialah algoritma, iaitu apabila pengetahuan diwakili oleh atur cara komputer. Namun begitu, ini bukan cara terbaik untuk mewakili pengetahuan kerana ia tidak fleksibel. Pengetahuan dalam fikiran kita selalunya bukan berbentuk algoritma.
* Di sebelah kanan, terdapat perwakilan seperti teks semula jadi. Perwakilan ini paling berkuasa, tetapi tidak boleh digunakan untuk penaakulan automatik.

> ✅ Fikirkan sejenak tentang cara anda mewakili pengetahuan dalam fikiran dan menukarkannya kepada nota. Adakah format tertentu yang membantu anda mengingati maklumat dengan baik?

## Pengelasan Perwakilan Pengetahuan Komputer

Kita boleh mengelaskan kaedah perwakilan pengetahuan komputer yang berbeza kepada kategori berikut:

* **Perwakilan rangkaian** berasaskan fakta bahawa terdapat rangkaian konsep yang saling berkaitan dalam fikiran kita. Kita boleh cuba menghasilkan semula rangkaian yang sama sebagai graf dalam komputer — yang dipanggil **rangkaian semantik**.

1. **Triplet Objek-Atribut-Nilai** atau **pasangan atribut-nilai**. Memandangkan graf boleh diwakili dalam komputer sebagai senarai nod dan sisi, kita boleh mewakili rangkaian semantik menggunakan senarai triplet yang mengandungi objek, atribut dan nilai. Contohnya, kita membina triplet berikut tentang bahasa pengaturcaraan:

Objek | Atribut | Nilai
-------|-----------|------
Python | ialah | Bahasa Bertip Dinamik
Python | dicipta oleh | Guido van Rossum
Python | sintaks blok | inden
Bahasa Bertip Dinamik | mengaitkan | jenis dengan nilai semasa masa jalan

> ✅ Fikirkan bagaimana triplet boleh digunakan untuk mewakili jenis pengetahuan yang lain.

2. **Perwakilan hierarki** menekankan bahawa kita sering membina hierarki objek dalam fikiran. Contohnya, kita tahu bahawa kenari ialah burung dan semua burung mempunyai sayap. Kita juga mempunyai gambaran tentang warna kenari yang lazim dan kelajuan terbangnya.

   - **Perwakilan bingkai** berasaskan perwakilan setiap objek atau kelas objek sebagai **bingkai** yang mengandungi **slot**. Slot mempunyai nilai lalai yang mungkin, sekatan nilai atau prosedur tersimpan yang boleh dipanggil untuk mendapatkan nilai slot. Semua bingkai membentuk hierarki yang serupa dengan hierarki objek dalam bahasa pengaturcaraan berorientasikan objek.
   - **Senario** ialah sejenis bingkai khas yang mewakili situasi kompleks yang boleh berkembang dari masa ke masa.

**Python**

Slot | Nilai | Nilai lalai | Julat |
-----|-------|---------------|----------|
Nama | Python | | |
Adalah-Jenis | Bahasa Bertip Dinamik | | |
Huruf Pemboleh Ubah | | CamelCase | |
Panjang Atur Cara | | | 5-5000 baris |
Sintaks Blok | Inden | | |

3. **Perwakilan prosedural** berasaskan perwakilan pengetahuan sebagai senarai tindakan yang boleh dilaksanakan apabila syarat tertentu berlaku.
   - Peraturan pengeluaran ialah pernyataan jika-maka yang membolehkan kita membuat kesimpulan. Contohnya, peraturan ringkas mungkin menyatakan **JIKA** haiwan mempunyai bulu pelepah **MAKA** kelaskannya sebagai burung. Peraturan dunia sebenar biasanya mempunyai pengecualian, jadi pakar perlu menyemaknya sebelum sistem bergantung padanya.
   - Algoritma boleh dianggap sebagai satu lagi bentuk perwakilan prosedural, walaupun hampir tidak pernah digunakan secara langsung dalam sistem berasaskan pengetahuan.

4. **Logik** pada asalnya dicadangkan oleh Aristotle sebagai cara untuk mewakili pengetahuan sejagat manusia.
   - Logik Predikat sebagai teori matematik terlalu kaya untuk dikira, maka lazimnya hanya sebahagian daripadanya digunakan, seperti klausa Horn yang digunakan dalam Prolog.
   - Logik Perihalan ialah keluarga sistem logik yang digunakan untuk mewakili dan menaakul tentang hierarki objek serta perwakilan pengetahuan teragih seperti *web semantik*.

## Sistem Pakar

Salah satu kejayaan awal AI simbolik ialah sistem yang dipanggil **sistem pakar** — sistem komputer yang direka bentuk untuk bertindak sebagai pakar dalam domain masalah yang terhad. Sistem ini berasaskan **pangkalan pengetahuan** yang diekstrak daripada seorang atau lebih pakar manusia, dan mengandungi **enjin inferens** yang menjalankan penaakulan berdasarkan pengetahuan tersebut.

![Seni Bina Manusia](../../../../translated_images/ms/arch-human.5d4d35f1bba3ab1c.webp) | ![Sistem Berasaskan Pengetahuan](../../../../translated_images/ms/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Struktur ringkas sistem saraf manusia | Seni bina sistem berasaskan pengetahuan

Sistem pakar dibina seperti sistem penaakulan manusia, yang mengandungi **ingatan jangka pendek** dan **ingatan jangka panjang**. Begitu juga, dalam sistem berasaskan pengetahuan, kita membezakan komponen berikut:

* **Ingatan masalah**: mengandungi pengetahuan tentang masalah yang sedang diselesaikan, iaitu suhu atau tekanan darah pesakit, sama ada dia mengalami keradangan atau tidak, dan sebagainya. Pengetahuan ini juga dipanggil **pengetahuan statik**, kerana ia mengandungi gambaran tentang perkara yang kita ketahui pada masa ini mengenai masalah itu — yang dipanggil *keadaan masalah*.
* **Pangkalan pengetahuan**: mewakili pengetahuan jangka panjang tentang domain masalah. Pengetahuan ini diekstrak secara manual daripada pakar manusia dan tidak berubah dari satu sesi perundingan ke sesi yang lain. Oleh sebab ia membolehkan kita beralih dari satu keadaan masalah ke keadaan yang lain, ia juga dipanggil **pengetahuan dinamik**.
* **Enjin inferens**: menyelaras keseluruhan proses pencarian dalam ruang keadaan masalah, serta mengajukan soalan kepada pengguna apabila perlu. Enjin ini juga bertanggungjawab mencari peraturan yang sesuai untuk digunakan pada setiap keadaan.

Sebagai contoh, mari kita lihat sistem pakar berikut yang menentukan jenis haiwan berdasarkan ciri fizikalnya:

![Pokok DAN-ATAU](../../../../translated_images/ms/AND-OR-Tree.5592d2c70187f283.webp)

> Imej oleh [Dmitry Soshnikov](http://soshnikov.com)

Gambar rajah ini dipanggil **pokok DAN-ATAU**, dan merupakan perwakilan grafik bagi satu set peraturan pengeluaran. Melukis pokok berguna pada peringkat awal pengekstrakan pengetahuan daripada pakar. Untuk mewakili pengetahuan dalam komputer, penggunaan peraturan adalah lebih mudah:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Anda boleh melihat bahawa setiap syarat di sebelah kiri peraturan dan tindakannya pada asasnya ialah triplet objek-atribut-nilai (OAV) triplet. **Memori kerja** mengandungi set triplet OAV yang sepadan dengan masalah yang sedang diselesaikan. Enjin **peraturan** mencari peraturan yang syaratnya dipenuhi, kemudian menggunakannya dengan menambah satu lagi triplet pada memori kerja.

> ✅ Bina pokok DAN-ATAU anda sendiri tentang topik yang anda suka!

### Inferens Hadapan berbanding Inferens Belakang

Proses yang diterangkan di atas dipanggil **inferens hadapan**. Proses ini bermula dengan beberapa data awal tentang masalah yang tersedia dalam memori kerja, kemudian melaksanakan gelung penaakulan berikut:

1. Jika atribut sasaran terdapat dalam memori kerja — berhenti dan berikan hasil
2. Cari semua peraturan yang syaratnya sedang dipenuhi — dapatkan **set konflik** peraturan.
3. Lakukan **penyelesaian konflik** — pilih satu peraturan untuk dilaksanakan pada langkah ini. Terdapat pelbagai strategi penyelesaian konflik:
   - Pilih peraturan pertama yang boleh digunakan dalam pangkalan pengetahuan
   - Pilih peraturan secara rawak
   - Pilih peraturan yang *lebih khusus* iaitu peraturan yang memenuhi paling banyak syarat di sebelah kiri (LHS)
4. Gunakan peraturan yang dipilih dan masukkan cebisan pengetahuan baharu ke dalam keadaan masalah
5. Ulang dari langkah 1.

Namun, dalam sesetengah keadaan, kita mungkin mahu bermula tanpa sebarang pengetahuan tentang masalah itu dan mengajukan soalan yang membantu kita mencapai kesimpulan. Contohnya, semasa membuat diagnosis perubatan, biasanya kita tidak menjalankan semua analisis perubatan terlebih dahulu sebelum mula mendiagnosis pesakit. Sebaliknya, kita mahu menjalankan analisis apabila keputusan perlu dibuat.

Proses ini boleh dimodelkan menggunakan **inferens belakang**. Proses ini dipacu oleh **matlamat** — nilai atribut yang ingin kita cari:

1. Pilih semua peraturan yang boleh memberikan nilai bagi sesuatu matlamat (iaitu peraturan yang mempunyai matlamat pada RHS ("sebelah kanan")) — satu set konflik
1. Jika tiada peraturan untuk atribut ini, atau terdapat peraturan yang menyatakan bahawa kita perlu meminta nilainya daripada pengguna, minta nilai itu; jika tidak:
1. Gunakan strategi penyelesaian konflik untuk memilih satu peraturan yang akan digunakan sebagai *hipotesis* — kita akan cuba membuktikannya
1. Ulang proses secara rekursif bagi semua atribut dalam LHS peraturan itu, dengan cuba membuktikannya sebagai matlamat
1. Jika proses gagal pada bila-bila masa, gunakan peraturan lain pada langkah 3.

> ✅ Dalam situasi apakah inferens hadapan lebih sesuai? Bagaimana pula dengan inferens belakang?

### Melaksanakan Sistem Pakar

Sistem pakar boleh dilaksanakan menggunakan pelbagai alat:

* Memprogramkannya secara langsung dalam bahasa pengaturcaraan aras tinggi. Ini bukan idea terbaik kerana kelebihan utama sistem berasaskan pengetahuan ialah pengetahuan diasingkan daripada inferens, dan pakar dalam domain masalah berpotensi boleh menulis peraturan tanpa memahami butiran proses inferens
* Menggunakan **cangkerang sistem pakar**, iaitu sistem yang direka khusus untuk diisi dengan pengetahuan menggunakan bahasa perwakilan pengetahuan.

## ✍️ Latihan: Inferens Haiwan

Lihat [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) untuk contoh pelaksanaan sistem pakar inferens hadapan dan inferens belakang.

> **Nota**: Contoh ini agak ringkas dan hanya memberikan gambaran tentang rupa sistem pakar. Apabila anda mula mencipta sistem seperti ini, anda hanya akan melihat tingkah laku yang kelihatan *pintar* daripadanya apabila anda mencapai bilangan peraturan tertentu, sekitar 200 atau lebih. Pada satu tahap, peraturan menjadi terlalu rumit untuk diingati semuanya, dan anda mungkin mula tertanya-tanya mengapa sistem membuat keputusan tertentu. Namun, ciri penting sistem berasaskan pengetahuan ialah anda sentiasa boleh *menerangkan* dengan tepat cara setiap keputusan dibuat.

## Ontologi dan Web Semantik

Pada penghujung abad ke-20, terdapat inisiatif untuk menggunakan perwakilan pengetahuan bagi menganotasi sumber Internet, supaya sumber yang sepadan dengan pertanyaan yang sangat khusus dapat ditemukan. Inisiatif ini dipanggil **Web Semantik**, dan bergantung pada beberapa konsep:

- Perwakilan pengetahuan khas yang berasaskan **[logik perihalan](https://en.wikipedia.org/wiki/Description_logic)** (DL). Perwakilan ini serupa dengan perwakilan pengetahuan bingkai kerana ia membina hierarki objek dengan sifat, tetapi mempunyai semantik logik dan inferens formal. Terdapat seluruh keluarga DL yang mengimbangi keupayaan ekspresi dengan kerumitan algoritma inferens.
- Perwakilan pengetahuan teragih, yang semua konsepnya diwakili oleh pengecam global bernama IRI, membolehkan pembinaan hierarki pengetahuan yang merangkumi seluruh Internet.
- Satu keluarga piawaian untuk penerangan pengetahuan: RDF (Kerangka Penerangan Sumber), RDFS (Skema RDF), dan OWL (Bahasa Ontologi Web). RDF boleh ditulis dalam beberapa format teks, seperti Turtle dan RDF/XML, jadi ia tidak terhad kepada XML.

Konsep teras dalam Web Semantik ialah konsep **Ontologi**. Ia merujuk kepada spesifikasi eksplisit bagi domain masalah menggunakan perwakilan pengetahuan formal. Ontologi paling ringkas mungkin hanya hierarki objek dalam domain masalah, tetapi ontologi yang lebih kompleks merangkumi peraturan yang boleh digunakan untuk membuat inferens.

RDF menyimpan setiap fakta sebagai **triple**: subjek, predikat, objek. Subjek dan predikat biasanya dikenal pasti melalui IRI, yang kelihatan seperti alamat web. Objek boleh berupa IRI atau nilai biasa, seperti tarikh. Contohnya, triple ilustrasi ini memberikan tarikh penciptaan dan pencipta:

<img src="../../../../translated_images/ms/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Pengecam `example.com` tarikh penciptaan ini hanyalah ilustrasi, bukannya istilah piawai. Pengecam pencipta ialah istilah daripada perbendaharaan kata Dublin Core.

Triple RDF menyerupai triplet objek-atribut-nilai yang dibincangkan lebih awal dalam pelajaran ini, tetapi menggunakan nama yang berbeza. Subjek RDF memainkan peranan objek terdahulu, predikat memainkan peranan atribut, dan objek RDF memainkan peranan nilai.

Dalam kes yang lebih kompleks, jika kita mahu mentakrifkan senarai pencipta, kita boleh menggunakan beberapa struktur data yang ditakrifkan dalam RDF.

<img src="../../../../translated_images/ms/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Rajah di atas oleh [Dmitry Soshnikov](http://soshnikov.com)

Kemajuan dalam membina Web Semantik agak terbantut akibat kejayaan enjin carian dan teknik pemprosesan bahasa semula jadi, yang membolehkan data berstruktur diekstrak daripada teks. Namun begitu, dalam sesetengah bidang, usaha besar masih dilakukan untuk mengekalkan ontologi dan pangkalan pengetahuan. Berikut beberapa projek yang wajar diberi perhatian:

* [WikiData](https://wikidata.org/) ialah koleksi pangkalan pengetahuan yang boleh dibaca mesin dan dikaitkan dengan Wikipedia. Kebanyakan datanya dilombong daripada *Kotak Info*, kandungan berstruktur dalam halaman Wikipedia. Anda boleh [membuat pertanyaan](https://query.wikidata.org/) kepada Wikidata menggunakan SPARQL, iaitu bahasa pertanyaan khas untuk Web Semantik. Berikut ialah contoh pertanyaan yang memaparkan warna mata paling popular dalam kalangan manusia:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) ialah satu lagi usaha yang serupa dengan WikiData.

> ✅ Jika anda mahu mencuba membina ontologi sendiri atau membuka ontologi sedia ada, terdapat penyunting ontologi visual yang hebat bernama [Protégé](https://protege.stanford.edu/). Muat turunnya atau gunakannya dalam talian.

<img src="../../../../translated_images/ms/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Penyunting Web Protégé dibuka dengan ontologi Keluarga Romanov. Tangkapan skrin oleh Dmitry Soshnikov*

## ✍️ Latihan: Ontologi Keluarga


Lihat [buku nota ontologi keluarga](FamilyOntology.ipynb) untuk contoh penggunaan teknik Web Semantik bagi membuat penaakulan tentang hubungan kekeluargaan. Kita akan mengambil salasilah keluarga yang diwakilkan dalam format GEDCOM biasa serta ontologi hubungan kekeluargaan, kemudian membina graf semua hubungan kekeluargaan bagi sekumpulan individu tertentu.

## Graf Konsep Microsoft

Dalam kebanyakan kes, ontologi dicipta dengan teliti secara manual. Namun begitu, ontologi juga boleh **dilombong** daripada data tidak berstruktur, contohnya daripada teks bahasa semula jadi.

Satu percubaan sedemikian dilakukan oleh Microsoft Research, dan menghasilkan [Graf Konsep Microsoft](https://www.microsoft.com/en-us/research/project/probase/) (projek penyelidikan Probase).

Ia merupakan koleksi besar entiti yang dikumpulkan menggunakan hubungan `is-a` pewarisan. Ia membolehkan kita menjawab soalan seperti "Apakah Microsoft?" — jawapannya mungkin sesuatu seperti "sebuah syarikat dengan kebarangkalian 0.87, dan sebuah jenama dengan kebarangkalian 0.75".

Projek asal itu turut menerbitkan fail teks pasangan entiti yang boleh dimuat turun. Latihan di bawah menggunakan ConceptNet dan bukannya API Graf Konsep Microsoft yang asal.

## ✍️ Latihan: Graf Konsep

Cuba [buku nota Graf Konsep](MSConceptGraph.ipynb) untuk meneroka cara hubungan ConceptNet boleh membantu mengelompokkan artikel berita kepada beberapa kategori.

## Kesimpulan

Pada masa kini, AI sering dianggap sinonim dengan *Pembelajaran Mesin* atau *Rangkaian Neural*. Namun begitu, manusia juga menunjukkan penaakulan eksplisit, sesuatu yang pada masa ini tidak dikendalikan oleh rangkaian neural. Dalam projek dunia sebenar, penaakulan eksplisit masih digunakan untuk melaksanakan tugas yang memerlukan penjelasan atau keupayaan mengubah tingkah laku sistem secara terkawal.

## 🚀 Cabaran

Dalam buku nota Ontologi Keluarga yang disertakan dengan pelajaran ini, anda berpeluang mencuba hubungan kekeluargaan yang lain. Cuba temui hubungan baharu antara individu dalam salasilah keluarga.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Ulasan & Pembelajaran Kendiri

Buat kajian di internet untuk menemukan bidang yang manusia cuba ukur dan kodifikasikan pengetahuannya. Lihat Taksonomi Bloom, dan imbas kembali sejarah untuk mengetahui cara manusia cuba memahami dunia mereka. Terokai hasil kerja Linnaeus dalam mencipta taksonomi organisma, dan perhatikan cara Dmitri Mendeleev mencipta kaedah untuk menerangkan serta mengelaskan unsur kimia. Apakah contoh menarik lain yang dapat anda temukan?

**Tugasan**: [Bina Ontologi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->