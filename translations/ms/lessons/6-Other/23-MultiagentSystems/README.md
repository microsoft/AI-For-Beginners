# Sistem Multi-Agen

Salah satu cara yang mungkin untuk mencapai kecerdasan ialah pendekatan yang dipanggil **emergen** (atau **sinergistik**) , yang berdasarkan fakta bahawa tingkah laku gabungan banyak ejen yang agak ringkas boleh menghasilkan tingkah laku keseluruhan yang lebih kompleks (atau pintar) bagi sistem secara keseluruhan. Secara teori, hal ini berdasarkan prinsip [Kecerdasan Kolektif](https://en.wikipedia.org/wiki/Collective_intelligence), [Emergentisme](https://en.wikipedia.org/wiki/Emergentism) dan [Sibernetik Evolusi](https://en.wikipedia.org/wiki/Global_brain), yang menyatakan bahawa sistem peringkat lebih tinggi memperoleh nilai tambah apabila digabungkan dengan betul daripada sistem peringkat lebih rendah (yang dipanggil *prinsip peralihan metasistem*).

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Bidang **Sistem Multi-Agen** muncul dalam AI pada tahun 1990-an sebagai tindak balas terhadap perkembangan Internet dan sistem teragih. Salah satu buku teks AI klasik, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), menumpukan pada pandangan AI klasik dari sudut sistem multiagen.

Teras pendekatan multiagen ialah konsep **Ejen** — entiti yang hidup dalam suatu **persekitaran**, yang boleh dicerap dan dikenainya tindakan. Ini ialah takrif yang sangat luas, dan terdapat banyak jenis serta pengelasan ejen yang berbeza:

* Mengikut keupayaan penaakulan:
   - **Reaktif** ejen biasanya mempunyai tingkah laku jenis permintaan-tindak balas yang ringkas
   - **Deliberatif** ejen menggunakan sejenis penaakulan logik dan/atau keupayaan merancang
* Mengikut tempat ejen melaksanakan kodnya:
   - **Statik** ejen beroperasi pada nod rangkaian khusus
   - **Mudah alih** ejen boleh memindahkan kodnya antara nod rangkaian
* Mengikut tingkah lakunya:
   - **Ejen pasif** tidak mempunyai matlamat khusus. Ejen sedemikian boleh bertindak balas terhadap rangsangan luaran, tetapi tidak akan memulakan sebarang tindakan sendiri. 
   - **Ejen aktif** mempunyai matlamat yang ingin dicapai
   - **Ejen kognitif** melibatkan perancangan dan penaakulan yang kompleks

Sistem multi-agen kini digunakan dalam pelbagai aplikasi:

* Dalam permainan, banyak watak bukan pemain menggunakan sejenis AI dan boleh dianggap sebagai ejen pintar
* Dalam penerbitan video, pemaparan adegan 3D kompleks yang melibatkan orang ramai biasanya dilakukan menggunakan simulasi multi-agen
* Dalam pemodelan sistem, pendekatan multi-agen digunakan untuk mensimulasikan tingkah laku model yang kompleks. Contohnya, pendekatan multi-agen telah berjaya digunakan untuk meramalkan penyebaran penyakit COVID-19 di seluruh dunia. Pendekatan yang sama boleh digunakan untuk memodelkan trafik di bandar dan melihat tindak balasnya terhadap perubahan peraturan lalu lintas.
* Dalam sistem automasi kompleks, setiap peranti boleh bertindak sebagai ejen bebas, yang menjadikan keseluruhan sistem kurang monolitik dan lebih teguh.

