# Opsional: Membuat dan mengedit gambar dengan model gambar MAI

> **Status: diuji langsung pada satu model, dengan batasan.** Pada 2026-12-11, operasi `generate` dan `edit` pembuatan dan pengeditan, login Microsoft Entra ID, pemeriksaan ukuran, anggaran gambar, serta pesan kesalahan untuk nama deployment yang salah dan terlalu banyak permintaan (429) dijalankan pada deployment uji privat untuk satu model gambar MAI. Login dengan kunci API, kesalahan filter konten, pengalihan, pengeditan JPEG dan banyak gambar, serta ukuran di atas 1.048.576 piksel **tidak** diuji secara langsung (hanya beberapa di antaranya diuji dengan server tiruan lokal). Model uji tersebut akan dihentikan pada 2027-05-01, sehingga tidak memenuhi aturan enam bulan kursus ini; lab ini tidak menyebut model default dan tidak merekomendasikan model tertentu. Lihat [Sebelum memulai](#before-you-start).

Ini adalah lab **opsional** yang dihosting. Pelajaran visi lainnya dijalankan di komputer Anda sendiri. Lab ini menggunakan model yang berada di cloud, jadi Anda memerlukan akun Azure dan model yang telah di-deploy, serta dikenai biaya untuk setiap gambar.

## Yang akan Anda pelajari

- Cara meminta model gambar untuk **membuat** gambar dari teks.
- Cara memintanya untuk **mengedit** gambar yang Anda berikan.
- Cara menjaga agar lab tetap singkat dan murah dengan anggaran gambar bawaan.
- Cara menggunakan gambar yang dihasilkan secara bertanggung jawab.

## Kemampuan dan keterbatasan model gambar MAI

Model gambar MAI menerima **teks dan gambar sebagai masukan, lalu menghasilkan gambar**. Model ini membuat dan mengedit gambar.

Model ini **tidak** melihat gambar lalu memberi tahu Anda apa yang ada di dalamnya. Berdasarkan halaman Microsoft Learn yang kami periksa pada 2026-12-11, tidak ada model MAI yang melakukan klasifikasi gambar, deteksi objek, atau segmentasi. Karena itulah pelajaran klasifikasi, deteksi, dan segmentasi di bagian ini tetap seperti semula. Tujuan pelajaran tersebut adalah mempelajari cara kerja model-model itu.

## Sebelum memulai

### Periksa siklus hidup model terlebih dahulu

Ketersediaan model berubah dengan cepat. Pada **2026-12-11** kami menemukan informasi berikut:

| Keluarga model | Informasi di Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Pratinjau, **dihentikan pada 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Tercantum sebagai GA pada [jadwal penghentian](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) dengan penghentian pada **2027-05-01**. Halaman [model](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) menyebutnya Pratinjau. Informasi di Learn tidak konsisten. |
| MAI-Image-2.7, 2.7-Flash | Pratinjau. Belum ada entri di jadwal penghentian. |

Jadi, **tidak ada model gambar MAI yang sekaligus tersedia secara umum dan masih jauh dari masa penghentiannya** saat pelajaran ini ditulis. Buka jadwal penghentian, pilih model yang masih tersedia, dan gunakan nama deployment-nya di bagian yang dalam pelajaran ini menyebutkan `<your-deployment-name>`. Jadwal tersebut adalah sumber informasi utama, bukan tabel ini.

### Biaya

Setiap gambar dikenai biaya. Kami tidak dapat membaca harga saat ini karena (halaman harga Azure memuat angkanya menggunakan skrip). Periksa [halaman harga Azure](https://azure.microsoft.com/pricing/) sebelum memulai. Contoh dari Microsoft mencantumkan harga $0,05 per gambar untuk MAI-Image-2.5, yang sudah dihentikan, jadi jangan mengandalkannya.

Notebook menggunakan **5 gambar** dan berhenti pada **10**. Ubah anggaran hanya jika Anda memahami biayanya.

### Batas laju

Akun baru mungkin terkena batas rendah. Learn mencantumkan batas tingkat 1 sebesar 6 permintaan per menit untuk model 2.6 dan 2 permintaan per menit untuk model 2.5, sedangkan tingkat 0 (gratis) memiliki batas 0. Jika Anda mendapat kesalahan "terlalu banyak permintaan" (HTTP 429, kode `RateLimitReached`), tunggu selama waktu yang dikirimkan layanan di `retry-after-ms` header (pesan menampilkannya dalam detik) lalu coba lagi. Deployment dengan kapasitas yang sangat kecil sering mengembalikan kesalahan ini, bahkan untuk permintaan tunggal yang dikirim berurutan. Kode ini sengaja tidak mencoba ulang untuk Anda, sehingga Anda tidak akan membayar untuk percobaan ulang yang tersembunyi. Respons 429 tidak menghasilkan gambar, jadi tidak mengurangi anggaran gambar Anda.

Dua hal lain yang terlihat dalam pengujian langsung: nama deployment yang salah menghasilkan HTTP 404 dengan kode `DeploymentNotFound`, dan hasil edit berupa PNG yang ukurannya tidak selalu sama dengan ukuran masukan (masukan 768 x 768 menghasilkan gambar 1024 x 1024), jadi baca ukuran hasilnya alih-alih berasumsi ukurannya sama.

### Yang Anda perlukan

- Langganan Azure dan sumber daya Microsoft Foundry.
- Model gambar MAI yang telah di-deploy. Untuk melakukan deployment, diperlukan peran seperti Cognitive Services Contributor.
- Izin untuk memanggil model. Kami tidak dapat menemukan peran bidang data yang diperlukan Entra ID, jadi tanyakan kepada pemilik sumber daya.
- Python 3 (pengujian offline dijalankan pada versi 3.13).

## Penyiapan

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Atur variabel lingkungan berikut. Notebook membacanya dan tidak pernah menampilkannya.

| Variabel | Makna |
|---|---|
| `MAI_ENDPOINT` | Alamat sumber daya Anda, seperti `https://<resource>.services.ai.azure.com` (tanpa jalur di bagian akhir) |
| `MAI_IMAGE_DEPLOYMENT` | Nama yang Anda berikan untuk deployment. Tidak ada nilai default. |
| `MAI_API_KEY` | Opsional. Jika tidak diatur, kode akan login menggunakan Microsoft Entra ID. |

**Utamakan Entra ID.** Cara ini menggunakan login Anda sendiri (misalnya setelah `az login`) dan tidak ada rahasia yang dapat bocor. Gunakan kunci hanya jika terpaksa, simpan sebagai variabel lingkungan, dan jangan pernah menempelkannya ke notebook atau memasukkannya ke commit.

## Jalankan lab

Buka [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) dan jalankan sel demi sel. Notebook akan:

1. Menghubungkan dan memeriksa pengaturan Anda sebelum mengirim apa pun.
2. Membuat gambar cangkir.
3. Mengedit gambar tersebut.
4. Menggambar sketsa kasar dengan Pillow dan mengubahnya menjadi gambar.
5. Membandingkan perintah yang samar dengan yang spesifik.
6. Menampilkan sisa anggaran Anda.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) adalah klien kecil yang dapat Anda baca. Klien ini memeriksa ukuran gambar **sebelum** mengirimkannya: setiap sisi minimal 768 piksel dan total maksimal 1.048.576 piksel secara default (batas terdokumentasi yang paling ketat, sehingga kode ini berfungsi di mana saja). Beberapa model mengizinkan ukuran lebih besar; kartu model MAI Image 2.7 mencantumkan 4.194.304. Anda dapat memberikan nilai yang lebih besar untuk `Limits` jika model Anda mengizinkannya.

Untuk menjalankan pengujian offline (Azure tidak diperlukan):

```bash
python -m unittest discover -s tests -v
```

## Gunakan gambar secara bertanggung jawab

Model gambar tetap dapat menghasilkan gambar yang berbahaya atau tidak adil meskipun menggunakan filter keamanan Microsoft. Learn menyebut kekerasan, konten seksual, tokoh publik, dan merek dagang sebagai area berisiko.

- **Jangan** membuat atau mengedit gambar orang nyata tanpa persetujuan mereka, atau untuk meniru seseorang.
- **Jangan** mengedit foto anak-anak. Pengeditan fotorealistis terhadap anak di bawah umur diblokir secara default.
- **Jangan** menggunakan data pribadi yang sensitif sebagai perintah atau gambar masukan.
- Orang yang dihasilkan dapat mencerminkan bias dalam data pelatihan. Periksa keseluruhan kumpulan, bukan hanya satu gambar.
- **Sebutkan bahwa gambar tersebut dihasilkan oleh AI** saat Anda membagikannya. Kami tidak menemukan keterangan tentang metadata asal-usul atau tanda air bawaan dalam artikel yang kami baca, jadi jangan berasumsi bahwa file itu mencantumkannya sendiri.

Jika permintaan diblokir oleh filter, kode akan memunculkan `MAIContentFilterError`. Format kesalahan sebenarnya tidak didokumentasikan, jadi kode mendeteksinya dengan memeriksa pesan. Anggaplah cara ini sebagai perkiraan terbaik.

## Bacaan lebih lanjut

- [Melakukan deployment dan menggunakan model gambar MAI di Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Jadwal penghentian model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Sampel AI Microsoft](https://github.com/microsoft-foundry/microsoft-ai-samples) (cari `mai-image` folder)
- Pelajaran terkait: [GAN](../10-GANs/README.md) dan [Jaringan multimodal](../../X-Extras/X1-MultiModal/README.md)

## Tugas

Kerjakan [tugas](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->