# Forhåndstrente nettverk og overføringslæring

Det kan ta lang tid å trene CNN-er, og oppgaven krever mye data. Mye av tiden går imidlertid med til å lære de beste lavnivåfiltrene som et nettverk kan bruke til å hente ut mønstre fra bilder. Et naturlig spørsmål melder seg: Kan vi bruke et nevralt nettverk som er trent på ett datasett, og tilpasse det til å klassifisere andre bilder uten å måtte gjennomføre en full treningsprosess?

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Denne tilnærmingen kalles **overføringslæring**, fordi vi overfører noe kunnskap fra én modell av et nevralt nettverk til en annen. Ved overføringslæring starter vi vanligvis med en forhåndstrent modell, som er trent på et stort bildedatasett, for eksempel **ImageNet**. Disse modellene kan allerede være flinke til å hente ut ulike egenskaper fra generelle bilder, og i mange tilfeller kan det gi et godt resultat å bare bygge en klassifikator oppå egenskapene som er hentet ut.

> ✅ Overføringslæring er et begrep du også finner innen andre akademiske fagområder, som pedagogikk. Det viser til prosessen der man tar kunnskap fra ett domene og anvender den på et annet.

## Forhåndstrente modeller som egenskapsuttrekkere

De konvolusjonelle nettverkene vi snakket om i forrige del, besto av en rekke lag, som hvert skal hente ut bestemte egenskaper fra bildet, fra lavnivåkombinasjoner av piksler (som horisontale/vertikale linjer eller streker), til kombinasjoner av egenskaper på høyere nivå, som tilsvarer ting som et øye eller en flamme. Hvis vi trener et CNN på et tilstrekkelig stort datasett med generelle og varierte bilder, bør nettverket lære å hente ut disse vanlige egenskapene.

Både Keras og PyTorch har funksjoner som gjør det enkelt å laste inn forhåndstrente vekter for nevrale nettverk med noen vanlige arkitekturer. De fleste av disse er trent på ImageNet-bilder. De mest brukte er beskrevet på siden om [CNN-arkitekturer](../07-ConvNets/CNN_Architectures.md) fra forrige leksjon. Du kan særlig vurdere å bruke en av følgende:

* **VGG-16/VGG-19** er relativt enkle modeller som likevel gir god nøyaktighet, så de er et godt første forsøk for å se hvordan overføringslæring fungerer. De er imidlertid store (vektene til VGG-16 er på omtrent 500 MB), så i reelle prosjekter får du ofte bedre nøyaktighet i forhold til størrelsen med nyere modeller som ResNet.
* **ResNet** er en familie av modeller foreslått av Microsoft Research i 2015. De har flere lag enn VGG, men er vanligvis mer nøyaktige og krever færre parametere.
* **MobileNet** er en familie av modeller med redusert størrelse, egnet for mobile enheter. Bruk dem hvis du har begrensede ressurser og kan ofre litt nøyaktighet.

Her er eksempler på egenskaper som VGG-16-nettverket har hentet ut fra et bilde av en katt:

![Egenskaper hentet ut av VGG-16](../../../../../translated_images/no/features.6291f9c7ba3a0b95.webp)

## Datasett med katter og hunder

I dette eksemplet bruker vi et datasett med [katter og hunder](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), som ligger svært nær et realistisk scenario for bildeklassifisering.

## ✍️ Øvelse: Overføringslæring

La oss se overføringslæring i praksis i de tilhørende notatbøkene:

* [Overføringslæring – PyTorch](TransferLearningPyTorch.ipynb)
* [Overføringslæring – TensorFlow](TransferLearningTF.ipynb)

## Visualisering av en adversarial katt

Et forhåndstrent nevralt nettverk inneholder ulike mønstre i *hjernen*, sin, blant annet forestillinger om en **ideell katt** (så vel som en ideell hund, en ideell sebra osv.). Det ville vært interessant å på en eller annen måte **visualisere dette bildet**. Det er imidlertid ikke enkelt, fordi mønstrene er spredt utover vektene i hele nettverket og dessuten organisert i en hierarkisk struktur.

Én tilnærming er å starte med et tilfeldig bilde og deretter prøve å bruke en teknikk for **gradientnedstigning** til å justere bildet slik at nettverket begynner å tro at det er en katt. 

![Løkke for bildeoptimalisering](../../../../../translated_images/no/ideal-cat-loop.999fbb8ff306e044.webp)

Hvis vi gjør dette, får vi imidlertid noe som ligner svært mye på tilfeldig støy. Dette skyldes at *det finnes mange måter å få nettverket til å tro at inndataene er et bilde av en katt*, blant annet noen som ikke gir visuell mening. Selv om disse bildene inneholder mange mønstre som er typiske for en katt, er det ingenting som gjør at de må se tydelig ut som noe bestemt.

For å forbedre resultatet kan vi legge til et nytt ledd i tapsfunksjonen, som kalles **variasjonstap**. Dette er et mål på hvor like nabopikslene i bildet er. Når variasjonstapet minimeres, blir bildet jevnere og støyen fjernes – og dermed kommer visuelt mer tiltalende mønstre fram. Her er et eksempel på slike «ideelle» bilder, som klassifiseres med høy sannsynlighet som katt og sebra:

![Ideell katt](../../../../../translated_images/no/ideal-cat.203dd4597643d6b0.webp) | ![Ideell sebra](../../../../../translated_images/no/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Ideell katt* | *Ideell sebra*

En lignende tilnærming kan brukes til å utføre såkalte **adversarialangrep** på et nevralt nettverk. La oss si at vi vil lure et nevralt nettverk til å se en hund som en katt. Hvis vi tar et bilde av en hund som nettverket gjenkjenner som en hund, kan vi så justere det litt ved hjelp av gradientnedstigning, helt til nettverket begynner å klassifisere det som en katt:

![Bilde av en hund](../../../../../translated_images/no/original-dog.8f68a67d2fe0911f.webp) | ![Bilde av en hund klassifisert som en katt](../../../../../translated_images/no/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Opprinnelig bilde av en hund* | *Bilde av en hund klassifisert som en katt*

Se koden for å gjenskape resultatene ovenfor i følgende notatbok:

* [Ideell og adversarial katt – TensorFlow](AdversarialCat_TF.ipynb)
## Konklusjon

Ved hjelp av overføringslæring kan du raskt sette sammen en klassifikator for en tilpasset objektklassifiseringsoppgave og oppnå høy nøyaktighet. Du ser at de mer komplekse oppgavene vi løser nå, krever større beregningskraft og ikke uten videre kan løses på CPU-en. I neste enhet skal vi prøve å bruke en lettere implementasjon for å trene den samme modellen med færre beregningsressurser, noe som bare gir litt lavere nøyaktighet.

## 🚀 Utfordring

I de tilhørende notatbøkene finner du nederst merknader om hvordan overføring av kunnskap fungerer best med treningsdata som er nokså like (en ny type dyr, kanskje). Eksperimenter med helt nye typer bilder for å se hvor godt eller dårlig modellene dine for kunnskapsoverføring fungerer.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Repetisjon og selvstudium

Les gjennom [TrainingTricks.md](TrainingTricks.md) for å lære mer om andre måter å trene modellene dine på.

## [Oppgave](lab/README.md)

I denne øvingen bruker vi det virkelige [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) Pets-datasettet med 37 raser av katter og hunder, og vi skal bygge en klassifikator med overføringslæring.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->