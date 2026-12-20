# Pengenalan kepada Rangkaian Neural. Perceptron Berbilang Lapisan

Dalam bahagian sebelumnya, anda telah mempelajari tentang model rangkaian neural yang paling ringkas — perceptron satu lapisan, iaitu model pengelasan linear dua kelas.

Dalam bahagian ini, kita akan mengembangkan model ini menjadi rangka kerja yang lebih fleksibel, yang membolehkan kita:

* melakukan **pengelasan berbilang kelas** selain pengelasan dua kelas
* menyelesaikan **masalah regresi** selain pengelasan
* mengasingkan kelas yang tidak boleh dipisahkan secara linear

Kita juga akan membangunkan rangka kerja modular kita sendiri dalam Python yang membolehkan kita membina seni bina rangkaian neural yang berbeza.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Pemformalan Pembelajaran Mesin

Mari kita mulakan dengan memformalkan masalah Pembelajaran Mesin. Katakan kita mempunyai set data latihan **X** dengan label **Y**, dan kita perlu membina model *f* yang akan menghasilkan ramalan yang paling tepat. Kualiti ramalan diukur menggunakan **fungsi kehilangan** &lagran;. Fungsi kehilangan berikut sering digunakan:

* Bagi masalah regresi, apabila kita perlu meramalkan suatu nombor, kita boleh menggunakan **ralat mutlak** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, atau **ralat kuasa dua** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Bagi pengelasan, kita boleh mengukur **kehilangan 0-1**, pecahan ramalan yang salah. Bagi pengelasan biasa dengan satu label, nilainya bersamaan dengan 1 tolak ketepatan. Untuk latihan menggunakan penurunan kecerunan, kehilangan boleh terbit seperti **kehilangan logistik** lazimnya digunakan sebagai ganti.

Bagi perceptron satu lapisan, fungsi *f* ditakrifkan sebagai fungsi linear *f(x)=wx+b* (di sini *w* ialah matriks pemberat, *x* ialah vektor ciri input, dan *b* ialah vektor bias). Bagi seni bina rangkaian neural yang berbeza, fungsi ini boleh mempunyai bentuk yang lebih kompleks.

> Dalam kes pengelasan, selalunya adalah diingini untuk mendapatkan kebarangkalian bagi kelas yang sepadan sebagai output rangkaian. Untuk menukar nombor sewenang-wenangnya kepada kebarangkalian (contohnya untuk menormalkan output), kita sering menggunakan **softmax** fungsi &sigma;, dan fungsi *f* menjadi *f(x)=&sigma;(wx+b)*

Dalam takrif bagi *f* di atas, *w* dan *b* dipanggil **parameter** &theta;=⟨*w,b*⟩. Berdasarkan set data ⟨**X**,**Y**⟩, kita boleh mengira ralat keseluruhan pada seluruh set data sebagai fungsi parameter &theta;.

> ✅ **Matlamat latihan rangkaian neural adalah untuk meminimumkan ralat dengan mengubah parameter &theta;**

## Pengoptimuman Penurunan Kecerunan

Terdapat kaedah pengoptimuman fungsi yang terkenal, dipanggil **penurunan kecerunan**. Ideanya ialah kita boleh mengira terbitan (yang dalam kes berbilang dimensi dipanggil **kecerunan**) bagi fungsi kehilangan terhadap parameter, dan mengubah parameter sedemikian rupa supaya ralat berkurang. Hal ini boleh diformalkan seperti berikut:

* Mulakan parameter dengan beberapa nilai rawak w<sup>(0)</sup>, b<sup>(0)</sup>
* Ulangi langkah berikut berkali-kali:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Semasa latihan, langkah pengoptimuman sepatutnya dikira dengan mengambil kira keseluruhan set data (ingat bahawa kehilangan dikira sebagai jumlah merentas semua sampel latihan). Walau bagaimanapun, dalam amalan kita mengambil bahagian kecil daripada set data yang dipanggil **kelompok mini**, dan mengira kecerunan berdasarkan subset data. Oleh sebab subset dipilih secara rawak setiap kali, kaedah ini dipanggil **penurunan kecerunan stokastik** (SGD).

## Perceptron Berbilang Lapisan dan Perambatan Balik

Rangkaian satu lapisan, seperti yang telah kita lihat di atas, mampu mengelaskan kelas yang boleh dipisahkan secara linear. Untuk membina model yang lebih kaya, kita boleh menggabungkan beberapa lapisan rangkaian. Dari segi matematik, ini bermakna fungsi *f* akan mempunyai bentuk yang lebih kompleks dan akan dikira dalam beberapa langkah:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Di sini, &alpha; ialah suatu **fungsi pengaktifan tak linear**, &sigma; ialah fungsi softmax, dan parameter &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritma penurunan kecerunan kekal sama, tetapi pengiraan kecerunan akan menjadi lebih sukar. Berdasarkan peraturan pembezaan rantai, kita boleh mengira terbitan seperti berikut:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Peraturan pembezaan rantai digunakan untuk mengira terbitan fungsi kehilangan terhadap parameter.

Perhatikan bahawa bahagian paling kiri bagi semua ungkapan ini adalah sama, maka kita boleh mengira terbitan dengan cekap, bermula daripada fungsi kehilangan dan bergerak "ke belakang" melalui graf pengiraan. Pengiraan kecerunan ini dipanggil **perambatan balik**, atau 'backprop'; pengoptimum seperti penurunan kecerunan kemudian menggunakan kecerunan untuk mengemas kini parameter.

<img alt="compute graph" src="../../../../../translated_images/ms/ComputeGraphGrad.4626252c0de03507.webp"/>

> Imej oleh [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Kita akan membincangkan backprop dengan lebih terperinci dalam contoh notebook kita.  

## Kesimpulan

Dalam pelajaran ini, kita telah membina pustaka rangkaian neural kita sendiri dan menggunakannya untuk tugasan pengelasan dua dimensi yang ringkas.

## 🚀 Cabaran

Dalam notebook yang disertakan, anda akan melaksanakan rangka kerja anda sendiri untuk membina dan melatih perceptron berbilang lapisan. Anda akan dapat melihat dengan terperinci cara rangkaian neural moden beroperasi.

Teruskan ke [OwnFramework](OwnFramework.ipynb) notebook dan ikuti langkah-langkahnya.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Ulasan & Pembelajaran Kendiri

Perambatan balik ialah algoritma lazim yang digunakan dalam AI dan ML, yang wajar dikaji [dengan lebih terperinci](https://wikipedia.org/wiki/Backpropagation)

## [Tugasan](lab/README.md)

Dalam makmal ini, anda diminta menggunakan rangka kerja yang anda bina dalam pelajaran ini untuk menyelesaikan pengelasan digit tulisan tangan MNIST.

* [Arahan](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->