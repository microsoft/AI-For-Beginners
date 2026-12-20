# Introducere în rețelele neuronale

![Rezumat ilustrat al conținutului despre rețelele neuronale introductive](../../../../translated_images/ro/ai-neuralnetworks.1c687ae40bc86e83.webp)

După cum am discutat în introducere, una dintre modalitățile de a obține inteligență este să antrenăm un **model de calculator** sau un **creier artificial**. De la mijlocul secolului al XX-lea, cercetătorii au încercat diferite modele matematice, până când, în ultimii ani, această direcție s-a dovedit a avea un succes remarcabil. Astfel de modele matematice ale creierului se numesc **rețele neuronale**.

> Uneori, rețelele neuronale se numesc *Rețele neuronale artificiale*, RNA, pentru a indica faptul că vorbim despre modele, nu despre rețele reale de neuroni.

## Învățare automată

Rețelele neuronale fac parte dintr-un domeniu mai larg numit **Învățare automată**, al cărui scop este să folosească datele pentru a antrena modele de calculator capabile să rezolve probleme. Învățarea automată reprezintă o mare parte din inteligența artificială, însă nu vom aborda învățarea automată clasică în acest curriculum.

> Vizitați curriculumul nostru separat **[Învățare automată pentru începători](http://github.com/microsoft/ml-for-beginners)** pentru a afla mai multe despre învățarea automată clasică.

În învățarea automată, presupunem că avem un set de date cu exemple **X**, și valori de ieșire corespunzătoare **Y**. Exemplele sunt adesea vectori N-dimensionali, alcătuiți din **caracteristici**, iar valorile de ieșire se numesc **etichete**.

Vom analiza cele mai frecvente două probleme de învățare automată:

* **Clasificarea**, în care trebuie să clasificăm un obiect de intrare în una sau mai multe clase.
* **Regresia**, în care trebuie să prezicem o valoare numerică pentru fiecare dintre eșantioanele de intrare.

> Când reprezentăm intrările și ieșirile ca tensori, setul de date de intrare este o matrice de dimensiunea M&times;N, unde M este numărul de eșantioane, iar N este numărul de caracteristici. Etichetele de ieșire Y formează un vector de dimensiunea M.

În acest curriculum, ne vom concentra doar asupra modelelor de rețele neuronale.

## Un model de neuron

Din biologie, știm că creierul nostru este alcătuit din celule nervoase (neuroni), fiecare dintre ele având mai multe „intrări” (dendrite) și o singură „ieșire” (axon). Atât dendritele, cât și axonii pot conduce semnale electrice, iar conexiunile dintre ei — cunoscute sub numele de sinapse — pot avea grade diferite de conductivitate, reglate de neurotransmițători.

![Modelul unui neuron](../../../../translated_images/ro/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modelul unui neuron](../../../../translated_images/ro/artneuron.1a5daa88d20ebe6f.webp)
----|----
Neuron real *([Imagine](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) de pe Wikipedia)* | Neuron artificial *(Imagine realizată de autor)*

Așadar, cel mai simplu model matematic al unui neuron conține mai multe intrări X<sub>1</sub>, ..., X<sub>N</sub> și o ieșire Y, precum și o serie de ponderi W<sub>1</sub>, ..., W<sub>N</sub>. O ieșire se calculează astfel:

<img src="../../../../translated_images/ro/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

unde f este o funcție de activare **neliniară**.

> Primele modele de neuron au fost descrise în lucrarea clasică [Un calcul logic al ideilor inerente activității nervoase](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) de Warren McCullock și Walter Pitts, în 1943. Donald Hebb a propus în cartea sa „[Organizarea comportamentului: o teorie neuropsihologică](https://books.google.com/books?id=VNetYrB8EBoC)” modul în care pot fi antrenate aceste rețele.

## În această secțiune

În această secțiune vom afla despre:
* [Perceptron](03-Perceptron/README.md), unul dintre primele modele de rețele neuronale pentru clasificarea în două clase
* [Rețele cu mai multe straturi](04-OwnFramework/README.md) cu un notebook asociat [cum să ne construim propriul cadru de lucru](04-OwnFramework/OwnFramework.ipynb)
* [Cadre de lucru pentru rețele neuronale](05-Frameworks/README.md), cu următoarele notebookuri: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) și [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Supraadaptare](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->