# Nimettyjen entiteettien tunnistaminen

Tähän asti olemme keskittyneet lähinnä yhteen NLP-tehtävään – luokitteluun. Neuroverkoilla voidaan kuitenkin ratkaista myös muita NLP-tehtäviä. Yksi niistä on **[nimettyjen entiteettien tunnistaminen](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), jossa tekstistä tunnistetaan tiettyjä entiteettejä, kuten paikkoja, henkilönnimiä, päivämäärävälejä, kemiallisia kaavoja ja niin edelleen.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Esimerkki NER:n käytöstä

Oletetaan, että haluat kehittää luonnollisen kielen chatbotin, joka muistuttaa Amazon Alexan kaltaista ääniavustajaa. Älykkäiden chatbotien toimintatapa on *ymmärtää* mitä käyttäjä haluaa luokittelemalla syötelauseen. Luokittelun tulos on niin sanottu **intentio**, joka määrittää, mitä chatbotin pitäisi tehdä.

<img alt="Bot NER" src="../../../../../translated_images/fi/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Kuva: kirjoittaja

Käyttäjä voi kuitenkin antaa lauseessa myös joitakin parametreja. Esimerkiksi säätä kysyessään hän voi määrittää sijainnin tai päivämäärän. Botin pitäisi pystyä tunnistamaan nämä entiteetit ja täyttämään parametrit niiden mukaisesti ennen toiminnon suorittamista. Juuri tähän NER:ää tarvitaan.

