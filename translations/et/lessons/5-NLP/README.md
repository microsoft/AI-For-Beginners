# Loomuliku keele töötlemine

![NLP-ülesannete ülevaade joonisel](../../../../translated_images/et/ai-nlp.b22dcb8ca4707cea.webp)

Selles jaotises keskendume närvivõrkude kasutamisele ülesannete lahendamiseks, mis on seotud **loomuliku keele töötlemisega (NLP)**. Arvutid peaksid suutma lahendada palju NLP-probleeme:

* **Teksti klassifitseerimine** on tüüpiline tekstijadade klassifitseerimisülesanne. Näiteks võib e-kirju liigitada rämpspostiks või tavapostiks ning artikleid spordi-, äri-, poliitikaartikliteks jne. Vestlusrobotite arendamisel peame sageli mõistma ka seda, mida kasutaja öelda tahtis – sel juhul tegeleme **kavatsuse klassifitseerimisega**. Sageli tuleb kavatsuse klassifitseerimisel käsitleda paljusid kategooriaid.
* **Sentimentanalüüs** tuvastab teksti meelestatuse. See võib olla klassifitseerimisülesanne (näiteks positiivne või negatiivne) või regressiooniülesanne (pideva skoori ennustamine). **aspektipõhises sentimentanalüüsis** (ABSA)omistame sentimenti eri aspektidele, näiteks: *Mulle meeldis selle restorani köök, aga õhkkond oli kohutav*.
* **Nimeolemite tuvastamine** (NER) tähendab tekstist teatud olemite eraldamise ülesannet. Näiteks võime soovida mõista, et fraasis *Mul on vaja homme Pariisi lennata* sõna *homme* tähistab kuupäeva ja *Pariis* on asukoht.  
* **Märksõnade eraldamine** sarnaneb NER-iga, kuid peame automaatselt eraldama lause tähenduse seisukohalt olulised sõnad, ilma konkreetsete olemitüüpide jaoks eeltreenimata.
* **Tekstide klasterdamine** võib olla kasulik, kui tahame sarnased laused rühmitada, näiteks tehnilise toe vestlustes esinevad sarnased päringud.
* **Küsimustele vastamine** tähendab mudeli võimet vastata konkreetsele küsimusele. Mudel saab sisendiks tekstilõigu ja küsimuse ning peab esitama tekstis koha, kus küsimuse vastus sisaldub (või mõnikord genereerima vastuse teksti).
* **Teksti genereerimine** on mudeli võime genereerida uut teksti. Seda võib käsitleda klassifitseerimisülesandena, mis ennustab järgmist tähte/või sõna mingi *tekstiviiba põhjal*. Täiustatud teksti genereerimise mudelid, mida nimetatakse suurteks keelemudeliteks (GPT-perekond on üks näide, vt [õppetundi 20](./20-LangModels/README.md))suudavad lahendada ka muid NLP-ülesandeid, näiteks klassifitseerimist, kasutades tehnikat nimega [viibaprogrammeerimine](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) või [viibitehnika](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Teksti kokkuvõtte tegemine** on meetod, mille puhul soovime, et arvuti „loeks” pika teksti läbi ja võtaks selle mõne lausega kokku.
* **Masintõlget** võib käsitleda ühe keele teksti mõistmise ja teises keeles teksti genereerimise kombinatsioonina.

Alguses lahendati enamik NLP-ülesandeid traditsiooniliste meetoditega, näiteks grammatikate abil. Näiteks kasutati masintõlkes parsereid algse lause süntaksipuuks teisendamiseks, seejärel eraldati lause tähenduse esitamiseks kõrgema taseme semantilised struktuurid ning selle tähenduse ja sihtkeele grammatika põhjal genereeriti tõlge. Tänapäeval lahendatakse paljusid NLP-ülesandeid tõhusamalt närvivõrkude abil.

> Paljud klassikalised NLP-meetodid on rakendatud teegis [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) Pythoni teek. Veebis on suurepärane [NLTK raamat](https://www.nltk.org/book/) , mis kirjeldab, kuidas NLTK abil eri NLP-ülesandeid lahendada.

Meie kursusel keskendume peamiselt närvivõrkude kasutamisele NLP-s ning kasutame vajaduse korral NLTK-d.

Oleme juba õppinud, kuidas kasutada närvivõrke tabelandmete ja piltide töötlemiseks. Peamine erinevus nende andmetüüpide ja teksti vahel seisneb selles, et tekst on muutuva pikkusega jada, samas kui piltide sisendi suurus on ette teada. Kuigi konvolutsioonvõrgud suudavad sisendandmetest mustreid eraldada, on tekstimustrid keerukamad. Näiteks võib eitus olla subjektist meelevaldselt paljude sõnade kaugusel (nt *Mulle ei meeldi apelsinid*, aga *Mulle ei meeldi need suured värvilised maitsvad apelsinid*), kuid seda tuleks siiski tõlgendada ühe mustrina. Seega peame keele töötlemiseks kasutusele võtma uut tüüpi närvivõrgud, näiteks *korduvvõrgud* ja *transformerid*.

## Teekide installimine

PyTorchi nõuded (`requirements-pytorch.txt`) ja TensorFlow nõuded (`requirements-tf.txt`) on praeguste märkmike jaoks uuendatud. Eelkõige:

* PyTorchi märkmikud ei kasuta enam `torchtext`, mille [arendus on lõpetatud](https://docs.pytorch.org/text/stable/). Andmete laadimiseks ja sõnavarade loomiseks kasutavad need iga õppetunni kaustas olevat väikest `nlpdata.py` abifunktsiooni ning manustuste märkmikus kasutatavad GloVe-vektorid pärinevad `gensim.downloader`.
* TensorFlow märkmikud kasutavad Keras 3 versiooni, mille versioonid on fikseeritud failis [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Failis pole Hugging Face Transformersi loetletud: [Transformers v5 eemaldab TensorFlow tausttoe](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), seega loob TensorFlow transformerite märkmik oma transformeriploki ega peenhäälesta Hugging Face BERTi mudeleid; selleks kasuta PyTorchi märkmikku.
* `tensorflow_text` -l pole Windowsi jaoks wheel-pakette, seega installitakse see ainult Linuxis ja macOS-is. Ükski TensorFlow märkmik seda ei vaja.
* `tensorflow-datasets` impordib `importlib_resources` , kuid deklareerib selle ainult Pythonile, mille versioon on vanem kui 3.9, seega on see kirjas nii selles failis kui ka kursuse nõuete loendis. Samuti on PyArrow versioon fikseeritud väärtusele 25.0.0, et säilitada ühilduvus kursuse NumPy 1.26 keskkonnaga. Juurtaseme requirements kasutab nüüd sama TensorFlow 2.21 versiooniperekonda; vanemates TensorFlow 2.17 keskkondades võib tekkida protobufi konflikt (vt [troubleshoot.md](../../troubleshoot.md)).
* TensorFlow nimeolemite tuvastamise märkmik vajab `ner_dataset.csv` faili, mis on saadaval saidil [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), mille peate alla laadima märkmiku kausta.

Kasutage eraldatud keskkonda ja kontrollige valitud märkmiku sõltuvusi. Kahel raamistikul on eraldi nõuded.

**EXECUTED-FULL:** Praegused TensorFlow nõuded installiti koos kursuse ja Binderi nõuetega Linuxi Dockeris, kasutades Python 3.11.18 ja 3.12.16, NumPy 1.26.4 ning SciPy 1.13.1. Repositooriumi juurkataloogist käsk `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` läbis kõik kaheksa võrguühenduseta kontrolli, sealhulgas andmestiku ettevalmistamise, tokeniseerimise, treenimise ja mudeli salvestamise.

**EXECUTED-SMOKE:** Nende nõuete varasemad versioonid installiti Python 3.13-s, kus kuus TensorFlow Datasetsi märkmikku ja seitse PyTorchi märkmikku käivitati läbi oma esimese kuue koodilahtri.

**NOT RUN:** NLP märkmikke ei käivitatud uuendatud tarkvarakomplektil uuesti täielikult. Mõned laadivad alla andmestikke või eeltreenitud mudeleid (manustuste märkmik laadib alla umbes 1,7 GB), mis võib nõuda märkimisväärselt kettaruumi ja võrguühendust.

> TensorFlow abil NLP-ga saab tutvuda veebilehel [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Märkused PyTorchi abikoodi kohta

PyTorchi abifunktsioonid reserveerivad andmestiku sõnavaras indeksi 0 täite jaoks ja indeksi 1 tundmatute sõnade jaoks. Kui kasutate välist sõnavara ilma `<unk>`, määrake `unk` indeks väärtuseks `encode` ning veenduge, et mudelil oleks vastav manustusrida. Esitatud epohhi kadu on skalaarsest partiikaost arvutatud valimitega kaalutud keskmine; summeeritud kaod jagatakse näidete arvuga.

## GPU hoiatus

Selles jaotises treenime mõnes näites üsna suuri mudeleid.
* **Kasutage GPU-toega arvutit**: Suurte mudelitega töötamisel on ooteaja vähendamiseks soovitatav käivitada märkmikud GPU-toega arvutis.
* **GPU mälu piirangud**: GPU kasutamisel võib juhtuda, et GPU mälu saab otsa, eriti suurte mudelite treenimisel.
* **GPU mälu kasutus**: Treenimise ajal kasutatav GPU mälu hulk sõltub mitmest tegurist, sealhulgas minipartii suurusest.
* **Minimeerige minipartii suurus**: Kui teil tekib GPU mäluga probleeme, kaaluge võimaliku lahendusena minipartii suuruse vähendamist koodis.
* **TensorFlow GPU mälu vabastamine**: TensorFlow vanemad versioonid ei pruugi mitme mudeli treenimisel ühes Pythoni tuumas GPU mälu õigesti vabastada. GPU mälukasutuse tõhusaks haldamiseks saate seadistada TensorFlow nii, et see eraldaks GPU mälu ainult vajaduse korral.
* **Koodi lisamine**: Selleks et TensorFlow suurendaks GPU mälu eraldust ainult vajaduse korral, lisage märkmikesse järgmine kood:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Kui soovite tutvuda NLP-ga klassikalise masinõppe vaatenurgast, külastage [seda õppetundide kogumit](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Selles jaotises
Selles jaotises õpime järgmist:

* [Teksti esitamine tensoritena](13-TextRep/README.md)
* [Sõnamanustused](14-Embeddings/README.md)
* [Keelemudeldamine](15-LanguageModeling/README.md)
* [Korduvad närvivõrgud](16-RNN/README.md)
* [Generatiivsed võrgud](17-GenerativeNetworks/README.md)
* [Transformerid](18-Transformers/README.md)
* [Nimeolemite tuvastamine](19-NER/README.md)
* [Eeltreenitud suured keelemudelid](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->