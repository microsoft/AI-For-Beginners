# Pengantar Visi Komputer

[Visi Komputer](https://wikipedia.org/wiki/Computer_vision) adalah disiplin ilmu yang bertujuan memungkinkan komputer memperoleh pemahaman tingkat tinggi atas gambar digital. Definisi ini cukup luas, karena *pemahaman* dapat memiliki banyak arti, termasuk menemukan objek dalam sebuah gambar (**deteksi objek**), memahami apa yang sedang terjadi (**deteksi peristiwa**), mendeskripsikan gambar dalam teks, atau merekonstruksi pemandangan dalam 3D. Ada juga tugas khusus terkait gambar manusia: estimasi usia dan emosi, deteksi dan identifikasi wajah, serta estimasi pose 3D, untuk menyebut beberapa contohnya.

## [Kuis pra-kuliah](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Salah satu tugas visi komputer yang paling sederhana adalah **klasifikasi gambar**.

Visi komputer sering dianggap sebagai cabang AI. Saat ini, sebagian besar tugas visi komputer diselesaikan menggunakan jaringan saraf. Kita akan mempelajari lebih lanjut jenis khusus jaringan saraf yang digunakan untuk visi komputer, yaitu [jaringan saraf konvolusional](../07-ConvNets/README.md), sepanjang bagian ini.

Namun, sebelum memasukkan gambar ke jaringan saraf, dalam banyak kasus sebaiknya kita menggunakan beberapa teknik algoritmis untuk menyempurnakan gambar.

Ada beberapa pustaka Python yang tersedia untuk pemrosesan gambar:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** dapat digunakan untuk membaca/dan menulis berbagai format gambar. Pustaka ini juga mendukung ffmpeg, alat yang berguna untuk mengonversi bingkai video menjadi gambar.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (juga dikenal sebagai PIL) sedikit lebih andal, dan juga mendukung manipulasi gambar seperti morphing, penyesuaian palet, dan lainnya.
* **[OpenCV](https://opencv.org/)** adalah pustaka pemrosesan gambar andal yang ditulis dalam C++, yang telah menjadi *de facto* standar untuk pemrosesan gambar. Pustaka ini memiliki antarmuka Python yang praktis.
* **[dlib](http://dlib.net/)** adalah pustaka C++ yang menerapkan banyak algoritma pembelajaran mesin, termasuk beberapa algoritma Visi Komputer. Pustaka ini juga memiliki antarmuka Python, dan dapat digunakan untuk tugas yang menantang seperti deteksi wajah dan penanda wajah.

## OpenCV

[OpenCV](https://opencv.org/) dianggap sebagai *de facto* standar untuk pemrosesan gambar. Pustaka ini berisi banyak algoritma berguna yang diimplementasikan dalam C++. Anda juga dapat memanggil OpenCV dari Python.

Tempat yang bagus untuk mempelajari OpenCV adalah [kursus Learn OpenCV ini](https://learnopencv.com/getting-started-with-opencv/). Dalam kurikulum kami, tujuan kami bukan mempelajari OpenCV, melainkan menunjukkan beberapa contoh penggunaannya dan cara menggunakannya.

### Memuat Gambar

Gambar dalam Python dapat direpresentasikan dengan mudah menggunakan array NumPy. Misalnya, gambar skala abu-abu berukuran 320x200 piksel akan disimpan dalam array 200x320, sedangkan gambar berwarna dengan dimensi yang sama akan memiliki bentuk 200x320x3 (untuk 3 kanal warna). Untuk memuat gambar, Anda dapat menggunakan kode berikut:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Secara tradisional, OpenCV menggunakan BGR (Biru-Hijau-Merah) untuk pengodean gambar berwarna, sedangkan alat Python lainnya menggunakan RGB yang lebih umum (Merah-Hijau-Biru). Agar gambar terlihat benar, Anda perlu mengonversinya ke ruang warna RGB, baik dengan menukar dimensi dalam array NumPy maupun dengan memanggil fungsi OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Fungsi yang sama `cvtColor` dapat digunakan untuk melakukan transformasi ruang warna lainnya, seperti mengonversi gambar menjadi skala abu-abu atau ruang warna HSV (Hue-Saturation-Value) .

Anda juga dapat menggunakan OpenCV untuk memuat video bingkai demi bingkai—contohnya tersedia dalam latihan [Notebook OpenCV](OpenCV.ipynb).

### Pemrosesan Gambar

Sebelum memasukkan gambar ke jaringan saraf, Anda mungkin ingin menerapkan beberapa langkah prapemrosesan. OpenCV dapat melakukan banyak hal, termasuk:

* **Mengubah ukuran** gambar menggunakan `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Memburamkan** gambar menggunakan `im = cv2.medianBlur(im,3)` atau `im = cv2.GaussianBlur(im, (3,3), 0)`
* Mengubah **kecerahan dan kontras** gambar dapat dilakukan dengan manipulasi array NumPy, seperti yang dijelaskan [dalam catatan Stackoverflow ini](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Menggunakan [ambang batas](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) dengan memanggil fungsi `cv2.threshold`/`cv2.adaptiveThreshold` , yang sering kali lebih disarankan daripada menyesuaikan kecerahan atau kontras.
* Menerapkan berbagai [transformasi](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) pada gambar:
    - **[Transformasi afin](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** dapat berguna jika Anda perlu menggabungkan rotasi, pengubahan ukuran, dan kemiringan gambar, serta mengetahui lokasi sumber dan tujuan tiga titik dalam gambar. Transformasi afin mempertahankan garis-garis paralel tetap sejajar.
    - **[Transformasi perspektif](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** dapat berguna jika Anda mengetahui posisi sumber dan tujuan dari 4 titik dalam gambar. Misalnya, jika Anda memotret dokumen persegi panjang menggunakan kamera ponsel dari sudut tertentu, lalu ingin membuat gambar persegi panjang dari dokumen itu sendiri.
* Memahami pergerakan di dalam gambar menggunakan **[aliran optik](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Contoh Penggunaan Visi Komputer

Dalam [Notebook OpenCV](OpenCV.ipynb), kami memberikan beberapa contoh penggunaan visi komputer untuk melakukan tugas tertentu:

* **Prapemrosesan foto buku Braille**. Kami berfokus pada cara menggunakan penentuan ambang batas, deteksi fitur, transformasi perspektif, dan manipulasi NumPy untuk memisahkan simbol Braille satu per satu agar dapat diklasifikasikan lebih lanjut oleh jaringan saraf.

![Gambar Braille](../../../../../translated_images/id/braille.341962ff76b1bd70.webp) | ![Gambar Braille Setelah Prapemrosesan](../../../../../translated_images/id/braille-result.46530fea020b03c7.webp) | ![Simbol Braille](../../../../../translated_images/id/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Gambar dari [OpenCV.ipynb](OpenCV.ipynb)

* **Mendeteksi gerakan dalam video menggunakan selisih bingkai**. Jika kamera tidak bergerak, bingkai dari siaran kamera seharusnya sangat mirip satu sama lain. Karena bingkai direpresentasikan sebagai array, cukup dengan mengurangkan array dari dua bingkai berurutan, kita akan mendapatkan selisih piksel. Selisih ini seharusnya rendah pada bingkai statis dan meningkat ketika terjadi pergerakan yang cukup besar dalam gambar.

![Gambar bingkai video dan selisih bingkai](../../../../../translated_images/id/frame-difference.706f805491a0883c.webp)

> Gambar dari [OpenCV.ipynb](OpenCV.ipynb)

* **Mendeteksi gerakan menggunakan Aliran Optik**. [Aliran optik](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) memungkinkan kita memahami pergerakan tiap piksel pada bingkai video. Ada dua jenis aliran optik:

   - **Aliran Optik Padat** menghitung medan vektor yang menunjukkan ke mana setiap piksel bergerak
   - **Aliran Optik Jarang** didasarkan pada pengambilan beberapa fitur khas dalam gambar (misalnya, tepi), lalu menyusun lintasannya dari satu bingkai ke bingkai berikutnya.

![Gambar Aliran Optik](../../../../../translated_images/id/optical.1f4a94464579a83a.webp)

> Gambar dari [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Notebook Contoh: OpenCV [coba OpenCV secara langsung](OpenCV.ipynb)

Mari lakukan beberapa eksperimen dengan OpenCV dengan menjelajahi [Notebook OpenCV](OpenCV.ipynb)

## Kesimpulan

Terkadang, tugas yang relatif kompleks seperti deteksi gerakan atau deteksi ujung jari dapat diselesaikan hanya dengan visi komputer. Karena itu, sangat bermanfaat untuk mengetahui teknik dasar visi komputer dan kemampuan pustaka seperti OpenCV.

## 🚀 Tantangan

Tonton [video ini](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) dari AI show untuk mempelajari proyek Cortic Tigers dan cara mereka membuat solusi berbasis blok untuk mendemokratisasi tugas visi komputer melalui robot. Cari tahu tentang proyek lain seperti ini yang membantu para pemula mengenal bidang ini.

## [Kuis pascakuliahan](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Tinjauan & Belajar Mandiri

Baca lebih lanjut tentang aliran optik [dalam tutorial hebat ini](https://learnopencv.com/optical-flow-in-opencv/).

## [Tugas](lab/README.md)

Dalam lab ini, Anda akan menggunakan video yang menampilkan gestur sederhana, dan tujuan Anda adalah mengekstrak gerakan ke arah/bawah/kiri/kanan menggunakan aliran optik.

<img src="../../../../../translated_images/id/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->