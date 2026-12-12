# Kuis

Kuis ini adalah kuis sebelum dan sesudah kuliah untuk kurikulum AI di https://aka.ms/ai-beginners

## Menambahkan set kuis terjemahan

Tambahkan terjemahan kuis dengan membuat struktur kuis yang sesuai di `assets/translations` folder. Kuis kanonis berada di `assets/translations/en`. Kuis dibagi menjadi beberapa kelompok berdasarkan pelajaran. Pastikan penomorannya sesuai dengan bagian kuis yang tepat. Total ada 40 kuis dalam kurikulum ini, dengan hitungan dimulai dari 0.

Setelah mengedit terjemahan, edit file index.js di folder terjemahan untuk mengimpor semua file sesuai konvensi di `en`.

Edit file `index.js` di `assets/translations` untuk mengimpor file terjemahan baru.

Kemudian, edit menu tarik-turun di `App.vue` di aplikasi ini untuk menambahkan bahasa Anda. Sesuaikan singkatan yang dilokalkan dengan nama folder untuk bahasa Anda.

Terakhir, edit semua tautan kuis di pelajaran terjemahan, jika ada, untuk menyertakan lokal ini sebagai parameter kueri: `?loc=fr` misalnya.

## Penyiapan proyek

Gunakan Node.js 24 LTS. Aplikasi ini menggunakan Vue 3 dan Vite. Teks kuis tetap berada di
file terjemahan yang sudah ada; Vue I18n tidak diperlukan untuk memilih file-file ini.

```
npm ci
```

### Mengompilasi dan memuat ulang secara langsung untuk pengembangan

```
npm run serve
```

### Mengompilasi dan meminifikasi untuk produksi

```
npm run build
```

### Memeriksa kode

```
npm run lint
```

Untuk menerapkan perbaikan yang tersedia, jalankan `npm run lint -- --fix`.

### Menguji aplikasi produksi

```
npx playwright install chromium
npm run build
npm test
```

Pengujian browser mencakup navigasi kuis, penilaian, pemilihan bahasa, dan
Jalankan `npm audit --audit-level=low` untuk memeriksa
kerentanan yang diketahui pada dependensi runtime maupun pengembangan.

### Menyesuaikan konfigurasi

Lihat [Referensi konfigurasi Vite](https://vite.dev/config/).

Kredit: Terima kasih kepada versi asli aplikasi kuis ini: https://github.com/arpan45/simple-quiz-vue

## Menerapkan ke Azure

Berikut panduan langkah demi langkah untuk membantu Anda memulai:

1. Fork repositori GitHub
Pastikan kode aplikasi web statis Anda berada di repositori GitHub. Fork repositori ini.

2. Buat Azure Static Web App
- Buat dan [akun Azure](http://azure.microsoft.com)
- Buka [portal Azure](https://portal.azure.com) 
- Klik “Buat sumber daya” dan cari “Aplikasi Web Statis”.
- Klik “Buat”.

3. Konfigurasikan Aplikasi Web Statis
- Dasar: Langganan: Pilih langganan Azure Anda.
- Grup Sumber Daya: Buat grup sumber daya baru atau gunakan yang sudah ada.
- Nama: Berikan nama untuk aplikasi web statis Anda.
- Wilayah: Pilih wilayah yang paling dekat dengan pengguna Anda.

- #### Detail Penyebaran:
- Sumber: Pilih “GitHub”.
- Akun GitHub: Beri Azure otorisasi untuk mengakses akun GitHub Anda.
- Organisasi: Pilih organisasi GitHub Anda.
- Repositori: Pilih repositori yang berisi aplikasi web statis Anda.
- Cabang: Pilih cabang yang akan digunakan untuk penyebaran.

- #### Detail Build:
- Preset Build: Pilih kerangka kerja yang digunakan untuk membangun aplikasi Anda (misalnya, React, Angular, Vue, dll.).
- Lokasi Aplikasi: Tentukan folder yang berisi kode aplikasi Anda (misalnya, / jika berada di root).
- Lokasi API: Jika Anda memiliki API, tentukan lokasinya (opsional).
- Lokasi Output: Tentukan folder tempat output build dibuat (misalnya, build atau dist).

4. Tinjau dan Buat
Tinjau pengaturan Anda dan klik “Buat”. Azure akan menyiapkan sumber daya yang diperlukan dan membuat alur kerja GitHub Actions di repositori Anda.

5. Alur Kerja GitHub Actions
Azure akan secara otomatis membuat file alur kerja GitHub Actions di repositori Anda (.github/workflows/azure-static-web-apps-<name>.yml). Alur kerja ini akan menangani proses build dan deployment.

6. Pantau Penyebaran
Buka tab “Actions” di repositori GitHub Anda.
Anda akan melihat alur kerja yang sedang berjalan. Alur kerja ini akan membangun dan menyebarkan aplikasi web statis Anda ke Azure.
Setelah alur kerja selesai, aplikasi Anda akan tersedia di URL Azure yang diberikan.

### Contoh File Alur Kerja

Berikut contoh tampilan file alur kerja GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "etc/quiz-app # App source code path"
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Sumber Daya Tambahan
- [Dokumentasi Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentasi GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->