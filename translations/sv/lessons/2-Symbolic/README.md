# Kunskapsrepresentation och expertsystem

![Sammanfattning av innehåll om symbolisk AI](../../../../translated_images/sv/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote av [Tomomi Imura](https://twitter.com/girlie_mac)

Jakten på artificiell intelligens bygger på en strävan efter kunskap, för att förstå världen på ett sätt som liknar människors. Men hur går man till väga?

## [Quiz inför lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Under AI:s tidiga dagar var det populärt med den top-down-metod för att skapa intelligenta system (som diskuterades i föregående lektion) . Idén var att extrahera kunskap från människor till någon maskinläsbar form och sedan använda den för att automatiskt lösa problem. Metoden byggde på två stora idéer:

* Kunskapsrepresentation
* Resonemang

## Kunskapsrepresentation

Ett av de viktiga begreppen inom symbolisk AI är **kunskap**. Det är viktigt att skilja kunskap från *information* eller *data*. Man kan till exempel säga att böcker innehåller kunskap, eftersom man kan studera böcker och bli expert. Men det som böcker innehåller kallas egentligen *data*, och när vi läser böcker och integrerar dessa data i vår världsmodell omvandlar vi dem till kunskap.

> ✅ **Kunskap** är något som finns i vårt huvud och representerar vår förståelse av världen. Den uppstår genom en aktiv **inlärnings** process som integrerar informationsbitar vi tar emot i vår aktiva världsmodell.

Oftast definierar vi inte kunskap strikt, utan relaterar den till andra närliggande begrepp med hjälp av [DIKW-pyramiden](https://en.wikipedia.org/wiki/DIKW_pyramid). Den innehåller följande begrepp:

* **Data** är något som representeras i fysiska medier, till exempel skriven text eller talade ord. Data existerar oberoende av människor och kan överföras mellan personer.
* **Information** är hur vi tolkar data i vårt huvud. När vi till exempel hör ordet *dator*, har vi en viss förståelse av vad det är.
* **Kunskap** är information som har integrerats i vår världsmodell. När vi till exempel har lärt oss vad en dator är börjar vi få idéer om hur den fungerar, hur mycket den kostar och vad den kan användas till. Detta nätverk av relaterade begrepp utgör vår kunskap.
* **Visdom** är ytterligare en nivå av vår förståelse av världen och representerar *metakunskap*, till exempel en uppfattning om hur och när kunskapen bör användas.

<img src="../../../../translated_images/sv/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Bild [från Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), av Longlivetheux – eget arbete, CC BY-SA 4.0*

Problemet med **kunskapsrepresentation** är alltså att hitta ett effektivt sätt att representera kunskap i en dator i form av data, så att den kan användas automatiskt. Detta kan ses som ett spektrum:

![Spektrum för kunskapsrepresentation](../../../../translated_images/sv/knowledge-spectrum.b60df631852c0217.webp)

> Bild av [Dmitry Soshnikov](http://soshnikov.com)

* Till vänster finns mycket enkla typer av kunskapsrepresentationer som datorer effektivt kan använda. Den enklaste är algoritmisk, där kunskap representeras av ett datorprogram. Detta är dock inte det bästa sättet att representera kunskap, eftersom det är oflexibelt. Kunskapen i våra huvuden är ofta icke-algoritmisk.
* Till höger finns representationer som naturlig text. Den är mest kraftfull, men kan inte användas för automatiskt resonemang.

> ✅ Fundera en stund på hur du representerar kunskap i huvudet och omvandlar den till anteckningar. Finns det något särskilt format som hjälper dig att komma ihåg?

## Klassificering av datorbaserade kunskapsrepresentationer

Vi kan klassificera olika metoder för datorbaserad kunskapsrepresentation i följande kategorier:

* **Nätverksrepresentationer** bygger på att vi har ett nätverk av relaterade begrepp i huvudet. Vi kan försöka återskapa samma nätverk som en graf i en dator – ett så kallat **semantiskt nätverk**.

1. **Objekt–attribut–värde-tripplar** eller **attribut–värde-par**. Eftersom en graf kan representeras i en dator som en lista med noder och kanter kan vi representera ett semantiskt nätverk med en lista av tripplar som innehåller objekt, attribut och värden. Vi kan till exempel skapa följande tripplar om programmeringsspråk:

Objekt | Attribut | Värde
-------|-----------|------
Python | är | dynamiskt typat språk
Python | skapades av | Guido van Rossum
Python | blocksyntax | indrag
Dynamiskt typat språk | kopplar | typer till värden vid körning

> ✅ Fundera på hur tripplar kan användas för att representera andra typer av kunskap.

2. **Hierarkiska representationer** betonar att vi ofta skapar en hierarki av objekt i huvudet. Vi vet till exempel att kanariefåglar är fåglar och att alla fåglar har vingar. Vi har också en viss uppfattning om vilken färg en kanariefågel brukar ha och hur snabbt den flyger.

   - **Ramrepresentation** bygger på att varje objekt eller klass av objekt representeras som en **ram** som innehåller **platser**. Platser kan ha möjliga standardvärden, värdebegränsningar eller lagrade procedurer som kan anropas för att hämta värdet för en plats. Alla ramar bildar en hierarki som liknar en objekthierarki i objektorienterade programmeringsspråk.
   - **Scenarier** är en särskild typ av ramar som representerar komplexa situationer som kan utvecklas över tid.

**Python**

Plats | Värde | Standardvärde | Intervall |
-----|-------|---------------|----------|
Namn | Python | | |
Är-en | Dynamiskt typat språk | | |
Variabelnamn | | CamelCase | |
Programlängd | | | 5–5000 rader |
Blocksyntax | Indrag | | |

3. **Procedurrepresentationer** bygger på att kunskap representeras som en lista med åtgärder som kan utföras när ett visst villkor uppfylls.
   - Produktionsregler är om–så-satser som låter oss dra slutsatser. En tänkbar regel för en leksak skulle kunna säga **OM** ett djur har fjädrar **SÅ** klassificera det som en fågel. Verkliga regler har vanligtvis undantag, så experter måste granska dem innan ett system förlitar sig på dem.
   - Algoritmer kan betraktas som en annan form av procedurrepresentation, även om de nästan aldrig används direkt i kunskapsbaserade system.

4. **Logik** föreslogs ursprungligen av Aristoteles som ett sätt att representera universell mänsklig kunskap.
   - Predikatlogik är som matematisk teori alltför uttrycksfull för att vara beräkningsbar. Därför används vanligtvis en delmängd av den, till exempel Horn-satserna som används i Prolog.
   - Beskrivningslogik är en familj av logiska system som används för att representera och resonera om objektshierarkier och distribuerade kunskapsrepresentationer, till exempel *den semantiska webben*.

## Expertsystem

En av symbolisk AI:s tidiga framgångar var de så kallade **expertsystemen** – datorsystem som utformades för att fungera som experter inom ett begränsat problemområde. De byggde på en **kunskapsbas** som hämtats från en eller flera mänskliga experter och innehöll en **inferensmotor** som utförde resonemang utifrån den.

![Mänsklig arkitektur](../../../../translated_images/sv/arch-human.5d4d35f1bba3ab1c.webp) | ![Kunskapsbaserat system](../../../../translated_images/sv/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Förenklad struktur hos det mänskliga nervsystemet | Arkitektur för ett kunskapsbaserat system

Expertsystem är uppbyggda som människans resonemangssystem, som innehåller **korttidsminne** och **långtidsminne**. På liknande sätt skiljer vi mellan följande komponenter i kunskapsbaserade system:

* **Probleminne**: innehåller kunskap om problemet som löses för tillfället, till exempel en patients temperatur eller blodtryck, om hen har en inflammation eller inte och så vidare. Denna kunskap kallas också **statisk kunskap**, eftersom den innehåller en ögonblicksbild av vad vi för närvarande vet om problemet – det så kallade *problemtillståndet*.
* **Kunskapsbas**: representerar långsiktig kunskap om ett problemområde. Den hämtas manuellt från mänskliga experter och förändras inte från en konsultation till nästa. Eftersom den låter oss gå från ett problemtillstånd till ett annat kallas den också **dynamisk kunskap**.
* **Inferensmotor**: samordnar hela processen med att söka igenom problemtillståndsrummet och ställa frågor till användaren vid behov. Den ansvarar också för att hitta rätt regler att tillämpa i varje tillstånd.

Som exempel kan vi titta på följande expertsystem som identifierar ett djur utifrån dess fysiska egenskaper:

![AND-OR-träd](../../../../translated_images/sv/AND-OR-Tree.5592d2c70187f283.webp)

> Bild av [Dmitry Soshnikov](http://soshnikov.com)

Detta diagram kallas ett **AND-OR-träd**, och är en grafisk representation av en uppsättning produktionsregler. Att rita ett träd är användbart i början av kunskapsinhämtningen från experten. För att representera kunskapen i datorn är det mer praktiskt att använda regler:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Du kan se att varje villkor på regelns vänstra sida och åtgärden i grunden är objekt–attribut–värde- (OAV-) tripplar. **Arbetsminne** innehåller uppsättningen OAV-tripplar som motsvarar problemet som löses för tillfället. En **regelbaserad motor** letar efter regler vars villkor är uppfyllda och tillämpar dem genom att lägga till ytterligare en trippel i arbetsminnet.

> ✅ Rita ditt eget AND-OR-träd om ett ämne du gillar!

### Framåtriktad kontra bakåtriktad inferens

Processen som beskrivs ovan kallas **framåtriktad inferens**. Den börjar med vissa inledande data om problemet i arbetsminnet och utför sedan följande resonemangsloop:

1. Om målattributet finns i arbetsminnet – stoppa och visa resultatet
2. Leta reda på alla regler vars villkor för närvarande är uppfyllda – skapa en **konfliktmängd** av regler.
3. Utför **konfliktlösning** – välj en regel som ska köras i detta steg. Det finns olika strategier för konfliktlösning:
   - Välj den första tillämpliga regeln i kunskapsbasen
   - Välj en slumpmässig regel
   - Välj en *mer specifik* regel, det vill säga den som uppfyller flest villkor på ”vänster sida” (VHS)
4. Tillämpa den valda regeln och lägg till ny kunskap i problemtillståndet
5. Upprepa från steg 1.

I vissa fall kanske vi däremot vill börja utan någon kunskap om problemet och ställa frågor som hjälper oss att nå en slutsats. När vi till exempel ställer en medicinsk diagnos utför vi vanligtvis inte alla medicinska analyser i förväg innan vi börjar diagnostisera patienten. I stället vill vi utföra analyser när ett beslut behöver fattas.

Denna process kan modelleras med **bakåtriktad inferens**. Den styrs av **målet** – attributvärdet som vi försöker hitta:

1. Välj alla regler som kan ge oss värdet för ett mål (det vill säga regler där målet står på RHS (”höger sida”)) – en konfliktmängd
1. Om det inte finns några regler för attributet, eller om en regel säger att vi ska fråga användaren efter värdet, fråga efter det. Annars:
1. Använd en konfliktlösningsstrategi för att välja en regel som vi använder som *hypotes* – vi försöker bevisa den
1. Upprepa processen rekursivt för alla attribut på regelns VHS och försök bevisa dem som mål
1. Om processen misslyckas vid någon punkt – använd en annan regel i steg 3.

> ✅ I vilka situationer är framåtriktad inferens lämpligare? Och när passar bakåtriktad inferens?

### Implementering av expertsystem

Expertsystem kan implementeras med olika verktyg:

* Programmera dem direkt i ett högnivåspråk. Det här är inte den bästa idén, eftersom den främsta fördelen med ett kunskapsbaserat system är att kunskapen skiljs från inferensen. En expert inom problemområdet bör potentiellt kunna skriva regler utan att förstå detaljerna i inferensprocessen
* Använda ett **skal för expertsystem**, det vill säga ett system som är särskilt utformat för att fyllas med kunskap med hjälp av ett språk för kunskapsrepresentation.

## ✍️ Övning: Inferens om djur

Se [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) för ett exempel på ett expertsystem som implementerar framåt- och bakåtriktad inferens.

> **Obs**: Det här exemplet är ganska enkelt och visar bara hur ett expertsystem kan se ut. När du börjar skapa ett sådant system kommer du att märka ett visst *intelligent* beteende först när du har tillräckligt många regler, omkring 200 eller fler. Efter ett tag blir reglerna för komplexa för att hålla reda på allihop, och då kanske du börjar undra varför systemet fattar vissa beslut. En viktig egenskap hos kunskapsbaserade system är dock att du alltid kan *förklara* exakt hur ett beslut har fattats.

## Ontologier och den semantiska webben

I slutet av 1900-talet fanns det ett initiativ för att använda kunskapsrepresentation till att annotera internetresurser, så att det skulle gå att hitta resurser som motsvarar mycket specifika frågor. Initiativet kallades **den semantiska webben**, och byggde på flera begrepp:

- En särskild kunskapsrepresentation baserad på **[beskrivningslogik](https://en.wikipedia.org/wiki/Description_logic)** (DL). Den liknar ramrepresentation av kunskap eftersom den bygger upp en hierarki av objekt med egenskaper, men den har formell logisk semantik och inferens. Det finns en hel familj av DL:er med olika avvägningar mellan uttryckskraft och inferensens algoritmiska komplexitet.
- Distribuerad kunskapsrepresentation, där alla begrepp representeras av en global identifierare som kallas IRI. Det gör det möjligt att skapa kunskapshierarkier som sträcker sig över internet.
- En familj av standarder för kunskapsbeskrivning: RDF (Resource Description Framework), RDFS (RDF Schema)och OWL (Web Ontology Language). RDF kan skrivas i flera textformat, till exempel Turtle och RDF/XML, så det är inte begränsat till XML.

Ett grundbegrepp inom den semantiska webben är begreppet **Ontologi**. Det syftar på en explicit specifikation av ett problemområde med hjälp av någon formell kunskapsrepresentation. Den enklaste ontologin kan bara vara en hierarki av objekt inom ett problemområde, men mer komplexa ontologier innehåller regler som kan användas för inferens.

RDF lagrar varje faktum som en **trippel**: subjekt, predikat, objekt. Subjekt och predikat identifieras vanligtvis med IRI:er, som liknar webbadresser. Objektet kan vara en IRI eller ett vanligt värde, till exempel ett datum. Följande illustrativa tripplar anger till exempel ett skapandedatum och en skapare:

<img src="../../../../translated_images/sv/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Identifieraren `example.com` för skapandedatum är illustrativ och inte en standardiserad term. Skaparidentifieraren är en term från Dublin Core-vokabulären.

RDF-tripplar liknar objektsattributvärdetripplarna tidigare i lektionen, men har andra namn. RDF-subjektet motsvarar det tidigare objektet, predikatet motsvarar attributet och RDF-objektet motsvarar värdet.

I ett mer komplext fall, om vi vill definiera en lista över skapare, kan vi använda några datastrukturer som definieras i RDF.

<img src="../../../../translated_images/sv/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Diagrammen ovan av [Dmitry Soshnikov](http://soshnikov.com)

Utvecklingen av den semantiska webben bromsades på sätt och vis av sökmotorernas och teknikerna för naturlig språkbehandling framgång, eftersom de gör det möjligt att extrahera strukturerade data ur text. Inom vissa områden görs det dock fortfarande betydande insatser för att underhålla ontologier och kunskapsbaser. Några projekt värda att nämna:

* [WikiData](https://wikidata.org/) är en samling maskinläsbara kunskapsbaser som är knutna till Wikipedia. Merparten av informationen hämtas från Wikipedias *InfoBoxes*, delar av strukturerat innehåll på Wikipedia-sidor. Du kan [ställa frågor till](https://query.wikidata.org/) wikidata med SPARQL, ett särskilt frågespråk för den semantiska webben. Här är ett exempel på en fråga som visar de vanligaste ögonfärgerna bland människor:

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

* [DBpedia](https://www.dbpedia.org/) är ett annat projekt som liknar WikiData.

> ✅ Om du vill experimentera med att skapa egna ontologier eller öppna befintliga finns det en utmärkt visuell ontologiredigerare som heter [Protégé](https://protege.stanford.edu/). Ladda ner det eller använd det online.

<img src="../../../../translated_images/sv/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web Protégé-redigeraren öppen med Romanov Family-ontologin. Skärmbild av Dmitry Soshnikov*

## ✍️ Övning: En familjeontologi


Se [anteckningsboken om familjeontologier](FamilyOntology.ipynb) för ett exempel på hur tekniker från den semantiska webben kan användas för att dra slutsatser om familjerelationer. Vi utgår från ett släktträd som representeras i det vanliga GEDCOM-formatet och en ontologi över familjerelationer och bygger en graf över alla familjerelationer för en given grupp individer.

## Microsoft Concept Graph

I de flesta fall skapas ontologier noggrant för hand. Det går dock också att **utvinna** ontologier ur ostrukturerade data, till exempel naturliga språktexter.

Ett sådant försök gjordes av Microsoft Research och resulterade i [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (forskningsprojektet Probase).

Det är en stor samling entiteter som grupperats med hjälp av ett `is-a` arvsförhållande. Det gör det möjligt att besvara frågor som ”Vad är Microsoft?” – svaret kan vara något i stil med ”ett företag med sannolikheten 0,87 och ett varumärke med sannolikheten 0,75”.

Det ursprungliga projektet publicerade också en nedladdningsbar textfil med entitetspar. Övningen nedan använder ConceptNet i stället för det ursprungliga Microsoft Concept Graph-API:t.

## ✍️ Övning: En begreppsgraf

Prova [anteckningsboken om begreppsgrafer](MSConceptGraph.ipynb) för att undersöka hur relationer i ConceptNet kan hjälpa till att gruppera nyhetsartiklar i flera kategorier.

## Slutsats

I dag betraktas AI ofta som en synonym till *maskininlärning* eller *neurala nätverk*. Men människor använder också explicit resonemang, något som neurala nätverk för närvarande inte hanterar. I verkliga projekt används explicit resonemang fortfarande för uppgifter som kräver förklaringar eller där systemets beteende måste kunna ändras på ett kontrollerat sätt.

## 🚀 Utmaning

I anteckningsboken om familjeontologier som hör till den här lektionen finns det möjlighet att experimentera med andra familjerelationer. Försök att upptäcka nya samband mellan personer i släktträdet.

## [Quiz efter föreläsningen](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Repetition och självstudier

Gör efterforskningar på internet för att upptäcka områden där människor har försökt kvantifiera och kodifiera kunskap. Titta på Blooms taxonomi och gå tillbaka i historien för att lära dig hur människor försökt förstå sin värld. Utforska Linnés arbete med att skapa en taxonomi över organismer och se hur Dmitri Mendeleev skapade ett sätt att beskriva och gruppera kemiska grundämnen. Vilka andra intressanta exempel kan du hitta?

**Uppgift**: [Skapa en ontologi](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->