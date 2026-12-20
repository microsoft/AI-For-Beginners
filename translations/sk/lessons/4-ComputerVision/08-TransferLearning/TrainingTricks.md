# Triky pri trénovaní hlbokých neurónových sietí

S rastúcou hĺbkou neurónových sietí je ich trénovanie čoraz náročnejšie. Jedným z hlavných problémov sú takzvané [miznúce gradienty](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) alebo [explodujúce gradienty](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Tento príspevok](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) poskytuje dobrý úvod do týchto problémov.

Na zefektívnenie trénovania hlbokých sietí možno použiť niekoľko techník.

## Udržiavanie hodnôt v rozumnom rozsahu

Aby boli numerické výpočty stabilnejšie, chceme zabezpečiť, aby všetky hodnoty v našej neurónovej sieti boli v rozumnom rozsahu, zvyčajne [-1..1] alebo [0..1]. Nie je to veľmi prísna požiadavka, ale výpočty s pohyblivou rádovou čiarkou majú takú vlastnosť, že hodnoty rôznych rádov nemožno presne spracovávať spoločne. Napríklad ak sčítame 10<sup>-10</sup> a 10<sup>10</sup>, pravdepodobne dostaneme 10<sup>10</sup>, pretože menšia hodnota sa „prevedie“ na rovnaký rád ako väčšia, a tým sa stratí mantisa.

Väčšina aktivačných funkcií má nelineárne oblasti okolo [-1..1], preto má zmysel škálovať všetky vstupné údaje na rozsah [-1..1] alebo [0..1] .

## Počiatočná inicializácia váh

V ideálnom prípade chceme, aby hodnoty zostali v rovnakom rozsahu aj po prechode vrstvami siete. Preto je dôležité inicializovať váhy tak, aby sa zachovalo rozdelenie hodnôt.

Normálne rozdelenie **N(0,1)** nie je dobrý nápad, pretože ak máme *n* vstupov, štandardná odchýlka výstupu bude *&radic;n*, a hodnoty pravdepodobne vyskočia z intervalu [0..1] .

Často sa používajú tieto inicializácie:

 * Rovnomerné rozdelenie -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** zaručuje, že pri vstupoch s nulovým priemerom a štandardnou odchýlkou 1 zostane rovnaký priemer/a štandardná odchýlka
 * **N(0,&radic;2/(n_in+n_out))** -- takzvaná **Xavierova inicializácia** (`glorot`), ktorá pomáha udržať signály v rozsahu pri doprednom aj spätnom šírení

## Batch Normalization

Aj pri správnej inicializácii váh môžu byť váhy počas trénovania ľubovoľne veľké alebo malé a signály sa tak dostanú mimo správneho rozsahu. Signály môžeme vrátiť do rozsahu pomocou jednej z techník **normalizácie** . Existuje ich niekoľko (— normalizácia váh a normalizácia vrstiev), najčastejšie sa však používa Batch Normalization.

Myšlienkou **normalizácie dávky** je zohľadniť všetky hodnoty v rámci minidávky a vykonať normalizáciu (t. j. odčítať priemer a vydeliť štandardnou odchýlkou) vypočítanou z týchto hodnôt. Implementuje sa ako vrstva siete, ktorá normalizáciu vykoná po aplikovaní váh, ale pred aktivačnou funkciou. Vďaka tomu môžeme dosiahnuť vyššiu konečnú presnosť a rýchlejšie trénovanie.

