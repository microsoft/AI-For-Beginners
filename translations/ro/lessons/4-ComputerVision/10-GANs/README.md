# Rețele adversariale generative

În secțiunea anterioară, am învățat despre **modele generative**: modele care pot genera imagini noi, similare celor din setul de date de antrenament. VAE a fost un bun exemplu de model generativ.

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Totuși, dacă încercăm să generăm ceva cu adevărat semnificativ, precum o pictură la o rezoluție rezonabilă, cu VAE, vom observa că antrenarea nu converge bine. Pentru acest caz de utilizare, ar trebui să învățăm despre o altă arhitectură concepută special pentru modelele generative - **Rețele adversariale generative**, sau GAN-uri.

Ideea principală a unui GAN este să aibă două rețele neuronale care sunt antrenate una împotriva celeilalte:

<img src="../../../../../translated_images/ro/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Imagine de [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Un mic vocabular:
> * **Generatorul** este o rețea care primește un vector aleatoriu și produce imaginea ca rezultat
> * **Discriminatorul** este o rețea care primește o imagine și ar trebui să spună dacă este o imagine reală (din setul de date de antrenament), sau dacă a fost generată de un generator. Este, în esență, un clasificator de imagini.

### Discriminatorul

Arhitectura discriminatorului nu diferă de cea a unei rețele obișnuite de clasificare a imaginilor. În cel mai simplu caz, poate fi un clasificator complet conectat, dar cel mai probabil va fi o [rețea convoluțională](../07-ConvNets/README.md).

