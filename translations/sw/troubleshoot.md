# Mwongozo wa Kutatua Matatizo wa AI-For-Beginners

Mwongozo huu hukusaidia kutatua matatizo ya kawaida unayokumbana nayo unapotumia au kuchangia kwenye [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) hifadhi. Kila tatizo lina maelezo ya usuli, dalili, ufafanuzi na suluhisho za hatua kwa hatua.

---

## Yaliyomo

- [Matatizo ya Jumla](#general-issues)
- [Matatizo ya Usakinishaji](#installation-issues)
- [Matatizo ya Usanidi](#configuration-issues)
- [Kuendesha Notebooks](#running-notebooks)
- [Matatizo ya Utendaji](#performance-problems)
- [Matatizo ya Tovuti ya Kitabu cha Kiada](#textbook-website-problems)
- [Matatizo ya Kuchangia](#contributing-issues)
- [Maswali Yanayoulizwa Mara kwa Mara](#faq)
- [Kupata Usaidizi](#getting-help)

---

## Matatizo ya Jumla

### 1. Hifadhi Haikloni Vizuri

**Maelezo ya Usuli:** Kukloni hukuruhusu kunakili hifadhi kwenye mashine yako.

**Dalili:**
- Hitilafu: `fatal: repository not found`
- Hitilafu: `Permission denied (publickey)`

**Sababu Zinazowezekana:**
- URL isiyo sahihi ya hifadhi
- Ruhusa zisizotosha
- Vifunguo vya SSH havijasanidiwa

**Suluhisho:**
1. **Kagua URL ya hifadhi.**  
   Tumia URL ya HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Badili utumie HTTPS ikiwa SSH itashindwa.**  
   Ukiona `Permission denied (publickey)`, tumia kiungo cha HTTPS kilicho hapo juu badala ya SSH.
3. **Sanidi vifunguo vya SSH (hiari).**  
   Ikiwa ungependa kutumia SSH, fuata [mwongozo wa SSH wa GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Matatizo ya Usakinishaji

### 2. Matatizo ya Mazingira ya Python

**Maelezo ya Usuli:** Hifadhi hii hutegemea Python na maktaba mbalimbali.

**Dalili:**
- Hitilafu: `ModuleNotFoundError: No module named '<package>'`
- Hitilafu za uingizaji unapoendesha hati au notebooks

**Sababu Zinazowezekana:**
- Vitegemezi havijasakinishwa
- Toleo lisilo sahihi la Python

**Suluhisho:**
1. **Sanidi mazingira pepe.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Sakinisha vitegemezi.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Kagua toleo la Python.**  
   Tumia Python 3.11 au 3.12. Keras 3.15 na Transformers 5.27 zinahitaji Python 3.11 au toleo jipya zaidi. Matoleo yaliyofungwa ya NumPy 1.26, SciPy 1.13 na pandas 2.2.2 ya kozi hii hayatoi vifurushi vilivyo tayari kwa Python 3.13 au matoleo mapya zaidi, ingawa matoleo mapya ya TensorFlow yanayaunga mkono.
   ```bash
   python --version
   ```

### 3. Jupyter Haijasakinishwa

**Maelezo ya Usuli:** Notebooks ni nyenzo kuu ya kujifunzia.

**Dalili:**
- Hitilafu: `jupyter: command not found`
- Notebooks zinashindwa kuanzishwa

**Sababu Zinazowezekana:**
- Jupyter haijasakinishwa

**Suluhisho:**
1. **Sakinisha Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   au, ikiwa unatumia Anaconda:
   ```bash
   conda install notebook
   ```
2. **Anzisha Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Migongano ya Matoleo ya Vitegemezi

**Maelezo ya Usuli:** Miradi inaweza kuharibika ikiwa matoleo ya vifurushi hayalingani.

**Dalili:**
- Hitilafu au maonyo kuhusu matoleo yasiyooana

**Sababu Zinazowezekana:**
- Vifurushi vya Python vya zamani au vinavyokinzana

**Suluhisho:**
1. **Sakinisha katika mazingira safi.**  
   Futa venv ya zamani/mazingira ya conda na uunde jipya.
2. **Tumia matoleo mahususi.**  
   Tekeleza kila wakati:
   ```bash
   pip install -r requirements.txt
   ```
   Ikiwa hili halitafaulu, sakinisha vifurushi vinavyokosekana mwenyewe kama ilivyoelezwa kwenye README.
3. **`No module named 'importlib_resources'` notebook inapoitisha `tfds.load`.**
   `tensorflow-datasets` huingiza kifurushi hiki lakini hukiorodhesha kwa Python ya matoleo yaliyo chini ya 3.9 pekee. Mahitaji yaliyosasishwa ya kozi na ya NLP TensorFlow yanakiorodhesha. Sakinisha tena mahitaji hayo au tekeleza:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` unapoingiza `tensorflow_datasets`.**
   Mazingira ya zamani ya kozi yalitumia TensorFlow 2.17, iliyoweka protobuf chini ya toleo la 5 na kuleta mgongano na metadata mpya zaidi ya TensorFlow Datasets. Unda mazingira mapya kwa kutumia `requirements.txt`, badala ya kuboresha protobuf pekee. Sasa TensorFlow hubaki kwenye toleo la 2.21 ili ilingane na la Binder `tensorflow-text==2.21.1`; mahitaji tofauti ya NLP pia huiweka kwenye `tf-keras` 2.21. Usiboreshe mojawapo ya haya hadi 2.22 pekee.
5. **`ValueError: NoneType copy mode not allowed` unapohifadhi modeli ya Keras.**
   Keras 3.16 hupitisha `copy=None` kwa NumPy wakati wa kuhifadhi uzani, lakini NumPy 1.26 ya kozi hii haiungi mkono thamani hiyo ya hoja. Mahitaji yanaweka Keras 3.15, ambayo huhifadhi na kupakia upya modeli kwa NumPy 1.26. Sakinisha tena mahitaji yaliyosasishwa badala ya kubadilisha NumPy katika mazingira yaliyopo ya kozi.

---

## Matatizo ya Usanidi

### 5. Vigeu vya Mazingira Havijawekwa

**Maelezo ya Usuli:** Baadhi ya moduli zinaweza kuhitaji funguo, tokeni au mipangilio ya usanidi.

**Dalili:**
- Hitilafu: `KeyError` au maonyo kuhusu usanidi unaokosekana

**Sababu Zinazowezekana:**
- Vigeu vinavyohitajika vya mazingira havijawekwa

**Suluhisho:**
1. **Angalia kama kuna `.env.example` au faili zinazofanana.**
2. **Unda faili ya `.env` na ujaze thamani zinazohitajika.**
3. **Pakia upya terminal au IDE yako baada ya kuweka vigeu vya mazingira.**

---

## Kuendesha Notebooks

### 6. Notebook Haifunguki au Haiendeshwi

**Maelezo ya Usuli:** Jupyter notebooks zinahitaji usanidi unaofaa.

**Dalili:**
- Notebook inashindwa kuanzishwa
- Kivinjari hakifunguki chenyewe

**Sababu Zinazowezekana:**
- Jupyter haijasakinishwa
- Matatizo ya usanidi wa kivinjari

**Suluhisho:**
1. **Sakinisha Jupyter (tazama Matatizo ya Usakinishaji hapo juu).**
2. **Fungua notebooks mwenyewe.**
   - Nakili URL kutoka kwenye terminal (kwa mfano, `http://localhost:8888/?token=...`) na ubandike kwenye kivinjari chako.

### 7. Kernel Inavunjika au Kuganda

**Maelezo ya Usuli:** Kernel za notebook zinaweza kuvunjika kwa sababu ya vikomo vya rasilimali au hitilafu za msimbo.

**Dalili:**
- Kernel huzima au kuwashwa upya mara kwa mara
- Hitilafu za kumbukumbu kujaa

**Sababu Zinazowezekana:**
- Seti kubwa za data
- Msimbo au vifurushi visivyooana

**Suluhisho:**
1. **Anzisha upya kernel.**  
   Tumia kitufe cha "Restart Kernel" katika Jupyter.
2. **Kagua matumizi ya kumbukumbu.**  
   Funga programu zisizotumika.
3. **Endesha notebooks kwenye mifumo ya wingu.**  
   Tumia [Google Colab](https://colab.research.google.com/) au [notebooks katika Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Matatizo ya Utendaji

### 8. Notebooks Zinaendeshwa Polepole

**Maelezo ya Usuli:** Baadhi ya kazi za AI zinahitaji kumbukumbu na CPU nyingi.

**Dalili:**
- Utekelezaji wa polepole
- Feni ya kompyuta mpakato inazunguka kwa sauti kubwa

**Sababu Zinazowezekana:**
- Seti kubwa za data au modeli
- Rasilimali chache za mfumo

**Suluhisho:**
1. **Tumia mfumo wa wingu.**
   - Pakia notebook kwenye Colab, au iendeshe katika notebooks za Azure Machine Learning.
2. **Punguza ukubwa wa seti ya data.**
   - Tumia data ya sampuli kwa mazoezi.
3. **Funga programu zisizohitajika.**
   - Fungua nafasi katika RAM ya mfumo.

### 9. Notebook ya TensorFlow Inaonekana Kukwama kwenye Convolution

**Maelezo ya Usuli:** TensorFlow inaweza kutumia maktaba ya Intel ya oneDNN kuharakisha baadhi ya shughuli kwenye CPU. Huwashwa kwa chaguomsingi, na TensorFlow huchapisha mstari unaoanza na `oneDNN custom operations are on` inapoanza.

**Dalili:**
- Seli inayoendesha mtandao wa convolutional kwenye CPU, kwa mfano utabiri wa kwanza wa VGG16 katika `AdversarialCat_TF` notebook ya somo la transfer learning, huchukua dakika nyingi huku kiini kimoja au viwili vya CPU vikiwa na shughuli nyingi
- Seli hiyo hiyo hukamilika ndani ya sekunde chache kwenye kompyuta nyingine

**Sababu Zinazowezekana:**
- Kwenye kompyuta moja ya Windows tuliyopima, TensorFlow 2.22.0 ilihitaji sekunde 281 kwa utabiri wa kwanza wa VGG16 kwa mipangilio ya chaguomsingi, na sekunde 0.5 oneDNN ilipozimwa. Hatujui ni vichakataji na matoleo gani ya TensorFlow yanayoathiriwa, kwa hiyo jaribu hili kama uwezekano, si kama kanuni.
- Uingizaji wa kwanza ulio polepole au modeli ambayo bado inapakuliwa. Hilo ni tatizo tofauti: subiri upakuaji ukamilike kwanza.

**Suluhisho:**
1. **Simamisha notebook na uwashe upya kernel.**
2. **Zima oneDNN kabla TensorFlow haijaingizwa.** Weka mistari hii kwenye seli ya kwanza, kabla ya `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Ikiwa TensorFlow ilikuwa tayari imeingizwa kwenye kernel hii, iwashe upya kernel kwanza, kwa kuwa mpangilio huu husomwa mara moja tu.
3. **Usiibadilishe ikiwa notebooks zako zinaendeshwa kwa kasi ya kawaida.** Mipangilio hiyo miwili huendesha hesabu kwa mpangilio tofauti, kwa hiyo namba unazoona zinaweza kutofautiana kidogo.

---

## Matatizo ya Tovuti ya Kitabu cha Kiada

### 10. Sura Haipakii

**Maelezo ya Usuli:** Kitabu cha kiada cha mtandaoni huonyesha masomo na sura.

**Dalili:**
- Sura (kwa mfano, Transformers/BERT) haipo au haifunguki

**Tatizo Linalojulikana:**  
- [Tatizo #303](https://github.com/microsoft/AI-For-Beginners/issues/303): “18 Transformers. BERT. haiwezi kufunguliwa kwenye tovuti ya kitabu cha kiada.” Limesababishwa na hitilafu ya jina la faili (`READMEtransformers.md` badala ya `README.md`).

**Suluhisho:**
1. **Kagua kama kuna hitilafu za kubadilisha majina ya faili.**  
   Ikiwa unachangia, hakikisha faili za sura zimepewa majina `README.md`.
2. **Ripoti faili zinazokosekana.**  
   Fungua issue kwenye GitHub ukiweka jina la sura na maelezo ya hitilafu.

---

## Matatizo ya Kuchangia

### 11. PR Haijakubaliwa au Build Zinashindwa

**Maelezo ya Usuli:** Michango lazima ifaulu majaribio na kufuata miongozo.

**Dalili:**
- Ombi la kuvuta mabadiliko limekataliwa
- Hitilafu za/pipeline ya CI/CD

**Sababu Zinazowezekana:**
- Majaribio yanayoshindwa
- Kutofuata viwango vya uandishi wa msimbo

**Suluhisho:**
1. **Soma miongozo ya kuchangia.**
   - Fuata [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Endesha majaribio ndani ya kompyuta yako kabla ya kusukuma mabadiliko.**
3. **Kagua kanuni za linting au mahitaji ya uumbizaji.**

---

## Maswali Yanayoulizwa Mara kwa Mara

### Ninaweza kupata wapi usaidizi kuhusu moduli mahususi?
- Kwa kawaida kila moduli huwa na README yake. Anzia hapo kwa vidokezo vya usanidi na matumizi.

### Ninaripotije hitilafu au kuomba kipengele?
- [Fungua Issue kwenye GitHub](https://github.com/microsoft/AI-For-Beginners/issues/new) ukiwa na maelezo wazi na hatua za kurudia tatizo.

### Je, ninaweza kuomba usaidizi ikiwa tatizo langu halijaorodheshwa?
- Ndiyo! Kwanza tafuta issues zilizopo, na usipopata tatizo lako, fungua issue mpya.

---

## Kupata Usaidizi

- **Angalia Issues:** [Issues za GitHub](https://github.com/microsoft/AI-For-Beginners/issues)
- **Uliza Maswali:** Tumia GitHub Discussions au fungua issue.
- **Jumuiya:** Tazama viungo vya hifadhi kwa chaguo za/gumzo/jukwaa.

---

_Ilisasishwa Mwisho: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->