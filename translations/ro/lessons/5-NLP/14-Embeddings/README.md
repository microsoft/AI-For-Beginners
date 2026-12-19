# Embeddinguri

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/27)

La antrenarea clasificatoarelor bazate pe BoW sau TF/IDF, am lucrat cu vectori bag-of-words de dimensiuni mari, cu lungimea `vocab_size`, și am convertit explicit vectorii de reprezentare pozițională, de dimensiuni mici, în reprezentări one-hot rare. Totuși, această reprezentare one-hot nu este eficientă din punctul de vedere al memoriei. În plus, fiecare cuvânt este tratat independent de celelalte, adică vectorii codificați one-hot nu exprimă nicio asemănare semantică între cuvinte.

Ideea de **embedding** este de a reprezenta cuvintele prin vectori denși de dimensiuni mai mici, care reflectă într-un fel sensul semantic al unui cuvânt. Vom discuta mai târziu cum se construiesc embeddinguri de cuvinte semnificative, dar deocamdată să ne gândim la embeddinguri pur și simplu ca la o modalitate de a reduce dimensionalitatea unui vector de cuvinte.

Prin urmare, stratul de embedding primește un cuvânt ca intrare și produce un vector de ieșire cu dimensiunea specificată `embedding_size`. Într-un anumit sens, este foarte asemănător cu un strat `Linear` , dar, în loc să primească un vector codificat one-hot, poate primi ca intrare numărul unui cuvânt, permițându-ne să evităm crearea unor vectori mari codificați one-hot.

Folosind un strat de embedding ca prim strat în rețeaua clasificatorului nostru, putem trece de la bag-of-words la un model de tip **embedding bag** , în care convertim mai întâi fiecare cuvânt din textul nostru în embeddingul corespunzător, apoi calculăm o funcție agregată pentru toate aceste embeddinguri, cum ar fi `sum`, `average` sau `max`.  

![Imagine cu un clasificator cu embeddinguri pentru cinci cuvinte dintr-o secvență.](../../../../../translated_images/ro/embedding-classifier-example.b77f021a7ee67eee.webp)

> Imagine realizată de autor

## ✍️ Exerciții: embeddinguri

Continuă să înveți folosind următoarele notebookuri:
* [Embeddinguri cu PyTorch](EmbeddingsPyTorch.ipynb)
* [Embeddinguri cu TensorFlow](EmbeddingsTF.ipynb)

## Embeddinguri semantice: Word2Vec

Deși stratul de embedding a învățat să asocieze cuvintele cu reprezentări vectoriale, această reprezentare nu avea neapărat o semnificație semantică importantă. Ar fi util să învățăm o reprezentare vectorială în care cuvintele similare sau sinonimele să corespundă unor vectori apropiați unul de altul în raport cu o anumită distanță vectorială (de exemplu, distanța euclidiană).

Pentru a face acest lucru, trebuie să preantrenăm modelul de embedding pe o colecție mare de texte, într-un mod specific. O modalitate de a antrena embeddinguri semantice se numește [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Se bazează pe două arhitecturi principale folosite pentru a produce o reprezentare distribuită a cuvintelor:

 - **Bag-of-words continuu** (CBoW) — în această arhitectură, antrenăm modelul să prezică un cuvânt pe baza contextului din jur. Pentru n-grama $(W_{-2},W_{-1},W_0,W_1,W_2)$, scopul modelului este să prezică $W_0$ din $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** inversează sarcina CBoW: folosește cuvântul curent pentru a prezice cuvintele din contextul său.

CBoW este mai rapid, în timp ce skip-gram este mai lent, dar reprezintă mai bine cuvintele care apar rar.

![Imagine care prezintă algoritmii CBoW și Skip-Gram pentru conversia cuvintelor în vectori.](../../../../../translated_images/ro/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Imagine din [această lucrare](https://arxiv.org/pdf/1301.3781.pdf)

Embeddingurile Word2Vec preantrenate (precum și alte modele similare, cum ar fi GloVe,) pot fi folosite și în locul stratului de embedding din rețelele neuronale. Totuși, trebuie să gestionăm vocabularul, deoarece vocabularul folosit pentru preantrenarea Word2Vec/și GloVe este probabil diferit de vocabularul din corpusul nostru de texte. Consultă notebookurile de mai sus pentru a vedea cum poate fi rezolvată această problemă.

## Embeddinguri contextuale

O limitare importantă a reprezentărilor tradiționale de embedding preantrenate, precum Word2Vec, este dezambiguizarea sensului cuvintelor. Deși embeddingurile preantrenate pot surprinde o parte din sensul cuvintelor în context, fiecare sens posibil al unui cuvânt este codificat în același embedding. Acest lucru poate crea probleme în modelele din etapele ulterioare, deoarece multe cuvinte, precum „play”, au sensuri diferite în funcție de contextul în care sunt folosite.

De exemplu, cuvântul „play” are sensuri destul de diferite în aceste două propoziții:

- Am fost la o **piesă de teatru** la teatru.
- John vrea să se **joace** cu prietenii lui.

Embeddingurile preantrenate de mai sus reprezintă ambele sensuri ale cuvântului „play” prin același embedding. Pentru a depăși această limitare, trebuie să construim embeddinguri pe baza unui **model lingvistic**, care este antrenat pe un corpus mare de texte și *știe* cum pot fi combinate cuvintele în contexte diferite. Discutarea embeddingurilor contextuale nu intră în sfera acestui tutorial, dar vom reveni la ele când vom aborda modelele lingvistice mai târziu în curs.

## Concluzie

În această lecție, ai descoperit cum să construiești și să folosești straturi de embedding în TensorFlow și PyTorch pentru a reflecta mai bine semnificațiile semantice ale cuvintelor.

## 🚀 Provocare

Word2Vec a fost folosit în aplicații interesante, inclusiv pentru generarea versurilor de cântece și a poeziei. Consultă [acest articol](https://www.politetype.com/blog/word2vec-color-poems) care prezintă modul în care autorul a folosit Word2Vec pentru a genera poezie. Urmărește și [acest videoclip de Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) pentru a descoperi o altă explicație a acestei tehnici. Apoi încearcă să aplici aceste tehnici propriului corpus de texte, poate unul preluat de pe Kaggle.

## Supliment opțional: compară embeddingurile pe propriul computer

Dacă vrei să vezi un model modern de embedding alături de un model simplu bag-of-words, încearcă laboratorul opțional [Compară embeddingurile cu un model local](../../X-Extras/X4-Embeddings/README.md) . Acesta rulează un model mic cu Foundry Local pe propriul computer, nu necesită cont sau cheie și descarcă aproximativ 495 MB doar dacă îți dai acordul. Nimic altceva din curs nu depinde de acesta.

## [Test după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Recapitulare și studiu individual

Citește această lucrare despre Word2Vec: [Estimarea eficientă a reprezentărilor cuvintelor în spațiul vectorial](https://arxiv.org/pdf/1301.3781.pdf)

## [Temă: notebookuri](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->