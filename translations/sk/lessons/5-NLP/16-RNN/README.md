# Rekurentné neurónové siete

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/31)

V predchádzajúcich častiach sme používali bohaté sémantické reprezentácie textu a jednoduchý lineárny klasifikátor nad vloženiami. Táto architektúra zachytáva súhrnný význam slov vo vete, ale nezohľadňuje **poradie** slov, pretože operácia agregácie nad vloženiami odstránila túto informáciu z pôvodného textu. Keďže tieto modely nedokážu modelovať poradie slov, nevedia riešiť zložitejšie alebo nejednoznačné úlohy, ako je generovanie textu alebo odpovedanie na otázky.

Na zachytenie významu textovej sekvencie potrebujeme použiť inú architektúru neurónovej siete, ktorá sa nazýva **rekurentná neurónová sieť**, alebo RNN. V RNN posielame vetu cez sieť po jednom symbole a sieť vytvára určitý **stav**, ktorý potom spolu s nasledujúcim symbolom znova posielame do siete.

![RNN](../../../../../translated_images/sk/rnn.27f5c29c53d727b5.webp)

> Obrázok od autora

Pre danú vstupnú sekvenciu tokenov X<sub>0</sub>,...,X<sub>n</sub>, RNN vytvorí sekvenciu blokov neurónovej siete a trénuje túto sekvenciu ako celok pomocou spätného šírenia. Každý blok siete prijíma dvojicu (X<sub>i</sub>,S<sub>i</sub>) ako vstup a vytvára S<sub>i+1</sub> ako výsledok. Konečný stav S<sub>n</sub> alebo (výstup Y<sub>n</sub>) sa odošle do lineárneho klasifikátora, ktorý vytvorí výsledok. Všetky bloky siete zdieľajú rovnaké váhy a trénujú sa ako celok pomocou jedného priechodu spätného šírenia.

Keďže vektory stavu S<sub>0</sub>,...,S<sub>n</sub> prechádzajú sieťou, dokáže sa naučiť sekvenčné závislosti medzi slovami. Napríklad keď sa v sekvencii niekde objaví slovo *nie* sieť sa môže naučiť negovať určité prvky vektora stavu, čo vedie k negácii.

> ✅ Keďže váhy všetkých blokov RNN na obrázku vyššie sú zdieľané, rovnaký obrázok možno znázorniť ako jeden blok (vpravo) s rekurentnou spätnou väzbou, ktorá posiela výstupný stav siete späť na vstup.

## Anatómia bunky RNN

Pozrime sa, ako je usporiadaná jednoduchá bunka RNN. Prijíma predchádzajúci stav S<sub>i-1</sub> a aktuálny symbol X<sub>i</sub> ako vstupy a musí vytvoriť výstupný stav S<sub>i</sub> (a niekedy nás zaujíma aj iný výstup Y<sub>i</sub>, ako v prípade generatívnych sietí).

Jednoduchá bunka RNN obsahuje dve matice váh: jedna transformuje vstupný symbol (nazvime ju W), a druhá transformuje vstupný stav (H). V tomto prípade sa výstup siete vypočíta takto &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), kde &sigma; je aktivačná funkcia a b je dodatočný posun.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/sk/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Obrázok od autora

V mnohých prípadoch sa vstupné tokeny pred vstupom do RNN prevedú cez vrstvu vložení, aby sa znížila dimenzionalita. Ak je v takom prípade dimenzia vstupných vektorov *emb_size*, a vektor stavu má dimenziu *hid_size* - veľkosť matice W je *emb_size*&times;*hid_size*, a veľkosť matice H je *hid_size*&times;*hid_size*.

## Pamäť s dlhým krátkodobým stavom (LSTM)

Jedným z hlavných problémov klasických RNN je takzvaný problém **miznúcich gradientov** . Keďže sa RNN trénujú ako celok v jednom priechode spätného šírenia, je ťažké preniesť chybu do prvých vrstiev siete, a preto sa sieť nedokáže naučiť vzťahy medzi vzdialenými tokenmi. Jedným zo spôsobov, ako sa tomuto problému vyhnúť, je zaviesť **explicitnú správu stavu** pomocou takzvaných **brán**. Existujú dve známe architektúry tohto druhu: **Pamäť s dlhým krátkodobým stavom** (LSTM) a **Jednotka s bránovým relé** (GRU).

