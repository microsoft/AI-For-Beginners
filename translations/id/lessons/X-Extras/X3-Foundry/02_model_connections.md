# Koneksi Model: Deployment Native atau Koneksi ke Model Lain?

> **Divalidasi langsung terhadap proyek Foundry dengan deployment GlobalStandard gpt-5.4-mini, 2026-12-11**, khusus untuk Bagian B: skrip listing dijalankan sekali secara nyata. **Tidak divalidasi langsung:** Bagian A (panduan instruktur dan langkah-langkah di portal), koneksi proyek nyata, dan Foundry User sebagai satu-satunya peran. Lihat [README.md](README.md) untuk seluruh materi tambahan, dan bagian akhir panduan ini untuk hal-hal yang belum diverifikasi.

Selamat datang! Setiap lab di folder ini mengirim teks ke sebuah **model** yang berjalan di cloud. Kode Anda tidak pernah mengatakan "gunakan file model ini". Kode Anda menyebut sesuatu yang ada di proyek Foundry Anda, lalu proyek tersebut menangani sisanya. Panduan ini menjelaskan dua jenis nama yang dapat Anda gunakan dan membantu Anda menentukan mana yang aman untuk kelas.

Panduan ini terdiri dari dua bagian:

* **Bagian A** ditujukan untuk *instruktur*: orang yang menyiapkan proyek Foundry dan menentukan model mana yang boleh digunakan kelas.
* **Bagian B** ditujukan untuk *peserta didik*: latihan singkat, **hanya-baca** . Bagian ini mencantumkan isi proyek Anda agar Anda dapat membedakan kedua jenis nama tersebut. Bagian ini tidak mengubah apa pun.

Anda dapat membaca Bagian B tanpa mengerjakan Bagian A, dan Anda tidak perlu menjalankan skrip apa pun untuk mempelajari halaman ini.

## Dua Cara Model Terhubung ke Kode Anda

Beberapa istilah yang digunakan dalam panduan ini:

| Istilah | Artinya di sini |
|---|---|
| **deployment** | salinan model bernama yang siap digunakan di dalam resource Foundry proyek Anda. Kode Anda menggunakan *nama*, deployment tersebut, yang dipilih seseorang, bukan nama model itu sendiri |
| **koneksi** | tautan yang tersimpan di proyek Anda menuju sesuatu di luar proyek, misalnya model yang sudah di-deploy di resource Foundry lain, di resource Azure OpenAI, atau di balik gateway. Proyek menyimpan alamat dan detail autentikasi, sehingga kode Anda tidak |
| **cakupan** | siapa yang dapat menggunakan koneksi: hanya satu proyek (*cakupan proyek*), atau setiap proyek di resource yang sama (*cakupan resource*) |
| **backend** | layanan yang benar-benar menjalankan model di balik suatu nama |
| **gateway** | layanan di depan satu atau beberapa backend yang memberikan satu alamat untuk semuanya. Azure API Management adalah salah satu contohnya |
| **alias** | nama yang diberikan gateway kepada model yang dirutekannya. Di balik alias, gateway menentukan backend mana yang akan menjawab |
| **identitas terkelola** | identitas yang diberikan Azure kepada proyek Anda agar proyek dapat memanggil layanan Azure lain tanpa kata sandi atau kunci |
| **hanya-baca** | membaca informasi tanpa mengubah apa pun |

Materi tambahan ini mengajarkan dua jalur secara berdampingan:

| | Deployment native | Koneksi proyek |
|---|---|---|
| Apa itu | model yang di-deploy di resource Foundry proyek Anda | tautan ke model yang sudah di-deploy di tempat lain |
| Yang Anda tetapkan di `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Untuk gateway, `<model-name>` adalah alias yang dipilih untuk koneksi tersebut |
| `01_first_response.py` | mencari deployment (hanya-baca), mencetak model, versi, dan jenis deployment-nya, lalu mengajukan satu pertanyaan | mencetak catatan, melewati pencarian, dan tetap mengajukan pertanyaan. Jika layanan menolaknya, skrip berhenti dengan jawaban tersebut |
| `03_prompt_agent.py` dan `04_agent_framework.py` | menyimpan nama di agen lalu membacanya kembali: "menggunakan deployment model '...'" | menyimpan referensi dan membacanya kembali: "menggunakan koneksi proyek '...'" (model '...')" |
| Siapa yang mengelola seluruh siklus hidup model | pemilik resource Foundry Anda | pemilik tujuan, yang mungkin orang atau tim lain |
| Apa yang dapat berubah tanpa Anda melakukan apa pun | kuota dan tanggal penghentian model | kedua hal tersebut, ditambah kunci yang dirotasi, izin yang dicabut, deployment yang dihapus, atau alias yang kini mengarah ke model lain |

Learn menyebut jalur kedua sebagai *model terkoneksi* (sebelumnya disebut *model terkoneksi admin*). Ada jenis koneksi lain, seperti koneksi ke layanan pencarian, tetapi tidak ada kaitannya dengan panduan ini.

## Bagian A: Panduan Instruktur

Baca bagian ini sebelum meminta kelas menggunakan koneksi. Jika Anda hanya menginginkan jalur native, lanjutkan ke Bagian B.

### A1. Mulai dengan Deployment Native

Gunakan deployment native kecuali ada alasan untuk tidak menggunakannya. Koneksi sepadan dengan upaya tambahan jika model yang Anda perlukan *sudah* di-deploy di tempat lain, misalnya di resource Azure OpenAI yang sudah dijalankan organisasi Anda, atau di balik gateway yang dikendalikan organisasi Anda. Deployment native lebih sederhana, dan Anda mengendalikan seluruh siklus hidupnya.

### A2. Buat Koneksi (Khusus Instruktur)

**Skrip peserta didik tidak boleh membuat atau mengubah koneksi**, dan notebook kelas tidak boleh mengonfigurasi infrastruktur bersama. Koneksi menjadi tanggung jawab orang yang mengelola proyek dan tujuan. Buat koneksi di portal Foundry (nama menu dapat berubah, jadi ikuti halaman Learn di Referensi jika namanya berbeda):

1. Masuk di <https://ai.azure.com> dan pastikan tombol **New Foundry** diaktifkan.
2. Buka proyek Anda lalu pilih **Connections**. (**Models > Connections** menampilkan koneksi model.)
3. Pilih **Add connection**, lalu **Model**.
4. Pilih sumber. Untuk kelas, **Microsoft Foundry**, **Azure OpenAI** dan **AI Gateway** adalah sumber yang dibahas dalam panduan ini. Sumber **OpenAI** (alamat yang kompatibel dengan OpenAI ditambah kunci) (alamat yang kompatibel dengan OpenAI ditambah kunci) serta sumber **Serverless Model (preview)** bukan pilihan bawaan di sini.
5. Pilih **cakupan minimum**. Gunakan *cakupan proyek*, agar hanya proyek kelas yang dapat menggunakan koneksi tersebut. Koneksi dengan *cakupan resource* tersedia bagi setiap proyek di resource tersebut, yang mungkin mencakup kelas lain.
6. Pilih **hanya model atau alias yang diperlukan kelas.** Learn meminta "setidaknya satu model atau alias yang mendukung protokol dan alat agen Anda". Untuk materi tambahan ini, artinya protokol Responses dan pemanggilan alat (fungsi) .
7. Berikan akses ke tujuan kepada identitas terkelola proyek Anda. Minta pemilik tujuan memberikan **peran dengan hak istimewa minimum yang hanya mengizinkan pemanggilan model**, jangan pernah gunakan Owner atau Contributor. Halaman Learn tidak menyebutkan peran untuk langkah ini, jadi panduan ini juga tidak menyebutkannya.

Jika ada pilihan, utamakan Microsoft Entra ID (identitas terkelola proyek) daripada kunci. Kunci melewati pemeriksaan peran dan menjadi rahasia tambahan yang harus dilindungi. Jika koneksi menyimpan kunci, biarkan kunci itu di sana: jangan salin ke dalam skrip, notebook, `.env` file, atau repositori ini.

### A3. Tentukan Apakah Koneksi Dapat Diterima

Periksa setiap baris. Jika ada pemeriksaan yang gagal, **tolak koneksinya**.

| Pemeriksaan | Tolak jika | Cara mengetahuinya |
|---|---|---|
| Cakupan | cakupannya lebih luas daripada yang diperlukan kelas (koneksi dengan cakupan resource yang dapat digunakan proyek lain dalam resource tersebut), atau koneksi berada di proyek yang berbeda dari proyek peserta didik | portal menampilkan cakupannya. Buka koneksi dari proyek peserta didik |
| Target | proyek tidak dapat menjangkau tujuan, atau pemilik tujuan belum memberikan akses kepada identitas terkelola | prompt pengujian di A4 gagal dengan jawaban terkait autentikasi, izin, atau tidak ditemukan. Jangan "memperbaikinya" dengan kunci yang tidak diberikan kepada Anda |
| Protokol | model atau alias yang dipilih tidak mendukung protokol **Responses** yang digunakan lab, atau tidak mendukung pemanggilan alat | Pemeriksaan Learn sendiri: kirim prompt dasar, lalu uji pemanggilan alat (A4). Untuk gateway, URL dasar diakhiri dengan `/openai/v1`, tanpa nama deployment di jalurnya dan tanpa `api-version` |
| Backend | Anda tidak dapat menyebutkan model, versi, dan wilayah sebenarnya di baliknya, atau pemiliknya tidak bersedia mempertahankan ketersediaannya setidaknya selama enam bulan setelah kelas | tanyakan kepada pemilik tujuan secara tertulis. Alias atau kunci yang dirotasi dapat mengubah jawaban tanpa perubahan apa pun di proyek Anda |
| Perutean | gateway memilih backend untuk Anda (perutean yang tidak transparan) atau beralih ke model lain saat terjadi kegagalan | minta aturan perutean. Jika ada kemungkinan backend yang tidak dapat Anda pastikan, tolak koneksi tersebut |
| Penilai | penilai berbasis **model** (model yang memberi skor pada jawaban model lain) yang Anda tambahkan ke latihan evaluasi itu sendiri diakses melalui koneksi yang tidak lolos pemeriksaan ini | skor materi tambahan ini sendiri dihitung dengan Python biasa (kecocokan persis) dan tidak memerlukan penilai. Jika Anda menambahkannya, penilai itu harus tetap tersedia selama enam bulan yang sama dengan model yang dinilainya |
| Fitur | langkah lab memerlukan memori agen, guardrail, Foundry IQ, pengoptimalan agen, pembuatan data sintetis, audio waktu nyata, atau model keputusan visi | Learn mencantumkan fitur-fitur ini sebagai tidak didukung oleh model terkoneksi. Jangan sertakan fitur tersebut di kelas |

> **Koneksi yang berhasil saja bukan berarti model telah disetujui.** Koneksi menunjukkan bahwa proyek Anda dapat menjangkau sesuatu. Koneksi tidak memberi tahu model mana yang akan menjawab, apakah model itu masih akan tersedia dalam enam bulan, siapa yang membayarnya, atau kuota mana yang berlaku. Panduan ini tidak memverifikasi cara penagihan model terkoneksi, jadi tanyakan kepada pemilik tujuan.

### A4. Uji Satu Prompt, Lalu Alat Secara Terpisah

Atur dua variabel lingkungan seperti yang dijelaskan di [README.md](README.md), langkah 3, tetapi gunakan referensi koneksi sebagai model:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Perhatikan keluaran dalam dua bagian terpisah:

1. **Satu prompt.** Baris `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` menunjukkan bahwa agen menyimpan referensi Anda dan proyek mengembalikannya. Baris berikutnya menampilkan pertanyaan berlabel, misalnya `The agent answered 'setup', which counts as: setup`. Itulah satu prompt yang dijawab melalui koneksi.
2. **Kontrak alat.** Baris `Tool call: lookup_lesson(...)` dan `The answer contains the lesson path the tool returned: yes` menunjukkan bahwa model meminta fungsi, kode Anda memeriksa argumen dan menjalankannya, lalu model menggunakan hasilnya. Model dapat menjawab prompt biasa tetapi tetap gagal saat memanggil alat, jadi ini merupakan pemeriksaan terpisah.

Jika salah satu bagian gagal, koneksi belum siap digunakan kelas. Skrip mengirim sekitar tiga permintaan ke model. Learn juga menyarankan Agent Playground di portal untuk melakukan dua pemeriksaan yang sama.

### A5. Jika Terjadi Kegagalan, Berhenti

Skrip mencetak satu pesan singkat lalu berhenti. Pesan tersebut diakhiri dengan "Tidak ada model, koneksi, atau endpoint lain yang dicoba." Anda harus melakukan hal yang sama: perbaiki koneksi, atau pilih jalur lain yang disetujui, lalu beri tahu peserta didik. Jangan pernah:

* mengarahkan skrip ke alamat backend itu sendiri, karena tindakan itu melewati gateway dan semua aturan yang diberlakukannya;
* menyalin kunci dari tujuan ke dalam skrip, notebook, atau variabel lingkungan;
* meneruskan token masuk milik peserta didik ke model terkoneksi atau gateway (Learn memperingatkan hal ini untuk alat yang bertindak atas nama pengguna, dan tidak satu pun skrip di sini melakukannya);
* membiarkan kode mencoba model lain secara diam-diam saat terjadi kegagalan.

Respons layanan sebenarnya terhadap koneksi yang dihapus atau tidak dapat dijangkau belum diperiksa. Skrip memberikan petunjuk khusus untuk status 400, 401, 403, 404, dan 429, serta menjawab status HTTP lainnya dengan "Layanan menjawab dengan HTTP ..." dan kalimat penutup yang sama.

### A6. Gateway dan Model Bawa Sendiri: Hanya Ekstensi Instruktur

Gateway atau **model bawa sendiri** (menggunakan model yang di-host oleh pihak lain)bukan bagian dari jalur peserta didik. Jika Anda menambahkannya:

* **Pastikan setiap backend** yang mungkin digunakan gateway: model, versi, dan wilayahnya, apakah mendukung protokol Responses, serta apakah mendukung pemanggilan alat. Tolak perutean yang tidak transparan, peralihan otomatis, dan alias apa pun yang tidak dapat Anda petakan ke backend bernama.
* Kirim alamat runtime lengkap milik gateway, jangan pernah alamat backend. Untuk Responses, Learn menyatakan bahwa URL dasar harus diakhiri dengan `/openai/v1`, tanpa nama deployment di jalurnya dan tanpa `api-version`.
* Jangan sertakan koneksi **Serverless Model** yang masih dalam pratinjau di kelas, kecuali tim Anda telah menyetujui risiko tersebut.
* Jangan menyusun langkah lab berdasarkan fitur yang tidak didukung model terkoneksi (lihat baris terakhir di A3).

### A7. Hal yang Perlu Dicatat

Simpan catatan singkat **di luar repositori**: tanggal dan nama proyek (bukan endpoint-nya), nama koneksi, sumber dan cakupannya, pemilik tujuan, model backend, versi, dan wilayahnya *sebagaimana dinyatakan oleh pemiliknya*, tanggal penghentian, protokol yang Anda uji, keluaran dari `03_prompt_agent.py`, dan hal-hal yang tidak Anda periksa. Jangan pernah mencatat kunci, token, endpoint, ID tenant atau langganan, maupun pesan asli peserta didik.

## Bagian B: Latihan Peserta Didik (Hanya-Baca)

Dalam latihan ini, Anda mencatat isi proyek dan mencari tahu model mana yang *native* dan mana yang diakses melalui *koneksi*. Anda memerlukan penyiapan dari [README.md](README.md), langkah 1 hingga 3 (paket, proses masuk, dan variabel lingkungan). Skrip ini hanya membaca `FOUNDRY_PROJECT_ENDPOINT`, sehingga dapat digunakan bahkan sebelum Anda memilih deployment.

### B1. Simpan Skrip

Simpan ini sebagai `list_models.py` di folder ini, di samping `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

