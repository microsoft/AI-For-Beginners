# Multiagentsystemer

En av de mulige måtene å oppnå intelligens på er den såkalte **emergente** (eller **synergistiske**) tilnærmingen, som bygger på at den samlede atferden til mange relativt enkle agenter kan resultere i en mer kompleks (eller intelligent) atferd hos systemet som helhet. Teoretisk bygger dette på prinsippene om [kollektiv intelligens](https://en.wikipedia.org/wiki/Collective_intelligence), [emergens](https://en.wikipedia.org/wiki/Emergentism) og [evolusjonær kybernetikk](https://en.wikipedia.org/wiki/Global_brain), som sier at systemer på høyere nivå får en form for merverdi når de settes sammen på riktig måte av systemer på lavere nivå (det såkalte *prinsippet om metasystemovergang*).

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Retningen **multiagentsystemer** oppstod innen KI på 1990-tallet som en reaksjon på veksten i Internett og distribuerte systemer. En av de klassiske KI-lærebøkene, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), ser på klassisk KI fra multiagentsystemers perspektiv.

Sentralt i multiagenttilnærmingen står begrepet **agent** – en enhet som befinner seg i et **miljø**, som den kan oppfatte og påvirke. Dette er en svært vid definisjon, og agenter kan deles inn i mange ulike typer og klassifikasjoner:

* Etter evnen til å resonnere:
   - **Reaktive** agenter har vanligvis en enkel forespørsel–svar-atferd
   - **Deliberative** agenter benytter en form for logisk resonnering og/eller planlegging
* Etter hvor agenten kjører koden sin:
   - **Statiske** agenter kjører på en dedikert nettverksnode
   - **Mobile** agenter kan flytte koden sin mellom nettverksnoder
* Etter atferd:
   - **Passive agenter** har ingen bestemte mål. Slike agenter kan reagere på ytre stimuli, men tar ikke selv initiativ til handlinger. 
   - **Aktive agenter** har mål som de forsøker å nå
   - **Kognitive agenter** omfatter kompleks planlegging og resonnering

Multiagentsystemer brukes i dag i en rekke applikasjoner:

* I spill benytter mange ikke-spillerfigurer en form for KI og kan regnes som intelligente agenter
* I videoproduksjon gjøres gjengivelse av komplekse 3D-scener med folkemengder vanligvis ved hjelp av multiagentsimulering
* Innen systemmodellering brukes multiagenttilnærmingen til å simulere atferden til en kompleks modell. For eksempel har den blitt brukt med hell til å forutsi spredningen av COVID-19 på verdensbasis. En lignende tilnærming kan brukes til å modellere trafikken i en by og se hvordan den reagerer på endringer i trafikkreglene.
* I komplekse automatiseringssystemer kan hver enhet fungere som en uavhengig agent, noe som gjør hele systemet mindre monolittisk og mer robust.