> ✅ Un GAN bazat pe rețele convoluționale se numește [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Un discriminator CNN constă din următoarele straturi: mai multe convoluții + operații de pooling (cu dimensiunea spațială în scădere) și unul sau mai multe straturi complet conectate pentru a obține un „vector de caracteristici”, urmate de clasificatorul binar final.

> ✅ În acest context, „pooling” este o tehnică prin care se reduce dimensiunea imaginii. „Straturile de pooling reduc dimensiunile datelor combinând ieșirile grupurilor de neuroni dintr-un strat într-un singur neuron din stratul următor.” - [sursa](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generatorul

Un generator este puțin mai complicat. Îl poți considera un discriminator inversat. Pornind de la un vector latent (în locul unui vector de caracteristici), acesta are un strat complet conectat pentru a-l transforma în dimensiunea necesară/și forma necesară, urmat de deconvoluții + mărirea dimensiunii. Acest lucru este similar cu *decodorul* din [autoencoder](../09-Autoencoders/README.md).

> ✅ Deoarece stratul convoluțional este implementat ca un filtru liniar care parcurge imaginea, deconvoluția este, în esență, similară convoluției și poate fi implementată folosind aceeași logică a stratului.

<img src="../../../../../translated_images/ro/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Imagine de [Dmitry Soshnikov](http://soshnikov.com)

### Antrenarea GAN-ului

GAN-urile sunt numite **adversariale** deoarece există o competiție constantă între generator și discriminator. În timpul acestei competiții, atât generatorul, cât și discriminatorul se îmbunătățesc, iar rețeaua învață astfel să producă imagini din ce în ce mai bune.

Antrenarea are loc în două etape:

* **Antrenarea discriminatorului**. Această sarcină este destul de simplă: generăm un lot de imagini cu ajutorul generatorului, le etichetăm cu 0, care indică o imagine falsă, și luăm un lot de imagini din setul de date de intrare (cu eticheta 1, imagine reală). Obținem o anumită *pierdere a discriminatorului*, și efectuăm propagarea înapoi.
* **Antrenarea generatorului**. Aceasta este puțin mai complicată, deoarece nu cunoaștem direct rezultatul așteptat pentru generator. Luăm întreaga rețea GAN, formată dintr-un generator urmat de un discriminator, o alimentăm cu vectori aleatorii și ne așteptăm ca rezultatul să fie 1 (corespunzător imaginilor reale). Apoi înghețăm parametrii discriminatorului (nu vrem să fie antrenat în această etapă), și efectuăm propagarea înapoi.

În timpul acestui proces, pierderile generatorului și discriminatorului nu scad semnificativ. În situația ideală, acestea ar trebui să oscileze, reflectând îmbunătățirea performanței ambelor rețele.

## ✍️ Exerciții: GAN-uri

* [Notebook GAN în TensorFlow/Keras](GANTF.ipynb)
* [Notebook GAN în PyTorch](GANPyTorch.ipynb)

### Probleme legate de antrenarea GAN-urilor

Se știe că GAN-urile sunt deosebit de dificil de antrenat. Iată câteva probleme:

* **Colapsul modurilor**. Generatorul produce o varietate restrânsă de imagini care pot păcăli discriminatorul, în loc să surprindă diversitatea datelor de antrenament.
* **Sensibilitate la hiperparametri**. Adesea, se poate observa că un GAN nu converge deloc, apoi o scădere bruscă a ratei de învățare duce la convergență.
* Menținerea unui **echilibru** între generator și discriminator. În multe cazuri, pierderea discriminatorului poate scădea rapid la zero, ceea ce face ca generatorul să nu mai poată fi antrenat. Pentru a depăși această problemă, putem încerca să setăm rate de învățare diferite pentru generator și discriminator sau să sărim peste antrenarea discriminatorului dacă pierderea este deja prea mică.
* Antrenarea pentru **rezoluție înaltă**. Reflectând aceeași problemă ca în cazul autoencoderelor, această problemă apare deoarece reconstruirea prea multor straturi ale rețelei convoluționale duce la artefacte. Această problemă se rezolvă de obicei prin așa-numita **creștere progresivă**, în care mai întâi se antrenează câteva straturi pe imagini cu rezoluție mică, apoi straturile sunt „deblocate” sau adăugate. O altă soluție ar fi adăugarea unor conexiuni suplimentare între straturi și antrenarea simultană la mai multe rezoluții — consultați această [lucrare despre Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) pentru detalii.

## Transferul de stil

GAN-urile sunt o modalitate excelentă de a genera imagini artistice. O altă tehnică interesantă este așa-numitul **transfer de stil**, care preia o **imagine de conținut**, și o redesenează într-un stil diferit, aplicând filtre dintr-o **imagine de stil**. 

Funcționează astfel:
* Începem cu o imagine cu zgomot aleatoriu (sau cu o imagine de conținut, dar pentru a înțelege mai ușor, este mai simplu să pornim de la zgomot aleatoriu)
* Scopul nostru este să creăm o imagine care să fie apropiată atât de imaginea de conținut, cât și de cea de stil. Acest lucru se determină cu ajutorul a două funcții de pierdere:
   - **Pierderea de conținut** se calculează pe baza caracteristicilor extrase de CNN, la anumite straturi, din imaginea curentă și din imaginea de conținut
   - **Pierderea de stil** se calculează între imaginea curentă și imaginea de stil într-un mod ingenios, folosind matrici Gram (mai multe detalii în [notebook-ul exemplu](StyleTransfer.ipynb))
* Pentru a face imaginea mai uniformă și a elimina zgomotul, introducem și **Pierderea de variație**, care calculează distanța medie dintre pixelii învecinați
* Bucla principală de optimizare ajustează imaginea curentă folosind coborârea gradientului (sau un alt algoritm de optimizare) pentru a minimiza pierderea totală, care este o sumă ponderată a tuturor celor trei pierderi. 

## ✍️ Exemplu: [Transfer de stil](StyleTransfer.ipynb)

## O abordare modernă: modele de imagini găzduite

Astăzi, mulți generatori și editori de imagini se bazează pe modele de difuzie, nu pe GAN-uri. Un model de difuzie pornește de la zgomot aleatoriu și îl elimină pas cu pas, ghidat de un prompt text. Dacă vrei să încerci un astfel de model găzduit, [laboratorul de modele de imagini MAI](../X1-MAIVision/README.md) opțional arată cum să generezi și să editezi imagini. Este nevoie de un cont Azure, costă bani pentru fiecare imagine și a fost testat live pe un model la 2026-12-11. Nu înlocuiește această lecție: aici înveți cum se antrenează un generator și un discriminator unul împotriva celuilalt.

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Concluzie

În această lecție, ai învățat despre GAN-uri și cum să le antrenezi. Ai aflat, de asemenea, despre provocările speciale cu care se poate confrunta acest tip de rețea neuronală și despre câteva strategii pentru a le depăși.

## 🚀 Provocare

Parcurge [notebook-ul de transfer de stil](StyleTransfer.ipynb) folosind propriile imagini.

## Recapitulare și studiu individual

Pentru referință, citește mai multe despre GAN-uri în aceste resurse:

* Marco Pasini, [10 lecții învățate după un an de antrenare a GAN-urilor](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), o *de facto* arhitectură GAN de luat în considerare
* [Crearea artei generative folosind GAN-uri în Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Temă

Reia unul dintre cele două notebook-uri asociate acestei lecții și reantrenează GAN-ul folosind propriile imagini. Ce poți crea?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->