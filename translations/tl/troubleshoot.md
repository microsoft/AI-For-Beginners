# Gabay sa Pag-troubleshoot ng AI-For-Beginners

Tinutulungan ka ng gabay na ito na lutasin ang mga karaniwang problemang nararanasan habang ginagamit o nag-aambag sa [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) repository. Kasama sa bawat problema ang konteksto, mga sintomas, paliwanag, at sunod-sunod na solusyon.

---

## Talaan ng mga Nilalaman

- [Mga Pangkalahatang Isyu](#general-issues)
- [Mga Isyu sa Pag-install](#installation-issues)
- [Mga Isyu sa Configuration](#configuration-issues)
- [Pagpapatakbo ng mga Notebook](#running-notebooks)
- [Mga Problema sa Performance](#performance-problems)
- [Mga Problema sa Website ng Aklat-aralin](#textbook-website-problems)
- [Mga Isyu sa Pag-aambag](#contributing-issues)
- [Mga Madalas Itanong](#faq)
- [Paghingi ng Tulong](#getting-help)

---

## Mga Pangkalahatang Isyu

### 1. Hindi Maayos ang Pag-clone ng Repository

**Konteksto:** Nagbibigay-daan ang pag-clone na kopyahin mo ang repository papunta sa iyong makina.

**Mga Sintomas:**
- Error: `fatal: repository not found`
- Error: `Permission denied (publickey)`

**Mga Posibleng Sanhi:**
- Maling URL ng repository
- Hindi sapat ang mga pahintulot
- Hindi naka-configure ang mga SSH key

**Mga Solusyon:**
1. **Tingnan ang URL ng repository.**  
   Gamitin ang HTTPS URL:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Lumipat sa HTTPS kung pumalya ang SSH.**  
   Kung makita mo ang `Permission denied (publickey)`, gamitin na lang ang HTTPS link sa itaas sa halip na SSH.
3. **I-configure ang mga SSH key (opsyonal).**  
   Kung gusto mong gumamit ng SSH, sundin ang [gabay ng GitHub para sa SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Mga Isyu sa Pag-install

### 2. Mga Problema sa Python Environment

**Konteksto:** Nakadepende ang repository sa Python at iba't ibang library.

**Mga Sintomas:**
- Error: `ModuleNotFoundError: No module named '<package>'`
- Mga error sa pag-import habang nagpapatakbo ng mga script o notebook

**Mga Posibleng Sanhi:**
- Hindi naka-install ang mga dependency
- Maling bersyon ng Python

**Mga Solusyon:**
1. **Mag-set up ng virtual environment.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **I-install ang mga dependency.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Tingnan ang bersyon ng Python.**  
   Gumamit ng Python 3.11 o 3.12. Nangangailangan ang Keras 3.15 at Transformers 5.27 ng Python 3.11 o mas bago. Walang handang pakete ang mga naka-pin na bersyon ng NumPy 1.26, SciPy 1.13 at pandas 2.2.2 ng kurso para sa Python 3.13 o mas bago, kahit sinusuportahan ito ng mas bagong mga release ng TensorFlow.
   ```bash
   python --version
   ```

### 3. Hindi Naka-install ang Jupyter

**Konteksto:** Mahalagang sanggunian sa pag-aaral ang mga notebook.

**Mga Sintomas:**
- Error: `jupyter: command not found`
- Hindi mailunsad ang mga notebook

**Mga Posibleng Sanhi:**
- Hindi naka-install ang Jupyter

**Mga Solusyon:**
1. **I-install ang Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   o, kung gumagamit ng Anaconda:
   ```bash
   conda install notebook
   ```
2. **Simulan ang Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Mga Salungatan sa Bersyon ng Dependency

**Konteksto:** Maaaring masira ang mga proyekto kung hindi nagtutugma ang mga bersyon ng package.

**Mga Sintomas:**
- Mga error o babala tungkol sa mga hindi magkatugmang bersyon

**Mga Posibleng Sanhi:**
- Luma o magkakasalungat na Python package

**Mga Solusyon:**
1. **Mag-install sa malinis na environment.**  
   Burahin ang lumang venv/conda environment at gumawa ng bago.
2. **Gumamit ng eksaktong mga bersyon.**  
   Palaging patakbuhin ang:
   ```bash
   pip install -r requirements.txt
   ```
   Kung pumalya ito, manu-manong i-install ang mga nawawalang package gaya ng inilalarawan sa README.
3. **`No module named 'importlib_resources'` kapag tumawag ang isang notebook sa `tfds.load`.**
   `tensorflow-datasets` ini-import ang package na ito pero idinedeklara lang ito para sa Python na mas luma sa 3.9. Parehong nakalista ito sa na-update na mga requirement ng kurso at NLP TensorFlow. I-install muli ang mga requirement na iyon o patakbuhin ang:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` kapag nag-import ka ng `tensorflow_datasets`.**
   Gumamit ang mas lumang mga environment ng kurso ng TensorFlow 2.17, na naglimita sa protobuf sa mas mababa sa 5 at sumalungat sa metadata ng mas bagong TensorFlow Datasets. Gumawa ng bagong environment gamit ang na-update na `requirements.txt`, sa halip na protobuf lang ang i-upgrade. Nananatili na ngayon sa 2.21 ang TensorFlow upang tumugma sa `tensorflow-text==2.21.1`ng Binder; nananatili rin sa `tf-keras` 2.21 ang hiwalay na mga requirement ng NLP. Huwag i-update nang mag-isa ang alinman sa mga ito sa 2.22.
5. **`ValueError: NoneType copy mode not allowed` kapag nagse-save ng Keras model.**
   Ipinapasa ng Keras 3.16 ang `copy=None` sa NumPy kapag nagse-save ng mga weight, pero hindi sinusuportahan ng NumPy 1.26 ng kurso ang halagang iyon para sa argument. Naka-pin sa Keras 3.15 ang mga requirement; nakakapag-save at nakakapag-load muli ito ng mga model gamit ang NumPy 1.26. I-install muli ang mga na-update na requirement sa halip na baguhin ang NumPy sa kasalukuyang environment ng kurso.

---

## Mga Isyu sa Configuration

### 5. Hindi Naka-set ang mga Environment Variable

**Konteksto:** Maaaring mangailangan ang ilang module ng mga key, token, o setting ng configuration.

**Mga Sintomas:**
- Error: `KeyError` o mga babala tungkol sa nawawalang configuration

**Mga Posibleng Sanhi:**
- Hindi naka-set ang mga kinakailangang environment variable

**Mga Solusyon:**
1. **Tingnan kung may mga `.env.example` o katulad na file.**
2. **Gumawa ng `.env` file at ilagay rito ang mga kinakailangang value.**
3. **I-reload ang iyong terminal o IDE pagkatapos i-set ang mga environment variable.**

---

## Pagpapatakbo ng mga Notebook

### 6. Hindi Mabuksan o Mapatakbo ang Notebook

**Konteksto:** Kailangan ng wastong setup ang mga Jupyter notebook.

**Mga Sintomas:**
- Hindi mailunsad ang notebook
- Hindi awtomatikong bumubukas ang browser

**Mga Posibleng Sanhi:**
- Hindi naka-install ang Jupyter
- Mga isyu sa configuration ng browser

**Mga Solusyon:**
1. **I-install ang Jupyter (tingnan sa itaas ang Mga Isyu sa Pag-install).**
2. **Manu-manong buksan ang mga notebook.**
   - Kopyahin ang URL mula sa terminal (hal., `http://localhost:8888/?token=...`) at i-paste ito sa iyong browser.

### 7. Nagka-crash o Nagyeyelo ang Kernel

**Konteksto:** Maaaring mag-crash ang mga kernel ng notebook dahil sa mga limitasyon sa resource o mga error sa code.

**Mga Sintomas:**
- Paulit-ulit na humihinto o nagre-restart ang kernel
- Mga error dahil sa kakulangan ng memorya

**Mga Posibleng Sanhi:**
- Malalaking dataset
- Hindi magkatugmang code o mga package

**Mga Solusyon:**
1. **I-restart ang kernel.**  
   Gamitin ang button na "Restart Kernel" sa Jupyter.
2. **Tingnan ang paggamit ng memorya.**  
   Isara ang mga application na hindi ginagamit.
3. **Patakbuhin ang mga notebook sa mga cloud platform.**  
   Gamitin ang [Google Colab](https://colab.research.google.com/) o [mga notebook sa Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Mga Problema sa Performance

### 8. Mabagal Tumakbo ang mga Notebook

**Konteksto:** Nangangailangan ng malaking memorya at CPU ang ilang gawain sa AI.

**Mga Sintomas:**
- Mabagal ang pagpapatakbo
- Malakas ang tunog ng bentilador ng laptop

**Mga Posibleng Sanhi:**
- Malalaking dataset o model
- Limitado ang mga resource ng system

**Mga Solusyon:**
1. **Gumamit ng cloud platform.**
   - I-upload ang notebook sa Colab, o patakbuhin ito sa mga notebook ng Azure Machine Learning.
2. **Bawasan ang laki ng dataset.**
   - Gumamit ng sample na data sa pagsasanay.
3. **Isara ang mga programang hindi kailangan.**
   - Magbakante ng RAM ng system.

### Mukhang Natigil ang TensorFlow Notebook Habang Nagpapatakbo ng Convolution

**Konteksto:** Maaaring gumamit ang TensorFlow ng Intel oneDNN library upang pabilisin ang ilang operasyon sa CPU. Naka-on ito bilang default, at nagpi-print ang TensorFlow ng linyang nagsisimula sa `oneDNN custom operations are on` kapag nagsisimula ito.

**Mga Sintomas:**
- Tumatakbo nang maraming minuto ang cell na nagpapatakbo ng convolutional network sa CPU, halimbawa ang unang prediction ng VGG16 sa `AdversarialCat_TF` notebook ng aralin tungkol sa transfer learning, habang abala ang isa o dalawang CPU core
- Natapos ang parehong cell sa loob ng ilang segundo sa ibang computer

**Mga Posibleng Sanhi:**
- Sa nag-iisang Windows computer na sinubukan namin, kinailangan ng TensorFlow 2.22.0 ng 281 segundo para sa unang prediction ng VGG16 gamit ang default na setting, at 0.5 segundo nang naka-off ang oneDNN. Hindi namin alam kung aling mga processor at bersyon ng TensorFlow ang apektado, kaya subukan ito kung kinakailangan; huwag ituring na pangkalahatang tuntunin.
- Mabagal na unang pag-import o model na kasalukuyan pang dina-download. Ibang problema ito: hintaying matapos muna ang pag-download.

**Mga Solusyon:**
1. **Ihinto ang notebook at i-restart ang kernel.**
2. **I-off ang oneDNN bago i-import ang TensorFlow.** Ilagay ang mga linyang ito sa unang cell, bago ang unang `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Kung na-import na ang TensorFlow sa kernel na ito, i-restart muna ang kernel dahil isang beses lang binabasa ang setting.
3. **Huwag itong galawin kung normal ang bilis ng mga notebook mo.** Magkakaiba ang pagkakasunod-sunod ng mga kalkulasyon sa dalawang setting, kaya maaaring bahagyang magkaiba ang mga numerong makikita mo.

---

## Mga Problema sa Website ng Aklat-aralin

### 10. Hindi Naglo-load ang Kabanata

**Konteksto:** Ipinapakita ng online na aklat-aralin ang mga aralin at kabanata.

**Mga Sintomas:**
- Hindi lumalabas o bumubukas ang isang kabanata (hal., Transformers/BERT) ay nawawala o hindi bumubukas

**Kilalang Isyu:**  
- [Isyu #303](https://github.com/microsoft/AI-For-Beginners/issues/303): “Hindi mabuksan ang 18 Transformers. BERT. sa website ng aklat-aralin.” Dulot ito ng error sa pangalan ng file (`READMEtransformers.md` sa halip na `README.md`).

**Mga Solusyon:**
1. **Tingnan kung may mga error sa pagpapalit ng pangalan ng file.**  
   Kung nag-aambag ka, tiyaking pinangalanan ang mga file ng kabanata bilang `README.md`.
2. **Iulat ang mga nawawalang file.**  
   Magbukas ng isyu sa GitHub at ilagay ang pangalan ng kabanata at mga detalye ng error.

---

## Mga Isyu sa Pag-aambag

### 11. Hindi Tinanggap ang PR o Pumapalya ang mga Build

**Konteksto:** Dapat pumasa sa mga test at sumunod sa mga alituntunin ang mga kontribusyon.

**Mga Sintomas:**
- Tinanggihan ang pull request
- Mga error sa pipeline ng/CI/CD

**Mga Posibleng Sanhi:**
- Pumapalya ang mga test
- Hindi sumusunod sa mga pamantayan sa pag-code

**Mga Solusyon:**
1. **Basahin ang mga alituntunin sa pag-aambag.**
   - Sundin ang [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Patakbuhin ang mga test nang lokal bago mag-push.**
3. **Tingnan ang mga tuntunin sa linting o mga kinakailangan sa pag-format.**

---

## Mga Madalas Itanong

### Saan ako makakahanap ng tulong para sa mga partikular na module?
- Karaniwang may sariling README ang bawat module. Doon magsimula para sa mga tip sa setup at paggamit.

### Paano ako mag-uulat ng bug o hihiling ng feature?
- [Magbukas ng isyu sa GitHub](https://github.com/microsoft/AI-For-Beginners/issues/new) na may malinaw na paglalarawan at mga hakbang upang muling magawa ang problema.

### Maaari ba akong humingi ng tulong kung wala sa listahan ang problema ko?
- Oo! Hanapin muna kung may mga umiiral nang isyu; kung hindi mo makita ang problema mo, gumawa ng bagong isyu.

---

## Paghingi ng Tulong

- **Tingnan ang mga Isyu:** [Mga Isyu sa GitHub](https://github.com/microsoft/AI-For-Beginners/issues)
- **Magtanong:** Gamitin ang GitHub Discussions o magbukas ng isyu.
- **Komunidad:** Tingnan ang mga link ng repository para sa mga opsyon sa chat/at forum.

---

_Huling Na-update: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->