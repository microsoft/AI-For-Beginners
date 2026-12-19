# Voorgetrainde netwerken en transfer learning

Het trainen van CNN's kan veel tijd kosten en voor die taak is veel data nodig. Een groot deel van die tijd wordt echter besteed aan het leren van de beste filters op laag niveau die een netwerk kan gebruiken om patronen uit afbeeldingen te halen. Een natuurlijke vraag is: kunnen we een neuraal netwerk gebruiken dat op één dataset is getraind en het aanpassen om andere afbeeldingen te classificeren, zonder een volledig trainingsproces te vereisen?

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Deze aanpak heet **transfer learning**, omdat we kennis van het ene neurale-netwerkmodel overdragen naar het andere. Bij transfer learning beginnen we doorgaans met een voorgetraind model, dat is getraind op een grote dataset met afbeeldingen, zoals **ImageNet**. Deze modellen kunnen al goed verschillende kenmerken uit algemene afbeeldingen halen. In veel gevallen levert het bouwen van een classifier boven op die geëxtraheerde kenmerken al een goed resultaat op.

> ✅ Transfer learning is een term die je ook in andere academische vakgebieden tegenkomt, zoals het onderwijs. Het verwijst naar het proces waarbij kennis uit het ene domein wordt meegenomen en toegepast in een ander domein.

## Voorgetrainde modellen als kenmerkextractors

De convolutionele netwerken waar we het in de vorige sectie over hebben gehad, bevatten een aantal lagen. Elke laag is bedoeld om bepaalde kenmerken uit de afbeelding te halen, beginnend met combinaties van pixels op laag niveau (zoals horizontale/verticale lijn of streep), tot combinaties van kenmerken op een hoger niveau, die overeenkomen met dingen zoals een oog of een vlam. Als we een CNN trainen op een voldoende grote dataset met algemene en diverse afbeeldingen, zou het netwerk moeten leren om die algemene kenmerken te extraheren.

Zowel Keras als PyTorch bevatten functies om eenvoudig voorgetrainde gewichten van neurale netwerken voor een aantal gangbare architecturen te laden. De meeste daarvan zijn getraind op afbeeldingen van ImageNet. De meestgebruikte worden beschreven op de pagina [CNN-architecturen](../07-ConvNets/CNN_Architectures.md) uit de vorige les. Je kunt met name een van de volgende modellen overwegen:

* **VGG-16/VGG-19** zijn relatief eenvoudige modellen die toch een goede nauwkeurigheid bieden, dus ze vormen een goed eerste voorbeeld om te zien hoe transfer learning werkt. Ze zijn echter groot (de gewichten van VGG-16 zijn ongeveer 500 MB), dus voor echte projecten krijg je met nieuwere modellen zoals ResNet vaak een hogere nauwkeurigheid voor dezelfde omvang.
* **ResNet** is een familie van modellen die in 2015 door Microsoft Research werd voorgesteld. Ze hebben meer lagen dan VGG, maar zijn doorgaans nauwkeuriger en hebben minder parameters nodig.
* **MobileNet** is een familie van modellen met een kleinere omvang, geschikt voor mobiele apparaten. Gebruik deze modellen als je weinig middelen tot je beschikking hebt en een beetje nauwkeurigheid kunt inleveren.

Hier zie je voorbeelden van kenmerken die het VGG-16-netwerk heeft geëxtraheerd uit een afbeelding van een kat:

![Kenmerken geëxtraheerd door VGG-16](../../../../../translated_images/nl/features.6291f9c7ba3a0b95.webp)

## Dataset met katten en honden

In dit voorbeeld gebruiken we een dataset met [katten en honden](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), die sterk lijkt op een realistisch scenario voor beeldclassificatie.

## ✍️ Oefening: Transfer learning

Laten we transfer learning in actie zien in de bijbehorende notebooks:

* [Transfer learning - PyTorch](TransferLearningPyTorch.ipynb)
* [Transfer learning - TensorFlow](TransferLearningTF.ipynb)

## Een adversariële kat visualiseren

