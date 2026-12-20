# Sprogmodellering

Semantiske indlejringer, såsom Word2Vec og GloVe, er faktisk et første skridt mod **sprogmodellering** – at skabe modeller, der på en eller anden måde *forstår* (eller *repræsenterer*) sprogets natur.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Hovedideen bag sprogmodellering er at træne dem på umærkede datasæt på en ikke-overvåget måde. Dette er vigtigt, fordi vi har enorme mængder umærket tekst til rådighed, mens mængden af mærket tekst altid vil være begrænset af den indsats, vi kan bruge på mærkning. Oftest kan vi bygge sprogmodeller, der kan **forudsige manglende ord** i teksten, fordi det er nemt at maskere et tilfældigt ord i teksten og bruge det som træningseksempel.

## Træning af indlejringer

I vores tidligere eksempler brugte vi fortrænede semantiske indlejringer, men det er interessant at se, hvordan disse indlejringer kan trænes. Der er flere mulige idéer, der kan bruges:

* **N-Gram** sprogmodellering med N-gram, hvor vi forudsiger et token ved at se på N foregående tokens (N-gram)
* **Continuous Bag-of-Words** (CBoW), hvor vi forudsiger det midterste token $W_0$ i en token-sekvens $W_{-N}$, ..., $W_N$.
* **Skip-gram**, hvor vi forudsiger et sæt af tilstødende tokens {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} fra det midterste token $W_0$.

![billede fra artiklen om konvertering af ord til vektorer](../../../../../translated_images/da/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Billede fra [denne artikel](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Eksempelnotesbøger: Træning af CBoW-model

Fortsæt din læring i følgende notesbøger:

* [Træning af CBoW Word2Vec med TensorFlow](CBoW-TF.ipynb)
* [Træning af CBoW Word2Vec med PyTorch](CBoW-PyTorch.ipynb)

## Træning af Word2Vec og FastText med Gensim

Når du selv har skrevet en træningsløkke, kan du prøve et bibliotek, der håndterer løkken for dig. [Træning af Word2Vec og FastText med Gensim](Embeddings-Gensim.ipynb), oprindeligt bidraget af @pravin-python, træner CBoW-, skip-gram- og FastText-indlejringer på AG News. Den undersøger lignende ord, visualiserer vektorerne, gemmer og genindlæser dem og sammenligner frosne og finjusterede indlejringer i en nyhedsklassifikator.

Brug Python 3.11 eller 3.12 med Gensim 4.4.0. Installer denne notesbogs [afhængigheder](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) i et separat miljø; filen holder NumPy 1.26.4 og SciPy 1.17.1 sammen. Fuldstændige CPU-kørsler i Linux Docker den 2026-12-12 tog 143 sekunder med Python 3.11.18 og 151 sekunder med Python 3.12.16, med en grænse på fire CPU'er og standardindstillingerne for data og træning. Dette er målinger, ikke tidsgrænser; det kan tage længere tid på andre maskiner. Notesbogen forklarer, hvordan den håndterer artikler uden kendte ord.

## Konklusion

I den foregående lektion så vi, at ordindlejringer virker som magi! Nu ved vi, at træning af ordindlejringer ikke er en særlig kompleks opgave, og at vi bør kunne træne vores egne ordindlejringer til domænespecifik tekst, hvis det er nødvendigt. 

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Gennemgang og selvstudium

* [Officiel PyTorch-vejledning om sprogmodellering](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Officiel TensorFlow-vejledning i træning af Word2Vec-modeller](https://www.TensorFlow.org/tutorials/text/word2vec).
* Se [Gensim Word2Vec-dokumentationen](https://radimrehurek.com/gensim/models/word2vec.html) for bibliotekets træningsparametre.

## 🚀 [Opgave: Træn Skip-Gram-model](lab/README.md)

I laboratorieøvelsen udfordrer vi dig til at ændre koden fra denne lektion, så den træner en skip-gram-model i stedet for CBoW. [Læs detaljerne](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->