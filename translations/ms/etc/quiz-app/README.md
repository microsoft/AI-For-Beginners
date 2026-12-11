# Kuiz

Kuiz ini ialah kuiz sebelum dan selepas kuliah untuk kurikulum AI di https://aka.ms/ai-beginners

## Menambah set kuiz terjemahan

Tambahkan terjemahan kuiz dengan mencipta struktur kuiz yang sepadan dalam `assets/translations` folder. Kuiz kanonik terdapat dalam `assets/translations/en`. Kuiz dibahagikan kepada beberapa kumpulan mengikut pelajaran. Pastikan penomboran sepadan dengan bahagian kuiz yang betul. Terdapat 40 kuiz dalam kurikulum ini, dengan kiraan bermula dari 0.

Selepas mengedit terjemahan, edit fail index.js dalam folder terjemahan untuk mengimport semua fail mengikut konvensyen dalam `en`.

Edit fail `index.js` dalam `assets/translations` untuk mengimport fail terjemahan baharu.

Kemudian, edit menu lungsur dalam `App.vue` dalam aplikasi ini untuk menambahkan bahasa anda. Padankan singkatan setempat dengan nama folder untuk bahasa anda.

Akhir sekali, edit semua pautan kuiz dalam pelajaran terjemahan, jika ada, agar menyertakan penyetempatan ini sebagai parameter pertanyaan: `?loc=fr` sebagai contoh.

## Persediaan projek

Gunakan Node.js 24 LTS. Aplikasi ini menggunakan Vue 3 dan Vite. Teks kuiz kekal dalam
fail terjemahan sedia ada; Vue I18n tidak diperlukan untuk memilih fail ini.

```
npm ci
```

### Menyusun dan memuat semula secara langsung untuk pembangunan

```
npm run serve
```

### Menyusun dan meminimumkan untuk produksi

```
npm run build
```

### Memeriksa kod

```
npm run lint
```

Untuk menggunakan pembaikan yang tersedia, jalankan `npm run lint -- --fix`.

### Menguji aplikasi produksi

```
npx playwright install chromium
npm run build
npm test
```

Ujian pelayar meliputi navigasi kuiz, pemarkahan, pemilihan bahasa dan parameter bahasa yang tidak disokong. Jalankan
untuk menyemak `npm audit --audit-level=low` kedua-dua kebergantungan masa jalan dan pembangunan bagi mencari kelemahan yang diketahui.
Sesuaikan konfigurasi

### Lihat

rujukan konfigurasi Vite [Kredit: Terima kasih kepada pencipta versi asal aplikasi kuiz ini:](https://vite.dev/config/).

Menggunakan Azure https://github.com/arpan45/simple-quiz-vue

## Berikut ialah panduan langkah demi langkah untuk membantu anda bermula:

Fork repositori GitHub

1. Pastikan kod aplikasi web statik anda berada dalam repositori GitHub anda. Fork repositori ini.
Cipta Azure Static Web App

2. Cipta dan
- akaun Azure [Pergi ke](http://azure.microsoft.com)
- portal Azure [Klik “Create a resource” dan cari “Static Web App”.](https://portal.azure.com) 
- Klik “Create”.
- Konfigurasikan Static Web App

3. Asas: Langganan: Pilih langganan Azure anda.
- Kumpulan Sumber: Cipta kumpulan sumber baharu atau gunakan yang sedia ada.
- Nama: Berikan nama untuk aplikasi web statik anda.
- Rantau: Pilih rantau yang paling dekat dengan pengguna anda.
- Butiran penggunaan:

- #### Sumber: Pilih “GitHub”.
- Akaun GitHub: Benarkan Azure mengakses akaun GitHub anda.
- Organisasi: Pilih organisasi GitHub anda.
- Repositori: Pilih repositori yang mengandungi aplikasi web statik anda.
- Cawangan: Pilih cawangan yang ingin anda gunakan untuk penggunaan.
- Butiran binaan:

- #### Pratetap binaan: Pilih rangka kerja yang digunakan untuk membina aplikasi anda
- cth., React, Angular, Vue dan sebagainya. (Lokasi aplikasi: Nyatakan folder yang mengandungi kod aplikasi anda).
- cth., (jika berada dalam direktori akar / Lokasi API: Jika anda mempunyai API, nyatakan lokasinya).
- pilihan (Lokasi output: Nyatakan folder tempat output binaan dijana).
- cth., build atau dist (Semak dan cipta).

4. Semak tetapan anda dan klik “Create”. Azure akan menyediakan sumber yang diperlukan dan mencipta aliran kerja GitHub Actions dalam repositori anda.
Aliran Kerja GitHub Actions

5. Azure akan mencipta fail aliran kerja GitHub Actions secara automatik dalam repositori anda
.github (workflows/azure-static-web-apps-/.yml<name>. Aliran kerja ini akan mengendalikan proses binaan dan penggunaan.)Pantau penggunaan

6. Pergi ke tab “Actions” dalam repositori GitHub anda.
Anda sepatutnya melihat aliran kerja sedang berjalan. Aliran kerja ini akan membina dan menggunakan aplikasi web statik anda ke Azure.
Apabila aliran kerja selesai, aplikasi anda akan tersedia di URL Azure yang diberikan.
Contoh Fail Aliran Kerja

### Berikut ialah contoh rupa fail aliran kerja GitHub Actions:

name: Azure Static Web Apps CI
CD/Sumber Tambahan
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

### Dokumentasi Azure Static Web Apps
- [Dokumentasi GitHub Actions](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentasi GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->