Tu nájdete [pôvodný článok](https://arxiv.org/pdf/1502.03167.pdf) o normalizácii dávky, [vysvetlenie na Wikipédii](https://en.wikipedia.org/wiki/Batch_normalization)a [dobrý úvodný blogový príspevok](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (a jeho verziu [v ruštine](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** je zaujímavá technika, ktorá počas trénovania náhodne vyradí určité percento neurónov. Implementuje sa tiež ako vrstva s jedným parametrom (percento neurónov, ktoré sa majú vyradiť, zvyčajne 10 – 50 %). Počas trénovania nastavuje náhodné prvky vstupného vektora na nulu a až potom ho odovzdá ďalšej vrstve.

Hoci to môže znieť ako zvláštny nápad, vplyv dropout na trénovanie klasifikátora číslic MNIST si môžete pozrieť v [`Dropout.ipynb`](Dropout.ipynb) zápisníku. Zrýchľuje trénovanie a umožňuje dosiahnuť vyššiu presnosť s menším počtom epoch.

Tento účinok možno vysvetliť viacerými spôsobmi:

 * Možno ho považovať za náhodný otras modelu, ktorý optimalizáciu vyvedie z lokálneho minima
 * Možno ho považovať za *implicitné spriemerovanie modelov*, , pretože počas dropout môžeme povedať, že trénujeme mierne odlišný model

> *Niektorí hovoria, že keď sa opitý človek pokúša niečo naučiť, na druhý deň si to zapamätá lepšie než triezvy človek, pretože mozog s niekoľkými nefunkčnými neurónmi sa lepšie prispôsobí pochopeniu významu. Nikdy sme sami neoverovali, či je to pravda*

## Predchádzanie preučeniu

Jedným z veľmi dôležitých aspektov hlbokého učenia je schopnosť predchádzať [preučeniu](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Hoci môže lákať použiť veľmi výkonný model neurónovej siete, vždy by sme mali vyvážiť počet parametrov modelu s počtom trénovacích vzoriek.

> Uistite sa, že rozumiete pojmu [preučenie](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) , ktorý sme predstavili už skôr!

Existuje niekoľko spôsobov, ako predchádzať preučeniu:

 * Predčasné zastavenie -- priebežne sledovať chybu na validačnej množine a zastaviť trénovanie, keď sa validačná chyba začne zvyšovať.
 * Explicitná regularizácia váh / Regularizácia -- pridanie dodatočnej penalizácie za veľké absolútne hodnoty váh do stratovej funkcie, čím sa modelu zabráni dosahovať veľmi nestabilné výsledky
 * Spriemerovanie modelov -- natrénovanie viacerých modelov a následné spriemerovanie výsledkov. Pomáha to minimalizovať rozptyl.
 * Dropout (Implicitné spriemerovanie modelov)

## Optimalizátory / Tréningové algoritmy

Ďalším dôležitým aspektom trénovania je výber dobrého tréningového algoritmu. Hoci klasický **gradientný zostup** je rozumnou voľbou, niekedy môže byť príliš pomalý alebo viesť k ďalším problémom.

Pri hlbokom učení používame **stochastický gradientný zostup** (SGD), čo je gradientný zostup aplikovaný na náhodne vybrané minidávky z trénovacej množiny. Váhy sa upravujú podľa tohto vzorca:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Hybná sila

Pri použití **SGD s hybnou silou**, zachovávame časť gradientu z predchádzajúcich krokov. Je to podobné situácii, keď sa niekam pohybujeme zotrvačnosťou a dostaneme úder z iného smeru: naša trajektória sa nezmení okamžite, ale zachová si časť pôvodného pohybu. Zavedieme tu ďalší vektor v, ktorý predstavuje *rýchlosť*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Tu parameter &gamma; určuje, do akej miery zohľadňujeme zotrvačnosť: &gamma;=0 zodpovedá klasickému SGD; &gamma;=1 predstavuje rovnicu čistého pohybu.

### Adam, Adagrad atď.

Keďže v každej vrstve násobíme signály určitou maticou W<sub>i</sub>, v závislosti od ||W<sub>i</sub>||, sa gradient môže buď zmenšovať a približovať k 0, alebo neobmedzene rásť. To je podstata problému explodujúcich/a miznúcich gradientov.

Jedným z riešení tohto problému je v rovnici používať iba smer gradientu a ignorovať jeho absolútnu hodnotu, teda

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), kde ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Tento algoritmus sa nazýva **Adagrad**. Ďalšie algoritmy využívajúce rovnakú myšlienku: **RMSProp**, **Adam**

> **Adam** sa považuje za veľmi efektívny algoritmus v mnohých aplikáciách. Ak si nie ste istí, ktorý použiť, zvoľte Adam.

### Orezávanie gradientu

Orezávanie gradientu je rozšírením vyššie uvedenej myšlienky. Keď ||&nabla;&lagran;|| &le; &theta;, pri optimalizácii váh použijeme pôvodný gradient, a keď ||&nabla;&lagran;|| > &theta; , vydelíme gradient jeho normou. Tu &theta; je parameter; vo väčšine prípadov môžeme zvoliť &theta;=1 alebo &theta;=10.

### Postupné znižovanie miery učenia

Úspešnosť trénovania často závisí od parametra miery učenia &eta;. Je logické predpokladať, že vyššie hodnoty &eta; vedú k rýchlejšiemu trénovaniu, čo zvyčajne chceme na jeho začiatku, zatiaľ čo nižšia hodnota &eta; nám umožní doladiť sieť. Preto vo väčšine prípadov chceme počas trénovania znižovať hodnotu &eta; .

Dá sa to dosiahnuť vynásobením hodnoty &eta; nejakým číslom (napr. 0,98) po každej epoche trénovania alebo použitím zložitejšieho **rozvrhu miery učenia**.

## Rôzne architektúry sietí

Výber správnej architektúry siete pre váš problém môže byť zložitý. Zvyčajne by sme zvolili architektúru, ktorá sa osvedčila pri našej konkrétnej úlohe (alebo podobnej úlohe). Tu nájdete [dobrý prehľad](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) architektúr neurónových sietí pre počítačové videnie.

> Dôležité je vybrať architektúru, ktorá bude dostatočne výkonná vzhľadom na počet dostupných trénovacích vzoriek. Výber príliš výkonného modelu môže viesť k [preučeniu](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Ďalšou dobrou možnosťou je použiť architektúru, ktorá sa automaticky prispôsobí potrebnej zložitosti. Do istej miery to platí pre architektúry **ResNet** a **Inception** , ktoré sa prispôsobujú samy. [Viac o architektúrach počítačového videnia](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->