# Introduktion til AI

![Opsummering af indholdet om introduktion til AI i en doodle](../../../../translated_images/da/ai-intro.bf28d1ac4235881c.webp)

> Sketchnote af [Tomomi Imura](https://twitter.com/girlie_mac)

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Kunstig intelligens** (forkortet AI) er en spændende videnskabelig disciplin, der undersøger, hvordan vi kan få computere til at udvise intelligent adfærd, f.eks. udføre de ting, som mennesker er gode til.

Oprindeligt blev computere opfundet af [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) til at udføre beregninger efter en veldefineret fremgangsmåde – en algoritme. Moderne computere følger stadig den samme idé om kontrollerede beregninger, selvom de er betydeligt mere avancerede end den oprindelige model, der blev foreslået i det 19. århundrede. Derfor er det muligt at programmere en computer til at gøre noget, hvis vi kender den præcise rækkefølge af trin, vi skal udføre for at nå målet.

![Foto af en person](../../../../translated_images/da/dsh_age.d212a30d4e54fb5f.webp)

> Foto af [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ Det er svært at udtrykke et skøn over en persons alder ud fra et fotografi som et fuldstændigt sæt eksplicitte regler. Et skøn kan være forkert eller forudindtaget, så det bør ikke betragtes som personens bekræftede alder.

---

Der er dog nogle opgaver, hvor det er svært at opstille fuldstændige regler. Forestil dig, at du skal anslå en persons alder ud fra et fotografi. I stedet for håndskrevne regler kan en computer lære ud fra mange fotografier, hvor den korrekte alder er angivet. Denne tilgang kaldes **maskinlæring**, og du kommer til at lære om det senere i denne lektion. Dens skøn kan stadig være unøjagtige.

✅ Tænk på nogle opgaver, du kunne overlade til en computer, og som ville have gavn af AI. Overvej finanssektoren, medicin og kunst – hvordan får disse områder gavn af AI i dag?

## Svag AI vs. stærk AI

Svag AI | Stærk AI
---------------------------------------|-------------------------------------
Svag AI henviser til AI-systemer, der er designet og trænet til en bestemt opgave eller en snæver gruppe af opgaver.|Stærk AI, eller kunstig generel intelligens (AGI), henviser til AI-systemer med intelligens og forståelse på menneskeligt niveau.
Disse AI-systemer kan udføre de opgaver, de er bygget eller trænet til, ofte rigtig godt, men det er i sig selv ikke ensbetydende med generel intelligens på menneskeligt niveau.|Definitionerne varierer, men AGI henviser generelt til evnen til at lære og udføre en bred vifte af intellektuelle opgaver. Bevidsthed er et særskilt og omdiskuteret spørgsmål, ikke et krav, man er enig om.
Eksempler på svag AI omfatter virtuelle assistenter som Siri eller Alexa, anbefalingsalgoritmer, der bruges af streamingtjenester, og chatbots, der er designet til bestemte kundeserviceopgaver.|At opnå stærk AI er et langsigtet mål for AI-forskningen og ville kræve udvikling af AI-systemer, der kan ræsonnere, lære, forstå og tilpasse sig på tværs af en lang række opgaver og sammenhænge.
Svag AI er højt specialiseret og besidder ikke menneskelignende kognitive evner eller generelle evner til problemløsning uden for sit snævre område.|Stærk AI er i øjeblikket et teoretisk begreb, og intet AI-system har nået dette niveau af generel intelligens.

Læs mere om **[Kunstig generel intelligens](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (AGI).
## Definitionen på intelligens og Turing-testen

Et af problemerne ved begrebet **[intelligens](https://en.wikipedia.org/wiki/Intelligence)** er, at der ikke findes nogen klar definition af det. Man kan argumentere for, at intelligens hænger sammen med **abstrakt tænkning**, eller **selvbevidsthed**, men vi kan ikke definere det præcist.

![Foto af en kat](../../../../translated_images/da/photo-cat.8c8e8fb760ffe457.webp)

> [Foto](https://unsplash.com/photos/75715CVEJhI) af [Amber Kipp](https://unsplash.com/@sadmax) fra Unsplash

Hvis du vil se, hvor tvetydigt begrebet *intelligens*, er, kan du prøve at svare på spørgsmålet: "Er en kat intelligent?". Forskellige mennesker har en tendens til at svare forskelligt på spørgsmålet, da der ikke findes en universelt accepteret test, der kan bevise, om påstanden er sand. Og hvis du mener, at der gør – så prøv at lade din kat tage en IQ-test...

✅ Brug et øjeblik på at overveje, hvordan du definerer intelligens. Er en krage, der kan løse en labyrint og finde noget mad, intelligent? Er et barn intelligent?

---

Når forskere diskuterer AGI, overvejer de, hvordan man kan evaluere et systems evner. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) foreslog et imitationsspil, der nu almindeligvis kaldes **[Turing-testen](https://en.wikipedia.org/wiki/Turing_test)**. I én version forsøger en menneskelig dommer gennem en tekstsamtale at skelne mellem en computer og en person. Resultatet måler præstationen i den situation; det beviser ikke i sig selv generel intelligens eller bevidsthed.

> En chatbot ved navn [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), der blev udviklet i Sankt Petersborg, var tæt på at bestå Turing-testen i 2014 ved hjælp af et smart personlighedstrick. Den oplyste på forhånd, at den var en 13-årig ukrainsk dreng, hvilket kunne forklare den manglende viden og visse uoverensstemmelser i teksten. Boten overbeviste 30 % af dommerne om, at den var menneskelig, efter en dialog på 5 minutter – en måling, som Turing mente, en maskine ville kunne bestå inden år 2000. Man bør dog forstå, at dette ikke betyder, at vi har skabt et intelligent system, eller at et computersystem har narret den menneskelige spørger – systemet narrede ikke menneskene, men det gjorde botens skabere!

✅ Er du nogensinde blevet narret af en chatbot til at tro, at du talte med et menneske? Hvordan overbeviste den dig?

## Forskellige tilgange til AI

Hvis vi vil have en computer til at opføre sig som et menneske, skal vi på en eller anden måde modellere vores måde at tænke på inde i computeren. Derfor må vi prøve at forstå, hvad der gør et menneske intelligent.

> For at kunne programmere intelligens ind i en maskine skal vi forstå, hvordan vores egne beslutningsprocesser fungerer. Hvis du prøver at kigge lidt indad, vil du opdage, at nogle processer foregår ubevidst – vi kan f.eks. skelne mellem en kat og en hund uden at tænke over det – mens andre indebærer ræsonnement.

Der er to mulige tilgange til dette problem:

Top-down-tilgang (Symbolsk ræsonnement) | Bottom-up-tilgang (Neurale netværk)
---------------------------------------|-------------------------------------
En top-down-tilgang modellerer den måde, en person ræsonnerer på for at løse et problem. Den indebærer, at man udleder **viden** fra et menneske og repræsenterer den i et computerlæsbart format. Vi skal også udvikle en måde at modellere **ræsonnement** i en computer på. | En bottom-up-tilgang modellerer strukturen i den menneskelige hjerne, som består af et enormt antal simple enheder kaldet **neuroner**. Hver neuron fungerer som et vægtet gennemsnit af sine input, og vi kan træne et netværk af neuroner til at løse nyttige problemer ved at give det **træningsdata**.

Der findes også andre mulige tilgange til intelligens:

* En **emergent**, **synergetisk** eller **multiagenttilgang** bygger på, at kompleks intelligent adfærd kan opstå gennem samspil mellem et stort antal simple agenter. Ifølge [evolutionær kybernetik](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics)kan intelligens *opstå* fra enklere, reaktiv adfærd i processen med en *metasystemovergang*.

* En **evolutionær tilgang**, eller **genetisk algoritme** er en optimeringsproces, der bygger på evolutionens principper.

Vi vil se nærmere på disse tilgange senere i kurset, men lige nu fokuserer vi på de to hovedretninger: top-down og bottom-up.

### Top-down-tilgangen

I en **top-down-tilgang**, forsøger vi at modellere vores ræsonnement. Fordi vi kan følge vores tanker, når vi ræsonnerer, kan vi forsøge at formalisere denne proces og programmere den i computeren. Dette kaldes **symbolsk ræsonnement**.

Folk har ofte nogle regler i hovedet, der styrer deres beslutningsprocesser. Når en læge f.eks. undersøger en patient, kan lægen bemærke, at personen har feber, og derfor kan der være en betændelsestilstand i kroppen. Ved at anvende et stort sæt regler på et bestemt problem kan en læge måske nå frem til den endelige diagnose.

Denne tilgang bygger i høj grad på **vidensrepræsentation** og **ræsonnement**. Det kan være svært at udlede viden fra en menneskelig ekspert, fordi folk ikke altid kan forklare hvert trin i en beslutning. For opgaver som at anslå en persons alder ud fra et fotografi kan det være særligt udfordrende at skrive et fuldstændigt og pålideligt sæt regler.

### Bottom-up-tilgangen

Alternativt kan vi forsøge at modellere de enkleste elementer i hjernen – en neuron. Vi kan konstruere et såkaldt **kunstigt neuralt netværk** i en computer og derefter forsøge at lære det at løse problemer ved at give det eksempler. Denne proces minder om den måde, et nyfødt barn lærer sine omgivelser at kende på ved at observere dem.

✅ Undersøg lidt, hvordan babyer lærer. Hvad er de grundlæggende elementer i en babys hjerne?

> | Hvad med ML?         |      |
> |--------------|-----------|
> | Den del af kunstig intelligens, der bygger på, at computere lærer at løse et problem ud fra data, kaldes **maskinlæring**. Vi kommer ikke ind på klassisk maskinlæring på dette kursus – vi henviser i stedet til et særskilt [Maskinlæring for begyndere](http://aka.ms/ml-beginners) kursusforløb. |   ![ML for begyndere](../../../../translated_images/da/ml-for-beginners.9e4fed176fd5817d.webp)    |

## En kort AI-historie

Kunstig intelligens opstod som fagområde midt i det tyvende århundrede. I begyndelsen var symbolsk ræsonnement en dominerende tilgang, og den førte til en række vigtige succeser, såsom ekspertsystemer – computerprogrammer, der kunne fungere som eksperter inden for nogle afgrænsede problemområder. Det blev dog snart klart, at denne tilgang ikke skalerer særlig godt. Det viste sig at være en meget kompleks opgave at udlede viden fra en ekspert, repræsentere den i en computer og holde vidensbasen korrekt, og i mange tilfælde var det for dyrt til at være praktisk. Dette førte til den såkaldte [AI-vinter](https://en.wikipedia.org/wiki/AI_winter) i 1970'erne.

<img alt="Brief History of AI" src="../../../../translated_images/da/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Billede af [Dmitry Soshnikov](http://soshnikov.com)

Med tiden blev computerressourcer billigere, og der blev adgang til flere data, så neurale netværk begyndte at opnå imponerende resultater på niveau med mennesker på mange områder, såsom computersyn og talegenkendelse. I det seneste årti er begrebet kunstig intelligens for det meste blevet brugt som synonym for neurale netværk, fordi de fleste af de AI-succeser, vi hører om, bygger på dem.

Vi kan f.eks. se, hvordan tilgange har ændret sig inden for udviklingen af computerprogrammer, der spiller skak:

* De tidlige skakprogrammer byggede på søgning – programmet forsøgte eksplicit at forudsige en modstanders mulige træk et bestemt antal træk frem og valgte et optimalt træk ud fra den bedste position, man kunne opnå efter nogle få træk. Det førte til udviklingen af den såkaldte [alpha-beta-beskæring](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) søgealgoritme.
* Søgestrategier fungerer godt i slutningen af et spil, hvor søgeområdet er begrænset af et lille antal mulige træk. I begyndelsen af spillet er søgeområdet dog enormt, og algoritmen kan forbedres ved at lære af eksisterende kampe mellem menneskelige spillere. I senere forsøg brugte man såkaldt [casebaseret ræsonnement](https://en.wikipedia.org/wiki/Case-based_reasoning), hvor programmet søgte efter situationer i vidensbasen, som lignede den aktuelle spilstilling meget.
* Moderne programmer, der besejrer menneskelige spillere, bygger på neurale netværk og [forstærkningslæring](https://en.wikipedia.org/wiki/Reinforcement_learning), hvor programmerne lærer at spille udelukkende ved at spille mod sig selv i lang tid og lære af deres egne fejl – omtrent som mennesker gør, når de lærer at spille skak. Et computerprogram kan dog spille mange flere spil på meget kortere tid og kan derfor lære meget hurtigere.

✅ Undersøg lidt, hvilke andre spil AI har spillet.

På samme måde kan vi se, hvordan tilgangen til at skabe "talende programmer" (der måske kan bestå Turing-testen) har ændret sig:

* Tidlige programmer af denne type, såsom [Eliza](https://en.wikipedia.org/wiki/ELIZA), byggede på meget enkle grammatiske regler og omformulering af input-sætningen til et spørgsmål.
* Stemmeassistenter som Siri eller Alexa er hybridsystemer. De bruger neurale netværk til at omdanne tale til tekst og genkende vores hensigt og anvender derefter en form for ræsonnement eller eksplicitte algoritmer til at udføre de ønskede handlinger. Produkter på dette område ændrer sig hurtigt: Microsoft udfasede Cortana i 2023 og 2024, og Google begyndte i september 2026 at erstatte Google Assistant med Gemini på telefoner.
* Moderne store sprogmodeller kan generere dialog om mange emner. Applikationer kan kombinere dem med værktøjer eller andre komponenter, og deres flydende svar kan stadig være forkerte.

<img alt="the Turing test's evolution" src="../../../../translated_images/da/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Billede af Dmitry Soshnikov, [foto](https://unsplash.com/photos/r8LmVbUKgns) af [Marina Abrosimova](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Nyere AI-forskning

Den enorme vækst i forskningen i neurale netværk begyndte omkring 2010, da store offentligt tilgængelige datasæt begyndte at blive tilgængelige. En enorm samling billeder kaldet [ImageNet](https://en.wikipedia.org/wiki/ImageNet), der indeholder omkring 14 millioner annoterede billeder, gav anledning til [ImageNet Large Scale Visual Recognition Challenge](https://image-net.org/challenges/LSVRC/).

![ILSVRC-nøjagtighed](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Billede af [Dmitry Soshnikov](http://soshnikov.com)

I 2012, [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) viste effektiviteten af dybe [konvolutionelle neurale netværk](../4-ComputerVision/07-ConvNets/README.md) til billedklassifikation på ImageNet. CNN'er var blevet brugt til billedklassifikation før 2012. I 2015 opnåede ResNet-arkitekturen en yderligere forbedring på benchmarken for billedklassifikation på ImageNet ([ResNet-artiklen](https://doi.org/10.1109/CVPR.2016.90)).

Siden da har neurale netværk vist meget gode resultater inden for mange opgaver:

---

År | Rapporterede benchmarksammenligninger med mennesker
-----|--------
2015 | [Billedklassifikation](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Konversationel talegenkendelse](https://arxiv.org/abs/1610.05256)
2018 | [Automatisk maskinoversættelse](https://arxiv.org/abs/1803.05567) (Kinesisk til engelsk)
2020 | [Billedtekstgenerering](https://arxiv.org/abs/2009.13682)

Disse sammenligninger gælder for bestemte datasæt, evalueringsmetoder og opgaver; de betyder ikke, at et system matcher menneskers evner i alle sammenhænge.

Store sprogmodeller som BERT og GPT trænes på store tekstsamlinger og kan tilpasses mere specifikke opgaver. Deres output skal evalueres, især når fejl kan forårsage skade. Vi lærer mere om [behandling af naturligt sprog](../5-NLP/README.md) senere på dette kursus.

## 🚀 Udfordring

Tag på en rundtur på internettet for at finde ud af, hvor AI efter din mening anvendes mest effektivt. Er det i en kortapp, en tale-til-tekst-tjeneste eller et videospil? Undersøg, hvordan systemet blev udviklet.

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Gennemgang og selvstudium

Gennemgå historien om AI og ML ved at læse [denne lektion](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Vælg et element fra sketchnoten øverst i den lektion eller denne, og undersøg det nærmere for at forstå den kulturelle kontekst, der har præget dets udvikling.

**Opgave**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->