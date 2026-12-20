# Mély megerősítéses tanulás

Megerősítéses tanulás (RL) a gépi tanulás egyik alapvető paradigmájának számít a felügyelt és a felügyelet nélküli tanulás mellett. Míg a felügyelt tanulásnál ismert kimenetelű adatkészletre támaszkodunk, az RL alapja a **cselekvés általi tanulás**. Például amikor először látunk egy számítógépes játékot, elkezdünk játszani akkor is, ha nem ismerjük a szabályokat, és hamarosan már pusztán a játékkal és a viselkedésünk módosításával fejleszthetjük a készségeinket.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Az RL végrehajtásához a következőkre van szükségünk:

* Egy **környezetre** vagy **szimulátorra** amely meghatározza a játék szabályait. A kísérleteket a szimulátorban kell futtatnunk, és meg kell figyelnünk az eredményeket.
* Egy **jutalmazó függvényre**, amely jelzi, mennyire volt sikeres a kísérletünk. Ha egy számítógépes játék elsajátításáról van szó, a jutalom a végső pontszámunk lenne.

Az ágens a jutalmak alapján, több epizód során módosítja a viselkedését, bár nem szükséges, hogy az egyes epizódokban javuljon. Egyes környezetek minden művelet után visszajelzést adnak, mások ritka vagy késleltetett jutalmakat biztosítanak. Egyetlen jutalom nem mindig árulja el, mennyiben járult hozzá egy korábbi művelet a végeredményhez.

Az RL során általában sok kísérletet végzünk. Minden kísérlet során egyensúlyt kell teremtenünk az eddig megtanult optimális stratégia követése (**kihasználása**) és az új lehetséges állapotok feltárása (**felderítése**).

## Gymnasium

