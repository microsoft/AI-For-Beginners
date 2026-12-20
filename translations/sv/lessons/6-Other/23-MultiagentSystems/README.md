# Fleragentsystem

Ett av de möjliga sätten att uppnå intelligens är det så kallade **emergenta** (eller **synergetiska**) angreppssättet, som bygger på att det samlade beteendet hos många relativt enkla agenter kan leda till ett övergripande mer komplext (eller intelligent) beteende hos systemet som helhet. Teoretiskt bygger detta på principerna om [kollektiv intelligens](https://en.wikipedia.org/wiki/Collective_intelligence), [emergens](https://en.wikipedia.org/wiki/Emergentism) och [evolutionär cybernetik](https://en.wikipedia.org/wiki/Global_brain), enligt vilka system på högre nivå får ett slags mervärde när de kombineras på rätt sätt av system på lägre nivå (den så kallade *principen om metasystemövergång*).

## [Quiz före föreläsningen](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Inriktningen **fleragentsystem** växte fram inom AI på 1990-talet som en reaktion på internets och distribuerade systems framväxt. En av de klassiska AI-läroböckerna, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), fokuserar på klassisk AI ur fleragentsystemens perspektiv.

Centralt för fleragentsynsättet är begreppet **agent** – en entitet som lever i en viss **miljö**, som den kan uppfatta och påverka. Det här är en mycket bred definition, och det finns många olika typer och klassificeringar av agenter:

* Efter deras förmåga att resonera:
   - **Reaktiva** agenter har vanligtvis ett enkelt beteende av typen begäran–svar
   - **Deliberativa** agenter använder någon form av logiskt resonemang och/eller planeringsförmåga
* Efter var agenten kör sin kod:
   - **Statiska** agenter körs på en dedikerad nätverksnod
   - **Mobila** agenter kan flytta sin kod mellan nätverksnoder
* Efter deras beteende:
   - **Passiva agenter** har inga specifika mål. Sådana agenter kan reagera på yttre stimuli, men initierar inte själva några handlingar. 
   - **Aktiva agenter** har mål som de försöker uppnå
   - **Kognitiva agenter** omfattar komplex planering och slutledning

Fleragentsystem används numera inom många olika tillämpningar:

* I spel använder många icke-spelarkaraktärer någon form av AI och kan betraktas som intelligenta agenter
* Inom videoproduktion skapas komplexa 3D-scener med folkmassor vanligtvis med hjälp av fleragentsimulering
* Vid systemmodellering används fleragentsynsättet för att simulera beteendet hos en komplex modell. Det har till exempel använts framgångsrikt för att förutsäga spridningen av covid-19 världen över. Ett liknande angreppssätt kan användas för att modellera trafiken i en stad och se hur den reagerar på ändrade trafikregler.
* I komplexa automationssystem kan varje enhet fungera som en självständig agent, vilket gör hela systemet mindre monolitiskt och mer robust.

Vi kommer inte att gå särskilt djupt in på fleragentsystem, men ska titta på ett exempel på **fleragentmodellering**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) är en miljö för fleragentmodellering som bygger på en modifierad version av [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) programmeringsspråket. Språket utvecklades för att lära barn programmeringskoncept, och med det kan du styra en agent som kallas **sköldpadda**, och som kan röra sig och lämna ett spår efter sig. På så vis kan man skapa komplexa geometriska figurer, vilket är ett visuellt sätt att förstå en agents beteende.

I NetLogo kan vi skapa många sköldpaddor med hjälp av kommandot `create-turtles` . Därefter kan vi be alla sköldpaddor att utföra vissa handlingar (i exemplet nedan rör sig varje sköldpadda 10 steg framåt):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Det är förstås inte intressant när alla sköldpaddor gör samma sak, så vi kan `ask` gruppera sköldpaddor, till exempel de som befinner sig nära en viss punkt. Vi kan också skapa sköldpaddor av olika *raser* med kommandot `breed [cats cat]` . Här `cat` är namnet på en ras, och vi måste ange både singular- och pluralformen eftersom olika kommandon använder olika former för tydlighetens skull.

