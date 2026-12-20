# Többmodalitású hálózatok

A transzformátormodellek NLP-feladatok megoldásában elért sikere után hasonló architektúrákat alkalmaztak a számítógépes látás területén is. A multimodális modellek különböző típusú adatokat, például képeket és szöveget kombinálnak. Ez a lecke bemutatja a CLIP-et, amely képeket társít szövegekhez, majd a szövegből képeket létrehozó generátorokat: a DALL·E-t (visszavont modell, amelyet csak történeti érdekességként tartanak meg) és az azt felváltó, hosztolt szöveg-kép modelleket.

## Kontrasztív nyelvi-kép előtanítás (CLIP)

A CLIP fő ötlete az, hogy összehasonlítsunk szöveges utasításokat egy képpel, és meghatározzuk, mennyire felel meg a kép az utasításnak.

![A CLIP külön képi és szöveges kódolókat használ a párosított reprezentációk összehasonlítására](../../../../../translated_images/hu/clip-arch.b3dbf20b4e8ed8be.webp)

> *Kép forrása: [az OpenAI CLIP-ről szóló blogbejegyzése](https://openai.com/index/clip/)*

A modellt az internetről származó képeken és azok képaláírásain tanítják. Minden egyes köteghez N párt veszünk: (kép, szöveg), és ezeket vektorreprezentációkká alakítjuk: I<sub>1</sub>, ..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Ezután ezeket a reprezentációkat párosítjuk. A veszteségfüggvény célja, hogy maximalizálja az egy párnak megfelelő vektorok közötti koszinuszhasonlóságot (például I<sub>i</sub> és T<sub>i</sub>)között, a többi pár közötti koszinuszhasonlóságot pedig minimalizálja. Ezért nevezik ezt a megközelítést **kontrasztívnak**.

A CLIP-modell és -könyvtár elérhető az [OpenAI GitHub-tárházában](https://github.com/openai/CLIP). A megközelítést ismerteti az [OpenAI CLIP-ről szóló blogbejegyzése](https://openai.com/index/clip/), részletesebben pedig a [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf).

A modell előtanítása után képeket és szöveges utasításokat adhatunk meg neki, hogy hasonlósági pontszámokat kapjunk. A pontszámokra alkalmazott softmax relatív értékeket ad a megadott jelöltekhez, nem pedig kalibrált valószínűségeket arról, hogy egy leírás igaz-e. A pontszámok és az előrejelzések a megadott utasításoktól és alternatíváktól függenek. A CLIP többféle feladatra használható:

**Képosztályozás**

Tegyük fel, hogy a képeket például macskák, kutyák és emberek szerint kell osztályoznunk. Ebben az esetben megadhatunk a modellnek egy képet és több szöveges utasítást:: "*egy macska képe*", "*egy kutya képe*", "*egy ember képe*". Válasszuk ki a legmagasabb hasonlósági pontszámú utasítást, szem előtt tartva, hogy előfordulhat, hogy a helyes leírás nem szerepel a lehetőségek között.

![Ugyanaz a CLIP-ábra: minden képet egy rácsban minden szöveges utasítással összevet; az osztályozás az adott kép sorában a legmagasabb pontszámot választja ki](../../../../../translated_images/hu/clip-class.3af42ef0b2b19369.webp)

> *Kép forrása: [az OpenAI CLIP-ről szóló blogbejegyzése](https://openai.com/index/clip/)*

**Szövegalapú képkeresés**

Az ellenkezőjét is megtehetjük. Ha képek gyűjteménye áll rendelkezésünkre, megadhatjuk a modellnek ezt a gyűjteményt és egy szöveges utasítást; így megkapjuk azt a képet, amely a legjobban hasonlít a megadott utasításra.

## ✍️ Példa: [A CLIP használata képosztályozásra és képkeresésre](Clip.ipynb)

Nyisd meg a [Clip.ipynb](Clip.ipynb) jegyzetfüzetet, hogy megnézd működés közben a CLIP-et.

## Képgenerálás VQGAN+CLIP-pel

A CLIP képes **képek generálására** szöveges utasításból is. Ehhez szükségünk van egy **generátormodellre** amely vektoros bemenet alapján képes képeket generálni. Az ilyen modellek egyike a [VQGAN](https://compvis.github.io/taming-transformers/) (vektorkvantált GAN).

A VQGAN-megközelítés egy konvolúciós képkódolót és -dekódolót kombinál egy megtanult **kódkönyvvel**, amely újrafelhasználható képrészletek gyűjteménye. A tanítás során egy képpatch-alapú **diszkriminátor** segít a dekódernek valósághű részleteket létrehozni. A diszkriminátor olyan hálózat, amely megítéli, hogy egy kép egyes képpatch-ei valódinak tűnnek-e. Ezután egy autoregresszív transzformátor megtanulja megjósolni a kódkönyv-bejegyzések sorozatait; az eredeti munka így generál új képeket. Egy külön, CLIP által irányított optimalizálás a dekódert a transzformátorból történő mintavételezés nélkül is használhatja.

Tudj meg többet a VQGAN-ról a [Taming Transformers](https://compvis.github.io/taming-transformers/) weboldalán.

Sem a VQGAN, sem a hagyományos GAN nem garantálja, hogy minden bemenethez összefüggő képet készít. A CLIP-vezérlés lehetőséget ad arra, hogy a generálást egy szöveges leírás felé tereljük, de nem garantálja, hogy az eredmény megfelel annak.

![A generátor képet hoz létre, amelyet a CLIP összevet egy szöveges utasítással; az összehasonlítás irányítja az optimalizálást](../../../../../translated_images/hu/vqgan.5027fe05051dfa31.webp)

Egy szöveges utasításnak megfelelő kép létrehozásához egy véletlenszerű kódolóvektorral kezdünk, amelyet a VQGAN-nak adunk meg, hogy képet állítson elő. Ezután a CLIP egy veszteségfüggvényt hoz létre, amely megmutatja, mennyire felel meg a kép a szöveges utasításnak. A cél ennek a veszteségnek a minimalizálása, a bemeneti vektor paramétereinek visszaterjesztéssel történő módosításával.

A VQGAN+CLIP-et megvalósító egyik könyvtár a [Pixray](https://github.com/pixray/pixray)volt. Fő ágán 2022 óta nem történt változás, ezért inkább történeti példaként tekints rá, ne olyan eszközként, amellyel érdemes belevágni.

![A Pixray által készített kép](../../../../../translated_images/hu/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![A Pixray által készített kép](../../../../../translated_images/hu/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![A Pixray által készített kép](../../../../../translated_images/hu/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
A következő utasítás alapján generált kép: *közeli akvarellportré egy fiatal férfi irodalomtanárról, könyvvel* | A következő utasítás alapján generált kép: *közeli olajfestmény-portré egy fiatal női informatikatanárról, számítógéppel* | A következő utasítás alapján generált kép: *közeli olajfestmény-portré egy idős férfi matematikatanárról, táblával a háttérben*

> Képek a **Mesterséges tanárok** gyűjteményből, amelynek összeállítója [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (visszavont) és ami felváltotta

A DALL·E az OpenAI első, széles körben ismert szöveg-kép modellcsaládja volt. Ma már **nem érhető el**, ezért ma már nem futtatható. Történeti szempontból mégis érdemes ismerni, mert a két változat két különböző ötletet használt.

* **DALL·E 1** ([bejelentése](https://openai.com/index/dall-e/)) a GPT-3 egy 12 milliárd paraméteres változata volt. A szöveget és a képet egyetlen tokenfolyamként kezelte, így egy szöveges utasítást képtokenekkel tudott folytatni.
* **DALL·E 2** ([bejelentése](https://openai.com/index/dall-e-2/)) egy **diffúziós modellt** használt, amelyet a CLIP képi beágyazásai irányítottak egyetlen tokensorozat helyett&#46; A diffúziós modell véletlenszerű zajból indul ki, majd lépésről lépésre eltávolítja azt&#46; Lásd a [szerzők kutatási leírását](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

Az OpenAI [kivezetési oldala](https://developers.openai.com/api/docs/deprecations) (2026&#45;12&#45;11&#45;én olvastuk) felsorolja `dall-e-2` és `dall-e-3` amelynek leállítási dátuma 2026&#46; május 12&#46;, és helyettesítőként a képgenerálási útmutatójára mutat&#46; A Microsoft Learn [közvetlenül az Azure által kínált modellek listája](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (2026&#45;12&#45;11&#45;én olvastuk) már nem sorol fel egyetlen DALL·E&#45;modellt sem&#46; Nem tudtuk megerősíteni, hogy a DALL·E 1 mikor vált elérhetetlenné&#46;

### A mai szövegből képet generáló modellek

A Microsoft Foundryban a szövegből képet generáló modellek ma főként két családból származnak&#58; az OpenAI **gpt-image** modelljei és a Microsoft **MAI-Image** modelljei&#46; A fenti Learn&#45;oldal felsorolja a gpt&#45;image&#45;modelleket, az opcionális [MAI képes modellek labor](../../4-ComputerVision/X1-MAIVision/README.md) a MAI&#45;Image API&#45;t használja&#46;

Miben különböznek a 2021&#45;es és 2022&#45;es megközelítésektől? A DALL·E 2 mögött álló diffúzió ma a képgenerátorok elterjedt alapja, a Microsoft pedig diffúzióalapúként írja le a MAI&#45;Image 2&#46;7&#45;et a [modell&#45;adatlapján](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (az általunk olvasott PDF 2026 novemberéből származik)&#46; Nem találtunk a gpt&#45;image&#45;modellekhez hasonló architektúra&#45;leírást, ezért nem állítunk ilyet&#46; Két gyakorlati különbséget könnyebb ellenőrizni&#58; a jelenlegi modellek egy általad megadott képet is képesek **szerkeszteni** , és hosztolt szolgáltatásként, saját üzembe helyezéseddel veheted őket igénybe, nem pedig úgy, hogy magad futtatod a modellt&#46;

A modellnevek és a dátumok gyorsan változnak, ezért ez a táblázat pillanatfelvétel, nem ajánlás&#46; Mielőtt bármelyik modellt használnád, ellenőrizd a [Foundry modellkivezetési ütemtervét](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) &#46;

**Képmodellek 2026 decemberében** (Microsoft Learn, olvasva&#58; 2026&#45;12&#45;11)

| Modell | Állapot | Kivezetés dátuma |
|---|---|---|
| gpt-image-1 | Előzetes verzió | 2026-10-28 (már kivezetve) |
| gpt-image-1-mini | GA | 2027-04-07 |
| gpt-image-1.5 | GA | 2027-06-16 |
| gpt-image-2 | GA | 2027-10-21 |
| gpt-image-2.5-flare | GA | 2027-09-09 |
| gpt-image-2.5-sunburst | GA | 2027-09-09 |
| MAI&#45;Image&#45;2&#46;6 és 2&#46;6&#45;Flash | GA a kivezetési ütemtervben, előzetes verzió a modellek oldalán | 2027-05-01 |
| MAI&#45;Image&#45;2&#46;7 és 2&#46;7&#45;Flash | Előzetes verzió | nincs feltüntetve |

Az OpenAI saját API&#45;jának dátumai eltérhetnek az Azure dátumaitól&#46; Például az OpenAI kivezetési oldala ezt tünteti fel&#58; `gpt-image-2` 2027&#46; február 10&#45;i leállítási dátummal, ami a fenti Azure&#45;dátumnál korábbi&#46; Mindig ellenőrizd, melyik platformot fogod használni&#46; Azt sem tudtuk megerősíteni, hogy minden modell nyitva áll&#45;e az új felhasználók előtt, illetve szükséges&#45;e regisztráció; a Microsoft [korlátozott hozzáférésű modellekről szóló oldala](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) szerint regisztrációra csak a korlátozott hozzáférésűként megjelölt modelleknél van szükség&#46;

### Szövegből videó

A modellek szövegből rövid videókat is képesek generálni&#46; A legismertebb az OpenAI Sorája&#46; Az OpenAI [súgócikke](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (2026&#45;12&#45;11&#45;én olvastuk) szerint a Sora webes és alkalmazásos szolgáltatásait 2026&#46; április 26&#45;án, a Sora API&#45;t pedig 2026&#46; szeptember 24&#45;én megszüntették&#46; Ugyanez a kivezetési oldal felsorolja `sora-2` közvetlen helyettesítő nélkül&#46; A Microsoft Learn modelloldala azonban még mindig úgy írta le `sora-2` mint amely „előzetes verzióban” van, és ugyanazon a napon nem tudtuk ellenőrizni az Azure&#45;os leállítási dátumát&#46; Mivel a források ellentmondanak egymásnak, ez a lecke nem használ és nem ajánl videómodellt&#46;

## Képek 2023&#45;ból

Ez a három kép 2023 júniusában készült a DALL·E 2&#45;vel, amelyet azóta kivezettek&#46; Megmutatják, mire voltak képesek akkoriban a képgenerátorok; ha meg szeretnéd ismételni a kísérletet, használj egy jelenlegi modellt&#46;

![Egy fiatal férfi irodalomtanár közeli, akvarellportréja, kezében egy könyvvel](../../../../../translated_images/hu/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Egy fiatal női informatikatanár közeli olajportréja, számítógéppel](../../../../../translated_images/hu/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Egy idősebb férfi matematikatanár olajportréja, amint egy tábla előtt áll](../../../../../translated_images/hu/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
2023&#46; június, DALL·E 2 (kivezetve)&#46; Utasítás&#58; *közeli akvarellportré egy fiatal férfi irodalomtanárról, kezében egy könyvvel* | 2023&#46; június, DALL·E 2 (kivezetve)&#46; Utasítás&#58; *közeli olajportré egy fiatal női informatikatanárról, számítógéppel* | 2023&#46; június, DALL·E 2 (kivezetve)&#46; Utasítás&#58; *közeli olajportré egy idős férfi matematikatanárról, egy tábla előtt*

A generált képek tükrözhetik a tanítóadatok torzításait, vagy félreábrázolhatnak embereket és részleteket&#46; Értékeld a kimeneteket a tervezett felhasználás szempontjából, tájékoztasd az embereket, ha egy kép mesterséges intelligenciával készült, és ne kezeld bizonyítékként a generált tartalmat&#46;

## Hosztolt szöveg&#45;kép modell kipróbálása

Ha egy jelenlegi hosztolt modellel szeretnél képeket generálni és szerkeszteni, lásd az opcionális [MAI képes modellek labort](../../4-ComputerVision/X1-MAIVision/README.md)&#46; Azure&#45;fiókra van szükség hozzá, képenként fizetni kell, és 2026&#45;12&#45;11&#45;én élőben teszteltük az egyik modellt&#46;

## Hivatkozások

* VQGAN&#45;tanulmány&#58; [Transzformátorok megszelídítése nagy felbontású képszintézishez](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP&#45;tanulmány&#58; [Természetes nyelvi felügyeletből tanult, átvihető vizuális modellek](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->