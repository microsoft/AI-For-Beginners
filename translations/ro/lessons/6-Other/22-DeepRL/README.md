# Învățare profundă prin consolidare

Învățarea prin consolidare (RL) este considerată unul dintre paradigmele fundamentale ale învățării automate, alături de învățarea supervizată și învățarea nesupervizată. În timp ce în învățarea supervizată ne bazăm pe setul de date cu rezultate cunoscute, RL se bazează pe **învățarea prin practică**. De exemplu, când vedem pentru prima dată un joc pe calculator, începem să jucăm chiar și fără să-i cunoaștem regulile și, în curând, reușim să ne îmbunătățim abilitățile doar jucând și ajustându-ne comportamentul.

## [Chestionar înainte de curs](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Pentru a efectua RL, avem nevoie de:

* Un **mediu** sau **simulator** care stabilește regulile jocului. Ar trebui să putem rula experimentele în simulator și să observăm rezultatele.
* O **funcție de recompensă**, care indică cât de reușit a fost experimentul nostru. În cazul învățării unui joc pe calculator, recompensa ar fi scorul final.

Un agent folosește recompensele pentru a-și ajusta comportamentul de-a lungul multor episoade, deși episoadele individuale nu trebuie neapărat să se îmbunătățească. Unele medii oferă feedback după fiecare acțiune, în timp ce altele oferă recompense rare sau întârziate. O singură recompensă nu indică întotdeauna cât a contribuit o acțiune anterioară la rezultatul final.

