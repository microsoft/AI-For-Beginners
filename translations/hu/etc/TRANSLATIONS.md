# Fordítások

Az AI for Beginners összes fordítását automatikusan készíti a [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) az angol forrásból. Ebben a tárolóban senki sem fordítja kézzel a leckéket.

## Kérjük, ne végezz kézi módosításokat

Ne hozz létre, ne szerkessz, ne nevezz át, ne helyezz át és ne törölj fájlokat az alábbi helyeken:

- `translations/` és `translated_images/` a tároló gyökerében.
- Bármely más, `translations`nevű mappa, beleértve a `etc/quiz-app/src/assets/translations/`mappát is. Ez a mappa az angol nyelvű, generált kvízadatokat is tartalmazza.
- Bármely olyan fájl, amelynek nevében nyelvkód szerepel, például `README.ja.md`.

A fordító ezeket a fájlokat az angol forrásból generálja újra, ezért a kézi módosításokat felülírja, a nyelvek pedig eltávolodnak egymástól. Az ilyen módosításokat tartalmazó pull requestet lezárjuk, és erre az oldalra irányítunk.

## Mit tegyél helyette

| Amit találtál | Teendő |
|---|---|
| Hiba egy angol nyelvű leckében, jegyzetfüzetben, feladatban vagy kvízkérdésben | Javítsd az angol forrást egy itt benyújtott pull requestben. A fordítások automatikusan követik a módosításokat. Lásd: [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Hibás vagy természetellenes megfogalmazás, elromlott formázás vagy le nem fordított szöveg valamelyik nyelven | Nyiss hibajegyet a [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) projektben, és használd a **Fordítási visszajelzés** űrlapot. |
| Új nyelv támogatására vonatkozó kérés | Nyiss hibajegyet az Azure/co-op-translator projektben, és használd a **Nyelvi támogatás igénylése** űrlapot. A [támogatott nyelvek](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) listája ott található. |
| A kvízalkalmazásban egy kvíz hibásnak vagy elavultnak tűnik | Szerkeszd az angol forrást `etc/quiz-src/questions-en.txt` és jelezd ezt a pull requestben, hogy egy karbantartó újra tudja generálni a kvízadatokat. |

## A kurzus letöltése fordítások nélkül

A tárolóban lévő fájlok többsége a fordításokhoz tartozik. Ha ezek nélkül szeretnéd klónozni a tárolót, használd a „Multi-Language Support” szakaszban ismertetett sparse checkoutot a [README](../README.md).

Köszönjük, hogy minden nyelven segíted a tanulókat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->