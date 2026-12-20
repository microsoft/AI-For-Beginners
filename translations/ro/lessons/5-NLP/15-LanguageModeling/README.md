# Modelarea limbajului

Reprezentările semantice, precum Word2Vec și GloVe, reprezintă, de fapt, un prim pas către **modelarea limbajului** — crearea unor modele care, într-un fel, *înțeleg* (sau *reprezintă*) natura limbajului.

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Ideea principală din spatele modelării limbajului este să antrenăm aceste modele pe seturi de date neetichetate, într-un mod nesupravegheat. Acest lucru este important deoarece avem la dispoziție cantități uriașe de text neetichetat, în timp ce cantitatea de text etichetat va fi întotdeauna limitată de efortul pe care îl putem depune pentru etichetare. Cel mai adesea, putem construi modele de limbaj care pot **prezice cuvintele lipsă** din text, deoarece este ușor să mascăm un cuvânt aleatoriu din text și să-l folosim ca exemplu de antrenare.

## Antrenarea reprezentărilor vectoriale

În exemplele anterioare, am folosit reprezentări semantice preantrenate, dar este interesant să vedem cum pot fi antrenate aceste reprezentări. Există câteva abordări posibile:

* **N-Gram** modelarea limbajului, în care prezicem un token uitându-ne la N tokenuri anterioare (N-gram)
* **Sac continuu de cuvinte** (CBoW), în care prezicem tokenul din mijloc $W_0$ dintr-o secvență de tokenuri $W_{-N}$, ..., $W_N$.
* **Skip-gram**, în care prezicem un set de tokenuri învecinate {$W_{-N},\puncte, W_{-1}, W_1,\puncte, W_N$} pornind de la tokenul din mijloc $W_0$.

![imagine din lucrarea despre transformarea cuvintelor în vectori](../../../../../translated_images/ro/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Imagine din [această lucrare](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Notebook-uri de exemplu: antrenarea unui model CBoW

Continuă să înveți folosind următoarele notebook-uri:

* [Antrenarea Word2Vec CBoW cu TensorFlow](CBoW-TF.ipynb)
* [Antrenarea Word2Vec CBoW cu PyTorch](CBoW-PyTorch.ipynb)

## Antrenarea Word2Vec și FastText cu Gensim

După ce ai scris singur o buclă de antrenare, încearcă o bibliotecă care se ocupă de buclă în locul tău. [Antrenarea Word2Vec și FastText cu Gensim](Embeddings-Gensim.ipynb), contribuit inițial de @pravin-python, antrenează reprezentări vectoriale CBoW, skip-gram și FastText pe AG News. Explorează cuvinte similare, vizualizează vectorii, îi salvează și îi reîncarcă și compară reprezentările vectoriale înghețate cu cele ajustate fin într-un clasificator de știri.

Folosiți Python 3.11 sau 3.12 cu Gensim 4.4.0. Instalați [dependențele](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) acestui notebook într-un mediu separat; fișierul păstrează împreună NumPy 1.26.4 și SciPy 1.17.1. Rulările complete pe CPU în Docker Linux, la 2026-12-12, au durat 143 de secunde cu Python 3.11.18 și 151 de secunde cu Python 3.12.16, folosind o limită de patru procesoare și setările implicite pentru date și antrenare. Acestea sunt măsurători, nu limite de timp; pe alte calculatoare poate dura mai mult. Notebook-ul explică modul în care tratează articolele fără cuvinte cunoscute.

## Concluzie

În lecția precedentă am văzut că reprezentările vectoriale ale cuvintelor funcționează ca prin magie! Acum știm că antrenarea reprezentărilor vectoriale ale cuvintelor nu este o sarcină foarte complexă și că ar trebui să putem antrena propriile reprezentări vectoriale pentru texte dintr-un anumit domeniu, dacă este necesar. 

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Recapitulare și studiu individual

* [Tutorialul oficial PyTorch despre modelarea limbajului](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Tutorialul oficial TensorFlow despre antrenarea unui model Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Consultați [documentația Gensim Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) pentru parametrii de antrenare ai bibliotecii.

## 🚀 [Temă: antrenați un model Skip-Gram](lab/README.md)

În laborator, vă provocăm să modificați codul din această lecție pentru a antrena un model skip-gram în loc de CBoW. [Citiți detaliile](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->