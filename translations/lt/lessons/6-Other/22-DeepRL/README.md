# Giluminis pastiprinamasis mokymasis

Pastiprinamasis mokymasis (RL) laikomas viena pagrindinių mašininio mokymosi paradigmų greta prižiūrimojo ir neprižiūrimojo mokymosi. Prižiūrimojo mokymosi atveju remiamės duomenų rinkiniu su žinomais rezultatais, o RL grindžiamas **mokymusi veikiant**. Pavyzdžiui, pirmą kartą pamatę kompiuterinį žaidimą pradedame žaisti net nežinodami taisyklių ir netrukus vien žaisdami bei koreguodami savo elgesį išmokstame žaisti geriau.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Kad galėtume taikyti RL, mums reikia:

* Aplinka **aplinkos** arba **simuliatoriaus** kuriame nustatytos žaidimo taisyklės. Turėtume galėti vykdyti eksperimentus simuliatoriuje ir stebėti rezultatus.
* Tam tikros **atlygio funkcijos**, kuri parodytų, kaip sėkmingai pavyko atlikti eksperimentą. Mokantis žaisti kompiuterinį žaidimą, atlygis būtų galutinis rezultatas.

Agentas naudoja atlygius savo elgesiui koreguoti per daugelį epizodų, nors nebūtina, kad kiekvienas atskiras epizodas būtų geresnis už ankstesnį. Kai kurios aplinkos pateikia grįžtamąjį ryšį po kiekvieno veiksmo, o kitos skiria retus arba uždelstus atlygius. Vienas atlygis ne visada parodo, kiek ankstesnis veiksmas prisidėjo prie galutinio rezultato.

