# Sambungan Model: Deployment Asli atau Sambungan ke Model Lain?

> **Disahkan secara langsung terhadap projek Foundry dengan deployment GlobalStandard gpt-5.4-mini, 2026-12-11**, untuk Bahagian B sahaja: skrip penyenaraian dijalankan sekali secara sebenar. **Tidak disahkan secara langsung:** Bahagian A (panduan pengajar dan langkah portal), sambungan projek sebenar dan Foundry User sebagai satu-satunya peranan. Lihat [README.md](README.md) untuk keseluruhan bahan tambahan, dan bahagian akhir panduan ini untuk perkara yang masih belum disahkan.

Selamat datang! Setiap makmal dalam folder ini menghantar teks kepada **model** yang berjalan di awan. Kod anda tidak pernah menyatakan "gunakan fail model ini". Kod menamakan sesuatu yang wujud dalam projek Foundry anda, dan projek itu menguruskan selebihnya. Panduan ini menerangkan dua jenis nama yang boleh anda gunakan dan membantu anda menentukan pilihan yang selamat untuk kelas.

Panduan ini mempunyai dua bahagian:

* **Bahagian A** adalah untuk *pengajar*: orang yang menyediakan projek Foundry dan menentukan model yang boleh digunakan oleh kelas.
* **Bahagian B** adalah untuk *pelajar*: latihan **baca sahaja** yang ringkas. Bahagian ini menyenaraikan kandungan projek anda supaya anda boleh membezakan dua jenis nama tersebut. Tiada apa-apa yang diubah.

Anda boleh membaca Bahagian B tanpa melakukan Bahagian A, dan anda tidak perlu menjalankan sebarang skrip untuk mempelajari kandungan halaman ini.

## Dua Cara Model Disambungkan ke Kod Anda

Beberapa istilah yang digunakan dalam panduan ini:

| Istilah | Maksudnya di sini |
|---|---|
| **deployment** | salinan model bernama yang sedia digunakan dalam sumber Foundry projek anda. Kod anda menggunakan *namanya*, yang dipilih oleh seseorang, bukan nama model itu sendiri |
| **sambungan** | pautan yang disimpan dalam projek anda ke sesuatu di luar projek tersebut, contohnya model yang telah di-deploy dalam sumber Foundry lain, dalam sumber Azure OpenAI atau di sebalik get laluan. Projek menyimpan alamat dan butiran log masuk, jadi kod anda tidak |
| **skop** | siapa yang boleh menggunakan sambungan: satu projek sahaja (*skop projek*), atau setiap projek dalam sumber yang sama (*skop sumber*) |
| **bahagian belakang** | perkhidmatan yang sebenarnya menjalankan model di sebalik sesuatu nama |
| **get laluan** | perkhidmatan di hadapan satu atau lebih bahagian belakang yang memberikan satu alamat kepada semuanya. Azure API Management ialah salah satu contohnya |
| **alias** | nama yang diberikan oleh get laluan kepada model yang dihalakannya. Di sebalik alias, get laluan menentukan bahagian belakang yang akan memberikan jawapan |
| **identiti terurus** | identiti yang diberikan oleh Azure kepada projek anda supaya projek boleh memanggil perkhidmatan Azure yang lain tanpa kata laluan atau kunci |
| **baca sahaja** | membaca maklumat dan tidak mengubah apa-apa |

Bahan tambahan ini mengajar dua laluan secara bersebelahan:

