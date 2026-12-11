# Triky pri trénovaní hlbokých neurónových sietí

Keď sa neurónové siete prehlbujú, ich trénovanie je čoraz náročnejšie. Jedným z hlavných problémov sú takzvané [miznúce gradienty](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) alebo [explodujúce gradienty](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Tento príspevok](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) dobre uvádza do týchto problémov.

Na zefektívnenie trénovania hlbokých sietí možno použiť niekoľko techník.

## Udržiavanie hodnôt v rozumnom rozsahu

Aby boli numerické výpočty stabilnejšie, chceme zabezpečiť, aby všetky hodnoty v našej neurónovej sieti boli v rozumnom rozsahu, zvyčajne [-1..1] alebo [0..1]. Nie je to veľmi prísna požiadavka, no pri výpočtoch s pohyblivou rádovou čiarkou sa hodnoty rôznych rádov nedajú presne spracovávať spoločne. Napríklad ak sčítame 10<sup>-10</sup> a 10<sup>10</sup>, pravdepodobne dostaneme 10<sup>10</sup>, pretože menšia hodnota sa „prevedie“ na rád väčšej hodnoty, čím sa stratí mantisa.

Väčšina aktivačných funkcií má nelineárne oblasti okolo hodnoty [-1..1], preto má zmysel škálovať všetky vstupné údaje na rozsah [-1..1] alebo [0..1] .

## Počiatočná inicializácia váh

V ideálnom prípade chceme, aby hodnoty zostali v rovnakom rozsahu aj po prechode vrstvami siete. Preto je dôležité inicializovať váhy tak, aby sa zachovalo rozdelenie hodnôt.

Normálne rozdelenie **N(0,1)** nie je dobrý nápad, pretože ak máme *n* vstupov, smerodajná odchýlka výstupu bude *&radic;n*, a hodnoty pravdepodobne prekročia rozsah [0..1] .

Často sa používajú tieto inicializácie:

 * Rovnomerné rozdelenie -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** zaručuje, že pri vstupoch so strednou hodnotou 0 a smerodajnou odchýlkou 1 zostane rovnaká stredná hodnota/aj smerodajná odchýlka
 * **N(0,&radic;2/(n_in+n_out))** -- takzvaná **Xavierova inicializácia** (`glorot`), ktorá pomáha udržať signály v rozsahu pri doprednom aj spätnom šírení

## Dávková normalizácia

Aj pri správnej inicializácii váh môžu ich hodnoty počas trénovania ľubovoľne narásť alebo klesnúť a dostať signály mimo správneho rozsahu. Signály môžeme dostať späť do rozsahu pomocou jednej z techník **normalizácie** . Existuje ich niekoľko (normalizácia váh a normalizácia vrstiev), no najčastejšie sa používa dávková normalizácia.

Myšlienkou **dávkovej normalizácie** je zohľadniť všetky hodnoty v rámci minibatchu a vykonať normalizáciu (teda odčítať strednú hodnotu a vydeliť smerodajnou odchýlkou) vypočítanou na základe týchto hodnôt. Implementuje sa ako vrstva siete, ktorá normalizuje hodnoty po aplikovaní váh, ale ešte pred aktivačnou funkciou. Výsledkom môže byť vyššia konečná presnosť a rýchlejšie trénovanie.

