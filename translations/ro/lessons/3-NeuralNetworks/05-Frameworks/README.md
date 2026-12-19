# Frameworkuri pentru rețele neuronale

Așa cum am aflat deja, pentru a putea antrena eficient rețele neuronale, trebuie să facem două lucruri:

* Să operăm asupra tensorilor, de exemplu să-i înmulțim, să-i adunăm și să calculăm anumite funcții, precum sigmoid sau softmax
* Să calculăm gradienții tuturor expresiilor, pentru a putea efectua optimizarea prin gradient descent

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Deși biblioteca `numpy` poate face prima parte, avem nevoie de un mecanism pentru a calcula gradienții. În [cadrul nostru](../04-OwnFramework/OwnFramework.ipynb) pe care l-am dezvoltat în secțiunea anterioară, a trebuit să programăm manual toate funcțiile derivate în interiorul `backward` metodei, care execută backpropagation. În mod ideal, un framework ar trebui să ne ofere posibilitatea de a calcula gradienții pentru *orice expresie* pe care o putem defini.

Un alt aspect important este posibilitatea de a efectua calcule pe GPU sau pe orice altă unitate de calcul specializată, cum ar fi [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Antrenarea rețelelor neuronale profunde necesită *multe* calcule, iar posibilitatea de a le paraleliza pe GPU-uri este foarte importantă.

> ✅ A **paraleliza** o operație înseamnă a executa simultan părți independente, de exemplu pe mai multe unități de procesare dintr-un GPU sau pe mai multe dispozitive.

Două frameworkuri pentru rețele neuronale utilizate pe scară largă sunt [TensorFlow](https://www.tensorflow.org/) și [PyTorch](https://pytorch.org/). Ambele oferă operații cu tensori și diferențiere automată. [Keras](https://keras.io/keras_3/) oferă API-uri de nivel superior pentru construirea și antrenarea modelelor; Keras 3 poate folosi TensorFlow, PyTorch sau JAX ca backend. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) oferă instrumente de antrenare de nivel superior pentru PyTorch.

API de nivel inferior | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API de nivel superior| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 poate rula și pe PyTorch sau JAX, așadar acest tabel prezintă asocierea obișnuită, nu singura posibilă.

**API-urile de nivel inferior** din ambele frameworkuri vă permit să construiți așa-numitele **grafuri de calcul**. Acest graf definește modul de calculare a rezultatului (de obicei, funcția de pierdere) pentru parametrii de intrare dați și poate fi trimis spre calcul pe GPU, dacă acesta este disponibil. Există funcții care diferențiază acest graf de calcul și calculează gradienții, ce pot fi apoi folosiți pentru optimizarea parametrilor modelului.

**API-urile de nivel superior** fac mai ușoară construirea și antrenarea rețelelor neuronale. Un model simplu poate fi o succesiune de straturi, în timp ce modelele mai complexe pot avea ramificații sau straturi partajate. Keras oferă o `fit` metodă; alte biblioteci își pot organiza interfețele de antrenare în mod diferit.

API-ul de nivel superior vă permite să construiți foarte rapid rețele neuronale obișnuite, fără să vă preocupați de numeroase detalii. În același timp, API-ul de nivel inferior oferă mult mai mult control asupra procesului de antrenare și, prin urmare, este folosit frecvent în cercetare, când lucrați cu arhitecturi noi de rețele neuronale.

Este important să înțelegeți și că puteți folosi ambele API-uri împreună. De exemplu, vă puteți dezvolta propria arhitectură de strat de rețea folosind API-ul de nivel inferior și apoi o puteți utiliza într-o rețea mai amplă, construită și antrenată cu API-ul de nivel superior. Sau puteți defini o rețea cu API-ul de nivel superior ca o succesiune de straturi și apoi puteți folosi propria buclă de antrenare de nivel inferior pentru a efectua optimizarea. Ambele API-uri folosesc aceleași concepte fundamentale și sunt concepute să funcționeze bine împreună.

## Învățare

În acest curs, oferim cea mai mare parte a conținutului atât pentru PyTorch, cât și pentru TensorFlow. Puteți alege frameworkul preferat și parcurge doar caietele corespunzătoare. Dacă nu sunteți sigur ce framework să alegeți, citiți câteva discuții de pe internet despre **PyTorch versus TensorFlow**. Puteți, de asemenea, să explorați ambele frameworkuri pentru a le înțelege mai bine.

Acolo unde este posibil, vom folosi API-uri de nivel superior pentru simplitate. Totuși, considerăm important să înțelegeți cum funcționează rețelele neuronale de la bază, așa că la început vom lucra cu API-ul de nivel inferior și cu tensorii. Dacă însă vreți să începeți rapid și nu doriți să petreceți mult timp învățând aceste detalii, le puteți omite și puteți trece direct la caietele despre API-ul de nivel superior.

## ✍️ Exerciții: frameworkuri

Continuați să învățați folosind următoarele caiete:

API de nivel inferior | [Caiet TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API de nivel superior| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

După ce stăpâniți frameworkurile, să recapitulăm conceptul de supraînvățare.

# Supraînvățare

Supraînvățarea este un concept extrem de important în învățarea automată și este foarte important să-l înțelegem corect!

Să analizăm următoarea problemă de aproximare a 5 puncte (reprezentate de `x` în graficele de mai jos):

![liniar](../../../../../translated_images/ro/overfit1.f24b71c6f652e59e.webp) | ![supraînvățat](../../../../../translated_images/ro/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Model liniar, 2 parametri** | **Model neliniar, 7 parametri**
Eroare de antrenare = 5,3 | Eroare de antrenare = 0
Eroare de validare = 5,1 | Eroare de validare = 20

* În stânga, vedem o aproximare bună, printr-o linie dreaptă. Deoarece numărul de parametri este adecvat, modelul surprinde corect distribuția punctelor.
* În dreapta, modelul este prea puternic. Deoarece avem doar 5 puncte, iar modelul are 7 parametri, acesta se poate ajusta astfel încât să treacă prin toate punctele, reducând eroarea de antrenare la 0. Totuși, acest lucru împiedică modelul să înțeleagă tiparul corect din date, astfel că eroarea de validare este foarte mare.

Este foarte important să găsim echilibrul potrivit între complexitatea modelului (numărul de parametri) și numărul de exemple de antrenare.

## De ce apare supraînvățarea

  * Date de antrenare insuficiente
  * Model prea puternic
  * Prea mult zgomot în datele de intrare

## Cum să detectăm supraînvățarea

După cum puteți vedea în graficul de mai sus, supraînvățarea poate fi detectată printr-o eroare de antrenare foarte mică și o eroare de validare mare. În mod normal, în timpul antrenării, vom vedea că atât eroarea de antrenare, cât și cea de validare încep să scadă, iar apoi, la un moment dat, eroarea de validare s-ar putea opri din scădere și ar putea începe să crească. Acesta este un semn de supraînvățare și un indiciu că ar trebui probabil să oprim antrenarea în acel moment (sau cel puțin să salvăm o copie a modelului).

![supraînvățare](../../../../../translated_images/ro/Overfitting.408ad91cd90b4371.webp)

## Cum să prevenim supraînvățarea

Dacă observați că apare supraînvățarea, puteți face unul dintre următoarele lucruri:

 * Măriți cantitatea de date de antrenare
 * Reduceți complexitatea modelului
 * Folosiți o [tehnică de regularizare](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), precum [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), pe care o vom analiza mai târziu.

## Supraînvățarea și compromisul bias-varianță

Supraînvățarea este, de fapt, un caz particular al unei probleme statistice mai generale, numită [compromisul bias-varianță](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Dacă analizăm posibilele surse de eroare ale modelului nostru, putem distinge două tipuri de erori:

* **Erorile de bias** sunt cauzate de incapacitatea algoritmului nostru de a surprinde corect relația dintre datele de antrenare. Acestea pot apărea deoarece modelul nostru nu este suficient de puternic (**subînvățare**).
* **Erorile de varianță**, sunt cauzate de modelul care aproximează zgomotul din datele de intrare în locul unei relații semnificative (**supraînvățare**).

În termenii compromisului bias-varianță, un model cu varianță mare se potrivește zgomotului din datele de antrenare, astfel încât eroarea de antrenare poate continua să scadă, în timp ce eroarea de validare începe să crească. **Oprirea timpurie** înseamnă încheierea antrenării atunci când eroarea de validare nu se mai îmbunătățește. Regularizarea este o altă modalitate de a reduce supraînvățarea. Niciuna dintre aceste metode nu garantează că modelul se va generaliza bine.

## Concluzie

În această lecție, ați învățat despre diferențele dintre diversele API-uri ale celor mai populare două frameworkuri de inteligență artificială, TensorFlow și PyTorch. În plus, ați învățat despre un subiect foarte important: supraînvățarea.

## 🚀 Provocare

În caietele anexate, veți găsi „sarcini” la final; parcurgeți caietele și rezolvați sarcinile.

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Recapitulare și studiu individual

Documentați-vă despre următoarele subiecte:

- TensorFlow
- PyTorch
- Supraînvățare

Puneți-vă următoarele întrebări:

- Care este diferența dintre TensorFlow și PyTorch?
- Care este diferența dintre supraînvățare și subînvățare?

## [Temă](lab/README.md)

În această lucrare practică, vi se cere să rezolvați două probleme de clasificare folosind rețele complet conectate cu unul și mai multe straturi, în PyTorch sau TensorFlow.

* [Instrucțiuni](lab/README.md)
* [Caiet](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->