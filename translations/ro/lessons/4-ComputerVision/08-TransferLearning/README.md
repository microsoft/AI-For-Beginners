# Rețele preantrenate și învățare prin transfer

Antrenarea CNN-urilor poate dura mult timp și necesită o cantitate mare de date. Totuși, o mare parte din timp este dedicată învățării celor mai potriviți filtre de nivel scăzut pe care o rețea le poate folosi pentru a extrage tipare din imagini. Se pune firesc întrebarea: putem folosi o rețea neuronală antrenată pe un set de date și o putem adapta pentru a clasifica imagini diferite, fără să fie nevoie de un proces complet de antrenare?

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Această abordare se numește **învățare prin transfer**, deoarece transferăm anumite cunoștințe de la un model de rețea neuronală la altul. În învățarea prin transfer, pornim de obicei de la un model preantrenat, care a fost antrenat pe un set mare de date cu imagini, precum **ImageNet**. Aceste modele pot deja să extragă bine diferite caracteristici din imagini generice și, în multe cazuri, simpla construire a unui clasificator peste caracteristicile extrase poate da rezultate bune.

> ✅ Învățarea prin transfer este un termen întâlnit și în alte domenii academice, precum educația. Se referă la procesul de preluare a cunoștințelor dintr-un domeniu și aplicarea lor în altul.

## Modele preantrenate ca extractoare de caracteristici

Rețelele convoluționale despre care am discutat în secțiunea anterioară conțineau mai multe straturi, fiecare dintre ele fiind conceput să extragă anumite caracteristici din imagine, începând cu combinații de pixeli de nivel scăzut (precum linii orizontale/linii verticale sau trăsături)și ajungând la combinații de caracteristici de nivel superior, corespunzătoare unor elemente precum un ochi sau o flacără. Dacă antrenăm un CNN pe un set suficient de mare de imagini generice și diverse, rețeaua ar trebui să învețe să extragă aceste caracteristici comune.

Atât Keras, cât și PyTorch conțin funcții care permit încărcarea cu ușurință a ponderilor preantrenate pentru anumite arhitecturi uzuale, majoritatea fiind antrenate pe imagini din ImageNet. Cele mai des folosite sunt descrise pe pagina [Arhitecturi CNN](../07-ConvNets/CNN_Architectures.md) din lecția anterioară. În special, ai putea lua în considerare utilizarea unuia dintre următoarele modele:

* **VGG-16/VGG-19** sunt modele relativ simple, care oferă totuși o precizie bună, așa că reprezintă un prim experiment potrivit pentru a vedea cum funcționează învățarea prin transfer. Totuși, sunt mari (ponderile VGG-16 au aproximativ 500 MB), așa că, în proiectele reale, modelele mai noi, precum ResNet, oferă adesea o precizie mai bună raportată la dimensiune.
* **ResNet** este o familie de modele propusă de Microsoft Research în 2015. Acestea au mai multe straturi decât VGG, dar sunt de obicei mai precise și necesită mai puțini parametri.
* **MobileNet** este o familie de modele de dimensiuni reduse, potrivite pentru dispozitive mobile. Folosește-le dacă ai resurse limitate și poți sacrifica puțin din precizie.

Iată câteva caracteristici extrase de rețeaua VGG-16 din imaginea unei pisici:

![Caracteristici extrase de VGG-16](../../../../../translated_images/ro/features.6291f9c7ba3a0b95.webp)

## Setul de date Pisici vs. Câini

În acest exemplu, vom folosi un set de date cu [pisici și câini](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), foarte apropiat de un scenariu real de clasificare a imaginilor.

## ✍️ Exercițiu: Învățare prin transfer

Să vedem învățarea prin transfer în acțiune în caietele corespunzătoare:

* [Învățare prin transfer - PyTorch](TransferLearningPyTorch.ipynb)
* [Învățare prin transfer - TensorFlow](TransferLearningTF.ipynb)

## Vizualizarea unei pisici adversariale

