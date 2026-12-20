# Mechanizmy pozornosti a transformery

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Jedným z najdôležitejších problémov v oblasti NLP je **strojový preklad**, nevyhnutná úloha, na ktorej sú založené nástroje ako Google Translate. V tejto časti sa zameriame na strojový preklad alebo všeobecnejšie na ľubovoľnú úlohu *prevodu sekvencie na sekvenciu* úlohu (ktorá sa tiež nazýva **transdukcia viet**).

Pri RNN sa prevod sekvencie na sekvenciu implementuje pomocou dvoch rekurentných sietí. Jedna z nich, **kodér**, komprimuje vstupnú sekvenciu do skrytého stavu, zatiaľ čo druhá sieť, **dekodér**, rozvinie tento skrytý stav do preloženého výsledku. Tento prístup má niekoľko problémov:

* Konečný stav siete kodéra si ťažko zapamätá začiatok vety, čo vedie k nízkej kvalite modelu pri dlhých vetách
* Všetky slová v sekvencii majú na výsledok rovnaký vplyv. V skutočnosti však niektoré slová vo vstupnej sekvencii často ovplyvňujú sekvenčné výstupy viac než iné.

**Mechanizmy pozornosti** umožňujú priradiť váhu kontextovému vplyvu každého vstupného vektora na každú predikciu výstupu RNN. Implementujú sa vytvorením priamych spojení medzi priebežnými stavmi vstupnej RNN a výstupnej RNN. Pri generovaní výstupného symbolu y<sub>t</sub>zohľadníme všetky vstupné skryté stavy h<sub>i</sub>s rôznymi váhovými koeficientmi &alpha;<sub>t,i</sub>.

![Obrázok znázorňujúci model kodéra/a dekodéra s vrstvou aditívnej pozornosti](../../../../../translated_images/sk/encoder-decoder-attention.7a726296894fb567.webp)

