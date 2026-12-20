# Jezikovno modeliranje

Semantične vektorske predstavitve, kot sta Word2Vec in GloVe, so pravzaprav prvi korak k **jezikovnemu modeliranju** – ustvarjanju modelov, ki na neki način *razumejo* (ali *predstavljajo*) naravo jezika.

## [Kv iz predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Glavna zamisel jezikovnega modeliranja je, da jih učimo na neoznačenih zbirkah podatkov na nenadzorovan način. To je pomembno, ker imamo na voljo ogromne količine neoznačenega besedila, količina označenega besedila pa bo vedno omejena z obsegom dela, ki ga lahko namenimo označevanju. Najpogosteje lahko zgradimo jezikovne modele, ki znajo **napovedovati manjkajoče besede** v besedilu, saj je preprosto zakriti naključno besedo v besedilu in jo uporabiti kot učni primer.

## Učenje vektorskih predstavitev

V prejšnjih primerih smo uporabili vnaprej naučene semantične vektorske predstavitve, zanimivo pa je videti, kako jih lahko naučimo. Uporabimo lahko več različnih zamisli:

* **N-gram** jezikovno modeliranje, pri katerem žeton napovemo na podlagi N predhodnih žetonov (N-gram)
* **Continuous Bag-of-Words** (CBoW), pri katerem napovemo osrednji žeton $W_0$ v zaporedju žetonov $W_{-N}$, ..., $W_N$.
* **Skip-gram**, pri katerem napovemo množico sosednjih žetonov {$W_{-N},\pike, W_{-1}, W_1,\pike, W_N$} na podlagi osrednjega žetona $W_0$.

![slika iz članka o pretvarjanju besed v vektorje](../../../../../translated_images/sl/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Slika iz [tega članka](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Zvezki s primeri: Učenje modela CBoW

Nadaljujte učenje v naslednjih zvezkih:

* [Učenje Word2Vec CBoW s TensorFlow](CBoW-TF.ipynb)
* [Učenje Word2Vec CBoW s PyTorch](CBoW-PyTorch.ipynb)

## Učenje Word2Vec in FastText z Gensim

Ko sami napišete zanko za učenje, preizkusite knjižnico, ki jo izvede namesto vas. [Učenje Word2Vec in FastText z Gensim](Embeddings-Gensim.ipynb), ki ga je prvotno prispeval @pravin-python, uči vektorske predstavitve CBoW, skip-gram in FastText na zbirki AG News. Raziskuje podobne besede, vizualizira vektorje, jih shranjuje in znova nalaga ter primerja zamrznjene in fino prilagojene vektorske predstavitve v klasifikatorju novic.

Uporabite Python 3.11 ali 3.12 z Gensim 4.4.0. Namestite zvezkove [zahteve](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) v ločenem okolju; datoteka ohranja NumPy 1.26.4 in SciPy 1.17.1 skupaj. Celotni zagoni na procesorju CPU v Linux Dockerju so 2026-12-12 trajali 143 sekund s Pythonom 3.11.18 in 151 sekund s Pythonom 3.12.16, pri omejitvi na štiri procesorje ter privzetih nastavitvah podatkov in učenja. To so meritve, ne časovne omejitve; na drugih računalnikih lahko traja dlje. V zvezku je pojasnjeno, kako obravnava članke brez znanih besed.

## Sklep

V prejšnji lekciji smo videli, da besedne vektorske predstavitve delujejo kot čarovnija! Zdaj vemo, da učenje besednih vektorskih predstavitev ni zelo zapleteno opravilo in da bi morali po potrebi znati naučiti lastne besedne vektorske predstavitve za besedila z določenega področja. 

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Ponovitev in samostojno učenje

* [Uradna vadnica za jezikovno modeliranje v PyTorchu](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Uradna vadnica za učenje modela Word2Vec v TensorFlowu](https://www.TensorFlow.org/tutorials/text/word2vec).
* Oglejte si [dokumentacijo za Gensim Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) za učne parametre knjižnice.

## 🚀 [Naloga: Učenje modela Skip-Gram](lab/README.md)

V laboratorijski vaji vas izzivamo, da spremenite kodo iz te lekcije in namesto modela CBoW naučite model Skip-gram. [Preberite podrobnosti](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->