Rețeaua neuronală preantrenată conține diferite tipare în *creierul său*, inclusiv noțiuni despre o **pisică ideală** (precum și despre un câine ideal, o zebră ideală etc.). Ar fi interesant să **vizualizăm această imagine**. Totuși, acest lucru nu este simplu, deoarece tiparele sunt răspândite în toate ponderile rețelei și sunt, de asemenea, organizate într-o structură ierarhică.

O abordare posibilă este să pornim de la o imagine aleatorie și apoi să încercăm să folosim tehnica de **optimizare prin coborârea gradientului** pentru a ajusta imaginea astfel încât rețeaua să înceapă să creadă că este o pisică. 

![Bucla de optimizare a imaginii](../../../../../translated_images/ro/ideal-cat-loop.999fbb8ff306e044.webp)

Totuși, dacă facem acest lucru, vom obține ceva foarte asemănător cu zgomotul aleatoriu. Motivul este că *există multe modalități de a determina rețeaua să creadă că imaginea de intrare este o pisică*, inclusiv unele care nu au sens din punct de vedere vizual. Deși aceste imagini conțin multe tipare tipice unei pisici, nimic nu le constrânge să fie distincte vizual.

Pentru a îmbunătăți rezultatul, putem adăuga un alt termen la funcția de pierdere, numit **pierdere de variație**. Este o metrică ce arată cât de asemănători sunt pixelii vecini ai imaginii. Minimizarea pierderii de variație netezește imaginea și elimină zgomotul, dezvăluind astfel tipare mai plăcute vizual. Iată un exemplu de astfel de imagini „ideale”, clasificate cu probabilitate mare drept pisică și zebră:

![Pisică ideală](../../../../../translated_images/ro/ideal-cat.203dd4597643d6b0.webp) | ![Zebră ideală](../../../../../translated_images/ro/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Pisică ideală* | *Zebră ideală*

O abordare similară poate fi folosită pentru a efectua așa-numitele **atacuri adversariale** asupra unei rețele neuronale. Să presupunem că vrem să păcălim o rețea neuronală și să facem un câine să pară o pisică. Dacă luăm imaginea unui câine, pe care rețeaua îl recunoaște drept câine, o putem modifica puțin folosind optimizarea prin coborârea gradientului, până când rețeaua începe să o clasifice drept pisică:

![Imaginea unui câine](../../../../../translated_images/ro/original-dog.8f68a67d2fe0911f.webp) | ![Imaginea unui câine clasificată drept pisică](../../../../../translated_images/ro/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Imaginea originală a unui câine* | *Imaginea unui câine clasificată drept pisică*

Vezi codul pentru reproducerea rezultatelor de mai sus în următorul caiet:

* [Pisică ideală și adversarială - TensorFlow](AdversarialCat_TF.ipynb)
## Concluzie

Folosind învățarea prin transfer, poți construi rapid un clasificator pentru o sarcină personalizată de clasificare a obiectelor și poți obține o precizie ridicată. Se poate observa că sarcinile mai complexe pe care le rezolvăm acum necesită mai multă putere de calcul și nu pot fi rezolvate cu ușurință pe CPU. În următoarea unitate, vom încerca o implementare mai ușoară pentru a antrena același model folosind mai puține resurse de calcul, cu o precizie doar puțin mai scăzută.

## 🚀 Provocare

În caietele aferente, la final există note despre faptul că învățarea prin transfer funcționează cel mai bine cu date de antrenare oarecum similare (de exemplu, un nou tip de animal). Experimentează cu tipuri de imagini complet noi pentru a vedea cât de bine sau de slab funcționează modelele tale de învățare prin transfer.

## [Test de după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Recapitulare și studiu individual

Citește [TrainingTricks.md](TrainingTricks.md) pentru a-ți aprofunda cunoștințele despre alte modalități de antrenare a modelelor.

## [Temă](lab/README.md)

În acest laborator, vom folosi setul de date real [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) cu 37 de rase de pisici și câini și vom construi un clasificator bazat pe învățare prin transfer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->