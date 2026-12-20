# Reprezentacija znanja i ekspertni sustavi

![Sažetak sadržaja o simboličkoj umjetnoj inteligenciji](../../../../translated_images/hr/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote izradio [Tomomi Imura](https://twitter.com/girlie_mac)

Potraga za umjetnom inteligencijom temelji se na traženju znanja kako bismo razumjeli svijet na način sličan ljudskom. No kako to postići?

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/3)

U ranim danima umjetne inteligencije bio je popularan pristup odozgo prema dolje za stvaranje inteligentnih sustava (o kojem se raspravljalo u prethodnoj lekciji) Ideja je bila izdvojiti znanje iz ljudi u neki strojno čitljiv oblik, a zatim ga upotrijebiti za automatsko rješavanje problema. Taj se pristup temeljio na dvjema velikim idejama:

* Reprezentacija znanja
* Rasuđivanje

## Reprezentacija znanja

Jedan od važnih pojmova u simboličkoj umjetnoj inteligenciji jest **znanje**. Važno je razlikovati znanje od *informacija* ili *podataka*. Primjerice, može se reći da knjige sadrže znanje jer proučavanjem knjiga možemo postati stručnjaci. Međutim, ono što knjige sadrže zapravo se naziva *podacima*, a čitanjem knjiga i uključivanjem tih podataka u naš model svijeta pretvaramo ih u znanje.

> ✅ **Znanje** nešto je što se nalazi u našoj glavi i predstavlja naše razumijevanje svijeta. Stječe se aktivnim procesom **učenja** kojim se dijelovi informacija koje primamo integriraju u naš aktivni model svijeta.

Najčešće ne definiramo znanje strogo, nego ga povezujemo s drugim srodnim pojmovima pomoću [DIKW piramide](https://en.wikipedia.org/wiki/DIKW_pyramid). Ona sadrži sljedeće pojmove:

* **Podaci** nešto su što je predstavljeno na fizičkom mediju, primjerice pisanim tekstom ili izgovorenim riječima. Podaci postoje neovisno o ljudima i mogu se prenositi među ljudima.
* **Informacije** način su na koji tumačimo podatke u svojoj glavi. Primjerice, kad čujemo riječ *računalo*, razumijemo što ona znači.
* **Znanje** informacije su integrirane u naš model svijeta. Primjerice, kad naučimo što je računalo, počinjemo stvarati predodžbe o tome kako radi, koliko košta i za što se može upotrebljavati. Ta mreža međusobno povezanih pojmova čini naše znanje.
* **Mudrost** još je jedna razina našeg razumijevanja svijeta i predstavlja *metaznanje*, npr. neku predodžbu o tome kako i kada treba upotrijebiti znanje.

<img src="../../../../translated_images/hr/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Slika [s Wikipedije](https://commons.wikimedia.org/w/index.php?curid=37705247), autor Longlivetheux – vlastiti rad, CC BY-SA 4.0*

Dakle, problem **reprezentacije znanja** jest pronaći učinkovit način za predstavljanje znanja u računalu u obliku podataka kako bi se moglo automatski upotrebljavati. To se može prikazati kao spektar:

![Spektar reprezentacije znanja](../../../../translated_images/hr/knowledge-spectrum.b60df631852c0217.webp)

> Slika autora [Dmitryja Soshnikova](http://soshnikov.com)

* S lijeve su strane vrlo jednostavne vrste reprezentacija znanja koje računala mogu učinkovito upotrebljavati. Najjednostavnija je algoritamska reprezentacija, u kojoj je znanje predstavljeno računalnim programom. Međutim, to nije najbolji način za predstavljanje znanja jer nije fleksibilan. Znanje u našoj glavi često nije algoritamsko.
* S desne su strane reprezentacije poput prirodnog teksta. One su najsnažnije, ali se ne mogu upotrebljavati za automatsko zaključivanje.

> ✅ Razmislite trenutak o tome kako u glavi predstavljate znanje i pretvarate ga u bilješke. Postoji li neki format koji vam pomaže da ga zapamtite?

## Klasifikacija računalnih reprezentacija znanja

Različite metode računalne reprezentacije znanja možemo klasificirati u sljedeće kategorije:

* **Mrežne reprezentacije** temelje se na činjenici da u glavi imamo mrežu međusobno povezanih pojmova. Možemo pokušati prikazati iste mreže kao graf u računalu – takozvanu **semantičku mrežu**.

1. **Trojke objekt–atribut–vrijednost** ili **parove atribut–vrijednost**. Budući da se graf u računalu može prikazati kao popis čvorova i bridova, semantičku mrežu možemo prikazati popisom trojki koje sadržavaju objekte, atribute i vrijednosti. Primjerice, možemo sastaviti sljedeće trojke o programskim jezicima:

Objekt | Atribut | Vrijednost
-------|-----------|------
Python | jest | dinamički tipiziran jezik
Python | izumio | Guido van Rossum
Python | sintaksa bloka | uvlačenje
dinamički tipiziran jezik | povezuje | tipove s vrijednostima tijekom izvođenja

> ✅ Razmislite o tome kako se trojke mogu upotrijebiti za predstavljanje drugih vrsta znanja.

2. **Hijerarhijske reprezentacije** naglašavaju činjenicu da u glavi često stvaramo hijerarhiju objekata. Primjerice, znamo da je kanarinac ptica i da sve ptice imaju krila. Također znamo otprilike koje je boje kanarinac i kojom brzinom leti.

   - **Reprezentacija okvirima** temelji se na predstavljanju svakog objekta ili klase objekata kao **okvira** koji sadrži **utore**. Utori mogu imati zadane vrijednosti, ograničenja vrijednosti ili pohranjene postupke koji se mogu pozvati da bi se dobila vrijednost utora. Svi okviri tvore hijerarhiju sličnu hijerarhiji objekata u objektno orijentiranim programskim jezicima.
   - **Scenariji** posebna su vrsta okvira koji predstavljaju složene situacije koje se mogu odvijati tijekom vremena.

**Python**

Utor | Vrijednost | Zadana vrijednost | Raspon |
-----|-------|---------------|----------|
Naziv | Python | | |
Vrsta je | dinamički tipiziran jezik | | |
Zapis varijabli | | CamelCase | |
Duljina programa | | | 5–5000 redaka |
Sintaksa bloka | Uvlačenje | | |

3. **Proceduralne reprezentacije** temelje se na predstavljanju znanja popisom radnji koje se mogu izvršiti kad nastupi određeni uvjet.
   - Produkcijska pravila su iskazi oblika ako–onda koji nam omogućuju izvođenje zaključaka. Primjerice, jednostavno pravilo moglo bi glasiti **AKO** životinja ima perje **ONDA** razvrstaj je kao pticu. Pravila u stvarnom svijetu obično imaju iznimke, pa ih stručnjaci trebaju pregledati prije nego što se sustav počne oslanjati na njih.
   - Algoritmi se mogu smatrati još jednim oblikom proceduralne reprezentacije, iako se gotovo nikad ne upotrebljavaju izravno u sustavima temeljenima na znanju.

4. **Logika** Aristotel ju je izvorno predložio kao način predstavljanja univerzalnog ljudskog znanja.
   - Predikatna logika kao matematička teorija previše je bogata da bi bila izračunljiva, pa se obično upotrebljava njezin podskup, primjerice Hornove klauzule koje se koriste u Prologu.
   - Opisna logika skupina je logičkih sustava koji se upotrebljavaju za predstavljanje i zaključivanje o hijerarhijama objekata i distribuiranim reprezentacijama znanja, kao što je *semantički web*.

## Ekspertni sustavi

Jedan od ranih uspjeha simboličke umjetne inteligencije bili su takozvani **ekspertni sustavi** – računalni sustavi osmišljeni tako da djeluju kao stručnjaci u nekom ograničenom problemskom području. Temeljili su se na **bazi znanja** izvučenoj od jednog ili više ljudskih stručnjaka, a sadržavali su i **mehanizam zaključivanja** koji je na temelju nje provodio određeno zaključivanje.

![Arhitektura čovjeka](../../../../translated_images/hr/arch-human.5d4d35f1bba3ab1c.webp) | ![Sustav temeljen na znanju](../../../../translated_images/hr/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Pojednostavljena struktura ljudskog živčanog sustava | Arhitektura sustava temeljenog na znanju

Ekspertni sustavi izgrađeni su poput ljudskog sustava rasuđivanja, koji sadrži **kratkoročno pamćenje** i **dugoročno pamćenje**. Slično tome, u sustavima temeljenima na znanju razlikujemo sljedeće komponente:

* **Radna memorija problema**: sadrži znanje o problemu koji se trenutačno rješava, tj. o temperaturi ili krvnom tlaku pacijenta, ima li upalu i slično. To se znanje naziva i **statičkim znanjem**, jer sadržava snimku onoga što trenutačno znamo o problemu – takozvano *stanje problema*.
* **Baza znanja**: predstavlja dugoročno znanje o problemskom području. Ručno se izdvaja od ljudskih stručnjaka i ne mijenja se od jednog savjetovanja do drugog. Budući da nam omogućuje prijelaz iz jednog stanja problema u drugo, naziva se i **dinamičkim znanjem**.
* **Mehanizam zaključivanja**: koordinira cijeli postupak pretraživanja prostora stanja problema i po potrebi postavlja pitanja korisniku. Odgovoran je i za pronalaženje odgovarajućih pravila koja se primjenjuju na svako stanje.

Kao primjer razmotrimo sljedeći ekspertni sustav za određivanje životinje na temelju njezinih fizičkih karakteristika:

![AND-OR stablo](../../../../translated_images/hr/AND-OR-Tree.5592d2c70187f283.webp)

> Slika autora [Dmitryja Soshnikova](http://soshnikov.com)

Ovaj se dijagram naziva **AND-OR stablo**, i grafički prikazuje skup produkcijskih pravila. Crtanje stabla korisno je na početku izdvajanja znanja od stručnjaka. Za prikaz znanja u računalu praktičnije je upotrijebiti pravila:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Možete primijetiti da su svaki uvjet na lijevoj strani pravila i radnja u biti trojke objekt–atribut–vrijednost (OAV) . **Radna memorija** sadrži skup trojki OAV koje odgovaraju problemu koji se trenutačno rješava. Mehanizam **pravila** traži pravila čiji su uvjeti zadovoljeni i primjenjuje ih dodajući još jednu trojku u radnu memoriju.

> ✅ Nacrtajte vlastito AND-OR stablo za temu koja vas zanima!

### Naprijed i unatrag zaključivanje

Gore opisani postupak naziva se **zaključivanje unaprijed**. Počinje s početnim podacima o problemu koji su dostupni u radnoj memoriji, a zatim izvršava sljedeću petlju zaključivanja:

1. Ako se ciljni atribut nalazi u radnoj memoriji, zaustavite se i navedite rezultat
2. Potražite sva pravila čiji je uvjet trenutačno zadovoljen – time dobivate **skup sukoba** pravila.
3. Provedite **razrješavanje sukoba** – odaberite jedno pravilo koje će se izvršiti u ovom koraku. Postoje različite strategije razrješavanja sukoba:
   - Odaberite prvo primjenjivo pravilo u bazi znanja
   - Odaberite nasumično pravilo
   - Odaberite *specifičnije* pravilo, tj. ono koje zadovoljava najviše uvjeta na „lijevoj strani” (LHS)
4. Primijenite odabrano pravilo i umetnite novu stavku znanja u stanje problema
5. Ponovite postupak od 1. koraka.

Međutim, u nekim slučajevima možda želimo započeti bez ikakvog znanja o problemu i postavljati pitanja koja će nam pomoći da dođemo do zaključka. Primjerice, pri postavljanju medicinske dijagnoze obično ne provodimo sve medicinske pretrage unaprijed, prije nego što počnemo dijagnosticirati pacijenta. Umjesto toga, želimo obavljati pretrage kad je potrebno donijeti odluku.

Taj se postupak može modelirati pomoću **zaključivanja unatrag**. Njime upravlja **cilj** – vrijednost atributa koju želimo pronaći:

1. Odaberite sva pravila koja nam mogu dati vrijednost cilja (tj. ona kojima je cilj na RHS-u („desnoj strani”)) – skup sukoba
1. Ako za taj atribut nema pravila ili postoji pravilo koje kaže da vrijednost trebamo zatražiti od korisnika, zatražite je; u suprotnom:
1. Upotrijebite strategiju razrješavanja sukoba da biste odabrali jedno pravilo koje ćemo uzeti kao *hipotezu* – pokušat ćemo je dokazati
1. Ponavljajte postupak za sve atribute na LHS-u pravila i pokušajte ih dokazati kao ciljeve
1. Ako postupak u bilo kojem trenutku ne uspije, upotrijebite drugo pravilo iz 3. koraka.

> ✅ U kojim je situacijama prikladnije zaključivanje unaprijed? A kada zaključivanje unatrag?

### Implementacija ekspertnih sustava

Ekspertni sustavi mogu se implementirati različitim alatima:

* Izravnim programiranjem u nekom programskom jeziku visoke razine. To nije najbolja ideja jer je glavna prednost sustava temeljenog na znanju to što su znanje i zaključivanje odvojeni, a stručnjak za problemsko područje trebao bi moći pisati pravila bez poznavanja pojedinosti postupka zaključivanja
* Upotrebom **ljuske ekspertnog sustava**, odnosno sustava posebno osmišljenog za unos znanja pomoću nekog jezika za reprezentaciju znanja.

## ✍️ Vježba: zaključivanje o životinjama

Pogledajte [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) za primjer implementacije ekspertnog sustava koji zaključuje unaprijed i unatrag.

> **Napomena**: Ovaj je primjer prilično jednostavan i samo daje predodžbu o tome kako izgleda ekspertni sustav. Kad počnete stvarati takav sustav, primijetit ćete da pokazuje „inteligentno” *ponašanje* tek kad dosegnete određeni broj pravila, otprilike 200 ili više. U nekom trenutku pravila postanu previše složena da biste ih sve mogli imati na umu, pa se možete početi pitati zašto sustav donosi određene odluke. Međutim, važna je značajka sustava temeljenih na znanju to što uvijek možete *objasniti* točno kako je donesena bilo koja odluka.

## Ontologije i semantički web

Krajem 20. stoljeća pokrenuta je inicijativa za upotrebu reprezentacije znanja radi označavanja internetskih resursa, kako bi se mogli pronaći resursi koji odgovaraju vrlo specifičnim upitima. Ta se inicijativa nazvala **semantički web**, i oslanjala se na nekoliko pojmova:

- Posebna reprezentacija znanja utemeljena na **[opisnim logikama](https://en.wikipedia.org/wiki/Description_logic)** (DL). Slična je reprezentaciji znanja okvirima jer gradi hijerarhiju objekata sa svojstvima, ali ima formalnu logičku semantiku i zaključivanje. Postoji čitava porodica DL-ova koji uspostavljaju ravnotežu između izražajne snage i algoritamske složenosti zaključivanja.
- Distribuirana reprezentacija znanja, u kojoj su svi pojmovi predstavljeni globalnim identifikatorom zvanim IRI, što omogućuje stvaranje hijerarhija znanja koje se protežu internetom.
- Obitelj standarda za opis znanja: RDF (Okvir za opisivanje resursa), RDFS (Shema RDF-a)i OWL (Jezik web-ontologija). RDF se može zapisati u nekoliko tekstualnih formata, kao što su Turtle i RDF/XML, pa nije ograničen na XML.

Temeljni pojam semantičkog weba jest pojam **ontologije**. Odnosi se na izričitu specifikaciju problemske domene pomoću formalnog prikaza znanja. Najjednostavnija ontologija može biti samo hijerarhija objekata u problemskoj domeni, dok složenije ontologije uključuju pravila koja se mogu upotrijebiti za zaključivanje.

RDF pohranjuje svaku činjenicu kao **trojku**: subjekt, predikat, objekt. Subjekti i predikati obično se identificiraju URI-jima, koji nalikuju web-adresama. Objekt može biti URI ili obična vrijednost, kao što je datum. Primjerice, ove ilustrativne trojke navode datum stvaranja i autora:

<img src="../../../../translated_images/hr/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Vrijednost `example.com` za datum stvaranja služi samo kao ilustracija, a nije standardizirani pojam. Identifikator autora izraz je iz vokabulara Dublin Core.

RDF trojke nalikuju trojkama objekt-svojstvo-vrijednost iz ranijeg dijela ove lekcije, ali se nazivi razlikuju. RDF subjekt ima ulogu ranijeg objekta, predikat ima ulogu svojstva, a RDF objekt ima ulogu vrijednosti.

U složenijem slučaju, ako želimo definirati popis autora, možemo upotrijebiti neke strukture podataka definirane u RDF-u.

<img src="../../../../translated_images/hr/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Dijagrame iznad izradio je [Dmitry Soshnikov](http://soshnikov.com)

Napredak u izgradnji semantičkog weba donekle je usporen uspjehom tražilica i tehnika obrade prirodnog jezika, koje omogućuju izdvajanje strukturiranih podataka iz teksta. Ipak, u nekim se područjima i dalje ulažu znatni napori u održavanje ontologija i baza znanja. Vrijedi istaknuti nekoliko projekata:

* [WikiData](https://wikidata.org/) zbirka je strojno čitljivih baza znanja povezanih s Wikipedijom. Većina podataka izvučena je iz Wikipedije *informativnih okvira*, dijelova strukturiranog sadržaja na stranicama Wikipedije. Možete [postavljati upite](https://query.wikidata.org/) nad Wikidatom jezikom SPARQL, posebnim jezikom za postavljanje upita semantičkom webu. Evo primjera upita koji prikazuje najpopularnije boje očiju među ljudima:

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

* [DBpedia](https://www.dbpedia.org/) još je jedan sličan projekt kao WikiData.

> ✅ Ako želite eksperimentirati s izradom vlastitih ontologija ili otvaranjem postojećih, postoji izvrstan vizualni uređivač ontologija pod nazivom [Protégé](https://protege.stanford.edu/). Preuzmite ga ili ga upotrijebite na mreži.

<img src="../../../../translated_images/hr/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Uređivač Web Protégé otvoren s ontologijom obitelji Romanov. Snimka zaslona: Dmitry Soshnikov*

## ✍️ Vježba: ontologija obitelji


Pogledajte [bilježnicu o ontologiji obitelji](FamilyOntology.ipynb) za primjer primjene tehnika semantičkog weba na zaključivanje o obiteljskim odnosima. Uzet ćemo obiteljsko stablo prikazano u uobičajenom formatu GEDCOM i ontologiju obiteljskih odnosa te izraditi graf svih obiteljskih odnosa za zadani skup pojedinaca.

## Microsoft Concept Graph

U većini slučajeva ontologije se pažljivo izrađuju ručno. No moguće je i **izvoditi** ontologije iz nestrukturiranih podataka, primjerice iz tekstova na prirodnom jeziku.

Jedan takav pokušaj provela je istraživačka organizacija Microsoft Research, a rezultat je bio [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (istraživački projekt Probase).

Riječ je o velikoj zbirci entiteta grupiranih na temelju njihova `is-a` odnosa nasljeđivanja. Omogućuje odgovaranje na pitanja poput „Što je Microsoft?” – odgovor bi mogao glasiti „tvrtka s vjerojatnošću 0,87 i robna marka s vjerojatnošću 0,75”.

U izvornom projektu objavljena je i tekstna datoteka parova entiteta za preuzimanje. Vježba u nastavku koristi ConceptNet, a ne izvorni API Microsoft Concept Grapha.

## ✍️ Vježba: graf pojmova

Isprobajte [bilježnicu s grafom pojmova](MSConceptGraph.ipynb) kako biste istražili na koji način odnosi u ConceptNetu mogu pomoći u razvrstavanju novinskih članaka u nekoliko kategorija.

## Zaključak

Danas se umjetna inteligencija često smatra sinonimom za *strojno učenje* ili *neuronske mreže*. Međutim, ljudi su sposobni i za eksplicitno zaključivanje, čime se neuronske mreže trenutačno ne bave. U stvarnim se projektima eksplicitno zaključivanje i dalje primjenjuje za zadatke koji zahtijevaju objašnjenja ili mogućnost kontrolirane izmjene ponašanja sustava.

## 🚀 Izazov

U bilježnici o ontologiji obitelji povezanoj s ovom lekcijom možete eksperimentirati s drugim obiteljskim odnosima. Pokušajte otkriti nove veze među osobama u obiteljskom stablu.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Ponavljanje i samostalno učenje

Istražite na internetu područja u kojima su ljudi pokušali kvantificirati i kodificirati znanje. Pogledajte Bloomovu taksonomiju i zavirite u povijest kako biste saznali na koje su načine ljudi pokušavali razumjeti svoj svijet. Istražite Linnaeusov rad na stvaranju taksonomije organizama i proučite kako je Dmitri Mendeleev osmislio način opisivanja i grupiranja kemijskih elemenata. Koje još zanimljive primjere možete pronaći?

**Zadatak**: [Izradite ontologiju](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->