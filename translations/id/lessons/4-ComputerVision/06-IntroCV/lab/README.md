# Mendeteksi Gerakan menggunakan Optical Flow

Tugas Lab dari [Kurikulum AI for Beginners](https://aka.ms/ai-beginners).

## Tugas

Perhatikan [video ini](../../../../../../lessons/4-ComputerVision/06-IntroCV/lab/palm-movement.mp4), di mana telapak tangan seseorang bergerak ke kiri/kanan/atas/bawah pada latar belakang yang stabil.

<img src="../../../../../../translated_images/id/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

**Tujuan Anda** adalah menggunakan Optical Flow untuk menentukan bagian video mana yang memuat gerakan ke atas/ke bawah/ke kiri/ke kanan.

**Tujuan tambahan** adalah benar-benar melacak telapak tangan/dan gerakan jari menggunakan warna kulit, seperti yang dijelaskan [dalam postingan blog ini](https://dev.to/amarlearning/finger-detection-and-tracking-using-opencv-and-python-586m) atau [di sini](http://www.benmeline.com/finger-tracking-with-opencv-and-python/).

## Notebook Awal

Mulailah lab dengan membuka [MovementDetection.ipynb](MovementDetection.ipynb)

## Kesimpulan

Terkadang, tugas yang relatif kompleks seperti deteksi gerakan atau deteksi ujung jari dapat diselesaikan hanya dengan visi komputer. Karena itu, sangat berguna untuk mengetahui kemampuan pustaka seperti OpenCV.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->