> Model kodéra a dekodéra s mechanizmom aditívnej pozornosti z práce [Bahdanau a kol., 2015](https://arxiv.org/pdf/1409.0473.pdf), citovaný z [tohto blogového príspevku](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Matica pozornosti {&alpha;<sub>i,j</sub>} vyjadruje mieru, do akej sa určité vstupné slová podieľajú na tvorbe daného slova vo výstupnej sekvencii. Nižšie je príklad takejto matice:

![Obrázok znázorňujúci vzor zarovnania nájdený modelom RNNsearch-50, prevzatý z Bahdanau – arviz.org](../../../../../translated_images/sk/bahdanau-fig3.09ba2d37f202a6af.webp)

> Obrázok z práce [Bahdanau a kol., 2015](https://arxiv.org/pdf/1409.0473.pdf) (obr. 3)

Mechanizmy pozornosti stoja za veľkou časťou súčasných, prípadne takmer súčasných najmodernejších výsledkov v NLP. Pridanie pozornosti však výrazne zvyšuje počet parametrov modelu, čo viedlo k problémom so škálovaním RNN. Jedným z hlavných obmedzení škálovania RNN je, že rekurentná povaha týchto modelov sťažuje dávkové spracovanie a paralelizáciu trénovania. V RNN sa každý prvok sekvencie musí spracovať v poradí, takže jeho spracovanie nemožno jednoducho paralelizovať.

![Kodér číta čínske znaky, zatiaľ čo dekodér vytvára anglickú frázu „Knowledge is power“ (Vedomosti sú sila).](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Obrázok z [blogu Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Spojenie mechanizmov pozornosti s týmto obmedzením viedlo k vzniku modelov Transformer, ktoré dnes poznáme a používame, od modelu BERT (2018) až po rodinu veľkých jazykových modelov GPT.

## Modely Transformer

Jednou z hlavných myšlienok transformerov je vyhnúť sa sekvenčnej povahe RNN a vytvoriť model, ktorý možno paralelizovať počas trénovania. Dosahuje sa to uplatnením dvoch myšlienok:

* pozičného kódovania
* použitia mechanizmu vlastnej pozornosti na zachytávanie vzorov namiesto RNN (alebo CNN) (preto sa článok, v ktorom boli predstavené transformery, nazýva *[Attention Is All You Need](https://arxiv.org/abs/1706.03762)*

### Pozičné kódovanie/a vkladanie

Pozičné kódovanie funguje takto. 
1. Pri použití RNN sa relatívna pozícia tokenov vyjadruje počtom krokov, takže ju netreba reprezentovať osobitne. 
2. Keď však prejdeme na mechanizmus pozornosti, musíme poznať relatívne pozície tokenov v sekvencii. 
3. Pozičné kódovanie získame tak, že k sekvencii tokenov pridáme sekvenciu pozícií tokenov v sekvencii (t. j. sekvenciu čísel 0, 1, 2, ...; na obrázku sa počíta od 1, čo funguje rovnako).
4. Potom spojíme pozíciu tokenu s vektorom jeho vkladania. Ak chceme pozíciu (celé číslo) previesť na vektor, môžeme použiť rôzne prístupy:

* Natrénovateľné vkladanie, podobné vkladaniu tokenov. Práve tento prístup použijeme. Vrstvy vkladania aplikujeme na tokeny aj ich pozície, čím získame vektory vkladania s rovnakými rozmermi, ktoré potom sčítame.
* Pevná funkcia pozičného kódovania, ako bola navrhnutá v pôvodnom článku.

<img src="../../../../../translated_images/sk/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Obrázok vytvoril autor

Výsledkom pozičného vkladania je reprezentácia pôvodného tokenu aj jeho pozície v sekvencii.

### Viacnásobná vlastná pozornosť

Ďalej musíme zachytiť vzory v sekvencii. Na tento účel transformery používajú mechanizmus **vlastnej pozornosti** , čo je v podstate pozornosť aplikovaná na tú istú sekvenciu ako vstup aj výstup. Použitie vlastnej pozornosti nám umožňuje zohľadniť **kontext** vo vete a zistiť, ktoré slová spolu súvisia. Môžeme napríklad zistiť, na ktoré slová odkazujú zámená, ako napríklad *ono*, a zároveň zohľadniť kontext:

![Vo vete „Zviera neprešlo cez ulicu, pretože bolo príliš unavené“ je pozornosť slova „bolo“ najsilnejšia pri slove „zviera“. Ak slovo „unavené“ zmeníme na „široká“, pozornosť je najsilnejšia pri slove „ulica“.](../../../../../translated_images/sk/CoreferenceResolution.861924d6d384a7d6.webp)

> Obrázok z [blogu Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

V transformeroch používame **viacnásobnú pozornosť** aby sme sieti umožnili zachytávať viacero rôznych typov závislostí, napríklad dlhodobé a krátkodobé vzťahy medzi slovami, koreferencie a podobne.

[Notebook TensorFlow](TransformersTF.ipynb) obsahuje ďalšie podrobnosti o implementácii vrstiev transformera.

### Pozornosť kodéra a dekodéra

V transformeroch sa pozornosť používa na dvoch miestach:

* Na zachytávanie vzorov vo vstupnom texte pomocou vlastnej pozornosti
* Na preklad sekvencie – ide o vrstvu pozornosti medzi kodérom a dekodérom.

Pozornosť kodéra a dekodéra je veľmi podobná mechanizmu pozornosti používanému v RNN, ktorý sme opísali na začiatku tejto časti. Úlohu pozornosti kodéra a dekodéra vysvetľuje táto animácia.

![Animovaný GIF znázorňujúci spôsob výpočtu skóre v modeloch Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Keďže každá vstupná pozícia sa mapuje nezávisle na každú výstupnú pozíciu, transformery možno paralelizovať lepšie než RNN, čo umožňuje vytvárať oveľa väčšie a expresívnejšie jazykové modely. Každá hlava pozornosti sa môže naučiť rôzne vzťahy medzi slovami, čím sa zlepšujú následné úlohy spracovania prirodzeného jazyka.

## BERT

**BERT** (Obojsmerné reprezentácie kodéra z transformerov) je veľmi veľká viacvrstvová sieť typu Transformer s 12 vrstvami pre model *BERT-base*, a 24 vrstvami pre model *BERT-large*. Model sa najprv predtrénuje na veľkom korpuse textových údajov (Wikipédia + knihy) pomocou nesupervidovaného trénovania, pri ktorom sa (predikujú maskované slová vo vete). Počas predtrénovania model získa rozsiahle jazykové znalosti, ktoré potom možno využiť s inými množinami údajov pomocou dolaďovania. Tento proces sa nazýva **transferové učenie**.

![BERT dostane vetu s maskovaným slovom a predikuje toto slovo na základe výstupu na pozícii maskovaného slova.](../../../../../translated_images/sk/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Obrázok [zdroj](http://jalammar.github.io/illustrated-bert/)

## ✍️ Cvičenia: Transformery

Pokračujte v štúdiu v nasledujúcich notebookoch:

* [Transformery v PyTorch](TransformersPyTorch.ipynb)
* [Transformery v TensorFlow](TransformersTF.ipynb)

## Záver

V tejto lekcii ste sa oboznámili s transformermi a mechanizmami pozornosti, ktoré sú nevyhnutnou súčasťou nástrojovej výbavy pre NLP. Existuje mnoho variantov architektúr Transformer vrátane modelov BERT, DistilBERT, BigBird, GPT a ďalších, ktoré možno dolaďovať. Balík [HuggingFace](https://github.com/huggingface/) poskytuje úložisko na trénovanie mnohých takýchto architektúr pomocou PyTorch. Transformers v5 už nepodporuje TensorFlow, preto [notebook TensorFlow](TransformersTF.ipynb) implementuje blok transformera pomocou Keras a nepoužíva modely Hugging Face.

## 🚀 Výzva

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Opakovanie a samostatné štúdium

* [Blogový príspevok](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), ktorý vysvetľuje klasický článok [Attention Is All You Need](https://arxiv.org/abs/1706.03762) o transformeroch.
* [Séria blogových príspevkov](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) o transformeroch, ktoré podrobne vysvetľujú ich architektúru.

## [Zadanie](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->