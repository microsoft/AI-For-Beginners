# Seni Bina CNN yang Terkenal

### VGG-16

VGG-16 ialah rangkaian yang mencapai ketepatan 92.7% dalam pengelasan top-5 ImageNet pada tahun 2014. Rangkaian ini mempunyai struktur lapisan berikut:

![Lapisan ImageNet](../../../../../translated_images/ms/vgg-16-arch1.d901a5583b3a51ba.webp)

Seperti yang anda lihat, VGG mengikuti seni bina piramid tradisional, iaitu jujukan lapisan konvolusi-pengumpulan.

![Piramid ImageNet](../../../../../translated_images/ms/vgg-16-arch.64ff2137f50dd49f.webp)

> Imej daripada [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet ialah keluarga model yang dicadangkan oleh Microsoft Research pada tahun 2015. Idea utama ResNet adalah untuk menggunakan **blok residual**:

<img src="../../../../../translated_images/ms/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Imej daripada [kertas ini](https://arxiv.org/pdf/1512.03385.pdf)

Sebab menggunakan laluan pintas identiti adalah supaya lapisan kita meramalkan **perbezaan** antara hasil lapisan sebelumnya dengan output blok residual - sebab itu namanya *residual*. Blok-blok ini lebih mudah dilatih, dan kita boleh membina rangkaian yang sangat dalam dengan menyusun banyak blok sedemikian (varian yang paling lazim ialah ResNet-50, ResNet-101 dan ResNet-152, dengan nombor tersebut menunjukkan bilangan lapisan).

Anda juga boleh menganggap rangkaian ini mampu melaraskan kerumitannya mengikut set data. Pada mulanya, semasa anda mula melatih rangkaian, nilai pemberat adalah kecil dan kebanyakan isyarat melalui lapisan identiti laluan terus. Apabila latihan berjalan dan pemberat menjadi lebih besar, kepentingan parameter rangkaian meningkat dan rangkaian melaraskan dirinya untuk memenuhi kuasa perwakilan yang diperlukan bagi mengelaskan imej latihan dengan betul.

### Google Inception

Seni bina Google Inception mengembangkan idea ini selangkah lagi, dengan membina setiap lapisan rangkaian sebagai gabungan beberapa laluan yang berbeza:

<img src="../../../../../translated_images/ms/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Imej daripada [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Di sini, kita perlu menekankan peranan konvolusi 1x1, kerana pada mulanya ia tidak masuk akal. Mengapa kita perlu memproses imej dengan penapis 1x1? Namun, anda perlu ingat bahawa penapis konvolusi juga berfungsi dengan beberapa saluran kedalaman (pada asalnya - warna RGB, pada lapisan seterusnya - saluran bagi penapis yang berbeza), dan konvolusi 1x1 digunakan untuk mencampurkan saluran input tersebut menggunakan pemberat boleh latih yang berbeza. Ia juga boleh dilihat sebagai pensampelan turun (pengumpulan) merentasi dimensi saluran.

Berikut ialah [catatan blog yang bagus](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) tentang perkara ini, dan [kertas asal](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet ialah keluarga model bersaiz lebih kecil yang sesuai untuk peranti mudah alih. Gunakannya jika sumber anda terhad dan anda sanggup mengorbankan sedikit ketepatan. Idea utama di sebaliknya ialah apa yang dipanggil **konvolusi boleh pisah mengikut kedalaman**, yang membolehkan penapis konvolusi diwakili sebagai gabungan konvolusi ruang dan konvolusi 1x1 merentasi saluran kedalaman. Ini mengurangkan bilangan parameter dengan ketara, menjadikan saiz rangkaian lebih kecil dan latihan lebih mudah dengan data yang lebih sedikit.

Berikut ialah [catatan blog yang bagus tentang MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Kesimpulan

Dalam unit ini, anda telah mempelajari konsep utama di sebalik rangkaian neural penglihatan komputer - rangkaian konvolusi. Seni bina dalam penggunaan sebenar yang menggerakkan rangkaian pengelasan imej, pengesanan objek dan juga penjanaan imej semuanya berasaskan CNN, cuma dengan lebih banyak lapisan dan beberapa helah latihan tambahan.

## 🚀 Cabaran

Dalam buku nota yang disertakan, terdapat nota di bahagian bawah tentang cara mencapai ketepatan yang lebih tinggi. Jalankan beberapa eksperimen untuk melihat sama ada anda boleh mencapai ketepatan yang lebih tinggi.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Ulang Kaji & Pembelajaran Kendiri

Walaupun CNN paling kerap digunakan untuk tugasan Penglihatan Komputer, rangkaian ini secara umumnya bagus untuk mengekstrak corak bersaiz tetap. Contohnya, jika kita berurusan dengan bunyi, kita juga mungkin mahu menggunakan CNN untuk mencari corak tertentu dalam isyarat audio - dalam hal ini, penapis akan bersifat satu dimensi (dan CNN ini akan dipanggil 1D-CNN). Selain itu, kadangkala 3D-CNN digunakan untuk mengekstrak ciri dalam ruang berbilang dimensi, seperti peristiwa tertentu yang berlaku dalam video - CNN boleh menangkap corak tertentu bagi perubahan ciri mengikut masa. Buat ulang kaji dan pembelajaran kendiri tentang tugasan lain yang boleh dilakukan dengan CNN.

## [Tugasan](lab/README.md)

Dalam makmal ini, anda ditugaskan untuk mengelaskan pelbagai baka kucing dan anjing. Imej-imej ini lebih kompleks daripada set data MNIST dan mempunyai dimensi yang lebih tinggi, serta terdapat lebih daripada 10 kelas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->