[A Gymnasium](https://gymnasium.farama.org/) az OpenAI Gym karbantartott utódja. Egységes felületet biztosít olyan környezetekhez, mint a CartPole és a Mountain Car; egyes környezetekhez további csomagok szükségesek. A beállítással kapcsolatban lásd az [alapvető használati útmutatót](https://gymnasium.farama.org/introduction/basic_usage/) .

> Az alábbi CartPole-jegyzetfüzetek a Gymnasiumot használják. Az egyik TensorFlow-t, kettő pedig PyTorchot használ. Az opcionális megjelenítéshez szükség van az `classic-control` extra (`pip install "gymnasium[classic-control]"`) csomagra és egy kijelzőre. A tanítás eredménye futásonként változik, és előfordulhat, hogy az ágensnek további tanításra van szüksége ahhoz, hogy egyensúlyban tartsa a rudat.

## A CartPole egyensúlyozása

Valószínűleg mindannyian láttatok már olyan modern egyensúlyozó eszközöket, mint a *Segway* vagy a *giroszkópos robogók*. Ezek egy gyorsulásmérőtől vagy giroszkóptól érkező jelre reagálva, a kerekeik beállításával automatikusan képesek egyensúlyozni. Ebben a részben egy hasonló probléma megoldását tanuljuk meg: egy rúd egyensúlyban tartását. Ez ahhoz hasonlít, amikor egy cirkuszi előadónak egy rudat kell egyensúlyoznia a kezén, azzal a különbséggel, hogy itt a rúd egyensúlyozása csak egydimenziós.

Az egyensúlyozás egyszerűsített változatát **CartPole** problémának nevezzük. A CartPole-környezetben egy vízszintes kocsink van, amely balra vagy jobbra mozoghat, a cél pedig az, hogy a mozgása közben egy függőleges rudat egyensúlyban tartsunk a tetején.

<img alt="a cartpole" src="../../../../../translated_images/hu/cartpole.f52a67f27e058170.webp" width="200"/>

A környezet létrehozásához és használatához néhány sor Python-kódra van szükségünk:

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

Minden környezet pontosan ugyanúgy érhető el:
* `env.reset()` elindít egy epizódot. Visszaadja az első megfigyelést és egy `info` szótárat a kiegészítő információkkal.
* `env.step(action)` végrehajt egy műveletet, és öt értéket ad vissza: a következő megfigyelést, a jutalmat, `terminated`, `truncated` valamint `info`.
  * `terminated` azt jelzi, `True` amikor a feladat végállapotba kerül. CartPole esetén ez akkor történik, ha a rúd túlságosan megdől, vagy a kocsi túl messzire kerül a középponttól.
  * `truncated` azt jelzi, `True` amikor egy külső korlát, például a lépések maximális száma, lezárja az epizódot.
  * Bármelyik is történik, véget ér az epizód, ezért addig ciklusban futtatjuk, amíg `terminated or truncated`.

Miért van két jelző? Időkorlát esetén a rúd továbbra is egyensúlyban maradhatott volna, ezért a tanuló algoritmus saját becslést használhat a még várható jutalomra. A jövőbeli jutalom saját becsléséből való tanulást a tényleges jutalmak kivárása helyett **bootstrappingnek**. nevezzük. Egy esés után már nem szerezhető további jutalom, ezért nincs mit megbecsülni. Ezzel az ötlettel újra találkozhatsz az actor-critic jegyzetfüzetekben.

Ez a példa kijelző nélkül fut, és véletlenszerű szabályzatot használ, tehát nem tanít be ágenst. Vizuális ablakhoz hozz létre külön környezetet a következővel: `render_mode="human"`; a megjelenítéshez kompatibilis kijelző és a classic-control függőségek szükségesek.

> Sok régebbi oktatóanyag a `gym` csomag korábbi verzióihoz készült, ahol a `step()` négy értéket ad vissza. Ha ezt látod: `ValueError: too many values to unpack (expected 4)`, a kód négy értéket vár; a Gymnasium a fentiek szerint ötöt ad vissza.

A fenti példában minden lépésnél véletlenszerű műveletet hajtunk végre, ezért a kísérlet nagyon rövid ideig tart:

![egyensúlyát vesztő CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Az RL-algoritmus célja egy úgynevezett modell betanítása, a **szabályzaté** &pi; – amely egy adott állapotra válaszul visszaadja a műveletet. A szabályzatot valószínűségi eloszlásként is értelmezhetjük: például bármely állapotban *s* és művelet *a* esetén visszaadja annak valószínűségét, &pi;(*a*|*s*) hogy végre kell hajtanunk az *a* műveletet az *s*.

## állapotban.

A szabályzat modellezésének legkézenfekvőbb módja egy olyan neurális hálózat létrehozása, amely bemenetként állapotokat kap, és visszaadja a hozzájuk tartozó műveleteket (vagy inkább az összes művelet valószínűségét). Bizonyos értelemben ez hasonlít egy hagyományos osztályozási feladathoz, egy lényeges különbséggel: előre nem tudjuk, hogy az egyes lépésekben mely műveleteket kellene végrehajtanunk.

Itt az a cél, hogy megbecsüljük ezeket a valószínűségeket. Minden lépésnél kiszámítjuk a **diszkontált hozamot**: , vagyis az adott lépés jutalmát és a jövőbeli jutalmakat, amelyeket a &gamma; (például 0,99)egymást követő hatványaival súlyozunk. Így a távolabbi jövőbeli jutalmak kisebb súlyt kapnak az adott lépés szempontjából. A szabályzat frissítése növeli a nagyobb hozamokhoz kapcsolódó műveletek valószínűségét.

> A Policy Gradient algoritmusról bővebben, és működés közben is többet megtudhatsz a [példajegyzetfüzetben](CartPole-RL-TF.ipynb).

## Actor-Critic algoritmus

A Policy Gradients megközelítés továbbfejlesztett változatát **Actor-Criticnek**. nevezzük. Ennek fő gondolata, hogy a neurális hálózatot kétféle érték visszaadására tanítjuk:

* A szabályzatot, amely meghatározza, melyik műveletet kell végrehajtani. Ezt a részt **színésznek**
* nevezzük. Az adott állapotban várható teljes jutalom becslését – ezt a részt **kritikusnak**.

nevezzük. A [GAN](../../4-ComputerVision/10-GANs/README.md)szereplőinek ellentétes szerepeivel szemben a színész és a kritikus együttműködik: a kritikus megbecsüli a várható hozamot, és segíti a színész tanítását. Megoszthatják a hálózat egyes rétegeit.

Mivel ismerjük mind a tényleges kumulatív jutalmakat, mind a kritikus által a kísérlet során visszaadott értékeket, viszonylag egyszerű olyan veszteségfüggvényt készíteni, amely minimalizálja a köztük lévő különbséget. Ez adja a **kritikus veszteségét**. Az **színész veszteségét** a Policy Gradient algoritmushoz hasonló módon számíthatjuk ki.

Ezen algoritmusok egyikének futtatása után a CartPole-tól a következő viselkedést várhatjuk:

![egyensúlyozó CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## Értékalapú RL: mély Q-hálózatok (DQN)

A szabályzatgradiens-módszerek, köztük az actor-critic, közvetlenül a **szabályzatot** tanulják meg. Az RL-algoritmusok egy másik csoportja azt tanulja meg, hogy az egyes műveletek mennyire **értékesek** , majd ezekből az értékekből vezeti le a szabályzatot.

A központi elem a **Q-függvény** (A Q a *minőség*). *szó rövidítése. A*(*s*, *állapotban végrehajtott*) a *művelet esetén a* s *állapotban várható teljes diszkontált jutalom, ha végrehajtjuk az*, a *műveletet, majd a lehető legjobban folytatjuk a játékot. Ha ismernénk a*, Q

```
π(s) = argmax over a of Q(s, a)
```

> függvényt, a szabályzat meghatározása egyszerű lenne: minden állapotban a legnagyobb értékű műveletet választanánk: *✅ Az Actor-Critic részben a* kritikus **egy** *állapot*(*V*)s **értékét becsülte meg. A Q-függvény ehhez hasonló, de egy**, állapot–művelet pár

### értékét becsüli meg, így külön színész nélkül is választhatunk a műveletek közül.

A Bellman-egyenlet *A Q-függvénynek van egy hasznos rekurzív tulajdonsága. Az* a *művelet* s *állapotban történő végrehajtásának értéke az azonnal kapott jutalom, vagyis az* r *érték, hozzáadva a következő állapotban végrehajtható legjobb művelet diszkontált értékét'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

s &gamma; Itt az **a Policy Gradients esetén is használt diszkontálási tényező. A klasszikus** Q-tanulás *egy* Q (értéktáblázatban tárolja,) amelynek minden sora egy állapotnak, minden oszlopa pedig egy műveletnek felel meg, és minden bejegyzést ismételten az egyenlet jobb oldalához közelít. A tanulási ráta &alpha; szabja meg az egyes frissítések mértékét:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

A táblázat csak akkor használható, ha kevés állapot van. A CartPole esetében az állapot négy folytonos számból áll, így végtelen sok állapot lehetséges. A **Deep Q-Network (DQN)** ötlete az, hogy a táblázatot egy neurális hálózattal helyettesítsük, amely bemenetként egy állapotot kap, és minden művelethez visszaad egy Q-értéket (CartPole esetén két értéket: „balra tolás” és „jobbra tolás”). A hálózatot regressziós modellként tanítjuk, a célértékeket pedig a Bellman-egyenletből kapjuk:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

A jegyzetfüzet **Huber-veszteséget** (`smooth_l1_loss` használ, amelynél az alapértelmezett küszöbérték 1): kis hibáknál négyzetes, nagy hibáknál lineáris, így az alkalmi nagy hibák kisebb hatást gyakorolnak rá, mint a négyzetes hiba esetén. Csak a `terminated` terminált állapot állítja le a jövőbeli jutalom figyelembevételét. Az időkorlát miatti csonkolás lezárja az epizódot, de továbbra is lehetővé teszi a bootstrappinget a végső megfigyelésből.

### A DQN működését segítő trükkök

A hálózat saját előrejelzéseiből való tanulás instabil, mert tanulás közben folyamatosan változik a célérték, továbbá egy epizód egymást követő lépései erősen korrelálnak (ellentétben egy hagyományos adatkészlet összekevert példáival). A DQN-algoritmus, amely [a DeepMind Atari-játékokon elért eredményei](https://www.nature.com/articles/nature14236)révén vált ismertté, három összetevőt használ a probléma kezelésére:

* **Visszajátszási puffer**. Minden átmenetet eltárolunk: (*s*, *a*, *r*, *s'*, *terminált*) egy nagy memóriában, és véletlenszerűen kiválasztott, kis adagokon tanítunk. Ez csökkenti az egy adagban szereplő példák közötti korrelációt, és lehetővé teszi, hogy minden tapasztalatot többször is felhasználjunk.
* **Célhálózat**. A hálózat egy második példányát kizárólag a célértékek kiszámítására használjuk, és lassan frissítjük: (időnként átmásoljuk a súlyokat, vagy minden lépésben egy kicsit hozzákeverjük őket). A célhálózat egy ideig változatlan marad, így a regressziós feladat sokkal stabilabbá válik.
* **&epsilon;-mohó felderítés**. A &epsilon; valószínűséggel véletlenszerű műveletet hajtunk végre, különben a legnagyobb Q-értékű műveletet választjuk. Kezdetben az &epsilon; értéke közel 1 (így főként **felderítés**) történik, ezt az értéket pedig fokozatosan csökkentjük, hogy egyre inkább a (kihasználás **kerüljön előtérbe**), pontosan úgy, ahogy a lecke elején tárgyalt egyensúly esetén.

### Értékalapú és szabályzatalapú módszerek

| | **Értékalapú** (Q-tanulás, DQN) | **Szabályzatalapú** (Policy Gradients, Actor-Critic) |
|---|---|---|
| Mit tanul meg a hálózat? | Az egyes műveletek Q-értékét | Az egyes műveletek valószínűségét (actor-critic esetén az állapot értékét is) |
| Hogyan választunk műveletet? | A legnagyobb Q-értékűt (a szabályzat *implicit*) | Mintavételezés a szabályzati hálózatból (a szabályzat *explicit*) |
| Művelettér | Csak diszkrét műveletek (a műveletek maximumát kell vennünk) | Diszkrét vagy folytonos |
| Felderítés | &epsilon;-mohó, kézzel hozzáadva | A szabályzat saját véletlenszerűségéből adódik |
| Az adatok újbóli felhasználása | Nagy: a régebbi tapasztalatok továbbra is hasznosak (visszajátszási puffer) | Kicsi: általában minden tapasztalatot egyetlen frissítéshez használunk fel |
| Jellemző gyengeség | Instabil lehet, és érzékeny a hiperparaméterekre | Nagy variancia, sok epizódra van szükség |

**Melyiket válaszd??** A DQN kis számú diszkrét művelet esetén jöhet szóba, például amikor a CartPole kocsiját balra vagy jobbra kell tolni. Folytonos műveleteknél, például egy robotízület nyomatékának szabályozásakor, érdemes folytonos műveletekre tervezett policy-gradient vagy actor-critic módszert választani. A táblázat ezeknek a bevezető megvalósításait mutatja be, nem az egyes módszerek minden változatát.

## ✍️ Feladatok: Policy Gradients, Actor-Critic és DQN

Folytasd a tanulást az alábbi jegyzetfüzetekben:

* [RL TensorFlow-val](CartPole-RL-TF.ipynb)
* [RL PyTorch-csal](CartPole-RL-PyTorch.ipynb)
* [Deep Q-Network (DQN) PyTorchban](CartPole-DQN-PyTorch.ipynb)

### A DQN futtatási jegyzőkönyve

**TELJES SIKERŰ VÉGREHAJTÁS, 2026. december 12.:** Mind a 11 kódcellát sikeresen futtattuk egy friss, hálózati hozzáférés nélküli Linux Docker-konténerben, Python 3.12.16 és PyTorch 2.15.0+cu132 használatával (Csak CPU), Gymnasium 1.4.0, NumPy 1.26.4 és Matplotlib 3.9.4 mellett. A konténer két CPU-s korlátozással rendelkezett; a PyTorch egy CPU-szálat használt. A 0-s tanítási maggal mind a 400 epizód és 46 301 környezeti lépés lefutott. A tanítás falióra szerinti ideje 83,2 másodperc volt; a teljes jegyzetfüzet 89,688 másodperc alatt futott le.

A kiválasztott ellenőrzőpont legjobb 20 epizódos tanítási átlaga 282,4 volt. 10 különálló kiértékelési epizódon (10000–10009-es véletlenmaggal), a mohó szabályzat átlagos jutalma 277,6 volt, 60,3-as szórással és 188–420-as tartománnyal. Az 50 epizódos véletlen alapérték (10000–10049-es véletlenmaggal) átlagosan 20,2-es jutalmat ért el, 8,0-s szórással és 9–50-es tartománnyal. A jegyzetfüzet tartalmazza a tényleges kimeneteket és a tanítási grafikont. Ez a futás felülmúlta a véletlenszerű műveleteket, de **nem** oldotta meg a CartPole feladatot az 500 lépéses korláton belül.

**NEM FUTOTT LE:** A GPU-s végrehajtást, az interaktív megjelenítést, az egyéb operációs rendszereket és az opcionális kihívásként végzett kísérleteket. Ezek az eredmények egyetlen tanítási véletlenmaghoz tartoznak, nem mutatják a különböző véletlenmagok melletti megbízhatóságot, és nem jelentenek garanciát egy másik számítógépen.

## Egyéb RL-feladatok

A megerősítéses tanulás napjainkban gyorsan fejlődő kutatási terület. Néhány érdekes példa a megerősítéses tanulásra:

* Egy számítógép megtanítása arra, hogy **Atari-játékokat**. játsszon. Az ügynök megfigyelésként képernyőképeket használhat, a jellemzők kinyerésére pedig CNN-t alkalmazhat; a környezet biztosítja a jutalmat. Az Atari-környezetekhez különálló `ale-py` csomag szükséges; lásd az [Arcade Learning Environment telepítési útmutatóját](https://ale.farama.org/getting-started/).
* Egy számítógép megtanítása társasjátékok, például sakk és gó játékára. 2017-ben, **az AlphaZero** a semmiből tanulta meg a sakkot, a sógit és a gót úgy, hogy önmaga ellen játszott, és minden lépésben fejlődött.
* Az iparban az RL-t szimulációból származó vezérlőrendszerek létrehozására használják. A Microsoft Project Bonsai erre készült, de már nem érhető el (a termékoldalát eltávolították).

## Összefoglalás

Három módszert mutattunk be az ügynökök jutalmak alapján történő tanítására: a gradiensmódszerű szabályzatoptimalizálást, az actor-critic tanulást és a Deep Q-Networks módszert. Az eredmények a környezettől, az algoritmustól és a véletlen tényezőktől függenek, ezért egy tanítási futás nem mindig sikeres. Ez normális a megerősítéses tanulásban; a munka része, hogy több tanítással vagy más beállításokkal újra próbálkozunk.

Az ügynök méltányos értékeléséhez:

* Jegyezd fel a használt könyvtárak verzióit, hiperparamétereit, a környezetet és a véletlenmagokat.
* Teszteld a betanított szabályzatot külön epizódokban, olyan véletlenmagokkal, amelyeket nem használtál a tanításhoz.
* Hasonlítsd össze egy véletlenszerű műveleteket választó ügynökkel.
* Sok epizód és több tanítási futás alapján számolj be a hozamok átlagáról és szóródásáról, ne csak a legjobb pontszámodról.

A véletlenmagok megkönnyítik a futás megismétlését, de az eredmények más hardveren vagy szoftveren így is eltérhetnek.

Ez csak a kezdet az RL területén tett utadon. Az alábbi Kihívás és Feladat lehetőséget ad a gyakorlásra, az elmélyüléshez pedig a legjobb választás egy külön kurzus.

## 🚀 Kihívás

Fedezd fel az „Egyéb RL-feladatok” szakaszban felsorolt alkalmazásokat, és próbáld meg megvalósítani az egyiket!

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Áttekintés és önálló tanulás

Ismerd meg jobban a klasszikus megerősítéses tanulást a [Gépi tanulás kezdőknek tananyagunkban](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Nézd meg [ezt a nagyszerű videót](https://www.youtube.com/watch?v=qv6UVOQ0F44) amely arról szól, hogyan tanulhat meg egy számítógép Super Mariót játszani.

## Feladat: [Taníts be egy Mountain Car-ügynököt](lab/README.md)

A feladat célja, hogy egy másik Gymnasium-környezetben taníts be egy ügynököt: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->