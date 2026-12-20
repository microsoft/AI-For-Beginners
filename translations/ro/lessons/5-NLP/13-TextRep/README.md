# Reprezentarea textului ca tensori

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Clasificarea textului

Pe parcursul primei părți a acestei secțiuni, ne vom concentra asupra **clasificării textului** sarcinii. Vom folosi [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) Setului de date, care conține articole de știri precum următorul:

* Categorie: Știință/Tehnologie
* Titlu: O companie din Ky. câștigă o finanțare pentru studiul peptidelor (AP)
* Conținut: AP - O companie fondată de un cercetător în chimie de la Universitatea din Louisville a câștigat o finanțare pentru a dezvolta...

Scopul nostru va fi să clasificăm știrea într-una dintre categorii pe baza textului.

## Reprezentarea textului

Dacă dorim să rezolvăm sarcini de procesare a limbajului natural (NLP) cu rețele neuronale, avem nevoie de o modalitate de a reprezenta textul ca tensori. Calculatoarele reprezintă deja caracterele textuale ca numere care se asociază cu fonturile afișate pe ecran, folosind codificări precum ASCII sau UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/ro/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Sursa imaginii](https://www.seobility.net/en/wiki/ASCII)

Noi, oamenii, înțelegem ce **reprezintă**, fiecare literă și cum toate caracterele se combină pentru a forma cuvintele unei propoziții. Totuși, calculatoarele nu au o astfel de înțelegere, iar rețeaua neuronală trebuie să învețe sensul în timpul antrenării.

Prin urmare, putem folosi diferite abordări pentru reprezentarea textului:

* **Reprezentarea la nivel de caracter**, când reprezentăm textul tratând fiecare caracter ca pe un număr. Având în vedere că avem *C* caractere diferite în corpusul nostru de text, cuvântul *Hello* ar fi reprezentat printr-un tensor de 5x*C* tensor. Fiecare literă ar corespunde unei coloane a tensorului în codificarea one-hot.
* **Reprezentarea la nivel de cuvânt**, în care creăm un **vocabular** cu toate cuvintele din textul nostru, apoi reprezentăm cuvintele folosind codificarea one-hot. Această abordare este întrucâtva mai bună, deoarece fiecare literă în sine nu are prea mult sens și, folosind concepte semantice de nivel superior — cuvintele —, simplificăm sarcina pentru rețeaua neuronală. Totuși, având în vedere dimensiunea mare a dicționarului, trebuie să gestionăm tensori rari de dimensiuni mari.

Indiferent de reprezentare, trebuie mai întâi să convertim textul într-o secvență de **tokeni**, fiecare token fiind un caracter, un cuvânt sau, uneori, chiar și o parte dintr-un cuvânt. Apoi, convertim tokenul într-un număr, de obicei folosind un **vocabular**, iar acest număr poate fi introdus într-o rețea neuronală folosind codificarea one-hot.

## N-grame

În limbajul natural, sensul exact al cuvintelor poate fi determinat doar în context. De exemplu, sensurile expresiilor *rețea neuronală* și *rețea de pescuit* sunt complet diferite. O modalitate de a ține cont de acest lucru este să construim modelul pe perechi de cuvinte și să considerăm perechile de cuvinte drept tokeni separați în vocabular. Astfel, propoziția *Îmi place să merg la pescuit* va fi reprezentată prin următoarea secvență de tokeni: *Îmi place*, *place să*, *să merg*, *merg la pescuit*. Problema acestei abordări este că dimensiunea dicționarului crește semnificativ, iar combinații precum *merg la pescuit* și *merg la cumpărături* sunt reprezentate prin tokeni diferiți, care nu au nicio asemănare semantică, deși au același verb.  

În unele cazuri, putem lua în considerare și folosirea tri-gramelelor — combinații de trei cuvinte. Astfel, această abordare este adesea numită **n-grame**. De asemenea, are sens să folosim n-grame împreună cu reprezentarea la nivel de caracter; în acest caz, n-gramele vor corespunde aproximativ unor silabe diferite.

## Modelul Bag-of-Words și TF/IDF

Când rezolvăm sarcini precum clasificarea textului, trebuie să putem reprezenta textul printr-un vector de dimensiune fixă, pe care îl vom folosi ca intrare pentru clasificatorul dens final. Una dintre cele mai simple modalități de a face acest lucru este să combinăm toate reprezentările individuale ale cuvintelor, de exemplu, prin adunarea lor. Dacă adunăm codificările one-hot ale fiecărui cuvânt, obținem un vector al frecvențelor, care arată de câte ori apare fiecare cuvânt în text. O astfel de reprezentare a textului se numește **modelul sacului de cuvinte** (BoW).

<img src="../../../../../translated_images/ro/bow.3811869cff59368d.webp" width="90%"/>

> Imagine realizată de autor

Modelul BoW reprezintă, în esență, cuvintele care apar într-un text și frecvența lor, ceea ce poate indica într-adevăr subiectul textului. De exemplu, un articol de știri despre politică va conține probabil cuvinte precum *președinte* și *țară*, în timp ce o publicație științifică ar putea conține termeni precum *colizor*, *descoperit*, etc. Astfel, frecvențele cuvintelor pot indica adesea conținutul textului.

Problema modelului BoW este că anumite cuvinte comune, precum *și*, *este*, etc., apar în majoritatea textelor și au cele mai mari frecvențe, mascând cuvintele cu adevărat importante. Putem reduce importanța acestor cuvinte ținând cont de frecvența cu care apar în întreaga colecție de documente. Aceasta este ideea principală din spatele TF/IDF, abordare explicată mai detaliat în caietele atașate acestei lecții.

Totuși, niciuna dintre aceste abordări nu poate ține pe deplin cont de **semantica** textului. Avem nevoie de modele de rețele neuronale mai puternice pentru a face acest lucru, pe care le vom discuta mai târziu în această secțiune.

## ✍️ Exerciții: Reprezentarea textului

Continuați să învățați folosind următoarele caiete:

* [Reprezentarea textului cu PyTorch](TextRepresentationPyTorch.ipynb)
* [Reprezentarea textului cu TensorFlow](TextRepresentationTF.ipynb)

## Concluzie

Până acum, am studiat tehnici care pot atribui ponderi în funcție de frecvență diferitelor cuvinte. Totuși, acestea nu pot reprezenta sensul sau ordinea. Așa cum a spus renumitul lingvist J. R. Firth în 1935: „Sensul complet al unui cuvânt este întotdeauna contextual, iar niciun studiu al sensului separat de context nu poate fi luat în serios.” Mai târziu, în cadrul cursului, vom învăța cum să surprindem informațiile contextuale din text folosind modelarea limbajului.

## 🚀 Provocare

Încercați și alte exerciții folosind modelul sacului de cuvinte și diferite modele de date. Vă puteți inspira din această [competiție de pe Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Recapitulare și studiu individual

Exersați-vă abilitățile folosind încorporări de text și tehnici bazate pe sacul de cuvinte pe [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Temă: Caiete](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->