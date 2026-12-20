# Globoko spodbujevalno učenje

Spodbujevalno učenje (RL) velja za eno od osnovnih paradigem strojnega učenja, poleg nadzorovanega in nenadzorovanega učenja. Pri nadzorovanem učenju se zanašamo na nabor podatkov z znanimi izidi, RL pa temelji na **učenju z delom**. Ko na primer prvič zaženemo računalniško igro, jo začnemo igrati, čeprav ne poznamo pravil, in kmalu lahko izboljšamo svoje spretnosti že samo z igranjem in prilagajanjem svojega vedenja.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Za izvajanje RL potrebujemo:

* Okolje **okolje** ali **simulator** ki določa pravila igre. V simulatorju bi morali imeti možnost izvajati poskuse in opazovati rezultate.
* Nekaj **Funkcija nagrajevanja**, ki pokaže, kako uspešen je bil naš poskus. Pri učenju igranja računalniške igre bi bila nagrada naš končni rezultat.

Agent uporablja nagrade za prilagajanje svojega vedenja skozi številne epizode, čeprav ni nujno, da se posamezne epizode izboljšujejo. Nekatera okolja posredujejo povratne informacije po vsakem dejanju, druga pa zagotavljajo redke ali zakasnjene nagrade. Ena sama nagrada ne pokaže vedno, koliko je prejšnje dejanje prispevalo h končnemu izidu.

