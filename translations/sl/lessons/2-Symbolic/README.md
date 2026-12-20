# Predstavitev znanja in ekspertni sistemi

![Povzetek vsebine o simbolni umetni inteligenci](../../../../translated_images/sl/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote: [Tomomi Imura](https://twitter.com/girlie_mac)

Iskanje umetne inteligence temelji na iskanju znanja, da bi svet razumeli podobno, kot ga razumejo ljudje. Toda kako se tega lotiti?

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/3)

V zgodnjih obdobjih umetne inteligence je bil priljubljen pristop od zgoraj navzdol k ustvarjanju inteligentnih sistemov, ki je bil (obravnavan v prejšnji lekciji) . Zamisel je bila pridobiti znanje od ljudi v neki strojno berljivi obliki in ga nato uporabiti za samodejno reševanje problemov. Ta pristop je temeljil na dveh ključnih zamislih:

* predstavitev znanja
* sklepanje

## Predstavitev znanja

Eden od pomembnih konceptov simbolne umetne inteligence je **znanje**. Pomembno je razlikovati znanje od *informacij* ali *podatkov*. Lahko na primer rečemo, da knjige vsebujejo znanje, saj jih lahko preučujemo in postanemo strokovnjaki. Vendar se vsebina knjig pravzaprav imenuje *podatki*, z branjem knjig in vključevanjem teh podatkov v naš model sveta pa podatke pretvorimo v znanje.

> ✅ **Znanje** je nekaj, kar je v naši glavi in predstavlja naše razumevanje sveta. Pridobimo ga z aktivnim procesom **učenja** , ki informacije, ki jih prejemamo, vključuje v naš aktivni model sveta.

Znanja najpogosteje ne opredelimo strogo, temveč ga povežemo z drugimi sorodnimi pojmi s pomočjo [piramide DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Vsebuje naslednje pojme:

* **Podatki** so nekaj, kar je predstavljeno na fizičnih nosilcih, na primer v pisnem besedilu ali govorjenih besedah. Podatki obstajajo neodvisno od ljudi in jih je mogoče posredovati med ljudmi.
* **Informacije** so način, kako si v mislih razlagamo podatke. Ko na primer slišimo besedo *računalnik*, si ustvarimo določeno predstavo o tem, kaj je.
* **Znanje** so informacije, vključene v naš model sveta. Ko se na primer naučimo, kaj je računalnik, si začnemo predstavljati, kako deluje, koliko stane in za kaj ga lahko uporabljamo. Ta mreža medsebojno povezanih pojmov tvori naše znanje.
* **Modrost** je še ena raven našega razumevanja sveta in predstavlja *metaznanje*, npr. predstavo o tem, kako in kdaj je treba znanje uporabiti.

<img src="../../../../translated_images/sl/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Slika [iz Wikipedije](https://commons.wikimedia.org/w/index.php?curid=37705247), avtor Longlivetheux – lastno delo, CC BY-SA 4.0*

Problem **predstavitve znanja** je torej poiskati učinkovit način za predstavitev znanja v računalniku v obliki podatkov, da ga bo mogoče samodejno uporabljati. To si lahko predstavljamo kot razpon:

![Razpon načinov predstavitve znanja](../../../../translated_images/sl/knowledge-spectrum.b60df631852c0217.webp)

> Avtor slike: [Dmitry Soshnikov](http://soshnikov.com)

* Na levi so zelo preproste vrste predstavitve znanja, ki jih računalniki lahko učinkovito uporabljajo. Najpreprostejša je algoritemska predstavitev, pri kateri je znanje predstavljeno z računalniškim programom. Vendar to ni najboljši način predstavitve znanja, saj ni prilagodljiv. Znanje v naših glavah pogosto ni algoritemsko.
* Na desni so predstavitve, kot je naravno besedilo. To je najzmogljivejša oblika, vendar je ni mogoče uporabiti za samodejno sklepanje.

> ✅ Za trenutek premislite, kako si v mislih predstavljate znanje in ga pretvorite v zapiske. Ali vam pri pomnjenju pomaga kakšna posebna oblika zapiskov?

## Razvrščanje računalniških predstavitev znanja

Različne metode računalniške predstavitve znanja lahko razvrstimo v naslednje kategorije:

* **Mrežne predstavitve** temeljijo na dejstvu, da imamo v mislih mrežo medsebojno povezanih pojmov. Poskusimo lahko poustvariti enake mreže kot graf v računalniku – tako imenovano **semantično mrežo**.

1. **Trojice objekt–atribut–vrednost** ali **pare atribut–vrednost**. Ker lahko graf v računalniku predstavimo kot seznam vozlišč in povezav, lahko semantično mrežo predstavimo s seznamom trojic, ki vsebujejo objekte, atribute in vrednosti. Ustvarimo na primer naslednje trojice o programskih jezikih:

Objekt | Atribut | Vrednost
-------|-----------|------
Python | je | dinamično tipiziran jezik
Python | ustvaril | Guido van Rossum
Python | sintaksa blokov | zamik
dinamično tipiziran jezik | povezuje | tipe z vrednostmi med izvajanjem

> ✅ Premislite, kako bi lahko trojice uporabili za predstavitev drugih vrst znanja.

2. **Hierarhične predstavitve** poudarjajo dejstvo, da v mislih pogosto ustvarimo hierarhijo objektov. Vemo na primer, da je kanarček ptica in da imajo vse ptice krila. Prav tako približno vemo, kakšne barve je običajno kanarček in kako hitro leti.

   - **Predstavitev z okviri** temelji na predstavitvi vsakega objekta ali razreda objektov kot **okvira** , ki vsebuje **reže**. Reže imajo lahko privzete vrednosti, omejitve vrednosti ali shranjene postopke, ki jih je mogoče poklicati za pridobitev vrednosti reže. Vsi okviri tvorijo hierarhijo, podobno hierarhiji objektov v objektno usmerjenih programskih jezikih.
   - **Scenariji** so posebna vrsta okvirov, ki predstavljajo zapletene situacije, ki se lahko odvijajo skozi čas.

**Python**

Reža | Vrednost | Privzeta vrednost | Obseg |
-----|-------|---------------|----------|
Ime | Python | | |
Je vrsta | dinamično tipiziran jezik | | |
Zapis imen spremenljivk | | CamelCase | |
Dolžina programa | | | 5–5000 vrstic |
Sintaksa blokov | Zamik | | |

3. **Proceduralne predstavitve** temeljijo na predstavitvi znanja s seznamom dejanj, ki jih je mogoče izvesti, ko nastopi določen pogoj.
   - Produkcijska pravila so stavki »če–potem«, ki nam omogočajo sklepanje. Primer preprostega pravila bi bil: **ČE** ima žival perje **POTEM** jo uvrsti med ptice. Pravila v resničnem svetu imajo običajno izjeme, zato jih morajo strokovnjaki pregledati, preden se sistem začne nanje zanašati.
   - Algoritme lahko obravnavamo kot drugo obliko proceduralne predstavitve, čeprav se v sistemih, ki temeljijo na znanju, skoraj nikoli ne uporabljajo neposredno.

4. **Logika** je bila prvotno predlagana že pri Aristotelu kot način predstavitve univerzalnega človeškega znanja.
   - Predikatna logika je kot matematična teorija preveč izrazna, da bi jo bilo mogoče računsko obdelovati, zato se običajno uporablja njena podmnožica, na primer Hornove klavzule, ki se uporabljajo v Prologu.
   - Opisna logika je družina logičnih sistemov za predstavitev in sklepanje o hierarhijah objektov ter porazdeljenih predstavitvah znanja, kot je *semantični splet*.

## Ekspertni sistemi

Eden prvih uspehov simbolne umetne inteligence so bili tako imenovani **ekspertni sistemi** – računalniški sistemi, zasnovani tako, da delujejo kot strokovnjaki na nekem omejenem problemskem področju. Temeljili so na **bazi znanja** , pridobljeni od enega ali več človeških strokovnjakov, in vsebovali so **sklepalni mehanizem** , ki je na tej podlagi izvajal sklepanje.

![Zgradba človeka](../../../../translated_images/sl/arch-human.5d4d35f1bba3ab1c.webp) | ![Sistem, ki temelji na znanju](../../../../translated_images/sl/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Poenostavljena zgradba človeškega živčnega sistema | Zgradba sistema, ki temelji na znanju

Ekspertni sistemi so zgrajeni podobno kot človeški sistem sklepanja, ki vsebuje **kratkoročni spomin** in **dolgoročni spomin**. Podobno v sistemih, ki temeljijo na znanju, razlikujemo naslednje komponente:

* **Spomin na problem**: vsebuje znanje o problemu, ki ga trenutno rešujemo, na primer temperaturo ali krvni tlak pacienta, podatek o tem, ali ima vnetje, in podobno. To znanje imenujemo tudi **statično znanje**, , ker vsebuje posnetek tega, kar trenutno vemo o problemu – tako imenovano *stanje problema*.
* **Baza znanja**: predstavlja dolgoročno znanje o problemskem področju. Ročno ga pridobimo od človeških strokovnjakov in se od posvetovanja do posvetovanja ne spreminja. Ker nam omogoča premikanje od enega stanja problema do drugega, ga imenujemo tudi **dinamično znanje**.
* **Sklepalni mehanizem**: usmerja celoten postopek iskanja po prostoru stanj problema in po potrebi uporabniku postavlja vprašanja. Odgovoren je tudi za iskanje ustreznih pravil, ki jih je treba uporabiti za posamezno stanje.

Za primer si oglejmo naslednji ekspertni sistem, ki določa žival na podlagi njenih fizičnih značilnosti:

![Drevo IN-ALI](../../../../translated_images/sl/AND-OR-Tree.5592d2c70187f283.webp)

> Avtor slike: [Dmitry Soshnikov](http://soshnikov.com)

Ta diagram se imenuje **drevo IN-ALI**, in grafično predstavlja množico produkcijskih pravil. Risanje drevesa je uporabno na začetku pridobivanja znanja od strokovnjaka. Za predstavitev znanja v računalniku je primerneje uporabiti pravila:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Opazite lahko, da sta vsak pogoj na levi strani pravila in dejanje v bistvu trojici objekt–atribut–vrednost (OAV) . **Delovni pomnilnik** vsebuje množico trojic OAV, ki ustrezajo problemu, ki ga trenutno rešujemo. Mehanizem pravil **preverja pravila** , išče tista, katerih pogoj je izpolnjen, in jih uporabi ter tako v delovni pomnilnik doda še eno trojico.

> ✅ Ustvarite svoje drevo IN-ALI za temo, ki vam je všeč!

### Naprej usmerjeno in nazaj usmerjeno sklepanje

Zgoraj opisani postopek se imenuje **naprej usmerjeno sklepanje**. Začne se z začetnimi podatki o problemu, ki so na voljo v delovnem pomnilniku, nato pa izvede naslednjo zanko sklepanja:

1. Če je ciljni atribut v delovnem pomnilniku, se ustavi in poda rezultat
2. Poišče vsa pravila, katerih pogoj je trenutno izpolnjen, ter pridobi **množico konfliktnih pravil** .
3. Izvede **razreševanje konfliktov** – izbere pravilo, ki bo uporabljeno v tem koraku. Obstajajo različne strategije razreševanja konfliktov:
   - Izberi prvo uporabno pravilo v bazi znanja
   - Izberi naključno pravilo
   - Izberi *bolj specifično* pravilo, tj. tisto, ki izpolnjuje največ pogojev na »levi strani« (LHS)
4. Uporabi izbrano pravilo in v stanje problema vstavi nov košček znanja
5. Ponovi postopek od 1. koraka.

V nekaterih primerih pa želimo začeti brez kakršnega koli znanja o problemu in postavljati vprašanja, ki nam bodo pomagala priti do sklepa. Pri postavljanju medicinske diagnoze na primer običajno ne opravimo vseh medicinskih preiskav vnaprej, še preden začnemo diagnosticirati pacienta. Preiskave želimo opraviti takrat, ko je treba sprejeti odločitev.

Ta postopek lahko modeliramo z uporabo **nazaj usmerjenega sklepanja**. Vodilo postopka je **cilj** – vrednost atributa, ki jo želimo poiskati:

1. Izberi vsa pravila, ki lahko podajo vrednost cilja (tj. pravila, pri katerih je cilj na desni strani (»desna stran«)) – množica konfliktnih pravil
1. Če za ta atribut ni pravil ali če pravilo določa, da moramo za vrednost vprašati uporabnika, ga vprašaj; sicer:
1. Uporabi strategijo razreševanja konfliktov in izberi pravilo, ki ga bomo uporabili kot *hipotezo* – poskušali jo bomo dokazati
1. Postopek ponavljaj za vse atribute na levi strani pravila in jih poskušaj dokazati kot cilje
1. Če postopek kadar koli ne uspe, uporabi drugo pravilo iz 3. koraka.

> ✅ V katerih primerih je primernejše naprej usmerjeno sklepanje? Kaj pa nazaj usmerjeno sklepanje?

### Izvedba ekspertnih sistemov

Ekspertne sisteme lahko izvedemo z različnimi orodji:

* Neposredno jih programiramo v katerem od visokih programskih jezikov. To ni najboljša zamisel, saj je glavna prednost sistema, ki temelji na znanju, ločenost znanja od sklepanja; strokovnjak za problemsko področje bi moral imeti možnost pisati pravila, ne da bi razumel podrobnosti postopka sklepanja.
* Z uporabo **lupine ekspertnega sistema**, , tj. sistema, ki je posebej zasnovan za vnos znanja z uporabo jezika za predstavitev znanja.

## ✍️ Vaja: sklepanje o živalih

Oglejte si [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) , kjer je prikazan primer izvedbe naprej in nazaj usmerjenega sklepanja v ekspertnem sistemu.

> **Opomba**: Ta primer je precej preprost in zgolj predstavi, kako je videti ekspertni sistem. Ko začnete ustvarjati tak sistem, boste njegovo *inteligentno* vedenje opazili šele, ko boste imeli določeno število pravil, približno 200 ali več. Pravila sčasoma postanejo preveč zapletena, da bi si jih lahko zapomnili, in takrat se lahko začnete spraševati, zakaj sistem sprejema določene odločitve. Pomembna značilnost sistemov, ki temeljijo na znanju, pa je, da lahko vedno *pojasnite* , kako natančno je bila sprejeta katera koli odločitev.

## Ontologije in semantični splet

Ob koncu 20. stoletja se je pojavila pobuda za uporabo predstavitve znanja pri označevanju internetnih virov, da bi bilo mogoče poiskati vire, ki ustrezajo zelo specifičnim poizvedbam. Ta pobuda se je imenovala **semantični splet**, in se je opirala na več konceptov:

- Posebna predstavitev znanja, ki temelji na **[opisnih logikah](https://en.wikipedia.org/wiki/Description_logic)** (DL). Podobna je predstavitvi znanja z okviri, saj gradi hierarhijo objektov z lastnostmi, vendar ima formalno logično semantiko in omogoča sklepanje. Obstaja cela družina opisnih logik, ki uravnovešajo izraznost in računsko zahtevnost sklepanja.
- Porazdeljena predstavitev znanja, pri kateri so vsi pojmi predstavljeni z globalnim identifikatorjem, imenovanim IRI, kar omogoča ustvarjanje hierarhij znanja, ki segajo čez celoten internet.
- Družina standardov za opis znanja: RDF (ogrodje za opis virov), RDFS (shema RDF)in OWL (jezik spletnih ontologij). RDF je mogoče zapisati v več besedilnih formatih, kot sta Turtle in RDF/XML, zato ni omejen na XML.

Osrednji pojem semantičnega spleta je pojem **ontologije**. Gre za izrecno specifikacijo problemskega področja z uporabo neke formalne predstavitve znanja. Najpreprostejša ontologija je lahko zgolj hierarhija objektov v problemskem področju, kompleksnejše ontologije pa vključujejo pravila, ki jih je mogoče uporabiti za sklepanje.

RDF shrani vsako dejstvo kot **trojico**: osebek, predikat, objekt. Osebki in predikati so običajno določeni z identifikatorji IRI, ki so videti kot spletni naslovi. Objekt je lahko identifikator IRI ali navadna vrednost, na primer datum. Naslednje ponazoritvene trojice na primer podajajo datum nastanka in ustvarjalca:

<img src="../../../../translated_images/sl/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Identifikator `example.com` datuma nastanka je zgolj ponazoritven in ne gre za standardiziran izraz. Identifikator ustvarjalca je izraz iz besednjaka Dublin Core.

Trojice RDF so podobne trojicam objekt–atribut–vrednost iz prejšnjega dela lekcije, le da se zanje uporabljajo drugačna poimenovanja. Osebek RDF ima vlogo prejšnjega objekta, predikat vlogo atributa, objekt RDF pa vlogo vrednosti.

V kompleksnejšem primeru, ko želimo določiti seznam ustvarjalcev, lahko uporabimo nekatere podatkovne strukture, določene v RDF.

<img src="../../../../translated_images/sl/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Zgornje diagrame je ustvaril [Dmitry Soshnikov](http://soshnikov.com)

Uspeh iskalnikov in tehnik obdelave naravnega jezika, ki omogočajo pridobivanje strukturiranih podatkov iz besedila, je do neke mere upočasnil napredek pri gradnji semantičnega spleta. Vendar si na nekaterih področjih še vedno močno prizadevajo za vzdrževanje ontologij in baz znanja. Omeniti velja nekaj projektov:

* [WikiData](https://wikidata.org/) je zbirka strojno berljivih baz znanja, povezanih z Wikipedijo. Večina podatkov je pridobljena iz *informativnih okvirjev*, strukturiranih vsebin znotraj strani Wikipedije. Po podatkih Wikidata lahko [poizvedujete](https://query.wikidata.org/) z uporabo jezika SPARQL, posebnega poizvedovalnega jezika za semantični splet. Tukaj je primer poizvedbe, ki prikaže najbolj priljubljene barve oči pri ljudeh:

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

* [DBpedia](https://www.dbpedia.org/) je še en podoben projekt kot WikiData.

> ✅ Če želite preizkusiti gradnjo lastnih ontologij ali odpiranje obstoječih, je na voljo odličen vizualni urejevalnik ontologij z imenom [Protégé](https://protege.stanford.edu/). Prenesite ga ali ga uporabljajte v spletu.

<img src="../../../../translated_images/sl/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Urejevalnik Web Protégé z odprto ontologijo družine Romanov. Posnetek zaslona: Dmitry Soshnikov*

## ✍️ Vaja: družinska ontologija


Oglejte si [zvezek o družinski ontologiji](FamilyOntology.ipynb) za primer uporabe tehnik semantičnega spleta pri sklepanju o družinskih odnosih. Družinsko drevo, predstavljeno v običajnem formatu GEDCOM, bomo združili z ontologijo družinskih odnosov in zgradili graf vseh družinskih odnosov za dani nabor posameznikov.

## Microsoftov konceptni graf

V večini primerov so ontologije skrbno ustvarjene ročno. Vendar pa je mogoče tudi **izluščiti** ontologije iz nestrukturiranih podatkov, na primer iz besedil v naravnem jeziku.

Microsoft Research je izvedel en tak poskus, katerega rezultat je bil [Microsoftov konceptni graf](https://www.microsoft.com/en-us/research/project/probase/) (raziskovalni projekt Probase).

Gre za obsežno zbirko entitet, združenih z uporabo `is-a` odnosa dedovanja. Omogoča odgovarjanje na vprašanja, kot je »Kaj je Microsoft?« – odgovor bi bil na primer »podjetje z verjetnostjo 0,87 in blagovna znamka z verjetnostjo 0,75«.

Prvotni projekt je objavil tudi besedilno datoteko parov entitet, ki jo je mogoče prenesti. Spodnja vaja namesto prvotnega API-ja Microsoft Concept Graph uporablja ConceptNet.

## ✍️ Vaja: konceptni graf

Preizkusite [zvezek o konceptnem grafu](MSConceptGraph.ipynb) in raziščite, kako lahko relacije v ConceptNetu pomagajo razvrstiti članke z novicami v več kategorij.

## Zaključek

Danes se umetna inteligenca pogosto obravnava kot sinonim za *strojno učenje* ali *nevronske mreže*. Vendar ljudje uporabljamo tudi izrecno sklepanje, s čimer se nevronske mreže trenutno še ne spopadajo. Pri resničnih projektih se izrecno sklepanje še vedno uporablja za naloge, pri katerih so potrebne razlage ali možnost nadzorovanega spreminjanja delovanja sistema.

## 🚀 Izziv

V zvezku o družinski ontologiji, ki je povezan s to lekcijo, lahko preizkusite tudi druge družinske odnose. Poskusite odkriti nove povezave med ljudmi v družinskem drevesu.

## [Preverjanje znanja po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Ponovitev in samostojni študij

Na spletu raziščite, na katerih področjih so ljudje poskušali kvantificirati in kodificirati znanje. Oglejte si Bloomovo taksonomijo, nato pa se ozrite v zgodovino in spoznajte, kako so si ljudje prizadevali razumeti svet. Raziščite Linnaejevo delo pri ustvarjanju taksonomije organizmov in si oglejte, kako je Dmitri Mendeleev ustvaril način za opisovanje in razvrščanje kemijskih elementov. Katere druge zanimive primere lahko najdete?

**Naloga**: [Zgradite ontologijo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->