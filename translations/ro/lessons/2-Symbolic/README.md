# Reprezentarea cunoștințelor și sisteme expert

![Rezumat al conținutului despre IA simbolică](../../../../translated_images/ro/ai-symbolic.715a30cb610411a6.webp)

> Schiță realizată de [Tomomi Imura](https://twitter.com/girlie_mac)

Căutarea inteligenței artificiale se bazează pe căutarea cunoștințelor, pentru a înțelege lumea într-un mod asemănător oamenilor. Dar cum putem face acest lucru?

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/3)

În primele zile ale IA, abordarea de sus în jos pentru crearea sistemelor inteligente (discutată în lecția anterioară) era populară. Ideea era să extragem cunoștințele oamenilor într-o formă care să poată fi citită de mașini, apoi să le folosim pentru a rezolva automat probleme. Această abordare se baza pe două idei importante:

* Reprezentarea cunoștințelor
* Raționament

## Reprezentarea cunoștințelor

Unul dintre conceptele importante din IA simbolică este **cunoașterea**. Este important să diferențiem cunoașterea de *informație* sau *date*. De exemplu, putem spune cărțile conțin cunoștințe, deoarece putem studia cărțile și deveni experți. Totuși, ceea ce conțin cărțile se numește de fapt *date*, iar citind cărți și integrând aceste date în modelul nostru asupra lumii, transformăm datele în cunoștințe.

> ✅ **Cunoașterea** este ceva ce se află în mintea noastră și reprezintă înțelegerea lumii. Se obține printr-un proces activ de **învățare** , care integrează informațiile pe care le primim în modelul nostru activ asupra lumii.

