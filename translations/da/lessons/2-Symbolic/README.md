# Vidensrepræsentation og ekspertsystemer

![Oversigt over indholdet om symbolsk AI](../../../../translated_images/da/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote af [Tomomi Imura](https://twitter.com/girlie_mac)

Jagten på kunstig intelligens bygger på en søgen efter viden, så man kan forstå verden på samme måde som mennesker. Men hvordan griber man det an?

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/3)

I AI's tidlige dage var den top-down-tilgang til at skabe intelligente systemer (omtalt i den foregående lektion) populær. Idéen var at udtrække viden fra mennesker i en form, der kunne læses af maskiner, og derefter bruge den til automatisk at løse problemer. Denne tilgang byggede på to store idéer:

* Vidensrepræsentation
* Ræsonnement

## Vidensrepræsentation

Et af de vigtige begreber inden for symbolsk AI er **viden**. Det er vigtigt at skelne viden fra *information* eller *data*. Man kan for eksempel sige, at bøger indeholder viden, fordi man kan studere bøger og blive ekspert. Men det, bøger indeholder, kaldes faktisk *data*, og ved at læse bøger og integrere disse data i vores verdensmodel omdanner vi dem til viden.

> ✅ **Viden** er noget, der findes i vores hoveder og repræsenterer vores forståelse af verden. Den opnås gennem en aktiv **lærings** proces, der integrerer de informationer, vi modtager, i vores aktive model af verden.

Oftest definerer vi ikke viden strengt, men relaterer den til andre beslægtede begreber ved hjælp af [DIKW-pyramiden](https://en.wikipedia.org/wiki/DIKW_pyramid). Den indeholder følgende begreber:

* **Data** er noget, der er repræsenteret på fysiske medier, såsom skrevet tekst eller talte ord. Data eksisterer uafhængigt af mennesker og kan overføres mellem dem.
* **Information** er den måde, vi fortolker data på i vores hoveder. Når vi for eksempel hører ordet *computer*, har vi en vis forståelse af, hvad det er.
* **Viden** er information, der er blevet integreret i vores verdensmodel. Når vi for eksempel først har lært, hvad en computer er, begynder vi at danne os idéer om, hvordan den fungerer, hvor meget den koster, og hvad den kan bruges til. Dette netværk af indbyrdes forbundne begreber udgør vores viden.
* **Visdom** er endnu et niveau af vores forståelse af verden, og repræsenterer *metaviden*, f.eks. en forestilling om, hvordan og hvornår viden bør bruges.

<img src="../../../../translated_images/da/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Billede [fra Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), af Longlivetheux – eget arbejde, CC BY-SA 4.0*

Problemet med **vidensrepræsentation** er altså at finde en effektiv måde at repræsentere viden på i en computer som data, så den kan bruges automatisk. Det kan ses som et spektrum:

![Spektrum for vidensrepræsentation](../../../../translated_images/da/knowledge-spectrum.b60df631852c0217.webp)

> Billede af [Dmitry Soshnikov](http://soshnikov.com)

* Til venstre findes meget enkle former for vidensrepræsentation, som computere effektivt kan bruge. Den enkleste er algoritmisk, hvor viden repræsenteres af et computerprogram. Det er dog ikke den bedste måde at repræsentere viden på, fordi den ikke er fleksibel. Viden i vores hoveder er ofte ikke-algoritmisk.
* Til højre findes repræsentationer som naturligt sprog. Det er den mest udtryksfulde form, men den kan ikke bruges til automatisk ræsonnement.

> ✅ Tænk et øjeblik over, hvordan du repræsenterer viden i dit hoved og omsætter den til noter. Er der et bestemt format, der hjælper dig med at huske stoffet?

## Klassificering af computerbaserede vidensrepræsentationer

Vi kan inddele forskellige metoder til computerbaseret vidensrepræsentation i følgende kategorier:

* **Netværksrepræsentationer** bygger på, at vi har et netværk af indbyrdes forbundne begreber i vores hoveder. Vi kan forsøge at gengive de samme netværk som en graf i en computer – et såkaldt **semantisk netværk**.

1. **Objekt-attribut-værdi-tripler** eller **attribut-værdi-par**. Da en graf kan repræsenteres i en computer som en liste over knuder og kanter, kan vi repræsentere et semantisk netværk med en liste over tripler, der indeholder objekter, attributter og værdier. Vi kan for eksempel opbygge følgende tripler om programmeringssprog:

Objekt | Attribut | Værdi
-------|-----------|------
Python | er | dynamisk typet sprog
Python | opfundet af | Guido van Rossum
Python | bloksyntaks | indrykning
dynamisk typet sprog | forbinder | typer med værdier under kørsel

> ✅ Tænk over, hvordan tripler kan bruges til at repræsentere andre typer viden.

2. **Hierarkiske repræsentationer** fremhæver, at vi ofte danner et hierarki af objekter i vores hoveder. Vi ved for eksempel, at en kanariefugl er en fugl, og at alle fugle har vinger. Vi har også en idé om, hvilken farve en kanariefugl normalt har, og hvor hurtigt den flyver.

   - **Rammerepræsentation** bygger på at repræsentere hvert objekt eller hver klasse af objekter som en **ramme** der indeholder **pladser**. Pladser kan have mulige standardværdier, værdibegrænsninger eller lagrede procedurer, der kan kaldes for at hente værdien af en plads. Alle rammer indgår i et hierarki, der minder om et objekthierarki i objektorienterede programmeringssprog.
   - **Scenarier** er særlige typer rammer, der repræsenterer komplekse situationer, som kan udfolde sig over tid.

**Python**

Plads | Værdi | Standardværdi | Interval |
-----|-------|---------------|----------|
Navn | Python | | |
Er-en | Dynamisk typet sprog | | |
Variabelnavnets store og små bogstaver | | CamelCase | |
Programlængde | | | 5-5000 linjer |
Bloksyntaks | Indrykning | | |

3. **Procedurelle repræsentationer** bygger på at repræsentere viden som en liste over handlinger, der kan udføres, når en bestemt betingelse indtræffer.
   - Produktionsregler er hvis-så-udsagn, der gør det muligt at drage konklusioner. En tænkt regel kunne for eksempel sige **HVIS** et dyr har fjer **SÅ** klassificér det som en fugl. Regler i den virkelige verden har som regel undtagelser, så eksperter skal gennemgå dem, før et system baserer sig på dem.
   - Algoritmer kan betragtes som en anden form for procedurel repræsentation, selvom de næsten aldrig bruges direkte i vidensbaserede systemer.

4. **Logik** blev oprindeligt foreslået af Aristoteles som en måde at repræsentere universel menneskelig viden på.
   - Prædikatlogik er som matematisk teori for udtryksfuld til at kunne beregnes, så man bruger normalt en delmængde af den, såsom Horn-klausuler, der bruges i Prolog.
   - Beskrivelseslogik er en familie af logiske systemer, der bruges til at repræsentere og ræsonnere om objekthierarkier og distribuerede vidensrepræsentationer såsom *det semantiske web*.

## Ekspertsystemer

En af de tidlige succeser inden for symbolsk AI var de såkaldte **ekspertsystemer** – computersystemer, der var designet til at fungere som eksperter inden for et afgrænset problemområde. De byggede på en **vidensbase** udtrukket fra en eller flere menneskelige eksperter, og de indeholdt en **inferensmotor** der foretog ræsonnementer på grundlag af den.

![Menneskelig arkitektur](../../../../translated_images/da/arch-human.5d4d35f1bba3ab1c.webp) | ![Vidensbaseret system](../../../../translated_images/da/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Forenklet struktur af et menneskeligt nervesystem | Arkitektur for et vidensbaseret system

Ekspertsystemer er bygget som det menneskelige ræsonnementssystem, der indeholder **korttidshukommelse** og **langtidshukommelse**. På tilsvarende vis skelner vi mellem følgende komponenter i vidensbaserede systemer:

* **Problemlager**: indeholder viden om det problem, der aktuelt løses, dvs. patientens temperatur eller blodtryk, om vedkommende har en betændelsestilstand eller ej osv. Denne viden kaldes også **statisk viden**, fordi den indeholder et øjebliksbillede af det, vi aktuelt ved om problemet – den såkaldte *problemtilstand*.
* **Vidensbase**: repræsenterer langsigtet viden om et problemområde. Den udtrækkes manuelt fra menneskelige eksperter og ændres ikke fra konsultation til konsultation. Fordi den gør det muligt at navigere fra én problemtilstand til en anden, kaldes den også **dynamisk viden**.
* **Inferensmotor**: styrer hele processen med at søge i problemets tilstandsrum og stille brugeren spørgsmål, når det er nødvendigt. Den er også ansvarlig for at finde de rette regler, der skal anvendes på hver tilstand.

Lad os som eksempel se på følgende ekspertsystem, der bestemmer et dyrs art ud fra dets fysiske kendetegn:

![AND-OR-træ](../../../../translated_images/da/AND-OR-Tree.5592d2c70187f283.webp)

> Billede af [Dmitry Soshnikov](http://soshnikov.com)

Dette diagram kaldes et **AND-OR-træ**, og er en grafisk repræsentation af et sæt produktionsregler. Det er nyttigt at tegne et træ i begyndelsen af processen med at udtrække viden fra eksperten. For at repræsentere viden i computeren er det mere praktisk at bruge regler:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Du kan bemærke, at hver betingelse på regelens venstre side og handlingen i bund og grund er objekt-attribut-værdi- (OAV) tripler. **Arbejdshukommelsen** indeholder det sæt OAV-tripler, der svarer til det problem, der aktuelt løses. En **regelmotor** leder efter regler, hvor betingelsen er opfyldt, og anvender dem ved at føje endnu en tripel til arbejdshukommelsen.

> ✅ Tegn dit eget AND-OR-træ om et emne, du kan lide!

### Fremadrettet vs. bagudrettet inferens

Processen beskrevet ovenfor kaldes **fremadrettet inferens**. Den begynder med nogle indledende data om problemet i arbejdshukommelsen og udfører derefter følgende ræsonnementsforløb:

1. Hvis målattributten findes i arbejdshukommelsen, så stop og giv resultatet
2. Find alle regler, hvis betingelse aktuelt er opfyldt – udtræk **konfliktmængden** af regler.
3. Udfør **konfliktløsning** – vælg én regel, der skal udføres i dette trin. Der kan være forskellige strategier til konfliktløsning:
   - Vælg den første anvendelige regel i vidensbasen
   - Vælg en tilfældig regel
   - Vælg en *mere specifik* regel, dvs. den, der opfylder flest betingelser på »venstre side« (LHS)
4. Anvend den valgte regel, og indsæt et nyt stykke viden i problemtilstanden
5. Gentag fra trin 1.

I nogle tilfælde vil vi dog gerne begynde uden nogen viden om problemet og stille spørgsmål, der hjælper os frem til en konklusion. Når vi for eksempel stiller en medicinsk diagnose, udfører vi normalt ikke alle medicinske analyser på forhånd, før vi begynder at diagnosticere patienten. Vi vil hellere udføre analyser, når en beslutning skal træffes.

Denne proces kan modelleres ved hjælp af **bagudrettet inferens**. Den styres af **målet** – attributværdien, som vi forsøger at finde:

1. Vælg alle regler, der kan give os værdien af et mål (dvs. med målet på RHS (»højre side«)) – en konfliktmængde
1. Hvis der ikke findes regler for denne attribut, eller hvis en regel siger, at vi skal spørge brugeren om værdien, så spørg efter den. Ellers:
1. Brug konfliktløsningsstrategien til at vælge én regel, som vi vil bruge som *hypotese* – vi vil forsøge at bevise den
1. Gentag processen rekursivt for alle attributter i reglens LHS, og forsøg at bevise dem som mål
1. Hvis processen mislykkes på noget tidspunkt, så brug en anden regel i trin 3.

> ✅ I hvilke situationer er fremadrettet inferens mest hensigtsmæssig? Hvad med bagudrettet inferens?

### Implementering af ekspertsystemer

Ekspertsystemer kan implementeres ved hjælp af forskellige værktøjer:

* Programmering direkte i et programmeringssprog på højt niveau. Det er ikke den bedste idé, fordi den største fordel ved et vidensbaseret system er, at viden er adskilt fra inferens, og en ekspert inden for problemområdet bør potentielt kunne skrive regler uden at forstå detaljerne i inferensprocessen
* Brug af en **skal til ekspertsystemer**, dvs. et system, der er særligt udviklet til at blive forsynet med viden ved hjælp af et vidensrepræsentationssprog.

## ✍️ Øvelse: Inferens om dyr

Se [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) for et eksempel på implementering af et ekspertsystem med fremadrettet og bagudrettet inferens.

> **Bemærk**: Dette eksempel er ret enkelt og giver kun en idé om, hvordan et ekspertsystem ser ud. Når du først begynder at skabe et sådant system, vil du først opleve en vis *intelligent* adfærd, når du når op på et vist antal regler, omkring 200 eller flere. På et tidspunkt bliver reglerne for komplekse til, at man kan holde dem alle i hovedet, og så begynder man måske at spekulere på, hvorfor systemet træffer bestemte beslutninger. En vigtig egenskab ved vidensbaserede systemer er dog, at du altid kan *forklare* præcis, hvordan enhver beslutning blev truffet.

## Ontologier og det semantiske web

I slutningen af det 20. århundrede var der et initiativ om at bruge vidensrepræsentation til at annotere internetressourcer, så det blev muligt at finde ressourcer, der svarede til meget specifikke forespørgsler. Dette initiativ blev kaldt **det semantiske web**, og byggede på flere begreber:

- En særlig vidensrepræsentation baseret på **[beskrivelseslogik](https://en.wikipedia.org/wiki/Description_logic)** (DL). Den minder om rammerepræsentation af viden, fordi den opbygger et hierarki af objekter med egenskaber, men den har formel logisk semantik og inferens. Der findes en hel familie af DL'er, som afvejer udtrykskraft mod inferensens algoritmiske kompleksitet.
- Distribueret vidensrepræsentation, hvor alle begreber repræsenteres med en global identifikator kaldet en IRI, så det er muligt at oprette videnshierarkier, der strækker sig over hele internettet.
- En familie af standarder til beskrivelse af viden: RDF (Ressourcebeskrivelsesrammeværk), RDFS (RDF-skema), og OWL (Webontologisprog). RDF kan skrives i flere tekstformater, f.eks. Turtle og RDF/XML, så det er ikke begrænset til XML.

Et kernebegreb i det semantiske web er begrebet **ontologi**. Det henviser til en eksplicit specifikation af et problemområde ved hjælp af en formel vidensrepræsentation. Den enkleste ontologi kan blot være et hierarki af objekter inden for et problemområde, men mere komplekse ontologier omfatter regler, der kan bruges til inferens.

RDF gemmer hvert faktum som en **tripel**: : subjekt, prædikat, objekt. Subjekter og prædikater identificeres normalt ved hjælp af IRI'er, som ligner webadresser. Objektet kan være en IRI eller en almindelig værdi, f.eks. en dato. Disse illustrative tripler angiver f.eks. en oprettelsesdato og en skaber:

<img src="../../../../translated_images/da/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Identifikatoren `example.com` er illustrativ og ikke et standardiseret begreb. Skaberidentifikatoren er et begreb fra Dublin Core-vokabularet.

RDF-tripler minder om objekt-attribut-værdi-tripletterne tidligere i denne lektion, men bruger andre navne. RDF-subjektet svarer til det tidligere objekt, prædikatet svarer til attributten, og RDF-objektet svarer til værdien.

I et mere komplekst tilfælde, hvor vi vil definere en liste over skabere, kan vi bruge nogle datastrukturer, der er defineret i RDF.

<img src="../../../../translated_images/da/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Diagrammerne ovenfor er lavet af [Dmitry Soshnikov](http://soshnikov.com)

Udviklingen af det semantiske web blev til en vis grad bremset af søgemaskinernes og teknikkerne til naturlig sprogbehandlings succes, fordi de gør det muligt at udtrække strukturerede data fra tekst. Der er dog stadig en betydelig indsats for at vedligeholde ontologier og vidensbaser inden for visse områder. Her er nogle projekter, der er værd at bemærke:

* [WikiData](https://wikidata.org/) er en samling maskinlæsbare vidensbaser, der er knyttet til Wikipedia. De fleste data er udtrukket fra Wikipedia *infobokse*, stykker struktureret indhold på Wikipedia-sider. Du kan [forespørge i](https://query.wikidata.org/) Wikidata med SPARQL, et særligt forespørgselssprog til det semantiske web. Her er et eksempel på en forespørgsel, der viser de mest populære øjenfarver blandt mennesker:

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

* [DBpedia](https://www.dbpedia.org/) er et andet projekt, der minder om WikiData.

> ✅ Hvis du vil eksperimentere med at bygge dine egne ontologier eller åbne eksisterende, findes der et fremragende visuelt ontologiredigeringsværktøj, der hedder [Protégé](https://protege.stanford.edu/). Download det, eller brug det online.

<img src="../../../../translated_images/da/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web Protégé-redigeringsværktøjet åbent med Romanov-familiens ontologi. Skærmbillede af Dmitry Soshnikov*

## ✍️ Øvelse: En familieontologi


Se [notesbogen om familieontologi](FamilyOntology.ipynb) for at se et eksempel på brug af teknikker fra det semantiske web til at ræsonnere om familierelationer. Vi tager et stamtræ repræsenteret i det almindelige GEDCOM-format og en ontologi over familierelationer og bygger en graf over alle familierelationer for et givet sæt personer.

## Microsofts konceptgraf

I de fleste tilfælde oprettes ontologier omhyggeligt i hånden. Det er dog også muligt at **udvinde** ontologier fra ustrukturerede data, f.eks. fra naturlige sprogte tekster.

Et sådant forsøg blev gjort af Microsoft Research og resulterede i [Microsofts konceptgraf](https://www.microsoft.com/en-us/research/project/probase/) (forskningsprojektet Probase).

Det er en stor samling entiteter, der er grupperet ved hjælp af `is-a` arverelationer. Den gør det muligt at besvare spørgsmål som "Hvad er Microsoft?" – svaret kunne være noget i retning af "en virksomhed med sandsynligheden 0,87 og et brand med sandsynligheden 0,75".

Det oprindelige projekt offentliggjorde også en tekstfil med entitetspar, som kunne downloades. Øvelsen nedenfor bruger ConceptNet i stedet for den oprindelige Microsoft Concept Graph-API.

## ✍️ Øvelse: En konceptgraf

Prøv [notesbogen om konceptgrafer](MSConceptGraph.ipynb) for at undersøge, hvordan ConceptNet-relationer kan hjælpe med at gruppere nyhedsartikler i flere kategorier.

## Konklusion

I dag betragtes AI ofte som et synonym for *maskinlæring* eller *neurale netværk*. Men mennesker udviser også eksplicit ræsonnement, hvilket er noget, neurale netværk i øjeblikket ikke håndterer. I virkelige projekter bruges eksplicit ræsonnement stadig til at udføre opgaver, der kræver forklaringer, eller hvor systemets adfærd skal kunne ændres på en kontrolleret måde.

## 🚀 Udfordring

I notesbogen om familieontologi, der hører til denne lektion, kan du eksperimentere med andre familierelationer. Prøv at finde nye forbindelser mellem personer i stamtræet.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Gennemgang og selvstudium

Undersøg på internettet, på hvilke områder mennesker har forsøgt at kvantificere og kodificere viden. Se nærmere på Blooms taksonomi, og gå tilbage i historien for at lære, hvordan mennesker har forsøgt at forstå deres verden. Undersøg Linnés arbejde med at skabe en taksonomi over organismer, og se, hvordan Dmitri Mendelejev skabte en metode til at beskrive og gruppere grundstofferne. Hvilke andre interessante eksempler kan du finde?

**Opgave**: [Byg en ontologi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->