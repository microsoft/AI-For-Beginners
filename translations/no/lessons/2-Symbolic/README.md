# Kunnskapsrepresentasjon og ekspertsystemer

![Sammendrag av innholdet om symbolsk KI](../../../../translated_images/no/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote av [Tomomi Imura](https://twitter.com/girlie_mac)

Jakten på kunstig intelligens bygger på et søk etter kunnskap, for å forstå verden på en måte som ligner menneskers. Men hvordan kan man gå fram for å gjøre dette?

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/3)

I KI-ens tidlige dager var den ovenfra-og-ned-tilnærmingen til å lage intelligente systemer (som ble omtalt i forrige leksjon) populær. Tanken var å hente kunnskap fra mennesker og overføre den til en maskinlesbar form, og deretter bruke den til å løse problemer automatisk. Denne tilnærmingen bygget på to store ideer:

* Kunnskapsrepresentasjon
* Resonnering

## Kunnskapsrepresentasjon

Et av de viktige begrepene innen symbolsk KI er **kunnskap**. Det er viktig å skille kunnskap fra *informasjon* eller *data*. Man kan for eksempel si at bøker inneholder kunnskap, fordi man kan studere bøker og bli ekspert. Det bøker faktisk inneholder, kalles imidlertid *data*, og når vi leser bøker og integrerer disse dataene i verdensmodellen vår, omdanner vi dataene til kunnskap.

> ✅ **Kunnskap** er noe som finnes i hodet vårt og representerer vår forståelse av verden. Den oppnås gjennom en aktiv **lærings** prosess, som integrerer informasjonen vi mottar, i vår aktive modell av verden.

Som oftest definerer vi ikke kunnskap strengt, men knytter den til andre beslektede begreper ved hjelp av [DIKW-pyramiden](https://en.wikipedia.org/wiki/DIKW_pyramid). Den omfatter følgende begreper:

* **Data** er noe som er representert i fysiske medier, for eksempel skriftlig tekst eller talte ord. Data eksisterer uavhengig av mennesker og kan overføres mellom personer.
* **Informasjon** er hvordan vi tolker data i hodet vårt. Når vi for eksempel hører ordet *computer*, har vi en viss forståelse av hva det er.
* **Kunnskap** er informasjon som er integrert i verdensmodellen vår. Når vi for eksempel har lært hva en datamaskin er, begynner vi å få ideer om hvordan den fungerer, hvor mye den koster, og hva den kan brukes til. Dette nettverket av relaterte begreper utgjør kunnskapen vår.
* **Visdom** er enda et nivå av vår forståelse av verden, og representerer *metakunnskap*, f.eks. en forestilling om hvordan og når kunnskapen bør brukes.

<img src="../../../../translated_images/no/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Bilde [fra Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), av Longlivetheux – eget arbeid, CC BY-SA 4.0*

Dermed er problemet med **kunnskapsrepresentasjon** å finne en effektiv måte å representere kunnskap som data inne i en datamaskin, slik at den kan brukes automatisk. Dette kan ses som et spektrum:

![Spektrum for kunnskapsrepresentasjon](../../../../translated_images/no/knowledge-spectrum.b60df631852c0217.webp)

> Bilde av [Dmitry Soshnikov](http://soshnikov.com)

* Til venstre finner vi svært enkle former for kunnskapsrepresentasjon som datamaskiner kan bruke effektivt. Den enkleste er algoritmisk, der kunnskapen representeres av et dataprogram. Dette er imidlertid ikke den beste måten å representere kunnskap på, fordi den ikke er fleksibel. Kunnskapen i hodet vårt er ofte ikke-algoritmisk.
* Til høyre finner vi representasjoner som naturlig tekst. Den er den mest kraftfulle, men kan ikke brukes til automatisk resonnering.

> ✅ Tenk et øyeblikk på hvordan du representerer kunnskap i hodet ditt og gjør den om til notater. Finnes det et bestemt format som hjelper deg med å huske stoffet?

## Klassifisering av datamaskiners kunnskapsrepresentasjoner

Vi kan klassifisere ulike metoder for kunnskapsrepresentasjon på datamaskiner i følgende kategorier:

* **Nettverksrepresentasjoner** bygger på at vi har et nettverk av relaterte begreper i hodet. Vi kan forsøke å gjenskape de samme nettverkene som en graf i en datamaskin – et såkalt **semantisk nettverk**.

1. **Objekt–attributt–verdi-triplett** eller **attributt–verdi-par**. Siden en graf kan representeres i en datamaskin som en liste over noder og kanter, kan vi representere et semantisk nettverk som en liste med triplettverdier som inneholder objekter, attributter og verdier. Vi kan for eksempel lage følgende tripletter om programmeringsspråk:

Objekt | Attributt | Verdi
-------|-----------|------
Python | er | Dynamically-Typed-Language
Python | oppfunnet av | Guido van Rossum
Python | blokk-syntaks | innrykk
Dynamically-Typed-Language | knytter | typer til verdier under kjøring

> ✅ Tenk over hvordan tripletter kan brukes til å representere andre typer kunnskap.

2. **Hierarkiske representasjoner** understreker at vi ofte lager et hierarki av objekter i hodet. Vi vet for eksempel at en kanarifugl er en fugl, og at alle fugler har vinger. Vi har også en viss idé om hvilken farge kanarifugler vanligvis har, og hvor raskt de flyr.

   - **Rammerepresentasjon** bygger på å representere hvert objekt eller hver klasse av objekter som en **ramme** som inneholder **plasser**. Plasser kan ha mulige standardverdier, verdibegrensninger eller lagrede prosedyrer som kan kalles for å hente verdien til en plass. Alle rammer utgjør et hierarki som ligner objekthierarkiet i objektorienterte programmeringsspråk.
   - **Scenarioer** er en egen type rammer som representerer komplekse situasjoner som kan utspille seg over tid.

**Python**

Plass | Verdi | Standardverdi | Intervall |
-----|-------|---------------|----------|
Navn | Python | | |
Er-en | Dynamically-Typed-Language | | |
Variabelnavn | | CamelCase | |
Programlengde | | | 5–5000 linjer |
Blokksyntaks | Innrykk | | |

3. **Prosedyrepresentasjoner** bygger på å representere kunnskap som en liste over handlinger som kan utføres når en bestemt betingelse oppstår.
   - Produksjonsregler er hvis–så-setninger som lar oss trekke slutninger. En enkel regel kan for eksempel si **HVIS** et dyr har fjær **SÅ** klassifiser det som en fugl. Regler fra den virkelige verden har vanligvis unntak, så eksperter må gjennomgå dem før et system baserer seg på dem.
   - Algoritmer kan betraktes som en annen form for prosedyrepresentasjon, selv om de nesten aldri brukes direkte i kunnskapsbaserte systemer.

4. **Logikk** ble opprinnelig foreslått av Aristoteles som en måte å representere universell menneskelig kunnskap på.
   - Predikatlogikk er som matematisk teori for uttrykksfull til å kunne beregnes, så vanligvis brukes bare en delmengde av den, for eksempel Horn-klausuler som brukes i Prolog.
   - Beskrivelseslogikk er en familie av logiske systemer som brukes til å representere og resonnere om objekthierarkier og distribuerte kunnskapsrepresentasjoner som *det semantiske nettet*.

## Ekspertsystemer

En av de tidlige suksessene til symbolsk KI var de såkalte **ekspertsystemene** – datasystemer som var utviklet for å opptre som eksperter innenfor et avgrenset problemområde. De bygget på en **kunnskapsbase** som var hentet fra én eller flere menneskelige eksperter, og inneholdt en **slutningsmotor** som utførte resonnering på grunnlag av den.

![Menneskelig arkitektur](../../../../translated_images/no/arch-human.5d4d35f1bba3ab1c.webp) | ![Kunnskapsbasert system](../../../../translated_images/no/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Forenklet struktur av det menneskelige nervesystemet | Arkitekturen til et kunnskapsbasert system

Ekspertsystemer er bygget opp som menneskets resonneringssystem, som inneholder **korttidsminne** og **langtidsminne**. På tilsvarende måte skiller vi mellom følgende komponenter i kunnskapsbaserte systemer:

* **Probleminne**: inneholder kunnskapen om problemet som løses for øyeblikket, det vil si pasientens temperatur eller blodtrykk, om pasienten har en betennelse eller ikke, osv. Denne kunnskapen kalles også **statisk kunnskap**, fordi den inneholder et øyeblikksbilde av det vi vet om problemet nå – den såkalte *problemtilstanden*.
* **Kunnskapsbase**: representerer langsiktig kunnskap om et problemområde. Den hentes manuelt fra menneskelige eksperter, og endres ikke fra konsultasjon til konsultasjon. Fordi den lar oss bevege oss fra én problemtilstand til en annen, kalles den også **dynamisk kunnskap**.
* **Slutningsmotoren**: styrer hele prosessen med å søke i problemtilstandsrommet og stiller spørsmål til brukeren ved behov. Den er også ansvarlig for å finne de riktige reglene som skal brukes i hver tilstand.

Som eksempel kan vi se på følgende ekspertsystem for å identifisere et dyr ut fra dets fysiske kjennetegn:

![OG-ELLER-tre](../../../../translated_images/no/AND-OR-Tree.5592d2c70187f283.webp)

> Bilde av [Dmitry Soshnikov](http://soshnikov.com)

Dette diagrammet kalles et **OG-ELLER-tre**, og er en grafisk representasjon av et sett med produksjonsregler. Det er nyttig å tegne et tre når man begynner å hente kunnskap fra eksperten. For å representere kunnskapen i datamaskinen er det mer hensiktsmessig å bruke regler:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Du kan legge merke til at hver betingelse på venstre side av regelen og handlingen i hovedsak er objekt–attributt–verdi- (OAV) tripletter. **Arbeidsminnet** inneholder settet med OAV-tripletter som svarer til problemet som løses. En **regelmotor** ser etter regler der en betingelse er oppfylt, og bruker dem ved å legge til en ny triplett i arbeidsminnet.

> ✅ Lag ditt eget OG-ELLER-tre om et tema du liker!

### Framover- og bakoverbasert slutning

Prosessen som er beskrevet ovenfor, kalles **framoverbasert slutning**. Den starter med noen innledende data om problemet i arbeidsminnet og utfører deretter følgende resonneringssløyfe:

1. Hvis målattributtet finnes i arbeidsminnet, stopp og oppgi resultatet
2. Finn alle reglene der betingelsen er oppfylt nå – opprett et **konfliktsett** av regler.
3. Utfør **konfliktløsning** – velg én regel som skal utføres i dette trinnet. Det finnes ulike strategier for konfliktløsning:
   - Velg den første anvendelige regelen i kunnskapsbasen
   - Velg en tilfeldig regel
   - Velg en *mer spesifikk* regel, det vil si den som oppfyller flest betingelser på «venstre side» (LHS)
4. Bruk den valgte regelen og legg til et nytt kunnskapselement i problemtilstanden
5. Gjenta fra trinn 1.

I noen tilfeller vil vi imidlertid starte med tom kunnskap om problemet og stille spørsmål som hjelper oss fram til en konklusjon. Når vi for eksempel stiller en medisinsk diagnose, utfører vi vanligvis ikke alle medisinske analyser på forhånd før vi begynner å diagnostisere pasienten. Vi vil heller utføre analyser når det er nødvendig å ta en beslutning.

Denne prosessen kan modelleres ved hjelp av **bakoverbasert slutning**. Den styres av **målet** – attributtverdien vi ønsker å finne:

1. Velg alle reglene som kan gi oss verdien til et mål (det vil si med målet på RHS («høyre side»)) – et konfliktsett
1. Hvis det ikke finnes regler for denne attributten, eller en regel sier at vi skal spørre brukeren om verdien, spør om den. Ellers:
1. Bruk konfliktløsningsstrategien til å velge én regel som vi bruker som *hypotese* – vi forsøker å bevise den
1. Gjenta prosessen rekursivt for alle attributtene på LHS i regelen, og forsøk å bevise dem som mål
1. Hvis prosessen mislykkes på noe tidspunkt, bruk en annen regel i trinn 3.

> ✅ I hvilke situasjoner passer framoverbasert slutning best? Hva med bakoverbasert slutning?

### Implementering av ekspertsystemer

Ekspertsystemer kan implementeres ved hjelp av ulike verktøy:

* Programmer dem direkte i et høynivåprogrammeringsspråk. Dette er ikke den beste løsningen, fordi den største fordelen med et kunnskapsbasert system er at kunnskapen er adskilt fra slutningsprosessen, og en ekspert på problemområdet bør ideelt sett kunne skrive regler uten å forstå detaljene i slutningsprosessen
* Bruk **ekspertsystemskall**, det vil si et system som er spesielt utformet for å fylles med kunnskap ved hjelp av et språk for kunnskapsrepresentasjon.

## ✍️ Øvelse: Slutninger om dyr

Se [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) for et eksempel på implementering av et ekspertsystem med framover- og bakoverbasert slutning.

> **Merk**: Dette eksemplet er ganske enkelt og gir bare en idé om hvordan et ekspertsystem ser ut. Når du begynner å lage et slikt system, vil du først merke en viss *intelligent* atferd når du har fått et visst antall regler, rundt 200 eller flere. Etter hvert blir reglene for komplekse til at du kan holde styr på dem alle, og da begynner du kanskje å lure på hvorfor systemet tar bestemte avgjørelser. En viktig egenskap ved kunnskapsbaserte systemer er imidlertid at du alltid kan *forklare* nøyaktig hvordan hver enkelt avgjørelse ble tatt.

## Ontologier og det semantiske nettet

Mot slutten av 1900-tallet kom det et initiativ for å bruke kunnskapsrepresentasjon til å annotere internettressurser, slik at det ble mulig å finne ressurser som samsvarte med svært spesifikke søk. Dette initiativet ble kalt **det semantiske nettet**, og bygget på flere begreper:

- En egen kunnskapsrepresentasjon basert på **[beskrivelseslogikk](https://en.wikipedia.org/wiki/Description_logic)** (DL). Den ligner rammekunnskapsrepresentasjon fordi den bygger opp et hierarki av objekter med egenskaper, men den har formell logisk semantikk og slutningsregler. Det finnes en hel familie av DL-er som balanserer mellom uttrykkskraft og algoritmisk kompleksitet for slutninger.
- Distribuert kunnskapsrepresentasjon, der alle begreper representeres med en global identifikator kalt en IRI, noe som gjør det mulig å lage kunnskapshierarkier som strekker seg over internett.
- En familie av standarder for kunnskapsbeskrivelse: RDF (Resource Description Framework), RDFS (RDF Schema), og OWL (Web Ontology Language). RDF kan skrives i flere tekstformater, for eksempel Turtle og RDF/XML, så det er ikke begrenset til XML.

Et kjernebegrep i det semantiske nettet er begrepet **Ontologi**. Det viser til en eksplisitt spesifikasjon av et problemområde ved hjelp av en formell kunnskapsrepresentasjon. Den enkleste ontologien kan bare være et hierarki av objekter i et problemområde, men mer komplekse ontologier vil også inneholde regler som kan brukes til inferens.

RDF lagrer hvert faktum som en **trippel**: subjekt, predikat, objekt. Subjekter og predikater identifiseres vanligvis av IRI-er, som ligner nettadresser. Objektet kan være en IRI eller en vanlig verdi, for eksempel en dato. Disse illustrative triplene angir for eksempel en opprettelsesdato og en oppretter:

<img src="../../../../translated_images/no/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Identifikatoren for `example.com` opprettelsesdato er illustrativ, ikke et standardisert begrep. Oppretteridentifikatoren er et begrep fra Dublin Core-vokabularet.

RDF-triplene ligner objekt-attributt-verdi-triplene fra tidligere i denne leksjonen, men med andre navn. RDF-subjektet har samme rolle som objektet tidligere, predikatet har samme rolle som attributtet, og RDF-objektet har samme rolle som verdien.

I et mer komplekst tilfelle, hvis vi vil definere en liste over opprettere, kan vi bruke noen datastrukturer som er definert i RDF.

<img src="../../../../translated_images/no/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Diagrammene ovenfor er laget av [Dmitry Soshnikov](http://soshnikov.com)

Utviklingen av det semantiske nettet ble på et vis bremset av suksessen til søkemotorer og teknikker for naturlig språkbehandling, som gjør det mulig å hente ut strukturerte data fra tekst. På noen områder arbeides det imidlertid fortsatt betydelig med å vedlikeholde ontologier og kunnskapsbaser. Her er noen prosjekter det er verdt å merke seg:

* [WikiData](https://wikidata.org/) er en samling maskinlesbare kunnskapsbaser knyttet til Wikipedia. Mesteparten av dataene er hentet ut fra Wikipedia- *infobokser*, deler med strukturert innhold på Wikipedia-sider. Du kan [spørre](https://query.wikidata.org/) wikidata med SPARQL, et spesielt spørrespråk for det semantiske nettet. Her er et eksempel på en spørring som viser de mest populære øyenfargene blant mennesker:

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

* [DBpedia](https://www.dbpedia.org/) er et annet prosjekt som ligner på WikiData.

> ✅ Hvis du vil eksperimentere med å bygge dine egne ontologier eller åpne eksisterende, finnes det et flott visuelt ontologiredigeringsverktøy som heter [Protégé](https://protege.stanford.edu/). Last det ned, eller bruk det på nettet.

<img src="../../../../translated_images/no/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web Protégé-redigeringsverktøyet med Romanov-familiens ontologi åpen. Skjermbilde av Dmitry Soshnikov*

## ✍️ Øvelse: En familieontologi


Se [notatblokken for familieontologien](FamilyOntology.ipynb) for et eksempel på hvordan teknikker fra det semantiske nettet kan brukes til å trekke slutninger om familierelasjoner. Vi tar et slektstre representert i det vanlige GEDCOM-formatet og en ontologi over familierelasjoner, og bygger en graf over alle familierelasjonene for et gitt sett med personer.

## Microsoft Concept Graph

I de fleste tilfeller opprettes ontologier omhyggelig for hånd. Det er imidlertid også mulig å **utvinne** ontologier fra ustrukturerte data, for eksempel fra tekster på naturlig språk.

Et slikt forsøk ble gjort av Microsoft Research og resulterte i [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (forskningsprosjektet Probase).

Det er en stor samling entiteter gruppert sammen ved hjelp av et `is-a` arvingsforhold. Dette gjør det mulig å besvare spørsmål som «Hva er Microsoft?» – svaret kan for eksempel være «et selskap med sannsynlighet 0,87 og et varemerke med sannsynlighet 0,75».

Det opprinnelige prosjektet publiserte også en nedlastbar tekstfil med entitetspar. Øvelsen nedenfor bruker ConceptNet i stedet for det opprinnelige Microsoft Concept Graph-API-et.

## ✍️ Øvelse: En begrepsgraf

Prøv [notatblokken for Concept Graph](MSConceptGraph.ipynb) for å utforske hvordan relasjoner i ConceptNet kan bidra til å gruppere nyhetsartikler i flere kategorier.

## Konklusjon

I dag regnes AI ofte som et synonym for *maskinlæring* eller *nevrale nettverk*. Et menneske utfører imidlertid også eksplisitt resonnering, noe nevrale nettverk foreløpig ikke håndterer. I virkelige prosjekter brukes eksplisitt resonnering fortsatt til oppgaver som krever forklaringer, eller der systemets atferd må kunne endres på en kontrollert måte.

## 🚀 Utfordring

I notatblokken for familieontologien som hører til denne leksjonen, kan du eksperimentere med andre familierelasjoner. Prøv å oppdage nye forbindelser mellom personer i slektstreet.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Repetisjon og selvstudium

Undersøk på internett hvor mennesker har forsøkt å kvantifisere og kode kunnskap. Se nærmere på Blooms taksonomi, og gå tilbake i historien for å lære hvordan mennesker har forsøkt å forstå verden. Utforsk arbeidet til Linnaeus med å lage en taksonomi over organismer, og se hvordan Dmitri Mendelejev utviklet en måte å beskrive og gruppere grunnstoffene på. Hvilke andre interessante eksempler finner du?

**Oppgave**: [Bygg en ontologi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->