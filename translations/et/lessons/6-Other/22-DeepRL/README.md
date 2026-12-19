# Süva-tugevdusõpe

Tugevdusõpet (RL) peetakse üheks põhiliseks masinõppe paradigmaks juhendatud ja juhendamata õppe kõrval. Kui juhendatud õppes toetume teadaolevate tulemustega andmestikule, siis RL põhineb **õppimisel katsetamise kaudu**. Näiteks kui näeme arvutimängu esimest korda, hakkame mängima isegi reegleid teadmata ning peagi suudame oma oskusi parandada lihtsalt mängimise ja käitumise kohandamise kaudu.

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/43)

RL-i rakendamiseks vajame järgmist:

* Mingit **keskkonda** või **simulaatorit** mis määrab mängu reeglid. Peaksime saama simulaatoris katseid teha ja nende tulemusi jälgida.
* Mingit **tasufunktsiooni**, mis näitab, kui edukas meie katse oli. Arvutimängu mängima õppides oleks tasuks meie lõppskoor.

Agent kasutab tasusid oma käitumise kohandamiseks paljude episoodide jooksul, kuigi iga üksik episood ei pruugi arengut näidata. Mõnes keskkonnas antakse tagasisidet pärast iga tegevust, teistes aga saadakse tasu harva või viivitusega. Üksik tasu ei näita alati, kui palju mõjutas varasem tegevus lõpptulemust.

