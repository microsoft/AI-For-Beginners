# Representasi Pengetahuan dan Sistem Pakar

![Ringkasan konten AI Simbolik](../../../../translated_images/id/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote oleh [Tomomi Imura](https://twitter.com/girlie_mac)

Upaya mewujudkan kecerdasan buatan didasarkan pada pencarian pengetahuan, agar dunia dapat dipahami seperti yang dilakukan manusia. Namun, bagaimana cara melakukannya?

## [Kuis prapelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Pada masa-masa awal AI, pendekatan top-down untuk menciptakan sistem cerdas (yang dibahas dalam pelajaran sebelumnya) sangat populer. Gagasannya adalah mengekstrak pengetahuan dari manusia ke dalam bentuk yang dapat dibaca mesin, lalu menggunakannya untuk menyelesaikan masalah secara otomatis. Pendekatan ini didasarkan pada dua gagasan besar:

* Representasi Pengetahuan
* Penalaran

## Representasi Pengetahuan

Salah satu konsep penting dalam AI Simbolik adalah **pengetahuan**. Penting untuk membedakan pengetahuan dari *informasi* atau *data*. Misalnya, orang dapat mengatakan bahwa buku berisi pengetahuan karena seseorang dapat mempelajari buku dan menjadi ahli. Namun, apa yang terkandung dalam buku sebenarnya disebut *data*, dan dengan membaca buku serta mengintegrasikan data ini ke dalam model dunia kita, kita mengubah data tersebut menjadi pengetahuan.

> ✅ **Pengetahuan** adalah sesuatu yang tersimpan di dalam pikiran kita dan mewakili pemahaman kita tentang dunia. Pengetahuan diperoleh melalui proses **belajar** aktif, yang mengintegrasikan informasi yang kita terima ke dalam model dunia yang kita gunakan secara aktif.

Sering kali, kita tidak mendefinisikan pengetahuan secara ketat, tetapi mengaitkannya dengan konsep terkait lainnya menggunakan [Piramida DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Piramida ini mencakup konsep-konsep berikut:

* **Data** adalah sesuatu yang direpresentasikan dalam media fisik, seperti teks tertulis atau kata-kata yang diucapkan. Data ada secara terpisah dari manusia dan dapat diteruskan dari satu orang ke orang lain.
* **Informasi** adalah cara kita menafsirkan data di dalam pikiran. Misalnya, saat kita mendengar kata *komputer*, kita memiliki pemahaman tentang benda tersebut.
* **Pengetahuan** adalah informasi yang diintegrasikan ke dalam model dunia kita. Misalnya, setelah mengetahui apa itu komputer, kita mulai memiliki gagasan tentang cara kerjanya, harganya, dan kegunaannya. Jaringan konsep yang saling terkait ini membentuk pengetahuan kita.
* **Kebijaksanaan** adalah tingkat lain dari pemahaman kita tentang dunia, dan mewakili *meta-pengetahuan*, misalnya, pemahaman tentang bagaimana dan kapan pengetahuan sebaiknya digunakan.

<img src="../../../../translated_images/id/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Gambar [dari Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), Oleh Longlivetheux - Karya sendiri, CC BY-SA 4.0*

Dengan demikian, masalah **representasi pengetahuan** adalah menemukan cara yang efektif untuk merepresentasikan pengetahuan di dalam komputer dalam bentuk data, sehingga dapat digunakan secara otomatis. Hal ini dapat dilihat sebagai suatu spektrum:

![Spektrum representasi pengetahuan](../../../../translated_images/id/knowledge-spectrum.b60df631852c0217.webp)

> Gambar oleh [Dmitry Soshnikov](http://soshnikov.com)

* Di sisi kiri, terdapat jenis representasi pengetahuan yang sangat sederhana dan dapat digunakan komputer secara efektif. Yang paling sederhana adalah algoritmik, yaitu ketika pengetahuan direpresentasikan sebagai program komputer. Namun, ini bukan cara terbaik untuk merepresentasikan pengetahuan karena tidak fleksibel. Pengetahuan di dalam pikiran kita sering kali bersifat nonalgoritmik.
* Di sisi kanan, terdapat representasi seperti teks alami. Ini adalah bentuk yang paling kuat, tetapi tidak dapat digunakan untuk penalaran otomatis.

> ✅ Luangkan waktu sejenak untuk memikirkan bagaimana Anda merepresentasikan pengetahuan dalam pikiran dan mengubahnya menjadi catatan. Apakah ada format tertentu yang membantu Anda mengingatnya?

## Mengklasifikasikan Representasi Pengetahuan Komputer

Kita dapat mengklasifikasikan berbagai metode representasi pengetahuan komputer ke dalam kategori berikut:

* **Representasi jaringan** didasarkan pada fakta bahwa di dalam pikiran kita terdapat jaringan konsep yang saling terkait. Kita dapat mencoba mereproduksi jaringan yang sama sebagai graf di dalam komputer—yang disebut **jaringan semantik**.

1. **Triplet Objek-Atribut-Nilai** atau **pasangan atribut-nilai**. Karena graf dapat direpresentasikan di dalam komputer sebagai daftar simpul dan sisi, kita dapat merepresentasikan jaringan semantik dengan daftar triplet yang berisi objek, atribut, dan nilai. Sebagai contoh, kita membuat triplet berikut tentang bahasa pemrograman:

Objek | Atribut | Nilai
-------|-----------|------
Python | adalah | Bahasa Bertipe Dinamis
Python | diciptakan oleh | Guido van Rossum
Python | sintaks blok | indentasi
Bahasa Bertipe Dinamis | mengaitkan | tipe dengan nilai saat runtime

> ✅ Pikirkan bagaimana triplet dapat digunakan untuk merepresentasikan jenis pengetahuan lainnya.

2. **Representasi hierarkis** menekankan fakta bahwa kita sering membuat hierarki objek di dalam pikiran. Misalnya, kita tahu bahwa kenari adalah burung, dan semua burung memiliki sayap. Kita juga memiliki gambaran tentang warna kenari pada umumnya dan kecepatan terbangnya.

   - **Representasi bingkai** didasarkan pada representasi setiap objek atau kelas objek sebagai sebuah **bingkai** yang berisi **slot**. Slot dapat memiliki nilai bawaan, batasan nilai, atau prosedur tersimpan yang dapat dipanggil untuk memperoleh nilai sebuah slot. Semua bingkai membentuk hierarki yang serupa dengan hierarki objek dalam bahasa pemrograman berorientasi objek.
   - **Skenario** adalah jenis bingkai khusus yang merepresentasikan situasi kompleks yang dapat berlangsung seiring waktu.

**Python**

Slot | Nilai | Nilai bawaan | Rentang |
-----|-------|---------------|----------|
Nama | Python | | |
Adalah | Bahasa Bertipe Dinamis | | |
Format Variabel | | CamelCase | |
Panjang Program | | | 5–5000 baris |
Sintaks Blok | Indentasi | | |

3. **Representasi prosedural** didasarkan pada representasi pengetahuan sebagai daftar tindakan yang dapat dijalankan ketika kondisi tertentu terjadi.
   - Aturan produksi adalah pernyataan jika-maka yang memungkinkan kita menarik kesimpulan. Misalnya, aturan sederhana dapat berbunyi **JIKA** seekor hewan memiliki bulu **MAKA** klasifikasikan hewan itu sebagai burung. Aturan di dunia nyata biasanya memiliki pengecualian, jadi para ahli perlu meninjaunya sebelum sistem mengandalkannya.
   - Algoritma dapat dianggap sebagai bentuk lain dari representasi prosedural, meskipun hampir tidak pernah digunakan secara langsung dalam sistem berbasis pengetahuan.

4. **Logika** pertama kali diajukan oleh Aristoteles sebagai cara untuk merepresentasikan pengetahuan universal manusia.
   - Logika Predikat sebagai teori matematika terlalu kaya untuk dihitung secara komputasional, sehingga biasanya digunakan sebagian saja, seperti klausa Horn yang digunakan dalam Prolog.
   - Logika Deskripsi adalah keluarga sistem logika yang digunakan untuk merepresentasikan dan menalar hierarki objek serta representasi pengetahuan terdistribusi seperti *web semantik*.

## Sistem Pakar

Salah satu keberhasilan awal AI simbolik adalah apa yang disebut **sistem pakar** —sistem komputer yang dirancang untuk bertindak sebagai pakar dalam suatu bidang masalah yang terbatas. Sistem ini didasarkan pada **basis pengetahuan** yang diekstrak dari satu atau lebih pakar manusia, serta memiliki **mesin inferensi** yang melakukan penalaran berdasarkan pengetahuan tersebut.

![Arsitektur Manusia](../../../../translated_images/id/arch-human.5d4d35f1bba3ab1c.webp) | ![Sistem Berbasis Pengetahuan](../../../../translated_images/id/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Struktur sederhana sistem saraf manusia | Arsitektur sistem berbasis pengetahuan

Sistem pakar dibangun menyerupai sistem penalaran manusia, yang memiliki **memori jangka pendek** dan **memori jangka panjang**. Demikian pula, dalam sistem berbasis pengetahuan, kita membedakan komponen-komponen berikut:

* **Memori masalah**: berisi pengetahuan tentang masalah yang sedang diselesaikan, misalnya suhu atau tekanan darah pasien, apakah ia mengalami peradangan atau tidak, dan sebagainya. Pengetahuan ini juga disebut **pengetahuan statis**, karena berisi gambaran tentang hal-hal yang saat ini kita ketahui mengenai masalah tersebut—yang disebut *keadaan masalah*.
* **Basis pengetahuan**: merepresentasikan pengetahuan jangka panjang tentang suatu bidang masalah. Pengetahuan ini diekstrak secara manual dari para pakar manusia dan tidak berubah dari satu konsultasi ke konsultasi berikutnya. Karena memungkinkan kita berpindah dari satu keadaan masalah ke keadaan lainnya, pengetahuan ini juga disebut **pengetahuan dinamis**.
* **Mesin inferensi**: mengatur seluruh proses pencarian di ruang keadaan masalah, dengan mengajukan pertanyaan kepada pengguna bila diperlukan. Mesin ini juga bertanggung jawab menemukan aturan yang tepat untuk diterapkan pada setiap keadaan.

Sebagai contoh, mari kita lihat sistem pakar berikut untuk menentukan jenis hewan berdasarkan ciri-ciri fisiknya:

![Pohon AND-OR](../../../../translated_images/id/AND-OR-Tree.5592d2c70187f283.webp)

> Gambar oleh [Dmitry Soshnikov](http://soshnikov.com)

Diagram ini disebut **pohon AND-OR**, dan merupakan representasi grafis dari sekumpulan aturan produksi. Menggambar pohon berguna pada tahap awal ekstraksi pengetahuan dari pakar. Untuk merepresentasikan pengetahuan di dalam komputer, penggunaan aturan lebih praktis:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Anda dapat melihat bahwa setiap kondisi di sisi kiri aturan dan tindakannya pada dasarnya merupakan triplet objek-atribut-nilai (OAV) . **Memori kerja** berisi kumpulan triplet OAV yang berkaitan dengan masalah yang sedang diselesaikan. Sebuah **mesin aturan** mencari aturan yang kondisinya terpenuhi dan menerapkannya, lalu menambahkan triplet lain ke memori kerja.

> ✅ Buat pohon AND-OR Anda sendiri tentang topik yang Anda sukai!

### Inferensi Maju vs. Mundur

Proses yang dijelaskan di atas disebut **inferensi maju**. Proses ini dimulai dengan beberapa data awal tentang masalah yang tersedia di memori kerja, lalu menjalankan putaran penalaran berikut:

1. Jika atribut sasaran terdapat di memori kerja, berhenti dan berikan hasilnya
2. Cari semua aturan yang kondisinya saat ini terpenuhi—dapatkan **himpunan konflik** aturan.
3. Lakukan **resolusi konflik** —pilih satu aturan yang akan dijalankan pada langkah ini. Ada berbagai strategi resolusi konflik:
   - Pilih aturan pertama yang dapat diterapkan dalam basis pengetahuan
   - Pilih aturan secara acak
   - Pilih aturan yang *lebih spesifik* yaitu aturan yang memenuhi kondisi terbanyak di "sisi kiri" (LHS)
4. Terapkan aturan yang dipilih dan masukkan pengetahuan baru ke dalam keadaan masalah
5. Ulangi dari langkah 1.

Namun, dalam beberapa kasus, kita mungkin ingin memulai tanpa pengetahuan apa pun tentang masalah tersebut dan mengajukan pertanyaan yang membantu kita mencapai kesimpulan. Misalnya, saat melakukan diagnosis medis, biasanya kita tidak melakukan semua analisis medis terlebih dahulu sebelum mulai mendiagnosis pasien. Sebaliknya, kita ingin melakukan analisis ketika keputusan perlu dibuat.

Proses ini dapat dimodelkan menggunakan **inferensi mundur**. Proses ini didorong oleh **tujuan** —nilai atribut yang ingin kita temukan:

1. Pilih semua aturan yang dapat memberikan nilai suatu tujuan (yaitu aturan yang memiliki tujuan di RHS ("sisi kanan")) —sebagai himpunan konflik
1. Jika tidak ada aturan untuk atribut ini, atau ada aturan yang menyatakan bahwa nilainya harus ditanyakan kepada pengguna, tanyakan nilainya. Jika tidak:
1. Gunakan strategi resolusi konflik untuk memilih satu aturan yang akan digunakan sebagai *hipotesis* —kita akan mencoba membuktikannya
1. Ulangi proses secara rekursif untuk semua atribut di LHS aturan, dengan mencoba membuktikannya sebagai tujuan
1. Jika proses gagal kapan saja, gunakan aturan lain pada langkah 3.

> ✅ Dalam situasi apa inferensi maju lebih tepat digunakan? Bagaimana dengan inferensi mundur?

### Menerapkan Sistem Pakar

Sistem pakar dapat diterapkan menggunakan berbagai alat:

* Memprogramnya langsung dalam bahasa pemrograman tingkat tinggi. Ini bukan gagasan terbaik karena keunggulan utama sistem berbasis pengetahuan adalah pemisahan pengetahuan dari inferensi. Pakar di bidang masalah tersebut seharusnya dapat menulis aturan tanpa memahami detail proses inferensi.
* Menggunakan **shell sistem pakar**, yaitu sistem yang dirancang khusus untuk diisi dengan pengetahuan menggunakan bahasa representasi pengetahuan tertentu.

## ✍️ Latihan: Inferensi Hewan

Lihat [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) untuk contoh penerapan sistem pakar dengan inferensi maju dan mundur.

> **Catatan**: Contoh ini cukup sederhana dan hanya memberikan gambaran tentang seperti apa sistem pakar itu. Saat mulai membuat sistem seperti ini, Anda baru akan melihat perilaku yang tampak *cerdas* setelah mencapai jumlah aturan tertentu, sekitar 200 atau lebih. Pada titik tertentu, aturan menjadi terlalu rumit untuk diingat semuanya, dan Anda mungkin mulai bertanya-tanya mengapa sistem mengambil keputusan tertentu. Namun, karakteristik penting dari sistem berbasis pengetahuan adalah Anda selalu dapat *menjelaskan* secara tepat bagaimana keputusan apa pun dibuat.

## Ontologi dan Web Semantik

Pada akhir abad ke-20, muncul inisiatif untuk menggunakan representasi pengetahuan guna memberi anotasi pada sumber daya internet, sehingga sumber daya yang sesuai dengan kueri yang sangat spesifik dapat ditemukan. Inisiatif ini disebut **Web Semantik**, dan mengandalkan beberapa konsep:

- Representasi pengetahuan khusus yang didasarkan pada **[logika deskripsi](https://en.wikipedia.org/wiki/Description_logic)** (DL). Representasi ini mirip dengan representasi pengetahuan berbasis bingkai karena membangun hierarki objek beserta propertinya, tetapi memiliki semantik logis formal dan inferensi. Terdapat banyak jenis DL yang menyeimbangkan daya ekspresif dengan kompleksitas algoritmik inferensi.
- Representasi pengetahuan terdistribusi, dengan semua konsep direpresentasikan oleh pengenal global yang disebut IRI, sehingga hierarki pengetahuan dapat dibuat dan menjangkau seluruh internet.
- Sekumpulan standar untuk deskripsi pengetahuan: RDF (Resource Description Framework), RDFS (RDF Schema), dan OWL (Web Ontology Language). RDF dapat ditulis dalam beberapa format teks, seperti Turtle dan RDF/XML, jadi tidak terbatas pada XML.

Konsep inti dalam Web Semantik adalah konsep **Ontologi**. yang merujuk pada spesifikasi eksplisit suatu domain masalah menggunakan representasi pengetahuan formal. Ontologi paling sederhana bisa berupa hierarki objek dalam domain masalah, tetapi ontologi yang lebih kompleks akan mencakup aturan yang dapat digunakan untuk melakukan inferensi.

RDF menyimpan setiap fakta sebagai **tripel**: subjek, predikat, objek. Subjek dan predikat biasanya diidentifikasi menggunakan IRI, yang bentuknya mirip alamat web. Objeknya bisa berupa IRI atau nilai biasa, seperti tanggal. Sebagai contoh, tripel ilustratif berikut memberikan tanggal pembuatan dan kreatornya:

<img src="../../../../translated_images/id/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Pengidentifikasi `example.com` bersifat ilustratif, bukan istilah terstandardisasi. Pengidentifikasi kreator adalah istilah dari kosakata Dublin Core.

Tripel RDF menyerupai tripel objek-atribut-nilai yang dibahas sebelumnya dalam pelajaran ini, tetapi menggunakan nama yang berbeda. Subjek RDF berperan sebagai objek sebelumnya, predikat berperan sebagai atribut, dan objek RDF berperan sebagai nilai.

Dalam kasus yang lebih kompleks, jika kita ingin mendefinisikan daftar kreator, kita dapat menggunakan beberapa struktur data yang didefinisikan dalam RDF.

<img src="../../../../translated_images/id/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Diagram di atas oleh [Dmitry Soshnikov](http://soshnikov.com)

Kemajuan dalam membangun Web Semantik agak melambat akibat keberhasilan mesin pencari dan teknik pemrosesan bahasa alami, yang memungkinkan ekstraksi data terstruktur dari teks. Namun, di beberapa bidang masih ada upaya signifikan untuk memelihara ontologi dan basis pengetahuan. Berikut beberapa proyek yang patut diperhatikan:

* [WikiData](https://wikidata.org/) adalah kumpulan basis pengetahuan yang dapat dibaca mesin dan terkait dengan Wikipedia. Sebagian besar datanya ditambang dari *kotak info*, yang merupakan bagian konten terstruktur di dalam halaman Wikipedia. Anda dapat [mengueri](https://query.wikidata.org/) wikidata menggunakan SPARQL, bahasa kueri khusus untuk Web Semantik. Berikut contoh kueri yang menampilkan warna mata paling populer di antara manusia:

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

* [DBpedia](https://www.dbpedia.org/) adalah upaya lain yang serupa dengan WikiData.

> ✅ Jika Anda ingin bereksperimen dengan membuat ontologi sendiri, atau membuka ontologi yang sudah ada, ada editor ontologi visual hebat bernama [Protégé](https://protege.stanford.edu/). Unduh aplikasinya atau gunakan secara daring.

<img src="../../../../translated_images/id/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Editor Web Protégé terbuka dengan ontologi Keluarga Romanov. Tangkapan layar oleh Dmitry Soshnikov*

## ✍️ Latihan: Ontologi Keluarga


Lihat [buku catatan ontologi keluarga](FamilyOntology.ipynb) untuk contoh penggunaan teknik Web Semantik dalam menalar hubungan keluarga. Kita akan menggunakan pohon keluarga yang direpresentasikan dalam format GEDCOM umum dan ontologi hubungan keluarga untuk membangun graf semua hubungan keluarga bagi sekumpulan individu tertentu.

## Graf Konsep Microsoft

Dalam kebanyakan kasus, ontologi dibuat dengan cermat secara manual. Namun, ontologi juga dapat **ditambang** dari data tidak terstruktur, misalnya dari teks bahasa alami.

Salah satu upaya semacam itu dilakukan oleh Microsoft Research dan menghasilkan [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (proyek riset Probase).

Ini adalah kumpulan besar entitas yang dikelompokkan menggunakan `is-a` hubungan. Ini memungkinkan kita menjawab pertanyaan seperti "Apa itu Microsoft?"—jawabannya bisa berupa "sebuah perusahaan dengan probabilitas 0,87, dan sebuah merek dengan probabilitas 0,75".

Proyek aslinya juga menerbitkan berkas teks pasangan entitas yang dapat diunduh. Latihan di bawah ini menggunakan ConceptNet, bukan API Microsoft Concept Graph yang asli.

## ✍️ Latihan: Graf Konsep

Coba [buku catatan Graf Konsep](MSConceptGraph.ipynb) untuk menjelajahi bagaimana relasi ConceptNet dapat membantu mengelompokkan artikel berita ke dalam beberapa kategori.

## Kesimpulan

Saat ini, AI sering dianggap sebagai sinonim dari *Pembelajaran Mesin* atau *Jaringan Neural*. Namun, manusia juga menunjukkan kemampuan penalaran eksplisit, yang saat ini belum ditangani oleh jaringan neural. Dalam proyek dunia nyata, penalaran eksplisit masih digunakan untuk melakukan tugas yang memerlukan penjelasan atau memungkinkan perilaku sistem diubah dengan cara yang terkendali.

## 🚀 Tantangan

Dalam buku catatan Ontologi Keluarga yang terkait dengan pelajaran ini, ada kesempatan untuk bereksperimen dengan relasi keluarga lainnya. Cobalah menemukan hubungan baru antara orang-orang dalam pohon keluarga.

## [Kuis pascapelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Tinjauan & Belajar Mandiri

Lakukan riset di internet untuk menemukan bidang-bidang tempat manusia berupaya mengukur dan mengodifikasi pengetahuan. Pelajari Taksonomi Bloom, lalu telusuri sejarah untuk mengetahui bagaimana manusia berusaha memahami dunia mereka. Jelajahi karya Linnaeus dalam menyusun taksonomi organisme, dan amati cara Dmitri Mendeleev membuat sistem untuk mendeskripsikan dan mengelompokkan unsur kimia. Contoh menarik lainnya apa yang dapat Anda temukan?

**Tugas**: [Membangun Ontologi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->