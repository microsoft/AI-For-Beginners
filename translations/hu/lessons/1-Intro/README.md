# Bevezetés a mesterséges intelligenciába

![A mesterséges intelligencia bemutatásának rajzos összefoglalója](../../../../translated_images/hu/ai-intro.bf28d1ac4235881c.webp)

> A vizuális jegyzet készítője: [Tomomi Imura](https://twitter.com/girlie_mac)

## [Óra előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**A mesterséges intelligencia** (röviden MI) izgalmas tudományterület, amely azt vizsgálja, hogyan érhetjük el, hogy a számítógépek intelligensen viselkedjenek, például olyan dolgokat végezzenek, amelyekben az emberek jók.

A számítógépeket eredetileg [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) azért találta fel, hogy számokon végezzenek műveleteket egy pontosan meghatározott eljárás, egy algoritmus szerint. A modern számítógépek, bár jóval fejlettebbek a 19. században javasolt eredeti modellnél, továbbra is az irányított számítások ugyanazon elvét követik. Így ha pontosan ismerjük a cél eléréséhez szükséges lépések sorrendjét, beprogramozhatjuk a számítógépet a feladat elvégzésére.

![Egy ember fényképe](../../../../translated_images/hu/dsh_age.d212a30d4e54fb5f.webp)

> A fényképet készítette: [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ Egy személy életkorának fénykép alapján történő becslését nehéz teljes, egyértelmű szabályrendszerrel leírni. A becslés téves vagy torzított lehet, ezért nem szabad ellenőrzött életkorként kezelni.

---

Vannak azonban olyan feladatok, amelyekhez nehéz teljes szabályrendszert írni. Ilyen például egy személy életkorának fénykép alapján történő becslése. Kézzel írt szabályok helyett a számítógép sok olyan fényképből tanulhat, amelyekhez a helyes életkor is meg van adva. Ezt a megközelítést **gépi tanulásnak**, nevezzük, és a lecke későbbi részében találkozhatsz vele. A becslései továbbra is pontatlanok lehetnek.

✅ Gondolj néhány olyan feladatra, amelyet számítógépre bízhatnál, és amelynél hasznos lenne az MI. Gondolj a pénzügyekre, az orvoslásra és a művészetekre: hogyan hasznosítják ma ezeken a területeken az MI-t?

## Gyenge MI és erős MI

Gyenge MI | Erős MI
---------------------------------------|-------------------------------------
A gyenge MI olyan MI-rendszereket jelent, amelyeket egy adott feladatra vagy feladatok szűk körére terveztek és tanítottak be.|Az erős MI, más néven általános mesterséges intelligencia (AGI), emberi szintű intelligenciával és megértéssel rendelkező MI-rendszereket jelent.
Ezek az MI-rendszerek képesek elvégezni azokat a feladatokat, amelyekre létrehozták vagy betanították őket, gyakran nagyon jól, ez azonban önmagában nem bizonyítja az emberi szintű általános intelligencia meglétét.|A meghatározások eltérnek, de az AGI általában a szellemi feladatok széles körének elsajátítására és elvégzésére való képességet jelenti. A tudatosság különálló, vitatott kérdés, nem pedig általánosan elfogadott követelmény.
A gyenge MI példái közé tartoznak az olyan virtuális asszisztensek, mint a Siri vagy az Alexa, a streamingszolgáltatások ajánlóalgoritmusai, valamint a meghatározott ügyfélszolgálati feladatokra tervezett csevegőbotok.|Az erős MI elérése az MI-kutatás hosszú távú célja, és olyan MI-rendszerek kifejlesztését igényelné, amelyek feladatok és helyzetek széles körében képesek következtetni, tanulni, megérteni és alkalmazkodni.
A gyenge MI rendkívül specializált, és szűk területén túl nem rendelkezik emberhez hasonló kognitív képességekkel vagy általános problémamegoldó képességgel.|Az erős MI jelenleg elméleti fogalom, és egyetlen MI-rendszer sem érte el az általános intelligencia ezen szintjét.

További információért lásd: **[Általános mesterséges intelligencia](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (AGI).
## Az intelligencia meghatározása és a Turing-teszt

Az **[intelligencia](https://en.wikipedia.org/wiki/Intelligence)** fogalmának használatakor az egyik probléma, hogy nincs egyértelmű meghatározása. Állíthatjuk, hogy az intelligencia összefügg az **absztrakt gondolkodással**, vagy az **öntudattal**, de nem tudjuk pontosan meghatározni.

![Egy macska fényképe](../../../../translated_images/hu/photo-cat.8c8e8fb760ffe457.webp)

> [Fénykép](https://unsplash.com/photos/75715CVEJhI) készítője: [Amber Kipp](https://unsplash.com/@sadmax) az Unsplashről

Az *intelligencia*, fogalmának kétértelműségét szemléltetendő próbálj válaszolni a kérdésre: „Intelligens-e a macska?” Az emberek általában különböző válaszokat adnak, mivel nincs általánosan elfogadott teszt, amellyel eldönthető lenne, igaz-e ez az állítás. Ha pedig szerinted van ilyen, próbáld meg kitölttetni a macskáddal egy IQ-tesztet...

✅ Gondolkodj el egy percig azon, hogyan határozod meg az intelligenciát. Intelligens-e egy varjú, amely képes megoldani egy útvesztőt és élelemhez jutni? Intelligens-e egy gyermek?

---

Az AGI vizsgálatakor a kutatók azt is mérlegelik, hogyan lehet értékelni egy rendszer képességeit. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) egy utánzási játékot javasolt, amelyet ma általában **[Turing-tesztnek](https://en.wikipedia.org/wiki/Turing_test)**. neveznek. Az egyik változatában egy emberi bíró szöveges beszélgetés útján próbálja megkülönböztetni a számítógépet az embertől. Az eredmény az adott helyzetben nyújtott teljesítményt méri; önmagában nem bizonyítja az általános intelligencia vagy a tudatosság meglétét.

> Egy [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman)nevű, Szentpéterváron fejlesztett csevegőbot 2014-ben egy ügyes személyiségtrükk segítségével közel került ahhoz, hogy átmenjen a Turing-teszten. Előre közölte, hogy egy 13 éves ukrán fiú, ami magyarázatot adhatott a hiányos ismeretekre és a szöveg egyes következetlenségeire. Egy ötperces párbeszéd után a bírák 30%-át meggyőzte arról, hogy ember: Turing úgy vélte, hogy egy gép 2000-re képes lesz elérni ezt az eredményt. Fontos azonban megérteni, hogy ez nem jelenti azt, hogy intelligens rendszert hoztunk létre, vagy hogy egy számítógépes rendszer megtévesztette az emberi kérdezőt: nem a rendszer, hanem inkább a bot készítői tévesztették meg az embereket!

✅ Előfordult már, hogy egy csevegőbot elhitette veled, hogy emberrel beszélsz? Hogyan győzött meg?

## Az MI különböző megközelítései

Ha azt akarjuk, hogy egy számítógép emberként viselkedjen, valahogyan modelleznünk kell benne a gondolkodásmódunkat. Ehhez meg kell próbálnunk megérteni, mitől intelligens az ember.

> Ahhoz, hogy intelligenciát programozhassunk egy gépbe, meg kell értenünk saját döntéshozatali folyamataink működését. Egy kis önvizsgálattal felismerhetjük, hogy egyes folyamatok tudat alatt zajlanak – például gondolkodás nélkül meg tudjuk különböztetni a macskát a kutyától –, míg mások következtetést igényelnek.

A probléma kétféleképpen közelíthető meg:

Felülről lefelé irányuló megközelítés (Szimbolikus következtetés) | Alulról felfelé irányuló megközelítés (Neurális hálózatok)
---------------------------------------|-------------------------------------
A felülről lefelé irányuló megközelítés azt modellezi, ahogyan az ember egy probléma megoldása során következtet. Ennek része az emberi **tudás** kinyerése és számítógép által olvasható formában való megjelenítése. Azt is ki kell dolgoznunk, hogyan modellezzük a **következtetést** a számítógépben. | Az alulról felfelé irányuló megközelítés az emberi agy szerkezetét modellezi, amely rengeteg egyszerű egységből áll; ezeket **neuronoknak nevezzük**. Minden neuron a bemenetei súlyozott átlagához hasonlóan működik, és a neuronok hálózatát hasznos problémák megoldására taníthatjuk be **tanítóadatok segítségével**.

Az intelligenciának más lehetséges megközelítései is vannak:

* Az **emergens**, **szinergetikus** vagy **többágenses megközelítés** azon alapul, hogy nagyszámú egyszerű ágens kölcsönhatásából összetett intelligens viselkedés jöhet létre. Az [evolúciós kibernetika](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics)szerint az intelligencia *kialakulhat* egyszerűbb, reaktív viselkedésből a *metarendszer-átmenet folyamatában*.

* Az **evolúciós megközelítés**, vagy **genetikus algoritmus** az evolúció alapelvein nyugvó optimalizálási eljárás.

Ezekkel a megközelítésekkel a kurzus későbbi részében foglalkozunk, most azonban két fő irányra összpontosítunk: a felülről lefelé és az alulról felfelé irányuló megközelítésre.

### A felülről lefelé irányuló megközelítés

A **felülről lefelé irányuló megközelítésben**, a következtetésünket próbáljuk modellezni. Mivel következtetés közben követni tudjuk gondolatainkat, megpróbálhatjuk formalizálni ezt a folyamatot, és beprogramozni a számítógépbe. Ezt nevezzük **szimbolikus következtetésnek**.

Az emberek fejében általában vannak olyan szabályok, amelyek irányítják a döntéshozatalukat. Például amikor egy orvos diagnosztizál egy beteget, észlelheti, hogy a beteg lázas, és ebből arra következtethet, hogy gyulladás lehet a szervezetében. Számos szabályt alkalmazva az adott problémára az orvos eljuthat a végső diagnózishoz.

Ez a megközelítés nagymértékben támaszkodik a **tudásreprezentációra** és a **következtetésre**. Az emberi szakértő tudásának kinyerése nehéz lehet, mert az emberek nem mindig tudják megmagyarázni egy döntés minden lépését. Az olyan feladatoknál, mint az életkor fénykép alapján történő becslése, különösen nehéz lehet teljes és megbízható szabályrendszert írni.

### Az alulról felfelé irányuló megközelítés

Másik lehetőségként megpróbálhatjuk modellezni agyunk legegyszerűbb elemeit, a neuronokat. Létrehozhatunk egy úgynevezett **mesterséges neurális hálózatot** a számítógépben, majd példák segítségével megpróbálhatjuk megtanítani problémák megoldására. Ez a folyamat hasonlít ahhoz, ahogyan egy újszülött megfigyelések révén megismeri a környezetét.

✅ Nézz utána, hogyan tanulnak a csecsemők! Melyek a csecsemő agyának alapvető elemei?

> | És mi a helyzet a gépi tanulással?         |      |
> |--------------|-----------|
> | A mesterséges intelligencia azon területét, amely arra épül, hogy a számítógép adatok alapján megtanuljon megoldani egy problémát, **gépi tanulásnak nevezzük**. Ebben a kurzusban nem foglalkozunk a klasszikus gépi tanulással; ehelyett egy külön tananyagot ajánlunk: [Gépi tanulás kezdőknek](http://aka.ms/ml-beginners) tananyag. |   ![Gépi tanulás kezdőknek](../../../../translated_images/hu/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Az MI rövid története

A mesterséges intelligencia mint tudományterület a 20. század közepén indult. Kezdetben a szimbolikus következtetés volt az uralkodó megközelítés, és számos fontos sikerhez vezetett, például a szakértői rendszerekhez: olyan számítógépes programokhoz, amelyek bizonyos körülhatárolt problématerületeken szakértőként tudtak működni. Hamarosan azonban világossá vált, hogy ez a megközelítés nem skálázható jól. A szakértői tudás kinyerése, számítógépes megjelenítése és a tudásbázis pontosságának fenntartása rendkívül összetett feladatnak bizonyult, amely sok esetben túl költséges volt a gyakorlati alkalmazáshoz. Ez vezetett az úgynevezett [MI-télhez](https://en.wikipedia.org/wiki/AI_winter) az 1970-es években.

<img alt="Brief History of AI" src="../../../../translated_images/hu/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> A kép készítője: [Dmitry Soshnikov](http://soshnikov.com)

Idővel olcsóbbá váltak a számítási erőforrások, és több adat vált elérhetővé, így a neurális hálózatokra épülő megközelítések számos területen, például a gépi látásban és a beszédmegértésben is nagyszerű teljesítményt kezdtek nyújtani az emberekkel összevetve. Az elmúlt évtizedben a mesterséges intelligencia kifejezést többnyire a neurális hálózatok szinonimájaként használták, mert az MI legtöbb ismert sikere ezeken alapul.

A megközelítések változását például egy sakkozó számítógépes program létrehozásán keresztül is megfigyelhetjük:

* A korai sakkprogramok keresésen alapultak: a program kifejezetten megpróbálta felmérni az ellenfél lehetséges lépéseit meghatározott számú következő lépésre előre, és az alapján választotta ki az optimális lépést, hogy milyen legjobb pozíciót lehet elérni néhány lépésen belül. Ez vezetett az úgynevezett [alfa-béta vágás](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) keresési algoritmusának kifejlesztéséhez.
* A keresési stratégiák jól működnek a játszma végén, amikor a keresési teret korlátozza a lehetséges lépések kis száma. A játszma elején azonban a keresési tér óriási, és az algoritmus javítható az emberi játékosok korábbi játszmáiból való tanulással. A későbbi kísérletekben úgynevezett [esetalapú következtetést](https://en.wikipedia.org/wiki/Case-based_reasoning)alkalmaztak, amelynek során a program az aktuális játékálláshoz nagyon hasonló eseteket keresett a tudásbázisban.
* Az emberi játékosokat legyőző modern programok neurális hálózatokon és [megerősítéses tanuláson](https://en.wikipedia.org/wiki/Reinforcement_learning)alapulnak: a programok kizárólag úgy tanulnak meg játszani, hogy hosszú ideig önmaguk ellen játszanak, és tanulnak a saját hibáikból – hasonlóan ahhoz, ahogyan az emberek sakkozni tanulnak. Egy számítógépes program azonban sokkal több játszmát tud lejátszani jóval kevesebb idő alatt, így sokkal gyorsabban tanulhat.

✅ Nézz utána más játékoknak is, amelyeket MI játszott!

Hasonlóképpen megfigyelhetjük, hogyan változott a „beszélgető programok” létrehozásának megközelítése (amelyek átmehetnek a Turing-teszten) :

* Az ilyen típusú korai programok, például az [Eliza](https://en.wikipedia.org/wiki/ELIZA)nagyon egyszerű nyelvtani szabályokon és a bemeneti mondat kérdéssé alakításán alapultak.
* A hangasszisztensek, például a Siri vagy az Alexa, hibrid rendszerek. Neurális hálózatokkal alakítják a beszédet szöveggé és ismerik fel a szándékunkat, majd következtetést vagy egyértelmű algoritmusokat alkalmaznak a szükséges műveletek végrehajtására. Az ezen a területen kínált termékek gyorsan változnak: a Microsoft 2023-ban és 2024-ben kivezette a Cortanát, a Google pedig 2026 szeptemberében elkezdte a Google Assistantot Geminire cserélni a telefonokon.
* A modern nagy nyelvi modellek számos témában képesek párbeszédet létrehozni. Az alkalmazások eszközökkel vagy más összetevőkkel kombinálhatják őket, gördülékeny válaszaik azonban továbbra is lehetnek helytelenek.

<img alt="the Turing test's evolution" src="../../../../translated_images/hu/turing-test-evol.4184696701293ead.webp" width="70%"/>

> A kép készítője Dmitry Soshnikov, [a fénykép](https://unsplash.com/photos/r8LmVbUKgns) készítője: [Marina Abrosimova](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Újabb MI-kutatások

A neurális hálózatok kutatásának közelmúltbeli hatalmas fellendülése 2010 körül kezdődött, amikor nagy nyilvános adathalmazok váltak elérhetővé. A körülbelül 14 millió feliratozott képet tartalmazó hatalmas képgyűjtemény, az [ImageNet](https://en.wikipedia.org/wiki/ImageNet)hívta életre a következő versenyt: [ImageNet Large Scale Visual Recognition Challenge](https://image-net.org/challenges/LSVRC/).

![Az ILSVRC pontossága](../../../../lessons/1-Intro/images/ilsvrc.gif)

> A kép forrása: [Dmitry Soshnikov](http://soshnikov.com)

2012-ben [az AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) mutatta meg a mély [konvolúciós neurális hálózatok](../4-ComputerVision/07-ConvNets/README.md) hatékonyságát az ImageNet osztályozásában. A CNN-eket már 2012 előtt is használták képosztályozásra. 2015-ben a ResNet architektúra további javulást ért el az ImageNet osztályozási benchmarkján ([ResNet-tanulmány](https://doi.org/10.1109/CVPR.2016.90)).

Azóta a neurális hálózatok számos feladatban rendkívül sikeresnek bizonyultak:

---

Év | Jelentett benchmark-összehasonlítások emberi teljesítménnyel
-----|--------
2015 | [Képosztályozás](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Társalgási beszédfelismerés](https://arxiv.org/abs/1610.05256)
2018 | [Automatikus gépi fordítás](https://arxiv.org/abs/1803.05567) (Kínai–angol)
2020 | [Képaláírás-generálás](https://arxiv.org/abs/2009.13682)

Ezek az összehasonlítások meghatározott adathalmazokra, értékelési módszerekre és feladatokra vonatkoznak; nem jelentik azt, hogy egy rendszer minden helyzetben felér az emberi képességekkel.

A nagy nyelvi modelleket, például a BERT-et és a GPT-t, nagy szöveggyűjteményeken tanítják, és konkrétabb feladatokra is adaptálhatók. A kimeneteiket értékelni kell, különösen akkor, ha a hibák károkat okozhatnak. A [természetes nyelvfeldolgozásról](../5-NLP/README.md) a kurzus későbbi részében tanulunk még többet.

## 🚀 Kihívás

Böngéssz az interneten, és derítsd ki, szerinted hol használják a leghatékonyabban a mesterséges intelligenciát. Térképes alkalmazásban, valamilyen beszédet szöveggé alakító szolgáltatásban vagy videojátékban? Nézz utána, hogyan építették fel a rendszert.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Áttekintés és önálló tanulás

Tekintsd át a mesterséges intelligencia és a gépi tanulás történetét ennek a leckének az elolvasásával [ezt a leckét](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Válassz ki egy elemet a lecke elején található vázlatrajzból vagy ebből a leckéből, és kutasd alaposabban, hogy megértsd az evolúcióját alakító kulturális környezetet.

**Feladat**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->