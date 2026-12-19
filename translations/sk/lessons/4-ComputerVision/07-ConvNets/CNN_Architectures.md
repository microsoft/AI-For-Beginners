# Známe architektúry CNN

### VGG-16

VGG-16 je sieť, ktorá v roku 2014 dosiahla presnosť 92,7 % pri klasifikácii ImageNet top-5. Má nasledujúcu štruktúru vrstiev:

![Vrstvy ImageNet](../../../../../translated_images/sk/vgg-16-arch1.d901a5583b3a51ba.webp)

Ako vidíte, VGG používa tradičnú pyramídovú architektúru, ktorá pozostáva zo sekvencie konvolučných a poolingových vrstiev.

![Pyramída ImageNet](../../../../../translated_images/sk/vgg-16-arch.64ff2137f50dd49f.webp)

> Obrázok zo stránky [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet je rodina modelov, ktorú v roku 2015 predstavil Microsoft Research. Hlavnou myšlienkou ResNetu je používať **reziduálne bloky**:

<img src="../../../../../translated_images/sk/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Obrázok z [tohto článku](https://arxiv.org/pdf/1512.03385.pdf)

Dôvodom používania identitných preskokov je, aby naša vrstva predikovala **rozdiel** medzi výsledkom predchádzajúcej vrstvy a výstupom reziduálneho bloku – odtiaľ pochádza názov *reziduálny*. Tieto bloky sa trénujú oveľa jednoduchšie a skladaním mnohých takýchto blokov možno vytvárať veľmi hlboké siete (najbežnejšími variantmi sú ResNet-50, ResNet-101 a ResNet-152, pričom číslo označuje počet vrstiev).

Túto sieť si tiež možno predstaviť ako sieť, ktorá dokáže prispôsobovať svoju zložitosť dátovej množine. Na začiatku trénovania siete majú váhy malé hodnoty a väčšina signálu prechádza cez identitné preskokové vrstvy. S postupujúcim tréningom a rastom váh narastá význam parametrov siete a sieť sa prispôsobuje tak, aby dosiahla potrebnú vyjadrovaciu schopnosť na správnu klasifikáciu tréningových obrázkov.

### Google Inception

Architektúra Google Inception posúva túto myšlienku ešte o krok ďalej a každú vrstvu siete vytvára ako kombináciu niekoľkých rôznych ciest:

<img src="../../../../../translated_images/sk/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Obrázok zo stránky [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Tu treba zdôrazniť úlohu konvolúcií 1x1, pretože na prvý pohľad nedávajú zmysel. Prečo by sme mali prechádzať obrázok filtrom 1x1? Treba si však uvedomiť, že konvolučné filtre pracujú aj s viacerými kanálmi hĺbky (pôvodne s farbami RGB, v nasledujúcich vrstvách s kanálmi pre rôzne filtre), pričom konvolúcia 1x1 slúži na premiešanie týchto vstupných kanálov pomocou rôznych trénovateľných váh. Možno ju tiež vnímať ako zmenšenie rozlíšenia (pooling) pozdĺž dimenzie kanálov.

Tu je [dobrý blogový príspevok](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) na túto tému a [pôvodný článok](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet je rodina modelov so zmenšenou veľkosťou, vhodných pre mobilné zariadenia. Použite ich, ak máte obmedzené zdroje a môžete obetovať trochu presnosti. Ich hlavnou myšlienkou je takzvaná **hĺbkovo oddeliteľná konvolúcia**, ktorá umožňuje reprezentovať konvolučné filtre ako kombináciu priestorových konvolúcií a konvolúcie 1x1 cez kanály hĺbky. Tým sa výrazne znižuje počet parametrov, takže sieť je menšia a ľahšie sa trénuje aj s menším množstvom údajov.

Tu je [dobrý blogový príspevok o MobileNete](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Záver

V tejto lekcii ste sa oboznámili s hlavnou myšlienkou neurónových sietí pre počítačové videnie – konvolučnými sieťami. Architektúry používané v reálnych aplikáciách na klasifikáciu obrázkov, detekciu objektov a dokonca aj generovanie obrázkov sú založené na CNN, len majú viac vrstiev a využívajú niekoľko ďalších trikov pri trénovaní.

## 🚀 Výzva

V sprievodných notebookoch nájdete na konci poznámky o tom, ako dosiahnuť vyššiu presnosť. Vyskúšajte niekoľko experimentov a zistite, či sa vám podarí dosiahnuť vyššiu presnosť.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Opakovanie a samoštúdium

Hoci sa CNN najčastejšie používajú pri úlohách počítačového videnia, vo všeobecnosti sa dobre hodia na extrakciu vzorov pevnej veľkosti. Napríklad pri práci so zvukmi môžeme chcieť pomocou CNN vyhľadávať konkrétne vzory v zvukovom signáli – v takom prípade by filtre boli jednorozmerné (a táto CNN by sa nazývala 1D-CNN). Niekedy sa na extrakciu príznakov vo viacrozmernom priestore, napríklad na rozpoznávanie určitých udalostí vo videu, používajú aj 3D-CNN – CNN dokáže zachytiť určité vzory zmien príznakov v čase. Zopakujte si učivo a naštudujte si, aké ďalšie úlohy možno riešiť pomocou CNN.

## [Zadanie](lab/README.md)

V tomto laboratórnom cvičení máte klasifikovať rôzne plemená mačiek a psov. Tieto obrázky sú zložitejšie a majú vyššie rozlíšenie než obrázky v dátovej množine MNIST a tried je viac ako 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->