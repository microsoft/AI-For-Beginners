# Generatívne siete

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Rekurentné neurónové siete (RNN) a ich varianty s riadenými bunkami, ako sú bunky s dlhodobou krátkodobou pamäťou (LSTM) a hradlové rekurentné jednotky (GRU) poskytujú mechanizmus na jazykové modelovanie, pretože sa dokážu naučiť poradie slov a predpovedať ďalšie slovo v sekvencii. Vďaka tomu môžeme RNN používať na **generatívne úlohy**, ako je bežné generovanie textu, strojový preklad či dokonca tvorba popisov obrázkov.

> ✅ Zamyslite sa nad tým, koľkokrát vám pomohli generatívne úlohy, napríklad dopĺňanie textu počas písania. Preskúmajte svoje obľúbené aplikácie a zistite, či využívajú RNN.

V architektúre RNN, o ktorej sme hovorili v predchádzajúcej lekcii, každá jednotka RNN vytvárala ako výstup nasledujúci skrytý stav. Do každej rekurentnej jednotky však môžeme pridať aj ďalší výstup, ktorý nám umožní vytvoriť **sekvenciu** (rovnako dlhú ako pôvodná sekvencia). Okrem toho môžeme použiť jednotky RNN, ktoré v každom kroku neprijímajú vstup, ale dostanú iba počiatočný stavový vektor a následne vytvoria sekvenciu výstupov.

To umožňuje vytvárať rôzne neurónové architektúry, ktoré sú znázornené na obrázku nižšie:

![Obrázok znázorňuje bežné vzory rekurentných neurónových sietí.](../../../../../translated_images/sk/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Obrázok z blogového príspevku [Neuveriteľná efektívnosť rekurentných neurónových sietí](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) od [Andrej Karpaty](http://karpathy.github.io/)

* **Jeden vstup – jeden výstup** je tradičná neurónová sieť s jedným vstupom a jedným výstupom
* **Jeden vstup – viac výstupov** je generatívna architektúra, ktorá prijíma jednu vstupnú hodnotu a vytvára sekvenciu výstupných hodnôt. Ak napríklad chceme natrénovať sieť na **tvorbu popisov obrázkov** ktorá vytvorí textový opis obrázka, môžeme ako vstup použiť obrázok, spracovať ho pomocou CNN a získať jeho skrytý stav. Rekurentný reťazec potom vytvorí popis slovo po slove
* **Viac vstupov – jeden výstup** zodpovedá architektúram RNN, ktoré sme opísali v predchádzajúcej lekcii, napríklad klasifikácii textu
* **Viac vstupov – viac výstupov**, alebo **sekvencia na sekvenciu** zodpovedá úlohám, ako je **strojový preklad**, pri ktorom prvá RNN zhromažďuje všetky informácie zo vstupnej sekvencie do skrytého stavu a ďalší reťazec RNN tento stav rozvinie do výstupnej sekvencie.

V tejto lekcii sa zameriame na jednoduché generatívne modely, ktoré nám pomôžu generovať text. Na zjednodušenie použijeme tokenizáciu na úrovni znakov.

Túto RNN natrénujeme na postupné generovanie textu. V každom kroku vezmeme sekvenciu znakov s dĺžkou `nchars`a požiadame sieť, aby pre každý vstupný znak vygenerovala nasledujúci výstupný znak:

![Obrázok znázorňuje príklad generovania slova „HELLO“ pomocou RNN.](../../../../../translated_images/sk/rnn-generate.56c54afb52f9781d.webp)

Pri generovaní textu (počas inferencie), začneme nejakým **úvodným textom**, ktorý sa spracuje bunkami RNN a vytvorí ich priebežný stav; z tohto stavu sa potom začne generovanie. Generujeme po jednom znaku a stav spolu s vygenerovaným znakom odovzdáme ďalšej bunke RNN, ktorá vytvorí nasledujúci znak. Takto pokračujeme, kým nevygenerujeme dostatok znakov.

<img src="../../../../../translated_images/sk/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Obrázok od autora

## ✍️ Cvičenia: Generatívne siete

Pokračujte v štúdiu v nasledujúcich notebookoch:

* [Generatívne siete s PyTorch](GenerativePyTorch.ipynb)
* [Generatívne siete s TensorFlow](GenerativeTF.ipynb)

## Mäkké generovanie textu a teplota

Výstupom každej bunky RNN je rozdelenie pravdepodobnosti znakov. Ak ako nasledujúci znak vo vygenerovanom texte vždy vyberieme znak s najvyššou pravdepodobnosťou, text sa často môže stále dookola opakovať v rovnakých sekvenciách znakov, ako v tomto príklade:

```
today of the second the company and a second the company ...
```

Ak sa však pozrieme na rozdelenie pravdepodobnosti pre nasledujúci znak, môže sa ukázať, že rozdiel medzi niekoľkými najpravdepodobnejšími znakmi nie je veľký, napríklad jeden znak môže mať pravdepodobnosť 0,2 a iný 0,19. Napríklad pri výbere nasledujúceho znaku v sekvencii '*play*', môže byť nasledujúcim znakom rovnako dobre medzera alebo **e** (ako v slove *player*).

Z toho vyplýva, že vyberať znak s vyššou pravdepodobnosťou nie je vždy „spravodlivé“, pretože výber znaku s druhou najvyššou pravdepodobnosťou môže stále viesť k zmysluplnému textu. Lepšie je **vzorkovať** znaky z rozdelenia pravdepodobnosti určeného výstupom siete. Môžeme použiť aj parameter **teplota**, ktorý rozdelenie pravdepodobnosti vyrovná, ak chceme pridať viac náhodnosti, alebo ho viac zošikmí, ak chceme uprednostniť znaky s najvyššou pravdepodobnosťou.

Preskúmajte, ako je toto mäkké generovanie textu implementované v notebookoch uvedených vyššie.

## Záver

Hoci môže byť generovanie textu užitočné samo osebe, jeho hlavný prínos spočíva v možnosti generovať text pomocou RNN na základe počiatočného príznakového vektora. Generovanie textu sa napríklad používa pri strojovom preklade (typu sekvencia na sekvenciu; v tomto prípade sa stavový vektor z *kodéra* používa na generovanie alebo *dekódovanie* preloženej správy), prípadne pri generovaní textového opisu obrázka (v tomto prípade pochádza príznakový vektor z extraktora CNN).

## 🚀 Výzva

Absolvujte niekoľko lekcií na Microsoft Learn o tejto téme

* Generovanie textu pomocou [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Opakovanie a samoštúdium

Tu je niekoľko článkov, ktoré rozšíria vaše vedomosti

* Rôzne prístupy ku generovaniu textu pomocou Markovových reťazcov, LSTM a GPT-2: [blogový príspevok](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Ukážka generovania textu v [dokumentácii Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Zadanie](lab/README.md)

Videli sme, ako generovať text znak po znaku. V laboratórnej úlohe preskúmate generovanie textu na úrovni slov.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->