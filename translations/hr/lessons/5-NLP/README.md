# Obrada prirodnog jezika

![Sažetak zadataka obrade prirodnog jezika u crtežu](../../../../translated_images/hr/ai-nlp.b22dcb8ca4707cea.webp)

U ovom ćemo se odjeljku usredotočiti na upotrebu neuronskih mreža za zadatke povezane s **obradom prirodnog jezika (NLP)**. Postoje brojni problemi obrade prirodnog jezika koje želimo da računala mogu riješiti:

* **Klasifikacija teksta** tipičan je klasifikacijski problem koji se odnosi na tekstne nizove. Primjeri uključuju razvrstavanje poruka e-pošte na neželjenu poštu i onu koja to nije ili kategoriziranje članaka kao sportskih, poslovnih, političkih itd. Osim toga, pri izradi chatbotova često moramo razumjeti što je korisnik htio reći — u tom slučaju bavimo se **klasifikacijom namjere**. U klasifikaciji namjere često se moramo baviti brojnim kategorijama.
* **Analiza sentimenta** prepoznaje sentiment teksta. Može biti klasifikacijski zadatak (primjerice, pozitivan ili negativan) ili regresijski zadatak (predviđanje kontinuiranog rezultata). U **analizi sentimenta utemeljenoj na aspektima** (ABSA), sentiment pripisujemo različitim aspektima, primjerice: *U ovom mi se restoranu svidjela kuhinja, ali atmosfera je bila užasna*.
* **Prepoznavanje imenovanih entiteta** (NER) odnosi se na problem izdvajanja određenih entiteta iz teksta. Na primjer, možda ćemo trebati razumjeti da se u izrazu *Sutra moram letjeti u Pariz* riječ *sutra* odnosi na DATUM, a *Pariz* je LOKACIJA.  
* **Izdvajanje ključnih riječi** slično je prepoznavanju imenovanih entiteta, ali moramo automatski izdvojiti riječi važne za značenje rečenice, bez prethodnog treniranja za određene vrste entiteta.
* **Grupiranje teksta** može biti korisno kada želimo grupirati slične rečenice, primjerice slične zahtjeve u razgovorima s tehničkom podrškom.
* **Odgovaranje na pitanja** odnosi se na sposobnost modela da odgovori na određeno pitanje. Model kao ulazne podatke prima odlomak teksta i pitanje te mora navesti mjesto u tekstu na kojem se nalazi odgovor na pitanje (ili ponekad generirati tekst odgovora).
* **Generiranje teksta** sposobnost je modela da generira novi tekst. Može se smatrati klasifikacijskim zadatkom koji predviđa sljedeće slovo/riječ na temelju nekog *tekstnog upita*. Napredni modeli za generiranje teksta, poznati kao veliki jezični modeli (obitelj GPT jedan je primjer; pogledajte [lekciju 20](./20-LangModels/README.md)), mogu rješavati i druge zadatke obrade prirodnog jezika, kao što je klasifikacija, tehnikom koja se naziva [programiranje upita](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) ili [inženjerstvo upita](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Sažimanje teksta** tehnika je kojom računalo „čita” dugačak tekst i sažima ga u nekoliko rečenica.
* **Strojno prevođenje** može se smatrati kombinacijom razumijevanja teksta na jednom jeziku i generiranja teksta na drugom jeziku.

U početku se većina zadataka obrade prirodnog jezika rješavala tradicionalnim metodama poput gramatika. Primjerice, u strojnom prevođenju analizatori su se upotrebljavali za pretvaranje izvorne rečenice u sintaksno stablo, zatim su se izdvajale strukture više semantičke razine koje su predstavljale značenje rečenice, a na temelju tog značenja i gramatike ciljnog jezika generirao se rezultat. Danas se mnogi zadaci obrade prirodnog jezika učinkovitije rješavaju neuronskim mrežama.

> Mnoge klasične metode obrade prirodnog jezika implementirane su u biblioteci [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) za Python. Na internetu je dostupan izvrstan [priručnik za NLTK](https://www.nltk.org/book/) koji objašnjava kako se različiti zadaci obrade prirodnog jezika mogu riješiti pomoću NLTK-a.

U ovom ćemo se tečaju uglavnom usredotočiti na upotrebu neuronskih mreža za obradu prirodnog jezika, a NLTK ćemo upotrebljavati prema potrebi.

Već smo naučili kako upotrebljavati neuronske mreže za rad s tabličnim podacima i slikama. Glavna je razlika između tih vrsta podataka i teksta u tome što je tekst niz promjenjive duljine, dok je veličina ulaza kod slika unaprijed poznata. Konvolucijske mreže mogu izdvajati obrasce iz ulaznih podataka, ali obrasci u tekstu složeniji su. Primjerice, negacija može biti odvojena od subjekta proizvoljnim brojem riječi (npr. *Ne volim naranče*, naspram *Ne volim one velike, šarene, ukusne naranče*), a to bi se i dalje trebalo tumačiti kao jedan obrazac. Stoga za obradu jezika trebamo uvesti nove vrste neuronskih mreža, kao što su *rekurentne mreže* i *transformatori*.

## Instalacija biblioteka

Zahtjevi za PyTorch (`requirements-pytorch.txt`) i zahtjevi za TensorFlow (`requirements-tf.txt`) ažurirani su za trenutačne bilježnice. Konkretno:

* Bilježnice za PyTorch više ne upotrebljavaju `torchtext`, čiji je [razvoj zaustavljen](https://docs.pytorch.org/text/stable/). Podatke učitavaju i rječnike izrađuju pomoću male `nlpdata.py` pomoćne skripte u mapi svake lekcije, a GloVe vektori u bilježnici za ugradnje dolaze iz `gensim.downloader`.
* Bilježnice za TensorFlow upotrebljavaju Keras 3 s verzijama navedenima u datoteci [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Datoteka ne navodi Hugging Face Transformers: [Transformers v5 uklanja pozadinski sustav TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), pa bilježnica za transformatore u TensorFlowu izrađuje vlastiti blok transformatora i ne prilagođava Hugging Faceove BERT modele; za to upotrijebite bilježnicu za PyTorch.
* `tensorflow_text` nema Windows wheel pakete, pa se instalira samo na Linuxu i macOS-u. Nijedna bilježnica za TensorFlow ne treba ga.
* `tensorflow-datasets` uvozi `importlib_resources` ga, ali ga navodi samo za verzije Pythona starije od 3.9, pa ga navode i ova datoteka i zahtjevi tečaja. Osim toga, u njima je navedena verzija PyArrow 25.0.0 radi kompatibilnosti s okruženjem tečaja koje upotrebljava NumPy 1.26. Korijenska datoteka zahtjeva sada upotrebljava istu obitelj TensorFlow 2.21; u starijim okruženjima TensorFlowa 2.17 može doći do sukoba s protobufom (pogledajte [troubleshoot.md](../../troubleshoot.md)).
* Bilježnica za prepoznavanje imenovanih entiteta u TensorFlowu zahtijeva datoteku `ner_dataset.csv` iz [Kaggla](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), koju morate preuzeti u mapu bilježnice.

Upotrijebite izolirano okruženje i provjerite ovisnosti za bilježnicu koju odaberete. Ta dva okvira imaju zasebne zahtjeve.

**EXECUTED-FULL:** Trenutačni zahtjevi za TensorFlow instalirani su zajedno sa zahtjevima tečaja i Bindera u Dockeru za Linux, uz Python 3.11.18 i 3.12.16, NumPy 1.26.4 i SciPy 1.13.1. Iz korijenske mape repozitorija, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` prošlo je svih osam izvanmrežnih provjera, uključujući pripremu skupa podataka, tokenizaciju, treniranje i spremanje modela.

**EXECUTED-SMOKE:** Ranije verzije ovih zahtjeva instalirane su u Pythonu 3.13, gdje je šest bilježnica za TensorFlow Datasets i sedam bilježnica za PyTorch prošlo prvih šest ćelija koda.

**NOT RUN:** Bilježnice za obradu prirodnog jezika nisu ponovno pokrenute do kraja na ažuriranom skupu. Neke preuzimaju skupove podataka ili unaprijed trenirane modele (bilježnica za ugradnje preuzima oko 1,7 GB), što može zahtijevati mnogo prostora na disku i pristup mreži.

> Možete isprobati obradu prirodnog jezika pomoću TensorFlowa na stranici [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Napomene o pomoćnom kodu za PyTorch

Pomoćni alati za PyTorch u rječniku skupa podataka rezerviraju indeks 0 za nadopunu i indeks 1 za nepoznate riječi. Pri upotrebi vanjskog rječnika bez `<unk>`, navedite `unk` indeks za `encode` i provjerite ima li model odgovarajući redak za ugradnju. Prijavljeni gubitak po epohi ponderirani je prosjek skalarnih gubitaka po paketima prema broju uzoraka; gubici zbrojeni po paketima dijele se brojem primjera.

## Upozorenje o GPU-u

U ovom ćemo odjeljku u nekim primjerima trenirati prilično velike modele.
* **Upotrijebite računalo s GPU-om**: Preporučuje se pokretanje bilježnica na računalu s GPU-om kako biste skratili čekanje pri radu s velikim modelima.
* **Ograničenja GPU memorije**: Pokretanje na GPU-u može dovesti do nedostatka GPU memorije, osobito pri treniranju velikih modela.
* **Potrošnja GPU memorije**: Količina GPU memorije koja se troši tijekom treniranja ovisi o različitim čimbenicima, uključujući veličinu mini-paketa.
* **Smanjite veličinu mini-paketa**: Ako naiđete na probleme s GPU memorijom, pokušajte smanjiti veličinu mini-paketa u kodu.
* **Oslobađanje GPU memorije u TensorFlowu**: Starije verzije TensorFlowa možda neće ispravno oslobađati GPU memoriju pri treniranju više modela unutar jedne Python jezgre. Da biste učinkovito upravljali upotrebom GPU memorije, TensorFlow možete konfigurirati tako da dodjeljuje GPU memoriju samo prema potrebi.
* **Uključivanje koda**: Da biste postavili TensorFlow tako da povećava dodijeljenu GPU memoriju samo kada je to potrebno, uključite sljedeći kod u svoje bilježnice:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Ako želite učiti o obradi prirodnog jezika iz perspektive klasičnog strojnog učenja, posjetite [ovaj niz lekcija](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## U ovom odjeljku
U ovom ćemo odjeljku naučiti o:

* [Prikazu teksta kao tenzora](13-TextRep/README.md)
* [Ugradnjama riječi](14-Embeddings/README.md)
* [Jezičnom modeliranju](15-LanguageModeling/README.md)
* [Rekurentnim neuronskim mrežama](16-RNN/README.md)
* [Generativnim mrežama](17-GenerativeNetworks/README.md)
* [Transformatorima](18-Transformers/README.md)
* [Prepoznavanju imenovanih entiteta](19-NER/README.md)
* [Unaprijed treniranim velikim jezičnim modelima](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->