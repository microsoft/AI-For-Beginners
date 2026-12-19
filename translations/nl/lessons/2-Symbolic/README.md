# Kennisrepresentatie en expertsystemen

![Samenvatting van de inhoud over symbolische AI](../../../../translated_images/nl/ai-symbolic.715a30cb610411a6.webp)

> Schetsnotitie van [Tomomi Imura](https://twitter.com/girlie_mac)

De zoektocht naar kunstmatige intelligentie is gebaseerd op het zoeken naar kennis, om de wereld te begrijpen zoals mensen dat doen. Maar hoe pak je dat aan?

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/3)

In de beginjaren van AI was de top-downbenadering voor het maken van intelligente systemen (besproken in de vorige les) populair. Het idee was om kennis van mensen over te brengen naar een vorm die door machines gelezen kan worden, en die vervolgens te gebruiken om problemen automatisch op te lossen. Deze benadering was gebaseerd op twee grote ideeën:

* Kennisrepresentatie
* Redeneren

## Kennisrepresentatie

Een van de belangrijke concepten in symbolische AI is **kennis**. Het is belangrijk kennis te onderscheiden van *informatie* of *gegevens*. Je kunt bijvoorbeeld zeggen dat boeken kennis bevatten, omdat je boeken kunt bestuderen en een expert kunt worden. Wat boeken bevatten, wordt echter eigenlijk *gegevens*, genoemd; door boeken te lezen en deze gegevens in ons wereldmodel te integreren, zetten we ze om in kennis.

> ✅ **Kennis** is iets wat in ons hoofd zit en ons begrip van de wereld weergeeft. Ze wordt verkregen door een actief **leer** proces, waarbij stukjes informatie die we ontvangen worden geïntegreerd in ons actieve wereldmodel.