| | Deployment asli | Sambungan projek |
|---|---|---|
| Perkara itu | model yang di-deploy dalam sumber Foundry projek anda | pautan ke model yang telah di-deploy di tempat lain |
| Perkara yang anda tetapkan dalam `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Untuk get laluan, `<model-name>` ialah alias yang dipilih untuk sambungan |
| `01_first_response.py` | mencari deployment (baca sahaja), mencetak model, versi dan jenis deploymentnya, kemudian mengemukakan satu soalan | mencetak nota, melangkau carian dan tetap mengemukakan soalan. Jika perkhidmatan menolaknya, skrip berhenti dengan jawapan itu |
| `03_prompt_agent.py` dan `04_agent_framework.py` | menyimpan nama dalam ejen dan membacanya semula: "menggunakan deployment model '...'" | menyimpan rujukan dan membacanya semula: "menggunakan sambungan projek '...'" (model '...')" |
| Siapa yang menguruskan keseluruhan kitar hayat model | pemilik sumber Foundry anda | pemilik destinasi, yang mungkin orang atau pasukan lain |
| Perkara yang boleh berubah tanpa anda mengubah apa-apa | kuota dan tarikh penamatan model | kedua-dua perkara itu, serta kunci yang diputarkan, kebenaran yang ditarik balik, deployment yang dipadamkan atau alias yang kini menunjuk kepada model lain |

Learn menyebut laluan kedua sebagai *model bersambung* (dahulunya disebut *model bersambung pentadbir*). Jenis sambungan lain juga wujud, seperti sambungan ke perkhidmatan carian, dan perkara tersebut tiada kaitan dengan panduan ini.

## Bahagian A: Panduan Pengajar

Baca bahagian ini sebelum meminta kelas menggunakan sambungan. Jika anda hanya mahu menggunakan laluan asli, teruskan ke Bahagian B.

### A1. Mulakan dengan Deployment Asli

Gunakan deployment asli melainkan anda mempunyai sebab untuk tidak berbuat demikian. Sambungan berbaloi dengan usaha tambahan apabila model yang anda perlukan *telah pun* di-deploy di tempat lain, contohnya dalam sumber Azure OpenAI yang telah dikendalikan oleh organisasi anda, atau di sebalik get laluan yang dikawal oleh organisasi anda. Deployment asli lebih mudah, dan anda mengawal keseluruhan kitar hayatnya.

### A2. Cipta Sambungan (Untuk Pengajar Sahaja)

**Skrip pelajar tidak boleh mencipta atau mengubah sambungan**, dan buku nota kelas tidak boleh mengkonfigurasi infrastruktur kongsi. Sambungan ialah tanggungjawab pihak yang mengendalikan projek dan destinasi. Cipta sambungan dalam portal Foundry (nama menu mungkin berubah, jadi ikuti halaman Learn dalam Rujukan jika nama yang dipaparkan berbeza):

1. Log masuk di <https://ai.azure.com> dan pastikan togol **New Foundry** dihidupkan.
2. Buka projek anda dan pilih **Connections**. (**Models > Connections** memaparkan sambungan model.)
3. Pilih **Add connection**, kemudian **Model**.
4. Pilih sumber. Untuk kelas, **Microsoft Foundry**, **Azure OpenAI** dan **AI Gateway** ialah sumber yang diliputi dalam panduan ini. Sumber **OpenAI** (alamat serasi OpenAI serta kunci) (ialah alamat serasi OpenAI berserta kunci) dan sumber **Serverless Model (pratonton)** bukan sumber lalai di sini.
5. Pilih **skop minimum**. Gunakan *skop projek*, supaya hanya projek kelas yang boleh menggunakan sambungan tersebut. Sambungan berskop *sumber* tersedia untuk setiap projek dalam sumber itu, yang mungkin merangkumi kelas lain.
6. Pilih **hanya model atau alias yang diperlukan oleh kelas.** Learn meminta "sekurang-kurangnya satu model atau alias yang menyokong protokol dan alat ejen anda". Untuk bahan tambahan ini, maksudnya protokol Responses dan panggilan (fungsi) .
7. Berikan akses kepada identiti terurus projek anda untuk mencapai destinasi. Minta pemilik destinasi memberikan **peranan berkeistimewaan minimum yang hanya membenarkan panggilan kepada model**, jangan sekali-kali gunakan Owner atau Contributor. Halaman Learn tidak menamakan peranan untuk langkah ini, jadi panduan ini juga tidak menamakannya.

Jika ada pilihan, utamakan Microsoft Entra ID (identiti terurus projek) daripada kunci. Kunci memintas semakan peranan dan merupakan satu lagi rahsia yang perlu dilindungi. Jika sambungan itu menyimpan kunci, biarkan kunci itu di situ: jangan salinnya ke dalam skrip, buku nota, `.env` fail atau repositori ini.

### A3. Tentukan Sama Ada Sambungan Boleh Diterima

Semak setiap baris. Jika mana-mana semakan gagal, **tolak sambungan itu**.

| Semakan | Tolak jika | Cara mengetahuinya |
|---|---|---|
| Skop | skopnya lebih luas daripada kelas (sambungan berskop sumber yang boleh digunakan oleh projek lain dalam sumber itu), atau sambungan itu terletak dalam projek yang berbeza daripada projek pelajar | portal memaparkan skop. Buka sambungan daripada projek pelajar |
| Destinasi | projek tidak dapat mencapai destinasi, atau pemilik destinasi belum memberikan akses kepada identiti terurus | gesaan ujian dalam A4 gagal dengan jawapan log masuk, kebenaran atau tidak ditemui. Jangan "membaikinya" dengan kunci yang tidak diberikan kepada anda |
| Protokol | model atau alias yang dipilih tidak menyokong protokol **Responses** yang digunakan oleh makmal, atau tidak menyokong panggilan alat | Semakan Learn sendiri: hantar gesaan asas, kemudian uji panggilan alat (A4). Untuk get laluan, URL asas berakhir dengan `/openai/v1`, tanpa nama deployment dalam laluan dan tanpa `api-version` |
| Bahagian belakang | anda tidak dapat menamakan model sebenar, versi dan rantau di sebaliknya, atau pemiliknya tidak akan memastikan model tersedia sekurang-kurangnya enam bulan selepas kelas | minta pemilik destinasi memberikan jawapan bertulis. Alias atau kunci yang diputarkan boleh mengubah jawapan tanpa sebarang perubahan pada projek anda |
| Penghalaan | get laluan memilih bahagian belakang untuk anda (penghalaan yang tidak jelas) atau beralih kepada model lain apabila sesuatu model gagal | minta peraturan penghalaan. Jika terdapat mana-mana bahagian belakang yang mungkin digunakan tetapi tidak dapat anda sahkan, tolak sambungan itu |
| Penilai | penilai berasaskan **model** (model yang memberikan skor kepada jawapan model lain) yang anda tambahkan pada latihan penilaian itu sendiri dicapai melalui sambungan yang gagal dalam semakan ini | skor bahan tambahan ini sendiri dikira menggunakan Python biasa (padanan tepat) dan tidak memerlukan penilai. Jika anda menambahnya, pastikan ia kekal tersedia selama enam bulan yang sama seperti model yang dinilainya |
| Ciri | langkah makmal memerlukan memori ejen, pagar keselamatan, Foundry IQ, pengoptimuman ejen, penjanaan data sintetik, audio masa nyata atau model keputusan penglihatan | Learn menyenaraikan ciri-ciri ini sebagai tidak disokong dengan model bersambung. Jangan masukkannya dalam kelas |

> **Sambungan yang berjaya sahaja tidak bermaksud model itu diluluskan.** Sambungan menunjukkan bahawa projek anda boleh mencapai sesuatu. Sambungan itu tidak memberitahu model mana yang memberikan jawapan, sama ada model itu masih akan wujud dalam enam bulan, siapa yang membayarnya atau kuota yang terpakai. Panduan ini tidak mengesahkan cara model bersambung dibilkan, jadi tanyalah pemilik destinasi.

### A4. Uji Satu Gesaan, Kemudian Alat Secara Berasingan

Tetapkan dua pemboleh ubah persekitaran seperti dalam [README.md](README.md), langkah 3, tetapi gunakan rujukan sambungan sebagai model:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Perhatikan output dalam dua bahagian yang berasingan:

1. **Satu gesaan.** Baris `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` menunjukkan bahawa ejen menyimpan rujukan anda dan projek memulangkannya. Baris seterusnya memaparkan soalan berlabel, contohnya `The agent answered 'setup', which counts as: setup`. Itulah satu gesaan yang dijawab melalui sambungan.
2. **Kontrak alat.** Baris `Tool call: lookup_lesson(...)` dan `The answer contains the lesson path the tool returned: yes` menunjukkan bahawa model meminta fungsi, kod anda menyemak argumen dan menjalankannya, kemudian model menggunakan hasilnya. Model boleh menjawab gesaan biasa tetapi masih gagal membuat panggilan alat, jadi ini ialah semakan yang berasingan.

Jika salah satu bahagian gagal, sambungan itu belum sedia untuk kelas. Skrip menghantar kira-kira tiga permintaan kepada model. Learn juga mencadangkan Agent Playground dalam portal untuk melakukan dua semakan yang sama.

### A5. Jika Berlaku Kegagalan, Berhenti

Skrip mencetak satu mesej ringkas lalu berhenti. Mesej itu berakhir dengan "Tiada model, sambungan atau titik akhir lain yang telah dicuba." Anda patut melakukan perkara yang sama: baiki sambungan atau pilih laluan lain yang diluluskan, kemudian maklumkan kepada pelajar. Jangan sekali-kali:

* halakan skrip ke alamat bahagian belakang itu sendiri kerana tindakan tersebut memintas get laluan dan semua kawalan yang dikuatkuasakannya;
* salin kunci daripada destinasi ke dalam skrip, buku nota atau pemboleh ubah persekitaran;
* berikan token log masuk milik pelajar kepada model bersambung atau get laluan (Learn memberikan amaran ini untuk alat yang bertindak bagi pihak pengguna, dan tiada satu pun skrip di sini berbuat demikian);
* biarkan kod mencuba model lain secara senyap apabila model yang digunakan gagal.

Respons sebenar perkhidmatan terhadap sambungan yang dipadamkan atau tidak dapat dicapai belum diperiksa. Skrip memberikan petunjuk khusus untuk respons 400, 401, 403, 404 dan 429, dan untuk sebarang status HTTP lain, skrip memaparkan "Perkhidmatan memberikan respons HTTP ..." berserta ayat penutup yang sama.

### A6. Get Laluan dan Model Bawa Sendiri: Sambungan untuk Pengajar Sahaja

Get laluan atau **bawa model sendiri** (menggunakan model yang dihoskan oleh pihak lain)bukan sebahagian daripada laluan pelajar. Jika anda menambahkannya:

* **Sahkan setiap bahagian belakang** yang mungkin digunakan oleh get laluan: model, versi dan rantau; sama ada ia menggunakan protokol Responses dan menyokong panggilan alat. Tolak penghalaan yang tidak jelas, peralihan automatik dan sebarang alias yang tidak dapat anda padankan dengan bahagian belakang bernama.
* Hantar alamat masa jalan penuh get laluan, bukan alamat bahagian belakang. Untuk Responses, Learn menyatakan supaya URL asas berakhir dengan `/openai/v1`, tanpa nama deployment dalam laluan dan tanpa `api-version`.
* Jauhkan sambungan **Serverless Model** yang masih dalam pratonton daripada kelas, melainkan pasukan anda telah bersetuju menerima risiko tersebut.
* Jangan bina langkah makmal berdasarkan ciri yang tidak disokong oleh model bersambung (lihat baris terakhir A3).

### A7. Perkara yang Perlu Direkodkan

Simpan rekod ringkas **di luar repositori**: tarikh dan nama projek (bukan titik akhirnya), nama, sumber dan skop sambungan, pemilik destinasi, model bahagian belakang, versi dan rantau *seperti yang dinyatakan oleh pemilik*, tarikh penamatan, protokol yang anda uji, output `03_prompt_agent.py`, dan perkara yang tidak anda semak. Jangan sekali-kali merekodkan kunci, token, titik akhir, ID penyewa atau langganan, atau mesej sebenar pelajar.

## Bahagian B: Latihan Pelajar (Baca Sahaja)

Dalam latihan ini, anda menyenaraikan kandungan projek anda dan menentukan model yang *asli* serta model yang menggunakan *sambungan*. Anda memerlukan persediaan daripada [README.md](README.md), langkah 1 hingga 3 (pakej, log masuk dan pemboleh ubah persekitaran). Skrip ini hanya membaca `FOUNDRY_PROJECT_ENDPOINT`, jadi skrip ini berfungsi walaupun anda belum memilih deployment.

### B1. Simpan Skrip

Simpan ini sebagai `list_models.py` dalam folder ini, bersebelahan dengan `foundry_common.py`:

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

Perkara yang dilakukan skrip ini secara ringkas: skrip ini log masuk menggunakan `DefaultAzureCredential` (sesi `az login` anda), membuka projek anda dan membuat dua **permintaan baca** , satu untuk deployment dan satu untuk sambungan. Setiap senarai berada dalam `try`, jadi jika satu senarai tidak dibenarkan, anda masih dapat melihat senarai yang lain. Skrip ini mencetak nama dan jenis sambungan serta *tiada maklumat lain tentangnya*: alamat, bukti kelayakan dan metadata sambungan boleh mengandungi rahsia, dan skrip ini tidak pernah meminta bukti kelayakan daripada perkhidmatan.

Kami menjalankan skrip ini sekali terhadap projek sebenar. Skrip ini menghantar dua `GET` permintaan `GET` dan mencetak kedua-dua senarai. Ujian luar talian juga menjalankannya terhadap perkhidmatan palsu dan memastikan skrip ini hanya menghantar

### permintaan dan tidak pernah mencetak rahsia.

```powershell
python list_models.py
```

B2. Jalankannya `tests/`Output di bawah datang daripada perkhidmatan palsu luar talian dalam `GlobalStandard` . Nama-nama tersebut direka untuk ujian dan bukan daripada projek sebenar. Dalam ujian langsung kami, senarai sebenar mempunyai lajur yang sama: satu deployment asli dengan model, versi dan

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### jenisnya, serta senarai sambungan yang kosong.

* **B3. Baca Output** nama `FOUNDRY_MODEL_DEPLOYMENT` ialah nilai yang dimasukkan oleh kod anda dalam
* **untuk deployment asli.** model **dan** versi `not reported` ialah maklumat yang dinyatakan oleh projek anda tentang perkara di sebalik nama tersebut.
* **bermaksud projek tidak menyatakan maklumat itu, dan ini tidak sama dengan "tiada apa-apa".** jenis deployment `Standard` menunjukkan cara deployment dihoskan dan dibilkan. `GlobalStandard` dan
* **ialah contoh.** sambungan `none (native)` ialah
* **untuk deployment asli. Nama menunjukkan bahawa deployment itu disediakan melalui sambungan tersebut.** B3. Baca Output **Sambungan > hanya memaparkan nama dan jenis. Senarai itu tidak menunjukkan model yang disediakan oleh sambungan. Tanya pengajar anda atau buka** Model

Sambungan

* `could not list: Sign-in or permission problem ...` dalam portal. (Dua hasil berikut adalah sah dan bukan kesilapan:)
* bermaksud peranan anda mungkin tidak membenarkan anda membaca senarai itu. Tulis "tidak dibenarkan" dalam jadual di bawah dan teruskan.

Kedua-dua senarai berfungsi dalam ujian langsung kami, tetapi akaun itu mempunyai peranan yang lebih luas daripada Foundry User, jadi peranan mana yang boleh menyenaraikan deployment atau sambungan BELUM DISAHKAN. `No other model, connection or endpoint was tried.` Senarai sambungan yang kosong bermaksud projek anda tidak mempunyai sambungan. `FOUNDRY_MODEL_DEPLOYMENT`Setiap ralat perkhidmatan yang diterangkan oleh skrip ini berakhir dengan ayat

### Sesetengah mesej itu menyebut

, yang tidak digunakan oleh skrip ini. Abaikan bahagian itu di sini.

| B4. Isi Jadual dan Jawab Soalan | Salin jadual ini dan isi satu baris bagi setiap deployment yang anda lihat: | Nama `FOUNDRY_MODEL_DEPLOYMENT` | Asli atau bersambung? |
|---|---|---|---|
| | | | |

Perkara yang akan saya masukkan dalam

1. Siapakah pemilik model?
2. Kemudian jawab dengan kata-kata anda sendiri:
3. Deployment yang manakah asli, dan bagaimana anda mengetahuinya? `FOUNDRY_MODEL_DEPLOYMENT`Adakah mana-mana deployment menamakan sambungan? Apakah yang diberitahu oleh hal itu tentang tempat modelnya dijalankan?
4. Bagi setiap satu daripada dua laluan itu, rentetan tepat apakah yang akan anda tetapkan dalam

### , dan dari manakah anda akan mendapatkan setiap bahagiannya?

Siapakah pemilik model di sebalik sambungan? Nyatakan dua perkara yang boleh dilakukan oleh pemilik itu tanpa anda sedari. `FOUNDRY_MODEL_DEPLOYMENT` B5. Buat Ramalan, Jangan Jalankan `01_first_response.py`Anda menetapkan *kepada rujukan sambungan lalu menjalankan* . Apakah yang dicetak oleh skrip ini **sebelum** menghantar gesaan? Permintaan yang manakah tidak

### dihantar? Apakah yang berlaku jika perkhidmatan menolak rujukan itu? Catat ramalan anda, kemudian semak dengan skema jawapan.

| Skema Jawapan untuk Pengajar | Soalan |
|---|---|
| Jawapan | B4.1 `none (native)` |
| Baris yang lajur sambungannya menyatakan | B4.2 |
| Nama sambungan bermaksud deployment itu disediakan melalui sambungan tersebut, jadi model dijalankan di destinasi, bukan dalam sumber anda. Hasil yang kosong tidak membuktikan apa-apa: kami belum mengesahkan bahawa perkhidmatan menyenaraikan model bersambung dengan cara ini | B4.3 `<your-deployment-name>`Asli: `<connection-name>/<model-name>`. Sambungan: **. Nama model atau alias get laluan diperoleh daripada pengajar atau daripada > Model** Sambungan |
| dalam portal, kerana penyenaraian itu tidak memaparkannya | B4.4 |
| Pemilik destinasi. Mereka boleh memadamkan deployment, menggilirkan kunci, menarik balik akses projek, memindahkan alias kepada model lain atau menghentikan penggunaan model itu. Permintaan yang ditolak akan muncul sebagai ralat, tetapi alias yang senyap-senyap menunjuk kepada model lain tidak akan kelihatan, sebab itulah A3 meminta butiran bahagian belakang secara bertulis | B5`FOUNDRY_MODEL_DEPLOYMENT` Skrip ini mencetak nota " ('<connection-name>/<model-name>')kelihatan seperti sambungan projek **", bukan nama deployment, jadi skrip ini tidak mencarinya ...". Skrip ini menghantar** tiada (carian deployment. Kemudian skrip menghantar gesaan dengan rujukan itu sebagai model. Jika perkhidmatan menolaknya, skrip mencetak ralat yang diterangkan lalu berhenti, dan menyatakan bahawa tiada model, sambungan atau titik akhir lain dicuba. Dalam ujian langsung kami, rujukan rekaan ditolak dengan HTTP 400)sambungan tidak ditemui |

## , yang menunjukkan bahawa perkhidmatan membaca bahagian sebelum garis miring sebagai nama sambungan. Sambungan sebenar tidak diuji

| Perkara yang Tidak Disahkan oleh Panduan Ini | Tidak disahkan |
|---|---|
| Sebab perkara ini penting `<connection-name>/<model-name>` Bahawa laluan Responses pada titik akhir projek menerima (`01_first_response.py`) | sebenar apabila anda memanggilnya secara langsung (projek kami tidak mempunyai sambungan. Rujukan rekaan dibaca sebagai nama sambungan lalu ditolak dengan)HTTP 400 (`03_prompt_agent.py`). `03_prompt_agent.py` , pada laluan langsung ini dan juga apabila ejen dipanggil `04_agent_framework.py` serta |
| menyimpan rujukan itu dalam ejen, iaitu penggunaan yang didokumenkan | Bahawa deployment yang disediakan melalui sambungan melaporkan nama sambungannya dalam senarai `connection_name` SDK mempunyai medan |
| , tetapi senarai sebenar yang kami lihat tidak mempunyai deployment bersambung | Kod status sebenar bagi sambungan yang dipadamkan atau tidak dapat dicapai |
| sambungan rekaan menghasilkan HTTP 400. Bagi sambungan sebenar yang dipadamkan atau tidak dapat dicapai, skrip mengendalikannya dengan selamat, tetapi petunjuk yang tepat mungkin berbeza | Peranan yang boleh menyenaraikan deployment dan sambungan `could not list` |
| Bahagian B mungkin menunjukkan | Cara penggunaan pada model bersambung dibilkan dan kuota yang digunakan |
| tanya pemilik destinasi | Peranan yang perlu diberikan oleh destinasi kepada identiti terurus projek |

## halaman Learn tidak menyatakan peranan tersebut

* [Rujukan (Model bersambung untuk ejen)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Learn (Kawalan akses berasaskan peranan untuk Microsoft Foundry)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Learn (Jadual persaraan model)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Learn (SDK dan titik akhir yang perlu digunakan)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Learn](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->