# Konvolučné neurónové siete

Ako sme už videli, neurónové siete si dobre poradia s obrázkami a dokonca aj jednovrstvový perceptrón dokáže s pomerne dobrou presnosťou rozpoznávať ručne písané číslice z množiny MNIST. Množina MNIST je však veľmi špecifická: všetky číslice sú umiestnené v strede obrázka, čo úlohu zjednodušuje.

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/13)

V skutočnom živote chceme rozpoznávať objekty na obrázku bez ohľadu na ich presnú polohu. Počítačové videnie sa líši od všeobecnej klasifikácie, pretože keď sa pokúšame nájsť na obrázku určitý objekt, prehľadávame obraz a hľadáme špecifické **vzory** a ich kombinácie. Napríklad pri hľadaní mačky sa najprv môžeme pozerať po vodorovných čiarach, ktoré môžu tvoriť fúzy, a potom nám určitá kombinácia fúzov môže napovedať, že ide naozaj o obrázok mačky. Dôležitá je vzájomná poloha a prítomnosť určitých vzorov, nie ich presná poloha na obrázku.

Na extrakciu vzorov použijeme pojem **konvolučných filtrov**. Ako viete, obrázok je reprezentovaný 2D maticou alebo 3D tenzorom s farebnou hĺbkou. Použitie filtra znamená, že vezmeme pomerne malú **maticu jadra filtra** a pre každý pixel v pôvodnom obrázku vypočítame vážený priemer so susednými bodmi. Môžeme si to predstaviť ako malé okno, ktoré sa posúva po celom obrázku a spriemerňuje všetky pixely podľa váh v matici jadra filtra.

![Filter na zvislé hrany](../../../../../translated_images/sk/filter-vert.b7148390ca0bc356.webp) | ![Filter na vodorovné hrany](../../../../../translated_images/sk/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Obrázok: Dmitry Soshnikov

Ak napríklad na číslice z MNIST použijeme filtre 3 × 3 na zvislé a vodorovné hrany, môžeme zvýrazniť miesta ((napr. vysoké hodnoty)) kde sa v pôvodnom obrázku nachádzajú zvislé a vodorovné hrany. Tieto dva filtre teda môžeme použiť na „vyhľadávanie“ hrán. Podobne môžeme navrhnúť rôzne filtre na vyhľadávanie ďalších nízkoúrovňových vzorov:

<img src="../../../../../translated_images/sk/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Obrázok [banky filtrov Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Hoci môžeme filtre navrhnúť tak, aby manuálne extrahovali určité vzory, sieť môžeme vytvoriť aj tak, aby sa vzory naučila automaticky. To je jedna z hlavných myšlienok, na ktorých sú založené CNN.

## Hlavné myšlienky CNN

Fungovanie CNN je založené na týchto dôležitých myšlienkach:

* Konvolučné filtre dokážu extrahovať vzory
* Sieť môžeme navrhnúť tak, aby sa filtre trénovali automaticky
* Rovnaký prístup môžeme použiť na vyhľadávanie vzorov vo vysokúrovňových príznakoch, nielen v pôvodnom obrázku. Extrakcia príznakov pomocou CNN tak prebieha v hierarchii príznakov: začína kombináciami pixelov nízkej úrovne a pokračuje až ku kombináciám častí obrázka vyššej úrovne.

![Hierarchická extrakcia príznakov](../../../../../translated_images/sk/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Obrázok z [práce Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), založenej na [ich výskume](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Cvičenia: konvolučné neurónové siete

Pokračujme v skúmaní fungovania konvolučných neurónových sietí a spôsobu, akým môžeme vytvoriť trénovateľné filtre. Prejdeme si pritom príslušné notebooky:

* [Konvolučné neurónové siete – PyTorch](ConvNetsPyTorch.ipynb)
* [Konvolučné neurónové siete – TensorFlow](ConvNetsTF.ipynb)

## Pyramídová architektúra

Väčšina CNN používaných na spracovanie obrázkov má takzvanú pyramídovú architektúru. Prvá konvolučná vrstva aplikovaná na pôvodné obrázky má zvyčajne pomerne malý počet filtrov (8-16), ktoré zodpovedajú rôznym kombináciám pixelov, napríklad vodorovným/a zvislým čiaram ťahov. Na ďalšej úrovni zmenšíme priestorové rozmery siete a zvýšime počet filtrov, čo umožňuje viac kombinácií jednoduchých príznakov. V každej ďalšej vrstve, keď sa približujeme ku konečnému klasifikátoru, sa priestorové rozmery obrázka zmenšujú a počet filtrov rastie.

Pozrime sa napríklad na architektúru siete VGG-16, ktorá v roku 2014 dosiahla pri klasifikácii ImageNet v top 5 presnosť 92,7 %:

![Vrstvy ImageNet](../../../../../translated_images/sk/vgg-16-arch1.d901a5583b3a51ba.webp)

![Pyramída ImageNet](../../../../../translated_images/sk/vgg-16-arch.64ff2137f50dd49f.webp)

> Obrázok z [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Najznámejšie architektúry CNN

[Pokračujte v štúdiu najznámejších architektúr CNN](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->