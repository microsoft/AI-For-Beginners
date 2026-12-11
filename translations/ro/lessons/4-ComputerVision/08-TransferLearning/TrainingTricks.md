# Trucuri pentru antrenarea rețelelor neuronale profunde

Pe măsură ce rețelele neuronale devin mai profunde, procesul de antrenare devine din ce în ce mai dificil. O problemă majoră este așa-numita [dispariție a gradientului](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) sau [explozie a gradientului](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Această postare](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) oferă o introducere bună în aceste probleme.

Pentru a eficientiza antrenarea rețelelor profunde, există câteva tehnici care pot fi folosite.

## Menținerea valorilor într-un interval rezonabil

Pentru a face calculele numerice mai stabile, vrem să ne asigurăm că toate valorile din rețeaua neuronală se încadrează într-o scară rezonabilă, de obicei [-1..1] sau [0..1]. Nu este o cerință foarte strictă, însă natura calculelor în virgulă mobilă face ca valorile de ordine de mărime diferită să nu poată fi prelucrate împreună cu precizie. De exemplu, dacă adunăm 10<sup>-10</sup> și 10<sup>10</sup>, este probabil să obținem 10<sup>10</sup>, deoarece valoarea mai mică ar fi „convertită” la aceeași ordine de mărime ca cea mai mare, iar astfel mantisa s-ar pierde.

Majoritatea funcțiilor de activare au neliniarități în jurul valorii [-1..1], așa că este logic să scalăm toate datele de intrare la intervalul [-1..1] sau [0..1] .

## Inițializarea inițială a ponderilor

În mod ideal, vrem ca valorile să rămână în același interval după trecerea prin straturile rețelei. De aceea, este important să inițializăm ponderile astfel încât să păstrăm distribuția valorilor.

Distribuția normală **N(0,1)** nu este o idee bună, deoarece dacă avem *n* intrări, abaterea standard a ieșirii ar fi *&radic;n*, iar valorile ar putea ieși din intervalul [0..1] .

Se folosesc adesea următoarele metode de inițializare:

 * Distribuție uniformă -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garantează că pentru intrări cu medie zero și abatere standard egală cu 1, aceeași medie și/aceeași abatere standard se vor păstra
 * **N(0,&radic;2/(n_in+n_out))** -- așa-numita **inițializare Xavier** (`glorot`), care ajută la menținerea semnalelor în interval în timpul propagării înainte și înapoi

## Normalizarea pe loturi

Chiar și cu o inițializare adecvată a ponderilor, acestea pot deveni arbitrar de mari sau de mici în timpul antrenării și pot scoate semnalele din intervalul potrivit. Putem readuce semnalele în interval folosind una dintre tehnicile de **normalizare** . Există mai multe astfel de tehnici (normalizarea ponderilor, normalizarea stratului), însă cea mai folosită este normalizarea pe loturi.

Ideea **normalizării pe loturi** este să se țină cont de toate valorile din lotul mini și să se efectueze normalizarea (adică să se scadă media și să se împartă la abaterea standard) calculată pe baza acestor valori. Este implementată ca un strat al rețelei care efectuează această normalizare după aplicarea ponderilor, dar înaintea funcției de activare. Prin urmare, este probabil să obținem o acuratețe finală mai mare și o antrenare mai rapidă.

