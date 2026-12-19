# Autoencodere

Atunci când antrenăm CNN-uri, una dintre probleme este că avem nevoie de multe date etichetate. În cazul clasificării imaginilor, trebuie să împărțim imaginile în clase diferite, ceea ce presupune muncă manuală.

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/17)

date brute (fără etichete) pentru antrenarea extractorilor de caracteristici CNN, ceea ce se numește **învățare auto-supervizată**. În loc de etichete, vom folosi imaginile de antrenare atât ca intrări, cât și ca ieșiri ale rețelei. Ideea principală a unui **autoencoder** este să avem o **rețea de codificare** care transformă imaginea de intrare într-un **spațiu latent** (care, de obicei, este doar un vector de dimensiuni mai mici), apoi **rețeaua de decodificare**, al cărei scop este să reconstruiască imaginea originală.

> ✅ Un [autoencoder](https://wikipedia.org/wiki/Autoencoder) este „un tip de rețea neuronală artificială folosită pentru a învăța codificări eficiente ale datelor neetichetate.”

Deoarece antrenăm un autoencoder să surprindă cât mai multă informație din imaginea originală pentru o reconstrucție precisă, rețeaua încearcă să găsească cea mai bună **reprezentare încorporată** a imaginilor de intrare pentru a le surprinde semnificația.л.

![Diagramă a unui autoencoder](../../../../../translated_images/ro/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Imagine preluată de pe [blogul Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Scenarii de utilizare a autoencoderelelor

Deși reconstruirea imaginilor originale nu pare utilă în sine, există câteva scenarii în care autoencoderele sunt deosebit de utile:

* **Reducerea dimensionalității imaginilor pentru vizualizare** sau **antrenarea reprezentărilor încorporate ale imaginilor**. De obicei, autoencoderele oferă rezultate mai bune decât PCA, deoarece țin cont de natura spațială a imaginilor și de caracteristicile ierarhice.
* **Eliminarea zgomotului**, adică eliminarea zgomotului din imagine. Deoarece zgomotul conține multă informație inutilă, autoencoderul nu o poate încorpora pe toată într-un spațiu latent relativ mic și, prin urmare, surprinde doar părțile importante ale imaginii. La antrenarea modelelor de eliminare a zgomotului, pornim de la imagini originale și folosim imagini cu zgomot adăugat artificial ca intrare pentru autoencoder.
* **Super-rezoluție**, creșterea rezoluției imaginii. Pornim de la imagini de înaltă rezoluție și folosim imaginea cu rezoluție mai mică drept intrare pentru autoencoder.
* **Modele generative**. După ce antrenăm autoencoderul, partea de decodificare poate fi folosită pentru a crea obiecte noi pornind de la vectori latenți aleatori.

## Autoencodere variaționale (VAE)

Autoencoderele tradiționale reduc într-un fel dimensionalitatea datelor de intrare, identificând caracteristicile importante ale imaginilor de intrare. Totuși, vectorii latenți adesea nu au prea mult sens. Cu alte cuvinte, dacă luăm ca exemplu setul de date MNIST, nu este ușor să determinăm ce cifre corespund diferiților vectori latenți, deoarece vectorii latenți apropiați nu corespund neapărat acelorași cifre.

Pe de altă parte, pentru a antrena *generative* modele, este mai bine să înțelegem într-o anumită măsură spațiul latent. Această idee ne conduce la **autoencoderul variațional** (VAE).

VAE este autoencoderul care învață să prezică o *distribuție statistică* a parametrilor latenți, numită **distribuție latentă**. De exemplu, poate dorim ca vectorii latenți să aibă o distribuție normală cu o medie z<sub>mean</sub> și o abatere standard z<sub>sigma</sub> (atât media, cât și abaterea standard sunt vectori cu o anumită dimensionalitate d). Codificatorul din VAE învață să prezică acești parametri, apoi decodificatorul ia un vector aleatoriu din această distribuție pentru a reconstrui obiectul.

Pe scurt:

 * Din vectorul de intrare, prezicem `z_mean` și `z_log_sigma` (în loc să prezicem abaterea standard propriu-zisă, îi prezicem logaritmul)
 * Eșantionăm un vector `sample` din distribuția N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * Decodificatorul încearcă să decodifice imaginea originală folosind `sample` ca vector de intrare

 <img src="../../../../../translated_images/ro/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Imagine preluată din [această postare de blog](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) de Isaak Dykeman

Autoencoderele variaționale folosesc o funcție de pierdere complexă, alcătuită din două părți:

* **Pierderea de reconstrucție** este funcția de pierdere care indică cât de apropiată este o imagine reconstruită de imaginea țintă (poate fi eroarea medie pătratică (Mean Squared Error, MSE)). Este aceeași funcție de pierdere ca în cazul autoencoderelelor obișnuite.
* **Pierderea KL**, care asigură că distribuțiile variabilelor latente rămân apropiate de distribuția normală. Se bazează pe noțiunea de [divergență Kullback-Leibler](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) - o măsură pentru estimarea gradului de asemănare dintre două distribuții statistice.

Un avantaj important al VAE-urilor este că ne permit să generăm imagini noi relativ ușor, deoarece știm din ce distribuție să eșantionăm vectorii latenți. De exemplu, dacă antrenăm un VAE cu un vector latent 2D pe MNIST, putem apoi varia componentele vectorului latent pentru a obține cifre diferite:

<img alt="vaemnist" src="../../../../../translated_images/ro/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Imagine de [Dmitry Soshnikov](http://soshnikov.com)

Observați cum imaginile se contopesc unele cu altele pe măsură ce începem să obținem vectori latenți din diferite regiuni ale spațiului parametrilor latenți. Putem vizualiza acest spațiu și în 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/ro/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Imagine de [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Exerciții: Autoencodere

Aflați mai multe despre autoencodere în următoarele notebookuri:

* [Autoencodere în TensorFlow](AutoencodersTF.ipynb)
* [Autoencodere în PyTorch](AutoEncodersPyTorch.ipynb)

Secțiunea despre VAE din notebookul TensorFlow folosește API-uri vechi pentru modul grafic și nu este compatibilă cu Keras 3. Pentru o implementare actuală, folosiți [exemplul VAE din Keras](https://keras.io/examples/generative/vae/).

## Proprietățile autoencoderelelor

* **Specifice datelor** - funcționează bine doar cu tipul de imagini pe care au fost antrenate. De exemplu, dacă antrenăm o rețea de super-rezoluție pe imagini cu flori, aceasta nu va funcționa bine pe portrete. Acest lucru se întâmplă deoarece rețeaua poate produce o imagine cu rezoluție mai mare folosind detaliile fine din caracteristicile învățate din setul de date de antrenare.
* **Cu pierderi** - imaginea reconstruită nu este identică cu imaginea originală. Natura pierderii este definită de *funcția de pierdere* folosită în timpul antrenării
* Funcționează cu **date neetichetate**

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Concluzie

În această lecție, ați aflat despre diferitele tipuri de autoencodere disponibile cercetătorilor din domeniul IA. Ați învățat cum să le construiți și cum să le folosiți pentru a reconstrui imagini. De asemenea, ați învățat despre VAE și despre cum să îl folosiți pentru a genera imagini noi.

## 🚀 Provocare

În această lecție, ați învățat cum să folosiți autoencoderele pentru imagini. Însă acestea pot fi folosite și pentru muzică! Descoperiți proiectul Magenta [MusicVAE](https://magenta.tensorflow.org/music-vae) , care folosește autoencodere pentru a învăța să reconstruiască muzica. Faceți câteva [experimente](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) cu această bibliotecă pentru a vedea ce puteți crea.

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Recapitulare și studiu individual

Pentru referință, citiți mai multe despre autoencodere în aceste resurse:

* [Construirea autoencoderelelor în Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Articol de blog pe NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Autoencoderele variaționale, explicate](https://kvfrans.com/variational-autoencoders-explained/)
* [Autoencodere variaționale condiționale](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Temă

La sfârșitul [acestui notebook cu TensorFlow](AutoencodersTF.ipynb), veți găsi o „sarcină” — folosiți-o ca temă.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->