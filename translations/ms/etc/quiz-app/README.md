# Kuiz

Kuiz ini ialah kuiz sebelum dan selepas kuliah untuk kurikulum AI di https://aka.ms/ai-beginners

## Menambah set kuiz terjemahan

Tambahkan terjemahan kuiz dengan mencipta struktur kuiz yang sepadan dalam `assets/translations` folder. Kuiz kanonik terdapat dalam `assets/translations/en`. Kuiz dibahagikan kepada beberapa kumpulan mengikut pelajaran. Pastikan penomboran sepadan dengan bahagian kuiz yang betul. Terdapat 48 kuiz dalam kurikulum ini: satu kuiz sebelum kuliah dan satu kuiz selepas kuliah untuk setiap satu daripada 24 pelajaran.

Selepas mengedit terjemahan, edit fail index.js dalam folder terjemahan untuk mengimport semua fail mengikut konvensyen dalam `en`.

Edit fail `index.js` dalam `assets/translations` untuk mengimport fail terjemahan baharu.

Kemudian, edit menu lungsur dalam `App.vue` dalam aplikasi ini untuk menambahkan bahasa anda. Pastikan singkatan setempat sepadan dengan nama folder bagi bahasa anda.

Akhir sekali, edit semua pautan kuiz dalam pelajaran terjemahan, jika ada, supaya menyertakan penyetempatan ini sebagai parameter pertanyaan: `?loc=fr` sebagai contoh.

## Persediaan projek

Gunakan Node.js 24 LTS. Aplikasi ini menggunakan Vue 3 dan Vite. Teks kuiz kekal dalam fail
terjemahan sedia ada; Vue I18n tidak diperlukan untuk memilih fail ini.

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

### Menyemak kod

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

Ujian pelayar merangkumi navigasi kuiz, pemarkahan, pemilihan bahasa dan parameter bahasa yang
tidak disokong. Jalankan `npm audit --audit-level=low` untuk menyemak
kedua-dua kebergantungan masa jalan dan pembangunan bagi mengetahui kerentanan yang diketahui.

### Sesuaikan konfigurasi

Lihat [rujukan konfigurasi Vite](https://vite.dev/config/).

Penghargaan: Terima kasih kepada versi asal aplikasi kuiz ini: https://github.com/arpan45/simple-quiz-vue

## Menyebarkan ke Azure

Berikut ialah panduan langkah demi langkah untuk membantu anda bermula:

1. Fork repositori GitHub
Pastikan kod aplikasi web statik anda berada dalam repositori GitHub anda. Fork repositori ini.

2. Cipta Azure Static Web App
- Cipta dan [akaun Azure](http://azure.microsoft.com)
- Pergi ke [portal Azure](https://portal.azure.com) 
- Klik “Create a resource” dan cari “Static Web App”.
- Klik “Create”.

3. Konfigurasikan Static Web App
- Asas: Langganan: Pilih langganan Azure anda.
- Kumpulan Sumber: Cipta kumpulan sumber baharu atau gunakan yang sedia ada.
- Nama: Berikan nama untuk aplikasi web statik anda.
- Rantau: Pilih rantau yang paling hampir dengan pengguna anda.

- #### Butiran Penyebaran:
- Sumber: Pilih “GitHub”.
- Akaun GitHub: Berikan kebenaran kepada Azure untuk mengakses akaun GitHub anda.
- Organisasi: Pilih organisasi GitHub anda.
- Repositori: Pilih repositori yang mengandungi aplikasi web statik anda.
- Cabang: Pilih cabang yang ingin anda gunakan untuk penyebaran.

- #### Butiran Binaan:
- Pratetap Binaan: Pilih rangka kerja yang digunakan untuk membina aplikasi anda (cth., React, Angular, Vue dan sebagainya.).
- Lokasi Aplikasi: Tentukan folder yang mengandungi kod aplikasi anda (cth., / jika berada di akar).
- Lokasi API: Jika anda mempunyai API, tentukan lokasinya (pilihan).
- Lokasi Output: Tentukan folder tempat output binaan dijana (cth., build atau dist).

4. Semak dan Cipta
Semak tetapan anda dan klik “Create”. Azure akan menyediakan sumber yang diperlukan dan mencipta aliran kerja GitHub Actions dalam repositori anda.

5. Aliran Kerja GitHub Actions
Azure akan mencipta fail aliran kerja GitHub Actions secara automatik dalam repositori anda (.github/workflows/azure-static-web-apps-<name>.yml). Aliran kerja ini akan mengendalikan proses binaan dan penyebaran.

6. Pantau Penyebaran
Pergi ke tab “Actions” dalam repositori GitHub anda.
Anda sepatutnya melihat aliran kerja sedang berjalan. Aliran kerja ini akan membina dan menyebarkan aplikasi web statik anda ke Azure.
Setelah aliran kerja selesai, aplikasi anda akan tersedia melalui URL Azure yang diberikan.

### Contoh Fail Aliran Kerja

Berikut ialah contoh rupa fail aliran kerja GitHub Actions:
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

### Sumber Tambahan
- [Dokumentasi Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentasi GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->