Yang dilakukan skrip ini, secara sederhana: skrip masuk menggunakan `DefaultAzureCredential` (sesi `az login` Anda), membuka proyek Anda, dan membuat dua **baca** permintaan, satu untuk deployment dan satu untuk koneksi. Setiap daftar berada di `try`masing-masing, sehingga jika salah satu daftar tidak diizinkan, Anda tetap dapat melihat yang lain. Skrip mencetak nama dan jenis koneksi serta *tidak ada informasi lain tentangnya*: alamat, kredensial, dan metadata koneksi dapat menyimpan rahasia, dan skrip tidak pernah meminta kredensial dari layanan.

Kami pernah menjalankan skrip ini sekali pada proyek sungguhan. Skrip mengirim dua `GET` permintaan dan mencetak kedua daftar. Pengujian offline juga menjalankannya pada layanan tiruan dan memeriksa bahwa skrip hanya mengirim `GET` permintaan dan tidak pernah mencetak rahasia.

### B2. Jalankan

```powershell
python list_models.py
```

Output di bawah ini berasal dari layanan tiruan offline di `tests/`. Nama-nama tersebut dibuat-buat untuk pengujian dan bukan berasal dari proyek sungguhan. Dalam pengujian langsung kami, daftar sungguhan memiliki kolom yang sama: satu deployment native dengan model, versi, dan `GlobalStandard` jenisnya, serta daftar koneksi yang kosong.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Baca Output