Pri RL običajno izvedemo veliko poskusov. Med vsakim poskusom moramo najti ravnovesje med sledenjem optimalni strategiji, ki smo se je doslej naučili (**izkoriščanjem**) in raziskovanjem novih možnih stanj (**raziskovanjem**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) je vzdrževani naslednik OpenAI Gym. Zagotavlja skupen vmesnik za okolja, kot sta CartPole in Mountain Car; nekatera okolja zahtevajo dodatne pakete. Za nastavitev glejte [osnovni priročnik za uporabo](https://gymnasium.farama.org/introduction/basic_usage/) .

> Spodnji zvezki za CartPole uporabljajo Gymnasium. Eden uporablja TensorFlow, dva pa PyTorch. Za neobvezno vizualizacijo potrebujete `classic-control` dodatek (`pip install "gymnasium[classic-control]"`) in zaslon. Rezultati učenja se med zagoni razlikujejo, zato bo agent morda potreboval še več učenja, preden bo drog ohranjal v ravnovesju.

## Uravnoteženje CartPole

Verjetno ste že vsi videli sodobne naprave za ohranjanje ravnotežja, kot sta *Segway* ali *Gyroscooters*. Samodejno ohranjajo ravnotežje s prilagajanjem koles glede na signal merilnika pospeška ali žiroskopa. V tem razdelku se bomo naučili rešiti podoben problem – uravnotežiti drog. Podobno je položaju, ko cirkuški nastopač uravnava drog na roki, le da se pri tem uravnavanju droga gibanje odvija samo v eni dimenziji.

Poenostavljena različica uravnoteženja je znana kot problem **CartPole** . V svetu CartPole imamo vodoravni voziček, ki se lahko premika levo ali desno, cilj pa je uravnotežiti navpični drog na njem, medtem ko se premika.

<img alt="a cartpole" src="../../../../../translated_images/sl/cartpole.f52a67f27e058170.webp" width="200"/>

Za ustvarjanje in uporabo tega okolja potrebujemo nekaj vrstic kode Python:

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

Do vsakega okolja dostopamo na povsem enak način:
* `env.reset()` začne epizodo. Vrne prvo opazovanje in `info` slovar z dodatnimi informacijami.
* `env.step(action)` izvede dejanje in vrne pet vrednosti: naslednje opazovanje, nagrado, `terminated`, `truncated` ter `info`.
  * `terminated` je `True` ko naloga doseže končno stanje. V CartPole se to zgodi, ko se drog preveč nagne ali se voziček preveč oddalji od središča.
  * `truncated` je `True` ko epizodo ustavi zunanja omejitev, na primer največje število korakov.
  * Oboje konča epizodo, zato ponavljamo zanko, dokler `terminated or truncated`.

Zakaj dve zastavici? Po poteku časovne omejitve bi drog lahko še naprej ostal v ravnovesju, zato lahko učni algoritem uporabi lastno oceno prihodnje nagrade. Učenje na podlagi lastne ocene prihodnje nagrade namesto čakanja na dejanske nagrade se imenuje **bootstrapiranje**. Po padcu ni več mogoče pridobiti ničesar, zato ni ničesar za ocenjevanje. S to zamislijo se boste znova srečali v zvezkih o akterju in kritiku.

Ta primer se izvaja brez zaslona in uporablja naključno politiko, zato agenta ne uči. Za vizualno okno ustvarite ločeno okolje z `render_mode="human"`; za upodabljanje potrebujete združljiv zaslon in odvisnosti classic-control.

> Številne starejše vadnice so bile napisane za starejše različice paketa `gym` , v katerih `step()` vrne štiri vrednosti. Če vidite `ValueError: too many values to unpack (expected 4)`, koda pričakuje štiri vrednosti; Gymnasium vrne pet, kot je prikazano zgoraj.

V zgornjem primeru pri vsakem koraku izvedemo naključno dejanje, zato je poskus zelo kratek:

![neuravnoteženi CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Cilj algoritma RL je naučiti model – tako imenovano **politiko** &pi; – ki kot odziv na dano stanje vrne dejanje. Politiko lahko obravnavamo tudi kot verjetnostno; na primer za poljubno stanje *s* in dejanje *a* vrne verjetnost &pi;(*a*|*s*) da izvedemo *a* v stanju *s*.

## Algoritem gradienta politike

Najbolj očiten način modeliranja politike je ustvariti nevronsko mrežo, ki kot vhod sprejme stanja in vrne ustrezna dejanja (oziroma verjetnosti vseh dejanj). V nekem smislu bi bilo to podobno običajni nalogi razvrščanja, z bistveno razliko: vnaprej ne vemo, katera dejanja bi morali izvesti v posameznih korakih.

Zamisel je oceniti te verjetnosti. Za vsak korak izračunamo **diskontirani donos**: nagrado v tem koraku in prihodnje nagrade, utežene z zaporednimi potencami vrednosti &gamma; (na primer 0,99). Tako imajo nagrade, ki jih prejmemo dlje v prihodnosti, z vidika tega koraka manjšo težo. Posodobitev politike poveča verjetnost dejanj, povezanih z večjimi donosi.

> Več o algoritmu gradienta politike in njegovem delovanju si oglejte v [zglednem zvezku](CartPole-RL-TF.ipynb).

## Algoritem akter-kritik

Izboljšana različica pristopa gradienta politike se imenuje **akter-kritik**. Njegova glavna zamisel je, da nevronsko mrežo učimo vračati dve stvari:

* Politiko, ki določa, katero dejanje izvesti. Ta del se imenuje **akter**
* Oceno skupne nagrade, ki jo lahko pričakujemo v tem stanju – ta del se imenuje **kritik**.

V nasprotju z nasprotujočima si vlogama v [GAN](../../4-ComputerVision/10-GANs/README.md), akter in kritik sodelujeta: kritik oceni pričakovani donos in pomaga učiti akterja. Lahko si delita nekatere plasti mreže.

Ker poznamo tako dejanske kumulativne nagrade kot rezultate, ki jih je med poskusom vrnil kritik, lahko razmeroma preprosto sestavimo funkcijo izgube, ki zmanjša razliko med njimi. Tako dobimo **izgubo kritika**. Izračunamo lahko **izgubo akterja** po enakem pristopu kot pri algoritmu gradienta politike.

Po zagonu enega od teh algoritmov lahko pričakujemo, da se bo naš CartPole obnašal takole:

![uravnoteženi CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## Vrednostno RL: globoke Q-mreže (DQN)

Metode gradienta politike, vključno z akterjem in kritikom, se naučijo **politike** neposredno. Druga družina algoritmov RL se nauči, kako **vredna** je posamezna akcija, nato pa iz teh vrednosti izpelje politiko.

Osrednji objekt je **funkcija Q** (Q pomeni *kakovost*). *Q*(*s*, *a*) je skupna diskontirana nagrada, ki jo pričakujemo, če izvedemo dejanje *a* v stanju *s*, in nato nadaljujemo z igro po svojih najboljših močeh. Če bi poznali *Q*, bi bila politika preprosta – v vsakem stanju bi izbrali dejanje z najvišjo vrednostjo:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ V razdelku o akterju in kritiku je *kritik* ocenil vrednost **stanja** *V*(*s*). Funkcija Q je podobna, vendar ocenjuje vrednost para **stanje-dejanje**, , kar nam omogoča izbiro med dejanji brez ločenega akterja.

### Bellmanova enačba

Funkcija Q ima uporabno rekurzivno lastnost. Vrednost izvedbe dejanja *a* v stanju *s* je nagrada *r* ki jo dobimo takoj, plus diskontirana vrednost najboljšega dejanja v naslednjem stanju *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Tu je &gamma; isti diskontni faktor, kot smo ga uporabili pri gradientu politike. Klasični **Q-learning** shrani *Q* v tabelo (ena vrstica za vsako stanje in en stolpec za vsako dejanje) ter vsak vnos večkrat nekoliko približa desni strani te enačbe. Stopnja učenja &alpha; določa velikost vsake posodobitve:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Tabela deluje le, kadar je stanj malo. V CartPole je stanje sestavljeno iz štirih zveznih števil, zato je možnih neskončno stanj. Zamisel **globoke Q-mreže (DQN)** je zamenjati tabelo z nevronsko mrežo, ki sprejme stanje in vrne vrednost Q za vsako dejanje (pri CartPole sta to dve vrednosti: »potisni levo« in »potisni desno«). Učimo jo kot regresijski model, pri katerem cilj izhaja iz Bellmanove enačbe:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Zvezek uporablja **Huberjevo izgubo** (`smooth_l1_loss` s privzetim pragom 1): pri majhnih napakah je kvadratna, pri velikih pa linearna, zato imajo občasne velike napake manjši vpliv kot pri kvadratni napaki. Samo `terminated` konča prihodnjo nagrado. Prekinitev zaradi časovne omejitve konča zanko epizode, vendar še vedno omogoča bootstrapiranje na podlagi končnega opazovanja.

### Triki, zaradi katerih DQN deluje

Učenje mreže na podlagi njenih lastnih napovedi je nestabilno, ker se cilj med učenjem nenehno spreminja, pa tudi zato, ker so zaporedni koraki ene epizode močno povezani (za razliko od premešanih primerov v običajnem naboru podatkov). Algoritem DQN, ki so ga proslavili [rezultati DeepMinda pri igrah Atari](https://www.nature.com/articles/nature14236), uporablja tri sestavine za obvladovanje tega:

* **Medpomnilnik ponovitev**. Vsak prehod shranimo (*s*, *a*, *r*, *s'*, *terminated*) v velik pomnilnik in učimo na majhnih naključnih paketih iz njega. To zmanjša povezanost med primeri v paketu in nam omogoča večkratno uporabo vsake izkušnje.
* **Ciljna mreža**. Ohranjamo drugo kopijo mreže, ki jo uporabljamo samo za izračun ciljev, in jo posodabljamo počasi (uteži občasno kopiramo ali pa jih pri vsakem koraku nekoliko prilagodimo). Cilj nekaj časa ostane nespremenjen, zaradi česar je regresijski problem precej stabilnejši.
* **&epsilon;Raziskovanje z metodo ε-greedy**. Z verjetnostjo &epsilon; izvedemo naključno dejanje, sicer pa dejanje z najvišjo vrednostjo Q. Začnemo z vrednostjo &epsilon; blizu 1 (večinoma **raziskovanjem**) in jo postopoma zmanjšujemo (vedno bolj **izkoriščanjem**), kar je natanko ravnovesje, o katerem smo govorili na začetku te lekcije.

### Vrednostne in na politiki temelječe metode

| | **Vrednostne metode** (Q-learning, DQN) | **Metode, ki temeljijo na politiki** (Gradient politike, akter-kritik) |
|---|---|---|
| Kaj se nauči mreža | Vrednost Q za vsako dejanje | Verjetnost vsakega dejanja (pri akterju in kritiku pa tudi vrednost stanja) |
| Kako izberemo dejanje | Najvišja vrednost Q (politika je *implicitna*) | Vzorčimo iz mreže politike (politika je *eksplicitna*) |
| Prostor dejanj | Samo diskretna dejanja (izračunati moramo maksimum po dejanjih) | Diskretna ali zvezna |
| Raziskovanje | &epsilon;ε-greedy, dodano ročno | Izhaja iz naključnosti same politike |
| Ponovna uporaba podatkov | Velika – stare izkušnje ostanejo uporabne (medpomnilnik ponovitev) | Majhna – vsaka izkušnja se običajno uporabi za eno posodobitev |
| Značilna slabost | Lahko je nestabilna in občutljiva na hiperparametre | Velika varianca, potrebnih je veliko epizod |

**Katerega izbrati??** DQN je možnost, kadar imamo majhen nabor diskretnih dejanj, na primer potiskanje vozička CartPole levo ali desno. Pri zveznih dejanjih, kot je navor robotskega sklepa, razmislite o metodi gradienta politike ali akter-kritik, zasnovani za zvezna dejanja. Tabela opisuje te uvodne izvedbe, ne pa vseh različic posameznih metod.

## ✍️ Vaje: gradient politike, akter-kritik in DQN

Nadaljujte učenje v naslednjih zvezkih:

* [RL v TensorFlow](CartPole-RL-TF.ipynb)
* [RL v PyTorch](CartPole-RL-PyTorch.ipynb)
* [Globoka Q-mreža (DQN) v PyTorch](CartPole-DQN-PyTorch.ipynb)

### Zapis izvajanja DQN

**IZVEDENO-V CELOTI, 12. december 2026:** Vseh 11 kodnih celic se je izvedlo v svežem vsebniku Linux Docker brez dostopa do omrežja, s Pythonom 3.12.16, PyTorch 2.15.0+cu132 (samo CPE), Gymnasium 1.4.0, NumPy 1.26.4 in Matplotlib 3.9.4. Vsebnik je imel omejitev dveh jeder CPE; PyTorch je uporabljal eno nit CPE. Učenje z začetnim semenom 0 je izvedlo vseh 400 epizod in 46.301 korakov okolja. Učenje je trajalo 83,2 sekunde; celoten zvezek pa 89,688 sekunde.

Najboljše povprečje učenja v 20 epizodah za izbrano kontrolno točko je bilo 282,4. V 10 ločenih epizodah vrednotenja (z semeni 10000–10009), je pohlepna politika dosegla povprečno nagrado 277,6, standardni odklon 60,3 in razpon 188–420. Osnovna politika z naključnimi dejanji je v 50 epizodah (s semeni 10000–10049) dosegla povprečje 20,2, standardni odklon 8,0 in razpon 9–50. Beležnica vključuje dejanske izpise in graf učenja. Ta zagon je bil uspešnejši od naključnih dejanj, vendar **ni** rešil CartPole pri omejitvi 500 korakov.

**NI ZAGNANO:** Izvajanje na GPU-ju, interaktivno upodabljanje, drugi operacijski sistemi in izbirni poskusi z izzivi. Ti rezultati opisujejo en učni poskus z enim semenom, ne pa zanesljivosti pri različnih semenih ali zagotovila, da bodo enaki rezultati doseženi na drugem računalniku.

## Druge naloge RL

Učenje z okrepitvijo je danes hitro rastoče raziskovalno področje. Nekaj zanimivih primerov učenja z okrepitvijo:

* Naučiti računalnik igrati **igre Atari**. Opazovanja agenta so lahko slike zaslona, iz katerih CNN izlušči značilke; okolje zagotavlja nagrado. Okolja Atari zahtevajo ločen `ale-py` paket; glejte [vodnik za namestitev Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Naučiti računalnik igrati namizne igre, kot sta šah in Go. Leta 2017 se je **AlphaZero** iz nič naučil igrati šah, šogi in Go, tako da je igral sam proti sebi in se izboljševal z vsako potezo.
* V industriji se RL uporablja za ustvarjanje nadzornih sistemov na podlagi simulacij. Microsoftov Project Bonsai je bil ustvarjen za ta namen, vendar ni več na voljo (njegova stran izdelka je bila odstranjena).

## Zaključek

Predstavili smo tri načine učenja agentov na podlagi nagrad: gradientne metode za politiko, učenje akter–kritik in globoke Q-mreže. Rezultati so odvisni od okolja, algoritma in naključnih odločitev, zato učni poskus ni vedno uspešen. To je pri učenju z okrepitvijo običajno; ponavljanje poskusa z daljšim učenjem ali drugačnimi nastavitvami je del dela.

Za pošteno oceno agenta:

* Zapišite različice knjižnic, hiperparametre, okolje in naključna semena, ki ste jih uporabili.
* Naučeno politiko preizkusite v ločenih epizodah s semeni, ki jih niste uporabili pri učenju.
* Primerjajte jo z agentom, ki izbira naključna dejanja.
* Poročajte o povprečju in razpršenosti donosov v številnih epizodah in več učnih poskusih, ne le o svojem najboljšem rezultatu.

Semena olajšajo ponovitev poskusa, vendar se lahko rezultati še vedno razlikujejo na drugi strojni ali programski opremi.

To je šele začetek vaše poti v RL. Izziv in spodnja naloga vam omogočata vajo, za poglobljen študij pa je najboljši ločen tečaj.

## 🚀 Izziv

Raziščite uporabe, navedene v razdelku »Druge naloge RL«, in poskusite eno od njih implementirati!

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Ponovitev in samostojni študij

Več o klasičnem učenju z okrepitvijo izveste v našem [učnem programu Strojno učenje za začetnike](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Oglejte si [ta odličen videoposnetek](https://www.youtube.com/watch?v=qv6UVOQ0F44) o tem, kako se lahko računalnik nauči igrati Super Mario.

## Naloga: [Naučite Mountain Car](lab/README.md)

Cilj te naloge je naučiti agenta v drugem okolju Gymnasium: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->