# Prijevodi

Sve prijevode tečaja AI for Beginners automatski izrađuje [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) na temelju izvornika na engleskom. Ljudi ne prevode lekcije ručno u ovom repozitoriju.

## Nemojte ručno unositi izmjene

Nemojte stvarati, uređivati, preimenovati, premještati ni brisati datoteke na ovim mjestima:

- `translations/` i `translated_images/` u korijenu repozitorija.
- Bilo koja druga mapa nazvana `translations`, uključujući `etc/quiz-app/src/assets/translations/`. Ta mapa sadrži i generirane podatke za kviz na engleskom.
- Svaka datoteka čije ime sadrži jezični kod, kao što je `README.ja.md`.

Prevoditelj ponovno generira te datoteke iz izvornika na engleskom, pa se ručna izmjena prepisuje, a prijevodi se međusobno razilaze. Zahtjev za spajanje koji ih mijenja zatvara se uz poveznicu na ovu stranicu.

## Što učiniti umjesto toga

| Što ste pronašli | Što učiniti |
|---|---|
| Pogreška u lekciji, bilježnici, zadatku ili pitanju kviza na engleskom | Ispravite izvornik na engleskom u zahtjevu za spajanje ovdje. Prijevodi će se ažurirati automatski. Pogledajte [CONTRIBUTING.md](../CONTRIBUTING.md). |
| Pogrešan ili neprirodan tekst, neispravno oblikovanje ili neprevedeni tekst na jednom jeziku | Otvorite problem u projektu [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose) i upotrijebite **obrazac za povratne informacije o prijevodu** . |
| Zahtjev za dodavanje novog jezika | Otvorite problem u projektu Azure/co-op-translator i upotrijebite **obrazac za zahtjev za podršku za jezik** . Podržani [jezici](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md) navedeni su ondje. |
| Kviz u aplikaciji za kviz izgleda pogrešno ili je zastario | Uredite izvornik na engleskom `etc/quiz-src/questions-en.txt` i navedite to u zahtjevu za spajanje kako bi održavatelj mogao ponovno generirati podatke kviza. |

## Preuzmite tečaj bez prijevoda

Prijevodi obuhvaćaju većinu datoteka u ovom repozitoriju. Da biste ga klonirali bez njih, upotrijebite sparse checkout u odjeljku „Podrška za više jezika” u [README](../README.md).

Hvala vam što pomažete svim učenicima na svim jezicima.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->