Tu nájdete [pôvodný článok](https://arxiv.org/pdf/1502.03167.pdf) o dávkovej normalizácii, [vysvetlenie na Wikipédii](https://en.wikipedia.org/wiki/Batch_normalization)a [dobrý úvodný blogový príspevok](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (a jeho verziu [v ruštine](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** je zaujímavá technika, ktorá počas trénovania náhodne odstráni určité percento neurónov. Implementuje sa tiež ako vrstva s jedným parametrom (percento neurónov, ktoré sa majú odstrániť, zvyčajne 10 % – 50 %), a počas trénovania nastaví náhodné prvky vstupného vektora na nulu ešte pred jeho odovzdaním do ďalšej vrstvy.

Hoci to môže znieť zvláštne, účinok dropout na trénovanie klasifikátora číslic MNIST si môžete pozrieť v [`Dropout.ipynb`](Dropout.ipynb) zápisníku. Urýchľuje trénovanie a umožňuje dosiahnuť vyššiu presnosť pri menšom počte epoch.

Tento účinok možno vysvetliť viacerými spôsobmi:

 * Možno ho považovať za náhodný impulz pre model, ktorý pomáha optimalizácii dostať sa z lokálneho minima
 * Možno ho považovať za *implicitné spriemerovanie modelov*, pretože počas dropout trénujeme mierne odlišný model

> *Niektorí ľudia hovoria, že keď sa opitý človek pokúša niečo naučiť, na druhý deň si to zapamätá lepšie než triezvy človek, pretože mozog s niekoľkými nefunkčnými neurónmi sa lepšie prispôsobuje pochopeniu významu. Sami sme nikdy neoverovali, či je to pravda*

## Predchádzanie preučeniu

Jedným z veľmi dôležitých aspektov hlbokého učenia je schopnosť predchádzať [preučeniu](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Hoci môže byť lákavé použiť veľmi výkonný model neurónovej siete, vždy by sme mali vyvážiť počet parametrov modelu s počtom tréningových vzoriek.

> Uistite sa, že rozumiete pojmu [preučenie](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) , ktorý sme predstavili skôr!

Existuje niekoľko spôsobov, ako predchádzať preučeniu:

 * Včasné zastavenie -- priebežne sledujte chybu na validačnej množine a zastavte trénovanie, keď sa validačná chyba začne zvyšovať.
 * Explicitná penalizácia váh / Regularizácia -- pridanie dodatočného člena penalizácie k stratovej funkcii za vysoké absolútne hodnoty váh, čím sa modelu zabráni dosahovať veľmi nestabilné výsledky
 * Spriemerovanie modelov -- natrénovanie niekoľkých modelov a následné spriemerovanie výsledkov. Pomáha to minimalizovať rozptyl.
 * Dropout (Implicitné spriemerovanie modelov)

## Optimalizátory / Trénovacie algoritmy

Ďalším dôležitým aspektom trénovania je výber vhodného trénovacieho algoritmu. Klasický **gradientný zostup** je rozumnou voľbou, no niekedy môže byť príliš pomalý alebo viesť k iným problémom.

Pri hlbokom učení používame **stochastický gradientný zostup** (SGD), teda gradientný zostup aplikovaný na minibatch-e náhodne vybrané z tréningovej množiny. Váhy sa upravujú podľa tohto vzorca:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Hybná sila

Pri použití **SGD s hybnou silou**, zachovávame časť gradientu z predchádzajúcich krokov. Je to podobné pohybu zotrvačnosťou: ak sa niekam pohybujeme a dostaneme úder z iného smeru, naša trajektória sa nezmení okamžite, ale zachová si časť pôvodného pohybu. Zavádzame tu ďalší vektor v, ktorý predstavuje *rýchlosť*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Tu parameter &gamma; určuje, do akej miery zohľadňujeme zotrvačnosť: &gamma;=0 zodpovedá klasickému SGD; &gamma;=1 predstavuje čistú pohybovú rovnicu.

### Adam, Adagrad atď.

Keďže v každej vrstve násobíme signály nejakou maticou W<sub>i</sub>, v závislosti od ||W<sub>i</sub>||, gradient môže buď slabnúť a blížiť sa k 0, alebo neobmedzene rásť. V tom spočíva podstata problému explodujúcich/a miznúcich gradientov.

Jedným z riešení tohto problému je použiť v rovnici iba smer gradientu a ignorovať jeho absolútnu hodnotu, teda

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), pričom ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Tento algoritmus sa nazýva **Adagrad**. Medzi ďalšie algoritmy využívajúce rovnakú myšlienku patria: **RMSProp**, **Adam**

> **Adam** sa považuje za veľmi efektívny algoritmus pre mnohé aplikácie, takže ak si nie ste istí, ktorý použiť, zvoľte Adam.

### Orezávanie gradientu

Orezávanie gradientu rozširuje vyššie uvedenú myšlienku. Keď ||&nabla;&lagran;|| &le; &theta;, pri optimalizácii váh použijeme pôvodný gradient, a keď ||&nabla;&lagran;|| > &theta; – vydelíme gradient jeho normou. Tu &theta; je parameter; vo väčšine prípadov môžeme zvoliť hodnotu &theta;=1 alebo &theta;=10.

### Postupné znižovanie rýchlosti učenia

Úspešnosť trénovania často závisí od parametra rýchlosti učenia &eta;. Je logické predpokladať, že vyššie hodnoty &eta; vedú k rýchlejšiemu trénovaniu, čo zvyčajne chceme na jeho začiatku, zatiaľ čo nižšie hodnoty &eta; nám umožnia doladiť sieť. Preto vo väčšine prípadov chceme počas trénovania znižovať hodnotu &eta; .

Dá sa to dosiahnuť vynásobením hodnoty &eta; nejakým číslom (napríklad 0,98) po každej epoche trénovania alebo použitím zložitejšieho **plánu zmeny rýchlosti učenia**.

## Rôzne architektúry neurónových sietí

Výber vhodnej architektúry siete pre váš problém môže byť zložitý. Zvyčajne by sme zvolili architektúru, ktorá sa osvedčila pri našej konkrétnej úlohe (alebo podobnej úlohe). Tu nájdete [dobrý prehľad](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) architektúr neurónových sietí na počítačové videnie.

> Je dôležité vybrať architektúru, ktorá bude dostatočne výkonná vzhľadom na počet tréningových vzoriek. Výber príliš výkonného modelu môže viesť k [preučeniu](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Ďalšou dobrou možnosťou je použiť architektúru, ktorá sa automaticky prispôsobí požadovanej zložitosti. Do istej miery to platí pre architektúry **ResNet** a **Inception** , ktoré sa prispôsobujú samy. [Viac o architektúrach pre počítačové videnie](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->