* **nama** adalah nilai yang dimasukkan kode Anda ke `FOUNDRY_MODEL_DEPLOYMENT` untuk deployment native.
* **model** dan **versi** menunjukkan apa yang menurut proyek Anda berada di balik nama tersebut. `not reported` berarti proyek tidak menyebutkannya, yang tidak sama dengan "tidak ada".
* **jenis deployment** menunjukkan cara deployment di-host dan ditagihkan. `Standard` dan `GlobalStandard` adalah contohnya.
* **koneksi** adalah `none (native)` untuk deployment native. Nama berarti deployment tersebut berasal melalui koneksi itu.
* **Koneksi** hanya menampilkan nama dan jenis. Daftar tersebut tidak menunjukkan model mana yang disediakan oleh suatu koneksi. Tanyakan kepada instruktur Anda, atau buka **Models > Connections** di portal.

Dua hasil berikut valid dan bukan kesalahan:

* `could not list: Sign-in or permission problem ...` berarti peran Anda mungkin tidak mengizinkan Anda membaca daftar tersebut. Tulis "tidak diizinkan" pada tabel di bawah ini, lalu lanjutkan. (Kedua daftar berhasil dimuat dalam pengujian langsung kami, tetapi akun tersebut memiliki peran yang lebih luas daripada Foundry User, jadi peran mana yang dapat mencantumkan deployment atau koneksi BELUM DIVERIFIKASI.)
* Daftar koneksi yang kosong berarti proyek Anda tidak memiliki koneksi.

