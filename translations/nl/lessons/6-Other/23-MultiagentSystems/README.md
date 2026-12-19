# Multi-agentsystemen

Een van de mogelijke manieren om intelligentie te bereiken is de zogenoemde **emergente** (of **synergetische**) benadering, die gebaseerd is op het feit dat het gecombineerde gedrag van veel relatief eenvoudige agents kan leiden tot het complexere gedrag van het systeem als geheel (of intelligente) gedrag van het systeem als geheel. Theoretisch is dit gebaseerd op de principes van [Collectieve intelligentie](https://en.wikipedia.org/wiki/Collective_intelligence), [Emergentisme](https://en.wikipedia.org/wiki/Emergentism) en [Evolutionaire cybernetica](https://en.wikipedia.org/wiki/Global_brain), die stellen dat systemen op een hoger niveau een soort toegevoegde waarde krijgen wanneer ze op de juiste manier worden samengesteld uit systemen op een lager niveau (het zogenoemde *principe van metasysteemtransitie*).

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/45)

De richting van **multi-agentsystemen** is in de jaren 90 in AI ontstaan als reactie op de groei van internet en gedistribueerde systemen. Een van de klassieke AI-leerboeken, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), behandelt klassieke AI vanuit het perspectief van multi-agentsystemen.

Centraal in de multi-agentbenadering staat het begrip **agent** - een entiteit die in een bepaalde **omgeving**, leeft, die de agent kan waarnemen en waarop deze kan reageren. Dit is een zeer brede definitie; er zijn veel verschillende typen en classificaties van agents:

* Op basis van hun redeneervermogen:
   - **Reactieve** agents vertonen doorgaans eenvoudig gedrag van het type verzoek en antwoord
   - **Deliberatieve** agents gebruiken een vorm van logisch redeneren en/of planningsmogelijkheden
* Op basis van de locatie waar de agent zijn code uitvoert:
   - **Statische** agents werken op een speciaal daarvoor bestemd netwerkknooppunt
   - **Mobiele** agents kunnen hun code tussen netwerkknooppunten verplaatsen
* Op basis van hun gedrag:
   - **Passieve agents** hebben geen specifieke doelen. Zulke agents kunnen reageren op externe prikkels, maar ondernemen zelf geen acties. 
   - **Actieve agents** hebben doelen die ze nastreven
   - **Cognitieve agents** maken gebruik van complexe planning en redenering

Multi-agentsystemen worden tegenwoordig in allerlei toepassingen gebruikt:

* In games gebruiken veel niet-speelbare personages een vorm van AI en kunnen ze worden beschouwd als intelligente agents
* Bij videoproductie wordt het renderen van complexe 3D-scènes met menigten doorgaans uitgevoerd met behulp van multi-agentsimulatie
* Bij systeemmodellering wordt de multi-agentbenadering gebruikt om het gedrag van een complex model te simuleren. Zo is deze benadering met succes gebruikt om de wereldwijde verspreiding van COVID-19 te voorspellen. Een vergelijkbare aanpak kan worden gebruikt om het verkeer in een stad te modelleren en te bekijken hoe dat reageert op veranderingen in de verkeersregels.
* In complexe automatiseringssystemen kan elk apparaat als een onafhankelijke agent functioneren, waardoor het hele systeem minder monolithisch en robuuster wordt.