Taikydami RL paprastai atliekame daug eksperimentų. Kiekvieno eksperimento metu turime rasti pusiausvyrą tarp iki šiol išmoktos optimalios strategijos laikymosi (**išnaudojimo**) ir naujų galimų būsenų tyrinėjimo (**tyrinėjimo**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) yra aktyviai palaikomas OpenAI Gym įpėdinis. Jis suteikia bendrą sąsają su tokiomis aplinkomis kaip CartPole ir Mountain Car; kai kurioms aplinkoms reikia papildomų paketų. Žr. [pagrindinio naudojimo vadovą](https://gymnasium.farama.org/introduction/basic_usage/) ir sužinokite, kaip paruošti aplinką.

> Toliau pateiktuose CartPole bloknotuose naudojama Gymnasium. Viename naudojama TensorFlow, o kituose dviejuose – PyTorch. Pasirinktinei vizualizacijai reikia `classic-control` papildomo paketo (`pip install "gymnasium[classic-control]"`) ir ekrano. Mokymo rezultatai skiriasi kiekvieno paleidimo metu, o agentui gali reikėti daugiau mokymo, kad jis išlaikytų stulpą pusiausvyrą.

## CartPole balansavimas

Tikriausiai visi matėte šiuolaikinius balansavimo įrenginius, tokius kaip *Segway* arba *giroskopiniai paspirtukai*. Jie gali automatiškai išlaikyti pusiausvyrą, reaguodami į akselerometro arba giroskopo signalą ir atitinkamai koreguodami ratų padėtį. Šiame skyriuje išmoksime spręsti panašią problemą – išlaikyti stulpą pusiausvyrą. Tai panašu į situaciją, kai cirko artistas turi išlaikyti stulpą ant rankos, tik čia stulpas balansuojamas tik vienoje dimensijoje.

Supaprastintas balansavimo uždavinys vadinamas **CartPole** problema. CartPole aplinkoje turime horizontalią platformą, galinčią judėti į kairę arba į dešinę, o tikslas – išlaikyti ant jos vertikalų stulpą, platformai judant.

<img alt="a cartpole" src="../../../../../translated_images/lt/cartpole.f52a67f27e058170.webp" width="200"/>

Šiai aplinkai sukurti ir naudoti reikia kelių Python kodo eilučių:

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

Kiekvieną aplinką galima pasiekti lygiai taip pat:
* `env.reset()` pradeda epizodą. Grąžinamas pirmasis stebėjimas ir `info` žodynas su papildoma informacija.
* `env.step(action)` atlieka veiksmą ir grąžina penkias reikšmes: kitą stebėjimą, atlygį, `terminated`, `truncated` bei `info`.
  * `terminated` reiškia `True` kai užduotis pasiekia galinę būseną. CartPole aplinkoje taip nutinka, kai stulpas per daug pakrypsta arba vežimėlis per toli nutolsta nuo centro.
  * `truncated` reiškia `True` kai išorinė riba, pavyzdžiui, maksimalus žingsnių skaičius, sustabdo epizodą.
  * Bet kuri iš šių sąlygų užbaigia epizodą, todėl kartojame ciklą, kol `terminated or truncated`.

Kam reikalingos dvi vėliavėlės? Pasibaigus laiko limitui stulpas galėjo ir toliau išlaikyti pusiausvyrą, todėl mokymosi algoritmas gali naudoti savo įvertį apie dar galimą gauti atlygį. Mokymasis remiantis savo būsimo atlygio įverčiu, užuot laukus tikrųjų atlygių, vadinamas **bootstrap metodu**. Nukritus daugiau nieko nebegalima laimėti, todėl nėra ko vertinti. Su šia idėja dar susidursite actor-critic bloknotuose.

Šis pavyzdys veikia be ekrano ir naudoja atsitiktinę strategiją, todėl agentas nėra mokomas. Norėdami matyti vizualizaciją atskirame lange, sukurkite atskirą aplinką naudodami `render_mode="human"`; atvaizdavimui reikia suderinamo ekrano ir classic-control priklausomybių.

> Daugelis senesnių vadovėlių buvo parašyti ankstesnėms `gym` paketo versijoms, kuriose `step()` grąžina keturias reikšmes. Jei matote `ValueError: too many values to unpack (expected 4)`, kodas tikisi keturių reikšmių; kaip parodyta pirmiau, Gymnasium grąžina penkias.

Pateiktame pavyzdyje kiekviename žingsnyje atliekame atsitiktinį veiksmą, todėl eksperimentas trunka labai trumpai:

![nebalansuojantis CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

RL algoritmo tikslas – išmokyti modelį, vadinamą **strategija** &pi; – kuris, gavęs būseną, grąžins veiksmą. Strategiją taip pat galima laikyti tikimybine, t. y. bet kuriai būsenai *s* ir veiksmui *a* ji grąžins tikimybę &pi;(*a*|*s*) kad turėtume atlikti veiksmą *a* būsenoje *s*.

## Strategijos gradientų algoritmas

Akivaizdžiausias būdas modeliuoti strategiją – sukurti neuroninį tinklą, kuris priimtų būsenas kaip įvestį ir grąžintų atitinkamus veiksmus (tiksliau, visų veiksmų tikimybes). Tam tikra prasme tai būtų panašu į įprastą klasifikavimo užduotį, tačiau yra vienas esminis skirtumas – iš anksto nežinome, kokius veiksmus turėtume atlikti kiekviename žingsnyje.

Čia siekiama įvertinti tas tikimybes. Kiekviename žingsnyje apskaičiuojame **diskontuotą grąžą**: t. y. to žingsnio atlygį ir būsimus atlygius, kuriems priskiriami paeiliui didėjantys laipsniai &gamma; (pavyzdžiui, 0,99). Taigi, šio žingsnio požiūriu, tolimesni ateities atlygiai turi mažesnį svorį. Strategijos atnaujinimas padidina veiksmų, susijusių su didesne grąža, tikimybę.

> Daugiau apie strategijos gradientų algoritmą ir jo veikimą sužinosite [pavyzdiniame bloknote](CartPole-RL-TF.ipynb).

## Actor-Critic algoritmas

Patobulinta strategijos gradientų metodo versija vadinama **Actor-Critic**. Pagrindinė jo idėja – išmokyti neuroninį tinklą grąžinti du dalykus:

* Strategiją, kuri nustato, kokį veiksmą atlikti. Ši dalis vadinama **actor (veikėju)**
* Bendro atlygio, kurį galime tikėtis gauti šioje būsenoje, įvertį – ši dalis vadinama **critic (kritiku)**.

Skirtingai nuo priešiškų vaidmenų [GAN](../../4-ComputerVision/10-GANs/README.md)modelyje, actor ir critic bendradarbiauja: critic įvertina tikėtiną grąžą ir padeda mokyti actor. Jų tinklo sluoksniai gali būti bendri.

Kadangi žinome ir tikruosius sukauptus atlygius, ir eksperimento metu critic grąžintus rezultatus, nesunku sukurti nuostolio funkciją, kuri sumažintų jų skirtumą. Taip gautume **critic nuostolį**. Galime apskaičiuoti **actor nuostolį** taikydami tą patį metodą kaip ir strategijos gradientų algoritme.

Paleidę vieną iš šių algoritmų galime tikėtis, kad CartPole elgsis taip:

![balansuojantis CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## Vertėmis grindžiamas RL: gilieji Q tinklai (DQN)

Strategijos gradientų metodai, įskaitant actor-critic, tiesiogiai išmoksta **strategiją** . Kita RL algoritmų šeima išmoksta, kiek **vertingas** yra kiekvienas veiksmas, ir tada iš šių verčių išveda strategiją.

Pagrindinis objektas yra **Q funkcija** (Q reiškia *kokybę*). *Q*(*s*, *a*) yra bendra diskontuota grąža, kurią tikimės gauti atlikę veiksmą *a* būsenoje *s*, ir tada žaisdami kuo geriau. Jei žinotume *Q*, strategiją būtų lengva nustatyti – kiekvienoje būsenoje tiesiog pasirinktume didžiausios vertės veiksmą:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Actor-Critic skyriuje *critic* įvertino **būsenos** *V*(*s*)vertę. Q funkcija panaši, bet ji įvertina **būsenos ir veiksmo poros**, vertę, todėl galime rinktis veiksmą nenaudodami atskiro actor.

### Bellmano lygtis

Q funkcija pasižymi patogia rekursine savybe. Veiksmo vertė *a* būsenoje *s* yra atlygis *r* kurį gauname iškart, ir diskontuota geriausio veiksmo vertė kitoje būsenoje *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Čia &gamma; yra tas pats diskonto koeficientas, kurį naudojome strategijos gradientams. Klasikinis **Q mokymasis** saugo *Q* lentelėje (po vieną eilutę kiekvienai būsenai ir po vieną stulpelį kiekvienam veiksmui) ir pakartotinai pastumia kiekvieną įrašą link dešiniosios šios lygties pusės. Mokymosi sparta &alpha; nustato kiekvieno atnaujinimo dydį:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Lentelė tinka tik tada, kai būsenų nedaug. CartPole būsena susideda iš 4 tolydžiųjų skaičių, todėl būsenų yra be galo daug. Idėja, kuria grindžiamas **gilusis Q tinklas (DQN)** – pakeisti lentelę neuroniniu tinklu, kuris priima būseną ir grąžina po vieną Q reikšmę kiekvienam veiksmui (CartPole aplinkoje – dvi reikšmes: „stumti į kairę“ ir „stumti į dešinę“). Jį mokome kaip regresijos modelį, kurio tikslinės reikšmės gaunamos iš Bellmano lygties:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Bloknote naudojamas **Huber nuostolis** (`smooth_l1_loss` su numatytąja 1 riba): esant mažoms paklaidoms jis yra kvadratinis, o esant didelėms – tiesinis, todėl kartais pasitaikančios didelės paklaidos turi mažesnę įtaką nei naudojant kvadratinę paklaidą. Tik `terminated` nutraukimas užbaigia būsimų atlygių kaupimą. Dėl laiko limito epizodo ciklas baigiasi, tačiau iš galutinio stebėjimo vis tiek galima atlikti bootstrap įvertį.

### Gudrybės, padedančios DQN veikti

Mokyti tinklą pagal jo paties prognozes nestabilu, nes mokymosi metu tikslinė reikšmė nuolat kinta, o gretimi vieno epizodo žingsniai yra labai tarpusavyje susiję (kitaip nei sumaišyti pavyzdžiai įprastame duomenų rinkinyje). DQN algoritmas, išgarsėjęs dėl [DeepMind rezultatų Atari žaidimuose](https://www.nature.com/articles/nature14236), šiai problemai spręsti naudoja tris dalykus:

* **Pakartojimo buferis**. Saugojame kiekvieną perėjimą (*s*, *a*, *r*, *s'*, *terminated*) didelėje atmintyje ir mokome tinklą mažomis atsitiktinėmis jų partijomis. Tai sumažina pavyzdžių tarpusavio priklausomybę partijoje ir leidžia tą pačią patirtį panaudoti daug kartų.
* **Tikslinis tinklas**. Laikome antrą tinklo kopiją, kuri naudojama tik tikslinėms reikšmėms apskaičiuoti, ir ją atnaujiname lėtai (kartkartėmis nukopijuojame svorius arba kiekviename žingsnyje šiek tiek juos suliejame). Tikslinė reikšmė kurį laiką nekinta, todėl regresijos uždavinys tampa daug stabilesnis.
* **&epsilon;-godus tyrinėjimas**. Su tikimybe &epsilon; atliekame atsitiktinį veiksmą, o kitu atveju pasirenkame didžiausios Q vertės veiksmą. Pradedame nuo &epsilon; beveik 1 (daugiausia **tyrinėjimo**) ir pamažu ją mažiname, kad vis daugiau būtų (išnaudojimo **išnaudojimo**), t. y. būtent tokios pusiausvyros, apie kurią kalbėjome šios pamokos pradžioje.

### Vertėmis ir strategija grindžiamų metodų palyginimas

| | **Vertėmis grindžiami** (Q mokymasis, DQN) | **Strategija grindžiami** (Strategijos gradientai, Actor-Critic) |
|---|---|---|
| Ko mokosi tinklas | Kiekvieno veiksmo Q vertės | Kiekvieno veiksmo tikimybės (o actor-critic atveju – ir būsenos vertė) |
| Kaip pasirenkame veiksmą | Didžiausia Q vertė (strategija yra *numanoma*) | Imamas pavyzdys iš strategijos tinklo (strategija yra *aiškiai apibrėžta*) |
| Veiksmų aibė | Tik diskretieji veiksmai (reikia rasti didžiausią vertę tarp veiksmų) | Diskretieji arba tolydieji veiksmai |
| Tyrinėjimas | &epsilon;-godus metodas, pridėtas rankiniu būdu | Atsiranda dėl pačios strategijos atsitiktinumo |
| Pakartotinis duomenų naudojimas | Didelis – senesnė patirtis išlieka naudinga (pakartojimo buferis) | Mažas – paprastai kiekviena patirtis panaudojama vienam atnaujinimui |
| Tipinis trūkumas | Gali būti nestabilūs ir jautrūs hiperparametrams | Didelė dispersija, reikia daug epizodų |

**Kurį metodą pasirinkti?** DQN tinka mažai diskrečiųjų veiksmų aibei, pavyzdžiui, stumti CartPole vežimėlį į kairę arba į dešinę. Tolydiesiems veiksmams, pavyzdžiui, robotinės jungties sukimo momentui, rinkitės tolydiesiems veiksmams pritaikytą strategijos gradientų arba actor-critic metodą. Lentelėje aprašytos šios įvadinės realizacijos, o ne visos kiekvieno metodo atmainos.

## ✍️ Užduotys: strategijos gradientai, Actor-Critic ir DQN

Tęskite mokymąsi naudodami šiuos bloknotus:

* [RL su TensorFlow](CartPole-RL-TF.ipynb)
* [RL su PyTorch](CartPole-RL-PyTorch.ipynb)
* [Gilusis Q tinklas (DQN) su PyTorch](CartPole-DQN-PyTorch.ipynb)

### DQN vykdymo įrašas

**PILNAI ĮVYKDYTA, 2026 m. gruodžio 12 d.:** Visos 11 kodo ląstelių buvo paleistos naujame Linux Docker konteineryje be tinklo prieigos; naudotos Python 3.12.16, PyTorch 2.15.0+cu132 (Tik CPU), Gymnasium 1.4.0, NumPy 1.26.4 ir Matplotlib 3.9.4. Konteineriui buvo skirti du CPU branduoliai; PyTorch naudojo vieną CPU giją. Mokymas su sėkla 0 apėmė visus 400 epizodų ir 46 301 aplinkos žingsnį. Mokymas truko 83,2 sekundės, o visas bloknotas – 89,688 sekundės.

Geriausias pasirinkto kontrolinio taško 20 epizodų mokymo vidurkis buvo 282,4. Per 10 atskirų vertinimo epizodų (sėklos 10000–10009), godžioji politika pasiekė vidutinį 277,6 atlygį, standartinį nuokrypį 60,3 ir reikšmių intervalą nuo 188 iki 420. Atsitiktinių veiksmų 50 epizodų bazinis rezultatas, (sėklos 10000–10049) buvo vidutiniškai 20,2, standartinis nuokrypis – 8,0, o reikšmių intervalas – nuo 9 iki 50. Sąsiuvinyje pateikiami tikrieji rezultatai ir mokymo diagrama. Šis mokymas pranoko atsitiktinių veiksmų rezultatus, tačiau **neįveikė** CartPole per 500 žingsnių limitą.

**NEVYKDYTA:** GPU vykdymas, interaktyvus atvaizdavimas, kitos operacinės sistemos ir pasirenkami iššūkio eksperimentai. Šie rezultatai apibūdina vieną mokymo sėklą, o ne patikimumą naudojant skirtingas sėklas ar garantuotą rezultatą kitame kompiuteryje.

## Kitos RL užduotys

Šiandien pastiprinamasis mokymasis yra sparčiai auganti tyrimų sritis. Keletas įdomių pastiprinamojo mokymosi pavyzdžių:

* Išmokyti kompiuterį žaisti **„Atari“ žaidimus**. Agentas gali naudoti ekrano vaizdus kaip stebėjimus, o požymiams išgauti pasitelkti CNN; aplinka pateikia atlygį. „Atari“ aplinkoms reikia atskiro `ale-py` paketo; žr. [„Arcade Learning Environment“ diegimo vadovą](https://ale.farama.org/getting-started/).
* Išmokyti kompiuterį žaisti stalo žaidimus, pavyzdžiui, šachmatais ir „Go“. 2017 m. **„AlphaZero“** išmoko žaisti šachmatais, šiogi ir „Go“ nuo nulio, žaisdama prieš save ir tobulėdama kiekviename žingsnyje.
* Pramonėje RL naudojamas valdymo sistemoms kurti, pasitelkiant simuliacijas. Tam buvo sukurtas „Microsoft Project Bonsai“, tačiau jis nebepasiekiamas (jo produkto puslapis pašalintas).

## Išvada

Pristatėme tris būdus, kaip mokyti agentus naudojant atlygius: politikos gradientus, veikėjo ir kritiko mokymąsi bei giliuosius Q tinklus. Rezultatai priklauso nuo aplinkos, algoritmo ir atsitiktinių pasirinkimų, todėl mokymo bandymas ne visada būna sėkmingas. Pastiprinamajame mokymesi tai normalu, o bandymas dar kartą, skiriant daugiau mokymo laiko ar naudojant kitus nustatymus, yra darbo dalis.

Norėdami sąžiningai įvertinti agentą:

* Užsirašykite naudotas bibliotekų versijas, hiperparametrus, aplinką ir atsitiktines sėklas.
* Išbandykite išmokytą politiką atskiruose epizoduose, naudodami sėklas, kurių nenaudojote mokymui.
* Palyginkite ją su agentu, kuris atsitiktinai renkasi veiksmus.
* Pateikite atlygių vidurkį ir sklaidą per daugelį epizodų ir kelis mokymo bandymus, o ne vien geriausią rezultatą.

Sėklos leidžia lengviau pakartoti bandymą, tačiau rezultatai kitoje aparatinėje ar programinėje įrangoje vis tiek gali skirtis.

Tai tik jūsų kelionės į RL pradžia. Toliau pateiktas iššūkis ir užduotis leis jums pasipraktikuoti, o geriausias būdas gilintis – atskiras kursas.

## 🚀 Iššūkis

Panagrinėkite skiltyje „Kitos RL užduotys“ išvardytus pritaikymo atvejus ir pabandykite įgyvendinti vieną iš jų!

## [Paskaitos pabaigos testas](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Apžvalga ir savarankiškas mokymasis

Daugiau apie klasikinį pastiprinamąjį mokymąsi sužinosite mūsų [„Mašininio mokymosi pradedantiesiems“ programoje](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Žiūrėkite [šį puikų vaizdo įrašą](https://www.youtube.com/watch?v=qv6UVOQ0F44) apie tai, kaip kompiuteris gali išmokti žaisti „Super Mario“.

## Užduotis: [Išmokykite „Mountain Car“](lab/README.md)

Šios užduoties tikslas – išmokyti agentą kitoje Gymnasium aplinkoje: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->