Setiap kesalahan layanan yang dijelaskan oleh skrip-skrip ini diakhiri dengan kalimat `No other model, connection or endpoint was tried.` Beberapa pesan tersebut menyebutkan `FOUNDRY_MODEL_DEPLOYMENT`, yang tidak digunakan oleh skrip ini. Abaikan bagian itu di sini.

### B4. Isi Tabel dan Jawab

Salin tabel ini dan isi satu baris untuk setiap deployment yang Anda lihat:

| Nama | Native atau terhubung? | Yang akan saya masukkan ke `FOUNDRY_MODEL_DEPLOYMENT` | Siapa pemilik modelnya? |
|---|---|---|---|
| | | | |

Lalu jawab dengan kata-kata Anda sendiri:

1. Deployment mana yang native, dan bagaimana Anda mengetahuinya?
2. Apakah ada deployment yang mencantumkan nama koneksi? Apa artinya bagi lokasi model tersebut berjalan?
3. Untuk masing-masing dari dua jalur, string persis apa yang akan Anda tetapkan ke `FOUNDRY_MODEL_DEPLOYMENT`, dan dari mana Anda mendapatkan setiap bagiannya?
4. Siapa pemilik model di balik koneksi? Sebutkan dua hal yang dapat dilakukan pemilik tersebut tanpa sepengetahuan Anda.

### B5. Buat Prediksi, Jangan Jalankan

