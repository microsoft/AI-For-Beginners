# Embeddingy

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Pri trénovaní klasifikátorov založených na BoW alebo TF/IDF sme pracovali s vysokodimenzionálnymi vektormi vaku slov s dĺžkou `vocab_size`, pričom sme výslovne prevádzali vektory pozičnej reprezentácie s nízkou dimenziou na riedku reprezentáciu one-hot. Táto reprezentácia one-hot však nie je pamäťovo efektívna. Navyše sa každé slovo považuje za nezávislé od ostatných, t. j. vektory kódované one-hot nevyjadrujú sémantickú podobnosť medzi slovami.

Myšlienkou **embeddingu** je reprezentovať slová hustými vektormi s nižšou dimenziou, ktoré nejakým spôsobom odrážajú sémantický význam slova. Neskôr si povieme, ako vytvárať zmysluplné embeddingy slov, ale zatiaľ si ich predstavme len ako spôsob zníženia dimenzionality vektora slova.

Vrstva embeddingu by teda prijímala slovo ako vstup a vytvárala výstupný vektor so zadanou `embedding_size`. `Linear` vrstve

Použitím vrstvy embeddingu ako prvej vrstvy v našej klasifikačnej sieti môžeme prejsť od vaku slov k modelu **embedding bag** , v ktorom najprv prevedieme každé slovo v texte na príslušný embedding a potom vypočítame nejakú agregačnú funkciu nad všetkými týmito embeddingmi, napríklad `sum`, `average` alebo `max`.  

![Obrázok znázorňujúci klasifikátor s embeddingmi pre päť slov v sekvencii.](../../../../../translated_images/sk/embedding-classifier-example.b77f021a7ee67eee.webp)

> Obrázok od autora

## ✍️ Cvičenia: Embeddingy

Pokračujte v štúdiu v nasledujúcich notebookoch:
* [Embeddingy s PyTorch](EmbeddingsPyTorch.ipynb)
* [Embeddingy v TensorFlow](EmbeddingsTF.ipynb)

## Sémantické embeddingy: Word2Vec

Hoci sa vrstva embeddingu naučila mapovať slová na vektorové reprezentácie, tieto reprezentácie nemali nevyhnutne výrazný sémantický význam. Bolo by užitočné naučiť sa vektorovú reprezentáciu, v ktorej podobné slová alebo synonymá zodpovedajú vektorom, ktoré sú si navzájom blízke podľa nejakej vektorovej vzdialenosti (napr. euklidovskej vzdialenosti).

Na to musíme náš model embeddingov vopred natrénovať špecifickým spôsobom na veľkej zbierke textov. Jeden zo spôsobov trénovania sémantických embeddingov sa nazýva [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Vychádza z dvoch hlavných architektúr, ktoré sa používajú na vytvorenie distribuovanej reprezentácie slov:

 - **Kontinuálny model vaku slov** (CBoW) — v tejto architektúre trénujeme model na predpovedanie slova na základe okolitého kontextu. Pri danom n-gramu $(W_{-2},W_{-1},W_0,W_1,W_2)$je cieľom modelu predpovedať $W_0$ z $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** obracia úlohu CBoW: používa aktuálne slovo na predpovedanie slov v jeho okolitom kontexte.

CBoW je rýchlejší, zatiaľ čo skip-gram je pomalší, ale lepšie reprezentuje zriedkavé slová.

![Obrázok znázorňujúci algoritmy CBoW aj Skip-Gram na prevod slov na vektory.](../../../../../translated_images/sk/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Obrázok z [tohto článku](https://arxiv.org/pdf/1301.3781.pdf)

Vopred natrénované embeddingy Word2Vec (ako aj ďalšie podobné modely, napríklad GloVe,) možno použiť aj namiesto vrstvy embeddingu v neurónových sieťach. Musíme však pracovať so slovníkmi, pretože slovník použitý na predtrénovanie modelov Word2Vec/a GloVe sa pravdepodobne bude líšiť od slovníka v našom textovom korpuse. Pozrite si vyššie uvedené notebooky a zistite, ako možno tento problém vyriešiť.

## Kontextové embeddingy

Jedným z hlavných obmedzení tradičných vopred natrénovaných reprezentácií embeddingov, ako je Word2Vec, je problém rozlišovania významov slov. Hoci vopred natrénované embeddingy dokážu zachytiť časť významu slov v kontexte, každý možný význam slova je zakódovaný v tom istom embeddingu. To môže spôsobovať problémy v nadväzujúcich modeloch, pretože mnohé slová, napríklad slovo „play“, majú rôzne významy podľa kontextu, v ktorom sa používajú.

Napríklad slovo „play“ má v týchto dvoch vetách celkom odlišný význam:

- Išiel som na **divadelné predstavenie** do divadla.
- John sa chce **hrať** so svojimi priateľmi.

Vyššie uvedené vopred natrénované embeddingy reprezentujú oba tieto významy slova „play“ tým istým embeddingom. Na prekonanie tohto obmedzenia musíme vytvoriť embeddingy založené na **jazykovom modeli**, , ktorý je natrénovaný na veľkom textovom korpuse a *vie* , ako možno slová skladať do rôznych kontextov. Diskusia o kontextových embeddingoch presahuje rámec tohto návodu, ale vrátime sa k nim neskôr v kurze pri preberaní jazykových modelov.

## Záver

V tejto lekcii ste sa naučili vytvárať a používať vrstvy embeddingov v TensorFlow a Pytorch, aby ste lepšie zachytili sémantický význam slov.

## 🚀 Výzva

Word2Vec sa použil na niekoľko zaujímavých aplikácií vrátane generovania textov piesní a poézie. Pozrite si [tento článok](https://www.politetype.com/blog/word2vec-color-poems) v ktorom autor opisuje, ako pomocou Word2Vec generoval poéziu. Pozrite si aj [toto video od Dana Shiffmanna](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) a oboznámte sa s ďalším vysvetlením tejto techniky. Potom skúste tieto postupy použiť na vlastnom textovom korpuse, napríklad na korpuse z Kaggle.

## Voliteľné rozšírenie: Porovnanie embeddingov na vlastnom počítači

Ak si chcete pozrieť moderný model embeddingov vedľa obyčajného vaku slov, vyskúšajte voliteľné cvičenie [Porovnanie embeddingov s lokálnym modelom](../../X-Extras/X4-Embeddings/README.md) . Spúšťa malý model pomocou Foundry Local na vašom počítači, nevyžaduje účet ani kľúč a stiahne približne 495 MB iba vtedy, ak s tým súhlasíte. Nič iné v kurze od neho nezávisí.

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Opakovanie a samostatné štúdium

Prečítajte si tento článok o Word2Vec: [Efektívny odhad reprezentácií slov vo vektorovom priestore](https://arxiv.org/pdf/1301.3781.pdf)

## [Zadanie: Notebooky](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->