> ✅ Toinen esimerkki on [lääketieteellisten tutkimusjulkaisujen analysointi](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Yksi tärkeimmistä tehtävistä on etsiä tiettyjä lääketieteellisiä termejä, kuten sairauksia ja lääkeaineita. Pieni määrä sairauksia voidaan luultavasti poimia osajonohakua käyttämällä, mutta monimutkaisemmat entiteetit, kuten kemialliset yhdisteet ja lääkkeiden nimet, vaativat kehittyneemmän lähestymistavan.

## NER tokenien luokitteluna

NER-mallit ovat pohjimmiltaan **tokenien luokittelumalleja**, sillä jokaisen syötetokenin kohdalla on päätettävä, kuuluuko se entiteettiin, ja jos kuuluu, mihin entiteettiluokkaan.

Tarkastellaan seuraavaa artikkelin otsikkoa:

**Tricuspid valve regurgitation** ja **lithium carbonate** **toxicity** in a newborn infant.

Otsikossa esiintyvät entiteetit ovat:

* Tricuspid valve regurgitation on sairaus (`DIS`)
* Lithium carbonate on kemiallinen aine (`CHEM`)
* Toxicity on myös sairaus (`DIS`)

Huomaa, että entiteetti voi ulottua useaan tokeniin. Tässä tapauksessa meidän on myös erotettava kaksi peräkkäistä entiteettiä toisistaan. Siksi kutakin entiteettiä varten käytetään tavallisesti kahta luokkaa – toinen ilmaisee entiteetin ensimmäisen tokenin (usein käytetään etuliitettä `B-` alkuosan merkitsemiseen, ja toinen ilmaisee entiteetin jatko-osan **b**eginn), ja toinen ilmaisee entiteetin jatko-osan (`I-`, eli **i**nner-tokenin). Käytämme myös luokkaa `O` merkitsemään kaikkia **o**muita tokeneita. Tällaista tokenien merkitsemistä kutsutaan [BIO-merkinnäksi](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (eli IOB-merkinnäksi). Otsikko näyttää merkittynä tältä:

Token | Tunniste
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### BIO-tunnisteiden lukeminen ja kirjoittaminen

Etuliite `B-` mahdollistaa kahden vierekkäisen, samantyyppisen entiteetin erottamisen, sillä uusi `B-` tunniste aloittaa aina uuden entiteetin. Tarkastellaan yleiskäyttöistä esimerkkiä, jossa esiintyy henkilö- (`PER`)ja organisaatio- (`ORG`) sekä sijainti- (`LOC`) entiteettejä:

Token | Tunniste | Kommentti
------|-----|--------
Angela | B-PER | tästä alkaa uusi henkilöentiteetti
Merkel | I-PER | ...ja jatkuu
visited | O | ei kuulu mihinkään entiteettiin
the | O |
United | B-ORG | tästä alkaa uusi organisaatio
Nations | I-ORG | ...ja jatkuu
in | O |
New | B-LOC | tästä alkaa uusi sijainti
York | I-LOC | ...ja jatkuu
. | O |

Tunnisteista päästään takaisin entiteetteihin yksinkertaisella silmukalla: aloita uusi entiteetti jokaisesta `B-X`-tunnisteesta ja jatka sitä jokaisella saman tyypin `I-X` -tunnisteella. Sulje entiteetti, kun tulee vastaan `O` (tai seuraava entiteetti). Malli voi tuottaa irrallisen `I-X`-tunnisteen: I-tunnisteen, jota ei edellä yhtään kyseisen tyypin entiteettiä. Kuten `seqeval`n oletusarvoisessa arvioinnissa, käsittelemme sitä uuden entiteetin alkuna myös silloin, kun entiteetin tyyppi vaihtuu:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Sen kutsuminen yllä olevalla taulukolla palauttaa `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Kun käytössä on `["met", "Angela", "Merkel", "."]` tunnisteet `O I-PER I-PER O`, dekooderi palauttaa `[("PER", "Angela Merkel")]`. Kultatunnisteisiin verrattuna `O B-PER I-PER O`, `seqeval` saadaan F1-arvoksi 1.0: palautettu entiteetti ja pisteytetty entiteetti vastaavat toisiaan. Jos `I-ORG` seuraa `I-PER`, se aloittaa organisaation eikä jatka henkilöentiteettiä.

Yllä kuvattua järjestelmää kutsutaan joskus nimellä IOB2. Saatat kohdata myös järjestelmän *IOB1* (jossa `B-` käytetään vain saman tyypin vierekkäisten entiteettien erottamiseen) sekä *BIOES-järjestelmän* (jossa käytetään lisäksi tunnisteita `E-` entiteetin **e**lopulle ja `S-` tunnistetta **s**yhden tokenin entiteeteille). Perusajatus on sama; varmista vain, että käytät samaa järjestelmää johdonmukaisesti koulutuksessa ja arvioinnissa.

Koska meidän on muodostettava yksi-yhteen-vastaavuus tokenien ja luokkien välille, voimme kouluttaa kuvan oikeanpuoleisen **monesta moneen -tyyppisen** neuroverkon:

![Kuva yleisistä toistuvien neuroverkkojen rakenteista.](../../../../../translated_images/fi/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Kuva lähteestä [tämä blogikirjoitus](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) tekijältä [Andrej Karpathy](http://karpathy.github.io/). NER-tokenien luokittelumallit vastaavat kuvan oikeanpuoleisinta verkkoarkkitehtuuria.*

## NER-mallien kouluttaminen

Koska NER-malli on pohjimmiltaan tokenien luokittelumalli, voimme käyttää tähän tehtävään jo tuttuja RNN-verkkoja. Tässä tapauksessa toistuvan verkon jokainen lohko palauttaa tunnisteen ID:n. TensorFlow- [muistikirjassa](NER-TF.ipynb) näytetään, miten LSTM koulutetaan tokenien luokitteluun.

### Esikoulutetun muuntajamallin hienosäätö

LSTM-verkot ovat hyvä lähtökohta, mutta käytännössä useimmat nykyiset NER-järjestelmät hienosäätävät esikoulutettua muuntajamallia, kuten [BERTiä](https://wikipedia.org/wiki/BERT_(language_model)) (— katso [aiemmat oppitunnit](../18-Transformers/README.md)). Esikoulutettu malli tuntee jo paljon kieltä, joten suhteellisen pieni merkitty aineisto ja kohtuullinen määrä koulutusta riittävät. Toimi näin:

1. Ota esikoulutettu malli ja lisää pieni luokittelukerros **jokaisen** tokenin tulosvektorin päälle (Hugging Face Transformers - [kirjastossa tämä on](https://huggingface.co/docs/transformers/tasks/token_classification) nimeltään `AutoModelForTokenClassification`). Tulostusluokkia on `2 * (number of entity types) + 1`: yksi `B-` sekä yksi `I-` luokka kullekin entiteettityypille `O`.
2. Muuta aineistosi sanoiksi, joilla on BIO-tunnisteet, ja tokenisoi se esikoulutetun mallin tokenisoijalla (tästä lisää seuraavassa osiossa).
3. Kouluta tavallisella ristientropiahäviöllä, joka lasketaan jokaiselle tokenille, ja käytä pientä oppimisnopeutta (noin `2e-5` - `5e-5`) muutaman epookin ajan.
4. Arvioi malli entiteettitason mittareilla (katso alta) erillisellä testijoukolla ja suorita se omilla lauseillasi.

### Osasanatokenit ja tunnisteiden kohdistaminen

Käytännössä on yksi hankaluus. Muuntajamallit eivät käsittele kokonaisia sanoja, vaan **osasanatokeneita**: harvinainen sana jaetaan useaan osaan, ja lauseeseen lisätään erikoistokeneita, kuten `[CLS]` ja `[SEP]` . Tämän vuoksi tokenien määrä ei enää vastaa sanatasoisten tunnisteiden määrää! Esimerkiksi yleiskäyttöinen BERT-tokenisoija jakaa sanan `Tricuspid` muotoon `Tri`, `##cus` ja `##pid` (etuliite ilmaisee sanan jatko-osan `##` , joten meidän on päätettävä, mitä yksittäiselle tunnisteelle)tehdään `B-DIS` joka kuuluu kyseiseen sanaan.

Tokenisoija auttaa tässä: se voi kertoa, mistä alkuperäisestä sanasta kukin token on peräisin (`word_ids()` Hugging Face tokenizers -kirjastossa). Yleisin tapa on seuraava:

* anna sanan tunniste **ensimmäiselle** osasanatokenille;
* anna erikoisarvo `-100` kaikille muille tokeneille (eli erikoistokeneille ja jatko-osille). Tämä on arvo, jonka PyTorchin ristientropiahäviö ohittaa oletusarvoisesti, joten nämä kohdat eivät vaikuta koulutushäviöön ja ne ohitetaan arvioinnissa.

Token | Sana | Koulutuksessa käytettävä tunniste
------|------|------------------------
[CLS] | *(erikois)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(erikois)* | -100

Toinen vaihtoehto on merkitä kaikki sanan osat ja muuttaa tunniste `B-DIS` muotoon `I-DIS` jatko-osien kohdalla. Kumman tahansa vaihtoehdon valitset, ennustamisvaiheessa luet ensimmäisen osasanan tunnisteen koko sanan tunnisteena. Esimerkki- [muistikirjassa](NER-PyTorch.ipynb) näytetään, miten tämä kohdistus toteutetaan käytännössä.

## NER-mallien arviointi

Mistä tiedämme, onko NER-malli hyvä? Ensimmäisenä ajatuksena on mitata **tokenien tarkkuutta**: eli niiden tokenien prosenttiosuutta, joille ennustettiin oikea tunniste. Valitettavasti tämä luku on hyvin harhaanjohtava, sillä useimmissa teksteissä valtaosa tokeneista on `O` (suositussa CoNLL-2003-aineistossa osuus on yli 80 %). ”Malli”, joka ennustaa aina `O` saisi korkean tarkkuuden löytämättä yhtään entiteettiä!

Meitä kiinnostaa oikeastaan se, löysimmekö kokonaiset **entiteetit**. . **Entiteettitason** arvioinnissa ennustettu entiteetti lasketaan oikeaksi vain, jos sekä sen rajat *että* tyyppi vastaavat täsmälleen todellista (kulta-annotaation) entiteettiä. Tämän jälkeen voimme laskea:

* **Tosi positiiviset (TP)**: ennustetut entiteetit, jotka vastaavat täsmälleen kulta-entiteettiä;
* **Väärät positiiviset (FP)**: ennustetut entiteetit, jotka eivät vastaa yhtäkään kulta-entiteettiä;
* **Väärät negatiiviset (FN)**: kulta-entiteetit, joita malli ei löytänyt.

Näiden avulla laskemme **tarkkuuden** = TP / (TP + FP) (eli kuinka moni löydetyistä entiteeteistä on oikein), **saannin** = TP / (TP + FN) (eli kuinka moni todellisista entiteeteistä löydettiin)sekä **F1-arvon**, , joka on niiden harmoninen keskiarvo: 2 × * tarkkuus * saanti / (tarkkuus + saanti).

Katsotaan, miten tämä toimii lyhyessä lauseessa:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Kultatunniste | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Ennuste | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Malli saa 7 tokenista 9:stä oikein (tokenien tarkkuus 78 %). Kulta-entiteetit ovat `Barack Obama` (PER), `Honolulu` (LOC) ja `Hawaii` (LOC). Malli löysi entiteetit `Obama` (PER), `Honolulu` ja `Hawaii`. Vain kaksi viimeistä osumaa ovat täsmällisiä, joten TP = 2, FP = 1 (`Obama`, väärät rajat), FN = 1 (`Barack Obama`), ja tarkkuus = saanti = F1 = 2/3 ≈ 0,67. Rajan pieni virhe lasketaan kokonaan epäonnistuneeksi osumaksi. Siksi entiteettitason tulokset ovat yleensä tokenien tarkkuutta heikompia – ja paljon luotettavampia.

Sinun ei tarvitse toteuttaa tätä itse: [`seqeval`](https://github.com/chakki-works/seqeval) kirjasto laskee entiteettitason tarkkuuden, saannin ja F1-arvon BIO-tunnisteiden listoista sekä entiteettityypeittäin että kokonaisuutena:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Jos entiteettityyppejä on useita, tyyppikohtaiset tulokset voi keskiarvoistaa eri tavoin (*mikro-* keskiarvossa kaikki entiteetit lasketaan yhteen; *makro-* keskiarvossa jokaisella tyypillä on sama painoarvo). Kumpaa tarkastelisit, jos jokin harvinainen entiteettityyppi olisi sovelluksessasi erityisen tärkeä?

## ✍️ Esimerkkimuistikirjat: NER

Jatka oppimistasi seuraavissa muistikirjoissa:

* [NER TensorFlow’lla](NER-TF.ipynb)
* [NER PyTorchilla ja Transformersilla](NER-PyTorch.ipynb) - pienen esikoulutetun transformer-mallin hienosäätö (DistilBERT) CoNLL-2003:n osajoukolla

Käytä PyTorch-muistikirjaa varten Python 3.11:tä tai 3.12:ta TensorFlow-oppitunneista erillisessä ympäristössä. Luo tästä kansiosta ympäristö komennolla `python -m venv .venv` (tarkista `python --version` ensin). Asenna oppitunnin paketit käyttöjärjestelmääsi vastaavalla komennolla:

| Käyttöjärjestelmä | Asennuskomento |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS tai Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Avaa muistikirja VS Codessa tai nykyisessä Jupyter-asennuksessasi ja valitse tämän `.venv` ympäristön ydin. Pidä muistikirjan työhakemisto tässä oppituntikansiossa. Myös muistikirjan ensimmäinen solu suorittaa `%pip install -r requirements.txt`; piilotettuja, versioihin sitomattomia asennuksia ei ole. Ensimmäisten paketti-, aineisto- ja mallilatausten tekeminen vaatii internetyhteyden. Oletuskokeessa käytetään 2 000:ta koulutuslausetta 3 epookin ajan sekä 500:aa lausetta validointiin ja testaukseen.

Tässä oppitunnissa NumPy 2 ja PyArrow on kiinnitetty yhteensopiviksi, koska nykyiset PyArrow-paketit edellyttävät NumPy 2:ta. Älä asenna tätä pakettikokonaisuutta kurssin Gensim-ympäristöön, jossa tarvitaan NumPy 1:tä.

**KOKONAAN SUORITETTU, 2026-12-12:** Kaikki 17 koodisolua suoritettiin oletusasetuksilla Linux Docker -kontissa suorittimella käyttäen Python 3.12.16:ta, PyTorch 2.15.0:aa, Transformers 5.26.0:aa, Datasets 5.2.0:aa, seqeval 1.2.2:ta, NumPy 2.2.6:ta ja PyArrow 26.0.1:tä. Muistikirjan suorittamiseen kului 630,29 sekuntia (noin 10,5 minuuttia), kahdella laskentasäikeellä ja neljän suorittimen konttirajoituksella. Validoinnin entiteettien tarkkuus/saanti/F1 oli 0.860/0.868/0.864; testin entiteettien F1 oli 0.829. Validoinnin token-tarkkuus oli 97,7 %, kun taas aina `O`. Nämä ovat yhden kiinnitetyllä satunnaissiementällä suoritetun ajon tuloksia, eivät taattuja tuloksia tai laitteiston suorituskykytesti. Mukautetun lauseen esimerkki luokitteli edelleen väärin `Eiffel Tower` organisaatioksi.

Suorita dekooderin regressiotestit repositorion juuresta komennolla `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **KOKONAAN SUORITETTU:** Kaikki neljä testiä läpäistiin samassa ympäristössä. Testeissä tarkistettiin sekä tämän oppitunnin koodiesimerkki että muistikirja suhteessa tiedostoon `seqeval`. Jos haluat suorittaa koko muistikirjan ja luoda suoritetun kopion sekä JSON-raportin, käytä [muistikirjan testiajuria](../../../etc/notebook-tests/README.md); sen suoritusriippuvuudet ovat erillään tämän oppitunnin vaatimuksista. Natiivien Windows- ja macOS-ympäristöjen sekä GPU:lla tehtävän koulutuksen tilana on **EI SUORITETTU**: tämä tarkistus tehtiin vain Linux Docker -kontissa suorittimella. TensorFlow-muistikirjaa ja valinnaisia haasteversioita ei muutettu eikä suoritettu uudelleen.

**Avoimien painojen mallin tarkistus, 2026-12-12.** Sekä malli että tokenisoija latautuvat `distilbert/distilbert-base-cased` revisiossa `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, safetensors-painoja käyttäen. Mallin [julkaisijan kiinnitetyssä mallikortissa](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) ja [Transformersin nykyisessä dokumentaatiossa](https://huggingface.co/docs/transformers/model_doc/distilbert) kuvataan tuki tokenien luokittelulle. Julkaisija ei ilmoita käytöstäpoiston tai elinkaaren päättymisen päivämääriä, joten elinkaaren päivämääriä ja kuuden kuukauden saatavuutta ei ole **VARMENNETTU**. Tämä on paikallinen harjoitus, ei hyväksyntä isännöidyn mallin elinkaaren osalta. Myös aineisto on kiinnitetty revisioon `3a0c0677d3177b6122fceed3239dda7a5de6a514`; tutustu sen [aineistokorttiin ja lisenssiin](https://huggingface.co/datasets/tomaarsen/conll2003) ennen muuta käyttöä.

> **Aineisto.** `NER-TF.ipynb` koulutetaan Kagglen [nimientunnistuksen merkityllä aineistolla](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Tiedosto `ner_dataset.csv` ei ole tässä repositoriossa: lataa se Kagglesta ja sijoita se muistikirjan viereen ennen suorittamista.

## Yhteenveto

NER-malli on **tokenien luokittelumalli**, eli sitä voidaan käyttää tokenien luokitteluun. Tämä on NLP:ssä hyvin yleinen tehtävä, jossa tunnistetaan tekstistä tiettyjä entiteettejä, kuten paikkoja, nimiä ja päivämääriä.

## 🚀 Haaste

Suorita alla linkitetty tehtävä kouluttaaksesi nimientunnistusmallin lääketieteellisille termeille ja kokeile sitä sitten toisella aineistolla.

## [Luennon jälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Kertaus ja itsenäinen opiskelu

Lue blogikirjoitus [Recurrent Neural Networks -verkkojen hämmästyttävä tehokkuus](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) ja syvennä osaamistasi tutustumalla artikkelin Lisälukemista-osioon.

## [Tehtävä](lab/README.md)

Tämän oppitunnin tehtävässä koulutat lääketieteellisten entiteettien tunnistusmallin. Voit aloittaa kouluttamalla LSTM-mallin tässä oppitunnissa kuvatulla tavalla ja jatkaa sitten BERT-transformer-mallin käyttöön. Lue [ohjeet](lab/README.md) saadaksesi kaikki yksityiskohdat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->