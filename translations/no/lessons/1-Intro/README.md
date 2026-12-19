# Introduksjon til kunstig intelligens

![Sammendrag av innholdet om introduksjon til kunstig intelligens i en doodle](../../../../translated_images/no/ai-intro.bf28d1ac4235881c.webp)

> Sketchnote av [Tomomi Imura](https://twitter.com/girlie_mac)

## [Quiz før undervisningen](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Kunstig intelligens** (forkortet AI) er et spennende vitenskapsfelt som undersøker hvordan vi kan få datamaskiner til å vise intelligent atferd, for eksempel ved å utføre de tingene mennesker er flinke til.

Opprinnelig ble datamaskiner oppfunnet av [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) for å utføre beregninger på tall etter en klart definert framgangsmåte – en algoritme. Moderne datamaskiner følger fortsatt den samme ideen om kontrollerte beregninger, selv om de er betydelig mer avanserte enn den opprinnelige modellen som ble foreslått på 1800-tallet. Derfor kan vi programmere en datamaskin til å gjøre noe hvis vi kjenner den nøyaktige rekkefølgen av trinn vi må følge for å nå målet.

![Foto av en person](../../../../translated_images/no/dsh_age.d212a30d4e54fb5f.webp)

> Foto av [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ Det er vanskelig å beskrive det å anslå en persons alder ut fra et fotografi som et fullstendig sett med eksplisitte regler. Et anslag kan være feil eller skjevt, så det bør ikke behandles som personens bekreftede alder.

---

Det finnes imidlertid noen oppgaver det er vanskelig å skrive fullstendige regler for. Tenk på det å anslå en persons alder ut fra et fotografi. I stedet for regler skrevet for hånd kan en datamaskin lære fra mange fotografier der riktig alder er oppgitt. Denne tilnærmingen kalles **maskinlæring**, og du vil møte den senere i denne leksjonen. Anslagene kan fortsatt være unøyaktige.

✅ Tenk på noen oppgaver du kunne overlate til en datamaskin, og som ville ha nytte av kunstig intelligens. Tenk på finans, medisin og kunst – hvordan drar disse feltene nytte av kunstig intelligens i dag?

## Svak AI kontra sterk AI

Svak AI | Sterk AI
---------------------------------------|-------------------------------------
Svak AI viser til AI-systemer som er laget og trent for en bestemt oppgave eller et smalt sett med oppgaver.|Sterk AI, eller generell kunstig intelligens (AGI), viser til AI-systemer med intelligens og forståelse på menneskelig nivå.
Disse AI-systemene kan utføre oppgavene de ble laget eller trent for, ofte svært godt, men det alene viser ikke at de har generell intelligens på menneskelig nivå.|Definisjonene varierer, men AGI viser vanligvis til evnen til å lære og utføre et bredt spekter av intellektuelle oppgaver. Bevissthet er et eget og omdiskutert spørsmål, ikke et krav det er enighet om.
Eksempler på svak AI er virtuelle assistenter som Siri eller Alexa, anbefalingsalgoritmer som brukes av strømmetjenester, og chatboter laget for bestemte kundeserviceoppgaver.|Å oppnå sterk AI er et langsiktig mål for AI-forskningen og vil kreve utvikling av AI-systemer som kan resonnere, lære, forstå og tilpasse seg på tvers av et bredt spekter av oppgaver og sammenhenger.
Svak AI er høyt spesialisert og har ikke menneskelignende kognitive evner eller generelle evner til problemløsning utenfor sitt snevre bruksområde.|Sterk AI er foreløpig et teoretisk begrep, og ingen AI-systemer har nådd dette nivået av generell intelligens.

Du finner mer informasjon om dette i **[Generell kunstig intelligens](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (AGI).
## Definisjonen av intelligens og Turing-testen

Et av problemene når man arbeider med begrepet **[intelligens](https://en.wikipedia.org/wiki/Intelligence)** er at begrepet ikke har noen klar definisjon. Man kan hevde at intelligens henger sammen med **abstrakt tenkning**, eller **selvbevissthet**, men vi kan ikke definere det på en tilfredsstillende måte.

![Foto av en katt](../../../../translated_images/no/photo-cat.8c8e8fb760ffe457.webp)

> [Foto](https://unsplash.com/photos/75715CVEJhI) av [Amber Kipp](https://unsplash.com/@sadmax) fra Unsplash

For å se hvor tvetydig begrepet *intelligens*, er, kan du prøve å svare på spørsmålet: «Er en katt intelligent?» Folk svarer ofte forskjellig på dette spørsmålet, siden det ikke finnes noen allment akseptert test som kan bevise om påstanden er sann eller ikke. Og hvis du tror det finnes en slik test – prøv å la katten din ta en IQ-test ...

✅ Bruk et øyeblikk på å tenke over hvordan du definerer intelligens. Er en kråke som kan løse en labyrint for å få tak i mat, intelligent? Er et barn intelligent?

---

Når forskere diskuterer AGI, vurderer de hvordan de kan evaluere evnene til et system. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) foreslo et imitasjonsspill, som nå vanligvis kalles **[Turing-testen](https://en.wikipedia.org/wiki/Turing_test)**. I én variant bruker en menneskelig dommer en tekstsamtale for å prøve å skille en datamaskin fra en person. Resultatet måler ytelsen i den bestemte situasjonen; i seg selv viser det ikke generell intelligens eller bevissthet.

> En chatbot kalt [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), utviklet i St. Petersburg, var nær ved å bestå Turing-testen i 2014 ved å bruke et smart personlighetstriks. Den opplyste på forhånd at den var en 13 år gammel ukrainsk gutt, noe som skulle forklare manglende kunnskap og enkelte uoverensstemmelser i teksten. Boten overbeviste 30 % av dommerne om at den var et menneske etter en fem minutter lang dialog – et mål Turing mente at en maskin ville kunne oppnå innen år 2000. Det er imidlertid viktig å forstå at dette ikke betyr at vi har skapt et intelligent system, eller at et datasystem har lurt den menneskelige utspørreren – systemet lurte ikke menneskene; det var snarere botens skapere som gjorde det!

✅ Har en chatbot noen gang lurt deg til å tro at du snakket med et menneske? Hvordan overbeviste den deg?

## Ulike tilnærminger til AI

Hvis vi vil at en datamaskin skal oppføre seg som et menneske, må vi på en eller annen måte modellere måten vi tenker på inni datamaskinen. Derfor må vi prøve å forstå hva som gjør et menneske intelligent.

> For å kunne programmere intelligens inn i en maskin må vi forstå hvordan våre egne beslutningsprosesser fungerer. Hvis du tenker litt over dine egne tankeprosesser, vil du innse at noen prosesser skjer ubevisst – for eksempel kan vi skille en katt fra en hund uten å tenke over det – mens andre innebærer resonnement.

Det finnes to mulige tilnærminger til dette problemet:

Ovenfra-og-ned-tilnærming (Symbolsk resonnering) | Nedenfra-og-opp-tilnærming (Nevrale nettverk)
---------------------------------------|-------------------------------------
En ovenfra-og-ned-tilnærming modellerer hvordan en person resonnerer for å løse et problem. Den innebærer å hente ut **kunnskap** fra et menneske og representere den i en form som en datamaskin kan lese. Vi må også utvikle en måte å modellere **resonnering** inne i en datamaskin på. | En nedenfra-og-opp-tilnærming modellerer strukturen i den menneskelige hjernen, som består av et stort antall enkle enheter kalt **nevroner**. Hvert nevron fungerer som et vektet gjennomsnitt av inngangene sine, og vi kan trene et nettverk av nevroner til å løse nyttige problemer ved å gi det **treningsdata**.

Det finnes også andre mulige tilnærminger til intelligens:

* En **emergent**, **synergistisk** eller **multiagenttilnærming** bygger på at kompleks intelligent atferd kan oppstå gjennom samspill mellom et stort antall enkle agenter. Ifølge [evolusjonær kybernetikk](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics)kan intelligens *oppstå* fra enklere, reaktiv atferd gjennom en prosess med *metasystemovergang*.

* En **evolusjonær tilnærming**, eller **genetisk algoritme** er en optimaliseringsprosess basert på evolusjonsprinsippene.

Vi skal se nærmere på disse tilnærmingene senere i kurset, men akkurat nå fokuserer vi på to hovedretninger: ovenfra-og-ned og nedenfra-og-opp.

### Ovenfra-og-ned-tilnærmingen

Med en **ovenfra-og-ned-tilnærming**, prøver vi å modellere resonnementet vårt. Fordi vi kan følge tankene våre når vi resonnerer, kan vi prøve å formalisere denne prosessen og programmere den inn i datamaskinen. Dette kalles **symbolsk resonnering**.

Folk har ofte noen regler i hodet som styrer beslutningsprosessene deres. Når en lege for eksempel undersøker en pasient, kan legen oppdage at personen har feber, og dermed tenke at det kan være en betennelse i kroppen. Ved å bruke et stort sett med regler på et bestemt problem kan en lege kanskje komme fram til en endelig diagnose.

Denne tilnærmingen er i stor grad avhengig av **kunnskapsrepresentasjon** og **resonnering**. Det kan være vanskelig å hente ut kunnskap fra en menneskelig ekspert fordi folk ikke alltid kan forklare hvert trinn i en beslutning. For oppgaver som å anslå alder ut fra et fotografi kan det være spesielt utfordrende å skrive et fullstendig og pålitelig sett med regler.

### Nedenfra-og-opp-tilnærmingen

Alternativt kan vi prøve å modellere de enkleste bestanddelene i hjernen – et nevron. Vi kan konstruere et såkalt **kunstig nevralt nettverk** i en datamaskin og deretter prøve å lære det å løse problemer ved å gi det eksempler. Denne prosessen ligner på hvordan et nyfødt barn lærer om omgivelsene sine ved å gjøre observasjoner.

✅ Undersøk litt hvordan babyer lærer. Hva er de grunnleggende bestanddelene i en babys hjerne?

> | Hva med ML?         |      |
> |--------------|-----------|
> | Den delen av kunstig intelligens som bygger på at datamaskiner lærer å løse et problem ut fra data, kalles **maskinlæring**. Vi skal ikke ta for oss klassisk maskinlæring i dette kurset – vi viser i stedet til et eget [Maskinlæring for nybegynnere](http://aka.ms/ml-beginners) pensum. |   ![Maskinlæring for nybegynnere](../../../../translated_images/no/ml-for-beginners.9e4fed176fd5817d.webp)    |

## En kort AI-historie

Kunstig intelligens oppstod som fagfelt midt på 1900-tallet. I begynnelsen var symbolsk resonnering den dominerende tilnærmingen, og den førte til flere viktige gjennombrudd, som ekspertsystemer – dataprogrammer som kunne opptre som eksperter innenfor noen avgrensede problemområder. Det ble imidlertid snart tydelig at denne tilnærmingen ikke lot seg skalere særlig godt. Å hente kunnskap fra en ekspert, representere den i en datamaskin og sørge for at kunnskapsbasen forble korrekt viste seg å være svært komplisert og i mange tilfeller for kostbart til å være praktisk. Dette førte til den såkalte [AI-vinteren](https://en.wikipedia.org/wiki/AI_winter) på 1970-tallet.

<img alt="Brief History of AI" src="../../../../translated_images/no/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Bilde av [Dmitry Soshnikov](http://soshnikov.com)

Etter hvert ble datakraften billigere og mer data ble tilgjengelig, slik at nevrale nettverk begynte å vise svært gode resultater og konkurrere med mennesker på mange områder, som datasyn og taleforståelse. I løpet av det siste tiåret har begrepet kunstig intelligens stort sett blitt brukt som et synonym for nevrale nettverk, fordi de fleste AI-gjennombruddene vi hører om, bygger på dem.

Vi kan se hvordan tilnærmingene har endret seg, for eksempel når det gjelder å lage et dataprogram som spiller sjakk:

* Tidlige sjakkprogrammer bygde på søk – programmet prøvde eksplisitt å anslå mulige trekk fra en motstander et visst antall trekk framover, og valgte et optimalt trekk ut fra den beste stillingen som kunne oppnås i løpet av noen få trekk. Dette førte til utviklingen av den såkalte [alfa-beta-beskjæringsalgoritmen](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) for søk.
* Søkestrategier fungerer godt mot slutten av spillet, når søkeområdet er begrenset av et lite antall mulige trekk. I begynnelsen av spillet er søkeområdet imidlertid enormt, og algoritmen kan forbedres ved å lære fra eksisterende partier mellom menneskelige spillere. Senere eksperimenter brukte såkalt [kasusbasert resonnering](https://en.wikipedia.org/wiki/Case-based_reasoning), der programmet lette etter tilfeller i kunnskapsbasen som lignet svært på den aktuelle spillstillingen.
* Moderne programmer som vinner over menneskelige spillere, bygger på nevrale nettverk og [forsterkende læring](https://en.wikipedia.org/wiki/Reinforcement_learning), der programmene lærer å spille utelukkende ved å spille mot seg selv over lang tid og lære av egne feil – omtrent slik mennesker gjør når de lærer å spille sjakk. Et dataprogram kan imidlertid spille langt flere partier på mye kortere tid, og dermed lære mye raskere.

✅ Undersøk litt hvilke andre spill AI har spilt.

På samme måte kan vi se hvordan tilnærmingen til å lage «snakkende programmer» (som kanskje kan bestå Turing-testen) har endret seg:

* Tidlige programmer av denne typen, som [Eliza](https://en.wikipedia.org/wiki/ELIZA), bygde på svært enkle grammatikkregler og omformulering av inndata-setningen til et spørsmål.
* Taleassistenter som Siri eller Alexa er hybridsystemer. De bruker nevrale nettverk til å gjøre tale om til tekst og gjenkjenne hva vi mener, og bruker deretter noe resonnering eller eksplisitte algoritmer til å utføre de ønskede handlingene. Produktene på dette området endrer seg raskt: Microsoft la ned Cortana i 2023 og 2024, og Google begynte å erstatte Google Assistant med Gemini på telefoner i september 2026.
* Moderne store språkmodeller kan generere dialog om mange ulike emner. Apper kan kombinere dem med verktøy eller andre komponenter, men de flytende svarene deres kan fortsatt være feil.

<img alt="the Turing test's evolution" src="../../../../translated_images/no/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Bilde av Dmitry Soshnikov, [foto](https://unsplash.com/photos/r8LmVbUKgns) av [Marina Abrosimova](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Nyere AI-forskning

Den sterke veksten i forskning på nevrale nettverk begynte rundt 2010, da store offentlige datasett ble tilgjengelige. En enorm samling bilder kalt [ImageNet](https://en.wikipedia.org/wiki/ImageNet), som inneholder rundt 14 millioner annoterte bilder, ga opphav til [ImageNet Large Scale Visual Recognition Challenge](https://image-net.org/challenges/LSVRC/).

![nøyaktigheten i ILSVRC](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Bilde av [Dmitry Soshnikov](http://soshnikov.com)

I 2012, [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) viste effektiviteten til dype [konvolusjonelle nevrale nettverk](../4-ComputerVision/07-ConvNets/README.md) på ImageNet-klassifisering. CNN-er hadde blitt brukt til bildeklassifisering før 2012. I 2015 oppnådde ResNet-arkitekturen en ytterligere forbedring på referanseoppgaven for ImageNet-klassifisering ([ResNet-artikkelen](https://doi.org/10.1109/CVPR.2016.90)).

Siden den gang har nevrale nettverk vist svært gode resultater i mange oppgaver:

---

År | Rapporterte sammenligninger med mennesker på referanseoppgaver
-----|--------
2015 | [Bildeklassifisering](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Konversasjonell talegjenkjenning](https://arxiv.org/abs/1610.05256)
2018 | [Automatisk maskinoversettelse](https://arxiv.org/abs/1803.05567) (Fra kinesisk til engelsk)
2020 | [Bildebeskrivelse](https://arxiv.org/abs/2009.13682)

Disse sammenligningene gjelder bestemte datasett, evalueringsmetoder og oppgaver; de innebærer ikke at et system matcher menneskers evner i alle situasjoner.

Store språkmodeller, som BERT og GPT, trenes på store tekstsamlinger og kan tilpasses mer spesifikke oppgaver. Resultatene deres må evalueres, særlig når feil kan føre til skade. Vi skal lære mer om [naturlig språkbehandling](../5-NLP/README.md) senere i dette kurset.

## 🚀 Utfordring

Ta en rundtur på internett for å finne ut hvor du mener KI brukes mest effektivt. Er det i en kartapp, en tale-til-tekst-tjeneste eller et videospill? Undersøk hvordan systemet ble utviklet.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Repetisjon og selvstudium

Gå gjennom historien til KI og maskinlæring ved å lese [denne leksjonen](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Velg et element fra sketchnoten øverst i den leksjonen eller denne, og undersøk det nærmere for å forstå den kulturelle konteksten som har formet utviklingen.

**Oppgave**: [Spilljam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->