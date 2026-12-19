# Választható: képek létrehozása és szerkesztése MAI képgeneráló modellel

> **Állapot: egy modellen élőben tesztelve, korlátozásokkal.** 2026-12-11-én a `generate` és `edit` műveleteket, a Microsoft Entra ID-bejelentkezést, a méretellenőrzéseket, a képlimitet, valamint a hibás üzembehelyezési név és a túl sok kérés esetén megjelenő hibaüzeneteket (429) egy MAI képgeneráló modell privát tesztüzembe helyezésén próbáltuk ki. Az API-kulcsos bejelentkezést, a tartalomszűrőkkel kapcsolatos hibákat, az átirányításokat, a JPEG-formátumot, a többképes szerkesztést és az 1 048 576 képpontnál nagyobb méreteket **nem** teszteltük (csak néhányat próbáltunk ki egy helyi, hamis szerveren). Ez a tesztmodell 2027-05-01-jén megszűnik, ezért nem felel meg a kurzus hat hónapos szabályának; ez a labor nem nevez meg alapértelmezett modellt, és nem is ajánl egyet. Lásd: [Mielőtt elkezded](#before-you-start).

Ez egy **választható** felhőben futó labor. A többi számítógépes látással foglalkozó lecke a saját gépeden fut. Ez a lecke egy felhőben működő modellt hív meg, ezért Azure-fiókra és üzembe helyezett modellre van szükség, továbbá minden kép pénzbe kerül.

## Amit megtanulsz

- Hogyan kérhetsz meg egy képgeneráló modellt arra, hogy **létrehozzon** egy képet szöveg alapján.
- Hogyan kérheted meg, hogy **szerkesszen** egy általad megadott képet.
- Hogyan tarthatod kicsiben és olcsón a labort egy beépített képlimittel.
- Hogyan használhatod felelősen a generált képeket.

## Mire képesek és mire nem képesek a MAI képgeneráló modelljei

A MAI képgeneráló modellek **szöveget és képeket kapnak bemenetként, és képet állítanak elő kimenetként**. Képeket hoznak létre és szerkesztenek.

Nem **képesek** megnézni egy képet, és megmondani, mi látható rajta. A 2026-12-11-én ellenőrzött Microsoft Learn-oldalak alapján egyetlen MAI-modell sem végez képosztályozást, objektumfelismerést vagy szegmentálást. Ezért marad változatlan a szakasz osztályozással, felismeréssel és szegmentálással foglalkozó leckéinek tartalma. Ezeknek a leckéknek az a célja, hogy megtanuld, hogyan működnek ezek a modellek.

## Mielőtt elkezded

### Először ellenőrizd a modell életciklusát

A modellek elérhetősége gyorsan változik. Ezen a napon, **2026-12-11** ezt találtuk:

| Modellcsalád | A Microsoft Learn szerint |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Előzetes verzió, **2026-11-24-én kivezetve** |
| MAI-Image-2.6, 2.6-Flash | Általánosan elérhetőként szerepel a [kivezetési ütemtervben](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) a kivezetés dátuma: **2027-05-01**. A [modelleket bemutató oldalon](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) előzetes verzióként szerepelnek. A Learn itt ellentmond önmagának. |
| MAI-Image-2.7, 2.7-Flash | Előzetes verzió. A kivezetési ütemtervben még nem szerepelnek. |

Tehát **a lecke írásakor egyetlen MAI képgeneráló modell sem volt egyszerre általánosan elérhető és kellően távol a kivezetéstől** Nyisd meg a kivezetési ütemtervet, válassz egy még elérhető modellt, és használd az üzembe helyezési nevét ott, ahol ez a lecke ezt írja: `<your-deployment-name>`. Az ütemterv az irányadó, nem ez a táblázat.

### Költség

Minden kép pénzbe kerül. Az aktuális árat nem tudtuk leolvasni (az Azure díjszabási oldala szkriptekkel tölti be az árakat). Ellenőrizd az [Azure díjszabási oldalát](https://azure.microsoft.com/pricing/) mielőtt elkezded. A Microsoft egyik példájában az ár $képenként 0,05 USD volt a már kivezetett MAI-Image-2.5-modellnél, ezért ne hagyatkozz erre az összegre.

A jegyzetfüzet **5 képet** használ fel, és ennél áll le: **10**. Csak akkor módosítsd a keretet, ha tisztában vagy a költségekkel.

### Sebességkorlátok

Az új fiókokra alacsony korlátok vonatkozhatnak. A Learn az 1. szintre 6 kérést sorol fel percenként a 2.6-os modelleknél, 2-t percenként a 2.5-ös modelleknél, a 0. szintre pedig (ingyenes) korlátot ír elő. Ha „túl sok kérés” hibát kapsz ((HTTP 429-es állapotkód, `RateLimitReached`)) várd meg a szolgáltatás által a `retry-after-ms` fejlécben (megadott időt, amelyet az üzenet másodpercben jelez,) majd próbáld újra. A nagyon kis kapacitású üzembe helyezéseknél ez a hiba gyakran jelentkezik, akár egymás után küldött egyszeri kéréseknél is. A kód szándékosan nem próbálkozik újra automatikusan, így soha nem kell rejtett újrapróbálkozásért fizetned. A 429-es hiba nem hozott létre képet, ezért nem számít bele a képlimitbe.

Az élő teszt során két másik dolgot is megfigyeltünk: a hibás üzembehelyezési név HTTP 404-es hibát ad a `DeploymentNotFound`kóddal, szerkesztéskor pedig PNG-fájl jön létre, amelynek mérete nem mindig egyezik meg a bemeneti kép méretével (egy 768 x 768-as bemeneti kép 1024 x 1024-es méretben érkezett vissza), ezért az eredmény méretét olvasd le, ne feltételezd, hogy megegyezik a bemenetével.

### Amire szükséged lesz

- Azure-előfizetésre és Microsoft Foundry-erőforrásra.
- Egy üzembe helyezett MAI képgeneráló modellre. Az üzembe helyezéshez olyan szerepkör szükséges, mint például a Cognitive Services Contributor.
- Engedélyre a modell meghívásához. Nem tudtuk kideríteni, melyik adatkezelési szerepkör szükséges az Entra ID-hez, ezért kérdezd meg az erőforrás tulajdonosát.
- Python 3-ra (az offline teszteket a 3.13-as verzióval futtattuk).

## Beállítás

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Állítsd be ezeket a környezeti változókat. A jegyzetfüzet beolvassa őket, de soha nem jeleníti meg az értéküket.

| Változó | Jelentés |
|---|---|
| `MAI_ENDPOINT` | Az erőforrásod címe, például `https://<resource>.services.ai.azure.com` (a végén ne legyen elérési út) |
| `MAI_IMAGE_DEPLOYMENT` | Az üzembe helyezésnek adott név. Nincs alapértelmezett érték. |
| `MAI_API_KEY` | Nem kötelező. Ha nincs beállítva, a kód helyette Microsoft Entra ID-vel jelentkeztet be. |

**Az Entra ID használata javasolt.** A saját bejelentkezésedet használja (például a `az login`) parancs után, és nincs kiszivárogtatható titok. Csak akkor használj kulcsot, ha muszáj; tárold környezeti változóban, és soha ne illeszd be jegyzetfüzetbe, illetve ne véglegesítsd.

## A labor futtatása

Nyisd meg a [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) jegyzetfüzetet, és futtasd cellánként. A következőket végzi el:

1. Csatlakozik, és még bármi elküldése előtt ellenőrzi a beállításaidat.
2. Létrehoz egy bögrét ábrázoló képet.
3. Szerkeszti ezt a képet.
4. A Pillow segítségével vázlatot rajzol, majd képpé alakítja.
5. Összehasonlít egy homályos és egy konkrét utasítást.
6. Megmutatja, mennyi maradt a keretedből.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) egy kisméretű, olvasható kliens. Ellenőrzi a képek méretét **mielőtt** elküldené őket: alapértelmezés szerint mindkét oldalnak legalább 768 képpont hosszúnak kell lennie, a teljes méret pedig legfeljebb 1 048 576 képpont lehet (ez a dokumentált legszigorúbb korlát, így mindenhol működik). Egyes modellek többet engedélyeznek; a MAI Image 2.7 modellkártyája 4 194 304-et ad meg. Nagyobb értéket is megadhatsz a `Limits` paraméternek, ha a modelled ezt engedélyezi.

Az offline tesztek futtatásához (nincs szükség Azure-ra):

```bash
python -m unittest discover -s tests -v
```

## A képek felelős használata

A képgeneráló modellek a Microsoft biztonsági szűrői ellenére is létrehozhatnak káros vagy igazságtalan képeket. A Learn az erőszakot, a szexuális tartalmat, a közszereplőket és a védjegyeket kockázatos területként sorolja fel.

- **Ne** hozz létre vagy szerkessz valódi emberekről készült képeket az engedélyük nélkül, és ne utánozz másokat.
- **Ne** szerkessz gyermekekről készült fényképeket. A kiskorúakról készült fotórealisztikus szerkesztéseket alapértelmezés szerint blokkolja a rendszer.
- **Ne** használj érzékeny személyes adatokat utasításként vagy bemeneti képként.
- A generált embereken tükröződhetnek a tanítóadatok torzításai. Ne csak egy képet, hanem a teljes képsorozatot vizsgáld meg.
- **Jelezd, hogy a kép mesterséges intelligenciával készült** amikor megosztod. Az általunk elolvasott cikkben nem találtunk leírást beépített eredetigazolásról vagy vízjel-metaadatokról, ezért ne feltételezd, hogy maga a fájl jelzi ezt.

Ha egy kérést egy szűrő blokkol, a kód kivételt dob: `MAIContentFilterError`. A tényleges hibaformátum nincs dokumentálva, ezért a kód az üzenet alapján próbálja felismerni. Ez csak becslésként kezelendő.

## További olvasnivaló

- [MAI képgeneráló modellek üzembe helyezése és használata a Microsoft Foundryban](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Modellkivezetési ütemterv](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI-minták](https://github.com/microsoft-foundry/microsoft-ai-samples) (keresd a `mai-image` mappákat)
- Kapcsolódó leckék: [GAN-ok](../10-GANs/README.md) és [multimodális hálózatok](../../X-Extras/X1-MultiModal/README.md)

## Feladat

Végezd el a [feladatot](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->