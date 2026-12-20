# Sisteme multi-agent

Una dintre modalitățile posibile de a obține inteligență este așa-numita **emergentă** (sau **sinergică**) abordare, care se bazează pe faptul că comportamentul combinat al multor agenți relativ simpli poate duce la un comportament general mai complex (sau inteligent) al sistemului în ansamblu. Teoretic, aceasta se bazează pe principiile [Inteligenței colective](https://en.wikipedia.org/wiki/Collective_intelligence), [Emergenței](https://en.wikipedia.org/wiki/Emergentism) și [Ciberneticii evolutive](https://en.wikipedia.org/wiki/Global_brain), care susțin că sistemele de nivel superior obțin un fel de valoare adăugată atunci când sunt alcătuite în mod corespunzător din sisteme de nivel inferior (așa-numitul *principiu al tranziției metasistemice*).

## [Chestionar înainte de curs](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Direcția **sistemelor multi-agent** a apărut în inteligența artificială în anii 1990, ca răspuns la dezvoltarea internetului și a sistemelor distribuite. Unul dintre manualele clasice de inteligență artificială, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), pune accentul pe perspectiva inteligenței artificiale clasice din punctul de vedere al sistemelor multi-agent.

Un element central al abordării multi-agent este noțiunea de **agent** — o entitate care trăiește într-un **mediu**, pe care îl poate percepe și asupra căruia poate acționa. Aceasta este o definiție foarte largă și există multe tipuri și clasificări diferite de agenți:

* După capacitatea de raționare:
   - **Reactivi** agenții au de obicei un comportament simplu de tip cerere-răspuns
   - **Deliberativi** agenții folosesc un anumit tip de raționament logic și/sau capacități de planificare
* După locul în care agentul își execută codul:
   - **Statici** agenții funcționează pe un nod de rețea dedicat
   - **Mobili** agenții își pot muta codul între nodurile rețelei
* După comportament:
   - **Agenții pasivi** nu au obiective specifice. Acești agenți pot reacționa la stimuli externi, dar nu inițiază singuri nicio acțiune. 
   - **Agenții activi** au obiective pe care încearcă să le atingă
   - **Agenții cognitivi** implică planificare și raționament complexe

În prezent, sistemele multi-agent sunt folosite în numeroase aplicații:

* În jocuri, multe personaje nejucabile folosesc un anumit tip de inteligență artificială și pot fi considerate agenți inteligenți
* În producția video, redarea unor scene 3D complexe care includ mulțimi se realizează, de regulă, prin simulări multi-agent
* În modelarea sistemelor, abordarea multi-agent este folosită pentru a simula comportamentul unui model complex. De exemplu, abordarea multi-agent a fost folosită cu succes pentru a prezice răspândirea bolii COVID-19 la nivel mondial. O abordare similară poate fi folosită pentru a modela traficul dintr-un oraș și pentru a vedea cum reacționează acesta la modificarea regulilor de circulație.
* În sistemele complexe de automatizare, fiecare dispozitiv poate acționa ca un agent independent, ceea ce face întregul sistem mai puțin monolitic și mai robust.

Nu vom aprofunda sistemele multi-agent, dar vom analiza un exemplu de **Modelare multi-agent**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) este un mediu de modelare multi-agent bazat pe o versiune modificată a limbajului de programare [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Acest limbaj a fost dezvoltat pentru a preda copiilor concepte de programare și vă permite să controlați un agent numit **țestoasă**, care se poate deplasa, lăsând o urmă în urma sa. Astfel se pot crea figuri geometrice complexe, ceea ce oferă o modalitate foarte vizuală de a înțelege comportamentul unui agent.

În NetLogo, putem crea multe țestoase folosind `create-turtles` comanda. Apoi le putem comanda tuturor țestoaselor să efectueze anumite acțiuni (în exemplul de mai jos, fiecare țestoasă înaintează 10 pași):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Desigur, nu este interesant ca toate țestoasele să facă același lucru, așa că putem grupa țestoasele în `ask` grupuri, de exemplu, pe cele aflate în apropierea unui anumit punct. De asemenea, putem crea țestoase de diferite *rase* folosind `breed [cats cat]` comanda. Aici `cat` este numele unei rase și trebuie să specificăm atât forma de singular, cât și pe cea de plural, deoarece comenzile diferite folosesc forme diferite, pentru claritate.

> ✅ Nu vom învăța limbajul NetLogo propriu-zis — puteți consulta excelentul [Beginner's Interactive NetLogo Dictionary](https://ccl.northwestern.edu/netlogo/bind/) dacă doriți să aflați mai multe.

Puteți [descărca](https://ccl.northwestern.edu/netlogo/download.shtml) și instala NetLogo pentru a-l încerca.

### Biblioteca de modele

Un lucru minunat la NetLogo este că include o bibliotecă de modele funcționale pe care le puteți încerca. Accesați **File &rightarrow; Models Library**, și veți găsi multe categorii de modele din care puteți alege.

<img alt="NetLogo Models Library" src="../../../../../translated_images/ro/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Captură de ecran a bibliotecii de modele, realizată de Dmitry Soshnikov

Puteți deschide unul dintre modele, de exemplu **Biology &rightarrow; Flocking**.

### Principii de bază

După deschiderea modelului, ajungeți la ecranul principal NetLogo. Iată un model de exemplu care descrie populația de lupi și oi în condițiile unor resurse limitate (iarbă).

![Ecranul principal NetLogo](../../../../../translated_images/ro/NetLogo-Main.32653711ec1a01b3.webp)

> Captură de ecran realizată de Dmitry Soshnikov

Pe acest ecran puteți vedea:

* Secțiunea **Interface** care conține:
  - Câmpul principal, în care trăiesc toți agenții
  - Diferite elemente de control: butoane, cursoare etc.
  - Grafice pe care le puteți folosi pentru a afișa parametrii simulării
* Fila **Code** care conține editorul în care puteți scrie programe NetLogo

În majoritatea cazurilor, interfața va avea un buton **Setup** , care inițializează starea simulării, și un buton **Go** , care pornește execuția. Acestea sunt gestionate de funcțiile corespunzătoare din cod, care arată astfel:

```netlogo
to go
...
end
```

Lumea NetLogo este alcătuită din următoarele obiecte:

* **Agenții** (țestoase) care se pot deplasa pe câmp și pot face anumite lucruri. Agenții sunt comandați folosind sintaxa `ask turtles [...]` , iar codul dintre paranteze este executat de toți agenții în *modul țestoasă*.
* **Patches** sunt zone pătrate ale câmpului în care trăiesc agenții. Vă puteți referi la toți agenții aflați pe aceeași zonă sau puteți schimba culorile acesteia și alte proprietăți. De asemenea, puteți folosi `ask patches` pentru a efectua o acțiune.
* **Observatorul** este un agent unic care controlează lumea. Toate funcțiile asociate butoanelor sunt executate în *modul observator*.

> **Notă:** În NetLogo, `ask` transmite comenzi fiecărui agent dintr-un grup (cum ar fi toate țestoasele) pe rând, într-o ordine aleatorie, nu tuturor simultan. Ordinea poate influența rezultatele (consultați [ghidul de programare NetLogo](https://docs.netlogo.org/programming.html#ask)). Chiar și așa, scrierea unui cod simplu pentru agenți individuali este suficientă pentru a crea un comportament complex al întregii simulări.

### Flocking

Ca exemplu de comportament multi-agent, să analizăm **[Flocking](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Flocking este un tipar complex, foarte asemănător cu modul în care zboară stolurile de păsări. Privindu-le în zbor, ați putea crede că urmează un fel de algoritm colectiv sau că posedă o formă de *inteligență colectivă*. Totuși, acest comportament complex apare atunci când fiecare agent individual (în acest caz, o *pasăre*) observă doar câțiva agenți aflați la mică distanță și urmează trei reguli simple:

* **Aliniere** — își ajustează direcția către direcția medie a agenților învecinați
* **Coeziune** — încearcă să se deplaseze către poziția medie a vecinilor (*atracție pe distanță mare*)
* **Separare** — când se apropie prea mult de alte păsări, încearcă să se îndepărteze (*repulsie pe distanță mică*)

Puteți rula exemplul de flocking și observa comportamentul. De asemenea, puteți ajusta parametri precum *gradul de separare*, sau *raza vizuală*, , care determină cât de departe poate vedea fiecare pasăre. Rețineți că, dacă reduceți raza vizuală la 0, toate păsările devin oarbe, iar comportamentul de flocking încetează. Dacă reduceți separarea la 0, toate păsările se adună într-o linie dreaptă.

> ✅ Accesați fila **Code** și vedeți unde sunt implementate în cod cele trei reguli ale comportamentului de flocking: (alinierea, coeziunea și separarea) . Observați că ne referim doar la agenții aflați în raza vizuală.

### Alte modele de explorat

Mai există câteva modele interesante pe care le puteți încerca:

* **Artă &rightarrow; Fireworks** arată cum poate fi considerat un foc de artificii un comportament colectiv al jeturilor individuale de scântei
* **Științe sociale &rightarrow; Traffic Basic** și **Științe sociale &rightarrow; Traffic Grid** prezintă modele ale traficului urban pe o grilă unidimensională și bidimensională, cu sau fără semafoare. Fiecare mașină din simulare urmează regulile de mai jos:
   - Dacă spațiul din fața ei este liber, accelerează (până la o anumită viteză maximă)
   - Dacă vede un obstacol în față, frânează (și puteți ajusta distanța până la care poate vedea un șofer)
* **Științe sociale &rightarrow; Party** arată cum se grupează oamenii în timpul unei petreceri cu cocktailuri. Puteți găsi combinația de parametri care duce la cea mai rapidă creștere a fericirii grupului.

După cum arată aceste exemple, simulările multi-agent pot fi foarte utile pentru înțelegerea comportamentului unui sistem complex alcătuit din indivizi care urmează aceeași logică sau o logică similară. De asemenea, ele pot fi folosite pentru a controla agenți virtuali, cum ar fi [NPC-uri](https://en.wikipedia.org/wiki/NPC) din jocuri pe calculator sau agenți din lumi animate 3D.

## Agenți deliberativi

Agenții descriși mai sus sunt foarte simpli și reacționează la schimbările din mediu folosind un anumit algoritm. Prin urmare, aceștia sunt agenți **reactivi**. Totuși, uneori agenții pot raționa și își pot planifica acțiunile; în acest caz, sunt numiți agenți **deliberativi**.

Un exemplu ipotetic este un agent personal căruia i se cere să planifice o călătorie. Acesta ar putea contacta alți agenți pe care are permisiunea să-i folosească, cum ar fi agenți ai companiilor aeriene și ai hotelurilor, pentru a găsi zboruri disponibile și prețuri la hoteluri și pentru a încerca să negocieze un preț bun. Înainte de a rezerva sau de a plăti ceva, ar trebui să-i prezinte planul proprietarului și să aștepte aprobarea explicită. Accesul și acțiunile sale ar trebui limitate la ceea ce este necesar pentru îndeplinirea sarcinii.

Pentru a face acest lucru, agenții trebuie să **comunice**. Pentru a comunica eficient, au nevoie de:

* Anumite **limbaje standard pentru schimbul de cunoștințe**, precum [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) și [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Aceste limbaje sunt concepute pe baza [teoriei actelor de vorbire](https://en.wikipedia.org/wiki/Speech_act).
* Aceste limbaje ar trebui să includă și anumite **protocoale de negociere**, bazate pe diferite **tipuri de licitații**.
* O **ontologie comună** care să fie folosită, astfel încât agenții să se refere la aceleași concepte și să le cunoască semantica
* O modalitate de a **descoperi** ce pot face diferiți agenți, bazată tot pe un anumit tip de ontologie

Agenții deliberativi sunt mult mai complecși decât cei reactivi, deoarece nu doar reacționează la schimbările din mediu, ci trebuie și să poată *iniția* acțiuni. Una dintre arhitecturile propuse pentru agenții deliberativi este așa-numita arhitectură Belief-Desire-Intention (BDI) a agentului:

* **Convingerile** formează un set de cunoștințe despre mediul agentului. Acesta poate fi structurat ca o bază de cunoștințe sau ca un set de reguli pe care agentul le poate aplica unei situații specifice din mediu.
* **Dorințele** definesc ceea ce vrea să facă un agent, adică obiectivele sale. De exemplu, obiectivul agentului-asistent personal descris mai sus este să planifice o călătorie aprobată de proprietar, iar obiectivul unui agent hotelier este să maximizeze profitul.
* **Intențiile** sunt acțiunile concrete pe care un agent intenționează să le întreprindă pentru a-și atinge obiectivele. Acțiunile schimbă, de regulă, mediul și implică comunicarea cu alți agenți.

Există platforme pentru construirea sistemelor multi-agent, cum ar fi [JADE](https://jade.tilab.com/). [Această lucrare](https://arxiv.org/pdf/2007.08961) prezintă o analiză a platformelor multi-agent, împreună cu o scurtă istorie a sistemelor multi-agent și a diferitelor lor scenarii de utilizare.

## Concluzie

Sistemele multi-agent pot avea forme foarte diferite și pot fi folosite în numeroase aplicații. 
Toate tind să se concentreze asupra comportamentului mai simplu al unui agent individual și obțin un comportament mai complex al sistemului în ansamblu datorită **efectului sinergic**.

## 🚀 Provocare

Aplicați această lecție în lumea reală și încercați să concepeți un sistem multi-agent care să rezolve o problemă. De exemplu, ce ar trebui să facă un sistem multi-agent pentru a optimiza traseul unui autobuz școlar? Cum ar putea funcționa într-o brutărie?

## [Chestionar după curs](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Recapitulare și studiu individual

Analizați utilizarea acestui tip de sistem în industrie. Alegeți un domeniu, cum ar fi industria prelucrătoare sau cea a jocurilor video, și aflați cum pot fi folosite sistemele multi-agent pentru a rezolva probleme specifice.

## [Temă NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->