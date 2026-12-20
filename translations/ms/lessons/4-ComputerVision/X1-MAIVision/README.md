# Pilihan: Menjana dan mengedit imej dengan model imej MAI

> **Status: diuji secara langsung pada satu model, dengan batasan.** Pada 2026-12-11, operasi `generate` dan `edit` , log masuk Microsoft Entra ID, pemeriksaan saiz, belanjawan imej serta mesej ralat untuk nama deployment yang salah dan terlalu banyak permintaan (429) telah dijalankan terhadap deployment ujian peribadi bagi satu model imej MAI. Log masuk dengan kunci API, ralat penapis kandungan, ubah hala, JPEG dan pengeditan berbilang imej, serta saiz melebihi 1,048,576 piksel **tidak** dijalankan secara langsung (hanya sebahagiannya diuji terhadap pelayan palsu setempat). Model ujian itu akan ditamatkan pada 2027-05-01, jadi ia tidak memenuhi peraturan enam bulan kursus ini; makmal ini tidak menamakan model lalai dan tidak mengesyorkan mana-mana model. Lihat [Sebelum anda bermula](#before-you-start).

Ini ialah makmal **pilihan** yang dihoskan. Pelajaran penglihatan yang lain dijalankan pada komputer anda sendiri. Makmal ini memanggil model yang berada di awan, jadi anda memerlukan akaun Azure dan model yang telah digunakan, serta perlu membayar untuk setiap imej.

## Perkara yang akan anda pelajari

- Cara meminta model imej untuk **menjana** gambar daripada teks.
- Cara meminta model itu **mengedit** gambar yang anda berikan.
- Cara memastikan makmal kecil dan murah dengan belanjawan imej terbina dalam.
- Cara menggunakan imej yang dijana secara bertanggungjawab.

## Keupayaan dan batasan model imej MAI

Model imej MAI menerima **teks dan imej sebagai input, lalu menghasilkan imej**. Model ini mencipta dan mengedit gambar.

Model ini **tidak** melihat gambar lalu memberitahu anda kandungannya. Setakat halaman Microsoft Learn yang kami semak pada 2026-12-11, tiada model MAI yang melakukan pengelasan imej, pengesanan objek atau segmentasi. Itulah sebabnya pelajaran pengelasan, pengesanan dan segmentasi dalam bahagian ini kekal seperti sedia ada. Tujuan pelajaran tersebut adalah untuk mempelajari cara model itu berfungsi.

## Sebelum anda bermula

### Semak kitar hayat model terlebih dahulu

Ketersediaan model berubah dengan cepat. Pada **2026-12-11** kami menemui perkara berikut:

| Keluarga model | Perkara yang dinyatakan oleh Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Pratonton, **ditamatkan pada 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Disenaraikan sebagai tersedia secara umum pada [jadual penamatan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) dengan penamatan pada **2027-05-01**. Halaman [model](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) menyatakan Pratonton. Maklumat dalam Learn bercanggah di sini. |
| MAI-Image-2.7, 2.7-Flash | Pratonton. Belum ada baris untuk model ini dalam jadual penamatan. |

Jadi **tiada model imej MAI yang tersedia secara umum dan cukup jauh daripada tarikh penamatan** semasa pelajaran ini ditulis. Buka jadual penamatan, pilih model yang masih tersedia dan gunakan nama deploymentnya pada tempat pelajaran ini menyatakan `<your-deployment-name>`. Jadual itu ialah sumber yang muktamad, bukannya jadual ini.

### Kos

Setiap imej dikenakan bayaran. Kami tidak dapat membaca harga semasa kerana (halaman harga Azure memuatkan angkanya menggunakan skrip). Semak [halaman harga Azure](https://azure.microsoft.com/pricing/) sebelum anda bermula. Contoh daripada Microsoft menyenaraikan harga $0.05 bagi setiap imej untuk MAI-Image-2.5, yang telah ditamatkan, jadi jangan bergantung padanya.

Buku nota menggunakan **5 imej** dan berhenti pada **10**. Ubah belanjawan hanya jika anda memahami kosnya.

### Had kadar

Akaun baharu mungkin menghadapi had yang rendah. Learn menyenaraikan had peringkat 1 sebanyak 6 permintaan seminit untuk model 2.6 dan 2 permintaan seminit untuk model 2.5, manakala peringkat 0 (percuma) pada 0. Jika anda mendapat ralat "terlalu banyak permintaan" (HTTP 429, kod `RateLimitReached`), tunggu selama tempoh yang dihantar oleh perkhidmatan dalam pengepala `retry-after-ms` pengepala (mesej memaparkannya dalam saat) kemudian cuba lagi. Deployment dengan kapasiti yang sangat kecil kerap memulangkan ralat ini, walaupun untuk permintaan tunggal yang dibuat berturut-turut. Kod ini sengaja tidak mencuba semula secara automatik supaya anda tidak dikenakan bayaran untuk percubaan semula yang tersembunyi. Ralat 429 tidak menghasilkan imej, jadi ia tidak dikira dalam belanjawan imej anda.

Dua perkara lain yang dilihat dalam ujian langsung: nama deployment yang salah menghasilkan HTTP 404 dengan kod `DeploymentNotFound`, dan hasil suntingan berupa PNG yang saiznya tidak semestinya sama dengan saiz input (input 768 x 768 menghasilkan imej 1024 x 1024), jadi baca saiz hasilnya dan jangan membuat andaian.

### Keperluan

- Langganan Azure dan sumber Microsoft Foundry.
- Model imej MAI yang telah digunakan. Penggunaan memerlukan peranan seperti Cognitive Services Contributor.
- Kebenaran untuk memanggil model. Kami tidak dapat mengenal pasti peranan satah data yang diperlukan oleh Entra ID, jadi tanyalah pemilik sumber.
- Python 3 (ujian luar talian dijalankan pada versi 3.13).

## Persediaan

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Tetapkan pemboleh ubah persekitaran ini. Buku nota membacanya dan tidak pernah memaparkannya.

| Pemboleh ubah | Maksud |
|---|---|
| `MAI_ENDPOINT` | Alamat sumber anda, seperti `https://<resource>.services.ai.azure.com` (tiada laluan di hujungnya) |
| `MAI_IMAGE_DEPLOYMENT` | Nama yang anda berikan kepada deployment anda. Tiada nama lalai. |
| `MAI_API_KEY` | Pilihan. Jika tidak ditetapkan, kod akan log masuk menggunakan Microsoft Entra ID. |

**Utamakan Entra ID.** Kaedah ini menggunakan log masuk anda sendiri (contohnya selepas `az login`) dan tiada rahsia yang boleh bocor. Gunakan kunci hanya jika perlu, simpan dalam pemboleh ubah persekitaran dan jangan sekali-kali menampalnya ke dalam buku nota atau membuat komit dengannya.

## Jalankan makmal

Buka [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) dan jalankan sel demi sel. Makmal ini akan:

1. Menyambung dan menyemak tetapan anda sebelum menghantar apa-apa.
2. Menjana imej cawan.
3. Mengedit imej itu.
4. Melukis lakaran kasar dengan Pillow dan menukarkannya menjadi gambar.
5. Membandingkan gesaan yang kabur dengan gesaan yang khusus.
6. Menunjukkan baki belanjawan anda.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) ialah klien kecil yang boleh anda baca. Klien ini menyemak saiz imej **sebelum** menghantar: setiap sisi sekurang-kurangnya 768 piksel dan jumlahnya tidak melebihi 1,048,576 piksel secara lalai (had paling ketat yang didokumenkan, jadi ia berfungsi di mana-mana). Sesetengah model membenarkan saiz yang lebih besar; kad model MAI Image 2.7 menyatakan 4,194,304. Anda boleh memberikan nilai yang lebih besar `Limits` jika model anda membenarkannya.

Untuk menjalankan ujian luar talian (Azure tidak diperlukan):

```bash
python -m unittest discover -s tests -v
```

## Gunakan imej secara bertanggungjawab

Model imej masih boleh menghasilkan gambar yang berbahaya atau tidak adil walaupun dengan penapis keselamatan Microsoft. Learn menyenaraikan keganasan, kandungan seksual, tokoh awam dan tanda dagangan sebagai kawasan berisiko.

- **Jangan** menjana atau mengedit gambar orang sebenar tanpa persetujuan mereka, atau untuk meniru seseorang.
- **Jangan** mengedit foto kanak-kanak. Suntingan fotorealistik kanak-kanak bawah umur disekat secara lalai.
- **Jangan** gunakan data peribadi yang sensitif sebagai gesaan atau imej input.
- Orang yang dijana mungkin mencerminkan bias dalam data latihan. Perhatikan keseluruhan set, bukan satu gambar sahaja.
- **Nyatakan bahawa imej itu dijana oleh AI** apabila anda berkongsi imej. Kami tidak menemui keterangan tentang metadata asal usul atau tera air terbina dalam dalam artikel yang kami baca, jadi jangan anggap fail itu menyatakannya sendiri.

Jika permintaan disekat oleh penapis, kod akan mencetuskan `MAIContentFilterError`. Format ralat sebenar tidak didokumenkan, jadi kod mengesannya dengan memeriksa mesej. Anggaplah ini sebagai tekaan terbaik.

## Bacaan lanjut

- [Gunakan dan buat deployment model imej MAI dalam Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Jadual penamatan model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Sampel Microsoft AI](https://github.com/microsoft-foundry/microsoft-ai-samples) (cari `mai-image` folder)
- Pelajaran berkaitan: [GAN](../10-GANs/README.md) dan [Rangkaian multimodal](../../X-Extras/X1-MultiModal/README.md)

## Tugasan

Selesaikan [tugasan](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->