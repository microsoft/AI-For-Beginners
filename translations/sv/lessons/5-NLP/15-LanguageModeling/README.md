# Språkmodellering

Semantiska inbäddningar, såsom Word2Vec och GloVe, är i själva verket ett första steg mot **språkmodellering** – att skapa modeller som på något sätt *förstår* (eller *representerar*) språkets natur.

## [Förkunskapstest](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Grundidén bakom språkmodellering är att träna modellerna på omärkta datamängder på ett oövervakat sätt. Det är viktigt eftersom det finns enorma mängder omärkt text tillgänglig, medan mängden märkt text alltid begränsas av hur mycket arbete vi kan lägga på märkningen. Oftast kan vi bygga språkmodeller som kan **förutsäga saknade ord** i texten, eftersom det är enkelt att maskera ett slumpmässigt ord i en text och använda det som ett träningsexempel.

## Träning av inbäddningar

I våra tidigare exempel använde vi förtränade semantiska inbäddningar, men det är intressant att se hur dessa inbäddningar kan tränas. Det finns flera möjliga idéer att använda:

* **N-gram** språkmodellering med N-gram, där vi förutsäger en token genom att titta på de N föregående tokenen (N-gram)
* **Continuous Bag-of-Words** (CBoW), där vi förutsäger den mittersta tokenen $W_0$ i en tokensekvens $W_{-N}$, ..., $W_N$.
* **Skip-gram**, där vi förutsäger en uppsättning närliggande token {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} utifrån den mittersta tokenen $W_0$.

![bild från artikeln om att omvandla ord till vektorer](../../../../../translated_images/sv/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Bild från [den här artikeln](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Exempelnotebooks: Träna en CBoW-modell

Fortsätt lära dig med följande notebooks:

* [Träning av CBoW Word2Vec med TensorFlow](CBoW-TF.ipynb)
* [Träning av CBoW Word2Vec med PyTorch](CBoW-PyTorch.ipynb)

## Träning av Word2Vec och FastText med Gensim

När du har skrivit en träningsloop själv kan du prova ett bibliotek som hanterar loopen åt dig. [Träning av Word2Vec och FastText med Gensim](Embeddings-Gensim.ipynb), som ursprungligen bidragits av @pravin-python, tränar CBoW-, skip-gram- och FastText-inbäddningar på AG News. Den undersöker liknande ord, visualiserar vektorerna, sparar och läser in dem igen samt jämför frysta och finjusterade inbäddningar i en nyhetsklassificerare.

Använd Python 3.11 eller 3.12 med Gensim 4.4.0. Installera notebookens [requirements](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) i en separat miljö; filen håller ihop NumPy 1.26.4 och SciPy 1.17.1. Fullständiga CPU-körningar i Linux Docker den 2026-12-12 tog 143 sekunder med Python 3.11.18 och 151 sekunder med Python 3.12.16, med en gräns på fyra processorkärnor och standardinställningarna för data och träning. Det här är mätvärden, inte tidsgränser; körningar kan ta längre tid på andra datorer. Notebooken förklarar hur den hanterar artiklar utan kända ord.

## Slutsats

I föregående lektion såg vi att ordinbäddningar fungerar som magi! Nu vet vi att det inte är särskilt komplicerat att träna ordinbäddningar, och att vi vid behov bör kunna träna våra egna ordinbäddningar för domänspecifik text. 

## [Eftertest](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Repetition och självstudier

* [Officiell PyTorch-handledning om språkmodellering](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Officiell TensorFlow-handledning om träning av Word2Vec-modellen](https://www.TensorFlow.org/tutorials/text/word2vec).
* Se [Gensims dokumentation för Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) för bibliotekets träningsparametrar.

## 🚀 [Uppgift: Träna en skip-gram-modell](lab/README.md)

I laborationen utmanar vi dig att ändra koden från den här lektionen för att träna en skip-gram-modell i stället för CBoW. [Läs mer](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->