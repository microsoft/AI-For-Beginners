# Pengenalan kepada Penglihatan Komputer

[Penglihatan Komputer](https://wikipedia.org/wiki/Computer_vision) ialah satu bidang yang bertujuan membolehkan komputer memperoleh pemahaman aras tinggi tentang imej digital. Takrif ini agak luas kerana *pemahaman* boleh membawa pelbagai maksud, termasuk mengesan objek dalam gambar (**pengesanan objek**), memahami perkara yang sedang berlaku (**pengesanan peristiwa**), menghuraikan gambar dalam bentuk teks atau membina semula pemandangan dalam bentuk 3D. Terdapat juga tugas khusus yang berkaitan dengan imej manusia: anggaran umur dan emosi, pengesanan dan pengecaman wajah serta anggaran pose 3D, untuk menyebut beberapa contoh.

## [Kuiz sebelum kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Salah satu tugas penglihatan komputer yang paling mudah ialah **pengelasan imej**.

Penglihatan komputer sering dianggap sebagai cabang AI. Pada masa kini, kebanyakan tugas penglihatan komputer diselesaikan menggunakan rangkaian neural. Kita akan mengetahui lebih lanjut tentang jenis rangkaian neural khusus yang digunakan untuk penglihatan komputer, iaitu [rangkaian neural konvolusi](../07-ConvNets/README.md), sepanjang bahagian ini.

Walau bagaimanapun, sebelum memasukkan imej ke dalam rangkaian neural, dalam banyak keadaan, langkah algoritma tertentu boleh digunakan untuk mempertingkatkan imej.

Terdapat beberapa pustaka Python yang tersedia untuk pemprosesan imej:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** boleh digunakan untuk membaca dan/menulis pelbagai format imej. Ia juga menyokong ffmpeg, iaitu alat yang berguna untuk menukar bingkai video kepada imej.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (juga dikenali sebagai PIL) lebih berkeupayaan dan turut menyokong beberapa manipulasi imej seperti pengmorfan, pelarasan palet dan banyak lagi.
* **[OpenCV](https://opencv.org/)** ialah pustaka pemprosesan imej berkuasa yang ditulis dalam C++, dan telah menjadi *de facto* piawaian untuk pemprosesan imej. Pustaka ini mempunyai antara muka Python yang mudah digunakan.
* **[dlib](http://dlib.net/)** ialah pustaka C++ yang melaksanakan banyak algoritma pembelajaran mesin, termasuk beberapa algoritma Penglihatan Komputer. Pustaka ini juga mempunyai antara muka Python dan boleh digunakan untuk tugas mencabar seperti pengesanan wajah dan mercu tanda wajah.

## OpenCV

[OpenCV](https://opencv.org/) dianggap sebagai piawaian *de facto* untuk pemprosesan imej. Pustaka ini mengandungi banyak algoritma berguna yang dilaksanakan dalam C++. Anda juga boleh memanggil OpenCV daripada Python.

Tempat yang baik untuk mempelajari OpenCV ialah [kursus Learn OpenCV ini](https://learnopencv.com/getting-started-with-opencv/). Dalam kurikulum kami, matlamatnya bukan untuk mempelajari OpenCV, tetapi untuk menunjukkan beberapa contoh penggunaannya dan cara ia digunakan.

### Memuatkan Imej

Imej dalam Python boleh diwakili dengan mudah oleh tatasusunan NumPy. Contohnya, imej skala kelabu bersaiz 320x200 piksel disimpan dalam tatasusunan 200x320, manakala imej berwarna dengan dimensi yang sama mempunyai bentuk 200x320x3 (untuk 3 saluran warna). Untuk memuatkan imej, anda boleh menggunakan kod berikut:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Secara tradisional, OpenCV menggunakan (Biru-Hijau-Merah) pengekodan untuk imej berwarna, manakala alat Python yang lain menggunakan RGB yang lebih tradisional (Merah-Hijau-Biru). Agar imej kelihatan betul, anda perlu menukarnya kepada ruang warna RGB, sama ada dengan menukar susunan dimensi dalam tatasusunan NumPy atau dengan memanggil fungsi OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Fungsi yang sama `cvtColor` boleh digunakan untuk melakukan transformasi ruang warna yang lain, seperti menukar imej kepada skala kelabu atau ruang warna HSV (Rona-Ketepuan-Nilai) .

Anda juga boleh menggunakan OpenCV untuk memuatkan bingkai video satu demi satu — contohnya diberikan dalam latihan [Buku Nota OpenCV](OpenCV.ipynb).

### Pemprosesan Imej

Sebelum memasukkan imej ke dalam rangkaian neural, anda mungkin mahu melakukan beberapa langkah prapemprosesan. OpenCV boleh melakukan banyak perkara, termasuk:

* **Mengubah saiz** imej menggunakan `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Mengaburkan** imej menggunakan `im = cv2.medianBlur(im,3)` atau `im = cv2.GaussianBlur(im, (3,3), 0)`
* Mengubah **kecerahan dan kontras** imej boleh dilakukan dengan memanipulasi tatasusunan NumPy, seperti yang diterangkan [dalam nota Stackoverflow ini](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Menggunakan [pengambangan](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) dengan memanggil `cv2.threshold`/`cv2.adaptiveThreshold` fungsi, yang selalunya lebih baik daripada melaraskan kecerahan atau kontras.
* Menggunakan pelbagai [transformasi](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) pada imej:
    - **[Transformasi afin](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** berguna jika anda perlu menggabungkan putaran, pengubahan saiz dan kecondongan imej, serta mengetahui lokasi tiga titik sumber dan destinasi dalam imej. Transformasi afin mengekalkan garis selari supaya kekal selari.
    - **[Transformasi perspektif](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** berguna apabila anda mengetahui kedudukan empat titik sumber dan destinasi dalam imej. Contohnya, jika anda mengambil gambar dokumen segi empat tepat menggunakan kamera telefon pintar dari sudut tertentu dan mahu menghasilkan imej dokumen itu yang berbentuk segi empat tepat.
* Memahami pergerakan dalam imej dengan menggunakan **[aliran optik](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Contoh Penggunaan Penglihatan Komputer

Dalam [Buku Nota OpenCV](OpenCV.ipynb), kami memberikan beberapa contoh penggunaan penglihatan komputer untuk melaksanakan tugas tertentu:

* **Mempraproses gambar buku Braille**. Kami menumpukan perhatian pada cara menggunakan pengambangan, pengesanan ciri, transformasi perspektif dan manipulasi NumPy untuk mengasingkan simbol Braille individu bagi pengelasan seterusnya oleh rangkaian neural.

![Imej Braille](../../../../../translated_images/ms/braille.341962ff76b1bd70.webp) | ![Imej Braille Selepas Prapemprosesan](../../../../../translated_images/ms/braille-result.46530fea020b03c7.webp) | ![Simbol Braille](../../../../../translated_images/ms/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Imej daripada [OpenCV.ipynb](OpenCV.ipynb)

* **Mengesan pergerakan dalam video menggunakan perbezaan bingkai**. Jika kamera tidak bergerak, bingkai daripada suapan kamera sepatutnya hampir sama antara satu sama lain. Memandangkan bingkai diwakili sebagai tatasusunan, kita boleh mendapatkan perbezaan piksel dengan menolak tatasusunan bagi dua bingkai berturutan. Nilai ini sepatutnya rendah untuk bingkai statik dan meningkat apabila terdapat pergerakan yang ketara dalam imej.

![Imej bingkai video dan perbezaan bingkai](../../../../../translated_images/ms/frame-difference.706f805491a0883c.webp)

> Imej daripada [OpenCV.ipynb](OpenCV.ipynb)

* **Mengesan pergerakan menggunakan Aliran Optik**. [Aliran optik](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) membolehkan kita memahami pergerakan setiap piksel dalam bingkai video. Terdapat dua jenis aliran optik:

   - **Aliran Optik Padat** mengira medan vektor yang menunjukkan arah pergerakan bagi setiap piksel
   - **Aliran Optik Jarang** berdasarkan pemilihan beberapa ciri tersendiri dalam imej (contohnya, tepi), dan membina trajektorinya dari satu bingkai ke bingkai seterusnya.

![Imej Aliran Optik](../../../../../translated_images/ms/optical.1f4a94464579a83a.webp)

> Imej daripada [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Buku Nota Contoh: OpenCV [cuba OpenCV secara langsung](OpenCV.ipynb)

Mari kita lakukan beberapa eksperimen dengan OpenCV dengan meneroka [Buku Nota OpenCV](OpenCV.ipynb)

## Kesimpulan

Ada kalanya, tugas yang agak rumit seperti pengesanan pergerakan atau pengesanan hujung jari boleh diselesaikan hanya dengan penglihatan komputer. Oleh itu, sangat berguna untuk mengetahui teknik asas penglihatan komputer serta keupayaan pustaka seperti OpenCV.

## 🚀 Cabaran

Tonton [video ini](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) daripada AI Show untuk mengetahui tentang projek Cortic Tigers dan cara mereka membina penyelesaian berasaskan blok bagi mendemokrasikan tugas penglihatan komputer melalui robot. Lakukan penyelidikan tentang projek lain seumpamanya yang membantu pengguna baharu menceburi bidang ini.

## [Kuiz selepas kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Ulasan & Pembelajaran Kendiri

Baca lebih lanjut tentang aliran optik [dalam tutorial hebat ini](https://learnopencv.com/optical-flow-in-opencv/).

## [Tugasan](lab/README.md)

Dalam makmal ini, anda akan merakam video dengan gerak isyarat mudah, dan matlamat anda ialah mengesan pergerakan ke atas/ke bawah/ke kiri/ke kanan menggunakan aliran optik.

<img src="../../../../../translated_images/ms/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->