# Tekst weergeven als tensoren

## [Quiz vóór de les](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Tekstclassificatie

In het eerste deel van deze sectie richten we ons op de taak **tekstclassificatie** . We gebruiken de [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) -dataset, die nieuwsartikelen bevat zoals het volgende:

* Categorie: Sci/Tech
* Titel: bedrijf uit Kentucky wint subsidie voor onderzoek naar peptiden (AP)
* Tekst: AP - Een bedrijf dat is opgericht door een chemisch onderzoeker aan de University of Louisville heeft een subsidie gewonnen om ... te ontwikkelen.

Ons doel is om het nieuwsbericht op basis van de tekst in een van de categorieën in te delen.

## Tekst weergeven

Als we taken op het gebied van natuurlijke taalverwerking (NLP) met neurale netwerken willen oplossen, hebben we een manier nodig om tekst als tensoren weer te geven. Computers geven teksttekens al weer als getallen die aan lettertypen op je scherm zijn gekoppeld, met behulp van coderingen zoals ASCII of UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/nl/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Bron van de afbeelding](https://www.seobility.net/en/wiki/ASCII)

Als mensen begrijpen we wat elke letter **voorstelt**, en hoe alle tekens samen woorden van een zin vormen. Computers begrijpen dit echter niet vanzelf; een neuraal netwerk moet de betekenis tijdens het trainen leren.

Daarom kunnen we verschillende benaderingen gebruiken om tekst weer te geven:

* **Weergave op tekenniveau**, waarbij we tekst weergeven door elk teken als een getal te behandelen. Als we *C* verschillende tekens in ons tekstcorpus hebben, wordt het woord *Hello* weergegeven als een tensor van 5x*C* . Elke letter komt overeen met een tensor kolom in one-hotcodering.
* **Weergave op woordniveau**, waarbij we een **vocabulaire** maken van alle woorden in onze tekst en woorden vervolgens met one-hotcodering weergeven. Deze aanpak is in zekere zin beter, omdat afzonderlijke letters niet veel betekenis hebben. Door concepten op een hoger semantisch niveau te gebruiken — woorden — vereenvoudigen we de taak voor het neurale netwerk. Door de grote omvang van het woordenboek moeten we echter werken met hoogdimensionale schaarse tensoren.

Ongeacht de weergave moeten we de tekst eerst omzetten in een reeks **tokens**, waarbij elk token een teken, een woord of soms zelfs een deel van een woord is. Vervolgens zetten we het token om in een getal, doorgaans met behulp van een **vocabulaire**, en dit getal kan met one-hotcodering aan een neuraal netwerk worden gevoerd.

## N-grammen

In natuurlijke taal kan de precieze betekenis van woorden alleen in context worden bepaald. De betekenissen van bijvoorbeeld *neuraal netwerk* en *visnetwerk* lopen sterk uiteen. Een manier om hiermee rekening te houden, is ons model te baseren op woordparen en deze als afzonderlijke vocabulairetokens te beschouwen. Op die manier wordt de zin *Ik vind vissen echt leuk* weergegeven als de volgende reeks tokens: *Ik vind*, *vind vissen*, *vissen echt*, *echt leuk*. Het probleem met deze aanpak is dat de omvang van het woordenboek flink toeneemt en combinaties zoals *gaan vissen* en *gaan winkelen* door verschillende tokens worden weergegeven, die geen semantische overeenkomst met elkaar hebben, ondanks het gedeelde werkwoord.  

In sommige gevallen kunnen we ook tri-grammen gebruiken — combinaties van drie woorden. Daarom wordt deze aanpak vaak **n-grammen**. genoemd. Het is ook zinvol om n-grammen te gebruiken met een weergave op tekenniveau. In dat geval komen n-grammen ongeveer overeen met verschillende lettergrepen.

## Bag-of-words en TF/IDF

Bij taken zoals tekstclassificatie moeten we tekst kunnen weergeven als één vector met een vaste grootte, die we als invoer voor de uiteindelijke dichte classifier gebruiken. Een van de eenvoudigste manieren om dat te doen is alle afzonderlijke woordrepresentaties te combineren, bijvoorbeeld door ze op te tellen. Als we de one-hotcoderingen van elk woord optellen, krijgen we een vector met frequenties die aangeeft hoe vaak elk woord in de tekst voorkomt. Deze tekstrepresentatie heet een **bag-of-words** (BoW).

<img src="../../../../../translated_images/nl/bow.3811869cff59368d.webp" width="90%"/>

> Afbeelding van de auteur

Een BoW geeft in wezen weer welke woorden in een tekst voorkomen en hoe vaak, wat inderdaad een goede aanwijzing kan zijn voor het onderwerp van de tekst. Een nieuwsartikel over politiek bevat bijvoorbeeld waarschijnlijk woorden als *president* en *land*, terwijl een wetenschappelijke publicatie woorden kan bevatten zoals *deeltjesversneller*, *ontdekt*, enzovoort. Woordfrequenties kunnen dus in veel gevallen een goede aanwijzing geven voor de inhoud van een tekst.

Het probleem met BoW is dat bepaalde veelvoorkomende woorden, zoals *en*, *is*, enzovoort, in de meeste teksten voorkomen en de hoogste frequenties hebben, waardoor de woorden die echt belangrijk zijn naar de achtergrond verdwijnen. We kunnen het belang van die woorden verkleinen door rekening te houden met hoe vaak woorden in de hele documentcollectie voorkomen. Dit is het belangrijkste idee achter TF/IDF-benadering, die uitgebreider wordt behandeld in de notitieboeken bij deze les.

Geen van deze benaderingen kan echter volledig rekening houden met de **semantiek** van tekst. Daarvoor hebben we krachtigere neurale netwerkmodellen nodig, die we later in deze sectie bespreken.

## ✍️ Oefeningen: tekstrepresentatie

Ga verder met leren in de volgende notitieboeken:

* [Tekstrepresentatie met PyTorch](TextRepresentationPyTorch.ipynb)
* [Tekstrepresentatie met TensorFlow](TextRepresentationTF.ipynb)

## Conclusie

Tot nu toe hebben we technieken bestudeerd die verschillende woorden een gewicht op basis van hun frequentie kunnen geven. Ze kunnen echter geen betekenis of volgorde weergeven. Zoals de beroemde taalkundige J. R. Firth in 1935 zei: "De volledige betekenis van een woord is altijd afhankelijk van de context, en geen enkele studie naar betekenis buiten de context kan serieus worden genomen." Later in de cursus leren we hoe we met taalmodellering contextuele informatie uit tekst kunnen vastleggen.

## 🚀 Uitdaging

Probeer nog andere oefeningen met bag-of-words en verschillende datamodellen. Misschien doe je inspiratie op bij deze [wedstrijd op Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Herhaling en zelfstudie

Oefen je vaardigheden met tekstembeddings en bag-of-words-technieken op [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Opdracht: notitieboeken](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->