Vi skal ikke bruke mye tid på å gå i dybden på multiagentsystemer, men se på ett eksempel på **multiagentmodellering**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) er et miljø for multiagentmodellering basert på en modifisert versjon av programmeringsspråket [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Språket ble utviklet for å lære barn programmeringsbegreper, og lar deg styre en agent som kalles en **skilpadde**, som kan bevege seg og etterlate seg et spor. Dette gjør det mulig å lage komplekse geometriske figurer, og er en svært visuell måte å forstå atferden til en agent på.

I NetLogo kan vi opprette mange skilpadder ved hjelp av kommandoen `create-turtles` . Deretter kan vi gi alle skilpaddene beskjed om å utføre handlinger (i eksemplet nedenfor beveger hver skilpadde seg 10 skritt fremover):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Det er selvsagt ikke interessant når alle skilpaddene gjør det samme, så vi kan gruppere `ask` skilpadder, for eksempel dem som befinner seg i nærheten av et bestemt punkt. Vi kan også opprette skilpadder av ulike *raser* ved hjelp av kommandoen `breed [cats cat]` . Her `cat` er navnet på en rase, og vi må angi både entalls- og flertallsformen, fordi ulike kommandoer bruker ulike former for tydelighets skyld.

> ✅ Vi skal ikke gå gjennom selve NetLogo-språket – du kan besøke den flotte ressursen [Interaktiv NetLogo-ordbok for nybegynnere](https://ccl.northwestern.edu/netlogo/bind/) hvis du vil lære mer.

Du kan [laste ned](https://ccl.northwestern.edu/netlogo/download.shtml) og installere NetLogo for å prøve det.

### Modellbiblioteket

En flott ting ved NetLogo er at programmet inneholder et bibliotek med modeller som du kan prøve. Gå til **File &rightarrow; Models Library**, for å velge blant mange modellkategorier.

<img alt="NetLogo Models Library" src="../../../../../translated_images/no/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Skjermbilde av modellbiblioteket, laget av Dmitry Soshnikov

Du kan åpne en av modellene, for eksempel **Biology &rightarrow; Flocking**.

### Hovedprinsipper

Når du åpner modellen, kommer du til hovedskjermbildet i NetLogo. Her er en eksempelmodell som beskriver bestanden av ulver og sauer med begrensede ressurser (gress).

![NetLogos hovedskjermbilde](../../../../../translated_images/no/NetLogo-Main.32653711ec1a01b3.webp)

> Skjermbilde av Dmitry Soshnikov

På dette skjermbildet ser du:

* delen **Interface** som inneholder:
  - Hovedfeltet der alle agentene befinner seg
  - Ulike kontroller: knapper, glidebrytere osv.
  - Grafer som du kan bruke til å vise simuleringsparametere
* fanen **Code** som inneholder redigeringsverktøyet der du kan skrive NetLogo-programmet

I de fleste tilfeller har grensesnittet en **Setup** -knapp som initialiserer simuleringstilstanden, og en **Go** -knapp som starter kjøringen. Disse håndteres av tilhørende behandlere i koden, som ser slik ut:

```netlogo
to go
...
end
```

NetLogos verden består av følgende objekter:

* **Agenter** (skilpadder) som kan bevege seg rundt i feltet og gjøre ting. Du gir agentene kommandoer ved hjelp av syntaksen `ask turtles [...]` , og koden i parentesene kjøres av alle agentene i *skilpaddemodus*.
* **Lapper** er firkantede områder av feltet der agentene bor. Du kan vise til alle agentene på samme lapp, eller endre fargene på lapper og enkelte andre egenskaper. Du kan også bruke `ask patches` til å gjøre noe.
* **Observatør** er en unik agent som styrer verden. Alle knappbehandlere kjøres i *observatørmodus*.

> **Merk:** I NetLogo gir `ask` kommandoer til hver agent i en gruppe (for eksempel alle skilpaddene) én om gangen og i tilfeldig rekkefølge, ikke alle samtidig. Rekkefølgen kan påvirke resultatene (se [programmeringsveiledningen for NetLogo](https://docs.netlogo.org/programming.html#ask)). Likevel er det nok å skrive litt kode for individuelle agenter for å skape kompleks atferd i simuleringen som helhet.

### Flokkbevegelse

Som eksempel på multiagentatferd kan vi se på **[flokkbevegelse](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Flokkbevegelse er et komplekst mønster som ligner svært på måten fugleflokker flyr på. Når du ser dem fly, kan du tenke at de følger en slags kollektiv algoritme, eller at de har en form for *kollektiv intelligens*. Denne komplekse atferden oppstår imidlertid når hver enkelt agent (i dette tilfellet en *fugl*) bare observerer noen andre agenter i nærheten og følger tre enkle regler:

* **Justering** – den styrer mot gjennomsnittlig kurs for nabagentene
* **Samhørighet** – den forsøker å styre mot gjennomsnittsposisjonen til naboene (*tiltrekning over lang avstand*)
* **Avstand** – når den kommer for nær andre fugler, forsøker den å bevege seg bort (*frastøting på kort avstand*)

Du kan kjøre eksemplet med flokkbevegelse og observere atferden. Du kan også justere parametere, for eksempel *graden av avstand*, eller *synsrekkevidden*, som bestemmer hvor langt hver fugl kan se. Merk at hvis du reduserer synsrekkevidden til 0, blir alle fuglene blinde, og flokkbevegelsen opphører. Hvis du reduserer avstanden til 0, samler alle fuglene seg i en rett linje.

> ✅ Bytt til fanen **Code** og se hvor de tre reglene for flokkbevegelse (justering, samhørighet og avstand) er implementert i koden. Legg merke til at vi bare viser til agentene som er innenfor synsfeltet.

### Andre modeller å se på

Det finnes noen flere interessante modeller du kan eksperimentere med:

* **Kunst &rightarrow; Fyrverkeri** viser hvordan et fyrverkeri kan betraktes som en kollektiv atferd hos individuelle fyrverkeristråler
* **Samfunnsvitenskap &rightarrow; Grunnleggende trafikk** og **Samfunnsvitenskap &rightarrow; Trafikknett** viser en modell av bytrafikk på et 1D- og 2D-rutenett, med eller uten trafikklys. Hver bil i simuleringen følger disse reglene:
   - Hvis det er ledig plass foran bilen, øker farten (opp til en bestemt maksfart)
   - Hvis den ser en hindring foran seg, bremser den (og du kan justere hvor langt sjåføren kan se)
* **Samfunnsvitenskap &rightarrow; Fest** viser hvordan folk grupperer seg på en cocktailfest. Du kan finne den kombinasjonen av parametere som gir raskest økning i gruppens lykke.

Som disse eksemplene viser, kan multiagentsimuleringer være en nyttig måte å forstå atferden til et komplekst system bestående av individer som følger samme eller lignende logikk. De kan også brukes til å styre virtuelle agenter, for eksempel [NPC-er](https://en.wikipedia.org/wiki/NPC) i dataspill eller agenter i animerte 3D-verdener.

## Deliberative agenter

Agentene vi har beskrevet ovenfor, er svært enkle og reagerer på endringer i miljøet ved hjelp av en eller annen algoritme. De er dermed **reaktive agenter**. Noen ganger kan imidlertid agenter resonnere og planlegge handlingene sine. Da kalles de **deliberative**.

Et hypotetisk eksempel er en personlig agent som får i oppgave å planlegge en reise. Den kan kontakte andre agenter den har tillatelse til å bruke, for eksempel agenter for flyselskaper og hoteller, for å finne ledige flyreiser og hotellpriser og forsøke å forhandle fram en god pris. Før den bestiller eller betaler for noe, bør den vise planen til eieren og vente på en uttrykkelig godkjenning. Tilgangen og handlingene bør begrenses til det oppgaven krever.

For å få til dette må agenter **kommunisere**. For at kommunikasjonen skal lykkes, trenger de:

* Noen **standardspråk for utveksling av kunnskap**, som [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) og [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Disse språkene er utformet med utgangspunkt i [teorien om talehandlinger](https://en.wikipedia.org/wiki/Speech_act).
* Språkene bør også omfatte noen **forhandlingsprotokoller**, basert på ulike **auksjonstyper**.
* En **felles ontologi** som kan brukes, slik at de viser til de samme begrepene og kjenner betydningen deres
* En måte å **oppdage** hva ulike agenter kan gjøre, også basert på en eller annen form for ontologi

Deliberative agenter er mye mer komplekse enn reaktive agenter, fordi de ikke bare reagerer på endringer i miljøet, men også må kunne *sette i gang* handlinger. En foreslått arkitektur for deliberative agenter er den såkalte Belief-Desire-Intention- (BDI) agenten:

* **Overbevisninger** utgjør et sett med kunnskap om agentens miljø. Dette kan struktureres som en kunnskapsbase eller et sett med regler som agenten kan bruke i en bestemt situasjon i miljøet.
* **Ønsker** angir hva en agent vil gjøre, det vil si målene dens. Målet til den personlige assistentagenten ovenfor er for eksempel å planlegge en reise som eieren godkjenner, mens målet til en hotellagent er å maksimere fortjenesten.
* **Intensjoner** er konkrete handlinger som agenten planlegger for å nå målene sine. Handlinger endrer vanligvis miljøet og fører til kommunikasjon med andre agenter.

Det finnes noen plattformer for å bygge multiagentsystemer, for eksempel [JADE](https://jade.tilab.com/). [Denne artikkelen](https://arxiv.org/pdf/2007.08961) inneholder en gjennomgang av multiagentplattformer, sammen med en kort historikk om multiagentsystemer og ulike bruksområder.

## Konklusjon

Multiagentsystemer kan ha svært ulike former og brukes i mange forskjellige applikasjoner. 
De fokuserer alle gjerne på den enklere atferden til den enkelte agenten, og oppnår mer kompleks atferd i systemet som helhet gjennom en **synergistisk effekt**.

## 🚀 Utfordring

Ta denne leksjonen med ut i den virkelige verden, og prøv å utforme et multiagentsystem som kan løse et problem. Hva må for eksempel et multiagentsystem gjøre for å optimalisere en skolebussrute? Hvordan kunne det fungere i et bakeri?

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Repetisjon og selvstudium

Se nærmere på bruken av denne typen systemer i industrien. Velg et område, for eksempel produksjon eller videospillbransjen, og finn ut hvordan multiagentsystemer kan brukes til å løse særskilte problemer.

## [NetLogo-oppgave](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->