# Rețele multimodale

După succesul modelelor transformer în rezolvarea sarcinilor NLP, arhitecturi similare au fost aplicate viziunii computerizate. Modelele multimodale combină diferite tipuri de date, cum ar fi imagini și text. Această lecție prezintă CLIP, care asociază imaginile cu textul, apoi generatorii care creează imagini pornind de la text: DALL·E (un model retras, păstrat ca referință istorică) și modelele găzduite de generare text-imagine care l-au înlocuit.

## Pre-antrenarea contrastivă limbaj-imagine (CLIP)

Ideea principală a CLIP este să poată compara solicitările textuale cu o imagine și să determine cât de bine corespunde imaginea solicitării.

![CLIP folosește codificatoare separate pentru imagini și text, pentru a compara reprezentările asociate](../../../../../translated_images/ro/clip-arch.b3dbf20b4e8ed8be.webp)

> *Imagine preluată din [articolul de blog al OpenAI despre CLIP](https://openai.com/index/clip/)*

Modelul este antrenat pe imagini obținute de pe Internet și legendele acestora. Pentru fiecare lot, luăm N perechi de (imagine și text), și le convertim în reprezentări vectoriale I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Apoi, aceste reprezentări sunt asociate. Funcția de pierdere este definită astfel încât să maximizeze similaritatea cosinus dintre vectorii corespunzători unei perechi (de exemplu, I<sub>i</sub> și T<sub>i</sub>), și să minimizeze similaritatea cosinus dintre toate celelalte perechi. De aceea, această abordare se numește **contrastivă**.

Modelul și biblioteca CLIP sunt disponibile în [depozitul GitHub al OpenAI](https://github.com/openai/CLIP). Abordarea este descrisă în [articolul de blog al OpenAI despre CLIP](https://openai.com/index/clip/), și mai detaliat în lucrarea [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf).

După pre-antrenarea acestui model, îi putem furniza imagini și solicitări textuale pentru a obține scoruri de similaritate. Aplicarea funcției softmax asupra scorurilor produce valori relative pentru opțiunile furnizate, nu probabilități calibrate că o descriere este adevărată. Scorurile și predicțiile depind de solicitări și de alternativele alese. CLIP poate fi folosit pentru mai multe sarcini:

**Clasificarea imaginilor**

Să presupunem că trebuie să clasificăm imagini în categorii precum pisici, câini și oameni. În acest caz, îi putem furniza modelului o imagine și o serie de solicitări textuale: "*o fotografie cu o pisică*", "*o fotografie cu un câine*", "*o fotografie cu o persoană*". Selectați solicitarea cu cel mai mare scor de similaritate, ținând cont că descrierea corectă s-ar putea să nu se afle printre opțiuni.

![Aceeași diagramă CLIP: fiecare imagine este evaluată în raport cu fiecare solicitare textuală într-o grilă; clasificarea selectează scorul cel mai mare de pe rândul unei imagini](../../../../../translated_images/ro/clip-class.3af42ef0b2b19369.webp)

> *Imagine preluată din [articolul de blog al OpenAI despre CLIP](https://openai.com/index/clip/)*

**Căutare de imagini pe bază de text**

Putem face și invers. Dacă avem o colecție de imagini, o putem furniza modelului împreună cu o solicitare textuală; astfel, vom obține imaginea care se potrivește cel mai bine cu solicitarea respectivă.

## ✍️ Exemplu: [Utilizarea CLIP pentru clasificarea și căutarea imaginilor](Clip.ipynb)

Deschideți [Clip.ipynb](Clip.ipynb) notebookul pentru a vedea CLIP în acțiune.

## Generarea de imagini cu VQGAN+CLIP

CLIP poate fi folosit și pentru **generarea de imagini** pornind de la o solicitare textuală. Pentru aceasta, avem nevoie de un **model generator** care să poată genera imagini pe baza unui vector de intrare. Unul dintre aceste modele se numește [VQGAN](https://compvis.github.io/taming-transformers/) (GAN cuantizat vectorial).

Abordarea VQGAN combină un codificator și un decodificator convoluțional de imagini cu un **codebook**, învățat, o colecție de părți de imagine reutilizabile. În timpul antrenării, un **discriminator** bazat pe regiuni ajută decodificatorul să producă detalii realiste. Discriminatorul este o rețea care evaluează dacă fiecare regiune a unei imagini pare reală. Apoi, un transformer autoregresiv învață să prezică secvențe de intrări din codebook, ceea ce permite lucrării originale să genereze imagini noi. O optimizare separată, ghidată de CLIP, poate folosi decodificatorul fără a eșantiona din acel transformer.

Aflați mai multe despre VQGAN pe site-ul [Taming Transformers](https://compvis.github.io/taming-transformers/) .

Nici VQGAN, nici un GAN convențional nu garantează o imagine coerentă pentru fiecare intrare. Ghidarea CLIP oferă o modalitate de a orienta generarea către o descriere textuală, fără a garanta că rezultatul îi va corespunde.

![Un generator produce o imagine pe care CLIP o compară cu o solicitare textuală; comparația ghidează optimizarea](../../../../../translated_images/ro/vqgan.5027fe05051dfa31.webp)

Pentru a genera o imagine corespunzătoare unei solicitări textuale, pornim de la un vector de codificare aleatoriu, care este trecut prin VQGAN pentru a produce o imagine. Apoi, CLIP este folosit pentru a calcula o funcție de pierdere care indică în ce măsură imaginea corespunde solicitării textuale. Scopul este să minimizăm această pierdere, folosind propagarea înapoi pentru a ajusta parametrii vectorului de intrare.

O bibliotecă ce implementa VQGAN+CLIP a fost [Pixray](https://github.com/pixray/pixray). Ramura sa principală nu s-a schimbat din 2022, așa că tratați-o ca pe un exemplu istoric, nu ca pe un instrument cu care să începeți.

![Imagine produsă de Pixray](../../../../../translated_images/ro/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Imagine produsă de Pixray](../../../../../translated_images/ro/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Imagine produsă de Pixray](../../../../../translated_images/ro/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Imagine generată pornind de la solicitarea *un portret în acuarelă, prim-plan, al unui tânăr profesor de literatură, cu o carte* | Imagine generată pornind de la solicitarea *un portret în ulei, prim-plan, al unei tinere profesoare de informatică, cu un computer* | Imagine generată pornind de la solicitarea *un portret în ulei, prim-plan, al unui profesor în vârstă de matematică, în fața unei table*

> Imagini din colecția **Artificial Teachers** realizată de [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (retras) și ce l-a înlocuit

DALL·E a fost prima familie de modele text-imagine a OpenAI cunoscută pe scară largă. Este **retras**, așa că nu îl mai puteți rula astăzi. Merită totuși să-l cunoaștem ca reper istoric, deoarece cele două versiuni foloseau idei diferite.

* **DALL·E 1** ([anunțul](https://openai.com/index/dall-e/)) era o versiune GPT-3 cu 12 miliarde de parametri. Citea textul și imaginea ca pe un singur flux de tokenuri, astfel încât putea continua o solicitare textuală cu tokenurile unei imagini.
* **DALL·E 2** ([anunțul](https://openai.com/index/dall-e-2/)) folosea un **model de difuzie** ghidat de reprezentările vectoriale de imagini CLIP, în locul unui singur flux de tokenuri. Un model de difuzie pornește de la zgomot aleatoriu și îl elimină treptat. Consultați [descrierea cercetării realizate de autori](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

Pagina OpenAI privind [retragerea din uz](https://developers.openai.com/api/docs/deprecations) (consultată la 2026-12-11) listează `dall-e-2` și `dall-e-3` cu data închiderii de 12 mai 2026 și indică drept înlocuitor ghidul său de generare a imaginilor. Pagina Microsoft Learn cu [lista modelelor vândute direct prin Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (consultată la 2026-12-11) nu mai listează niciun model DALL·E. Nu am putut confirma când DALL·E 1 a încetat să mai fie disponibil.

### Modelele actuale de generare text-imagine

În Microsoft Foundry, modelele de generare text-imagine provin acum în principal din două familii: modelele **gpt-image** ale OpenAI și modelele **MAI-Image** ale Microsoft. Pagina Learn menționată mai sus listează modelele gpt-image, iar [laboratorul opțional pentru modelele de imagini MAI](../../4-ComputerVision/X1-MAIVision/README.md) folosește API-ul MAI-Image.

Prin ce se deosebesc de abordările din 2021 și 2022? Difuzia, ideea din spatele DALL·E 2, este acum o bază obișnuită pentru generatoarele de imagini, iar Microsoft descrie MAI-Image 2.7 ca fiind bazat pe difuzie în [fișa modelului](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (PDF-ul consultat este datat noiembrie 2026). Nu am găsit o descriere comparabilă a arhitecturii pentru modelele gpt-image, așa că nu facem afirmații în acest sens. Două diferențe practice sunt mai ușor de verificat: modelele actuale pot și să **editeze** o imagine furnizată de dvs., iar acestea sunt apelate ca serviciu găzduit cu propria implementare, nu prin rularea modelului pe cont propriu.

Numele și datele modelelor se schimbă rapid, așa că acest tabel este o imagine de moment, nu o recomandare. Consultați [calendarul de retragere a modelelor Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) înainte de a folosi orice model.

**Modele de imagini la decembrie 2026** (Microsoft Learn, consultat la 2026-12-11)

| Model | Etapă | Data retragerii |
|---|---|---|
| gpt-image-1 | Previzualizare | 2026-10-28 (deja retras) |
| gpt-image-1-mini | Disponibilitate generală | 2027-04-07 |
| gpt-image-1.5 | Disponibilitate generală | 2027-06-16 |
| gpt-image-2 | Disponibilitate generală | 2027-10-21 |
| gpt-image-2.5-flare | Disponibilitate generală | 2027-09-09 |
| gpt-image-2.5-sunburst | Disponibilitate generală | 2027-09-09 |
| MAI-Image-2.6 și 2.6-Flash | Disponibilitate generală în calendarul de retragere, previzualizare pe pagina modelelor | 2027-05-01 |
| MAI-Image-2.7 și 2.7-Flash | Previzualizare | necesită înregistrare |

Datele pentru API-ul propriu al OpenAI pot fi diferite de cele pentru Azure. De exemplu, pagina OpenAI privind retragerea din uz listează `gpt-image-2` cu data închiderii de 10 februarie 2027, mai devreme decât data Azure de mai sus. Verificați întotdeauna platforma pe care o veți folosi. De asemenea, nu am putut confirma dacă toate modelele sunt disponibile pentru utilizatorii noi sau dacă este necesară înregistrarea; pagina Microsoft privind [accesul limitat](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) precizează că înregistrarea este necesară doar pentru modelele marcate ca având acces limitat.

### Generarea de videoclipuri din text

Modelele pot genera și videoclipuri scurte pornind de la text. Sora de la OpenAI este cel mai cunoscut. Articolul de [asistență](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (consultat la 2026-12-11) spune că experiențele Sora de pe web și din aplicație au fost întrerupte la 26 aprilie 2026, iar API-ul Sora, la 24 septembrie 2026. Aceeași pagină privind retragerea din uz listează `sora-2` fără un înlocuitor direct. Totuși, pagina de modele Microsoft Learn descria încă `sora-2` ca fiind „în previzualizare” în aceeași zi, iar noi nu am putut verifica data închiderii sale în Azure. Deoarece sursele nu concordă, această lecție nu folosește și nu recomandă niciun model video.

## Imagini din 2023

Aceste trei imagini au fost create în iunie 2023 cu DALL·E 2, care este acum retras. Ele arată ce puteau face generatoarele de imagini la acea vreme; folosiți un model actual dacă doriți să repetați experimentul.

![Un portret în acuarelă, prim-plan, al unui tânăr profesor de literatură care ține o carte](../../../../../translated_images/ro/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Un portret în ulei, prim-plan, al unei tinere profesoare de informatică, cu un computer](../../../../../translated_images/ro/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Un portret în ulei al unui profesor în vârstă de matematică, aflat în fața unei table](../../../../../translated_images/ro/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Iunie 2023, DALL·E 2 (retras). Solicitare: *un portret în acuarelă, prim-plan, al unui tânăr profesor de literatură, cu o carte* | Iunie 2023, DALL·E 2 (retras). Solicitare: *un portret în ulei, prim-plan, al unei tinere profesoare de informatică, cu un computer* | Iunie 2023, DALL·E 2 (retras). Solicitare: *un portret în ulei, prim-plan, al unui profesor în vârstă de matematică, în fața unei table*

Imaginile generate pot reflecta prejudecăți din datele de antrenare sau pot reda greșit persoane și detalii. Evaluați rezultatele în funcție de utilizarea prevăzută, informați oamenii când o imagine este generată de AI și nu tratați conținutul generat ca pe o dovadă.

## Încercarea unui model găzduit de generare text-imagine

Dacă doriți să generați și să editați imagini cu un model actual găzduit, consultați [laboratorul pentru modelele de imagini MAI](../../4-ComputerVision/X1-MAIVision/README.md). Este nevoie de un cont Azure, fiecare imagine costă bani, iar testarea în timp real a fost efectuată cu un singur model la 2026-12-11.

## Referințe

* Lucrarea despre VQGAN: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Lucrarea despre CLIP: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->