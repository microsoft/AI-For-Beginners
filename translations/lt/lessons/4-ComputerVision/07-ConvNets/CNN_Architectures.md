# Žinomos CNN architektūros

### VGG-16

VGG-16 – tai tinklas, kuris 2014 m. pasiekė 92,7 % tikslumą pagal „ImageNet“ top-5 klasifikavimo rodiklį. Jo sluoksnių struktūra tokia:

![„ImageNet“ sluoksniai](../../../../../translated_images/lt/vgg-16-arch1.d901a5583b3a51ba.webp)

Kaip matote, VGG laikosi tradicinės piramidės architektūros, kurią sudaro nuosekliai išdėstyti konvoliucijos ir telkimo sluoksniai.

![„ImageNet“ piramidė](../../../../../translated_images/lt/vgg-16-arch.64ff2137f50dd49f.webp)

> Paveikslėlis iš [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet – tai modelių šeima, kurią 2015 m. pasiūlė „Microsoft Research“. Pagrindinė ResNet idėja – naudoti **liekamuosius blokus**:

<img src="../../../../../translated_images/lt/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Paveikslėlis iš [šio straipsnio](https://arxiv.org/pdf/1512.03385.pdf)

Tapatybės perdavimo naudojimo priežastis yra ta, kad mūsų sluoksnis prognozuotų **skirtumą** tarp ankstesnio sluoksnio rezultato ir liekamojo bloko išvesties – iš čia kilo pavadinimas *liekamasis*. Šiuos blokus daug lengviau apmokyti, o sukraunant daugybę tokių blokų galima sukurti labai gilius tinklus (dažniausi variantai yra ResNet-50, ResNet-101 ir ResNet-152, kur skaičius nurodo sluoksnių kiekį).

Šį tinklą taip pat galima laikyti gebančiu pritaikyti savo sudėtingumą prie duomenų rinkinio. Kai pradedate apmokyti tinklą, svorių reikšmės būna mažos, todėl didžioji signalo dalis perduodama tapatybės perdavimo sluoksniais. Vykstant apmokymui ir didėjant svoriams, tinklo parametrų reikšmė auga, o tinklas prisitaiko, kad įgytų reikiamą išraiškos galią ir galėtų teisingai klasifikuoti mokymo vaizdus.

### „Google Inception“

„Google Inception“ architektūra šią idėją plėtoja dar toliau: kiekvienas tinklo sluoksnis sudaromas iš kelių skirtingų lygiagrečių šakų:

<img src="../../../../../translated_images/lt/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Paveikslėlis iš [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Čia reikia pabrėžti 1x1 konvoliucijų vaidmenį, nes iš pradžių jos atrodo beprasmės. Kam reikėtų vaizdą apdoroti 1x1 filtru? Tačiau reikia prisiminti, kad konvoliucijos filtrai taip pat veikia su keliais gylio kanalais (iš pradžių – RGB spalvų, vėlesniuose sluoksniuose – skirtingų filtrų kanalais), o 1x1 konvoliucija naudojama šiems įvesties kanalams sumaišyti naudojant skirtingus apmokomuosius svorius. Ją taip pat galima laikyti mažinimu (telkimo būdu) kanalų matmenyje.

Štai [geras tinklaraščio įrašas](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) šia tema ir [originalus straipsnis](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet – tai sumažinto dydžio modelių šeima, tinkama mobiliesiems įrenginiams. Naudokite šiuos modelius, jei turite mažai išteklių ir galite paaukoti šiek tiek tikslumo. Pagrindinė jų idėja – vadinamoji **gylio atskiriamoji konvoliucija**, leidžianti konvoliucijos filtrus pavaizduoti kaip erdvinių konvoliucijų ir 1x1 konvoliucijos gylio kanaluose kompoziciją. Taip gerokai sumažinamas parametrų skaičius, todėl tinklas tampa mažesnis ir jį lengviau apmokyti naudojant mažiau duomenų.

Štai [geras tinklaraščio įrašas apie MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Išvada

Šiame skyriuje susipažinote su pagrindine kompiuterinės regos neuroninių tinklų koncepcija – konvoliuciniais tinklais. Tikroviškos architektūros, naudojamos vaizdams klasifikuoti, objektams aptikti ir net vaizdams generuoti, visos pagrįstos CNN – jos tiesiog turi daugiau sluoksnių ir naudoja papildomų apmokymo gudrybių.

## 🚀 Iššūkis

Pridedamų užrašinių pabaigoje rasite pastabų apie tai, kaip pasiekti didesnį tikslumą. Atlikite eksperimentų ir patikrinkite, ar pavyks pasiekti didesnį tikslumą.

## [Paskaitos testas](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Apžvalga ir savarankiškas mokymasis

Nors CNN dažniausiai naudojami kompiuterinės regos užduotims, jie apskritai gerai ištraukia fiksuoto dydžio šablonus. Pavyzdžiui, jei nagrinėjame garsus, galime naudoti CNN konkretiems garso signalo šablonams ieškoti – tokiu atveju filtrai būtų vienmačiai (o toks CNN būtų vadinamas 1D-CNN). Kartais požymiams iš daugiamatės erdvės išgauti naudojami 3D-CNN, pavyzdžiui, tam tikriems vaizdo įraše vykstantiems įvykiams analizuoti – CNN gali aptikti tam tikrus požymių kitimo laikui bėgant šablonus. Pasidomėkite ir savarankiškai išnagrinėkite kitas užduotis, kurias galima atlikti naudojant CNN.

## [Užduotis](lab/README.md)

Šiame laboratoriniame darbe turite klasifikuoti skirtingas kačių ir šunų veisles. Šie vaizdai sudėtingesni ir didesnių matmenų nei MNIST duomenų rinkinio vaizdai, be to, klasių yra daugiau nei 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->