# Žinių reprezentavimas ir ekspertinės sistemos

![Simbolinio DI turinio santrauka](../../../../translated_images/lt/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote sukūrė [Tomomi Imura](https://twitter.com/girlie_mac)

Dirbtinio intelekto siekis grindžiamas žinių paieška, kad pasaulis būtų suprantamas taip, kaip jį supranta žmonės. Bet kaip tai padaryti?

## [Pasiruošimo paskaitai testas](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Ankstyvuoju DI laikotarpiu buvo populiarus iš viršaus į apačią nukreiptas požiūris į išmaniųjų sistemų kūrimą (aptartas ankstesnėje pamokoje) Idėja buvo išgauti žinias iš žmonių ir pateikti jas kokiu nors kompiuterio skaitomu formatu, o tada naudoti jas problemoms spręsti automatiškai. Šis požiūris rėmėsi dviem pagrindinėmis idėjomis:

* Žinių reprezentavimas
* Samprotavimas

## Žinių reprezentavimas

Viena iš svarbių simbolinio DI sąvokų yra **žinios**. Svarbu atskirti žinias nuo *informacijos* arba *duomenų*. Pavyzdžiui, galima sakyti, kad knygose yra žinių, nes studijuodamas knygas žmogus gali tapti ekspertu. Tačiau tai, kas yra knygose, iš tikrųjų vadinama *duomenimis*, o skaitydami knygas ir įtraukdami šiuos duomenis į savo pasaulio modelį paverčiame juos žiniomis.

> ✅ **Žinios** yra tai, kas glūdi mūsų galvoje ir atspindi mūsų pasaulio supratimą. Jos įgyjamos aktyvaus **mokymosi** proceso metu, kai gaunama informacija įtraukiama į mūsų aktyvų pasaulio modelį.

Dažniausiai žinių griežtai neapibrėžiame, bet siejame jas su kitomis panašiomis sąvokomis, naudodami [DIKW piramidę](https://en.wikipedia.org/wiki/DIKW_pyramid). Joje yra šios sąvokos:

* **Duomenys** yra tai, kas pateikta fizinėse laikmenose, pavyzdžiui, rašytinis tekstas ar ištarti žodžiai. Duomenys egzistuoja nepriklausomai nuo žmonių ir gali būti perduodami iš vieno žmogaus kitam.
* **Informacija** yra tai, kaip mintyse interpretuojame duomenis. Pavyzdžiui, išgirdę žodį *kompiuteris*, šiek tiek suprantame, kas tai yra.
* **Žinios** yra informacija, įtraukta į mūsų pasaulio modelį. Pavyzdžiui, sužinoję, kas yra kompiuteris, pradedame suprasti, kaip jis veikia, kiek kainuoja ir kam gali būti naudojamas. Šis tarpusavyje susijusių sąvokų tinklas sudaro mūsų žinias.
* **Išmintis** yra dar vienas mūsų pasaulio supratimo lygmuo, atspindintis *met žinias*, pvz., tam tikrą supratimą apie tai, kaip ir kada reikėtų taikyti žinias.

<img src="../../../../translated_images/lt/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Paveikslėlis [iš Vikipedijos](https://commons.wikimedia.org/w/index.php?curid=37705247), Longlivetheux darbas, CC BY-SA 4.0*

Taigi, **žinių reprezentavimo** problema – rasti veiksmingą būdą kompiuteryje pateikti žinias duomenų pavidalu, kad jas būtų galima naudoti automatiškai. Tai galima pavaizduoti kaip spektrą:

![Žinių reprezentavimo spektras](../../../../translated_images/lt/knowledge-spectrum.b60df631852c0217.webp)

> Paveikslėlio autorius [Dmitry Soshnikov](http://soshnikov.com)

* Kairėje pateikti labai paprasti žinių reprezentavimo būdai, kuriuos kompiuteriai gali veiksmingai naudoti. Paprasčiausias yra algoritminis būdas, kai žinios pateikiamos kompiuterio programa. Tačiau tai nėra geriausias žinių pateikimo būdas, nes jis nėra lankstus. Mūsų galvoje esančios žinios dažnai nėra algoritminės.
* Dešinėje pateikti tokie būdai kaip natūralusis tekstas. Jis yra galingiausias, tačiau negali būti naudojamas automatiniam samprotavimui.

> ✅ Skirkite minutę pagalvoti, kaip mintyse pateikiate žinias ir paverčiate jas užrašais. Ar yra koks nors formatas, kuris padeda jas geriau įsiminti?

## Kompiuterinių žinių reprezentavimo būdų klasifikavimas

Skirtingus kompiuterinių žinių reprezentavimo metodus galime suskirstyti į šias kategorijas:

* **Tinklinės reprezentacijos** grindžiamos tuo, kad mūsų galvoje yra tarpusavyje susijusių sąvokų tinklas. Galime pamėginti kompiuteryje atkurti tokį patį tinklą grafu – vadinamuoju **semantiniu tinklu**.

1. **Objekto–atributo–reikšmės trejetai** arba **atributo ir reikšmės poros**. Kadangi grafą kompiuteryje galima pateikti kaip viršūnių ir briaunų sąrašą, semantinį tinklą galime pateikti trejetų, kuriuos sudaro objektai, atributai ir reikšmės, sąrašu. Pavyzdžiui, apie programavimo kalbas sudarome šiuos trejetus:

Objektas | Atributas | Reikšmė
-------|-----------|------
Python | yra | dinamiškai tipizuota kalba
Python | sukūrė | Guido van Rossum
Python | blokų sintaksė | įtrauka
dinamiškai tipizuota kalba | susieja | tipus su reikšmėmis vykdymo metu

> ✅ Pagalvokite, kaip trejetus galima naudoti kitų rūšių žinioms reprezentuoti.

2. **Hierarchinės reprezentacijos** pabrėžia tai, kad galvoje dažnai sudarome objektų hierarchijas. Pavyzdžiui, žinome, kad kanarėlė yra paukštis, o visi paukščiai turi sparnus. Taip pat apytiksliai žinome, kokios spalvos paprastai būna kanarėlė ir kokiu greičiu ji skrenda.

   - **Kadrų reprezentacija** grindžiama kiekvieno objekto arba objektų klasės pateikimu kaip **kadro** kurį sudaro **laukai**. Laukai gali turėti numatytąsias reikšmes, reikšmių apribojimus arba saugomas procedūras, kurias galima iškviesti lauko reikšmei gauti. Visi kadrai sudaro hierarchiją, panašią į objektinę hierarchiją objektinio programavimo kalbose.
   - **Scenarijai** yra specialios rūšies kadrai, vaizduojantys sudėtingas situacijas, kurios gali vystytis laikui bėgant.

**Python**

Laukas | Reikšmė | Numatytoji reikšmė | Intervalas |
-----|-------|---------------|----------|
Pavadinimas | Python | | |
Yra rūšis | dinamiškai tipizuota kalba | | |
Kintamųjų pavadinimų rašymo stilius | | CamelCase | |
Programos ilgis | | | 5–5000 eilučių |
Blokų sintaksė | Įtrauka | | |

3. **Procedūrinės reprezentacijos** grindžiamos žinių pateikimu veiksmų sąrašu, kurį galima vykdyti susidarius tam tikrai sąlygai.
   - Gamybos taisyklės yra „jei–tai“ teiginiai, leidžiantys daryti išvadas. Pavyzdžiui, žaislinė taisyklė galėtų skambėti taip: **JEI** gyvūnas turi plunksnų **TAI** priskirkite jį paukščiams. Tikro pasaulio taisyklės paprastai turi išimčių, todėl ekspertai turi jas peržiūrėti, prieš sistemai pradedant jomis remtis.
   - Algoritmus taip pat galima laikyti procedūrinės reprezentacijos forma, nors žiniomis grindžiamose sistemose jie beveik niekada nenaudojami tiesiogiai.

4. **Logiką** iš pradžių pasiūlė Aristotelis kaip būdą visuotinėms žmonių žinioms reprezentuoti.
   - Predikatų logika, kaip matematinė teorija, yra pernelyg išraiškinga, kad ją būtų galima skaičiuoti, todėl paprastai naudojamas tik koks nors jos poaibis, pavyzdžiui, Prolog kalboje naudojamos Horn’o išlygos.
   - Aprašymo logika – tai loginių sistemų šeima, naudojama objektų hierarchijoms ir paskirstytoms žinių reprezentacijoms, tokioms kaip *semantinis saitynas*.

## Ekspertinės sistemos

Viena pirmųjų simbolinio DI sėkmių buvo vadinamosios **ekspertinės sistemos** – kompiuterinės sistemos, sukurtos veikti kaip ekspertas ribotoje probleminėje srityje. Jos buvo grindžiamos **žinių baze** išgauta iš vieno ar kelių žmonių ekspertų, ir turėjo **išvadų darymo variklį** kuris atlikdavo tam tikrą samprotavimą remdamasis šia baze.

![Žmogaus sandara](../../../../translated_images/lt/arch-human.5d4d35f1bba3ab1c.webp) | ![Žiniomis grindžiama sistema](../../../../translated_images/lt/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Supaprastinta žmogaus nervų sistemos struktūra | Žiniomis grindžiamos sistemos architektūra

Ekspertinės sistemos kuriamos pagal žmogaus samprotavimo sistemą, kurią sudaro **trumpalaikė atmintis** ir **ilgalaikė atmintis**. Panašiai ir žiniomis grindžiamose sistemose išskiriame šiuos komponentus:

* **Problemos atmintis**: joje saugomos žinios apie šiuo metu sprendžiamą problemą, t. y. paciento temperatūra ar kraujospūdis, ar jis turi uždegimą ir pan. Šios žinios dar vadinamos **statinėmis žiniomis**, nes jose pateikiama šiuo metu apie problemą turimų žinių momentinė kopija – vadinamoji *problemos būsena*.
* **Žinių bazė**: joje pateikiamos ilgalaikės žinios apie probleminę sritį. Jos rankiniu būdu išgaunamos iš žmonių ekspertų ir konsultacijų metu nesikeičia. Kadangi jos leidžia pereiti iš vienos problemos būsenos į kitą, jos dar vadinamos **dinaminėmis žiniomis**.
* **Išvadų darymo variklis**: koordinuoja visą problemos būsenų erdvės paieškos procesą ir prireikus užduoda naudotojui klausimus. Jis taip pat atsakingas už tinkamų taisyklių parinkimą kiekvienai būsenai.

Pavyzdžiui, panagrinėkime šią ekspertinę sistemą, kuri pagal fizines savybes nustato gyvūną:

![IRBA–ARBA medis](../../../../translated_images/lt/AND-OR-Tree.5592d2c70187f283.webp)

> Paveikslėlio autorius [Dmitry Soshnikov](http://soshnikov.com)

Ši diagrama vadinama **IRBA–ARBA medžiu**, ir yra gamybos taisyklių rinkinio grafinis atvaizdas. Medį naudinga nubraižyti pradiniame žinių išgavimo iš eksperto etape. Žinioms pateikti kompiuteryje patogiau naudoti taisykles:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Galite pastebėti, kad kiekviena sąlyga taisyklės kairėje pusėje ir veiksmas iš esmės yra objekto–atributo–reikšmės (OAV) trejetai. **Darbinėje atmintyje** saugomas OAV trejetų rinkinys, atitinkantis šiuo metu sprendžiamą problemą. Taisyklių **variklis** ieško taisyklių, kurių sąlyga yra įvykdyta, ir jas pritaiko, į darbinę atmintį įtraukdamas dar vieną trejetą.

> ✅ Sudarykite savo IRBA–ARBA medį jus dominančia tema!

### Tiesioginis ir atgalinis išvadų darymas

Pirmiau aprašytas procesas vadinamas **tiesioginiu išvadų darymu**. Jis prasideda nuo pradinių duomenų apie problemą, esančių darbinėje atmintyje, o tada vykdomas toks samprotavimo ciklas:

1. Jei tikslinis atributas yra darbinėje atmintyje, sustokite ir pateikite rezultatą
2. Ieškokite visų taisyklių, kurių sąlyga šiuo metu įvykdyta, – gaukite **konfliktų aibę** taisyklių.
3. Atlikite **konflikto sprendimą** – pasirinkite vieną taisyklę, kuri bus vykdoma šiame žingsnyje. Konfliktą galima spręsti įvairiais būdais:
   - Pasirinkti pirmą pritaikomą žinių bazės taisyklę
   - Pasirinkti atsitiktinę taisyklę
   - Pasirinkti *konkretesnę* taisyklę, t. y. tą, kurios kairiojoje pusėje tenkinama daugiausia sąlygų (LHS)
4. Pritaikykite pasirinktą taisyklę ir įtraukite naują žinių elementą į problemos būseną
5. Kartokite nuo 1-ojo žingsnio.

Tačiau kai kuriais atvejais galbūt norėsime pradėti nieko nežinodami apie problemą ir užduoti klausimus, kurie padėtų padaryti išvadą. Pavyzdžiui, nustatydami diagnozę, paprastai neatliekame visų medicininių tyrimų iš anksto, dar prieš pradėdami diagnozuoti pacientą. Verčiau tyrimus norime atlikti tada, kai reikia priimti sprendimą.

Šį procesą galima modeliuoti naudojant **atgalinį išvadų darymą**. Jį lemia **tikslas** – atributo reikšmė, kurią siekiame nustatyti:

1. Pasirinkite visas taisykles, pagal kurias galima gauti tikslo reikšmę (t. y. tas, kurių dešiniojoje pusėje yra tikslas („dešinioji pusė“)) – konfliktų aibę
1. Jei šiam atributui nėra taisyklių arba yra taisyklė, nurodanti paklausti reikšmės naudotojo, paklauskite jo; kitu atveju:
1. Naudokite konflikto sprendimo strategiją, kad pasirinktumėte taisyklę, kurią naudosime kaip *hipotezę* – bandysime ją įrodyti
1. Kartokite procesą visiems taisyklės LHS esantiems atributams ir bandykite juos įrodyti kaip tikslus
1. Jei bet kuriame etape procesas nepavyksta, 3-iajame žingsnyje pasirinkite kitą taisyklę.

> ✅ Kokiose situacijose tinkamesnis tiesioginis išvadų darymas? O atgalinis?

### Ekspertinių sistemų įgyvendinimas

Ekspertines sistemas galima įgyvendinti naudojant įvairias priemones:

* Tiesiogiai programuojant jas kuria nors aukšto lygio programavimo kalba. Tai nėra geriausia mintis, nes pagrindinis žiniomis grindžiamos sistemos privalumas yra tas, kad žinios atskirtos nuo išvadų darymo, be to, probleminės srities ekspertas turėtų galėti rašyti taisykles nesuprasdamas išvadų darymo proceso detalių
* Naudojant **ekspertinių sistemų karkasą**, t. y. sistemą, specialiai sukurtą žinioms pildyti naudojant tam tikrą žinių reprezentavimo kalbą.

## ✍️ Užduotis: išvadų apie gyvūnus darymas

Žr. [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) pavyzdį, kaip įgyvendinti ekspertinę sistemą su tiesioginiu ir atgaliniu išvadų darymu.

> **Pastaba**: Šis pavyzdys gana paprastas ir tik parodo, kaip atrodo ekspertinė sistema. Pradėję kurti tokią sistemą, joje pastebėsite šiokį tokį *intelektualų* elgesį tik sukūrę tam tikrą skaičių taisyklių – maždaug 200 ar daugiau. Galiausiai taisyklės tampa pernelyg sudėtingos, kad visas jas galėtumėte atsiminti, ir tuomet galite susimąstyti, kodėl sistema priima tam tikrus sprendimus. Tačiau svarbi žiniomis grindžiamų sistemų savybė yra ta, kad visada galite *paaiškinti* tiksliai, kaip buvo priimtas bet kuris sprendimas.

## Ontologijos ir semantinis saitynas

XX a. pabaigoje kilo iniciatyva naudoti žinių reprezentavimą interneto ištekliams anotuoti, kad būtų galima rasti išteklius, atitinkančius labai konkrečias užklausas. Ši iniciatyva buvo pavadinta **semantiniu saitynu**, ir rėmėsi keliomis sąvokomis:

- Speciali žinių reprezentacija, pagrįsta **[aprašymo logikomis](https://en.wikipedia.org/wiki/Description_logic)** (DL). Ji panaši į kadrų žinių reprezentaciją, nes sudaro objektų hierarchiją su savybėmis, tačiau turi formalią loginę semantiką ir išvadų darymo mechanizmą. Egzistuoja visa DL šeima, kurios nariai pasižymi skirtingu išraiškingumu ir išvadų darymo algoritminiu sudėtingumu.
- Paskirstytas žinių reprezentavimas, kai visos sąvokos pateikiamos naudojant visuotinį identifikatorių, vadinamą IRI. Taip galima kurti visą internetą apimančias žinių hierarchijas.
- Standartų šeima žinioms aprašyti: RDF (Išteklių aprašo sistema), RDFS (RDF schema)ir OWL (Žiniatinklio ontologijų kalba). RDF galima užrašyti keliais tekstiniais formatais, pavyzdžiui, Turtle ir RDF/XML, todėl RDF neapsiriboja XML.

Viena pagrindinių semantinio žiniatinklio sąvokų yra **ontologija**. Tai aiškus problemų srities aprašas, naudojant tam tikrą formalų žinių vaizdavimo būdą. Paprasčiausia ontologija gali būti tiesiog problemų srities objektų hierarchija, tačiau sudėtingesnėse ontologijose pateikiamos ir išvadoms daryti naudojamos taisyklės.

RDF kiekvieną faktą saugo kaip **trigubį**: subjekto, predikato ir objekto derinį. Subjektai ir predikatai paprastai identifikuojami IRI, kurie primena žiniatinklio adresus. Objektas gali būti IRI arba paprasta reikšmė, pavyzdžiui, data. Pavyzdžiui, šie iliustraciniai trigubiai nurodo sukūrimo datą ir kūrėją:

<img src="../../../../translated_images/lt/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ `example.com` Sukūrimo datos identifikatorius yra iliustracinis, o ne standartizuotas terminas. Kūrėjo identifikatorius yra Dublin Core žodyno terminas.

RDF trigubiai primena anksčiau šioje pamokoje aptartus objekto–atributo–reikšmės trejetus, tik pavadinimai skiriasi. RDF subjektas atlieka anksčiau aptarto objekto vaidmenį, predikatas – atributo, o RDF objektas – reikšmės.

Sudėtingesniu atveju, jei norime apibrėžti kūrėjų sąrašą, galime naudoti RDF apibrėžtas duomenų struktūras.

<img src="../../../../translated_images/lt/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Aukščiau pateiktas diagramas sukūrė [Dmitry Soshnikov](http://soshnikov.com)

Semantinio žiniatinklio kūrimo pažangą tam tikra prasme pristabdė paieškos sistemų ir natūraliosios kalbos apdorojimo metodų sėkmė – jie leidžia iš teksto išgauti struktūrizuotus duomenis. Tačiau kai kuriose srityse vis dar dedama daug pastangų ontologijoms ir žinių bazėms palaikyti. Štai keli verti dėmesio projektai:

* [WikiData](https://wikidata.org/) yra su Vikipedija susietų kompiuteriu nuskaitomų žinių bazių rinkinys. Dauguma duomenų išgaunami iš Vikipedijos *informacinių langelių*, – struktūrizuoto turinio dalių Vikipedijos puslapiuose. Galite [teikti užklausas](https://query.wikidata.org/) Wikidata duomenims SPARQL kalba – specialia semantinio žiniatinklio užklausų kalba. Štai pavyzdinė užklausa, kurioje pateikiamos populiariausios žmonių akių spalvos:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) yra dar viena panaši iniciatyva kaip WikiData.

> ✅ Jei norite išbandyti savo ontologijų kūrimą arba atverti jau sukurtas, puikus vizualus ontologijų redaktorius yra [Protégé](https://protege.stanford.edu/). Atsisiųskite jį arba naudokitės internetu.

<img src="../../../../translated_images/lt/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web Protégé redaktorius su atverta Romanovų šeimos ontologija. Ekrano kopiją padarė Dmitry Soshnikov*

## ✍️ Praktinė užduotis: šeimos ontologija


Žr. [šeimos ontologijos užrašinę](FamilyOntology.ipynb) – joje pateiktas pavyzdys, kaip semantinio žiniatinklio metodais galima daryti išvadas apie šeimos ryšius. Paimsime įprastu GEDCOM formatu pateiktą šeimos medį ir šeimos ryšių ontologiją bei sudarysime visų nurodytų asmenų šeimos ryšių grafą.

## „Microsoft Concept Graph“

Dažniausiai ontologijos kruopščiai kuriamos rankomis. Tačiau jas taip pat galima **išgauti** iš nestruktūrizuotų duomenų, pavyzdžiui, natūraliosios kalbos tekstų.

„Microsoft Research“ ėmėsi vieno tokio bandymo, kurio rezultatas – [„Microsoft Concept Graph“](https://www.microsoft.com/en-us/research/project/probase/) („Probase“ tyrimų projektas).

Tai didelis objektų rinkinys, kuriame objektai sugrupuoti pagal `is-a` paveldėjimo ryšį. Jis leidžia atsakyti į tokius klausimus kaip „Kas yra Microsoft?“ – pavyzdžiui, atsakant, kad tai „įmonė, kurios tikimybė yra 0,87, ir prekės ženklas, kurio tikimybė yra 0,75“.

Pradiniame projekte taip pat buvo paskelbtas atsisiunčiamas objektų porų tekstinis failas. Toliau pateiktoje praktinėje užduotyje naudojamas ConceptNet, o ne pradinė Microsoft Concept Graph API.

## ✍️ Praktinė užduotis: sąvokų grafas

Išbandykite [sąvokų grafo užrašinę](MSConceptGraph.ipynb) ir sužinokite, kaip ConceptNet ryšiai gali padėti suskirstyti naujienų straipsnius į kelias kategorijas.

## Išvada

Šiais laikais DI dažnai laikomas sinonimu sąvokos *mašininis mokymasis* arba *neuroniniai tinklai*. Tačiau žmonės taip pat geba aiškiai samprotauti – to neuroniniai tinklai šiuo metu dar neatlieka. Realiojo pasaulio projektuose aiškus samprotavimas vis dar naudojamas užduotims, kurioms reikia paaiškinimų arba galimybės kontroliuojamai keisti sistemos elgesį, atlikti.

## 🚀 Iššūkis

Su šia pamoka susietoje šeimos ontologijos užrašinėje galite išbandyti kitus šeimos ryšius. Pabandykite atrasti naujų sąsajų tarp šeimos medžio žmonių.

## [Paskaitos pabaigos testas](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Kartojimas ir savarankiškas mokymasis

Pasidomėkite internete, kuriose srityse žmonės bandė kiekybiškai įvertinti ir susisteminti žinias. Peržvelkite Bloomo taksonomiją ir grįžkite į istoriją, kad sužinotumėte, kaip žmonės bandė suprasti pasaulį. Susipažinkite su Linėjaus darbais kuriant organizmų taksonomiją ir pažiūrėkite, kaip Dmitrijus Mendelejevas sukūrė cheminių elementų aprašymo bei grupavimo sistemą. Kokių dar įdomių pavyzdžių galite rasti?

**Užduotis**: [Sukurkite ontologiją](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->