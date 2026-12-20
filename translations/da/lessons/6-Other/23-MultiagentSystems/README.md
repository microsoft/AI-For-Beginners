# Multiagentsystemer

En af de mulige måder at opnå intelligens på er den såkaldte **emergente** (eller **synergetiske**) tilgang, der bygger på, at den kombinerede adfærd hos mange relativt simple agenter kan føre til en samlet, mere kompleks (eller intelligent) adfærd hos systemet som helhed. Teoretisk bygger dette på principperne om [kollektiv intelligens](https://en.wikipedia.org/wiki/Collective_intelligence), [emergens](https://en.wikipedia.org/wiki/Emergentism) og [evolutionær kybernetik](https://en.wikipedia.org/wiki/Global_brain), som siger, at systemer på højere niveau opnår en form for merværdi, når de kombineres korrekt ud fra systemer på lavere niveau (det såkaldte *metasystemovergangsprincip*).

## [Quiz før forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Retningen **Multiagentsystemer** opstod inden for AI i 1990'erne som reaktion på internettets og de distribuerede systemers vækst. En af de klassiske lærebøger i AI, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), behandler klassisk AI ud fra et multiagentsystemperspektiv.

Centralt i multiagenttilgangen er begrebet **agent** – en enhed, der lever i et bestemt **miljø**, som den kan opfatte og påvirke. Det er en meget bred definition, og der findes mange forskellige typer og klassifikationer af agenter:

* Efter deres evne til at ræsonnere:
   - **Reaktive** agenter har som regel en enkel adfærd af typen anmodning-svar
   - **Deliberative** agenter bruger en form for logisk ræsonnering og/eller planlægningsevner
* Efter hvor agenten udfører sin kode:
   - **Statiske** agenter arbejder på en dedikeret netværksknude
   - **Mobile** agenter kan flytte deres kode mellem netværksknuder
* Efter deres adfærd:
   - **Passive agenter** har ingen specifikke mål. Sådanne agenter kan reagere på eksterne stimuli, men iværksætter ikke selv handlinger. 
   - **Aktive agenter** har mål, som de forfølger
   - **Kognitive agenter** omfatter kompleks planlægning og ræsonnering

Multiagentsystemer bruges i dag i en række anvendelser:

* I spil anvender mange ikke-spillerfigurer en eller anden form for AI og kan betragtes som intelligente agenter
* I videoproduktion udføres rendering af komplekse 3D-scener med menneskemængder typisk ved hjælp af multiagentsimulering
* Inden for systemmodellering bruges multiagenttilgangen til at simulere et komplekst systems adfærd. For eksempel er multiagenttilgangen blevet brugt med succes til at forudsige spredningen af COVID-19 på verdensplan. En lignende tilgang kan bruges til at modellere trafikken i en by og se, hvordan den reagerer på ændringer i trafikreglerne.
* I komplekse automatiseringssystemer kan hver enhed fungere som en uafhængig agent, hvilket gør hele systemet mindre monolitisk og mere robust.

Vi vil ikke bruge meget tid på at gå i dybden med multiagentsystemer, men ser på et eksempel på **multiagentmodellering**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) er et miljø til multiagentmodellering, der bygger på en modificeret version af programmeringssproget [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Sproget blev udviklet til at lære børn programmeringsbegreber, og det giver dig mulighed for at styre en agent kaldet en **skildpadde**, , som kan bevæge sig og efterlade et spor. Det gør det muligt at skabe komplekse geometriske figurer, hvilket er en meget visuel måde at forstå en agents adfærd på.

I NetLogo kan vi oprette mange skildpadder ved hjælp af `create-turtles` kommandoen. Derefter kan vi få alle skildpadderne til at udføre nogle handlinger (i eksemplet nedenfor bevæger hver skildpadde sig 10 trin fremad):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Det er selvfølgelig ikke interessant, hvis alle skildpadder gør det samme, så vi kan `ask` gruppere skildpadder, f.eks. dem, der befinder sig i nærheden af et bestemt punkt. Vi kan også oprette skildpadder af forskellige *racer* ved hjælp af `breed [cats cat]` kommandoen. Her er `cat` navnet på en race, og vi skal angive både entals- og flertalsformen, fordi forskellige kommandoer bruger forskellige former for tydelighedens skyld.

> ✅ Vi gennemgår ikke selve NetLogo-sproget – du kan besøge den fremragende ressource [Beginner's Interactive NetLogo Dictionary](https://ccl.northwestern.edu/netlogo/bind/) hvis du er interesseret i at lære mere.

Du kan [downloade](https://ccl.northwestern.edu/netlogo/download.shtml) og installere NetLogo for at prøve det.

### Modelbibliotek

En af de gode ting ved NetLogo er, at det indeholder et bibliotek med modeller, du kan prøve. Gå til **Fil &rightarrow; Modelbibliotek**, for at vælge mellem mange modelkategorier.

<img alt="NetLogo Models Library" src="../../../../../translated_images/da/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Skærmbillede af modelbiblioteket, taget af Dmitry Soshnikov

Du kan åbne en af modellerne, for eksempel **Biologi &rightarrow; Flokadfærd**.

### Hovedprincipper

Når du har åbnet modellen, kommer du til NetLogos hovedskærmbillede. Her er en eksempelmodel, der beskriver bestanden af ulve og får med begrænsede ressourcer (græs).

![NetLogos hovedskærmbillede](../../../../../translated_images/da/NetLogo-Main.32653711ec1a01b3.webp)

> Skærmbillede taget af Dmitry Soshnikov

På dette skærmbillede kan du se:

* Afsnittet **Grænseflade** som indeholder:
  - Hovedfeltet, hvor alle agenter befinder sig
  - Forskellige kontroller: knapper, skydere osv.
  - Grafer, som du kan bruge til at vise simuleringsparametre
* Fanen **Kode** som indeholder editoren, hvor du kan skrive et NetLogo-program

I de fleste tilfælde har grænsefladen en **Opsætning** -knap, der initialiserer simuleringens tilstand, og en **Kør** -knap, der starter udførelsen. De håndteres af tilsvarende hændelsesbehandlere i koden, som ser sådan ud:

```netlogo
to go
...
end
```

NetLogos verden består af følgende objekter:

* **Agenter** (skildpadder) der kan bevæge sig rundt i feltet og udføre handlinger. Du styrer agenter ved hjælp af `ask turtles [...]` syntaks, og koden i parenteserne udføres af alle agenter i *skildpaddetilstand*.
* **Felter** er firkantede områder i feltet, hvor agenterne lever. Du kan referere til alle agenter på det samme felt eller ændre feltfarver og andre egenskaber. Du kan også bruge `ask patches` til at udføre en handling.
* **Observatør** er en unik agent, der styrer verden. Alle knapbehandlere udføres i *observatørtilstand*.

> **Bemærk:** I NetLogo `ask` giver kommandoerne til hver agent i en gruppe (såsom alle skildpadder) én ad gangen i tilfældig rækkefølge, ikke alle på én gang. Rækkefølgen kan påvirke resultaterne (se [NetLogo-programmeringsvejledningen](https://docs.netlogo.org/programming.html#ask)). Alligevel er det nok at skrive lidt kode til de enkelte agenter for at skabe kompleks adfærd i simuleringen som helhed.

### Flokadfærd

Lad os som eksempel på multiagentadfærd se på **[flokadfærd](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Flokadfærd er et komplekst mønster, der minder meget om den måde, fugleflokke flyver på. Når man ser dem flyve, kan man tro, at de følger en form for kollektiv algoritme eller besidder en form for *kollektiv intelligens*. Denne komplekse adfærd opstår imidlertid, når hver enkelt agent (i dette tilfælde en *fugl*) kun observerer nogle andre agenter tæt på sig og følger tre enkle regler:

* **Retningsjustering** – den styrer mod den gennemsnitlige retning for de omkringliggende agenter
* **Sammenhold** – den forsøger at styre mod naboernes gennemsnitlige position (*langtrækkende tiltrækning*)
* **Adskillelse** – når den kommer for tæt på andre fugle, forsøger den at bevæge sig væk (*kortrækkende frastødning*)

Du kan køre flokadfærdseksemplet og observere adfærden. Du kan også justere parametre som *graden af adskillelse*, eller *synsvidden*, som bestemmer, hvor langt hver fugl kan se. Bemærk, at hvis du sænker synsvidden til 0, bliver alle fugle blinde, og flokadfærden ophører. Hvis du sænker adskillelsen til 0, samles alle fuglene i en lige linje.

> ✅ Skift til fanen **Kode** og se, hvor flokadfærdens tre regler (retningsjustering, sammenhold og adskillelse) er implementeret i koden. Bemærk, at vi kun henviser til de agenter, der er inden for synsvidde.

### Andre modeller, du kan se

Der er et par flere interessante modeller, du kan eksperimentere med:

* **Kunst &rightarrow; Fyrværkeri** viser, hvordan et fyrværkeri kan betragtes som en kollektiv adfærd hos individuelle fyrværkeristråler
* **Samfundsvidenskab &rightarrow; Trafik – grundlæggende** og **Samfundsvidenskab &rightarrow; Trafiknet** viser en model af bytrafik i et 1D- og 2D-net med eller uden trafiklys. Hver bil i simuleringen følger disse regler:
   - Hvis der er fri bane foran den, accelererer den (op til en bestemt tophastighed)
   - Hvis den ser en forhindring foran sig, bremser den (og du kan justere, hvor langt en fører kan se)
* **Samfundsvidenskab &rightarrow; Cocktailparty** viser, hvordan mennesker grupperer sig ved et cocktailparty. Du kan finde den kombination af parametre, der giver den hurtigste stigning i gruppens lykke.

Som du kan se ud fra disse eksempler, kan multiagentsimuleringer være en meget nyttig måde at forstå adfærden hos et komplekst system bestående af individer, der følger den samme eller en lignende logik. De kan også bruges til at styre virtuelle agenter såsom [NPC'er](https://en.wikipedia.org/wiki/NPC) i computerspil eller agenter i 3D-animerede verdener.

## Deliberative agenter

De agenter, der er beskrevet ovenfor, er meget simple og reagerer på ændringer i miljøet ved hjælp af en eller anden algoritme. De er derfor **reaktive agenter**. Nogle gange kan agenter imidlertid ræsonnere og planlægge deres handlinger; i så fald kaldes de **deliberative**.

Et hypotetisk eksempel er en personlig agent, der bliver bedt om at planlægge en rejse. Den kunne kontakte andre agenter, som den har tilladelse til at bruge, såsom agenter for flyselskaber og hoteller, for at finde ledige flyafgange og hotelpriser og forsøge at forhandle en god pris. Før den bestiller eller betaler noget, bør den vise planen til sin ejer og vente på udtrykkelig godkendelse. Dens adgang og handlinger bør begrænses til det, opgaven kræver.

For at gøre det skal agenter kunne **kommunikere**. For at kommunikationen kan lykkes, har de brug for:

* Nogle **standardsprog til udveksling af viden**, såsom [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) og [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Disse sprog er udformet på grundlag af [teorien om talehandlinger](https://en.wikipedia.org/wiki/Speech_act).
* Disse sprog bør også omfatte nogle **forhandlingsprotokoller**, baseret på forskellige **auktionstyper**.
* En **fælles ontologi** at bruge, så de henviser til de samme begreber med kendskab til deres semantik
* En måde at **finde ud af** hvad forskellige agenter kan gøre, også baseret på en form for ontologi

Deliberative agenter er langt mere komplekse end reaktive agenter, fordi de ikke kun reagerer på ændringer i miljøet, men også skal kunne *iværksætte* handlinger. En af de foreslåede arkitekturer for deliberative agenter er den såkaldte Belief-Desire-Intention- (BDI) agent:

* **Overbevisninger** udgør en samling viden om agentens miljø. Den kan struktureres som en vidensbase eller et sæt regler, som en agent kan anvende i en bestemt situation i miljøet.
* **Ønsker** definerer, hvad en agent vil gøre, dvs. dens mål. Målet for den personlige assistentagent ovenfor er for eksempel at planlægge en rejse, som dens ejer godkender, mens målet for en hotelagent er at maksimere fortjenesten.
* **Intentioner** er specifikke handlinger, som en agent planlægger at udføre for at nå sine mål. Handlinger ændrer typisk miljøet og fører til kommunikation med andre agenter.

Der findes platforme til at bygge multiagentsystemer, såsom [JADE](https://jade.tilab.com/). [Denne artikel](https://arxiv.org/pdf/2007.08961) indeholder en gennemgang af multiagentplatforme samt en kort historik over multiagentsystemer og deres forskellige anvendelsesscenarier.

## Konklusion

Multiagentsystemer kan have meget forskellige former og bruges i mange forskellige anvendelser. 
De fokuserer alle typisk på den enkelte agents enklere adfærd og opnår en mere kompleks adfærd i systemet som helhed på grund af en **synergieffekt**.

## 🚀 Udfordring

Tag denne lektion med ud i den virkelige verden, og prøv at udtænke et multiagentsystem, der kan løse et problem. Hvad skulle et multiagentsystem for eksempel gøre for at optimere en skolebusrute? Hvordan kunne det fungere i et bageri?

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Gennemgang og selvstudium

Undersøg, hvordan denne type system bruges i industrien. Vælg et område såsom produktion eller videospilbranchen, og find ud af, hvordan multiagentsystemer kan bruges til at løse særlige problemer.

## [NetLogo-opgave](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->