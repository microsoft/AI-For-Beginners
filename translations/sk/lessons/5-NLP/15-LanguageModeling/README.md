# Jazykové modelovanie

Sémantické embeddingy, ako napríklad Word2Vec a GloVe, sú v skutočnosti prvým krokom k **jazykovému modelovaniu** – vytváraniu modelov, ktoré akosi *rozumejú* (alebo *reprezentujú*) povahu jazyka.

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Hlavnou myšlienkou jazykového modelovania je trénovať modely na neoznačených súboroch údajov nesupervidovaným spôsobom. Je to dôležité, pretože máme k dispozícii obrovské množstvo neoznačeného textu, zatiaľ čo množstvo označeného textu bude vždy obmedzené tým, koľko úsilia môžeme vynaložiť na označovanie. Najčastejšie môžeme vytvárať jazykové modely, ktoré dokážu **predikovať chýbajúce slová** v texte, pretože je jednoduché zamaskovať náhodné slovo v texte a použiť ho ako tréningovú vzorku.

## Tréning embeddingov

V predchádzajúcich príkladoch sme použili predtrénované sémantické embeddingy, no je zaujímavé pozrieť sa na to, ako možno tieto embeddingy natrénovať. Možno použiť niekoľko rôznych prístupov:

* **N-gramové** jazykové modelovanie, pri ktorom predikujeme token na základe N predchádzajúcich tokenov (N-gram)
* **Kontinuálny vak slov** (CBoW), keď predikujeme token uprostred $W_0$ v sekvencii tokenov $W_{-N}$, ..., $W_N$.
* **Skip-gram**, pri ktorom predikujeme množinu susedných tokenov {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} od tokenu uprostred $W_0$.

![obrázok z článku o prevode slov na vektory](../../../../../translated_images/sk/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Obrázok z [tohto článku](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Ukážkové zápisníky: Tréning modelu CBoW

Pokračujte v učení v nasledujúcich zápisníkoch:

* [Tréning CBoW Word2Vec pomocou TensorFlow](CBoW-TF.ipynb)
* [Tréning CBoW Word2Vec pomocou PyTorch](CBoW-PyTorch.ipynb)

## Tréning Word2Vec a FastText pomocou Gensim

Po napísaní vlastnej tréningovej slučky vyskúšajte knižnicu, ktorá ju spravuje za vás. [Tréning Word2Vec a FastText pomocou Gensim](Embeddings-Gensim.ipynb), ktorú pôvodne vytvoril @pravin-python, trénuje embeddingy CBoW, skip-gram a FastText na súbore AG News. Skúma podobné slová, vizualizuje vektory, ukladá ich a znova načítava a porovnáva zmrazené a dolaďované embeddingy v klasifikátore správ.

Použite Python 3.11 alebo 3.12 s Gensim 4.4.0. Nainštalujte [požiadavky](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) tohto zápisníka do samostatného prostredia; súbor obsahuje NumPy 1.26.4 a SciPy 1.17.1. Úplné behy na procesore v Linux Docker 2026-12-12 trvali 143 sekúnd pri použití Pythonu 3.11.18 a 151 sekúnd pri použití Pythonu 3.12.16, s limitom štyroch CPU a predvolenými nastaveniami údajov a tréningu. Ide o namerané časy, nie časové limity; na iných počítačoch môže beh trvať dlhšie. V zápisníku sa vysvetľuje, ako sa spracúvajú články, ktoré neobsahujú žiadne známe slová.

## Záver

V predchádzajúcej lekcii sme videli, že embeddingy slov fungujú ako mágia! Teraz vieme, že tréning embeddingov slov nie je veľmi zložitá úloha a v prípade potreby by sme mali vedieť natrénovať vlastné embeddingy slov pre text z konkrétnej domény. 

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Opakovanie a samostatné štúdium

* [Oficiálny tutoriál PyTorch o jazykovom modelovaní](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Oficiálny tutoriál TensorFlow o tréningu modelu Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Pozrite si [dokumentáciu Gensim Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) s parametrami tréningu tejto knižnice.

## 🚀 [Úloha: Tréning modelu Skip-Gram](lab/README.md)

V laboratórnom cvičení vás vyzývame, aby ste upravili kód z tejto lekcie a namiesto CBoW natrénovali model skip-gram. [Prečítajte si podrobnosti](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->