Iată [lucrarea originală](https://arxiv.org/pdf/1502.03167.pdf) despre normalizarea pe loturi, [explicația de pe Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)și [o postare de blog introductivă bună](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (și cea [în rusă](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** este o tehnică interesantă care elimină, în timpul antrenării, un anumit procent de neuroni aleși aleatoriu. Este implementată tot ca un strat, cu un singur parametru: (procentul de neuroni care trebuie eliminați, de obicei 10%-50%), iar în timpul antrenării pune la zero elemente aleatorii din vectorul de intrare, înainte de a-l transmite stratului următor.

Deși poate părea o idee ciudată, puteți vedea efectul dropout-ului asupra antrenării unui clasificator de cifre MNIST în [`Dropout.ipynb`](Dropout.ipynb) notebook. Accelerează antrenarea și ne permite să obținem o acuratețe mai mare în mai puține epoci de antrenare.

Acest efect poate fi explicat în mai multe feluri:

 * Poate fi considerat un factor de perturbare aleatorie a modelului, care scoate optimizarea dintr-un minim local
 * Poate fi considerat *o mediere implicită a modelelor*, deoarece putem spune că în timpul dropout-ului antrenăm modele ușor diferite

> *Unii spun că atunci când o persoană beată încearcă să învețe ceva, își va aminti mai bine a doua zi dimineață decât o persoană trează, deoarece un creier cu unii neuroni afectați încearcă să se adapteze mai bine pentru a înțelege sensul. Nu am verificat niciodată pe cont propriu dacă acest lucru este adevărat sau nu*

## Prevenirea supraînvățării

Unul dintre aspectele foarte importante ale învățării profunde este capacitatea de a preveni [supraînvățarea](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Deși poate fi tentant să folosim un model de rețea neuronală foarte puternic, trebuie să echilibrăm întotdeauna numărul parametrilor modelului cu numărul de exemple de antrenare.

> Asigurați-vă că înțelegeți conceptul de [supraînvățare](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) pe care l-am prezentat mai devreme!

Există mai multe metode de prevenire a supraînvățării:

 * Oprire timpurie -- monitorizarea continuă a erorii pe setul de validare și oprirea antrenării când eroarea de validare începe să crească.
 * Decădere explicită a ponderilor / Regularizare -- adăugarea unei penalizări suplimentare la funcția de pierdere pentru valorile absolute mari ale ponderilor, ceea ce împiedică modelul să obțină rezultate foarte instabile
 * Medierea modelelor -- antrenarea mai multor modele și apoi calcularea mediei rezultatelor. Aceasta ajută la minimizarea varianței.
 * Dropout (Mediere implicită a modelelor)

## Optimizatori / Algoritmi de antrenare

Un alt aspect important al antrenării este alegerea unui algoritm de antrenare potrivit. Deși metoda clasică a **coborârii gradientului** este o alegere rezonabilă, uneori poate fi prea lentă sau poate duce la alte probleme.

În învățarea profundă folosim **coborârea stocastică a gradientului** (SGD), adică o metodă de coborâre a gradientului aplicată pe loturi mini selectate aleatoriu din setul de antrenare. Ponderile sunt ajustate folosind formula:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Impuls

În **SGD cu impuls**, păstrăm o parte din gradientul pașilor anteriori. Este similar cu deplasarea prin inerție: dacă primim o lovitură într-o direcție diferită, traiectoria nu se schimbă imediat, ci păstrează o parte din mișcarea inițială. Aici introducem un alt vector v pentru a reprezenta *viteza*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Aici, parametrul &gamma; indică măsura în care ținem cont de inerție: &gamma;=0 corespunde metodei clasice SGD; &gamma;=1 este o ecuație pură a mișcării.

### Adam, Adagrad etc.

Deoarece în fiecare strat înmulțim semnalele cu o matrice W<sub>i</sub>, în funcție de ||W<sub>i</sub>||, gradientul poate fie să se diminueze și să se apropie de 0, fie să crească fără limită. Aceasta este esența problemei gradientului exploziv sau a gradientului/dispar. gradientului.

Una dintre soluțiile la această problemă este să folosim în ecuație doar direcția gradientului și să ignorăm valoarea absolută, adică

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), unde ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Acest algoritm se numește **Adagrad**. Alți algoritmi care folosesc aceeași idee: **RMSProp**, **Adam**

> **Adam** este considerat un algoritm foarte eficient pentru multe aplicații, așa că, dacă nu sunteți siguri pe care să-l folosiți, alegeți Adam.

### Decuparea gradientului

Decuparea gradientului extinde ideea de mai sus. Când ||&nabla;&lagran;|| &le; &theta;, folosim gradientul original la optimizarea ponderilor, iar când ||&nabla;&lagran;|| > &theta; — împărțim gradientul la norma sa. Aici, &theta; este un parametru; în majoritatea cazurilor putem alege &theta;=1 sau &theta;=10.

### Reducerea ratei de învățare

Succesul antrenării depinde adesea de parametrul ratei de învățare &eta;. Este logic să presupunem că valori mai mari ale &eta; duc la o antrenare mai rapidă, ceea ce ne dorim de obicei la începutul antrenării, iar valori mai mici ale &eta; ne permit să ajustăm fin rețeaua. Prin urmare, în majoritatea cazurilor vrem să reducem &eta; pe parcursul antrenării.

Acest lucru se poate face înmulțind &eta; cu un anumit număr (de exemplu, 0.98) după fiecare epocă de antrenare sau folosind un **program mai complex de ajustare a ratei de învățare**.

## Arhitecturi diferite de rețele

Alegerea arhitecturii potrivite pentru problema dvs. poate fi dificilă. În mod normal, am alege o arhitectură despre care s-a demonstrat că funcționează pentru sarcina noastră specifică (sau pentru una similară). Iată o [prezentare generală bună](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) a arhitecturilor rețelelor neuronale pentru viziune computerizată.

> Este important să alegem o arhitectură suficient de puternică pentru numărul de exemple de antrenare disponibile. Alegerea unui model prea puternic poate duce la [supraînvățare](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

O altă opțiune bună ar fi să folosim o arhitectură care se adaptează automat la complexitatea necesară. Într-o anumită măsură, arhitecturile **ResNet** și **Inception** se adaptează singure. [Mai multe despre arhitecturile pentru viziune computerizată](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->