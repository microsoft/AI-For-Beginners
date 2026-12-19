# Segmentare

Am învățat anterior despre detectarea obiectelor, care ne permite să localizăm obiectele din imagine prin prezicerea *casetelor delimitatoare*. Totuși, pentru unele sarcini nu avem nevoie doar de casete delimitatoare, ci și de o localizare mai precisă a obiectelor. Această sarcină se numește  **segmentare**.

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentarea poate fi privită ca **clasificare la nivel de pixel**, în timp ce pentru **fiecare** pixel al imaginii trebuie să îi prezicem clasa (*fundalul* fiind una dintre clase). Există doi algoritmi principali de segmentare:

* **Segmentarea semantică** indică doar clasa pixelului și nu face distincția între obiecte diferite din aceeași clasă
* **Segmentarea pe instanțe** împarte clasele în instanțe diferite.

De exemplu, acești oi sunt obiecte diferite în segmentarea pe instanțe, dar în segmentarea semantică toate oile sunt reprezentate de o singură clasă.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/ro/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Imagine preluată din [această postare de pe blog](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Există diferite arhitecturi neuronale pentru segmentare, dar toate au aceeași structură. Într-un fel, aceasta seamănă cu autoencoderul despre care ai învățat anterior, însă, în loc să descompunem imaginea originală, scopul nostru este să descompunem o **mască**. Așadar, o rețea de segmentare are următoarele componente:

* **Codificatorul** extrage caracteristici din imaginea de intrare
* **Decodificatorul** transformă acele caracteristici în **imaginea măștii**, cu aceeași dimensiune și cu un număr de canale corespunzător numărului de clase.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/ro/segm.92442f2cb42ff4fa.webp" width="80%">

> Imagine preluată din [această publicație](https://arxiv.org/pdf/2001.05566.pdf)

Ar trebui să menționăm în mod special funcția de pierdere folosită pentru segmentare. În cazul autoencoderelor clasice, trebuie să măsurăm similaritatea dintre două imagini și putem folosi eroarea medie pătratică (MSE) pentru aceasta. În segmentare, fiecare pixel din imaginea măștii țintă reprezintă numărul clasei (codificat one-hot de-a lungul celei de-a treia dimensiuni), așadar trebuie să folosim funcții de pierdere specifice clasificării — pierderea de entropie încrucișată, calculată ca medie pentru toți pixelii. Dacă masca este binară, se folosește **pierderea de entropie încrucișată binară** (BCE) .

> ✅ Codificarea one-hot este o modalitate de a codifica eticheta unei clase într-un vector a cărui lungime este egală cu numărul de clase. Consultă [acest articol](https://datagy.io/sklearn-one-hot-encode/) despre această tehnică.

## Segmentarea pentru imagistica medicală

În această lecție, vom vedea segmentarea în acțiune, antrenând rețeaua să recunoască nevii umani (cunoscuți și sub numele de alunițe) în imagini medicale. Sursa imaginilor este baza de date de imagini dermoscopice PH², descrisă în [articolul din 2013 al lui Mendonça și al colegilor săi](https://doi.org/10.1109/EMBC.2013.6610779). Linkul anterior către arhivă nu mai este disponibil, iar o descărcare autorizată actuală și condițiile aferente nu au fost verificate. Consultă nota despre configurarea setului de date din oricare dintre caiete înainte de a continua. Acest set de date conține 200 de imagini din trei clase: nev tipic, nev atipic și melanom. Toate imaginile conțin și o **mască** corespunzătoare, care delimitează nevul.

> ✅ Această tehnică este deosebit de potrivită pentru acest tip de imagistică medicală, dar ce alte aplicații din lumea reală îți poți imagina?

<img alt="navi" src="../../../../../translated_images/ro/navi.2f20b727910110ea.webp"/>

> Imagine din baza PH<sup>2</sup> de date

Vom antrena un model să segmenteze orice nev de fundalul său.

## ✍️ Exerciții: segmentare semantică

Deschide caietele de mai jos pentru a afla mai multe despre diferite arhitecturi de segmentare semantică, pentru a exersa lucrul cu ele și a le vedea în acțiune.

* [Segmentare semantică cu PyTorch](SemanticSegmentationPytorch.ipynb)
* [Segmentare semantică cu TensorFlow](SemanticSegmentationTF.ipynb)

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Concluzie

Segmentarea este o tehnică foarte puternică pentru clasificarea imaginilor, care depășește casetele delimitatoare și ajunge la clasificarea la nivel de pixel. Este folosită în imagistica medicală, printre alte aplicații.

## 🚀 Provocare

Segmentarea corpului este doar una dintre sarcinile obișnuite pe care le putem realiza cu imagini ale oamenilor. Alte sarcini importante includ **detectarea scheletului** și **detectarea posturii**. Încearcă [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) pentru a vedea cum poate fi folosită detectarea posturii cu această bibliotecă.

## Recapitulare și studiu individual

Acest [articol de pe Wikipedia](https://wikipedia.org/wiki/Image_segmentation) oferă o prezentare generală bună a diverselor aplicații ale acestei tehnici. Află pe cont propriu mai multe despre subdomeniile segmentării pe instanțe și segmentării panoptice din acest domeniu de cercetare.

## [Temă](lab/README.md)

În această lucrare practică, încearcă **segmentarea corpului uman** folosind [setul de date Segmentation Full Body MADS](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) de pe Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->