Meestal definiëren we kennis niet strikt, maar brengen we die in verband met andere verwante concepten met behulp van de [DIKW-piramide](https://en.wikipedia.org/wiki/DIKW_pyramid). Die omvat de volgende concepten:

* **Gegevens** zijn iets wat is vastgelegd op een fysiek medium, zoals geschreven tekst of gesproken woorden. Gegevens bestaan onafhankelijk van mensen en kunnen tussen mensen worden doorgegeven.
* **Informatie** is hoe we gegevens in ons hoofd interpreteren. Als we bijvoorbeeld het woord *computer*, horen, hebben we een bepaald begrip van wat het is.
* **Kennis** is informatie die in ons wereldmodel is geïntegreerd. Zodra we bijvoorbeeld leren wat een computer is, krijgen we ideeën over hoe die werkt, hoeveel die kost en waarvoor die kan worden gebruikt. Dit netwerk van onderling verbonden concepten vormt onze kennis.
* **Wijsheid** is nog een niveau van ons begrip van de wereld en staat voor *metakennis*, bijvoorbeeld een idee over hoe en wanneer de kennis moet worden gebruikt.

<img src="../../../../translated_images/nl/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Afbeelding [van Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), door Longlivetheux - Eigen werk, CC BY-SA 4.0*

Het probleem van **kennisrepresentatie** is dus een effectieve manier vinden om kennis in de vorm van gegevens in een computer weer te geven, zodat die automatisch kan worden gebruikt. Dit kan worden gezien als een spectrum:

![Spectrum van kennisrepresentatie](../../../../translated_images/nl/knowledge-spectrum.b60df631852c0217.webp)

> Afbeelding van [Dmitry Soshnikov](http://soshnikov.com)

* Links staan heel eenvoudige soorten kennisrepresentaties die computers effectief kunnen gebruiken. De eenvoudigste is algoritmisch: kennis wordt dan weergegeven door een computerprogramma. Dit is echter niet de beste manier om kennis weer te geven, omdat die niet flexibel is. Kennis in ons hoofd is vaak niet-algoritmisch.
* Rechts staan representaties zoals natuurlijke tekst. Die is het krachtigst, maar kan niet worden gebruikt voor automatisch redeneren.

> ✅ Denk even na over hoe je kennis in je hoofd weergeeft en omzet in aantekeningen. Is er een bepaalde indeling die je helpt om informatie te onthouden?

## Computerrepresentaties van kennis classificeren

We kunnen verschillende methoden voor computerrepresentatie van kennis indelen in de volgende categorieën:

* **Netwerkrepresentaties** zijn gebaseerd op het feit dat we in ons hoofd een netwerk van onderling verbonden concepten hebben. We kunnen proberen dezelfde netwerken als een graaf in een computer weer te geven: een zogenoemd **semantisch netwerk**.

1. **Object-attribuut-waardedrietallen** of **attribuut-waardeparen**. Omdat een graaf in een computer kan worden weergegeven als een lijst met knopen en kanten, kunnen we een semantisch netwerk weergeven met een lijst drietallen die objecten, attributen en waarden bevatten. We stellen bijvoorbeeld de volgende drietallen op over programmeertalen:

Object | Attribuut | Waarde
-------|-----------|------
Python | is | Dynamisch getypeerde taal
Python | uitgevonden door | Guido van Rossum
Python | bloksyntaxis | inspringing
Dynamisch getypeerde taal | koppelt | typen tijdens runtime aan waarden

> ✅ Bedenk hoe drietallen kunnen worden gebruikt om andere soorten kennis weer te geven.

2. **Hiërarchische representaties** benadrukken dat we in ons hoofd vaak een hiërarchie van objecten vormen. We weten bijvoorbeeld dat een kanarie een vogel is en dat alle vogels vleugels hebben. We hebben ook een idee van de kleur die een kanarie gewoonlijk heeft en hoe snel die vliegt.

   - **Framerepresentatie** is gebaseerd op het weergeven van elk object of elke klasse van objecten als een **frame** dat **slots**. bevat. Slots kunnen mogelijke standaardwaarden, waardebeperkingen of opgeslagen procedures hebben die kunnen worden aangeroepen om de waarde van een slot te verkrijgen. Alle frames vormen een hiërarchie die vergelijkbaar is met een objecthiërarchie in objectgeoriënteerde programmeertalen.
   - **Scenario's** zijn een speciaal soort frames die complexe situaties weergeven die zich in de tijd kunnen ontvouwen.

**Python**

Slot | Waarde | Standaardwaarde | Bereik |
-----|-------|---------------|----------|
Naam | Python | | |
Is-een | Dynamisch getypeerde taal | | |
Schrijfwijze van variabelen | | CamelCase | |
Programmalengte | | | 5-5000 regels |
Bloksyntaxis | Inspringing | | |

3. **Procedurele representaties** zijn gebaseerd op het weergeven van kennis als een lijst met acties die kunnen worden uitgevoerd wanneer een bepaalde voorwaarde optreedt.
   - Productieregels zijn als-dan-instructies waarmee we conclusies kunnen trekken. Een voorbeeldregel zou kunnen luiden: **ALS** een dier veren heeft **DAN** classificeer het als een vogel. Regels uit de echte wereld hebben meestal uitzonderingen, dus experts moeten ze beoordelen voordat een systeem erop vertrouwt.
   - Algoritmen kunnen worden beschouwd als een andere vorm van procedurele representatie, hoewel ze in kennisgebaseerde systemen bijna nooit rechtstreeks worden gebruikt.

4. **Logica** werd oorspronkelijk door Aristoteles voorgesteld als een manier om universele menselijke kennis weer te geven.
   - Predicatenlogica is als wiskundige theorie te rijk om berekenbaar te zijn; daarom wordt normaal gesproken een deelverzameling ervan gebruikt, zoals de Horn-clausules die in Prolog worden gebruikt.
   - Beschrijvingslogica is een familie van logische systemen die wordt gebruikt om hiërarchieën van objecten en gedistribueerde kennisrepresentaties zoals het *semantische web*.

## Expertsystemen

Een van de eerste successen van symbolische AI waren de zogenoemde **expertsystemen** — computersystemen die zijn ontworpen om als expert op te treden binnen een beperkt probleemdomein. Ze waren gebaseerd op een **kennisbank** die was samengesteld uit een of meer menselijke experts en bevatten een **inferentie-engine** die daarop redeneringen uitvoerde.

![Menselijke architectuur](../../../../translated_images/nl/arch-human.5d4d35f1bba3ab1c.webp) | ![Kennisgebaseerd systeem](../../../../translated_images/nl/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Vereenvoudigde structuur van een menselijk neuraal systeem | Architectuur van een kennisgebaseerd systeem

Expertsystemen zijn opgebouwd naar het voorbeeld van het menselijke redeneersysteem, dat bestaat uit **kortetermijngeheugen** en **langetermijngeheugen**. Op vergelijkbare wijze onderscheiden we in kennisgebaseerde systemen de volgende componenten:

* **Probleemgeheugen**: bevat kennis over het probleem dat momenteel wordt opgelost, zoals de temperatuur of bloeddruk van een patiënt, of diegene een ontsteking heeft, enzovoort. Deze kennis wordt ook **statische kennis**, genoemd, omdat ze een momentopname bevat van wat we op dit moment over het probleem weten: de zogenoemde *probleemtoestand*.
* **Kennisbank**: bevat langetermijnkennis over een probleemdomein. Deze wordt handmatig verzameld bij menselijke experts en verandert niet van de ene raadpleging naar de andere. Omdat de kennisbank ons in staat stelt van de ene probleemtoestand naar de andere te navigeren, wordt ze ook **dynamische kennis**.
* **Inferentie-engine**: coördineert het hele proces van zoeken in de ruimte van probleemtoestanden en stelt zo nodig vragen aan de gebruiker. De engine is ook verantwoordelijk voor het vinden van de juiste regels die op elke toestand moeten worden toegepast.

Laten we als voorbeeld het volgende expertsysteem bekijken, dat een dier bepaalt aan de hand van zijn fysieke kenmerken:

![EN-OF-boom](../../../../translated_images/nl/AND-OR-Tree.5592d2c70187f283.webp)

> Afbeelding van [Dmitry Soshnikov](http://soshnikov.com)

Dit diagram wordt een **EN-OF-boom**, genoemd en is een grafische weergave van een verzameling productieregels. In de beginfase van het verzamelen van kennis bij de expert is het handig om een boom te tekenen. Om de kennis in de computer weer te geven, is het handiger om regels te gebruiken:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Je kunt zien dat elke voorwaarde aan de linkerkant van de regel en de actie in wezen object-attribuut-waarde (OAV-) drietallen zijn. **Werkgeheugen** bevat de verzameling OAV-drietallen die overeenkomen met het probleem dat momenteel wordt opgelost. Een **regelsengine** zoekt naar regels waarvan aan de voorwaarde is voldaan en past die toe door een volgend drietal aan het werkgeheugen toe te voegen.

> ✅ Maak zelf een EN-OF-boom over een onderwerp dat je leuk vindt!

### Voorwaartse versus achterwaartse inferentie

Het hierboven beschreven proces wordt **voorwaartse inferentie**. genoemd. Het begint met enkele initiële gegevens over het probleem in het werkgeheugen en voert vervolgens de volgende redeneerlus uit:

1. Als het doelattribuut in het werkgeheugen aanwezig is, stop dan en geef het resultaat
2. Zoek alle regels waarvan momenteel aan de voorwaarde is voldaan en stel de **conflictverzameling** van regels samen.
3. Voer **conflictoplossing** uit: selecteer één regel die in deze stap wordt uitgevoerd. Er zijn verschillende strategieën voor conflictoplossing:
   - Selecteer de eerste toepasbare regel in de kennisbank
   - Selecteer een willekeurige regel
   - Selecteer een *specifiekere* regel, dat wil zeggen de regel die aan de meeste voorwaarden aan de linkerkant voldoet (LHS)
4. Pas de geselecteerde regel toe en voeg een nieuw stukje kennis toe aan de probleemtoestand
5. Herhaal vanaf stap 1.

In sommige gevallen willen we echter beginnen zonder kennis over het probleem en vragen stellen die ons naar een conclusie helpen. Bij een medische diagnose voeren we bijvoorbeeld gewoonlijk niet alle medische onderzoeken uit voordat we met de diagnose van de patiënt beginnen. We willen de onderzoeken liever uitvoeren wanneer een beslissing moet worden genomen.

Dit proces kan worden gemodelleerd met behulp van **achterwaartse inferentie**. Deze wordt gestuurd door het **doel** — de attribuutwaarde die we proberen te vinden:

1. Selecteer alle regels die ons de waarde van een doel kunnen opleveren (dat wil zeggen: regels met het doel aan de RHS (‘rechterkant’)) — zo ontstaat een conflictverzameling
1. Als er geen regels voor dit attribuut zijn, of als een regel zegt dat we de waarde aan de gebruiker moeten vragen, vraag die dan op; anders:
1. Gebruik de strategie voor conflictoplossing om één regel te selecteren die we als *hypothese* zullen gebruiken — we proberen die te bewijzen
1. Herhaal het proces voor alle attributen aan de LHS van de regel en probeer die als doelen te bewijzen
1. Als het proces op enig moment mislukt, gebruik dan een andere regel bij stap 3.

> ✅ In welke situaties is voorwaartse inferentie geschikter? En wanneer achterwaartse inferentie?

### Expertsystemen implementeren

Expertsystemen kunnen met verschillende hulpmiddelen worden geïmplementeerd:

* Door ze rechtstreeks te programmeren in een programmeertaal op hoog niveau. Dit is geen goed idee, omdat het belangrijkste voordeel van een kennisgebaseerd systeem is dat kennis gescheiden is van inferentie. Bovendien zou een expert op het probleemdomein mogelijk regels moeten kunnen schrijven zonder de details van het inferentieproces te begrijpen.
* Met behulp van een **shell voor expertsystemen**, oftewel een systeem dat speciaal is ontworpen om te worden gevuld met kennis via een bepaalde kennisrepresentatietaal.

## ✍️ Oefening: inferentie over dieren

Bekijk [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) voor een voorbeeld van een expertsysteem met voorwaartse en achterwaartse inferentie.

> **Opmerking**: Dit voorbeeld is vrij eenvoudig en geeft alleen een idee van hoe een expertsysteem eruitziet. Zodra je zo'n systeem gaat maken, zul je pas na het bereiken van een bepaald aantal regels — ongeveer 200 of meer — enig *intelligent* gedrag opmerken. Op een gegeven moment worden de regels te ingewikkeld om allemaal te onthouden en vraag je je misschien af waarom een systeem bepaalde beslissingen neemt. Een belangrijk kenmerk van kennisgebaseerde systemen is echter dat je altijd kunt *uitleggen* hoe elke beslissing precies tot stand is gekomen.

## Ontologieën en het semantische web

Aan het einde van de twintigste eeuw was er een initiatief om kennisrepresentatie te gebruiken om internetbronnen te annoteren, zodat bronnen konden worden gevonden die overeenkwamen met zeer specifieke zoekopdrachten. Dit initiatief werd het **semantische web**, genoemd en was gebaseerd op een aantal concepten:

- Een speciale kennisrepresentatie op basis van **[beschrijvingslogica's](https://en.wikipedia.org/wiki/Description_logic)** (DL). Deze lijkt op framerepresentatie van kennis, omdat ze een hiërarchie van objecten met eigenschappen opbouwt, maar heeft formele logische semantiek en inferentie. Er bestaat een hele familie DL's, die een afweging maken tussen expressiviteit en de algoritmische complexiteit van inferentie.
- Gedistribueerde kennisrepresentatie, waarbij alle concepten worden weergegeven met een globale identificatiecode, een IRI genoemd, zodat kennis hiërarchieën kunnen vormen die zich over het internet uitstrekken.
- Een familie standaarden voor kennisbeschrijving: RDF (Resource Description Framework), RDFS (RDF Schema), en OWL (Web Ontology Language). RDF kan in verschillende tekstindelingen worden geschreven, zoals Turtle en RDF/XML, dus het is niet beperkt tot XML.

Een kernbegrip in het semantische web is het begrip **Ontologie**. Dit verwijst naar een expliciete specificatie van een probleemdomein met behulp van een formele kennisrepresentatie. De eenvoudigste ontologie kan slechts een hiërarchie van objecten in een probleemdomein zijn, maar complexere ontologieën bevatten ook regels die voor gevolgtrekkingen kunnen worden gebruikt.

RDF slaat elk feit op als een **triple**: onderwerp, predicaat, object. Onderwerpen en predicaten worden meestal aangeduid met IRI's, die eruitzien als webadressen. Het object kan een IRI of een gewone waarde zijn, zoals een datum. Deze illustratieve triples geven bijvoorbeeld een aanmaakdatum en een maker:

<img src="../../../../translated_images/nl/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ De `example.com` identifier voor de aanmaakdatum is illustratief en geen gestandaardiseerde term. De identifier voor de maker is een term uit de Dublin Core-vocabulaire.

RDF-triples lijken op de object-attribuut-waarde-drietallen uit een eerder deel van deze les, maar gebruiken andere namen. Het RDF-onderwerp vervult de rol van het eerdere object, het predicaat die van het attribuut en het RDF-object die van de waarde.

In een complexer geval kunnen we, als we een lijst van makers willen definiëren, enkele gegevensstructuren gebruiken die in RDF zijn gedefinieerd.

<img src="../../../../translated_images/nl/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> De bovenstaande diagrammen zijn van [Dmitry Soshnikov](http://soshnikov.com)

De ontwikkeling van het semantische web werd enigszins afgeremd door het succes van zoekmachines en technieken voor natuurlijke taalverwerking, waarmee gestructureerde gegevens uit tekst kunnen worden gehaald. Toch wordt er op sommige gebieden nog altijd veel moeite gedaan om ontologieën en kennisbanken bij te houden. Enkele projecten die het vermelden waard zijn:

* [WikiData](https://wikidata.org/) is een verzameling machineleesbare kennisbanken die bij Wikipedia horen. De meeste gegevens zijn afkomstig uit *infoboxen*, stukken gestructureerde inhoud op Wikipedia-pagina's. Je kunt [WikiData opvragen](https://query.wikidata.org/) met SPARQL, een speciale querytaal voor het semantische web. Hier is een voorbeeldquery die de populairste oogkleuren onder mensen weergeeft:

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

* [DBpedia](https://www.dbpedia.org/) is een vergelijkbaar initiatief als WikiData.

> ✅ Als je wilt experimenteren met het bouwen van je eigen ontologieën of het openen van bestaande, is er een geweldige visuele ontologie-editor genaamd [Protégé](https://protege.stanford.edu/). Download het programma of gebruik het online.

<img src="../../../../translated_images/nl/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web Protégé-editor geopend met de ontologie van de familie Romanov. Schermafbeelding van Dmitry Soshnikov*

## ✍️ Oefening: een familieontologie


Bekijk het [notebook over familieontologieën](FamilyOntology.ipynb) voor een voorbeeld van het gebruik van technieken uit het semantische web om over familierelaties te redeneren. We nemen een stamboom in het gangbare GEDCOM-formaat en een ontologie van familierelaties en bouwen een graaf van alle familierelaties voor een bepaalde groep personen.

## Microsoft Concept Graph

In de meeste gevallen worden ontologieën zorgvuldig met de hand gemaakt. Het is echter ook mogelijk om **ontologieën af te leiden** uit ongestructureerde gegevens, bijvoorbeeld uit teksten in natuurlijke taal.

Microsoft Research deed een poging daartoe, die resulteerde in [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (het onderzoeksproject Probase).

Het is een grote verzameling entiteiten die zijn gegroepeerd op basis van een `is-a` overervingsrelatie. Hiermee kunnen vragen worden beantwoord zoals "Wat is Microsoft?" Het antwoord kan dan bijvoorbeeld zijn: "een bedrijf met een waarschijnlijkheid van 0,87 en een merk met een waarschijnlijkheid van 0,75".

Het oorspronkelijke project publiceerde ook een downloadbaar tekstbestand met paren van entiteiten. De onderstaande oefening gebruikt ConceptNet in plaats van de oorspronkelijke Microsoft Concept Graph-API.

## ✍️ Oefening: een conceptgraaf

Probeer het [notebook over de conceptgraaf](MSConceptGraph.ipynb) om te ontdekken hoe relaties in ConceptNet kunnen helpen nieuwsartikelen in verschillende categorieën in te delen.

## Conclusie

Tegenwoordig wordt AI vaak gezien als synoniem voor *machine learning* of *neurale netwerken*. Een mens redeneert echter ook expliciet, iets wat neurale netwerken momenteel niet aankunnen. In echte projecten wordt expliciet redeneren nog steeds gebruikt voor taken waarbij uitleg nodig is of waarbij het gedrag van het systeem op een gecontroleerde manier moet kunnen worden aangepast.

## 🚀 Uitdaging

In het notebook over familieontologieën dat bij deze les hoort, kun je experimenteren met andere familierelaties. Probeer nieuwe verbanden tussen mensen in de stamboom te ontdekken.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Herhaling en zelfstudie

Doe online onderzoek naar gebieden waarop mensen hebben geprobeerd kennis te kwantificeren en te codificeren. Bekijk de taxonomie van Bloom en ga terug in de geschiedenis om te ontdekken hoe mensen hun wereld probeerden te begrijpen. Bekijk het werk van Linnaeus aan een taxonomie van organismen en bestudeer hoe Dmitri Mendelejev een manier ontwikkelde om chemische elementen te beschrijven en te groeperen. Welke andere interessante voorbeelden kun je vinden?

**Opdracht**: [Bouw een ontologie](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->