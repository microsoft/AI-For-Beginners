# Obdelava naravnega jezika

![Povzetek nalog obdelave naravnega jezika v ilustraciji](../../../../translated_images/sl/ai-nlp.b22dcb8ca4707cea.webp)

V tem razdelku se bomo osredotočili na uporabo nevronskih mrež za reševanje nalog s področja **obdelave naravnega jezika (ONJ)**. Računalniki lahko rešujejo številne probleme s področja ONJ:

* **Klasifikacija besedila** je tipičen klasifikacijski problem, povezan z besedilnimi nizi. Primeri vključujejo razvrščanje e-poštnih sporočil med neželeno in običajno pošto ali razvrščanje člankov na športne, poslovne, politične itd. Ko razvijamo klepetalne robote, moramo pogosto tudi razumeti, kaj je uporabnik želel povedati – v tem primeru imamo opravka s **klasifikacijo namere**. Pri klasifikaciji namere moramo pogosto obravnavati veliko kategorij.
* **Analiza sentimenta** ugotavlja sentiment besedila. Lahko gre za klasifikacijsko nalogo (na primer pozitivno ali negativno) ali regresijsko nalogo (napovedovanje zvezne ocene). Pri **analizi sentimenta na podlagi vidikov** (ABSA)sentiment pripišemo različnim vidikom, na primer: *V tej restavraciji mi je bila kuhinja všeč, vzdušje pa je bilo grozno*.
* **Prepoznavanje poimenovanih entitet** (NER) je naloga izluščanja določenih entitet iz besedila. Ugotoviti bi na primer morali, da v besedni zvezi *Jutri moram odpotovati v Pariz* beseda *jutri* označuje DATUM, beseda *Pariz* pa označuje LOKACIJO.  
* **Izluščanje ključnih besed** je podobno prepoznavanju poimenovanih entitet, vendar moramo samodejno izluščiti besede, pomembne za pomen stavka, ne da bi se prej učili za določene vrste entitet.
* **Razvrščanje besedil v skupine** je lahko uporabno, kadar želimo združiti podobne stavke, na primer podobne zahteve v pogovorih s tehnično podporo.
* **Odgovarjanje na vprašanja** pomeni, da je model zmožen odgovoriti na določeno vprašanje. Model kot vhod prejme odlomek besedila in vprašanje, nato pa mora navesti mesto v besedilu, kjer je odgovor na vprašanje (ali pa včasih ustvariti besedilo odgovora).
* **Ustvarjanje besedila** je zmožnost modela, da ustvari novo besedilo. Lahko ga obravnavamo kot klasifikacijsko nalogo, ki napoveduje naslednjo črko/ali besedo na podlagi nekega *besedilnega poziva*. Napredni modeli za ustvarjanje besedila, znani kot veliki jezikovni modeli (ena od družin je GPT; glejte [lekcijo 20](./20-LangModels/README.md)), lahko z uporabo tehnike, imenovane [programiranje s pozivi](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) ali [inženiring pozivov](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Povzemanje besedila** je tehnika, pri kateri želimo, da računalnik »prebere« dolgo besedilo in ga povzame v nekaj stavkih.
* **Strojno prevajanje** lahko obravnavamo kot kombinacijo razumevanja besedila v enem jeziku in ustvarjanja besedila v drugem jeziku.

Sprva so večino nalog obdelave naravnega jezika reševali s tradicionalnimi metodami, kot so slovnice. Pri strojnem prevajanju so na primer razčlenjevalniki izvirni stavek pretvorili v skladenjsko drevo, nato pa izluščili semantične strukture višje ravni, ki so predstavljale pomen stavka. Na podlagi tega pomena in slovnice ciljnega jezika so nato ustvarili prevod. Danes je veliko nalog obdelave naravnega jezika mogoče učinkoviteje reševati z nevronskimi mrežami.

> Številne klasične metode obdelave naravnega jezika so implementirane v knjižnici [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) za Python. Na spletu je na voljo odlična knjiga [Knjiga NLTK](https://www.nltk.org/book/) , ki prikazuje, kako lahko z NLTK rešujemo različne naloge obdelave naravnega jezika.

V našem tečaju se bomo večinoma osredotočili na uporabo nevronskih mrež za obdelavo naravnega jezika, po potrebi pa bomo uporabljali NLTK.

Že spoznali smo uporabo nevronskih mrež za obdelavo tabelaričnih podatkov in slik. Glavna razlika med temi vrstami podatkov in besedilom je, da je besedilo zaporedje spremenljive dolžine, medtem ko je velikost vhodnih podatkov pri slikah znana vnaprej. Konvolucijske mreže lahko iz vhodnih podatkov izluščijo vzorce, vendar so vzorci v besedilu bolj zapleteni. Na primer, negacija je lahko od osebka oddaljena poljubno število besed (npr. *Ne maram pomaranč*, v primerjavi z *Ne maram tistih velikih, pisanih, okusnih pomaranč*), vendar moramo vseeno oboje razumeti kot en vzorec. Za obdelavo jezika moramo zato uvesti nove vrste nevronskih mrež, kot so *rekurentne mreže* in *transformatorji*.

## Namestitev knjižnic

Zahteve za PyTorch (`requirements-pytorch.txt`) in zahteve za TensorFlow (`requirements-tf.txt`) so bile posodobljene za trenutne zvezke. Zlasti velja:

* Zvezki za PyTorch ne uporabljajo več `torchtext`, katerega [razvoj je bil ustavljen](https://docs.pytorch.org/text/stable/). Podatke nalagajo in besednjake sestavljajo z majhnim `nlpdata.py` pomožnim modulom v mapi posamezne lekcije, vektorji GloVe v zvezku o vdelavah pa izvirajo iz `gensim.downloader`.
* Zvezki za TensorFlow uporabljajo Keras 3 z različicami, določenimi v datoteki [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Datoteka ne navaja knjižnice Hugging Face Transformers: [Transformers v5 odstranjuje podporo za TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), zato zvezek za transformatorje v TensorFlow izdela lasten blok transformatorja in ne prilagaja modelov BERT iz Hugging Face; za to uporabite zvezek za PyTorch.
* `tensorflow_text` nima paketov wheel za Windows, zato se namesti samo v sistemih Linux in macOS. Noben zvezek za TensorFlow je ne potrebuje.
* `tensorflow-datasets` uvozi `importlib_resources` vendar jo navaja samo za Python, starejši od različice 3.9, zato sta navedeni tako v tej datoteki kot med zahtevami tečaja. Določata tudi PyArrow 25.0.0, da ohranita združljivost z okoljem tečaja, ki uporablja NumPy 1.26. Osnovna datoteka z zahtevami zdaj uporablja isto družino TensorFlow 2.21; v starejših okoljih TensorFlow 2.17 lahko pride do konflikta s protobufom (glejte [troubleshoot.md](../../troubleshoot.md)).
* Zvezek za prepoznavanje poimenovanih entitet v TensorFlow potrebuje datoteko `ner_dataset.csv` iz [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), ki jo morate prenesti v mapo zvezka.

Uporabite izolirano okolje in preverite odvisnosti za zvezek, ki ga izberete. Ogrodji imata ločene zahteve.

**V CELOTI PREIZKUŠENO:** Trenutne zahteve za TensorFlow so bile v sistemu Linux Docker nameščene skupaj z zahtevami tečaja in Binderja, in sicer v Pythonu 3.11.18 in 3.12.16, z NumPy 1.26.4 in SciPy 1.13.1. Iz korenske mape repozitorija je ukaz `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` uspešno opravil vseh osem preverjanj brez povezave, vključno s pripravo nabora podatkov, tokenizacijo, učenjem in shranjevanjem modela.

**OSNOVNI PREIZKUS OPRAVLJEN:** Prejšnje različice teh zahtev so bile nameščene v Pythonu 3.13; tam je šest zvezkov TensorFlow Datasets in sedem zvezkov PyTorch uspešno izvedlo prvih šest kodnih celic.

**NI PREIZKUŠENO:** Zvezki za obdelavo naravnega jezika niso bili znova v celoti preizkušeni v posodobljenem naboru. Nekateri prenesejo nabore podatkov ali vnaprej naučene modele (zvezek o vdelavah prenese približno 1,7 GB), zato bo morda potrebnega precej prostora na disku in dostopa do omrežja.

> Obdelavo naravnega jezika s TensorFlow lahko preizkusite na strani [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Opombe o pomožni kodi za PyTorch

Pomožne funkcije za PyTorch v besednjaku nabora podatkov rezervirajo indeks 0 za dopolnjevanje in indeks 1 za neznane besede. Če uporabljate zunanji besednjak brez `<unk>`, navedite `unk` indeks za `encode` in poskrbite, da ima model ustrezno vrstico za vdelavo. Prikazana izguba epohe je povprečje skalarnih izgub paketov, uteženo s številom vzorcev; izgube, seštete po vseh primerih, se delijo s številom primerov.

## Opozorilo glede grafičnega procesorja

V tem razdelku bomo v nekaterih primerih učili precej velike modele.
* **Uporabite računalnik z grafičnim procesorjem**: Priporočamo, da zvezke izvajate v računalniku z grafičnim procesorjem, saj boste tako skrajšali čakanje pri delu z velikimi modeli.
* **Omejitve pomnilnika grafičnega procesorja**: Pri izvajanju na grafičnem procesorju lahko zmanjka njegovega pomnilnika, zlasti pri učenju velikih modelov.
* **Poraba pomnilnika grafičnega procesorja**: Poraba pomnilnika grafičnega procesorja med učenjem je odvisna od različnih dejavnikov, vključno z velikostjo mini paketa.
* **Zmanjšajte velikost mini paketa**: Če naletite na težave s pomnilnikom grafičnega procesorja, lahko poskusite zmanjšati velikost mini paketa v kodi.
* **Sprostitev pomnilnika grafičnega procesorja v TensorFlow**: Starejše različice TensorFlow morda ne sprostijo pravilno pomnilnika grafičnega procesorja, kadar v enem jedru Pythona učite več modelov. Za učinkovito upravljanje porabe pomnilnika lahko TensorFlow nastavite tako, da pomnilnik grafičnega procesorja dodeljuje samo po potrebi.
* **Vključitev kode**: Če želite, da TensorFlow povečuje dodelitev pomnilnika grafičnega procesorja samo po potrebi, v zvezke vključite naslednjo kodo:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Če vas zanima učenje obdelave naravnega jezika s klasičnega vidika strojnega učenja, obiščite [ta sklop lekcij](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## V tem razdelku
V tem razdelku bomo spoznali:

* [Predstavljanje besedila kot tenzorjev](13-TextRep/README.md)
* [Vdelave besed](14-Embeddings/README.md)
* [Jezikovno modeliranje](15-LanguageModeling/README.md)
* [Rekurentne nevronske mreže](16-RNN/README.md)
* [Generativne mreže](17-GenerativeNetworks/README.md)
* [Transformatorje](18-Transformers/README.md)
* [Prepoznavanje poimenovanih entitet](19-NER/README.md)
* [Vnaprej naučene velike jezikovne modele](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->