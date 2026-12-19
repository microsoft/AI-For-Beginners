# Keele modelleerimine

Semantilised vektoresitused, nagu Word2Vec ja GloVe, on tegelikult esimene samm **keelemudelite suunas** – mudelite loomine, mis kuidagi *mõistavad* (või *esitavad*) keele olemust.

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Keele modelleerimise põhiidee on treenida mudeleid märgendamata andmekogumitel juhendamata viisil. See on oluline, sest meil on kasutada tohutul hulgal märgendamata teksti, samas kui märgendatud teksti hulk on alati piiratud sellega, kui palju jõupingutusi saame märgendamisele kulutada. Kõige sagedamini saame luua keelemudeleid, mis suudavad **puuduvaid sõnu ennustada** tekstis, sest juhuslikku sõna on lihtne tekstis ära peita ja kasutada seda treeningnäitena.

## Vektoresituste treenimine

Eelmistes näidetes kasutasime eeltreenitud semantilisi vektoresitusi, kuid huvitav on näha, kuidas neid vektoresitusi treenida saab. Kasutada saab mitut võimalikku ideed:

* **N-gramm** keelemudel, kus ennustame tokenit, vaadates N eelnevat tokenit (N-gramm)
* **Pideva sõnakoti mudel** (CBoW), kus ennustame keskmist tokenit $W_0$ tokenite jadas $W_{-N}$, ..., $W_N$.
* **Skip-gramm**, kus ennustame naabertokenite hulka {$W_{-N},\punktid, W_{-1}, W_1,\punktid, W_N$} keskmisest tokenist $W_0$.

![pilt artiklist, mis käsitleb sõnade vektoriteks teisendamist](../../../../../translated_images/et/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Pilt allikast [sellest artiklist](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Näidismärkmikud: CBoW-mudeli treenimine

Jätka õppimist järgmistes märkmikes:

* [CBoW Word2Veci treenimine TensorFlow abil](CBoW-TF.ipynb)
* [CBoW Word2Veci treenimine PyTorchi abil](CBoW-PyTorch.ipynb)

## Word2Veci ja FastTexti treenimine Gensimi abil

Pärast oma treeningutsükli kirjutamist proovi teeki, mis haldab seda sinu eest. [Word2Veci ja FastTexti treenimine Gensimi abil](Embeddings-Gensim.ipynb), mille algne autor on @pravin-python, treenib AG Newsi andmetel CBoW-, skip-grammi- ja FastTexti vektoresitusi. See uurib sarnaseid sõnu, visualiseerib vektoreid, salvestab ja laadib need uuesti ning võrdleb uudiste klassifikaatoris külmutatud ja peenhäälestatud vektoresitusi.

Kasuta Python 3.11 või 3.12 koos Gensim 4.4.0-ga. Paigalda selle märkmiku [sõltuvused](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) eraldi keskkonda; fail hoiab NumPy 1.26.4 ja SciPy 1.17.1 samas keskkonnas. Linuxi Dockeris kulus 2026-12-12 täielikuks CPU-ga käitamiseks Python 3.11.18-ga 143 sekundit ja Python 3.12.16-ga 151 sekundit, kasutades nelja protsessorituuma piirangut ning vaikimisi andmeid ja treeningusätteid. Need on mõõdetud ajad, mitte ajalimiidid; teistel masinatel võib kauem minna. Märkmikus selgitatakse, kuidas käsitletakse artikleid, milles pole ühtegi teadaolevat sõna.

## Kokkuvõte

Eelmises õppetunnis nägime, et sõnade vektoresitused toimivad nagu võluväel! Nüüd teame, et sõnavektorite treenimine pole kuigi keeruline ülesanne ning vajaduse korral peaksime suutma treenida oma vektoresitusi valdkonnaspetsiifilise teksti jaoks. 

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Kordamine ja iseseisev õppimine

* [Ametlik PyTorchi keelemudeldamise õpetus](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Ametlik TensorFlow õpetus Word2Veci mudeli treenimise kohta](https://www.TensorFlow.org/tutorials/text/word2vec).
* Vaata [Gensimi Word2Veci dokumentatsiooni](https://radimrehurek.com/gensim/models/word2vec.html) teegi treeninguparameetrite kohta.

## 🚀 [Ülesanne: treeni Skip-Gram-mudel](lab/README.md)

Praktikumis palume sul muuta selle õppetunni koodi nii, et treeniksid CBoW asemel skip-grammi mudeli. [Loe üksikasju](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->