În timpul RL, efectuăm de obicei multe experimente. În fiecare experiment, trebuie să găsim un echilibru între urmarea strategiei optime pe care am învățat-o până acum (**exploatare**) și explorarea unor stări noi posibile (**explorare**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) este succesorul întreținut al OpenAI Gym. Oferă o interfață comună pentru medii precum CartPole și Mountain Car; unele medii necesită pachete suplimentare. Consultați [ghidul de utilizare de bază](https://gymnasium.farama.org/introduction/basic_usage/) pentru configurare.

> Notebookurile CartPole de mai jos folosesc Gymnasium. Unul folosește TensorFlow, iar două folosesc PyTorch. Vizualizarea opțională necesită pachetul `classic-control` suplimentar (`pip install "gymnasium[classic-control]"`) și un ecran. Rezultatele antrenării variază de la o rulare la alta, iar agentul poate avea nevoie de mai mult antrenament înainte de a menține bara în echilibru.

## Echilibrarea CartPole

Probabil că ați văzut cu toții dispozitive moderne de echilibrare, precum *Segway* sau *Gyroscooters*. Acestea se pot echilibra automat ajustându-și roțile ca răspuns la un semnal de la un accelerometru sau giroscop. În această secțiune, vom învăța cum să rezolvăm o problemă similară — echilibrarea unei bare. Este asemănătoare situației în care un artist de circ trebuie să echilibreze o bară în palmă — însă această echilibrare a barei are loc doar în 1D.

O versiune simplificată a echilibrării este cunoscută sub numele de problemă **CartPole** . În lumea CartPole, avem un cărucior glisant orizontal, care se poate deplasa la stânga sau la dreapta, iar scopul este să menținem în echilibru o bară verticală deasupra căruciorului în timp ce acesta se mișcă.

<img alt="a cartpole" src="../../../../../translated_images/ro/cartpole.f52a67f27e058170.webp" width="200"/>

Pentru a crea și utiliza acest mediu, avem nevoie de câteva linii de cod Python:

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

Fiecare mediu poate fi accesat exact în același mod:
* `env.reset()` pornește un episod. Returnează prima observație și un `info` dicționar cu informații suplimentare.
* `env.step(action)` execută o acțiune și returnează cinci valori: următoarea observație, recompensa, `terminated`, `truncated` și `info`.
  * `terminated` este `True` atunci când sarcina ajunge într-o stare finală. În CartPole, acest lucru se întâmplă când bara se înclină prea mult sau căruciorul se îndepărtează prea mult de centru.
  * `truncated` este `True` atunci când o limită externă, precum un număr maxim de pași, oprește episodul.
  * Oricare dintre acestea încheie episodul, așa că repetăm bucla până când `terminated or truncated`.

De ce există două marcaje? După expirarea limitei de timp, bara ar fi putut continua să se echilibreze, așa că un algoritm de învățare poate folosi propria estimare a recompensei care urmează. Învățarea pe baza propriei estimări a recompensei viitoare, în loc să aștepți recompensele reale, se numește **bootstrap**. După o cădere nu se mai poate obține nimic, așa că nu există nimic de estimat. Veți întâlni din nou această idee în notebookurile actor-critic.

Acest exemplu rulează fără ecran și folosește o politică aleatorie, deci nu antrenează un agent. Pentru o fereastră vizuală, creați un mediu separat cu `render_mode="human"`; randarea necesită un ecran compatibil și dependențele classic-control.

> Multe tutoriale mai vechi au fost scrise pentru versiuni anterioare ale pachetului `gym` , în care `step()` returnează patru valori. Dacă vedeți `ValueError: too many values to unpack (expected 4)`, codul așteaptă patru valori; Gymnasium returnează cinci, așa cum se arată mai sus.

În exemplul de mai sus efectuăm o acțiune aleatorie la fiecare pas, motiv pentru care experimentul durează foarte puțin:

![CartPole care nu se echilibrează](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Scopul unui algoritm RL este să antreneze un model — așa-numita **politică** &pi; — care va returna acțiunea ca răspuns la o stare dată. Putem considera și că politica este probabilistică; de exemplu, pentru orice stare *s* și acțiune *a* va returna probabilitatea &pi;(*a*|*s*) de a efectua *a* în starea *s*.

## Algoritmul gradientului politicii

Cea mai evidentă modalitate de a modela o politică este crearea unei rețele neuronale care primește stările ca intrare și returnează acțiunile corespunzătoare (sau, mai exact, probabilitățile tuturor acțiunilor). Într-un fel, ar fi similară unei sarcini obișnuite de clasificare, cu o diferență majoră: nu știm dinainte ce acțiuni ar trebui să efectuăm la fiecare pas.

Ideea este să estimăm aceste probabilități. Pentru fiecare pas calculăm un **randament actualizat**: recompensa din acel pas plus recompensele viitoare, ponderate cu puteri succesive ale lui &gamma; (de exemplu, 0,99). Astfel, recompensele din viitorul mai îndepărtat au o pondere mai mică din perspectiva acelui pas. Actualizarea politicii mărește probabilitatea acțiunilor asociate unor randamente mai mari.

> Aflați mai multe despre algoritmul gradientului politicii și vedeți-l în acțiune în [notebookul exemplificativ](CartPole-RL-TF.ipynb).

## Algoritmul Actor-Critic

O versiune îmbunătățită a abordării gradientului politicii se numește **Actor-Critic**. Ideea principală este că rețeaua neuronală ar fi antrenată să returneze două lucruri:

* Politica, care determină ce acțiune să efectuăm. Această parte se numește **actor**
* Estimarea recompensei totale pe care ne așteptăm să o obținem în această stare — această parte se numește **critic**.

Spre deosebire de rolurile antagoniste dintr-un [GAN](../../4-ComputerVision/10-GANs/README.md), actorul și criticul cooperează: criticul estimează randamentul așteptat și ajută la antrenarea actorului. Aceștia pot partaja unele straturi ale rețelei.

Deoarece cunoaștem atât recompensele cumulative reale, cât și rezultatele returnate de critic în timpul experimentului, este relativ ușor să construim o funcție de pierdere care să minimizeze diferența dintre ele. Astfel obținem **pierderea criticului**. Putem calcula **pierderea actorului** folosind aceeași abordare ca în algoritmul gradientului politicii.

După rularea unuia dintre acești algoritmi, ne putem aștepta ca CartPole să se comporte astfel:

![un CartPole care se echilibrează](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL bazat pe valori: rețele Q profunde (DQN)

Metodele bazate pe gradientul politicii, inclusiv actor-critic, învață **politica** direct. O altă familie de algoritmi RL învață cât de **valoroasă** este fiecare acțiune, apoi deduce politica din acele valori.

Obiectul central este **funcția Q** (Q înseamnă *calitate*). *Q*(*s*, *a*) este recompensa totală actualizată pe care ne așteptăm să o obținem dacă efectuăm acțiunea *a* în starea *s*, și apoi continuăm să jucăm cât de bine putem. Dacă am cunoaște *Q*, politica ar fi banală — în fiecare stare am alege pur și simplu acțiunea cu cea mai mare valoare:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ În secțiunea Actor-Critic, *criticul* estima valoarea unei **stări** *V*(*s*). Funcția Q este similară, dar estimează valoarea unei **perechi stare-acțiune**, ceea ce ne permite să alegem între acțiuni fără un actor separat.

### Ecuația Bellman

Funcția Q are o proprietate recursivă utilă. Valoarea efectuării acțiunii *a* în starea *s* este recompensa *r* pe care o obținem imediat, plus valoarea actualizată a celei mai bune acțiuni în următoarea stare *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Aici &gamma; este același factor de actualizare pe care l-am folosit pentru gradientul politicii. Algoritmul clasic **Q-learning** stochează *Q* într-un tabel (un rând pentru fiecare stare, o coloană pentru fiecare acțiune) și ajustează repetat fiecare intrare în direcția părții drepte a acestei ecuații. Rata de învățare &alpha; controlează dimensiunea fiecărei actualizări:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Un tabel funcționează doar când există puține stări. În CartPole, starea constă din 4 numere continue, deci există infinit de multe stări. Ideea **rețelei Q profunde (DQN)** este să înlocuim tabelul cu o rețea neuronală care primește o stare și returnează câte o valoare Q pentru fiecare acțiune (pentru CartPole, două numere: „împinge la stânga” și „împinge la dreapta”). O antrenăm ca pe un model de regresie, unde ținta provine din ecuația Bellman:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Notebookul folosește **pierderea Huber** (`smooth_l1_loss` cu pragul implicit de 1): este pătratică pentru erori mici și liniară pentru erori mari, astfel că erorile mari ocazionale au o influență mai mică decât în cazul erorii pătratice. Doar `terminated` limitează recompensa viitoare. Trunchierea din cauza limitei de timp încheie bucla episodului, dar permite în continuare bootstrap-ul pornind de la observația finală.

### Trucuri care fac DQN să funcționeze

Antrenarea unei rețele pe propriile predicții este instabilă, deoarece ținta se schimbă continuu în timp ce învățăm și deoarece pașii consecutivi ai unui episod sunt puternic corelați (spre deosebire de exemplele amestecate aleatoriu într-un set de date obișnuit). Algoritmul DQN, făcut celebru de [rezultatele DeepMind în jocurile Atari](https://www.nature.com/articles/nature14236), folosește trei elemente pentru a rezolva această problemă:

* **Memoria de rejucare**. Stocăm fiecare tranziție (*s*, *a*, *r*, *s'*, *terminated*) într-o memorie mare și antrenăm pe mini-loturi aleatorii extrase din aceasta. Astfel se reduce corelația dintre exemplele dintr-un lot și putem refolosi fiecare experiență de mai multe ori.
* **Rețea-țintă**. Păstrăm o a doua copie a rețelei, folosită doar pentru a calcula țintele, și o actualizăm lent (copiem ponderile din când în când sau le ajustăm puțin la fiecare pas). Ținta rămâne neschimbată o perioadă, ceea ce face problema de regresie mult mai stabilă.
* **&epsilon;explorare epsilon-greedy**. Cu probabilitatea &epsilon; efectuăm o acțiune aleatorie; în caz contrar, efectuăm acțiunea cu cea mai mare valoare Q. Începem cu &epsilon; aproape de 1 (în principal **explorare**) și o reducem treptat (din ce în ce mai mult **exploatare**), ceea ce reprezintă exact echilibrul discutat la începutul acestei lecții.

### Metode bazate pe valori vs. metode bazate pe politică

| | **Bazate pe valori** (Q-learning, DQN) | **Bazate pe politică** (Gradientul politicii, Actor-Critic) |
|---|---|---|
| Ce învață rețeaua | Valoarea Q a fiecărei acțiuni | Probabilitatea fiecărei acțiuni (și, pentru actor-critic, valoarea stării) |
| Cum alegem o acțiune | Cea mai mare valoare Q (politica este *implicită*) | Eșantionare din rețeaua de politică (politica este *explicită*) |
| Spațiul acțiunilor | Doar acțiuni discrete (trebuie să calculăm maximul dintre acțiuni) | Discrete sau continue |
| Explorare | &epsilon;epsilon-greedy, adăugată manual | Provine din caracterul aleatoriu al politicii înseși |
| Reutilizarea datelor | Ridicată — experiențele vechi rămân utile (memoria de rejucare) | Scăzută — de regulă, fiecare experiență este folosită pentru o singură actualizare |
| Punct slab tipic | Poate fi instabilă și sensibilă la hiperparametri | Varianță ridicată; sunt necesare multe episoade |

**Pe care ar trebui să o alegi??** DQN este o opțiune pentru un număr mic de acțiuni discrete, cum ar fi împingerea căruciorului CartPole la stânga sau la dreapta. Pentru acțiuni continue, precum cuplul unei articulații robotice, luați în considerare o metodă bazată pe gradientul politicii sau actor-critic, concepută pentru acțiuni continue. Tabelul descrie aceste implementări introductive, nu toate variantele fiecărei metode.

## ✍️ Exerciții: Gradientul politicii, Actor-Critic și DQN

Continuați să învățați folosind următoarele notebookuri:

* [RL în TensorFlow](CartPole-RL-TF.ipynb)
* [RL în PyTorch](CartPole-RL-PyTorch.ipynb)
* [Rețea Q profundă (DQN) în PyTorch](CartPole-DQN-PyTorch.ipynb)

### Înregistrare a execuției DQN

**EXECUTAT-COMPLET, 12 decembrie 2026:** Toate cele 11 celule de cod au rulat într-un container Docker Linux nou, fără acces la rețea, cu Python 3.12.16, PyTorch 2.15.0+cu132 (Doar CPU), Gymnasium 1.4.0, NumPy 1.26.4 și Matplotlib 3.9.4. Containerul avea o limită de două procesoare; PyTorch a folosit un singur fir CPU. Antrenarea cu seed 0 a rulat toate cele 400 de episoade și 46.301 de pași în mediu. Antrenarea a durat 83,2 secunde; întregul notebook a durat 89,688 secunde.

Cea mai bună medie de antrenare pe 20 de episoade a punctului de control selectat a fost 282,4. În 10 episoade separate de evaluare (cu semințele 10000-10009), politica greedy a obținut o recompensă medie de 277,6, o abatere standard de 60,3 și valori între 188 și 420. Linia de bază aleatorie pe 50 de episoade (cu semințele 10000-10049) a obținut o medie de 20,2, o abatere standard de 8,0 și valori între 9 și 50. Notebookul include rezultatele reale și graficul antrenării. Această rulare a fost mai bună decât acțiunile aleatorii, dar **nu** a rezolvat problema CartPole în limita de 500 de pași.

**NEEXECUTAT:** Execuția pe GPU, redarea interactivă, alte sisteme de operare și experimentele opționale de provocare. Aceste rezultate descriu o singură sămânță de antrenare, nu fiabilitatea pe mai multe semințe și nici nu garantează același rezultat pe alt computer.

## Alte sarcini de RL

În prezent, învățarea prin recompensă este un domeniu de cercetare în plină dezvoltare. Iată câteva exemple interesante de învățare prin recompensă:

* Să înveți un computer să joace **jocuri Atari**. Un agent poate folosi imaginile de pe ecran ca observații, iar un CNN poate extrage caracteristici; mediul furnizează recompensa. Mediile Atari necesită un `ale-py` pachet separat; consultă [ghidul de instalare pentru Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Să înveți un computer să joace jocuri de societate, precum șah și Go. În 2017, **AlphaZero** a învățat șah, shogi și Go de la zero, jucând împotriva sa și îmbunătățindu-se la fiecare pas.
* În industrie, RL este folosit pentru a crea sisteme de control prin simulare. Microsoft Project Bonsai a fost conceput în acest scop, dar nu mai este disponibil (pagina produsului a fost eliminată).

## Concluzie

Am prezentat trei moduri de a antrena agenți pe baza recompenselor: gradientul politicii, învățarea actor-critic și rețelele Deep Q-Network. Rezultatele depind de mediu, algoritm și alegerile aleatorii, așa că o rulare de antrenare nu reușește întotdeauna. Acest lucru este normal în învățarea prin recompensă, iar reluarea antrenării cu mai multe date sau cu alte setări face parte din proces.

Pentru a evalua corect un agent:

* Notează versiunile bibliotecilor, hiperparametrii, mediul și semințele aleatorii folosite.
* Testează politica antrenată în episoade separate, cu semințe pe care nu le-ai folosit la antrenare.
* Compar-o cu un agent care alege acțiuni aleatorii.
* Raportează media și dispersia recompenselor obținute în multe episoade și mai multe rulări de antrenare, nu doar cel mai bun scor.

Semințele fac o rulare mai ușor de reprodus, dar rezultatele pot diferi totuși pe alte configurații hardware sau software.

Acesta este doar începutul călătoriei tale în domeniul RL. Provocarea și Tema de mai jos îți oferă ocazia să exersezi, iar un curs separat este cea mai bună modalitate de a aprofunda subiectul.

## 🚀 Provocare

Explorează aplicațiile enumerate în secțiunea „Alte sarcini de RL” și încearcă să implementezi una dintre ele!

## [Test după curs](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Recapitulare și studiu individual

Află mai multe despre învățarea clasică prin recompensă în cadrul [Curriculumului nostru de învățare automată pentru începători](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Urmărește [acest videoclip grozav](https://www.youtube.com/watch?v=qv6UVOQ0F44) despre cum poate un computer să învețe să joace Super Mario.

## Temă: [Antrenează un Mountain Car](lab/README.md)

Obiectivul acestei teme este să antrenezi un agent într-un alt mediu Gymnasium: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->