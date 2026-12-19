# Genetikus algoritmusok

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetikus algoritmusok** (GA) egy **evolúciós megközelítésen** alapulnak a mesterséges intelligenciában, amelyben a lehetséges megoldások egy populációja fejlődik, hogy jó megoldást találjon. A genetikus algoritmusok nem garantálnak optimális eredményt. A módszert 1975-ben javasolta [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

A genetikus algoritmusok a következő elképzeléseken alapulnak:

* A probléma érvényes megoldásai reprezentálhatók **génekként**
* **A keresztezés** lehetővé teszi két megoldás kombinálását, hogy egy új, érvényes megoldást kapjunk
* **A szelekció** néhány **illeszkedési függvény**
* **A mutációk** az optimalizálás megzavarására és a lokális minimumokból való kijutásra szolgálnak

Ha genetikus algoritmust szeretnél megvalósítani, a következőkre lesz szükséged:

 * Találj egy módszert a probléma megoldásainak kódolására **génekkel** g&in;&Gamma;
 * A gének halmazán &Gamma; meg kell adnunk egy **illeszkedési függvényt** fit: &Gamma;&rightarrow;**R**. A kisebb függvényértékek jobb megoldásoknak felelnek meg.
 * Meg kell határozni a **keresztezés** mechanizmusát, amely két gént kombinál egy új, érvényes megoldássá. Keresztezés: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Meg kell határozni a **mutáció** mechanizmusát. Mutáció: &Gamma;&rightarrow;&Gamma;.

Sok esetben a keresztezés és a mutáció meglehetősen egyszerű algoritmus, amely numerikus sorozatokként vagy bitvektorokként kezeli a géneket.

A genetikus algoritmus konkrét megvalósítása esetenként változhat, de az általános felépítése a következő:

1. Válasszunk egy kezdeti G populációt&subset;&Gamma;
2. Válasszuk ki véletlenszerűen az egyik műveletet, amelyet ebben a lépésben végrehajtunk: keresztezés vagy mutáció
3. **Keresztezés**:
  * Válasszunk ki véletlenszerűen két gént: g<sub>1</sub>, g<sub>2</sub> &in; G
  * Számítsuk ki a keresztezést: g=keresztezés(g<sub>1</sub>,g<sub>2</sub>)
  * Ha fit(g)<fit(g<sub>1</sub>) vagy fit(g)<fit(g<sub>2</sub>) – cseréljük le a populáció megfelelő génjét g-re.
4. **Mutáció** – válasszunk ki véletlenszerűen egy g gént&in;a G-ből, és cseréljük le a mutáció(g)
5. Ismételjük a 2. lépéstől, amíg a fit értéke elég kicsi nem lesz, vagy el nem érjük a lépések számának korlátját.

## Jellemző feladatok

A genetikus algoritmusokkal tipikusan megoldható feladatok:

1. Ütemezés optimalizálása
1. Optimális csomagolás
1. Optimális vágás
1. Kimerítő keresés felgyorsítása

## ✍️ Feladatok: genetikus algoritmusok

Folytasd a tanulást a következő jegyzetfüzetekben:

Látogass el ide: [ehhez a jegyzetfüzethez](Genetic.ipynb) két, genetikus algoritmusokat alkalmazó példáért:

1. Kincs igazságos elosztása
1. A 8 vezér problémája

## Összefoglalás

A genetikus algoritmusokat számos probléma, köztük logisztikai és keresési problémák megoldására használják. A területet a pszichológia és a számítástechnika témáit ötvöző kutatások inspirálták. 

## 🚀 Kihívás

„A genetikus algoritmusokat egyszerű megvalósítani, de a működésüket nehéz megérteni.” [forrás](https://wikipedia.org/wiki/Genetic_algorithm) Kutass fel egy genetikus algoritmus-megvalósítást, például egy Sudoku-feladvány megoldására, és magyarázd el a működését vázlat vagy folyamatábra formájában.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Áttekintés és önálló tanulás

Nézd meg [ezt a nagyszerű videót](https://www.youtube.com/watch?v=qv6UVOQ0F44) amely arról szól, hogyan tanulhat meg a számítógép Super Marióval játszani genetikus algoritmusokkal tanított neurális hálózatok segítségével. A következő részben többet tanulunk arról, hogyan tanítható meg a számítógép hasonló játékokra [a következő részben](../22-DeepRL/README.md).

## [Feladat: Diofantoszi egyenlet](Diophantine.ipynb)

A cél egy úgynevezett **diofantoszi egyenlet** megoldása – olyan egyenleté, amelynek egész gyökei vannak. Például tekintsük az a+2b+3c+4d=30 egyenletet. Meg kell találnod az egyenletet kielégítő egész gyököket.

*Ezt a feladatot az alábbi bejegyzés inspirálta: [ez a bejegyzés](https://habr.com/post/128704/).*

Tippek:

1. A gyökök a következő intervallumba eshetnek: [0;30]
1. Génként használhatod a gyökök értékeit tartalmazó listát

Használd a [Diophantine.ipynb](Diophantine.ipynb) fájlt kiindulási pontként.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->