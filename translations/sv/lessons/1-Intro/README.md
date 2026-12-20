# Introduktion till AI

![Sammanfattning av innehållet i introduktionen till AI i en sketchnote](../../../../translated_images/sv/ai-intro.bf28d1ac4235881c.webp)

> Sketchnote av [Tomomi Imura](https://twitter.com/girlie_mac)

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Artificiell intelligens** (förkortat AI) är en spännande vetenskaplig disciplin som undersöker hur vi kan få datorer att uppvisa intelligent beteende, till exempel genom att göra sådant som människor är bra på.

Ursprungligen uppfanns datorer av [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) för att utföra beräkningar enligt ett väldefinierat förfarande – en algoritm. Moderna datorer är visserligen betydligt mer avancerade än den ursprungliga modellen som föreslogs på 1800-talet, men följer fortfarande samma idé om styrda beräkningar. Därför går det att programmera en dator att göra något om vi känner till den exakta följden av steg som krävs för att nå målet.

![Foto av en person](../../../../translated_images/sv/dsh_age.d212a30d4e54fb5f.webp)

> Foto av [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ Det är svårt att uttrycka uppskattningen av en persons ålder utifrån ett foto som en fullständig uppsättning uttryckliga regler. En uppskattning kan vara felaktig eller partisk, så den bör inte betraktas som personens verifierade ålder.

---

Det finns dock uppgifter som det är svårt att skriva fullständiga regler för. Tänk på att uppskatta en persons ålder utifrån ett foto. I stället för handskrivna regler kan en dator lära sig från många foton som har rätt ålder angiven. Det här tillvägagångssättet kallas **maskininlärning**, och du kommer att stöta på det senare i den här lektionen. Uppskattningarna kan fortfarande vara felaktiga.

✅ Tänk på några uppgifter som du skulle kunna överlåta åt en dator och som skulle kunna dra nytta av AI. Fundera på områdena finans, medicin och konst – hur drar de nytta av AI i dag?

## Svag AI och stark AI

Svag AI | Stark AI
---------------------------------------|-------------------------------------
Svag AI syftar på AI-system som utformats och tränats för en specifik uppgift eller ett begränsat antal uppgifter.|Stark AI, eller artificiell generell intelligens (AGI)syftar på AI-system med intelligens och förståelse på mänsklig nivå.
Dessa AI-system kan utföra de uppgifter som de byggts eller tränats för, ofta mycket väl, men det räcker inte i sig för att visa på generell intelligens på mänsklig nivå.|Definitionerna varierar, men AGI syftar i allmänhet på förmågan att lära sig och utföra ett brett spektrum av intellektuella uppgifter. Medvetande är en separat och omdiskuterad fråga, inte ett allmänt accepterat krav.
Exempel på svag AI är virtuella assistenter som Siri eller Alexa, rekommendationsalgoritmer som används av strömningstjänster och chattbotar som utformats för specifika kundtjänstuppgifter.|Att uppnå stark AI är ett långsiktigt mål för AI-forskningen och skulle kräva utveckling av AI-system som kan resonera, lära sig, förstå och anpassa sig till ett brett spektrum av uppgifter och sammanhang.
Svag AI är mycket specialiserad och har inte mänskliga kognitiva förmågor eller generell problemlösningsförmåga utanför sitt begränsade område.|Stark AI är för närvarande ett teoretiskt koncept, och inget AI-system har nått den här nivån av generell intelligens.

Mer information finns i **[Artificiell generell intelligens](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (AGI).
## Definitionen av intelligens och Turingtestet

Ett av problemen med begreppet **[intelligens](https://en.wikipedia.org/wiki/Intelligence)** är att det inte finns någon tydlig definition av begreppet. Man kan hävda att intelligens hänger samman med **abstrakt tänkande**, eller med **självmedvetenhet**, men vi kan inte definiera det på ett tillfredsställande sätt.

![Foto av en katt](../../../../translated_images/sv/photo-cat.8c8e8fb760ffe457.webp)

> [Foto](https://unsplash.com/photos/75715CVEJhI) av [Amber Kipp](https://unsplash.com/@sadmax) från Unsplash

För att se hur tvetydigt begreppet *intelligens*, är kan du försöka besvara frågan: ”Är en katt intelligent?” Olika personer brukar svara olika på den frågan, eftersom det inte finns något allmänt accepterat test som kan bevisa om påståendet är sant eller inte. Och om du tror att det finns ett – försök att låta din katt göra ett IQ-test …

✅ Fundera en minut på hur du definierar intelligens. Är en kråka som kan lösa en labyrint för att komma åt mat intelligent? Är ett barn intelligent?

---

När forskare diskuterar AGI funderar de på hur man kan utvärdera ett systems förmågor. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) föreslog ett imitationstest, som numera vanligen kallas **[Turingtestet](https://en.wikipedia.org/wiki/Turing_test)**. I en version försöker en mänsklig domare med hjälp av en textkonversation skilja en dator från en person. Resultatet mäter prestation i just den situationen; det fastställer inte i sig generell intelligens eller medvetande.

> En chattbot vid namn [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), som utvecklades i Sankt Petersburg, var nära att klara Turingtestet 2014 genom att använda ett smart personlighetsknep. Den uppgav från början att den var en 13-årig ukrainsk pojke, vilket skulle förklara bristen på kunskap och vissa motsägelser i texten. Boten övertygade 30 procent av domarna om att den var mänsklig efter en fem minuter lång dialog, ett mått som Turing trodde att en maskin skulle kunna klara år 2000. Man bör dock förstå att detta inte betyder att vi har skapat ett intelligent system eller att ett datorsystem har lurat den mänskliga förhörsledaren – systemet lurade inte människorna; det var i stället botens skapare som gjorde det.!

✅ Har du någon gång blivit lurad av en chattbot att tro att du pratade med en människa? Hur övertygade den dig?

## Olika tillvägagångssätt inom AI

Om vi vill att en dator ska bete sig som en människa behöver vi på något sätt modellera vårt sätt att tänka i datorn. Därför behöver vi försöka förstå vad som gör en människa intelligent.

> För att kunna programmera in intelligens i en maskin måste vi förstå hur våra egna beslutsprocesser fungerar. Om du ägnar en stund åt själviakttagelse kommer du att märka att vissa processer sker undermedvetet – till exempel kan vi skilja en katt från en hund utan att tänka på det – medan andra innebär resonerande.

Det finns två möjliga tillvägagångssätt för det här problemet:

Top-down-metoden (Symboliskt resonerande) | Bottom-up-metoden (Neurala nätverk)
---------------------------------------|-------------------------------------
En top-down-metod modellerar hur en person resonerar för att lösa ett problem. Den innebär att **kunskap** hämtas från en människa och representeras i ett datorläsbart format. Vi behöver också utveckla ett sätt att modellera **resonerande** i en dator. | En bottom-up-metod modellerar strukturen hos den mänskliga hjärnan, som består av ett enormt antal enkla enheter som kallas **neuroner**. Varje neuron fungerar ungefär som ett viktat medelvärde av sina indata, och vi kan träna ett nätverk av neuroner att lösa användbara problem genom att tillhandahålla **träningsdata**.

Det finns också några andra möjliga tillvägagångssätt för intelligens:

* En **emergent**, **synergistisk** eller **multiagentmetod** bygger på att komplext intelligent beteende kan uppstå genom samspel mellan ett stort antal enkla agenter. Enligt [evolutionär cybernetik](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics)kan intelligens *uppstå* ur enklare, reaktivt beteende genom en process av *metasystemövergång*.

* En **evolutionär metod**, eller **genetisk algoritm** är en optimeringsprocess som bygger på evolutionens principer.

Vi kommer att gå igenom de här tillvägagångssätten senare i kursen, men just nu fokuserar vi på två huvudriktningar: top-down och bottom-up.

### Top-down-metoden

Med en **top-down-metod**, försöker vi modellera vårt resonerande. Eftersom vi kan följa våra tankar när vi resonerar kan vi försöka formalisera processen och programmera in den i datorn. Det här kallas **symboliskt resonerande**.

Människor har ofta regler i huvudet som vägleder deras beslutsprocesser. När en läkare till exempel ställer en diagnos kan hen märka att en person har feber och därför misstänka att det finns en inflammation i kroppen. Genom att tillämpa en stor uppsättning regler på ett specifikt problem kan läkaren komma fram till den slutliga diagnosen.

Det här tillvägagångssättet bygger i hög grad på **kunskapsrepresentation** och **resonerande**. Det kan vara svårt att hämta kunskap från en mänsklig expert, eftersom människor inte alltid kan förklara varje steg i ett beslut. För uppgifter som att uppskatta ålder utifrån ett foto kan det vara särskilt utmanande att skriva en fullständig och tillförlitlig uppsättning regler.

### Bottom-up-metoden

Alternativt kan vi försöka modellera de enklaste elementen i hjärnan – en neuron. Vi kan konstruera ett så kallat **artificiellt neuralt nätverk** i en dator och sedan försöka lära det att lösa problem genom att ge det exempel. Processen liknar hur ett nyfött barn lär sig om sin omgivning genom att observera den.

✅ Ta reda på lite om hur spädbarn lär sig. Vilka är de grundläggande delarna av ett spädbarns hjärna?

> | Hur är det med ML?         |      |
> |--------------|-----------|
> | Den del av artificiell intelligens som bygger på att datorer lär sig lösa ett problem utifrån data kallas **maskininlärning**. Vi kommer inte att gå igenom klassisk maskininlärning i den här kursen – vi hänvisar i stället till en separat kursplan: [Maskininlärning för nybörjare](http://aka.ms/ml-beginners) . |   ![ML för nybörjare](../../../../translated_images/sv/ml-for-beginners.9e4fed176fd5817d.webp)    |

## En kort historik över AI

Artificiell intelligens började utvecklas som ett forskningsområde i mitten av 1900-talet. Till en början var symboliskt resonerande ett dominerande tillvägagångssätt, vilket ledde till flera viktiga framgångar, till exempel expertsystem – datorprogram som kunde agera som experter inom vissa avgränsade problemområden. Det blev dock snart tydligt att ett sådant tillvägagångssätt inte gick att skala upp väl. Att hämta kunskap från en expert, representera den i en dator och hålla kunskapsbasen korrekt visade sig vara mycket komplicerat och i många fall alltför dyrt för att vara praktiskt. Detta ledde till den så kallade [AI-vintern](https://en.wikipedia.org/wiki/AI_winter) på 1970-talet.

<img alt="Brief History of AI" src="../../../../translated_images/sv/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Bild av [Dmitry Soshnikov](http://soshnikov.com)

Med tiden blev beräkningsresurser billigare och mer data blev tillgängliga, vilket gjorde att neurala nätverk började visa mycket goda resultat jämfört med människor inom många områden, till exempel datorseende och talförståelse. Under det senaste årtiondet har termen artificiell intelligens oftast använts som synonym för neurala nätverk, eftersom de flesta AI-framgångar vi hör talas om bygger på dem.

Vi kan se hur tillvägagångssätten har förändrats, till exempel när det gäller att skapa ett datorprogram som spelar schack:

* Tidiga schackprogram byggde på sökning – programmet försökte uttryckligen uppskatta motståndarens möjliga drag ett visst antal drag framåt och valde det bästa draget utifrån den bästa position som kunde uppnås inom några drag. Detta ledde till utvecklingen av den så kallade [alfa-beta-beskärningen](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) som sökalgoritm.
* Sökstrategier fungerar bra mot slutet av partiet, då sökutrymmet begränsas av ett litet antal möjliga drag. I början av partiet är sökutrymmet däremot enormt, och algoritmen kan förbättras genom att lära sig från befintliga partier mellan mänskliga spelare. Senare experiment använde så kallat [fallbaserat resonerande](https://en.wikipedia.org/wiki/Case-based_reasoning), där programmet sökte efter fall i kunskapsbasen som liknade den aktuella spelställningen.
* Moderna program som besegrar mänskliga spelare bygger på neurala nätverk och [förstärkningsinlärning](https://en.wikipedia.org/wiki/Reinforcement_learning), där programmen lär sig spela genom att spela länge mot sig själva och lära sig av sina egna misstag – ungefär som människor gör när de lär sig spela schack. Ett datorprogram kan dock spela många fler partier på mycket kortare tid och kan därför lära sig mycket snabbare.

✅ Ta reda på lite om andra spel som har spelats av AI.

På liknande sätt kan vi se hur metoderna för att skapa ”talande program” (som kanske klarar Turingtestet) har förändrats:

* Tidiga program av den här typen, till exempel [Eliza](https://en.wikipedia.org/wiki/ELIZA), byggde på mycket enkla grammatiska regler och på att omformulera inmatade meningar till frågor.
* Röstassistenter som Siri och Alexa är hybridsystem. De använder neurala nätverk för att omvandla tal till text och känna igen vad vi vill göra, och använder sedan någon form av resonerande eller uttryckliga algoritmer för att utföra de begärda åtgärderna. Produkter inom det här området förändras snabbt: Microsoft lade ned Cortana 2023 och 2024, och Google började ersätta Google Assistant med Gemini på telefoner i september 2026.
* Moderna stora språkmodeller kan skapa dialoger om många olika ämnen. Tillämpningar kan kombinera dem med verktyg eller andra komponenter, men deras flytande svar kan ändå vara felaktiga.

<img alt="the Turing test's evolution" src="../../../../translated_images/sv/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Bild av Dmitry Soshnikov, [foto](https://unsplash.com/photos/r8LmVbUKgns) av [Marina Abrosimova](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Senare AI-forskning

Den kraftiga tillväxten inom forskning om neurala nätverk började omkring 2010, när stora offentliga datamängder började bli tillgängliga. En enorm bildsamling som kallas [ImageNet](https://en.wikipedia.org/wiki/ImageNet), med omkring 14 miljoner annoterade bilder, ledde till att [ImageNet-utmaningen för storskalig visuell igenkänning](https://image-net.org/challenges/LSVRC/).

![noggrannhet i ILSVRC](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Bild av [Dmitry Soshnikov](http://soshnikov.com)

År 2012 [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) visade hur effektiva djupa [konvolutionella neurala nätverk](../4-ComputerVision/07-ConvNets/README.md) var för bildklassificering på ImageNet. CNN:er hade använts för bildklassificering redan före 2012. År 2015 ledde ResNet-arkitekturen till ytterligare en förbättring av ImageNet-klassificeringsriktmärket ([ResNet-artikeln](https://doi.org/10.1109/CVPR.2016.90)).

Sedan dess har neurala nätverk visat sig vara mycket framgångsrika inom många uppgifter:

---

År | Rapporterade jämförelser med mänsklig prestanda
-----|--------
2015 | [Bildklassificering](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Konversationsbaserad taligenkänning](https://arxiv.org/abs/1610.05256)
2018 | [Automatisk maskinöversättning](https://arxiv.org/abs/1803.05567) (Från kinesiska till engelska)
2020 | [Bildtextning](https://arxiv.org/abs/2009.13682)

Dessa jämförelser gäller specifika datamängder, utvärderingsmetoder och uppgifter; de innebär inte att ett system motsvarar människors förmåga i alla situationer.

Stora språkmodeller, som BERT och GPT, tränas på stora textmängder och kan anpassas för mer specifika uppgifter. Deras resultat måste utvärderas, särskilt när misstag kan orsaka skada. Vi kommer att lära oss mer om [naturlig språkbehandling](../5-NLP/README.md) senare i den här kursen.

## 🚀 Utmaning

Gör en rundtur på internet för att ta reda på var AI enligt din mening används mest effektivt. Är det i en kartapp, någon tal-till-text-tjänst eller ett videospel? Ta reda på hur systemet byggdes.

## [Efterföreläsningsquiz](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Repetition och självstudier

Repetera AI:s och ML:s historia genom att läsa igenom [den här lektionen](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Välj ett element från sketchnoten högst upp i den lektionen eller den här, och undersök det närmare för att förstå den kulturella kontext som har påverkat dess utveckling.

**Uppgift**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->