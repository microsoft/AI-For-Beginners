# Pengantar Jaringan Saraf. Perceptron Berlapis

Pada bagian sebelumnya, Anda telah mempelajari model jaringan saraf yang paling sederhana—perceptron satu lapis, yaitu model klasifikasi linear dua kelas.

Pada bagian ini, kita akan mengembangkan model tersebut menjadi kerangka kerja yang lebih fleksibel, sehingga kita dapat:

* melakukan **klasifikasi multikelas** selain klasifikasi dua kelas
* menyelesaikan **masalah regresi** selain klasifikasi
* memisahkan kelas-kelas yang tidak dapat dipisahkan secara linear

Kita juga akan mengembangkan kerangka kerja modular kita sendiri dengan Python yang memungkinkan kita membangun berbagai arsitektur jaringan saraf.

## [Kuis sebelum pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalisasi Pembelajaran Mesin

Mari kita mulai dengan memformalkan masalah Pembelajaran Mesin. Misalkan kita memiliki kumpulan data pelatihan **X** dengan label **Y**, dan kita perlu membangun model *f* yang akan menghasilkan prediksi seakurat mungkin. Kualitas prediksi diukur dengan **fungsi kerugian** &lagran;. Fungsi kerugian berikut sering digunakan:

* Untuk masalah regresi, ketika kita perlu memprediksi sebuah angka, kita dapat menggunakan **galat absolut** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, atau **galat kuadrat** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Untuk klasifikasi, kita dapat mengukur **kerugian 0-1**, yaitu proporsi prediksi yang salah. Untuk klasifikasi satu label biasa, nilainya sama dengan 1 dikurangi akurasi. Untuk pelatihan dengan penurunan gradien, biasanya digunakan fungsi kerugian yang dapat diturunkan, seperti **kerugian logistik** sebagai gantinya.

Untuk perceptron satu lapis, fungsi *f* didefinisikan sebagai fungsi linear *f(x)=wx+b* (di sini *w* adalah matriks bobot, *x* adalah vektor fitur masukan, dan *b* adalah vektor bias). Untuk berbagai arsitektur jaringan saraf, fungsi ini dapat memiliki bentuk yang lebih kompleks.

> Dalam klasifikasi, keluaran jaringan biasanya diharapkan berupa probabilitas kelas yang bersesuaian. Untuk mengubah angka sembarang menjadi probabilitas (misalnya, untuk menormalisasi keluaran), kita sering menggunakan **softmax** fungsi &sigma;, dan fungsi *f* menjadi *f(x)=&sigma;(wx+b)*

Dalam definisi *f* di atas, *w* dan *b* disebut **parameter** &theta;=⟨*w,b*⟩. Dengan kumpulan data ⟨**X**,**Y**⟩, kita dapat menghitung galat keseluruhan pada seluruh kumpulan data sebagai fungsi dari parameter &theta;.

> ✅ **Tujuan pelatihan jaringan saraf adalah meminimalkan galat dengan mengubah-ubah parameter &theta;**

## Optimasi dengan Penurunan Gradien

Terdapat metode optimasi fungsi terkenal yang disebut **penurunan gradien**. Gagasannya adalah kita dapat menghitung turunan (yang dalam kasus multidimensi disebut **gradien**) dari fungsi kerugian terhadap parameter, lalu mengubah parameter sedemikian rupa agar galat berkurang. Hal ini dapat diformalkan sebagai berikut:

* Inisialisasi parameter dengan beberapa nilai acak w<sup>(0)</sup>, b<sup>(0)</sup>
* Ulangi langkah berikut berkali-kali:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Selama pelatihan, langkah optimasi seharusnya dihitung dengan mempertimbangkan seluruh kumpulan data (ingat bahwa kerugian dihitung sebagai jumlah dari seluruh sampel pelatihan). Namun, dalam praktiknya kita menggunakan bagian-bagian kecil dari kumpulan data yang disebut **minibatch**, dan menghitung gradien berdasarkan subset data. Karena subset dipilih secara acak setiap kali, metode ini disebut **penurunan gradien stokastik** (SGD).

## Perceptron Berlapis dan Propagasi Balik

Jaringan satu lapis, seperti yang telah kita lihat di atas, mampu mengklasifikasikan kelas-kelas yang dapat dipisahkan secara linear. Untuk membangun model yang lebih kaya, kita dapat menggabungkan beberapa lapisan jaringan. Secara matematis, ini berarti fungsi *f* akan memiliki bentuk yang lebih kompleks dan dihitung dalam beberapa langkah:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Di sini, &alpha; adalah sebuah **fungsi aktivasi nonlinier**, &sigma; adalah fungsi softmax, dan parameter &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritme penurunan gradien tetap sama, tetapi gradien akan lebih sulit dihitung. Dengan menggunakan aturan rantai untuk diferensiasi, kita dapat menghitung turunan sebagai berikut:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Aturan rantai untuk diferensiasi digunakan untuk menghitung turunan fungsi kerugian terhadap parameter.

Perhatikan bahwa bagian paling kiri dari semua ekspresi tersebut sama, sehingga kita dapat menghitung turunan secara efisien mulai dari fungsi kerugian dan bergerak "mundur" melalui graf komputasi. Perhitungan gradien ini disebut **propagasi balik**, atau 'backprop'; pengoptimal seperti penurunan gradien kemudian menggunakan gradien untuk memperbarui parameter.

<img alt="compute graph" src="../../../../../translated_images/id/ComputeGraphGrad.4626252c0de03507.webp"/>

> Gambar oleh [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Kita akan membahas backprop dengan lebih terperinci dalam contoh notebook kita.  

## Kesimpulan

Dalam pelajaran ini, kita telah membangun pustaka jaringan saraf sendiri dan menggunakannya untuk tugas klasifikasi dua dimensi yang sederhana.

## 🚀 Tantangan

Dalam notebook pendamping, Anda akan menerapkan kerangka kerja sendiri untuk membangun dan melatih perceptron berlapis. Anda akan dapat melihat secara terperinci cara kerja jaringan saraf modern.

Lanjutkan ke [OwnFramework](OwnFramework.ipynb) notebook dan ikuti langkah-langkahnya.

## [Kuis setelah pelajaran](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Tinjauan & Belajar Mandiri

Propagasi balik adalah algoritme umum yang digunakan dalam AI dan ML, dan layak dipelajari [lebih lanjut](https://wikipedia.org/wiki/Backpropagation)

## [Tugas](lab/README.md)

Dalam lab ini, Anda diminta menggunakan kerangka kerja yang telah Anda bangun dalam pelajaran ini untuk menyelesaikan klasifikasi digit tulisan tangan MNIST.

* [Petunjuk](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->