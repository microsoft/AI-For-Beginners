# Predtrénované siete a prenosové učenie

Tréning CNN môže zabrať veľa času a vyžaduje si veľké množstvo dát. Veľa času sa však venuje učeniu najvhodnejších nízkoúrovňových filtrov, ktoré môže sieť použiť na extrakciu vzorov z obrázkov. Prirodzene sa vynára otázka: môžeme použiť neurónovú sieť natrénovanú na jednej množine údajov a prispôsobiť ju na klasifikáciu iných obrázkov bez toho, aby sme museli absolvovať celý proces tréningu?

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Tento prístup sa nazýva **prenosové učenie**, pretože prenášame určité poznatky z jedného modelu neurónovej siete do druhého. Pri prenosovom učení zvyčajne začíname predtrénovaným modelom, ktorý bol natrénovaný na rozsiahlej množine obrázkov, napríklad na **ImageNet**. Takéto modely už dokážu dobre extrahovať rôzne vlastnosti zo všeobecných obrázkov a v mnohých prípadoch možno dosiahnuť dobré výsledky jednoduchým vytvorením klasifikátora nad extrahovanými vlastnosťami.

> ✅ Pojem prenosové učenie sa používa aj v iných akademických oblastiach, napríklad vo vzdelávaní. Označuje proces prenášania poznatkov z jednej oblasti do druhej.

## Predtrénované modely ako extraktory príznakov

Konvolučné siete, o ktorých sme hovorili v predchádzajúcej časti, obsahovali viacero vrstiev, z ktorých každá má extrahovať z obrázka určité príznaky, počnúc nízkoúrovňovými kombináciami pixelov, (ako je vodorovná/zvislá čiara alebo ťah), až po kombinácie príznakov vyššej úrovne, ktoré zodpovedajú napríklad oku alebo plameňu. Ak natrénujeme CNN na dostatočne rozsiahlej množine všeobecných a rôznorodých obrázkov, sieť by sa mala naučiť extrahovať tieto spoločné príznaky.

Keras aj PyTorch obsahujú funkcie na jednoduché načítanie predtrénovaných váh neurónových sietí pre niektoré bežné architektúry, z ktorých väčšina bola natrénovaná na obrázkoch z ImageNet. Najčastejšie používané modely sú opísané na stránke [Architektúry CNN](../07-ConvNets/CNN_Architectures.md) z predchádzajúcej lekcie. Konkrétne môžete zvážiť použitie niektorého z nasledujúcich modelov:

* **VGG-16/VGG-19** sú pomerne jednoduché modely, ktoré napriek tomu dosahujú dobrú presnosť, a preto predstavujú vhodnú prvú voľbu na zistenie, ako funguje prenosové učenie. Sú však veľké (váhy VGG-16 majú približne 500 MB), takže v reálnych projektoch často dosiahnete lepšiu presnosť vzhľadom na veľkosť s novšími modelmi, ako je ResNet.
* **ResNet** je rodina modelov, ktorú v roku 2015 navrhla spoločnosť Microsoft Research. Majú viac vrstiev než VGG, no zvyčajne sú presnejšie a vyžadujú menej parametrov.
* **MobileNet** je rodina modelov so zmenšenou veľkosťou, vhodných pre mobilné zariadenia. Použite ich, ak máte obmedzené zdroje a môžete obetovať trochu presnosti.

Tu sú ukážkové príznaky, ktoré sieť VGG-16 extrahovala z obrázka mačky:

![Príznaky extrahované sieťou VGG-16](../../../../../translated_images/sk/features.6291f9c7ba3a0b95.webp)

## Množina údajov mačiek a psov

V tomto príklade použijeme množinu údajov [Mačky a psy](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), ktorá sa veľmi podobá skutočnému scenáru klasifikácie obrázkov.

## ✍️ Cvičenie: Prenosové učenie

Pozrime sa na prenosové učenie v praxi v príslušných notebookoch:

* [Prenosové učenie – PyTorch](TransferLearningPyTorch.ipynb)
* [Prenosové učenie – TensorFlow](TransferLearningTF.ipynb)

## Vizualizácia nepriateľskej mačky

