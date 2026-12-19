# Natūraliosios kalbos apdorojimas

![NLP užduočių santrauka piešinėlyje](../../../../translated_images/lt/ai-nlp.b22dcb8ca4707cea.webp)

Šiame skyriuje daugiausia dėmesio skirsime neuroninių tinklų naudojimui užduotims, susijusioms su **natūraliosios kalbos apdorojimu (NKA)**. Kompiuteriai gali spręsti daugybę NLP uždavinių:

* **Teksto klasifikavimas** yra įprastas teksto sekų klasifikavimo uždavinys. Pavyzdžiui, el. laiškus galima suskirstyti į šlamštą ir ne šlamštą, o straipsnius – į sporto, verslo, politikos ir kitas kategorijas. Kuriant pokalbių robotus taip pat dažnai reikia suprasti, ką naudotojas norėjo pasakyti – šiuo atveju sprendžiame **ketinimo klasifikavimo**. uždavinį, kuriame dažnai tenka apdoroti daug kategorijų.
* **Sentimentų analizė** nustato teksto sentimentą. Tai gali būti klasifikavimo uždavinys, (pavyzdžiui, teigiamas arba neigiamas) arba regresijos uždavinys, (kai prognozuojamas tolydusis įvertis). Atliekant **aspektų sentimentų analizę** (ABSA), sentimentas priskiriamas skirtingiems aspektams, pavyzdžiui: *Šiame restorane man patiko virtuvė, bet atmosfera buvo siaubinga*.
* **Vardinių esybių atpažinimas** (NER) reiškia tam tikrų esybių išskyrimą iš teksto. Pavyzdžiui, frazėje *Rytoj turiu skristi į Paryžių* žodis *rytoj* žymi DATĄ, o *Paryžius* yra VIETOVĖ.  
* **Raktinių žodžių išskyrimas** panašus į NER, tačiau reikia automatiškai išskirti sakinio prasmei svarbius žodžius, iš anksto neapmokius konkrečių esybių tipų.
* **Tekstų grupavimas** gali būti naudingas, kai norime sugrupuoti panašius sakinius, pavyzdžiui, panašias užklausas techninės pagalbos pokalbiuose.
* **Klausimų atsakymas** reiškia modelio gebėjimą atsakyti į konkretų klausimą. Modeliui pateikiama teksto ištrauka ir klausimas, o jis turi nurodyti teksto vietą, kurioje yra atsakymas į klausimą (arba kartais sugeneruoti atsakymo tekstą).
* **Teksto generavimas** yra modelio gebėjimas generuoti naują tekstą. Tai galima laikyti klasifikavimo uždaviniu, kai prognozuojama kita raidė/arba žodis pagal tam tikrą *teksto užuominą*. Pažangūs teksto generavimo modeliai, vadinami didžiaisiais kalbos modeliais (vienas iš pavyzdžių yra GPT šeima, žr. [20 pamoką](./20-LangModels/README.md)), gali spręsti ir kitas NLP užduotis, pavyzdžiui, klasifikavimo užduotis, taikydami metodą, vadinamą [užklausų programavimu](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) arba [užklausų inžinerija](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Teksto santraukų kūrimas** – tai metodas, kai norime, kad kompiuteris „perskaitytų“ ilgą tekstą ir apibendrintų jį keliais sakiniais.
* **Mašininis vertimas** gali būti laikomas teksto supratimo viena kalba ir teksto generavimo kita kalba deriniu.

Iš pradžių dauguma NLP užduočių buvo sprendžiamos tradiciniais metodais, pavyzdžiui, gramatikomis. Pavyzdžiui, verčiant mašininiu būdu analizatoriai paversdavo pradinį sakinį sintaksės medžiu, tada išgaudavo aukštesnio lygio semantines struktūras, perteikiančias sakinio reikšmę, o pagal šią reikšmę ir tikslinės kalbos gramatiką sugeneruodavo rezultatą. Šiais laikais daugelį NLP užduočių veiksmingiau sprendžia neuroniniai tinklai.

> Daugelis klasikinių NLP metodų įgyvendinti [Natūraliosios kalbos apdorojimo įrankių rinkinyje (NLTK)](https://www.nltk.org) – Python bibliotekoje. Internete taip pat galima rasti puikią [NLTK knygą](https://www.nltk.org/book/) , kurioje aprašoma, kaip naudojant NLTK spręsti įvairias NLP užduotis.

Šiame kurse daugiausia dėmesio skirsime neuroninių tinklų naudojimui NLP užduotims spręsti, o prireikus naudosime NLTK.

Jau išmokome naudoti neuroninius tinklus lenteliniams duomenims ir vaizdams apdoroti. Pagrindinis šių duomenų tipų ir teksto skirtumas tas, kad tekstas yra kintamo ilgio seka, o vaizdų įvesties dydis žinomas iš anksto. Konvoliuciniai tinklai gali iš duomenų išskirti šablonus, tačiau teksto šablonai yra sudėtingesni. Pavyzdžiui, neiginys gali būti nuo subjekto nutolęs bet kokiu žodžių skaičiumi (pvz., *Man nepatinka apelsinai*, palyginti su *Man nepatinka tie dideli, spalvingi, skanūs apelsinai*), tačiau tai vis tiek turėtų būti suprantama kaip vienas šablonas. Todėl kalbai apdoroti turime pasitelkti naujus neuroninių tinklų tipus, pavyzdžiui, *rekurentinius tinklus* ir *transformerius*.

## Bibliotekų diegimas

„PyTorch“ reikalavimai (`requirements-pytorch.txt`) ir „TensorFlow“ reikalavimai (`requirements-tf.txt`) buvo atnaujinti, kad tiktų dabartiniams užrašams. Visų pirma:

* „PyTorch“ užrašuose nebenaudojamas `torchtext`, kurio [kūrimas sustabdytas](https://docs.pytorch.org/text/stable/). Duomenys įkeliami, o žodynai sudaromi naudojant nedidelį pagalbinį įrankį kiekvienos pamokos aplanke; „GloVe“ vektoriai įterpinių užrašuose gaunami iš `nlpdata.py` pagalbinio įrankio kiekvienos pamokos aplanke, o „GloVe“ vektoriai įterpinių užrašuose gaunami iš `gensim.downloader`.
* „TensorFlow“ užrašuose naudojamas „Keras 3“ su versijomis, nurodytomis faile [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) („TensorFlow 2.21“, „Keras 3.15“, „Gensim 4“). Faile „Hugging Face Transformers“ nenurodoma: [„Transformers v5“ pašalina „TensorFlow“ posistemę](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), todėl „TensorFlow“ transformerių užrašuose sukuriamas nuosavas transformerių blokas ir neatliekamas „Hugging Face BERT“ modelių papildomas mokymas; tam naudokite „PyTorch“ užrašus.
* `tensorflow_text` neturi „Windows“ skirtų dvejetainių paketų, todėl diegiama tik „Linux“ ir „macOS“ sistemose. Nė vienam „TensorFlow“ užrašui jo nereikia.
* `tensorflow-datasets` importuoja `importlib_resources` tačiau nurodo jį tik „Python“ versijoms, senesnėms nei 3.9, todėl jis įtrauktas ir į šį failą, ir į kurso reikalavimų sąrašą. Be to, nurodyta naudoti „PyArrow 25.0.0“, kad būtų išlaikytas suderinamumas su kurso „NumPy 1.26“ aplinka. Pagrindiniame reikalavimų faile dabar naudojama ta pati „TensorFlow 2.21“ versijų šeima; senesnėse „TensorFlow 2.17“ aplinkose gali kilti „protobuf“ konfliktas (žr. [troubleshoot.md](../../troubleshoot.md)).
* „TensorFlow“ vardinių esybių atpažinimo užrašams reikia `ner_dataset.csv` failo iš [„Kaggle“](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), kurį turite atsisiųsti į užrašų aplanką.

Naudokite izoliuotą aplinką ir patikrinkite pasirinkto užrašo priklausomybes. Abiem karkasams reikalingi atskiri reikalavimų sąrašai.

**VISIŠKAI IŠBANDYTA:** Dabartiniai „TensorFlow“ reikalavimai kartu su kurso ir „Binder“ reikalavimais buvo įdiegti „Linux Docker“ aplinkoje su „Python 3.11.18“ ir „3.12.16“, „NumPy 1.26.4“ bei „SciPy 1.13.1“. Iš saugyklos šakninio aplanko `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` sėkmingai atlikti visi aštuoni neprisijungus vykdomi patikrinimai, įskaitant duomenų rinkinio paruošimą, tokenizavimą, mokymą ir modelio išsaugojimą.

**IŠBANDYTA PAGRINDINĖS FUNKCIJOS:** Ankstesnės šių reikalavimų versijos buvo įdiegtos „Python 3.13“ aplinkoje; ten šeši „TensorFlow Datasets“ ir septyni „PyTorch“ užrašai buvo vykdomi iki pirmųjų šešių kodo langelių pabaigos.

**NEIŠBANDYTA:** Atnaujintoje aplinkoje NLP užrašai nebuvo pakartotinai išbandyti iki galo. Kai kurie jų atsisiunčia duomenų rinkinius arba iš anksto paruoštus modelius (įterpinių užrašai atsisiunčia apie 1,7 GB duomenų), todėl gali reikėti daug vietos diske ir prieigos prie tinklo.

> Išbandyti NLP su „TensorFlow“ galite svetainėje [„Microsoft Learn“](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Pastabos apie „PyTorch“ pagalbinį kodą

„PyTorch“ pagalbinės priemonės duomenų rinkinio žodyne indeksą 0 skiria užpildo simboliui, o indeksą 1 – nežinomiems žodžiams. Naudodami išorinį žodyną be `<unk>`, nurodykite `unk` indeksą ir `encode` įsitikinkite, kad modelyje yra atitinkama įterpinių eilutė. Ataskaitose pateikiamas epohos nuostolis yra pagal imties dydį svertinis skaliarinių paketų nuostolių vidurkis; sumavimo būdu apskaičiuoti nuostoliai dalijami iš pavyzdžių skaičiaus.

## Įspėjimas dėl GPU

Šiame skyriuje kai kuriuose pavyzdžiuose mokysime gana didelius modelius.
* **Naudokite kompiuterį su GPU**: Dirbant su dideliais modeliais rekomenduojama naudoti kompiuterį su GPU, kad sutrumpėtų laukimo laikas.
* **GPU atminties apribojimai**: Naudojant GPU gali pritrūkti jo atminties, ypač mokant didelius modelius.
* **GPU atminties naudojimas**: Mokymo metu naudojamos GPU atminties kiekis priklauso nuo įvairių veiksnių, įskaitant mini paketo dydį.
* **Sumažinkite mini paketo dydį**: Jei kyla GPU atminties problemų, vienas iš galimų sprendimų – sumažinti mini paketo dydį kode.
* **„TensorFlow“ GPU atminties atlaisvinimas**: Senesnės „TensorFlow“ versijos, mokant kelis modelius viename „Python“ branduolyje, gali tinkamai neatlaisvinti GPU atminties. Norėdami veiksmingai valdyti GPU atminties naudojimą, galite nustatyti, kad „TensorFlow“ skirtų GPU atmintį tik tada, kai jos reikia.
* **Kodo įtraukimas**: Jei norite nustatyti, kad „TensorFlow“ didintų GPU atminties paskyrimą tik prireikus, įtraukite į užrašus šį kodą:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Jei norite susipažinti su NLP klasikiniu mašininio mokymosi požiūriu, apsilankykite [šiame pamokų rinkinyje](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Šiame skyriuje
Šiame skyriuje sužinosime apie:

* [Teksto vaizdavimą tenzoriais](13-TextRep/README.md)
* [Žodžių įterpinius](14-Embeddings/README.md)
* [Kalbos modeliavimą](15-LanguageModeling/README.md)
* [Rekurentinius neuroninius tinklus](16-RNN/README.md)
* [Generatyvinius tinklus](17-GenerativeNetworks/README.md)
* [Transformerius](18-Transformers/README.md)
* [Vardinių esybių atpažinimą](19-NER/README.md)
* [Iš anksto paruoštus didžiuosius kalbos modelius](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->