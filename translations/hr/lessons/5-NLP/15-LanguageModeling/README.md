# Jezično modeliranje

Semantička ugrađivanja, kao što su Word2Vec i GloVe, zapravo su prvi korak prema **jezičnom modeliranju** – stvaranju modela koji nekako *razumiju* (ili *predstavljaju*) prirodu jezika.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Glavna je ideja jezičnog modeliranja trenirati ih na neoznačenim skupovima podataka na nenadzirani način. To je važno jer imamo goleme količine dostupnog neoznačenog teksta, dok je količina označenog teksta uvijek ograničena količinom truda koju možemo uložiti u označavanje. Najčešće možemo izraditi jezične modele koji mogu **predviđati riječi koje nedostaju** u tekstu jer je lako maskirati nasumičnu riječ u tekstu i upotrijebiti je kao uzorak za treniranje.

## Treniranje ugrađivanja

U prethodnim smo primjerima upotrijebili unaprijed istrenirana semantička ugrađivanja, no zanimljivo je vidjeti kako se ta ugrađivanja mogu istrenirati. Može se upotrijebiti nekoliko mogućih ideja:

* **N-gram** jezično modeliranje, pri kojem predviđamo token gledajući N prethodnih tokena (N-gram)
* **Kontinuirana vreća riječi** (CBoW), pri čemu predviđamo središnji token $W_0$ u nizu tokena $W_{-N}$, ..., $W_N$.
* **Skip-gram**, pri čemu predviđamo skup susjednih tokena {$W_{-N},\…, W_{-1}, W_1,\…, W_N$} od središnjeg tokena $W_0$.

![slika iz rada o pretvaranju riječi u vektore](../../../../../translated_images/hr/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Slika iz [ovog rada](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Primjeri bilježnica: treniranje modela CBoW

Nastavite učiti u sljedećim bilježnicama:

* [Treniranje CBoW Word2Vec modela s TensorFlowom](CBoW-TF.ipynb)
* [Treniranje CBoW Word2Vec modela s PyTorchem](CBoW-PyTorch.ipynb)

## Treniranje Word2Veca i FastTexta s Gensimom

Nakon što sami napišete petlju za treniranje, isprobajte biblioteku koja je obavlja umjesto vas. [Treniranje Word2Veca i FastTexta s Gensimom](Embeddings-Gensim.ipynb), kojem je izvorni doprinos dao @pravin-python, trenira ugrađivanja CBoW, skip-gram i FastText na skupu podataka AG News. Istražuje slične riječi, vizualizira vektore, sprema ih i ponovno učitava te uspoređuje zamrznuta i fino podešena ugrađivanja u klasifikatoru vijesti.

Upotrijebite Python 3.11 ili 3.12 s Gensimom 4.4.0. Instalirajte [zahtjeve](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) ove bilježnice u zasebnom okruženju; datoteka upotrebljava NumPy 1.26.4 i SciPy 1.17.1 zajedno. Potpuna izvođenja na CPU-u u Linux Dockeru 2026-12-12 trajala su 143 sekunde s Pythonom 3.11.18 i 151 sekundu s Pythonom 3.12.16, uz ograničenje od četiri CPU-a i zadane postavke podataka i treniranja. To su izmjerena vremena, a ne vremenska ograničenja; na drugim računalima izvođenje može trajati dulje. U bilježnici je objašnjeno kako se obrađuju članci bez poznatih riječi.

## Zaključak

U prethodnoj smo lekciji vidjeli da ugrađivanja riječi djeluju poput magije! Sada znamo da treniranje ugrađivanja riječi nije vrlo složen zadatak i da bismo, ako zatreba, trebali moći istrenirati vlastita ugrađivanja riječi za tekst iz određene domene. 

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Ponavljanje i samostalno učenje

* [Službeni vodič za jezično modeliranje za PyTorch](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Službeni vodič za treniranje modela Word2Vec za TensorFlow](https://www.TensorFlow.org/tutorials/text/word2vec).
* Pogledajte [dokumentaciju za Gensim Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) za parametre treniranja biblioteke.

## 🚀 [Zadatak: trenirajte Skip-Gram model](lab/README.md)

U laboratorijskoj vježbi izazivamo vas da izmijenite kod iz ove lekcije kako biste umjesto modela CBoW trenirali model skip-gram. [Pročitajte pojedinosti](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->