# Velkjente CNN-arkitekturer

### VGG-16

VGG-16 er et nettverk som oppnådde 92,7 % nøyaktighet i ImageNet-klassifisering med topp 5 i 2014. Det har følgende lagstruktur:

![ImageNet-lag](../../../../../translated_images/no/vgg-16-arch1.d901a5583b3a51ba.webp)

Som du kan se, følger VGG en tradisjonell pyramidearkitektur, som består av en sekvens med konvolusjons- og poolinglag.

![ImageNet-pyramide](../../../../../translated_images/no/vgg-16-arch.64ff2137f50dd49f.webp)

> Bilde fra [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet er en familie med modeller foreslått av Microsoft Research i 2015. Hovedideen bak ResNet er å bruke **residualblokker**:

<img src="../../../../../translated_images/no/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Bilde fra [denne artikkelen](https://arxiv.org/pdf/1512.03385.pdf)

Grunnen til å bruke en identitetsgjennomkobling er å få laget til å forutsi **forskjellen** mellom resultatet fra et tidligere lag og utdataene fra residualblokken – derav navnet *residual*. Disse blokkene er mye enklere å trene, og man kan konstruere svært dype nettverk ved å stable mange slike blokker oppå hverandre (de vanligste variantene er ResNet-50, ResNet-101 og ResNet-152, der tallet angir antall lag).

Du kan også tenke på dette nettverket som om det kan tilpasse kompleksiteten sin til datasettet. I starten av treningen har nettverksvektene små verdier, og det meste av signalet går gjennom identitetslagene som leder signalet videre. Etter hvert som treningen går fremover og vektene blir større, øker betydningen av nettverksparametrene, og nettverket tilpasser seg for å oppnå den uttrykkskraften som trengs for å klassifisere treningsbildene korrekt.

### Google Inception

Google Inception-arkitekturen tar denne ideen et skritt videre og bygger hvert nettverkslag som en kombinasjon av flere ulike baner:

<img src="../../../../../translated_images/no/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Bilde fra [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Her må vi understreke rollen til 1x1-konvolusjoner, fordi de ved første øyekast ikke gir mening. Hvorfor skulle vi bruke et 1x1-filter på bildet? Du må imidlertid huske at konvolusjonsfiltre også fungerer med flere dybdekanaler (opprinnelig – RGB-farger, i senere lag – kanaler for ulike filtre), og 1x1-konvolusjon brukes til å blande disse inndatakanalene ved hjelp av ulike trenbare vekter. Den kan også betraktes som nedsampling (pooling) over kanaldimensjonen.

Her er [et godt blogginnlegg](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) om emnet, og [den opprinnelige artikkelen](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet er en familie med modeller av redusert størrelse, egnet for mobile enheter. Bruk dem hvis du har begrensede ressurser og kan ofre litt nøyaktighet. Hovedideen bak dem er den såkalte **dybdevis separerbare konvolusjonen**, som gjør det mulig å representere konvolusjonsfiltre som en kombinasjon av romlige konvolusjoner og 1x1-konvolusjon over dybdekanalene. Dette reduserer antallet parametere betydelig, slik at nettverket blir mindre og også enklere å trene med mindre data.

Her er [et godt blogginnlegg om MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Konklusjon

I denne enheten har du lært hovedkonseptet bak nevrale nettverk for datamaskinsyn – konvolusjonelle nettverk. Arkitekturer fra virkeligheten som driver bildegjenkjenning, objektdeteksjon og til og med nettverk for bildegenerering, er alle basert på CNN-er, bare med flere lag og noen ekstra treningsteknikker.

## 🚀 Utfordring

I de tilhørende notatbøkene finner du nederst merknader om hvordan du kan oppnå større nøyaktighet. Gjør noen eksperimenter for å se om du kan oppnå høyere nøyaktighet.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Repetisjon og selvstudium

Selv om CNN-er oftest brukes til oppgaver innen datamaskinsyn, egner de seg generelt godt til å trekke ut mønstre med fast størrelse. Hvis vi for eksempel arbeider med lyd, kan vi også bruke CNN-er til å lete etter bestemte mønstre i lydsignalet – i så fall ville filtrene være endimensjonale ((og dette CNN-et ville bli kalt 1D-CNN)). Noen ganger brukes også 3D-CNN-er til å trekke ut trekk i et flerdimensjonalt rom, for eksempel bestemte hendelser i en video – CNN-er kan fange opp bestemte mønstre i hvordan trekk endres over tid. Les mer og gjør selvstudier om andre oppgaver som kan løses med CNN-er.

## [Oppgave](lab/README.md)

I denne laboratorieoppgaven skal du klassifisere ulike katteraser og hunderaser. Disse bildene er mer komplekse enn MNIST-datasettet og har høyere dimensjoner, og det finnes mer enn 10 klasser.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->