Cel mai adesea, nu definim cunoașterea cu strictețe, ci o punem în legătură cu alte concepte înrudite folosind [Piramida DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Aceasta include următoarele concepte:

* **Datele** sunt reprezentate pe suporturi fizice, cum ar fi textul scris sau cuvintele rostite. Datele există independent de oameni și pot fi transmise între persoane.
* **Informația** este modul în care interpretăm datele în mintea noastră. De exemplu, când auzim cuvântul *computer*, înțelegem într-o anumită măsură ce este acesta.
* **Cunoașterea** reprezintă informațiile integrate în modelul nostru asupra lumii. De exemplu, odată ce aflăm ce este un computer, începem să ne formăm idei despre cum funcționează, cât costă și la ce poate fi folosit. Această rețea de concepte interconectate formează cunoașterea noastră.
* **Înțelepciunea** reprezintă un nivel suplimentar al înțelegerii noastre asupra lumii și exprimă *metacunoaștere*, de exemplu, o anumită idee despre cum și când ar trebui folosite cunoștințele.

<img src="../../../../translated_images/ro/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Imagine [de pe Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), de Longlivetheux - Lucrare proprie, CC BY-SA 4.0*

Astfel, problema **reprezentării cunoștințelor** constă în găsirea unei modalități eficiente de a reprezenta cunoștințele într-un computer sub formă de date, astfel încât să poată fi folosite automat. Putem vedea acest lucru ca pe un spectru:

![Spectrul reprezentării cunoștințelor](../../../../translated_images/ro/knowledge-spectrum.b60df631852c0217.webp)

> Imagine realizată de [Dmitry Soshnikov](http://soshnikov.com)

* În stânga se află tipuri foarte simple de reprezentări ale cunoștințelor, care pot fi folosite eficient de computere. Cea mai simplă este reprezentarea algoritmică, în care cunoștințele sunt reprezentate printr-un program de computer. Totuși, aceasta nu este cea mai bună modalitate de a reprezenta cunoștințele, deoarece nu este flexibilă. Cunoștințele din mintea noastră sunt adesea non-algoritmice.
* În dreapta se află reprezentări precum textul în limbaj natural. Aceasta este cea mai puternică reprezentare, dar nu poate fi folosită pentru raționament automat.

> ✅ Gândește-te un minut la felul în care îți reprezinți cunoștințele în minte și le transformi în notițe. Există un anumit format care te ajută să le reții?

## Clasificarea reprezentărilor cunoștințelor în computer

Putem clasifica diferitele metode de reprezentare a cunoștințelor în computer în următoarele categorii:

* **Reprezentările de tip rețea** se bazează pe faptul că în mintea noastră există o rețea de concepte interconectate. Putem încerca să reproducem aceleași rețele sub forma unui graf în computer — așa-numita **rețea semantică**.

1. **Triplete obiect-atribut-valoare** sau **perechi atribut-valoare**. Deoarece un graf poate fi reprezentat în computer ca o listă de noduri și muchii, putem reprezenta o rețea semantică printr-o listă de triplete, care conțin obiecte, atribute și valori. De exemplu, construim următoarele triplete despre limbajele de programare:

Obiect | Atribut | Valoare
-------|-----------|------
Python | este | Limbaj cu tipizare dinamică
Python | inventat de | Guido van Rossum
Python | sintaxă de bloc | indentare
Limbaj cu tipizare dinamică | asociază | tipurile cu valorile în timpul execuției

> ✅ Gândește-te cum pot fi folosite tripletele pentru a reprezenta alte tipuri de cunoștințe.

2. **Reprezentările ierarhice** pun accentul pe faptul că ne construim adesea în minte o ierarhie de obiecte. De exemplu, știm că un canar este o pasăre și că toate păsările au aripi. Avem și o idee despre culoarea obișnuită a unui canar și despre viteza sa de zbor.

   - **Reprezentarea prin cadre** se bazează pe reprezentarea fiecărui obiect sau a fiecărei clase de obiecte ca un **cadru** care conține **sloturi**. Sloturile pot avea valori implicite posibile, restricții asupra valorilor sau proceduri stocate care pot fi apelate pentru a obține valoarea unui slot. Toate cadrele formează o ierarhie asemănătoare ierarhiei de obiecte din limbajele de programare orientate pe obiecte.
   - **Scenariile** sunt un tip special de cadre care reprezintă situații complexe ce se pot desfășura în timp.

**Python**

Slot | Valoare | Valoare implicită | Interval |
-----|-------|---------------|----------|
Nume | Python | | |
Este un | Limbaj cu tipizare dinamică | | |
Stilul numelor variabilelor | | CamelCase | |
Lungimea programului | | | 5-5000 de linii |
Sintaxa blocurilor | Indentare | | |

3. **Reprezentările procedurale** se bazează pe reprezentarea cunoștințelor printr-o listă de acțiuni care pot fi executate atunci când apare o anumită condiție.
   - Regulile de producție sunt enunțuri de tip dacă-atunci care ne permit să tragem concluzii. De exemplu, o regulă simplă ar putea spune **DACĂ** un animal are pene **ATUNCI** clasifică-l drept pasăre. Regulile din lumea reală au de obicei excepții, așa că experții trebuie să le verifice înainte ca un sistem să se bazeze pe ele.
   - Algoritmii pot fi considerați o altă formă de reprezentare procedurală, deși aproape niciodată nu sunt folosiți direct în sistemele bazate pe cunoștințe.

4. **Logica** a fost propusă inițial de Aristotel ca modalitate de reprezentare a cunoștințelor universale ale omenirii.
   - Logica predicatelor, ca teorie matematică, este prea bogată pentru a putea fi calculată, de aceea se folosește de obicei doar un subset al acesteia, cum ar fi clauzele Horn folosite în Prolog.
   - Logica descriptivă este o familie de sisteme logice folosite pentru a reprezenta și a raționa despre ierarhii de obiecte și reprezentări distribuite ale cunoștințelor, precum *webul semantic*.

## Sisteme expert

Unul dintre primele succese ale IA simbolice l-au constituit așa-numitele **sisteme expert** — sisteme informatice concepute să acționeze ca experți într-un domeniu restrâns al unei probleme. Acestea se bazau pe o **bază de cunoștințe** extrasă de la unul sau mai mulți experți umani și conțineau un **motor de inferență** care efectua raționamente pe baza acesteia.

![Arhitectura umană](../../../../translated_images/ro/arch-human.5d4d35f1bba3ab1c.webp) | ![Sistem bazat pe cunoștințe](../../../../translated_images/ro/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Structura simplificată a sistemului neuronal uman | Arhitectura unui sistem bazat pe cunoștințe

Sistemele expert sunt construite după modelul sistemului de raționament uman, care conține **memorie pe termen scurt** și **memorie pe termen lung**. În mod similar, în sistemele bazate pe cunoștințe distingem următoarele componente:

* **Memoria problemei**: conține cunoștințele despre problema care se rezolvă în prezent, de exemplu temperatura sau tensiunea arterială a unui pacient, dacă acesta are sau nu o inflamație etc. Aceste cunoștințe se numesc și **cunoștințe statice**, deoarece oferă o imagine a ceea ce știm în prezent despre problemă — așa-numita *stare a problemei*.
* **Baza de cunoștințe**: reprezintă cunoștințele pe termen lung despre un domeniu al problemei. Acestea sunt extrase manual de la experți umani și nu se schimbă de la o consultare la alta. Deoarece ne permite să trecem de la o stare a problemei la alta, se mai numește și **cunoștințe dinamice**.
* **Motorul de inferență**: coordonează întregul proces de căutare în spațiul stărilor problemei, adresând întrebări utilizatorului atunci când este necesar. De asemenea, este responsabil de găsirea regulilor potrivite pentru fiecare stare.

De exemplu, să luăm în considerare următorul sistem expert, care identifică un animal pe baza caracteristicilor sale fizice:

![Arbore ȘI-SAU](../../../../translated_images/ro/AND-OR-Tree.5592d2c70187f283.webp)

> Imagine realizată de [Dmitry Soshnikov](http://soshnikov.com)

Această diagramă se numește **arbore ȘI-SAU**, și este o reprezentare grafică a unui set de reguli de producție. Desenarea unui arbore este utilă la începutul extragerii cunoștințelor de la expert. Pentru a reprezenta cunoștințele în computer, este mai convenabil să folosim reguli:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Se poate observa că fiecare condiție din partea stângă a regulii și acțiunea sunt, în esență, triplete obiect-atribut-valoare (OAV) . **Memoria de lucru** conține setul de triplete OAV care corespund problemei rezolvate în prezent. Un **motor de reguli** caută regulile ale căror condiții sunt îndeplinite și le aplică, adăugând un alt triplet în memoria de lucru.

> ✅ Creează propriul arbore ȘI-SAU pe un subiect care îți place!

### Inferență înainte și inferență înapoi

Procesul descris mai sus se numește **inferență înainte**. Acesta pornește de la date inițiale despre problemă, disponibile în memoria de lucru, apoi execută următoarea buclă de raționament:

1. Dacă atributul-țintă este prezent în memoria de lucru, oprește-te și oferă rezultatul
2. Caută toate regulile ale căror condiții sunt îndeplinite în prezent — obține **mulțimea de conflict** a regulilor.
3. Efectuează **rezolvarea conflictului** — selectează o regulă care va fi executată la acest pas. Pot exista diferite strategii de rezolvare a conflictelor:
   - Selectează prima regulă aplicabilă din baza de cunoștințe
   - Selectează o regulă aleatorie
   - Selectează o regulă *mai specifică* adică regula care îndeplinește cele mai multe condiții din „partea stângă” (LHS)
4. Aplică regula selectată și inserează o nouă informație în starea problemei
5. Reia de la pasul 1.

Totuși, în unele cazuri, am putea dori să pornim fără nicio informație despre problemă și să adresăm întrebări care să ne ajute să ajungem la o concluzie. De exemplu, când punem un diagnostic medical, de obicei nu efectuăm toate analizele medicale înainte de a începe diagnosticarea pacientului. Preferăm să facem analizele atunci când trebuie luată o decizie.

Acest proces poate fi modelat folosind **inferența înapoi**. Aceasta este ghidată de **obiectivul** — valoarea atributului pe care încercăm să o aflăm:

1. Selectează toate regulile care ne pot furniza valoarea unui obiectiv (adică regulile care au obiectivul în RHS („partea dreaptă”)) — o mulțime de conflict
1. Dacă nu există reguli pentru acest atribut sau dacă o regulă spune că trebuie să cerem valoarea de la utilizator, solicit-o; în caz contrar:
1. Folosește o strategie de rezolvare a conflictelor pentru a selecta o regulă pe care o vom folosi ca *ipoteză* — vom încerca să o demonstrăm
1. Repetă recursiv procesul pentru toate atributele din LHS-ul regulii, încercând să le demonstrăm ca obiective
1. Dacă procesul eșuează în orice moment, folosește o altă regulă la pasul 3.

> ✅ În ce situații este mai potrivită inferența înainte? Dar inferența înapoi?

### Implementarea sistemelor expert

Sistemele expert pot fi implementate folosind diferite instrumente:

* Programarea lor directă într-un limbaj de programare de nivel înalt. Aceasta nu este cea mai bună idee, deoarece principalul avantaj al unui sistem bazat pe cunoștințe este separarea cunoștințelor de inferență, iar un expert în domeniul problemei ar trebui, în principiu, să poată scrie reguli fără să înțeleagă detaliile procesului de inferență
* Folosind un **shell pentru sisteme expert**, adică un sistem conceput special pentru a fi completat cu cunoștințe, folosind un anumit limbaj de reprezentare a cunoștințelor.

## ✍️ Exercițiu: Inferență despre animale

Vezi [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) pentru un exemplu de implementare a unui sistem expert cu inferență înainte și înapoi.

> **Notă**: Acest exemplu este destul de simplu și oferă doar o idee despre cum arată un sistem expert. Când începi să creezi un astfel de sistem, vei observa un comportament oarecum *inteligent* abia după ce ajungi la un anumit număr de reguli, în jur de 200 sau mai multe. La un moment dat, regulile devin prea complexe pentru a le putea ține minte pe toate și s-ar putea să începi să te întrebi de ce sistemul ia anumite decizii. Totuși, caracteristica importantă a sistemelor bazate pe cunoștințe este că poți întotdeauna să *explici* exact cum a fost luată oricare dintre decizii.

## Ontologii și webul semantic

La sfârșitul secolului al XX-lea a existat o inițiativă de a folosi reprezentarea cunoștințelor pentru a adnota resursele de pe internet, astfel încât să fie posibilă găsirea resurselor care corespund unor interogări foarte specifice. Această inițiativă s-a numit **Webul semantic**, și se baza pe mai multe concepte:

- O reprezentare specială a cunoștințelor bazată pe **[logici descriptive](https://en.wikipedia.org/wiki/Description_logic)** (DL). Este asemănătoare reprezentării cunoștințelor prin cadre, deoarece construiește o ierarhie de obiecte cu proprietăți, dar are o semantică logică formală și permite inferențe. Există o întreagă familie de logici descriptive care echilibrează expresivitatea și complexitatea algoritmică a inferenței.
- Reprezentarea distribuită a cunoștințelor, în care toate conceptele sunt reprezentate printr-un identificator global numit IRI, ceea ce face posibilă crearea unor ierarhii de cunoștințe care se extind pe întregul internet.
- O familie de standarde pentru descrierea cunoștințelor: RDF (Cadrul pentru descrierea resurselor), RDFS (Schema RDF), și OWL (Limbajul ontologiilor web). RDF poate fi scris în mai multe formate text, precum Turtle și RDF/XML, așadar nu se limitează la XML.

Un concept fundamental în Webul semantic este conceptul de **ontologie**. Se referă la o specificare explicită a unui domeniu al problemei, folosind o reprezentare formală a cunoștințelor. Cea mai simplă ontologie poate fi doar o ierarhie de obiecte dintr-un domeniu al problemei, însă ontologiile mai complexe includ reguli care pot fi folosite pentru inferențe.

RDF stochează fiecare fapt ca un **triplet**: subiect, predicat, obiect. Subiectele și predicatele sunt de obicei identificate prin IRI-uri, care arată ca niște adrese web. Obiectul poate fi un IRI sau o valoare simplă, cum ar fi o dată. De exemplu, aceste triplete ilustrative indică o dată a creării și un creator:

<img src="../../../../translated_images/ro/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Identificatorul `example.com` pentru data creării este ilustrativ, nu un termen standardizat. Identificatorul creatorului este un termen din vocabularul Dublin Core.

Tripletele RDF seamănă cu tripletele obiect-atribut-valoare prezentate mai devreme în această lecție, dar folosesc denumiri diferite. Subiectul RDF îndeplinește rolul obiectului anterior, predicatul îl înlocuiește pe atribut, iar obiectul RDF ține locul valorii.

Într-un caz mai complex, dacă vrem să definim o listă de creatori, putem folosi anumite structuri de date definite în RDF.

<img src="../../../../translated_images/ro/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Diagramele de mai sus, realizate de [Dmitry Soshnikov](http://soshnikov.com)

Progresul construirii Webului semantic a fost oarecum încetinit de succesul motoarelor de căutare și al tehnicilor de prelucrare a limbajului natural, care permit extragerea datelor structurate din text. Cu toate acestea, în unele domenii se depun în continuare eforturi semnificative pentru întreținerea ontologiilor și a bazelor de cunoștințe. Iată câteva proiecte demne de menționat:

* [WikiData](https://wikidata.org/) este o colecție de baze de cunoștințe care pot fi citite automat și sunt asociate cu Wikipedia. Majoritatea datelor sunt extrase din *Infocasete*, elemente de conținut structurat din paginile Wikipedia. Puteți [interoga](https://query.wikidata.org/) Wikidata în SPARQL, un limbaj special de interogare pentru Webul semantic. Iată un exemplu de interogare care afișează cele mai populare culori ale ochilor la oameni:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) este un alt efort similar cu WikiData.

> ✅ Dacă vreți să experimentați cu crearea propriilor ontologii sau cu deschiderea celor existente, există un editor vizual excelent de ontologii numit [Protégé](https://protege.stanford.edu/). Descărcați-l sau folosiți-l online.

<img src="../../../../translated_images/ro/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Editorul Web Protégé, cu ontologia familiei Romanov deschisă. Captură de ecran realizată de Dmitry Soshnikov*

## ✍️ Exercițiu: o ontologie a familiei


Consultați [caietul de lucru despre ontologia familiei](FamilyOntology.ipynb) pentru un exemplu de utilizare a tehnicilor Webului semantic pentru a deduce relații de familie. Vom porni de la un arbore genealogic reprezentat în formatul GEDCOM uzual și de la o ontologie a relațiilor de familie și vom construi un graf cu toate relațiile de familie pentru un set dat de persoane.

## Microsoft Concept Graph

În majoritatea cazurilor, ontologiile sunt create cu atenție, manual. Totuși, este posibil și să **extragem** ontologii din date nestructurate, de exemplu, din texte în limbaj natural.

O astfel de încercare a fost realizată de Microsoft Research și a dus la [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (proiectul de cercetare Probase).

Este o colecție mare de entități grupate folosind `is-a` relația de moștenire. Aceasta permite să răspundem la întrebări precum „Ce este Microsoft?”, cu răspunsuri de tipul „o companie cu probabilitatea de 0,87 și un brand cu probabilitatea de 0,75”.

Proiectul original a publicat și un fișier text cu perechi de entități, care poate fi descărcat. Exercițiul de mai jos folosește ConceptNet, nu API-ul Microsoft Concept Graph original.

## ✍️ Exercițiu: un graf conceptual

Încercați [caietul de lucru Concept Graph](MSConceptGraph.ipynb) pentru a explora cum pot relațiile ConceptNet să ajute la gruparea articolelor de știri în mai multe categorii.

## Concluzie

În zilele noastre, IA este adesea considerată sinonimă cu *învățarea automată* sau *rețelele neuronale*. Totuși, ființa umană manifestă și raționament explicit, un aspect de care rețelele neuronale nu se ocupă în prezent. În proiectele din lumea reală, raționamentul explicit este folosit în continuare pentru a îndeplini sarcini care necesită explicații sau posibilitatea de a modifica în mod controlat comportamentul sistemului.

## 🚀 Provocare

În caietul de lucru despre Ontologia familiei asociat acestei lecții, puteți experimenta cu alte relații de familie. Încercați să descoperiți noi legături între persoanele din arborele genealogic.

## [Chestionar de după curs](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Recapitulare și studiu individual

Cercetați pe internet domeniile în care oamenii au încercat să cuantifice și să codifice cunoștințele. Uitați-vă la Taxonomia lui Bloom și întoarceți-vă în trecut pentru a afla cum au încercat oamenii să înțeleagă lumea. Explorați lucrările lui Linnaeus despre crearea unei taxonomii a organismelor și observați cum a creat Dmitri Mendeleev un sistem de descriere și grupare a elementelor chimice. Ce alte exemple interesante puteți găsi?

**Temă**: [Construiți o ontologie](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->