![Obrázok znázorňujúci príklad bunky s dlhým krátkodobým stavom](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Zdroj obrázka zatiaľ neurčený

Sieť LSTM je usporiadaná podobne ako RNN, ale z vrstvy do vrstvy sa prenášajú dva stavy: aktuálny stav C a skrytý vektor H. V každej jednotke sa skrytý vektor H<sub>i</sub> zreťazí so vstupom X<sub>i</sub>a spoločne určujú, čo sa stane so stavom C, prostredníctvom **brán**. Každá brána je neurónová sieť so sigmoidnou aktivačnou funkciou (s výstupom v rozsahu [0,1]), ktorý možno po vynásobení vektorom stavu chápať ako bitovú masku. Existujú tieto brány (zľava doprava na obrázku vyššie):

* Brána **zabúdania** prijíma skrytý vektor a určuje, ktoré zložky vektora C treba zabudnúť a ktoré zachovať.
* Vstupná **brána** preberá informácie zo vstupných a skrytých vektorov a vkladá ich do stavu.
* Výstupná **brána** transformuje stav pomocou lineárnej vrstvy s aktiváciou *tanh* a potom pomocou skrytého vektora H vyberie niektoré jeho zložky<sub>i</sub> a vytvorí nový stav C<sub>i+1</sub>.

Zložky stavu C možno chápať ako príznaky, ktoré možno zapínať a vypínať. Keď napríklad narazíme na meno *Alice* v sekvencii, môžeme predpokladať, že označuje ženskú postavu, a zapnúť príznak v stave, ktorý signalizuje, že sa vo vete nachádza podstatné meno ženského rodu. Keď neskôr narazíme na spojenie *a Tom*, zapneme príznak, že máme podstatné meno v množnom čísle. Manipuláciou so stavom tak údajne môžeme sledovať gramatické vlastnosti častí vety.

> ✅ Výborným zdrojom na pochopenie fungovania LSTM je tento skvelý článok [Pochopenie sietí LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) od Christophera Olaha.

## Obojsmerné a viacvrstvové RNN

Hovorili sme o rekurentných sieťach, ktoré fungujú jedným smerom, od začiatku sekvencie po jej koniec. Je to prirodzené, pretože to pripomína spôsob, akým čítame a počúvame reč. Keďže však v mnohých praktických prípadoch máme náhodný prístup k vstupnej sekvencii, môže dávať zmysel vykonávať rekurentné výpočty v oboch smeroch. Takéto siete sa nazývajú **obojsmerné** RNN. Pri práci s obojsmernou sieťou potrebujeme dva vektory skrytého stavu, jeden pre každý smer.

Rekurentná sieť, či už jednosmerná alebo obojsmerná, zachytáva určité vzory v sekvencii a môže ich ukladať do vektora stavu alebo posielať na výstup. Podobne ako pri konvolučných sieťach môžeme nad prvú rekurentnú vrstvu pridať ďalšiu, ktorá zachytí vzory vyššej úrovne a vytvorí ich na základe vzorov nižšej úrovne extrahovaných prvou vrstvou. Dostávame sa tak k pojmu **viacvrstvová RNN** ktorá sa skladá z dvoch alebo viacerých rekurentných sietí, pričom výstup predchádzajúcej vrstvy sa odovzdáva ako vstup nasledujúcej vrstve.

![Obrázok znázorňujúci viacvrstvovú RNN s dlhým krátkodobým stavom](../../../../../translated_images/sk/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Obrázok z [tohto skvelého príspevku](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) od Fernanda Lópeza*

## ✍️ Cvičenia: Vloženia

Pokračujte v štúdiu v nasledujúcich notebookoch:

* [RNN v PyTorch](RNNPyTorch.ipynb)
* [RNN v TensorFlow](RNNTF.ipynb)

## Záver

V tejto časti sme videli, že RNN možno použiť na klasifikáciu sekvencií, no v skutočnosti zvládajú aj mnohé ďalšie úlohy, napríklad generovanie textu, strojový preklad a ďalšie. Týmto úlohám sa budeme venovať v nasledujúcej časti.

## 🚀 Výzva

Prečítajte si niekoľko odborných textov o LSTM a zamyslite sa nad ich využitím:

- [Mriežková pamäť s dlhým krátkodobým stavom](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Ukáž, venuj pozornosť a opíš: generovanie popisov obrázkov pomocou neurónovej siete
s vizuálnou pozornosťou](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Opakovanie a samoštúdium

- [Pochopenie sietí LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) od Christophera Olaha.

## [Zadanie: Notebooky](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->