# Etikus és felelős MI

Már majdnem befejezted ezt a kurzust, és remélem, mostanra világosan látod, hogy az MI számos formális matematikai módszerre épül, amelyek segítségével összefüggéseket találhatunk az adatokban, és modelleket taníthatunk be az emberi viselkedés bizonyos aspektusainak utánzására. A történelem jelenlegi szakaszában az MI-t nagyon hatékony eszköznek tartjuk arra, hogy mintázatokat nyerjünk ki az adatokból, és ezeket a mintázatokat új problémák megoldására alkalmazzuk.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

A tudományos-fantasztikus művekben azonban gyakran találkozunk olyan történetekkel, amelyekben az MI veszélyt jelent az emberiségre. Ezek a történetek rendszerint az MI valamiféle lázadásáról szólnak, amikor az MI úgy dönt, hogy szembeszáll az emberekkel. Ez azt feltételezi, hogy az MI-nek valamilyen érzelme van, vagy olyan döntéseket hozhat, amelyekre a fejlesztői nem számítottak.

A valódi kockázatok hétköznapibbak. A kurzusban szereplő modellek közül sok numerikus számításokkal tanul meg mintázatokat, míg más MI-rendszerek szimbolikus szabályokat használnak. Mindkét típusú rendszer okozhat kárt helytelen használat, hibák vagy tervezési döntések miatt, még akkor is, ha senki sem akar kárt okozni.

## A felelős MI alapelvei

Az MI véletlen vagy szándékos helytelen használatának elkerülése érdekében a Microsoft meghatározza a felelős MI fontos [alapelveit](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). A hat alapelv a következő:

* **Méltányosság**: Az MI-rendszereknek méltányosan kell bánniuk mindenkivel. A korábbi felvételi döntéseken betanított felvételi modell megismételheti a múltbeli diszkriminációt. Vizsgáld meg a betanítási adatokat és az eredményeket a különböző embercsoportok esetében, és vond be az érintetteket is. Az adatok kiegyensúlyozása önmagában nem tesz méltányossá egy rendszert.
* **Megbízhatóság és biztonság**: Az MI-rendszereknek megbízhatóan és biztonságosan kell működniük. A modellek hibáznak, és a tesztelésükhöz használt adatoktól eltérő adatokon másképp viselkedhetnek. Teszteld a modellt abban a környezetben, ahol használni fogják. Gondold át, hogyan hibázhat, és vezess be a lehetséges károknak megfelelő védelmi intézkedéseket. A modell pontszáma nem mindig valódi valószínűség: előfordulhat, hogy egy modell, amely azt mondja, „90%-ig biztos”, az esetek kevesebb mint 90%-ában bizonyul helyesnek.
* **Adatvédelem és biztonság**: Az MI-rendszereknek biztonságosnak kell lenniük, és tiszteletben kell tartaniuk a magánéletet. Egy modell megjegyezheti a betanítási adatok egyes részeit, és később felfedheti azokat. Csak a szükséges érzékeny adatokat gyűjtsd, szabályozd, hogy ki férhet hozzájuk, és vizsgáld felül a rendszer teljes életciklusa során felmerülő kockázatokat. Attól, hogy egy modellt adatokon tanítanak be, az adatok még nem válnak bizalmassá.
* **Befogadás**: Az MI-rendszereknek mindenkit segíteniük és bevonniuk kell, háttértől függetlenül. A rendszer tervezése és tesztelése során vonj be különböző igényű és hátterű embereket, köztük fogyatékossággal élőket is. Ellenőrizd, hogy a rendszer hozzáférhető-e, és jól működik-e azoknál a csoportoknál, amelyek ritkán szerepelnek az adatokban.
* **Átláthatóság**: Az MI-rendszereknek érthetőnek kell lenniük. Tájékoztasd az embereket arról, ha MI-t használnak, hogy mire használják, és mik a korlátai. Az értelmezhető modell olyan modell, amelynek döntéseit az emberek meg tudják magyarázni. Ez hasznos, de önmagában nem bizonyítja, hogy a rendszer biztonságos vagy méltányos.
* **Elszámoltathatóság**: Az MI-rendszerekért az embereknek kell felelősséget vállalniuk. Határozd meg, hogy mely személyek és szervezetek felelnek a döntésekért, a felügyeletért és a problémák megoldásáért. Az emberi felügyelet csak akkor működik, ha az érintetteknek van felhatalmazásuk az eredmény megkérdőjelezésére vagy helyesbítésére. Nem elég egy embert beilleszteni a munkafolyamatba.

## Eszközök a felelős MI-hez

A Microsoft kifejlesztette a [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) eszközkészletet, amely a következő eszközöket tartalmazza:

* Interpretability Dashboard (InterpretML)
* Fairness Dashboard (FairLearn)
* Error Analysis Dashboard
* Responsible AI Dashboard, amely a következőket tartalmazza:

   - EconML – oksági elemzésre szolgáló eszköz, amely a „mi lenne, ha” típusú kérdésekre összpontosít
   - DiCE – kontrafaktuális elemzésre szolgáló eszköz, amely megmutatja, mely jellemzőket kell megváltoztatni a modell döntésének befolyásolásához

Az MI etikájáról további információért látogass el erre az oldalra: [erre a leckére](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) a Machine Learning Curriculum tananyagában, amely feladatokat is tartalmaz.

## Áttekintés és önálló tanulás

Végezd el ezt a [tanulási modult](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) a felelős MI-ről való további tanuláshoz.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->