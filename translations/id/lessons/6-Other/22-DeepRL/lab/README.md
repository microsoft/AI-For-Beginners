# Melatih Mountain Car agar Melarikan Diri

Tugas Lab dari [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugas

Tujuan Anda adalah melatih agen RL untuk mengendalikan [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) di Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/id/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Lingkungan

Mountain Car terdiri dari mobil yang terperangkap di dalam lembah. Tujuannya adalah mencapai bendera di bukit sebelah kanan. Tindakannya adalah berakselerasi ke kiri, berakselerasi ke kanan, atau tidak berakselerasi. Observasinya adalah posisi dan kecepatan. Setiap langkah memiliki hadiah -1; sebuah episode berakhir saat tujuan tercapai atau dipotong ketika batas waktu tercapai.

## Notebook Awal

Mulai lab dengan membuka [MountainCar.ipynb](MountainCar.ipynb)

## Yang perlu dilakukan

Sesuaikan kode CartPole dari pelajaran untuk Mountain Car. Gymnasium memberikan antarmuka yang sama untuk setiap lingkungan, tetapi algoritme Anda tetap harus sesuai dengan observasi, tindakan, hadiah, dan kondisi akhir setiap lingkungan. Mountain Car memiliki dua observasi (posisi dan kecepatan) serta tiga tindakan, dan hadiahnya berbeda dari CartPole.

Setelah selesai, uji kebijakan yang telah Anda latih dalam banyak episode terpisah dan bandingkan dengan baseline acak dari notebook. Catat seed dan pengaturan Anda agar orang lain dapat mengulangi proses tersebut.

## Kesimpulan

Gymnasium memberikan antarmuka yang sama untuk setiap lingkungan, sehingga mencoba algoritme RL pada lingkungan baru sering kali cukup mudah. Anda tetap harus memeriksa apakah algoritme tersebut sesuai dengan observasi, tindakan, dan hadiah lingkungan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->