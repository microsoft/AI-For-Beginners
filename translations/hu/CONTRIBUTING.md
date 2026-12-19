# Hozzájárulás az AI for Beginners projekthez

Köszönjük, hogy segítesz az új tanulóknak. Javíthatsz egy leckét, kijavíthatsz egy jegyzetfüzetet, helyrehozhatsz egy hivatkozást, vagy érthetőbbé tehetsz egy magyarázatot. Ez az útmutató elmagyarázza, hogyan javasolhatsz módosítást, és mire figyelnek az ellenőrök. Az AI-kódoló ügynököknek is követniük kell a [AGENTS.md](./AGENTS.md).

## Mielőtt nekikezdesz

**Közreműködői licencszerződés (CLA).** A legtöbb közreműködéshez CLA szükséges, amelyben kijelented, hogy jogosult vagy megadni nekünk a közreműködésed felhasználásához szükséges jogokat, és meg is adod ezeket. Részletekért látogass el ide: <https://cla.opensource.microsoft.com>. Amikor pull requestet nyitsz, egy bot ellenőrzi, hogy alá kell-e írnod a szerződést, és tájékoztat a teendőkről. A Microsoft CLA-t használó összes tárolóhoz elegendő egyszer aláírnod.

**Magatartási kódex.** Ez a projekt a következőt követi: [A Microsoft nyílt forráskódú magatartási kódexe](./CODE_OF_CONDUCT.md). Kérdéseidet vagy aggályaidat ide küldd: [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Kérdések és segítség.** Lásd: [SUPPORT.md](./SUPPORT.md). A biztonsági réseket bizalmasan jelentsd, ahogyan azt a [SECURITY.md](./SECURITY.md) ismerteti. Ne nyiss nyilvános hibajegyet biztonsági rés miatt.

## A fordítások automatikusan készülnek

> **Ne szerkeszd a lefordított fájlokat.** Minden fordítás automatikusan készül a következővel: [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) az angol forrásból. A fordítások kézi módosítását nem fogadjuk el, a fordító pedig felülírja őket.

- Ne adj hozzá, ne szerkessz, ne nevezz át és ne törölj semmit a következőben: `translations/`, `translated_images/` vagy bármely más, ilyen nevű mappában: `translations`.
- Ha egy hiba minden nyelven megjelenik, javítsd ki az angol fájlt ebben a tárolóban. A fordítások automatikusan frissülnek.
- Ha egy adott nyelv problémáját szeretnéd jelezni, például hibás megfogalmazást, elromlott formázást vagy le nem fordított szöveget, illetve új nyelvet szeretnél kérni, nyiss hibajegyet itt: [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- A lefordított fájlokat módosító pull requestet lezárjuk, és erre a szakaszra mutatunk.

További részletek itt: [stb./TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Mivel járulhatsz hozzá?

Hasznos közreműködések:

- Javítsd ki az elírásokat, a nyelvtani hibákat és a hibás vagy áthelyezett hivatkozásokat.
- Javítsd ki azokat a kódokat, amelyek már nem futnak, mert megváltozott egy könyvtár, kivezetésre került egy modell, vagy áthelyeztek egy adathalmazt.
- Magyarázz el érthetőbben egy fogalmat, vagy adj hozzá alternatív szöveget, leíró hivatkozásszöveget és képaláírásokat.
- Vállalj el egy témát a „Közreműködőket keresünk” listáról itt: [stb./CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Mielőtt új leckén vagy projekten, új függőségen vagy eszközön, a webhelyen, a buildfolyamaton vagy a CI-n végzett módosításon, illetve több leckét érintő átíráson kezdenél dolgozni, nyiss hibajegyet, és várd meg egy karbantartó válaszát.

## Irányelvek

### Legyen kis terjedelmű, és indokold meg

Egy pull requestben egyetlen logikai módosítást végezz. Írd le, mi változott, és miért („a hivatkozás 404-es hibát adott”, „a jegyzetfüzet nem futott a jelenlegi Keras-verzióval”). Az ellenőrök először a leírást olvassák el. Hivatkozz a kapcsolódó hibajegyre.

### Gondoskodj róla, hogy a kód fusson

Futtass minden módosított jegyzetfüzetet vagy szkriptet az elejétől a végéig tiszta környezetben, és írd le a pull requestben, hogy mit futtattál. Használj Python 3.11-et vagy 3.12-t (lásd [troubleshoot.md](./troubleshoot.md)). Jelölj meg minden ellenőrzést `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` vagy `NOT RUN`nevezd meg a parancsot és a környezetet, és ne állítsd be a gyors ellenőrzést teljes futtatásként. [AGENTS.md](./AGENTS.md) meghatározza a címkéket, a [stb./notebook-tests](./etc/notebook-tests/README.md) pedig képes futtatni egy jegyzetfüzetet és elmenteni az igazolást.

### Használj aktuális, támogatott modelleket

Egyetlen olyan modell sem lehet elavult, kivezetett, örökölt vagy előzetes verziójú, amelynek használatát a példa, feladat vagy labor elvárja a tanulótól. Ideális esetben a közzétételétől számítva még legalább hat hónapig elérhető.

Ha elavult modellt találsz, cseréld le. Ezután futtasd újra és javítsd ki az összes kódmintát és feladatot, amely használta, és frissítsd az azt említő szöveget, kimeneteket, képernyőképeket és kvízkérdéseket. Futtasd a következőt: [model preflight](./etc/model-preflight/README.md) és illeszd be az eredményét a pull requestbe. A történelmi említések, például „a GPT-3 2020-ban jelent meg”, megtartják az eredeti modellnevet. A teljes szabályzat itt található: [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Rögzítsd és szinkronizáld a függőségeket

Rögzítsd a csomagok pontos verzióját a nyilvános csomagnyilvántartásokban (PyPI és npm). Tartsd `requirements.txt` és `.devcontainer/requirements.txt` azonos állapotban. A Binder külön `binder/requirements.txt`fájllal rendelkezik. Indokold meg az új függőségeket a pull requestben, és soha ne véglegesíts hitelesítő adatokat vagy privát csomagforrásokra mutató URL-eket.

### Kvízek

Szerkeszd az angol nyelvű kvíz forrásfájlját, `etc/quiz-src/questions-en.txt`. Ne szerkeszd a generált JSON-t itt: `etc/quiz-app/src/assets/translations/`. A pull requestben jelezd, hogy módosult a kvíz forrása, hogy egy karbantartó újra létrehozhassa a JSON-t. A kvízalkalmazás módosítása előtt futtasd a következőt: `npm run lint` a következőben: `etc/quiz-app`.

### Hivatkozások, képek és akadálymentesség

A tárolón belül használj relatív hivatkozásokat és leíró hivatkozásszöveget. Ellenőrizd, hogy minden hozzáadott vagy megtartott hivatkozás továbbra is működik-e. Minden képhez adj olyan alternatív szöveget, amely leírja, mi látható rajta.

### Ne legyenek titkok és személyes adatok

Ne véglegesíts kulcsokat, tokeneket, végpontokat, személyes adatokat vagy privát csomagforrásokra mutató URL-eket, és azt is ellenőrizd, hogy a jegyzetfüzetek kimenetei se tartalmazzanak ilyesmit.

## Pull request ellenőrzőlista

A [pull request sablon](./.github/PULL_REQUEST_TEMPLATE.md) ugyanezt a listát tartalmazza.

- [ ] Egyetlen logikai módosítást végeztem, és a leírásban megindokoltam.
- [ ] Csak angol nyelvű fájlokat módosítottam. Nem módosítottam semmit a következőben: `translations/`, `translated_images/` vagy bármely más, ilyen nevű mappában: `translations`.
- [ ] Minden módosított jegyzetfüzetet vagy szkriptet lefuttattam, és leírtam, mi futott le, illetve mi nem.
- [ ] A módosított példákban szereplő összes modell aktuális. A lecserélt modelleket minden használati helyen újrafuttattam, és mellékeltem az előzetes ellenőrzés eredményét.
- [ ] A hivatkozások működnek, a képekhez pedig van alternatív szöveg.
- [ ] A függőségek verziója rögzített, és a két követelményfájl megegyezik.
- [ ] Nincsenek titkok, végpontok vagy személyes adatok.
- [ ] Hozzáadtam egy sort a következőhöz: [changelog.md](./changelog.md) ha a változást a tanulók észre fogják venni.

## Szerkesztőségi hatókör és harmadik féltől származó termékek

Ez a kurzus ötleteket tanít, nem termékeket. Egy lecke akkor nevez meg egy eszközt, könyvtárat, modellt vagy szolgáltatást, ha az segít a tanulóknak megérteni egy fogalmat vagy elvégezni egy feladatot, és hivatkozik a hivatalos dokumentációra. Az olyan pull requestek, amelyek olyan terméket, szolgáltatást, kurzust, hírlevelet vagy személyes projektet népszerűsítenek, amelyre a leckének nincs szüksége, nem tartoznak a projekt hatókörébe, kivéve, ha egy karbantartóval előzetesen megállapodtak erről egy hibajegyben. Ne adj hozzá partnerprogramos vagy követő hivatkozásokat.

## Ellenőrzés és automatizált tesztek

Minden pull requestet egy karbantartó ellenőriz. Az automatizált ellenőrzések közé tartozik a CodeQL, a jegyzetfüzetek biztonsági vizsgálata, valamint a kvízalkalmazás biztonsági és böngészőtesztjei. A Dependabot függőségi frissítéseket javasol. A következő alatti módosításokhoz `.github/`, valamint a következő módosításokhoz: `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` és `CODE_OF_CONDUCT.md`, mindig szükség van egy karbantartó ellenőrzésére.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->