RL-i käigus teeme tavaliselt palju katseid. Iga katse puhul peame leidma tasakaalu seni õpitud optimaalse strateegia järgimise (**ärakasutamise**) ja uute võimalike olekute uurimise (**uurimise**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) on OpenAI Gymi hooldatud järglane. See pakub ühtset liidest sellistele keskkondadele nagu CartPole ja Mountain Car; mõne keskkonna jaoks on vaja lisapakette. Seadistamise kohta vaadake [põhikasutusjuhendit](https://gymnasium.farama.org/introduction/basic_usage/) .

> Allolevad CartPole'i märkmikud kasutavad Gymnasiumi. Üks kasutab TensorFlow'd ja kaks PyTorchi. Valikuline visualiseerimine vajab `classic-control` extra (`pip install "gymnasium[classic-control]"`) paketti ja kuva. Treeningu tulemused võivad käivituskorrati erineda ning tasakaalu hoidmiseks võib agent vajada pikemat treeningut.

## CartPole'i tasakaalustamine

Olete ilmselt kõik näinud tänapäevaseid tasakaaluseadmeid, näiteks *Segway* või *güroskuutreid*. Need suudavad kiirendusmõõturi või güroskoobi signaalile reageerides rattaid kohandada ja seeläbi automaatselt tasakaalu hoida. Selles jaotises õpime lahendama sarnast ülesannet – tasakaalustama posti. See sarnaneb olukorraga, kus tsirkuseartist peab posti käe peal tasakaalus hoidma, kuid selle ülesande puhul toimub tasakaalustamine ainult ühes mõõtmes.

Tasakaalustamise lihtsustatud versiooni nimetatakse **CartPole'i** ülesandeks. CartPole'i maailmas on meil horisontaalne kelk, mis saab liikuda vasakule või paremale, ning eesmärk on kelgu liikumise ajal selle peal vertikaalset posti tasakaalus hoida.

<img alt="a cartpole" src="../../../../../translated_images/et/cartpole.f52a67f27e058170.webp" width="200"/>

Selle keskkonna loomiseks ja kasutamiseks vajame paari Pythoni koodirida:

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

Kõigile keskkondadele pääseb ligi täpselt samal viisil:
* `env.reset()` alustab episoodi. See tagastab esimese vaatluse ja `info` lisateabega sõnastiku.
* `env.step(action)` sooritab tegevuse ja tagastab viis väärtust: järgmise vaatluse, tasu, `terminated`, `truncated` ning `info`.
  * `terminated` on `True` kui ülesanne jõuab lõppolekusse. CartPole'is juhtub see siis, kui post kaldub liiga palju või kelk liigub keskpunktist liiga kaugele.
  * `truncated` on `True` kui väline piirang, näiteks maksimaalne sammude arv, episoodi peatab.
  * Kumbki neist lõpetab episoodi, nii et kordame, kuni `terminated or truncated`.

Miks on kaks lippu? Tähtaja saabudes oleks post võinud tasakaalus püsida, mistõttu võib õppimisalgoritm kasutada veel oodatava tasu enda hinnangut. Tulevase tasu õppimist enda hinnangu põhjal, mitte tegelikku tasu ära oodates, nimetatakse **bootstrapping'uks**. Kukkumise järel ei saa enam midagi teenida, seega pole midagi hinnata. Selle ideega puutute uuesti kokku actor-critic'i märkmikes.

See näide töötab kuvata ja kasutab juhuslikku poliitikat, seega agenti ei treenita. Visuaalse akna jaoks looge eraldi keskkond, kasutades `render_mode="human"`; renderdamiseks on vaja ühilduvat kuva ja classic-control'i sõltuvusi.

> Paljud vanemad õpetused on kirjutatud varasemate versioonide jaoks `gym` paketist, kus `step()` tagastab neli väärtust. Kui näete `ValueError: too many values to unpack (expected 4)`, eeldab kood nelja väärtust; Gymnasium tagastab viis, nagu eespool näidatud.

Ülaltoodud näites sooritame igal sammul juhusliku tegevuse, mistõttu katse kestab väga lühikest aega:

![tasakaalust väljas CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

RL-algoritmi eesmärk on treenida mudel – nn **poliitika** &pi; – mis tagastab antud olekule vastava tegevuse. Poliitikat võib käsitleda ka tõenäosuslikuna, näiteks iga oleku *s* ja tegevuse *a* korral tagastab see tõenäosuse &pi;(*a*|*s*) et peaksime sooritama tegevuse *a* olekus *s*.

## Poliitikagradientide algoritm

Kõige ilmselgem viis poliitika modelleerimiseks on luua närvivõrk, mis võtab sisendiks olekud ja tagastab neile vastavad tegevused (või õigemini kõigi tegevuste tõenäosused). Teatud mõttes sarnaneks see tavalise klassifitseerimisülesandega, kuid olulise erinevusega: me ei tea ette, milliseid tegevusi igal sammul sooritama peaksime.

Siin on mõte neid tõenäosusi hinnata. Iga sammu jaoks arvutame **diskonteeritud kogutasu**: ehk selle sammu tasu pluss tulevased tasud, mida kaaluvad järjestikused astmed tegurist &gamma; (näiteks 0,99). Seega on kaugema tuleviku tasudel selle sammu vaatenurgast väiksem kaal. Poliitika uuendus suurendab suurema kogutasuga seotud tegevuste tõenäosust.

> Lisateavet poliitikagradientide algoritmi kohta ja selle toimimise näite leiate [näidismärkmikust](CartPole-RL-TF.ipynb).

## Actor-Critic'i algoritm

Poliitikagradientide meetodi täiustatud versiooni nimetatakse **Actor-Critic'iks**. Selle põhiidee on närvivõrgu treenimine nii, et see tagastaks kaks asja:

* Poliitika, mis määrab, millist tegevust sooritada. Seda osa nimetatakse **tegutsejaks**
* Hinnang selles olekus oodatavale kogutasule – seda osa nimetatakse **hindajaks**.

Erinevalt vastandlikest rollidest [GAN-is](../../4-ComputerVision/10-GANs/README.md)teevad tegutseja ja hindaja koostööd: hindaja prognoosib oodatavat kogutasu ja aitab tegutsejat treenida. Nad võivad jagada mõningaid närvivõrgu kihte.

Kuna teame nii tegelikke kumulatiivseid tasusid kui ka katse ajal hindaja tagastatud tulemusi, on nende erinevust minimeeriva kadufunktsiooni loomine suhteliselt lihtne. Nii saame **hindaja kao**. Arvutada saame **tegutseja kao** kasutades sama meetodit nagu poliitikagradientide algoritmis.

Pärast ühe neist algoritmidest käivitamist võib eeldada, et CartPole käitub järgmiselt:

![tasakaalus CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## Väärtuspõhine RL: sügavad Q-võrgud (DQN)

Poliitikagradientide meetodid, sealhulgas actor-critic, õpivad **poliitikat** otse. Teine RL-algoritmide perekond õpib, kui **väärtuslik** iga tegevus on, ning tuletab seejärel nende väärtuste põhjal poliitika.

Keskne mõiste on **Q-funktsioon** (Q tähistab sõna *quality*). *Q*(*s*, *a*) on diskonteeritud kogutasu, mida eeldame saavat, kui sooritame tegevuse *a* olekus *s*, ja jätkame seejärel mängimist nii hästi kui võimalik. Kui teaksime *Q-d*, oleks poliitika lihtne: igas olekus valime lihtsalt suurima väärtusega tegevuse:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Actor-Critic'i jaotises *hindaja* hindas oleku **väärtust** *V*(*s*). Q-funktsioon on sarnane, kuid hindab **oleku-tegevuse paari**, väärtust, mis võimaldab meil tegevuste vahel valida eraldi tegutsejata.

### Bellmani võrrand

Q-funktsioonil on kena rekursiivne omadus. Tegevuse sooritamise väärtus *a* olekus *s* on saadav tasu *r* koos järgmises olekus parima tegevuse diskonteeritud väärtusega *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Siin &gamma; on sama diskonteerimistegur, mida kasutasime poliitikagradientide puhul. Klassikaline **Q-learning** salvestab *Q* tabelisse (üks rida iga oleku ja üks veerg iga tegevuse kohta) ning nihutab korduvalt iga kirje väärtust võrrandi parema poole suunas. Õppimiskiirus &alpha; määrab iga uuenduse suuruse:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Tabel töötab ainult siis, kui olekuid on vähe. CartPole'is koosneb olek neljast pidevast arvust, seega on olekuid lõpmata palju. Idee **Deep Q-Networkist (DQN)** on asendada tabel närvivõrguga, mis võtab sisendiks oleku ja tagastab iga tegevuse kohta ühe Q-väärtuse (CartPole'i puhul kaks arvu: „tõuka vasakule” ja „tõuka paremale”). Treenime seda regressioonimudelina, mille sihtväärtus saadakse Bellmani võrrandist:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Märkmikus kasutatakse **Huberi kadu** (`smooth_l1_loss` vaikimisi lävega 1): väikeste vigade korral on see ruut- ja suurte vigade korral lineaarne, nii et üksikutel suurtel vigadel on ruutveaga võrreldes väiksem mõju. Ainult `terminated` lõikab tulevase tasu ära. Tähtaja tõttu kärbitakse episoodide tsükkel, kuid viimasest vaatlusest saab endiselt bootstrapping'u abil hinnangu arvutada.

### Nipid, mis panevad DQN-i tööle

Võrgu treenimine selle enda ennustuste põhjal on ebastabiilne, sest õppimise ajal sihtväärtus muutub ja ühe episoodi järjestikused sammud on omavahel tugevas korrelatsioonis (erinevalt tavalise andmestiku läbisegi esitatud näidetest). DQN-algoritm, mille tegid kuulsaks [DeepMindi tulemused Atari mängudes](https://www.nature.com/articles/nature14236), kasutab selle probleemiga tegelemiseks kolme komponenti:

* **Taasesituspuhver**. Salvestame iga ülemineku (*s*, *a*, *r*, *s'*, *lõpetatud*) suurde mällu ja treenime võrgust väikeste juhuslike minipartiidega. See vähendab minipartii näidete omavahelist korrelatsiooni ning võimaldab sama kogemust mitu korda kasutada.
* **Sihtvõrk**. Hoiame võrgust teist koopiat, mida kasutatakse ainult sihtväärtuste arvutamiseks, ja uuendame seda aeglaselt (kopeerime kaale aeg-ajalt või segame neid igal sammul veidi). Sihtvõrk püsib mõnda aega muutumatuna, mis muudab regressiooniülesande palju stabiilsemaks.
* **&epsilon;ahne uurimine**. Tõenäosusega &epsilon; sooritame juhusliku tegevuse, muul juhul valime suurima Q-väärtusega tegevuse. Alustame väärtusega &epsilon; mis on 1 lähedal (peamiselt **uurimisega**) ja vähendame seda järk-järgult, liikudes (üha enam **ärakasutamise poole**), mis on täpselt tasakaal, millest selle õppetunni alguses rääkisime.

### Väärtuspõhised ja poliitikapõhised meetodid

| | **Väärtuspõhine** (Q-learning, DQN) | **Poliitikapõhine** (Poliitikagradientide meetodid, Actor-Critic) |
|---|---|---|
| Mida võrk õpib | Iga tegevuse Q-väärtuse | Iga tegevuse tõenäosuse (ning actor-critic'i puhul oleku väärtuse) |
| Kuidas tegevust valime | Suurima Q-väärtuse (poliitika on *kaudne*) | Valime poliitikavõrgust juhusliku näidise (poliitika on *otsene*) |
| Tegevusruum | Ainult diskreetsed tegevused (peame tegevuste seast maksimumi võtma) | Diskreetsed või pidevad |
| Uurimine | &epsilon;-ahne, lisatud käsitsi | Tulenev poliitika enda juhuslikkusest |
| Andmete taaskasutus | Suur – vanemad kogemused on endiselt kasulikud (taasesituspuhver) | Väike – tavaliselt kasutatakse iga kogemust üheks uuenduseks |
| Tüüpiline nõrkus | Võib olla ebastabiilne ja hüperparameetrite suhtes tundlik | Suur dispersioon; vaja läheb palju episoode |

**Kumba valida??** DQN sobib väikese arvu diskreetsete tegevuste korral, näiteks CartPole'i kelgu vasakule või paremale lükkamiseks. Pidevate tegevuste, näiteks robotliigese pöördemomendi puhul tasub kaaluda pidevate tegevuste jaoks loodud poliitikagradientide või actor-critic'i meetodit. Tabel kirjeldab neid sissejuhatavaid teostusi, mitte iga meetodi kõiki variante.

## ✍️ Harjutused: poliitikagradientide meetodid, Actor-Critic ja DQN

Jätkake õppimist järgmistes märkmikes:

* [RL TensorFlow's](CartPole-RL-TF.ipynb)
* [RL PyTorchis](CartPole-RL-PyTorch.ipynb)
* [Sügav Q-võrk (DQN) PyTorchis](CartPole-DQN-PyTorch.ipynb)

### DQN-i käivitamise kirje

**TÄIELIK KÄIVITUS, 12. detsember 2026:** Kõik 11 koodilahtrit käivitati värskes Linuxi Dockeri konteineris ilma võrguühenduseta, kasutades Python 3.12.16, PyTorch 2.15.0+cu132 (ainult CPU), Gymnasium 1.4.0, NumPy 1.26.4 ja Matplotlib 3.9.4. Konteineril oli kahe protsessorituuma piirang; PyTorch kasutas ühte protsessorituuma. Treeninguseemnega 0 käivitati kõik 400 episoodi ja 46 301 keskkonnasammu. Treening kestis 83,2 sekundit; kogu märkmiku käivitamine võttis 89,688 sekundit.

Valitud kontrollpunkti parim 20 episoodi treeningkeskmine oli 282,4. Kümnel eraldi hindamisepisoodil (seemnetega 10000–10009), teenis ahne poliitika keskmiselt 277,6 tasupunkti, standardhälve oli 60,3 ja vahemik 188–420. 50 episoodi juhuslik lähtejoon (seemnetega 10000–10049) teenis keskmiselt 20,2 tasupunkti, standardhälve oli 8,0 ja vahemik 9–50. Märkmikus on tegelikud väljundid ja treeninggraafik. See käivitus andis juhuslikest tegevustest parema tulemuse, kuid CartPole’i 500 sammu piirangut see **ei** ületanud.

**EI KÄIVITATUD:** GPU-ga käivitamist, interaktiivset renderdamist, teisi operatsioonisüsteeme ega valikulisi väljakutsekatsed. Need tulemused kirjeldavad üht treeninguseemet, mitte eri seemnete lõikes usaldusväärsust ega garantiid, et tulemus kordub mõnes teises arvutis.

## Muud RL-ülesanded

Tugevdusõpe on tänapäeval kiiresti kasvav uurimisvaldkond. Mõned huvitavad näited tugevdusõppest on järgmised:

* Õpetada arvutit mängima **Atari mänge**. Agent saab kasutada vaatlustena ekraanipilte ja tunnuste eraldamiseks CNN-i; keskkond annab tasu. Atari keskkonnad vajavad eraldi `ale-py` paketti; vt [Arcade Learning Environmenti paigaldusjuhendit](https://ale.farama.org/getting-started/).
* Õpetada arvutit mängima lauamänge, näiteks malet ja Go-d. 2017. aastal **AlphaZero** õppis nullist iseendaga mängides malet, shōgit ja Go-d ning täiustas end iga käiguga.
* Tööstuses kasutatakse tugevdusõpet simulatsioonipõhiste juhtsüsteemide loomiseks. Microsofti Project Bonsai oli selleks loodud, kuid pole enam saadaval (selle tooteleht on eemaldatud).

## Kokkuvõte

Oleme tutvustanud kolme viisi agentide treenimiseks tasude põhjal: poliitika gradientmeetodid, actor-critic-õpe ja sügavad Q-võrgud. Tulemused sõltuvad keskkonnast, algoritmist ja juhuslikest valikutest, seega ei õnnestu treening alati. Tugevdusõppes on see normaalne ning töö juurde kuulub ka uuesti proovimine pikema treeningu või muude seadistustega.

Agendi õiglaseks hindamiseks:

* Pane kirja kasutatud teegi versioonid, hüperparameetrid, keskkond ja juhuseemned.
* Katseta treenitud poliitikat eraldi episoodides, kasutades seemneid, mida treeningul ei kasutatud.
* Võrdle seda agentiga, mis valib tegevusi juhuslikult.
* Esita paljude episoodide ja mitme treeningkäivituse tootluste keskmine ning hajuvus, mitte ainult parim tulemus.

Seemned muudavad käivituse kordamise lihtsamaks, kuid tulemused võivad siiski erineda muu riist- või tarkvara puhul.

See on alles sinu RL-teekonna algus. Allpool olev väljakutse ja ülesanne võimaldavad harjutada ning eraldi kursus on parim viis teemasse süvenemiseks.

## 🚀 Väljakutse

Uuri jaotises „Muud RL-ülesanded” loetletud rakendusi ja proovi üht neist ise rakendada!

## [Loengu järelviktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Kordamine ja iseseisev õpe

Loe klassikalise tugevdusõppe kohta lähemalt meie [masinõppe algajatele mõeldud õppekavast](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Vaata [seda suurepärast videot](https://www.youtube.com/watch?v=qv6UVOQ0F44) arvuti Super Mariot mängima õppimise kohta.

## Ülesanne: [Treeni Mountain Car](lab/README.md)

Selle ülesande eesmärk on treenida agenti teises Gymnasiumi keskkonnas: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->