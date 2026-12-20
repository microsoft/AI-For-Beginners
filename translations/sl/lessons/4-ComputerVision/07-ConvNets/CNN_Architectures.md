# Znane arhitekture CNN

### VGG-16

VGG-16 je omrežje, ki je leta 2014 doseglo 92,7-odstotno natančnost pri razvrščanju po prvih petih razredih na ImageNetu. Ima naslednjo strukturo plasti:

![Plasti ImageNeta](../../../../../translated_images/sl/vgg-16-arch1.d901a5583b3a51ba.webp)

Kot lahko vidite, VGG sledi tradicionalni piramidni arhitekturi, ki je zaporedje konvolucijskih in združevalnih plasti.

![Piramida ImageNeta](../../../../../translated_images/sl/vgg-16-arch.64ff2137f50dd49f.webp)

> Slika iz [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet je družina modelov, ki jih je Microsoft Research predlagal leta 2015. Glavna zamisel ResNeta je uporaba **residualnih blokov**:

<img src="../../../../../translated_images/sl/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Slika iz [tega članka](https://arxiv.org/pdf/1512.03385.pdf)

Razlog za uporabo identitetne bližnjice je, da naša plast napove **razliko** med rezultatom prejšnje plasti in izhodom residualnega bloka – od tod ime *residualni*. Te bloke je veliko lažje učiti, z zlaganjem številnih takih blokov pa lahko sestavimo zelo globoka omrežja (najpogostejše različice so ResNet-50, ResNet-101 in ResNet-152, pri čemer število označuje število plasti).

O tem omrežju lahko razmišljate tudi kot o omrežju, ki lahko prilagodi svojo kompleksnost podatkovnemu naboru. Na začetku učenja omrežja so vrednosti uteži majhne, zato večina signala potuje skozi identitetne plasti bližnjic. Z napredovanjem učenja in povečevanjem uteži narašča pomembnost parametrov omrežja, omrežje pa se prilagaja, da zagotovi potrebno izrazno moč za pravilno razvrščanje učnih slik.

### Google Inception

Arhitektura Google Inception to zamisel še nadgradi in vsako plast omrežja zgradi kot kombinacijo več različnih poti:

<img src="../../../../../translated_images/sl/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Slika iz [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Tukaj moramo poudariti vlogo konvolucij 1x1, saj se sprva zdijo nesmiselne. Zakaj bi morali sliko obdelati s filtrom 1x1? Vendar ne smemo pozabiti, da konvolucijski filtri delujejo tudi z več globinskimi kanali (sprva – z barvami RGB, v naslednjih plasteh pa s kanali za različne filtre), konvolucija 1x1 pa se uporablja za mešanje teh vhodnih kanalov z različnimi učljivimi utežmi. Lahko jo obravnavamo tudi kot podvzorčenje (združevanje) po dimenziji kanalov.

Tukaj je [dobra objava na blogu](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) o tej temi in [izvirni članek](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet je družina modelov z manjšo velikostjo, primernih za mobilne naprave. Uporabite jih, če imate omejene vire in ste pripravljeni žrtvovati nekaj natančnosti. Njihova glavna zamisel je tako imenovana **globinsko ločljiva konvolucija**, ki omogoča predstavitev konvolucijskih filtrov kot kombinacije prostorskih konvolucij in konvolucije 1x1 po globinskih kanalih. S tem se znatno zmanjša število parametrov, zato je omrežje manjše in ga je lažje učiti z manj podatki.

Tukaj je [dobra objava na blogu o MobileNetu](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Sklep

V tej enoti ste spoznali glavno zamisel nevronskih omrežij za računalniški vid – konvolucijska omrežja. Arhitekture iz resničnega sveta, ki poganjajo omrežja za razvrščanje slik, zaznavanje predmetov in celo ustvarjanje slik, temeljijo na CNN-jih, le da imajo več plasti in uporabljajo dodatne učne trike.

## 🚀 Izziv

V priloženih zvezkih so na dnu opombe o tem, kako doseči večjo natančnost. Izvedite nekaj poskusov in preverite, ali lahko dosežete večjo natančnost.

## [Preverjanje znanja po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Ponovitev in samostojno učenje

Čeprav se CNN-ji najpogosteje uporabljajo pri nalogah računalniškega vida, so na splošno primerni za izločanje vzorcev fiksne velikosti. Če na primer obdelujemo zvoke, lahko CNN-je uporabimo tudi za iskanje določenih vzorcev v zvočnem signalu – v tem primeru bi bili filtri enodimenzionalni (in tak CNN bi se imenoval 1D-CNN). Včasih se za izločanje značilk v večdimenzionalnem prostoru, na primer za zaznavanje določenih dogodkov v videoposnetku, uporabljajo tudi 3D-CNN-ji – CNN lahko zazna določene vzorce spreminjanja značilk skozi čas. Ponovite snov in se samostojno poučite o drugih nalogah, pri katerih je mogoče uporabiti CNN-je.

## [Naloga](lab/README.md)

V tej laboratorijski vaji boste razvrščali različne pasme mačk in psov. Te slike so kompleksnejše od nabora podatkov MNIST, imajo višje dimenzije in vključujejo več kot 10 razredov.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->