# Kalbos modeliavimas

Semantiniai įterpiniai, tokie kaip Word2Vec ir GloVe, iš tiesų yra pirmasis žingsnis link **kalbos modeliavimo** – modelių kūrimo, kurie tam tikru būdu *supranta* (arba *atvaizduoja*) kalbos prigimtį.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Pagrindinė kalbos modeliavimo idėja – mokyti modelius nepažymėtų duomenų rinkiniuose neprižiūrimu būdu. Tai svarbu, nes turime didžiulius kiekius nepažymėto teksto, o pažymėto teksto kiekį visada ribotų pastangos, kurias galime skirti žymėjimui. Dažniausiai galime sukurti kalbos modelius, kurie gali **nuspėti trūkstamus žodžius** tekste, nes nesunku atsitiktinai paslėpti teksto žodį ir panaudoti jį kaip mokymo pavyzdį.

## Įterpinių mokymas

Ankstesniuose pavyzdžiuose naudojome iš anksto išmokytus semantinius įterpinius, tačiau įdomu pamatyti, kaip juos galima išmokyti. Galima pasitelkti kelias idėjas:

* **N-gramas** kalbos modeliavimas, kai tokeną nuspėjame remdamiesi N ankstesnių tokenų (N-grama)
* **Continuous Bag-of-Words** (CBoW), kai nuspėjame vidurinį tokeną $W_0$ tokenų sekoje $W_{-N}$, ..., $W_N$.
* **Skip-gram**, kai nuspėjame gretimų tokenų rinkinį {$W_{-N},\taškai, W_{-1}, W_1,\taškai, W_N$} pagal vidurinį tokeną $W_0$.

![paveikslėlis iš straipsnio apie žodžių pavertimą vektoriais](../../../../../translated_images/lt/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Paveikslėlis iš [šio straipsnio](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Pavyzdiniai bloknotai: CBoW modelio mokymas

Tęskite mokymąsi naudodami šiuos bloknotus:

* [CBoW Word2Vec mokymas naudojant TensorFlow](CBoW-TF.ipynb)
* [CBoW Word2Vec mokymas naudojant PyTorch](CBoW-PyTorch.ipynb)

## Word2Vec ir FastText mokymas naudojant Gensim

Patys parašę mokymo ciklą, išbandykite biblioteką, kuri jį atlieka už jus. [Word2Vec ir FastText mokymas naudojant Gensim](Embeddings-Gensim.ipynb), kurį iš pradžių pateikė @pravin-python, moko CBoW, skip-gram ir FastText įterpinius naudodamas AG News duomenų rinkinį. Jame nagrinėjami panašūs žodžiai, vizualizuojami vektoriai, jie išsaugomi ir įkeliami iš naujo, taip pat naujienų klasifikatoriuje palyginami fiksuoti ir toliau tikslinami įterpiniai.

Naudokite Python 3.11 arba 3.12 su Gensim 4.4.0. Įdiekite šio bloknoto [reikalavimus](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) atskiroje aplinkoje; faile kartu naudojamos NumPy 1.26.4 ir SciPy 1.17.1 versijos. 2026-12-12 visas vykdymas CPU režimu Linux Docker aplinkoje truko 143 sekundes naudojant Python 3.11.18 ir 151 sekundę naudojant Python 3.12.16, taikant keturių CPU branduolių limitą ir numatytuosius duomenų bei mokymo parametrus. Tai yra matavimo rezultatai, o ne laiko apribojimai; kituose kompiuteriuose vykdymas gali užtrukti ilgiau. Bloknote paaiškinama, kaip apdorojami straipsniai, kuriuose nėra žinomų žodžių.

## Išvada

Ankstesnėje pamokoje matėme, kad žodžių įterpiniai veikia tarsi magija! Dabar žinome, kad žodžių įterpinių mokymas nėra labai sudėtingas, todėl prireikus galime patys išmokyti žodžių įterpinius konkrečios srities tekstui. 

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Apžvalga ir savarankiškas mokymasis

* [Oficiali PyTorch pamoka apie kalbos modeliavimą](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Oficiali TensorFlow pamoka apie Word2Vec modelio mokymą](https://www.TensorFlow.org/tutorials/text/word2vec).
* Žr. [Gensim Word2Vec dokumentaciją](https://radimrehurek.com/gensim/models/word2vec.html) kurioje aprašyti bibliotekos mokymo parametrai.

## 🚀 [Užduotis: išmokyti Skip-Gram modelį](lab/README.md)

Laboratoriniame darbe siūlome pakeisti šios pamokos kodą ir išmokyti skip-gram modelį vietoj CBoW. [Skaitykite išsamią informaciją](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->