Kita tidak akan menghabiskan banyak masa untuk mendalami sistem multi-agen, tetapi mari kita lihat satu contoh **Pemodelan Multi-Agen**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) ialah persekitaran pemodelan multi-agen berdasarkan versi yang diubah suai daripada bahasa pengaturcaraan [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Bahasa ini dibangunkan untuk mengajar konsep pengaturcaraan kepada kanak-kanak, dan membolehkan anda mengawal ejen yang dipanggil **turtle**, yang boleh bergerak sambil meninggalkan jejak. Ini membolehkan penciptaan bentuk geometri yang kompleks, iaitu cara yang sangat visual untuk memahami tingkah laku ejen.

Dalam NetLogo, kita boleh mencipta banyak turtle menggunakan perintah `create-turtles` Kita kemudian boleh mengarahkan semua turtle untuk melakukan beberapa tindakan (dalam contoh di bawah, setiap turtle bergerak ke hadapan sebanyak 10 langkah):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Sudah tentu, tidak menarik jika semua turtle melakukan perkara yang sama, jadi kita boleh `ask` mengumpulkan turtle, contohnya yang berada di sekitar titik tertentu. Kita juga boleh mencipta turtle daripada *baka* yang berbeza menggunakan perintah `breed [cats cat]` Di sini `cat` ialah nama baka, dan kita perlu menentukan perkataan tunggal dan jamak, kerana arahan yang berbeza menggunakan bentuk yang berbeza demi kejelasan.

> ✅ Kita tidak akan mempelajari bahasa NetLogo itu sendiri — anda boleh mengunjungi sumber hebat [Kamus NetLogo Interaktif untuk Pemula](https://ccl.northwestern.edu/netlogo/bind/) jika anda berminat untuk mengetahui lebih lanjut.

Anda boleh [memuat turun](https://ccl.northwestern.edu/netlogo/download.shtml) dan memasang NetLogo untuk mencubanya.

### Pustaka Model

Satu perkara hebat tentang NetLogo ialah ia mengandungi pustaka model berfungsi yang boleh anda cuba. Pergi ke **Fail &rightarrow; Pustaka Model**, dan anda boleh memilih daripada banyak kategori model.

<img alt="NetLogo Models Library" src="../../../../../translated_images/ms/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Petikan skrin pustaka model oleh Dmitry Soshnikov

Anda boleh membuka salah satu model, contohnya **Biologi &rightarrow; Pergerakan Berkumpulan**.

### Prinsip Utama

Selepas membuka model, anda akan dibawa ke skrin utama NetLogo. Berikut ialah contoh model yang menerangkan populasi serigala dan biri-biri dengan sumber yang terhad (rumput).

![Skrin Utama NetLogo](../../../../../translated_images/ms/NetLogo-Main.32653711ec1a01b3.webp)

> Petikan skrin oleh Dmitry Soshnikov

Pada skrin ini, anda dapat melihat:

* Bahagian **Antara Muka** yang mengandungi:
  - Medan utama, tempat semua ejen berada
  - Pelbagai kawalan: butang, peluncur dan sebagainya
  - Graf yang boleh digunakan untuk memaparkan parameter simulasi
* Tab **Kod** yang mengandungi editor untuk menaip program NetLogo

Dalam kebanyakan kes, antara muka mempunyai butang **Persediaan** , yang memulakan keadaan simulasi, dan butang **Jalan** yang memulakan pelaksanaan. Butang ini dikendalikan oleh pengendali yang sepadan dalam kod, seperti berikut:

```netlogo
to go
...
end
```

Dunia NetLogo terdiri daripada objek berikut:

* **Ejen** (turtle) yang boleh bergerak merentasi medan dan melakukan sesuatu. Anda mengarahkan ejen menggunakan sintaks `ask turtles [...]` , dan kod dalam kurungan dilaksanakan oleh semua ejen dalam mod *turtle*.
* **Petak** ialah kawasan segi empat sama dalam medan yang menjadi tempat tinggal ejen. Anda boleh merujuk semua ejen pada petak yang sama, atau menukar warna petak dan beberapa sifat lain. Anda juga boleh menggunakan `ask patches` untuk melakukan sesuatu.
* **Pemerhati** ialah ejen unik yang mengawal dunia. Semua pengendali butang dilaksanakan dalam mod *pemerhati*.

> **Nota:** Dalam NetLogo, `ask` menghantar arahan kepada setiap ejen dalam kumpulan (seperti semua turtle) satu demi satu dalam susunan rawak, bukannya serentak. Susunan itu boleh mempengaruhi hasilnya (lihat [panduan pengaturcaraan NetLogo](https://docs.netlogo.org/programming.html#ask)). Walaupun begitu, menulis sedikit kod untuk ejen individu sudah cukup untuk menghasilkan tingkah laku kompleks dalam simulasi secara keseluruhan.

### Pergerakan Berkumpulan

Sebagai contoh tingkah laku multi-agen, mari kita lihat **[Pergerakan Berkumpulan](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Pergerakan berkumpulan ialah corak kompleks yang hampir sama dengan cara sekawan burung terbang. Apabila melihat mereka terbang, anda mungkin berfikir bahawa mereka mengikuti sejenis algoritma kolektif atau mempunyai suatu bentuk *kecerdasan kolektif*. Walau bagaimanapun, tingkah laku kompleks ini muncul apabila setiap ejen individu (dalam kes ini, seekor *burung*) hanya memerhatikan beberapa ejen lain yang berada dalam jarak dekat daripadanya dan mengikuti tiga peraturan mudah:

* **Penjajaran** - ia mengubah haluan ke arah purata arah pergerakan ejen jiran
* **Kesepaduan** - ia cuba bergerak ke arah purata kedudukan jiran (*tarikan jarak jauh*)
* **Pemisahan** - apabila terlalu dekat dengan burung lain, ia cuba menjauhkan diri (*tolakan jarak dekat*)

Anda boleh menjalankan contoh pergerakan berkumpulan dan memerhatikan tingkah lakunya. Anda juga boleh melaraskan parameter seperti *darjah pemisahan*, atau *jarak penglihatan*, yang menentukan sejauh mana setiap burung dapat melihat. Perhatikan bahawa jika jarak penglihatan dikurangkan kepada 0, semua burung menjadi buta dan pergerakan berkumpulan terhenti. Jika pemisahan dikurangkan kepada 0, semua burung berkumpul dalam satu barisan lurus.

> ✅ Beralih ke tab **Kod** dan lihat tempat tiga peraturan pergerakan berkumpulan — (penjajaran, kesepaduan dan pemisahan) — dilaksanakan dalam kod. Perhatikan bahawa kita hanya merujuk ejen yang berada dalam jarak penglihatan.

### Model Lain untuk Dilihat

Terdapat beberapa model menarik lain yang boleh anda cuba:

* **Seni &rightarrow; Bunga Api** menunjukkan bagaimana bunga api boleh dianggap sebagai tingkah laku kolektif aliran bunga api individu
* **Sains Sosial &rightarrow; Trafik Asas** dan **Sains Sosial &rightarrow; Trafik Grid** menunjukkan model trafik bandar pada grid 1D dan 2D, dengan atau tanpa lampu isyarat. Setiap kereta dalam simulasi mengikuti peraturan berikut:
   - Jika ruang di hadapannya kosong — memecut (sehingga mencapai kelajuan maksimum tertentu)
   - Jika terdapat halangan di hadapan — membrek (dan anda boleh melaraskan sejauh mana pemandu dapat melihat)
* **Sains Sosial &rightarrow; Majlis** menunjukkan bagaimana orang berkumpul semasa majlis koktel. Anda boleh mencari gabungan parameter yang menghasilkan peningkatan kebahagiaan kumpulan yang paling pantas.

Seperti yang dapat anda lihat daripada contoh ini, simulasi multi-agen boleh menjadi cara yang berguna untuk memahami tingkah laku sistem kompleks yang terdiri daripada individu yang mengikuti logik yang sama atau serupa. Ia juga boleh digunakan untuk mengawal ejen maya seperti [NPC](https://en.wikipedia.org/wiki/NPC) dalam permainan komputer atau ejen dalam dunia animasi 3D.

## Ejen Deliberatif

Ejen yang diterangkan di atas sangat ringkas, bertindak balas terhadap perubahan persekitaran menggunakan sejenis algoritma. Oleh itu, mereka ialah **ejen reaktif**. Walau bagaimanapun, kadangkala ejen boleh menaakul dan merancang tindakan mereka; dalam hal ini, mereka dipanggil ejen **deliberatif**.

Contoh hipotesis ialah ejen peribadi yang diminta merancang perjalanan. Ejen itu boleh menghubungi ejen lain yang dibenarkan untuk digunakan, seperti ejen syarikat penerbangan dan hotel, bagi mencari penerbangan yang tersedia serta harga hotel, lalu cuba merundingkan harga yang berpatutan. Sebelum menempah atau membayar apa-apa, ejen itu patut menunjukkan rancangan kepada pemiliknya dan menunggu kelulusan yang jelas. Akses dan tindakannya harus dihadkan kepada perkara yang diperlukan untuk tugasan tersebut.

Untuk berbuat demikian, ejen perlu **berkomunikasi**. Untuk komunikasi yang berjaya, mereka memerlukan:

* Beberapa **bahasa piawai untuk bertukar pengetahuan**, seperti [Format Pertukaran Pengetahuan](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) dan [Bahasa Pertanyaan dan Manipulasi Pengetahuan](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Bahasa-bahasa ini direka berdasarkan [teori Tindak Tutur](https://en.wikipedia.org/wiki/Speech_act).
* Bahasa-bahasa ini juga harus merangkumi beberapa **protokol untuk rundingan**, berdasarkan pelbagai **jenis lelongan**.
* Suatu **ontologi umum** untuk digunakan supaya mereka merujuk konsep yang sama dan mengetahui semantiknya
* Cara untuk **menemui** keupayaan ejen yang berbeza, juga berdasarkan sejenis ontologi

Ejen deliberatif jauh lebih kompleks berbanding ejen reaktif kerana mereka bukan sahaja bertindak balas terhadap perubahan persekitaran, malah perlu mampu *memulakan* tindakan. Salah satu seni bina yang dicadangkan untuk ejen deliberatif ialah ejen Belief-Desire-Intention yang dipanggil (BDI) :

* **Kepercayaan** membentuk satu set pengetahuan tentang persekitaran ejen. Pengetahuan ini boleh disusun sebagai pangkalan pengetahuan atau set peraturan yang boleh digunakan oleh ejen dalam situasi tertentu dalam persekitaran.
* **Keinginan** menentukan perkara yang ingin dilakukan oleh ejen, iaitu matlamatnya. Contohnya, matlamat ejen pembantu peribadi di atas ialah merancang perjalanan yang diluluskan pemiliknya, manakala matlamat ejen hotel ialah memaksimumkan keuntungan.
* **Niat** ialah tindakan khusus yang dirancang oleh ejen untuk mencapai matlamatnya. Tindakan biasanya mengubah persekitaran dan menyebabkan komunikasi dengan ejen lain.

Terdapat beberapa platform untuk membina sistem multi-agen, seperti [JADE](https://jade.tilab.com/). [Kertas ini](https://arxiv.org/pdf/2007.08961) mengandungi tinjauan tentang platform multi-agen, bersama-sama sejarah ringkas sistem multi-agen dan pelbagai senario penggunaannya.

## Kesimpulan

Sistem multi-agen boleh mengambil pelbagai bentuk dan digunakan dalam banyak aplikasi yang berbeza. 
Kesemuanya cenderung menumpukan pada tingkah laku individu ejen yang lebih ringkas dan menghasilkan tingkah laku keseluruhan sistem yang lebih kompleks melalui **kesan sinergistik**.

## 🚀 Cabaran

Bawa pelajaran ini ke dunia sebenar dan cuba merangka konsep sistem multi-agen yang dapat menyelesaikan masalah. Contohnya, apakah yang perlu dilakukan oleh sistem multi-agen untuk mengoptimumkan laluan bas sekolah? Bagaimanakah sistem sedemikian boleh berfungsi di kedai roti?

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Ulang Kaji & Pembelajaran Kendiri

Kaji penggunaan sistem jenis ini dalam industri. Pilih bidang seperti pembuatan atau industri permainan video dan ketahui cara sistem multi-agen boleh digunakan untuk menyelesaikan masalah khusus.

## [Tugasan NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->