Een voorgetraind neuraal netwerk bevat verschillende patronen in zijn *brein*, waaronder ideeën over de **ideale kat** (en ook de ideale hond, de ideale zebra, enzovoort). Het zou interessant zijn om deze afbeelding op een of andere manier te **visualiseren**. Dit is echter niet eenvoudig, omdat patronen verspreid zijn over alle gewichten van het netwerk en bovendien hiërarchisch zijn georganiseerd.

Een aanpak is om met een willekeurige afbeelding te beginnen en vervolgens de techniek van **gradiëntafdaling** te gebruiken om die afbeelding zo aan te passen dat het netwerk gaat denken dat het een kat is. 

![Optimalisatielus voor afbeeldingen](../../../../../translated_images/nl/ideal-cat-loop.999fbb8ff306e044.webp)

Als we dit echter doen, krijgen we iets dat sterk lijkt op willekeurige ruis. Dat komt doordat *er veel manieren zijn om het netwerk te laten denken dat de invoerafbeelding een kat is*, waaronder manieren die visueel nergens op slaan. Hoewel die afbeeldingen veel patronen bevatten die typisch zijn voor een kat, is er niets dat ervoor zorgt dat ze er visueel herkenbaar uitzien.

Om het resultaat te verbeteren, kunnen we een extra term toevoegen aan de verliesfunctie, die **variatieverlies**. wordt genoemd. Dit is een maatstaf voor de mate waarin naburige pixels van de afbeelding op elkaar lijken. Door het variatieverlies te minimaliseren, wordt de afbeelding vloeiender en verdwijnt de ruis, waardoor visueel aantrekkelijkere patronen zichtbaar worden. Hier zie je voorbeelden van zulke 'ideale' afbeeldingen, die met hoge waarschijnlijkheid als kat en als zebra worden geclassificeerd:

![Ideale kat](../../../../../translated_images/nl/ideal-cat.203dd4597643d6b0.webp) | ![Ideale zebra](../../../../../translated_images/nl/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Ideale kat* | *Ideale zebra*

Een vergelijkbare aanpak kan worden gebruikt om zogenaamde **adversariële aanvallen** uit te voeren op een neuraal netwerk. Stel dat we een neuraal netwerk willen misleiden en een hond op een kat willen laten lijken. Als we een afbeelding van een hond nemen die door een netwerk als hond wordt herkend, kunnen we die met behulp van gradiëntafdaling een beetje aanpassen totdat het netwerk de afbeelding als kat begint te classificeren:

![Afbeelding van een hond](../../../../../translated_images/nl/original-dog.8f68a67d2fe0911f.webp) | ![Afbeelding van een hond die als kat wordt geclassificeerd](../../../../../translated_images/nl/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Oorspronkelijke afbeelding van een hond* | *Afbeelding van een hond die als kat wordt geclassificeerd*

Bekijk de code om de bovenstaande resultaten te reproduceren in de volgende notebook:

* [Ideale en adversariële kat - TensorFlow](AdversarialCat_TF.ipynb)
## Conclusie

Met transfer learning kun je snel een classifier maken voor een aangepaste objectclassificatietaak en een hoge nauwkeurigheid bereiken. Je ziet dat de complexere taken die we nu oplossen meer rekenkracht vereisen en niet gemakkelijk op de CPU kunnen worden uitgevoerd. In de volgende eenheid proberen we een lichtere implementatie te gebruiken om hetzelfde model met minder rekenkracht te trainen, wat slechts een iets lagere nauwkeurigheid oplevert.

## 🚀 Uitdaging

In de bijbehorende notebooks staan onderaan opmerkingen over hoe transfer learning het beste werkt met enigszins vergelijkbare trainingsgegevens (bijvoorbeeld een nieuw soort dier). Experimenteer met compleet nieuwe soorten afbeeldingen om te zien hoe goed of slecht je modellen voor transfer learning presteren.

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Herhaling en zelfstudie

Lees [TrainingTricks.md](TrainingTricks.md) door om meer te leren over andere manieren om je modellen te trainen.

## [Opdracht](lab/README.md)

In dit practicum gebruiken we de realistische [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) dataset met huisdieren, met 37 katten- en hondenrassen, en bouwen we een classifier met transfer learning.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->