Anda menetapkan `FOUNDRY_MODEL_DEPLOYMENT` ke referensi koneksi lalu menjalankan `01_first_response.py`. Apa yang dicetak skrip *sebelum* mengirim prompt? Permintaan mana yang **tidak** dikirim? Apa yang terjadi jika layanan menolak referensi tersebut? Tuliskan prediksi Anda, lalu cocokkan dengan kunci jawaban.

### Kunci Jawaban untuk Instruktur

| Pertanyaan | Jawaban |
|---|---|
| B4.1 | Baris yang kolom koneksinya menyatakan `none (native)` |
| B4.2 | Koneksi bernama berarti deployment tersebut berasal melalui koneksi itu, jadi model berjalan di tujuan, bukan di resource Anda. Hasil kosong tidak membuktikan apa pun: kami belum memverifikasi apakah layanan mencantumkan model terhubung dengan cara ini |
| B4.3 | Native: `<your-deployment-name>`. Koneksi: `<connection-name>/<model-name>`. Nama model, atau alias gateway, diperoleh dari instruktur atau dari **Models > Connections** di portal, karena daftar tersebut tidak menampilkannya |
| B4.4 | Pemilik tujuan. Mereka dapat menghapus deployment, merotasi kunci, mencabut akses proyek, memindahkan alias ke model lain, atau menghentikan model. Permintaan yang ditolak akan muncul sebagai kesalahan, tetapi alias yang diam-diam mengarah ke model lain tidak akan terlihat, itulah sebabnya A3 meminta backend secara tertulis |
| B5 | Skrip mencetak catatan "`FOUNDRY_MODEL_DEPLOYMENT` tampaknya merupakan koneksi proyek ('<connection-name>/<model-name>')", bukan nama deployment, jadi skrip ini tidak mencarinya ...". Skrip mengirim **tanpa** pencarian deployment. Lalu skrip mengirim prompt dengan referensi tersebut sebagai model. Jika layanan menolaknya, skrip mencetak penjelasan kesalahan lalu berhenti, serta menyatakan bahwa tidak ada model, koneksi, atau endpoint lain yang dicoba. Dalam pengujian langsung kami, referensi rekaan ditolak dengan HTTP 400 (koneksi tidak ditemukan)", yang menunjukkan bahwa layanan membaca bagian sebelum garis miring sebagai nama koneksi. Koneksi sungguhan tidak diuji |

## Hal yang Tidak Diverifikasi oleh Panduan Ini

| Belum diverifikasi | Mengapa hal ini penting |
|---|---|
| Bahwa rute Responses pada endpoint proyek menerima `<connection-name>/<model-name>` sungguhan saat dipanggil secara langsung (`01_first_response.py`) | proyek kami tidak memiliki koneksi. Referensi rekaan dibaca sebagai nama koneksi dan ditolak dengan (HTTP 400), baik pada rute langsung ini maupun saat agen dipanggil (`03_prompt_agent.py`). `03_prompt_agent.py` dan `04_agent_framework.py` menyimpan referensi dalam agen, yaitu penggunaan yang didokumentasikan |
| Bahwa deployment yang berasal melalui koneksi mencantumkan nama koneksinya dalam daftar | SDK memiliki kolom `connection_name` , tetapi daftar sungguhan yang kami lihat tidak memuat deployment terhubung |
| Kode status sebenarnya untuk koneksi yang dihapus atau tidak dapat dijangkau | koneksi rekaan menghasilkan HTTP 400. Untuk koneksi sungguhan yang dihapus atau tidak dapat dijangkau, skrip menangani situasi dengan aman, tetapi petunjuk persisnya mungkin berbeda |
| Peran mana yang dapat mencantumkan deployment dan koneksi | Bagian B mungkin menampilkan `could not list` |
| Bagaimana penggunaan model terhubung ditagihkan, dan kuota mana yang berlaku | tanyakan kepada pemilik tujuan |
| Peran apa yang harus diberikan tujuan kepada identitas terkelola proyek | halaman Learn tidak menyebutkannya |

## Referensi

* [Model terhubung untuk agen (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Kontrol akses berbasis peran untuk Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Jadwal penghentian model (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [SDK dan endpoint yang akan digunakan (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Kembali ke README materi tambahan](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->