We gaan niet uitgebreid in op multi-agentsystemen, maar bekijken één voorbeeld van **multi-agentmodellering**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) is een omgeving voor multi-agentmodellering, gebaseerd op een aangepaste versie van de [Logo-](https://en.wikipedia.org/wiki/Logo_(programming_language)) programmeertaal. Deze taal is ontwikkeld om programmeerconcepten aan kinderen te leren en maakt het mogelijk een agent genaamd **schildpad**, te besturen, die zich kan verplaatsen en daarbij een spoor achterlaat. Zo kunnen complexe geometrische figuren worden gemaakt, een zeer visuele manier om het gedrag van een agent te begrijpen.

In NetLogo kunnen we met de `create-turtles` opdracht veel schildpadden aanmaken. Vervolgens kunnen we alle schildpadden opdracht geven bepaalde acties uit te voeren (in het onderstaande voorbeeld beweegt elke schildpad 10 stappen vooruit):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Natuurlijk is het niet interessant als alle schildpadden hetzelfde doen, dus kunnen we `ask` schildpadden in groepen verdelen, bijvoorbeeld die in de buurt van een bepaald punt. We kunnen ook schildpadden van verschillende *rassen* aanmaken met de `breed [cats cat]` opdracht. Hier is `cat` de naam van een ras; we moeten zowel het enkelvoud als het meervoud opgeven, omdat verschillende opdrachten voor de duidelijkheid verschillende vormen gebruiken.

> ✅ We gaan niet de NetLogo-taal zelf leren; je kunt de uitstekende [Interactieve NetLogo-woordenlijst voor beginners](https://ccl.northwestern.edu/netlogo/bind/) raadplegen als je meer wilt leren.

Je kunt NetLogo [downloaden](https://ccl.northwestern.edu/netlogo/download.shtml) en installeren om ermee aan de slag te gaan.

### Modellenbibliotheek

Een groot voordeel van NetLogo is dat het een bibliotheek met werkende modellen bevat die je kunt uitproberen. Ga naar **Bestand &rightarrow; Modellenbibliotheek**, om uit allerlei modelcategorieën te kiezen.

<img alt="NetLogo Models Library" src="../../../../../translated_images/nl/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Schermafbeelding van de modellenbibliotheek door Dmitry Soshnikov

Je kunt een van de modellen openen, bijvoorbeeld **Biologie &rightarrow; Groepsvlucht**.

### Belangrijkste principes

Na het openen van het model kom je op het hoofdscherm van NetLogo. Hieronder staat een voorbeeldmodel dat de populatie wolven en schapen beschrijft bij een beperkte hoeveelheid hulpbronnen: (gras).

![Hoofdscherm van NetLogo](../../../../../translated_images/nl/NetLogo-Main.32653711ec1a01b3.webp)

> Schermafbeelding door Dmitry Soshnikov

Op dit scherm zie je:

* het gedeelte **Interface** met daarin:
  - Het hoofdveld waarin alle agents zich bevinden
  - Verschillende bedieningselementen: knoppen, schuifregelaars enzovoort
  - Grafieken waarmee je simulatieparameters kunt weergeven
* het tabblad **Code** met de editor waarin je een NetLogo-programma kunt typen

In de meeste gevallen bevat de interface een knop **Setup** waarmee de simulatiestatus wordt geïnitialiseerd, en een knop **Go** waarmee de uitvoering wordt gestart. Deze worden afgehandeld door de bijbehorende handlers in de code, die er als volgt uitzien:

```netlogo
to go
...
end
```

De wereld van NetLogo bestaat uit de volgende objecten:

* **Agents** (schildpadden) die zich over het veld kunnen bewegen en iets kunnen doen. Je geeft agents opdrachten met behulp van de `ask turtles [...]` syntaxis; de code tussen haakjes wordt uitgevoerd door alle agents in de *schildpadmodus*.
* **Patches** zijn vierkante gebieden van het veld waarop agents leven. Je kunt verwijzen naar alle agents op dezelfde patch of de kleuren en andere eigenschappen van patches wijzigen. Je kunt ook `ask patches` iets laten doen.
* **Waarnemer** is een unieke agent die de wereld bestuurt. Alle knophandlers worden uitgevoerd in de *waarnemersmodus*.

> **Opmerking:** In NetLogo geeft `ask` opdrachten aan elke agent in een groep (zoals alle schildpadden) één voor één, in willekeurige volgorde, en niet allemaal tegelijk. De volgorde kan de resultaten beïnvloeden (zie de [programmeergids van NetLogo](https://docs.netlogo.org/programming.html#ask)). Toch is een beetje code voor individuele agents voldoende om als geheel complex gedrag in de simulatie te creëren.

### Groepsvlucht

Laten we als voorbeeld van multi-agentgedrag **[groepsvlucht](https://en.wikipedia.org/wiki/Flocking_(behavior))**. bekijken. Groepsvlucht is een complex patroon dat sterk lijkt op de manier waarop zwermen vogels vliegen. Als je ze ziet vliegen, kun je denken dat ze een soort collectief algoritme volgen of een vorm van *collectieve intelligentie*. bezitten. Dit complexe gedrag ontstaat echter doordat elke individuele agent (in dit geval een *vogel*) slechts enkele andere agents op korte afstand waarneemt en drie eenvoudige regels volgt:

* **Uitlijning** - de vogel stuurt in de richting van de gemiddelde koers van naburige agents
* **Samenhang** - de vogel probeert naar de gemiddelde positie van de buren te sturen (*aantrekking over lange afstand*)
* **Scheiding** - als andere vogels te dichtbij komen, probeert de vogel afstand te nemen (*afstoting over korte afstand*)

Je kunt het groepsvluchtvoorbeeld uitvoeren en het gedrag bekijken. Je kunt ook parameters aanpassen, zoals de *mate van scheiding*, of het *gezichtsveld*, dat bepaalt hoe ver elke vogel kan zien. Merk op dat als je het gezichtsveld op 0 zet, alle vogels blind worden en de groepsvlucht stopt. Als je de scheiding op 0 zet, verzamelen alle vogels zich in een rechte lijn.

> ✅ Ga naar het tabblad **Code** en bekijk waar de drie regels voor groepsvlucht (uitlijning, samenhang en scheiding) in de code zijn geïmplementeerd. Let erop dat we alleen verwijzen naar agents die in het zicht zijn.

### Andere modellen om te bekijken

Er zijn nog enkele interessante modellen waarmee je kunt experimenteren:

* **Kunst &rightarrow; Vuurwerk** laat zien hoe vuurwerk kan worden beschouwd als collectief gedrag van afzonderlijke vuurstralen
* **Sociale wetenschappen &rightarrow; Verkeer basis** en **Sociale wetenschappen &rightarrow; Verkeersrooster** tonen een verkeersmodel van een stad op een 1D- en 2D-rooster, met of zonder verkeerslichten. Elke auto in de simulatie volgt de volgende regels:
   - Als de ruimte voor de auto vrij is, versnelt deze (tot een bepaalde maximumsnelheid)
   - Als de auto een obstakel voor zich ziet, remt deze af (en je kunt instellen hoe ver een bestuurder kan kijken)
* **Sociale wetenschappen &rightarrow; Feestje** laat zien hoe mensen zich tijdens een cocktailparty in groepjes verzamelen. Je kunt de combinatie van parameters vinden die ervoor zorgt dat het geluk van de groep het snelst toeneemt.

Zoals je aan deze voorbeelden kunt zien, kunnen multi-agentsimulaties heel nuttig zijn om het gedrag te begrijpen van een complex systeem dat bestaat uit individuen die dezelfde of vergelijkbare logica volgen. Ze kunnen ook worden gebruikt om virtuele agents aan te sturen, zoals [NPC's](https://en.wikipedia.org/wiki/NPC) in computerspellen of agents in 3D-geanimeerde werelden.

## Deliberatieve agents

De hierboven beschreven agents zijn heel eenvoudig en reageren met een soort algoritme op veranderingen in de omgeving. Het zijn dus **reactieve agents**. Soms kunnen agents echter redeneren en hun acties plannen; in dat geval worden ze **deliberatief**.

Een hypothetisch voorbeeld is een persoonlijke agent die de opdracht krijgt een reis te plannen. Deze kan contact opnemen met andere agents die hij mag gebruiken, zoals agents van luchtvaartmaatschappijen en hotels, om beschikbare vluchten en hotelprijzen te vinden en te proberen een goede prijs te bedingen. Voordat de agent iets boekt of betaalt, moet deze het plan aan de eigenaar voorleggen en wachten op diens uitdrukkelijke toestemming. De toegang en acties van de agent moeten beperkt blijven tot wat voor de taak nodig is.

Daarvoor moeten agents met elkaar **communiceren**. Voor succesvolle communicatie hebben ze het volgende nodig:

* Enkele **standaardtalen om kennis uit te wisselen**, zoals [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) en [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Deze talen zijn ontworpen op basis van de [theorie van taalhandelingen](https://en.wikipedia.org/wiki/Speech_act).
* Ook moeten deze talen enkele **onderhandelingsprotocollen**, bevatten, gebaseerd op verschillende **veilingtypen**.
* Een **gemeenschappelijke ontologie** om te gebruiken, zodat ze naar dezelfde concepten verwijzen en de betekenis ervan kennen
* Een manier om te **ontdekken** wat verschillende agents kunnen doen, eveneens op basis van een soort ontologie

Deliberatieve agents zijn veel complexer dan reactieve agents, omdat ze niet alleen op veranderingen in de omgeving reageren, maar ook in staat moeten zijn om zelf acties te *initiëren* . Een van de voorgestelde architecturen voor deliberatieve agents is de zogenoemde Belief-Desire-Intention- (BDI) agent:

* **Overtuigingen** vormen een verzameling kennis over de omgeving van een agent. Deze kan worden gestructureerd als een kennisbank of als een verzameling regels die een agent kan toepassen op een specifieke situatie in de omgeving.
* **Verlangens** bepalen wat een agent wil doen, oftewel zijn doelen. Het doel van de hierboven beschreven persoonlijke assistent is bijvoorbeeld een reis te plannen die de eigenaar goedkeurt, terwijl het doel van een hotelagent is de winst te maximaliseren.
* **Intenties** zijn specifieke acties die een agent van plan is uit te voeren om zijn doelen te bereiken. Acties veranderen doorgaans de omgeving en leiden tot communicatie met andere agents.

Er zijn platforms beschikbaar om multi-agentsystemen te bouwen, zoals [JADE](https://jade.tilab.com/). [Dit artikel](https://arxiv.org/pdf/2007.08961) bevat een overzicht van platforms voor multi-agentsystemen, met een korte geschiedenis van multi-agentsystemen en de verschillende toepassingsscenario's.

## Conclusie

Multi-agentsystemen kunnen heel verschillende vormen aannemen en voor allerlei toepassingen worden gebruikt. 
Ze richten zich allemaal doorgaans op het eenvoudigere gedrag van een individuele agent en bereiken complexer gedrag van het systeem als geheel dankzij het **synergetische effect**.

## 🚀 Uitdaging

Pas deze les toe op de echte wereld en bedenk een multi-agentsysteem dat een probleem kan oplossen. Wat zou een multi-agentsysteem bijvoorbeeld moeten doen om een schoolbusroute te optimaliseren? Hoe zou het in een bakkerij kunnen werken?

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Herhaling en zelfstudie

Bestudeer hoe dit type systeem in de industrie wordt gebruikt. Kies een domein, zoals de maakindustrie of de videogame-industrie, en ontdek hoe multi-agentsystemen kunnen worden ingezet om specifieke problemen op te lossen.

## [NetLogo-opdracht](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->