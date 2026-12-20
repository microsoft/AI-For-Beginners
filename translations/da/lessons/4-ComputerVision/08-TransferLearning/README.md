# Fortrænede netværk og overførselslæring

Træning af CNN'er kan tage lang tid, og der kræves mange data til opgaven. Meget af tiden bruges dog på at lære de bedste lavniveaufiltre, som et netværk kan bruge til at udtrække mønstre fra billeder. Et naturligt spørgsmål melder sig: Kan vi bruge et neuralt netværk, der er trænet på ét datasæt, og tilpasse det til at klassificere andre billeder uden at skulle gennemføre en fuld træningsproces?

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Denne tilgang kaldes **overførselslæring**, fordi vi overfører noget viden fra én model af et neuralt netværk til en anden. Ved overførselslæring starter vi typisk med en fortrænet model, der er trænet på et stort billeddatasæt, såsom **ImageNet**. Disse modeller kan allerede være gode til at udtrække forskellige egenskaber fra generiske billeder, og i mange tilfælde kan man opnå et godt resultat blot ved at bygge en klassifikator oven på de udtrukne egenskaber.

> ✅ Overførselslæring er et begreb, man også finder inden for andre akademiske fagområder, såsom uddannelse. Det henviser til processen med at tage viden fra ét domæne og anvende den i et andet.

## Fortrænede modeller som egenskabsudtrækkere

De konvolutionelle netværk, som vi talte om i det foregående afsnit, indeholdt en række lag, der hver især skal udtrække bestemte egenskaber fra billedet, fra kombinationer af pixels på lavt niveau (såsom vandrette/lodrette linjer eller streger), til kombinationer af egenskaber på højere niveau, der svarer til ting som et øje eller en flamme. Hvis vi træner en CNN på et tilstrækkeligt stort datasæt med generiske og forskelligartede billeder, bør netværket lære at udtrække disse fælles egenskaber.

Både Keras og PyTorch indeholder funktioner, der gør det nemt at indlæse fortrænede vægte til neurale netværk med nogle almindelige arkitekturer. De fleste af dem er trænet på ImageNet-billeder. De mest anvendte beskrives på siden om [CNN-arkitekturer](../07-ConvNets/CNN_Architectures.md) fra den foregående lektion. Du kan især overveje at bruge en af følgende:

* **VGG-16/VGG-19** er relativt enkle modeller, der stadig giver god nøjagtighed, så de er et godt første forsøg, hvis man vil se, hvordan overførselslæring fungerer. De er dog store (VGG-16-vægtene fylder omkring 500 MB), så i rigtige projekter får man ofte bedre nøjagtighed i forhold til størrelsen med nyere modeller som ResNet.
* **ResNet** er en familie af modeller, som blev foreslået af Microsoft Research i 2015. De har flere lag end VGG, men er som regel mere nøjagtige og kræver færre parametre.
* **MobileNet** er en familie af modeller med reduceret størrelse, der egner sig til mobile enheder. Brug dem, hvis du har begrænsede ressourcer og kan gå på kompromis med en smule nøjagtighed.

Her er eksempler på egenskaber, som VGG-16-netværket har udtrukket fra et billede af en kat:

![Egenskaber udtrukket af VGG-16](../../../../../translated_images/da/features.6291f9c7ba3a0b95.webp)

## Datasættet med katte og hunde

I dette eksempel bruger vi et datasæt med [katte og hunde](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), som ligger meget tæt på et klassifikationsscenarie med billeder fra virkeligheden.

## ✍️ Øvelse: Overførselslæring

Lad os se overførselslæring i praksis i de tilhørende notesbøger:

* [Overførselslæring – PyTorch](TransferLearningPyTorch.ipynb)
* [Overførselslæring – TensorFlow](TransferLearningTF.ipynb)

## Visualisering af en adversarial kat

Et fortrænet neuralt netværk indeholder forskellige mønstre i sin *hjerne*, herunder forestillinger om en **ideel kat** (samt en ideel hund, en ideel zebra osv.). Det kunne være interessant på en eller anden måde at **visualisere dette billede**. Det er dog ikke enkelt, fordi mønstrene er spredt ud over hele netværkets vægte og desuden er organiseret i en hierarkisk struktur.

En tilgang er at starte med et tilfældigt billede og derefter forsøge at bruge **gradientnedstigningsoptimering** til at justere billedet, så netværket begynder at tro, at det er en kat. 

![Løkke for billedoptimering](../../../../../translated_images/da/ideal-cat-loop.999fbb8ff306e044.webp)

Hvis vi gør dette, får vi dog noget, der minder meget om tilfældig støj. Det skyldes, at *der er mange måder at få netværket til at tro, at inputbilledet forestiller en kat*, herunder nogle, der ikke giver visuel mening. Selvom disse billeder indeholder mange mønstre, der er typiske for en kat, er der ikke noget, der sikrer, at de fremstår tydeligt som billeder.

For at forbedre resultatet kan vi tilføje et ekstra led til tabsfunktionen, som kaldes **variationstab**. Det er et mål for, hvor ens billedets nabopixels er. Når variationstabet minimeres, bliver billedet mere jævnt, og støj fjernes, så der kommer visuelt mere tiltalende mønstre frem. Her er et eksempel på sådanne "ideelle" billeder, der med stor sandsynlighed klassificeres som henholdsvis en kat og en zebra:

![Ideel kat](../../../../../translated_images/da/ideal-cat.203dd4597643d6b0.webp) | ![Ideel zebra](../../../../../translated_images/da/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Ideel kat* | *Ideel zebra*

En lignende tilgang kan bruges til at udføre såkaldte **adversarielle angreb** på et neuralt netværk. Antag, at vi vil narre et neuralt netværk til at få en hund til at ligne en kat. Hvis vi tager et billede af en hund, som netværket genkender som en hund, kan vi justere det en smule ved hjælp af gradientnedstigningsoptimering, indtil netværket begynder at klassificere det som en kat:

![Billede af en hund](../../../../../translated_images/da/original-dog.8f68a67d2fe0911f.webp) | ![Billede af en hund, der klassificeres som en kat](../../../../../translated_images/da/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Originalbillede af en hund* | *Billede af en hund, der klassificeres som en kat*

Se koden til at genskabe resultaterne ovenfor i følgende notesbog:

* [Ideel og adversarial kat – TensorFlow](AdversarialCat_TF.ipynb)
## Konklusion

Med overførselslæring kan du hurtigt sammensætte en klassifikator til en brugerdefineret objektklassifikationsopgave og opnå høj nøjagtighed. Du kan se, at de mere komplekse opgaver, vi løser nu, kræver større beregningskraft og ikke let kan løses på CPU'en. I den næste enhed vil vi forsøge at bruge en mere letvægtsimplementering til at træne den samme model med færre beregningsressourcer, hvilket kun giver en lidt lavere nøjagtighed.

## 🚀 Udfordring

I de tilhørende notesbøger er der nederst noter om, hvordan overførsel af viden fungerer bedst med nogenlunde ensartede træningsdata (et nyt dyr, måske). Eksperimentér med helt nye typer billeder for at se, hvor godt eller dårligt dine modeller med overført viden klarer sig.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Gennemgang og selvstudium

Læs [TrainingTricks.md](TrainingTricks.md) for at uddybe din viden om nogle andre måder at træne dine modeller på.

## [Opgave](lab/README.md)

I dette laboratoriearbejde bruger vi et virkeligt datasæt med kæledyr fra [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) med 37 racer af katte og hunde, og vi bygger en klassifikator med overførselslæring.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->