> ✅ Vi går inte igenom själva NetLogo-språket – du kan besöka den utmärkta resursen [Interaktiv NetLogo-ordlista för nybörjare](https://ccl.northwestern.edu/netlogo/bind/) om du är intresserad av att lära dig mer.

Du kan [ladda ned](https://ccl.northwestern.edu/netlogo/download.shtml) och installera NetLogo för att prova det.

### Modellbiblioteket

En stor fördel med NetLogo är att det innehåller ett bibliotek med fungerande modeller som du kan prova. Gå till **Arkiv &rightarrow; Modellbibliotek**, så kan du välja bland många modellkategorier.

<img alt="NetLogo Models Library" src="../../../../../translated_images/sv/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Skärmbild av modellbiblioteket, av Dmitry Soshnikov

Du kan öppna en av modellerna, till exempel **Biologi &rightarrow; Flockning**.

### Grundprinciper

När du öppnar modellen kommer du till NetLogos huvudskärm. Här är ett exempel på en modell som beskriver en population av vargar och får med begränsade resurser (gräs).

![NetLogos huvudskärm](../../../../../translated_images/sv/NetLogo-Main.32653711ec1a01b3.webp)

> Skärmbild av Dmitry Soshnikov

På den här skärmen ser du:

* Avsnittet **Gränssnitt** som innehåller:
  - Huvudfältet där alla agenter befinner sig
  - Olika kontroller: knappar, skjutreglage med mera
  - Diagram som du kan använda för att visa simuleringsparametrar
* Fliken **Kod** med redigeraren där du kan skriva NetLogo-program

I de flesta fall har gränssnittet en **Setup** -knapp som initierar simuleringens tillstånd och en **Go** -knapp som startar körningen. De hanteras av motsvarande hanterare i koden, som ser ut så här:

```netlogo
to go
...
end
```

NetLogos värld består av följande objekt:

* **Agenter** (sköldpaddor) som kan röra sig över fältet och göra saker. Du styr agenter med hjälp av syntaxen `ask turtles [...]` , och koden inom parenteser körs av alla agenter i *sköldpaddsläge*.
* **Rutor** är fyrkantiga områden på fältet där agenterna lever. Du kan hänvisa till alla agenter på samma ruta eller ändra rutornas färger och vissa andra egenskaper. Du kan också använda `ask patches` för att göra något.
* **Observatören** är en unik agent som styr världen. Alla knapphanterare körs i *observatörsläge*.

> **Obs!:** I NetLogo `ask` skickar kommandon till varje agent i en grupp (som till exempel alla sköldpaddor) en i taget i slumpmässig ordning, inte alla samtidigt. Ordningen kan påverka resultaten (se [programmeringsguiden för NetLogo](https://docs.netlogo.org/programming.html#ask)). Ändå räcker det med lite kod för enskilda agenter för att skapa komplext beteende i simuleringen som helhet.

### Flockning

Som exempel på fleragentbeteende ska vi titta på **[flockning](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Flockning är ett komplext mönster som mycket liknar hur fågelflockar flyger. När du ser dem flyga kan du tro att de följer någon sorts kollektiv algoritm eller har någon form av *kollektiv intelligens*. Detta komplexa beteende uppstår dock när varje enskild agent (i det här fallet en *fågel*) bara observerar några andra agenter på kort avstånd och följer tre enkla regler:

* **Inriktning** – den styr mot den genomsnittliga färdriktningen hos närliggande agenter
* **Sammanhållning** – den försöker styra mot grannarnas genomsnittliga position (*långdistansattraktion*)
* **Separation** – när den kommer för nära andra fåglar försöker den röra sig bort från dem (*kortdistansrepulsion*)

Du kan köra flockningsexemplet och observera beteendet. Du kan också justera parametrar, till exempel *separationsgraden*, eller *synfältet*, som avgör hur långt varje fågel kan se. Observera att om du minskar synfältet till 0 blir alla fåglar blinda och flockningen upphör. Om du minskar separationen till 0 samlas alla fåglar i en rak linje.

> ✅ Växla till fliken **Kod** och se var flockningens tre regler (inriktning, sammanhållning och separation) implementeras i koden. Lägg märke till att vi bara hänvisar till agenter som är inom synhåll.

### Andra modeller att titta på

Det finns några fler intressanta modeller som du kan experimentera med:

* **Konst &rightarrow; Fyrverkerier** visar hur ett fyrverkeri kan betraktas som ett kollektivt beteende hos enskilda fyrverkeristrålar
* **Samhällsvetenskap &rightarrow; Trafik – grundläggande** och **Samhällsvetenskap &rightarrow; Trafik – rutnät** visar en modell av stadstrafik i ett 1D- och 2D-rutnät, med eller utan trafikljus. Varje bil i simuleringen följer dessa regler:
   - Om vägen framför bilen är fri – accelerera (upp till en viss maxhastighet)
   - Om den ser ett hinder framför sig – bromsa (och du kan justera hur långt en förare kan se)
* **Samhällsvetenskap &rightarrow; Fest** visar hur människor grupperar sig under en cocktailfest. Du kan hitta en kombination av parametrar som får gruppens lycka att öka så snabbt som möjligt.

Som exemplen visar kan fleragentsimuleringar vara ett användbart sätt att förstå beteendet hos ett komplext system som består av individer som följer samma eller liknande logik. De kan också användas för att styra virtuella agenter, till exempel [NPC:er](https://en.wikipedia.org/wiki/NPC) i datorspel eller agenter i animerade 3D-världar.

## Deliberativa agenter

Agenterna som beskrivits ovan är mycket enkla och reagerar på förändringar i miljön med någon sorts algoritm. De är alltså **reaktiva agenter**. Ibland kan agenter dock resonera och planera sina handlingar; då kallas de **deliberativa**.

Ett hypotetiskt exempel är en personlig agent som får i uppgift att planera en resa. Den kan kontakta andra agenter som den har tillåtelse att använda, till exempel flygbolags- och hotellagenter, för att hitta tillgängliga flyg och hotellpriser och försöka förhandla fram ett bra pris. Innan den bokar eller betalar något bör den visa planen för sin ägare och invänta ett uttryckligt godkännande. Dess åtkomst och handlingar bör begränsas till det som uppgiften kräver.

För att kunna göra det behöver agenter **kommunicera**. För att kommunikationen ska fungera behöver de:

* Några **standardspråk för att utbyta kunskap**, såsom [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) och [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Språken är utformade med utgångspunkt i [talaktsteorin](https://en.wikipedia.org/wiki/Speech_act).
* Språken bör också omfatta vissa **förhandlingsprotokoll**, som bygger på olika **auktionstyper**.
* En **gemensam ontologi** att använda, så att de hänvisar till samma begrepp och känner till deras semantik
* Ett sätt att **upptäcka** vad olika agenter kan göra, även det utifrån någon sorts ontologi

Deliberativa agenter är mycket mer komplexa än reaktiva agenter, eftersom de inte bara reagerar på förändringar i miljön, utan också måste kunna *initiera* handlingar. En av de föreslagna arkitekturerna för deliberativa agenter är den så kallade Belief-Desire-Intention- (BDI) agenten:

* **Övertygelser** utgör en uppsättning kunskaper om agentens miljö. De kan struktureras som en kunskapsbas eller en uppsättning regler som agenten kan tillämpa på en viss situation i miljön.
* **Önskningar** definierar vad en agent vill göra, det vill säga dess mål. Målet för den personliga assistentagenten ovan är till exempel att planera en resa som dess ägare godkänner, medan målet för en hotellagent är att maximera vinsten.
* **Avsikter** är specifika handlingar som agenten planerar att utföra för att uppnå sina mål. Handlingar förändrar vanligtvis miljön och leder till kommunikation med andra agenter.

Det finns plattformar för att bygga fleragentsystem, till exempel [JADE](https://jade.tilab.com/). [Den här artikeln](https://arxiv.org/pdf/2007.08961) innehåller en översikt över plattformar för fleragentsystem, tillsammans med en kort historik över fleragentsystem och olika användningsområden.

## Slutsats

Fleragentsystem kan ha många olika former och användas i en mängd olika tillämpningar. 
De fokuserar alla på enskilda agenters enklare beteende och uppnår ett mer komplext beteende hos det övergripande systemet genom en **synergieffekt**.

## 🚀 Utmaning

Ta med dig den här lektionen ut i verkligheten och försök att utforma ett fleragentsystem som kan lösa ett problem. Vad skulle till exempel ett fleragentsystem behöva göra för att optimera en skolbussrutt? Hur skulle det kunna fungera i ett bageri?

## [Quiz efter föreläsningen](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Repetition och självstudier

Undersök hur den här typen av system används inom industrin. Välj ett område, till exempel tillverkningsindustrin eller datorspelsbranschen, och ta reda på hur fleragentsystem kan användas för att lösa unika problem.

## [NetLogo-uppgift](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->