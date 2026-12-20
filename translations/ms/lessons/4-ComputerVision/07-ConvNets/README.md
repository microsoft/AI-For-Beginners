# Rangkaian Neural Konvolusi

Kita telah melihat sebelum ini bahawa rangkaian neural cukup baik dalam mengendalikan imej, malah perceptron satu lapisan juga mampu mengecam digit tulisan tangan daripada set data MNIST dengan ketepatan yang munasabah. Walau bagaimanapun, set data MNIST sangat istimewa, dan semua digit berada di tengah-tengah imej, yang menjadikan tugas ini lebih mudah.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Dalam kehidupan sebenar, kita mahu dapat mengecam objek dalam gambar tanpa mengira lokasi tepatnya dalam imej. Penglihatan komputer berbeza daripada pengelasan umum, kerana apabila kita cuba mencari objek tertentu dalam gambar, kita mengimbas imej untuk mencari beberapa **corak** dan gabungannya. Contohnya, apabila mencari kucing, kita mungkin mula-mula mencari garisan mendatar, yang boleh membentuk misai, kemudian gabungan misai tertentu dapat memberitahu kita bahawa gambar itu sebenarnya gambar kucing. Kedudukan relatif dan kehadiran corak tertentu adalah penting, bukannya kedudukan tepatnya dalam imej.

Untuk mengekstrak corak, kita akan menggunakan konsep **penapis konvolusi**. Seperti yang anda ketahui, imej diwakili oleh matriks 2D, atau tensor 3D dengan kedalaman warna. Menggunakan penapis bermaksud kita mengambil **kernel penapis** matriks yang agak kecil, dan bagi setiap piksel dalam imej asal, kita mengira purata berwajaran dengan titik-titik bersebelahan. Kita boleh membayangkannya seperti tetingkap kecil yang meluncur merentasi seluruh imej, dan mempuratakan semua piksel berdasarkan pemberat dalam matriks kernel penapis.

![Penapis Tepi Menegak](../../../../../translated_images/ms/filter-vert.b7148390ca0bc356.webp) | ![Penapis Tepi Mendatar](../../../../../translated_images/ms/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Imej oleh Dmitry Soshnikov

Contohnya, jika kita menggunakan penapis tepi menegak dan tepi mendatar 3x3 pada digit MNIST, kita boleh mendapatkan sorotan (cth. nilai tinggi) di tempat terdapat tepi menegak dan mendatar dalam imej asal kita. Oleh itu, kedua-dua penapis itu boleh digunakan untuk "mencari" tepi. Begitu juga, kita boleh mereka bentuk pelbagai penapis untuk mencari corak aras rendah yang lain:

<img src="../../../../../translated_images/ms/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Imej daripada [Bank Penapis Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Walau bagaimanapun, kita bukan sahaja boleh mereka bentuk penapis secara manual untuk mengekstrak corak tertentu, malah kita juga boleh mereka bentuk rangkaian supaya ia mempelajari corak secara automatik. Inilah salah satu idea utama di sebalik CNN.

## Idea utama di sebalik CNN

Cara CNN berfungsi berasaskan idea penting berikut:

* Penapis konvolusi boleh mengekstrak corak
* Kita boleh mereka bentuk rangkaian supaya penapis dilatih secara automatik
* Kita boleh menggunakan pendekatan yang sama untuk mencari corak dalam ciri aras tinggi, bukan hanya dalam imej asal. Oleh itu, pengekstrakan ciri CNN berfungsi mengikut hierarki ciri, bermula daripada gabungan piksel aras rendah hinggalah kepada gabungan bahagian gambar yang lebih tinggi arasnya.

![Pengekstrakan Ciri Berhierarki](../../../../../translated_images/ms/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Imej daripada [makalah oleh Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), berdasarkan [penyelidikan mereka](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Latihan: Rangkaian Neural Konvolusi

Mari kita terus meneroka cara rangkaian neural konvolusi berfungsi dan cara menghasilkan penapis yang boleh dilatih dengan mengerjakan buku nota yang berkaitan:

* [Rangkaian Neural Konvolusi - PyTorch](ConvNetsPyTorch.ipynb)
* [Rangkaian Neural Konvolusi - TensorFlow](ConvNetsTF.ipynb)

## Seni Bina Piramid

Kebanyakan CNN yang digunakan untuk pemprosesan imej mengikuti apa yang dipanggil seni bina piramid. Lapisan konvolusi pertama yang digunakan pada imej asal biasanya mempunyai bilangan penapis yang agak kecil (8-16), yang sepadan dengan gabungan piksel yang berbeza, seperti garisan mendatar/dan menegak bagi strok. Pada aras seterusnya, kita mengurangkan dimensi ruang rangkaian dan menambah bilangan penapis, yang sepadan dengan lebih banyak kemungkinan gabungan ciri ringkas. Pada setiap lapisan, apabila kita bergerak ke arah pengelas akhir, dimensi ruang imej berkurang, manakala bilangan penapis bertambah.

Sebagai contoh, mari kita lihat seni bina VGG-16, rangkaian yang mencapai ketepatan 92.7% dalam pengelasan 5 teratas ImageNet pada tahun 2014:

![Lapisan ImageNet](../../../../../translated_images/ms/vgg-16-arch1.d901a5583b3a51ba.webp)

![Piramid ImageNet](../../../../../translated_images/ms/vgg-16-arch.64ff2137f50dd49f.webp)

> Imej daripada [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Seni Bina CNN Paling Terkenal

[Teruskan pembelajaran anda tentang seni bina CNN yang paling terkenal](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->