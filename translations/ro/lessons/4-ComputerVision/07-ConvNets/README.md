# Rețele neuronale convoluționale

Am văzut deja că rețelele neuronale se descurcă destul de bine cu imaginile și că până și un perceptron cu un singur strat poate recunoaște cifre scrise de mână din setul de date MNIST cu o precizie rezonabilă. Totuși, setul de date MNIST este foarte special, iar toate cifrele sunt centrate în imagine, ceea ce simplifică sarcina.

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/13)

În viața reală, vrem să putem recunoaște obiecte într-o imagine, indiferent de poziția lor exactă. Viziunea computerizată diferă de clasificarea generică, deoarece, atunci când încercăm să găsim un anumit obiect în imagine, parcurgem imaginea în căutarea unor **modele** specifice și a combinațiilor lor. De exemplu, atunci când căutăm o pisică, mai întâi putem căuta linii orizontale, care pot forma mustăți, iar apoi o anumită combinație de mustăți ne poate indica faptul că este, de fapt, imaginea unei pisici. Poziția relativă și prezența anumitor modele sunt importante, nu poziția lor exactă în imagine.

Pentru a extrage modele, vom folosi noțiunea de **filtre convoluționale**. relativ mică, sub forma unei matrice de filtrare **a nucleului de convoluție** , iar pentru fiecare pixel din imaginea originală calculăm media ponderată cu punctele învecinate. Putem privi acest proces ca pe o fereastră mică ce alunecă peste întreaga imagine și calculează media tuturor pixelilor în funcție de ponderile din matricea nucleului de filtrare.

![Filtru pentru muchii verticale](../../../../../translated_images/ro/filter-vert.b7148390ca0bc356.webp) | ![Filtru pentru muchii orizontale](../../../../../translated_images/ro/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Imagine de Dmitry Soshnikov

De exemplu, dacă aplicăm filtre de 3x3 pentru muchii verticale și orizontale cifrelor MNIST, putem obține evidențieri ((de ex., valori ridicate)) acolo unde există muchii verticale și orizontale în imaginea originală. Astfel, aceste două filtre pot fi folosite pentru a „căuta” muchii. În mod similar, putem concepe diferite filtre pentru a căuta alte modele de nivel inferior:

<img src="../../../../../translated_images/ro/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Imagine din [banca de filtre Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Totuși, deși putem concepe manual filtre pentru a extrage anumite modele, putem proiecta și rețeaua astfel încât să învețe automat modelele. Aceasta este una dintre ideile principale din spatele CNN-urilor.

## Idei principale din spatele CNN-urilor

Modul în care funcționează CNN-urile se bazează pe următoarele idei importante:

* Filtrele convoluționale pot extrage modele
* Putem proiecta rețeaua astfel încât filtrele să fie antrenate automat
* Putem folosi aceeași abordare pentru a găsi modele în caracteristici de nivel înalt, nu doar în imaginea originală. Astfel, extragerea caracteristicilor cu ajutorul CNN-urilor operează pe o ierarhie de caracteristici, începând cu combinații de pixeli de nivel inferior și ajungând la combinații de nivel superior ale părților imaginii.

![Extragerea ierarhică a caracteristicilor](../../../../../translated_images/ro/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Imagine din [o lucrare de Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), bazată pe [cercetarea lor](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Exerciții: Rețele neuronale convoluționale

Să continuăm să explorăm modul în care funcționează rețelele neuronale convoluționale și cum putem obține filtre antrenabile, parcurgând caietele corespunzătoare:

* [Rețele neuronale convoluționale - PyTorch](ConvNetsPyTorch.ipynb)
* [Rețele neuronale convoluționale - TensorFlow](ConvNetsTF.ipynb)

## Arhitectura piramidală

Majoritatea CNN-urilor folosite pentru procesarea imaginilor urmează așa-numita arhitectură piramidală. Primul strat convoluțional aplicat imaginilor originale are, de obicei, un număr relativ mic de filtre (8-16), care corespund unor combinații diferite de pixeli, precum liniile orizontale/și verticale ale trăsăturilor. La nivelul următor, reducem dimensiunea spațială a rețelei și mărim numărul de filtre, ceea ce corespunde unui număr mai mare de combinații posibile ale caracteristicilor simple. Cu fiecare strat, pe măsură ce ne apropiem de clasificatorul final, dimensiunile spațiale ale imaginii scad, iar numărul de filtre crește.

Ca exemplu, să analizăm arhitectura VGG-16, o rețea care a obținut o precizie de 92,7% la clasificarea top-5 pe ImageNet în 2014:

![Straturile ImageNet](../../../../../translated_images/ro/vgg-16-arch1.d901a5583b3a51ba.webp)

![Piramida ImageNet](../../../../../translated_images/ro/vgg-16-arch.64ff2137f50dd49f.webp)

> Imagine din [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Cele mai cunoscute arhitecturi CNN

[Continuă să studiezi cele mai cunoscute arhitecturi CNN](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->