Predtrénovaná neurónová sieť obsahuje vo svojom vnútri rôzne vzory, vo svojom *mozgu*, vrátane predstáv o **ideálnej mačke** (ako aj ideálnom psovi, ideálnej zebre atď.). Bolo by zaujímavé nejako **vizualizovať tento obrázok**. Nie je to však jednoduché, pretože vzory sú rozmiestnené vo váhach celej siete a zároveň usporiadané v hierarchickej štruktúre.

Jedným z možných prístupov je začať s náhodným obrázkom a potom použiť techniku **optimalizácie gradientným zostupom** na jeho úpravu tak, aby si sieť začala myslieť, že ide o mačku. 

![Cyklus optimalizácie obrázka](../../../../../translated_images/sk/ideal-cat-loop.999fbb8ff306e044.webp)

Ak to však urobíme, dostaneme niečo veľmi podobné náhodnému šumu. Je to preto, že *existuje mnoho spôsobov, ako prinútiť sieť, aby si myslela, že vstupný obrázok zobrazuje mačku*, vrátane takých, ktoré z vizuálneho hľadiska nedávajú zmysel. Hoci tieto obrázky obsahujú veľa vzorov typických pre mačku, nič nezaručuje, že budú vizuálne charakteristické.

Výsledok môžeme zlepšiť pridaním ďalšieho člena do stratovej funkcie, ktorý sa nazýva **strata variácie**. Je to metrika, ktorá vyjadruje, nakoľko sa podobajú susedné pixely obrázka. Minimalizácia straty variácie obrázok vyhladí a odstráni šum, čím odhalí vizuálne príťažlivejšie vzory. Tu je príklad takýchto „ideálnych“ obrázkov, ktoré sú s vysokou pravdepodobnosťou klasifikované ako mačka a zebra:

![Ideálna mačka](../../../../../translated_images/sk/ideal-cat.203dd4597643d6b0.webp) | ![Ideálna zebra](../../../../../translated_images/sk/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Ideálna mačka* | *Ideálna zebra*

Podobný prístup možno použiť na takzvané **adverzárne útoky** na neurónovú sieť. Predstavme si, že chceme oklamať neurónovú sieť a dosiahnuť, aby pes vyzeral ako mačka. Ak vezmeme obrázok psa, ktorý sieť rozpozná ako psa, môžeme ho potom trochu upraviť pomocou optimalizácie gradientným zostupom, až kým ho sieť nezačne klasifikovať ako mačku:

![Obrázok psa](../../../../../translated_images/sk/original-dog.8f68a67d2fe0911f.webp) | ![Obrázok psa klasifikovaný ako mačka](../../../../../translated_images/sk/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Pôvodný obrázok psa* | *Obrázok psa klasifikovaný ako mačka*

Kód na zopakovanie vyššie uvedených výsledkov nájdete v nasledujúcom notebooku:

* [Ideálna a adverzárna mačka – TensorFlow](AdversarialCat_TF.ipynb)
## Záver

Vďaka prenosovému učeniu môžete rýchlo vytvoriť klasifikátor pre vlastnú úlohu klasifikácie objektov a dosiahnuť vysokú presnosť. Vidíte, že zložitejšie úlohy, ktoré teraz riešime, vyžadujú vyšší výpočtový výkon a nedajú sa jednoducho vyriešiť na CPU. V nasledujúcej jednotke sa pokúsime použiť odľahčenejšiu implementáciu na natrénovanie rovnakého modelu s menšími výpočtovými nárokmi, čo povedie len k mierne nižšej presnosti.

## 🚀 Výzva

V sprievodných notebookoch sú na konci poznámky o tom, že prenos znalostí funguje najlepšie pri použití do istej miery podobných tréningových dát (napríklad nového druhu zvieraťa). Vyskúšajte experimentovať s úplne novými typmi obrázkov a zistite, ako dobre alebo zle fungujú vaše modely prenosového učenia.

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Opakovanie a samoštúdium

Prečítajte si súbor [TrainingTricks.md](TrainingTricks.md) a prehĺbte si znalosti o ďalších spôsoboch tréningu modelov.

## [Zadanie](lab/README.md)

V tomto laboratórnom cvičení použijeme skutočné [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) množinu údajov domácich zvierat s 37 plemenami mačiek a psov a vytvoríme klasifikátor pomocou prenosového učenia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->