# Språkmodellering

Semantiske embedding-er, som Word2Vec og GloVe, er faktisk et første skritt mot **språkmodellering** – å lage modeller som på en eller annen måte *forstår* (eller *representerer*) språkets natur.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Hovedideen bak språkmodellering er å trene modellene på umerkede datasett på en ikke-veiledet måte. Dette er viktig fordi vi har store mengder umerket tekst tilgjengelig, mens mengden merket tekst alltid vil være begrenset av hvor mye innsats vi kan legge ned i merkingen. Som oftest kan vi bygge språkmodeller som kan **forutsi manglende ord** i teksten, fordi det er enkelt å maskere et tilfeldig ord i teksten og bruke det som et treningseksempel.

## Trening av embedding-er

I de foregående eksemplene brukte vi forhåndstrente semantiske embedding-er, men det er interessant å se hvordan disse embedding-ene kan trenes. Det finnes flere mulige metoder:

* **N-gram** språkmodellering, der vi predikerer et token ved å se på de N foregående tokenene (N-gram)
* **Continuous Bag-of-Words** (CBoW), der vi predikerer det midterste tokenet $W_0$ i en token-sekvens $W_{-N}$, ..., $W_N$.
* **Skip-gram**, der vi predikerer et sett med nabotoken {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} fra det midterste tokenet $W_0$.

![bilde fra en artikkel om å konvertere ord til vektorer](../../../../../translated_images/no/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Bilde fra [denne artikkelen](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Eksempelnotatbøker: Trening av en CBoW-modell

Fortsett læringen i følgende notatbøker:

* [Trening av CBoW Word2Vec med TensorFlow](CBoW-TF.ipynb)
* [Trening av CBoW Word2Vec med PyTorch](CBoW-PyTorch.ipynb)

## Trening av Word2Vec og FastText med Gensim

Når du har skrevet en treningsløkke selv, kan du prøve et bibliotek som håndterer løkken for deg. [Trening av Word2Vec og FastText med Gensim](Embeddings-Gensim.ipynb), opprinnelig bidratt med av @pravin-python, trener CBoW-, skip-gram- og FastText-embedding-er på AG News. Den utforsker lignende ord, visualiserer vektorene, lagrer og laster dem inn igjen, og sammenligner frosne og finjusterte embedding-er i en nyhetsklassifikator.

Bruk Python 3.11 eller 3.12 med Gensim 4.4.0. Installer denne notatbokens [avhengigheter](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) i et separat miljø; filen bruker NumPy 1.26.4 og SciPy 1.17.1 sammen. Fullstendige CPU-kjøringer i Linux Docker 2026-12-12 tok 143 sekunder med Python 3.11.18 og 151 sekunder med Python 3.12.16, med en grense på fire CPU-er og standardinnstillingene for data og trening. Dette er målinger, ikke tidsfrister; andre maskiner kan bruke lengre tid. Notatboken forklarer hvordan den håndterer artikler uten kjente ord.

## Konklusjon

I forrige leksjon så vi at ordembedding-er fungerer som magi! Nå vet vi at trening av ordembedding-er ikke er en særlig komplisert oppgave, og at vi bør kunne trene våre egne ordembedding-er for domenespesifikk tekst ved behov. 

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Repetisjon og selvstudium

* [Offisiell PyTorch-veiledning om språkmodellering](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Offisiell TensorFlow-veiledning om trening av Word2Vec-modell](https://www.TensorFlow.org/tutorials/text/word2vec).
* Se [Gensim-dokumentasjonen for Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) for bibliotekets treningsparametere.

## 🚀 [Oppgave: Tren en Skip-Gram-modell](lab/README.md)

I laboratorieoppgaven utfordrer vi deg til å endre koden fra denne leksjonen for å trene en skip-gram-modell i stedet for CBoW. [Les detaljene](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->