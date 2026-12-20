# Prispevanje k projektu AI for Beginners

Hvala, ker pomagate novim učencem. Izboljšate lahko lekcijo, popravite zvezek, uredite povezavo ali pojasnilo naredite jasnejše. Ta vodič pojasnjuje, kako predlagati spremembo in na kaj so pozorni pregledovalci. Agenti za kodiranje z umetno inteligenco morajo upoštevati tudi [AGENTS.md](./AGENTS.md).

## Preden začnete

**Licenčna pogodba za prispevke (CLA).** Za večino prispevkov je potrebna licenčna pogodba za prispevke (CLA), ki potrjuje, da imate pravico, da nam podelite pravice za uporabo svojega prispevka, in da nam jih podeljujete. Več podrobnosti najdete na <https://cla.opensource.microsoft.com>. Ko odprete zahtevo za združitev, bot preveri, ali morate podpisati pogodbo, in vam pove, kaj morate storiti. Pogodbo podpišete enkrat za vsa skladišča, za katera velja Microsoft CLA.

**Kodeks ravnanja.** Ta projekt upošteva [Microsoftov kodeks ravnanja za odprto kodo](./CODE_OF_CONDUCT.md). Vprašanja ali pomisleke pošljite na [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Vprašanja in pomoč.** Glejte [SUPPORT.md](./SUPPORT.md). Varnostno ranljivost prijavite zasebno, kot opisuje [SECURITY.md](./SECURITY.md) . Ne odpirajte javne prijave težave.

## Prevodi se ustvarjajo samodejno

> **Ne urejajte prevedenih datotek.** Vse prevode samodejno izdela [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) na podlagi angleškega izvirnika. Ročni popravki prevodov niso sprejeti, prevajalnik pa jih prepiše.

- Ne dodajajte, urejajte, preimenujte ali brišite ničesar v `translations/`, `translated_images/` ali kateri koli drugi mapi s tem imenom `translations`.
- Če želite odpraviti napako, ki se pojavlja v vseh jezikih, popravite angleško datoteko v tem skladišču. Prevodi se posodobijo samodejno.
- Če želite prijaviti težavo v enem jeziku, na primer napačno besedilo, pokvarjeno oblikovanje ali neprevedeno besedilo, oziroma predlagati nov jezik, odprite prijavo težave v [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Zahteva za združitev, ki spreminja prevedene datoteke, bo zaprta s sklicem na ta razdelek.

Več podrobnosti je v [itd./TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Kaj lahko prispevate

Dobrodošli prispevki:

- Popravite tipkarske in slovnične napake ter pokvarjene ali premaknjene povezave.
- Popravite kodo, ki se ne izvaja več zaradi spremembe knjižnice, umika modela ali premika nabora podatkov.
- Jasneje razložite pojem ali dodajte nadomestno besedilo, opisno besedilo povezave in napise.
- Lotite se teme s seznama »Looking for Contributions« v datoteki [itd./CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Preden začnete pripravljati novo lekcijo ali projekt, dodajati novo odvisnost ali orodje, spreminjati spletno mesto, gradnjo ali CI oziroma prepisovati več lekcij, odprite prijavo težave in počakajte na odgovor vzdrževalca.

## Smernice

### Omejite obseg spremembe in pojasnite razlog zanjo

V vsaki zahtevi za združitev naredite eno logično spremembo. Povejte, kaj ste spremenili in zakaj (»povezava je vrnila napako 404«, »zvezek se ni zagnal v trenutni različici Keras«). Pregledovalci najprej preberejo opis. Povežite prijavo težave, na katero se sprememba nanaša.

### Poskrbite, da se bo koda izvajala

Zaženite vsak zvezek ali skript, ki ga spremenite, od začetka do konca v svežem okolju, in v zahtevi za združitev navedite, kaj ste zagnali. Uporabite Python 3.11 ali 3.12 (glejte [troubleshoot.md](./troubleshoot.md)). Označite vsako preverjanje `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` ali `NOT RUN`, navedite ukaz in okolje ter hitrega preizkusa ne predstavljajte kot popolnega zagona. [AGENTS.md](./AGENTS.md) določa oznake, datoteka [itd./notebook-tests](./etc/notebook-tests/README.md) pa lahko zažene zvezek in shrani dokazila.

### Uporabljajte aktualne in podprte modele

Noben model, ki naj bi ga učenec uporabil v vzorcu, vaji ali laboratorijski nalogi, ne sme biti opuščen, umaknjen, zastarel ali v predogledu. V idealnem primeru je do konca objavljene razpoložljivosti modela še vsaj šest mesecev.

Če najdete opuščen model, ga zamenjajte. Nato znova zaženite vse vzorce kode in vaje, v katerih je bil uporabljen, ter posodobite besedilo, izhode, posnetke zaslona in vprašanja v kvizu, v katerih je omenjen. Zaženite [predhodno preverjanje modela](./etc/model-preflight/README.md) in njegov zapis prilepite v zahtevo za združitev. Zgodovinske omembe, na primer »GPT-3 se je pojavil leta 2020«, ohranijo izvirna imena. Celotna pravila so v datoteki [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Zaklenite in uskladite odvisnosti

Zaklenite različice paketov na točno določene različice v javnih registrih (PyPI in npm). Datoteki `requirements.txt` in `.devcontainer/requirements.txt` naj bosta enaki. Binder ima svojo datoteko `binder/requirements.txt`. V zahtevi za združitev pojasnite vsako novo odvisnost in nikoli ne vključite poverilnic ali zasebnih URL-jev virov paketov.

### Kvizi

Urejajte angleško izvorno datoteko kviza `etc/quiz-src/questions-en.txt`. Ne urejajte ustvarjene datoteke JSON v `etc/quiz-app/src/assets/translations/`. V zahtevi za združitev navedite, da ste spremenili izvorno datoteko kviza, da jo bo lahko vzdrževalec znova ustvaril. Preden spremenite aplikacijo kviza, zaženite `npm run lint` v `etc/quiz-app`.

### Povezave, slike in dostopnost

V skladišču uporabljajte relativne povezave in opisno besedilo povezav. Preverite, ali vse dodane ali ohranjene povezave še delujejo. Vsaki sliki dodajte nadomestno besedilo, ki opisuje, kaj prikazuje.

### Brez skrivnosti ali osebnih podatkov

Ne vključujte ključev, žetonov, končnih točk, osebnih podatkov ali zasebnih URL-jev virov paketov in preverite, da jih ni niti v izhodih zvezkov.

## Kontrolni seznam za zahtevo za združitev

V [predlogi za zahtevo za združitev](./.github/PULL_REQUEST_TEMPLATE.md) je enak seznam.

- [ ] Ena logična sprememba, opis pa pojasnjuje razlog zanjo.
- [ ] Samo angleške datoteke. Brez sprememb v `translations/`, `translated_images/` ali kateri koli drugi mapi s tem imenom `translations`.
- [ ] Zagnal sem vsak spremenjeni zvezek ali skript in navedel, kaj se je zagnalo in kaj ne.
- [ ] Vsi modeli v spremenjenih vzorcih so aktualni. Če sem katerega zamenjal, sem znova zagnal vse, kar ga uporablja, in priložil zapis predhodnega preverjanja.
- [ ] Povezave delujejo, slike pa imajo nadomestno besedilo.
- [ ] Različice odvisnosti so zaklenjene, datoteki z zahtevami pa se ujemata.
- [ ] Ni skrivnosti, končnih točk ali osebnih podatkov.
- [ ] V datoteko [changelog.md](./changelog.md) sem dodal vrstico, če bodo učenci opazili spremembo.

## Uredniški obseg in izdelki tretjih oseb

Ta tečaj uči zamisli, ne izdelkov. Lekcija poimenuje orodje, knjižnico, model ali storitev, kadar to učencem pomaga razumeti pojem ali opraviti vajo, in vsebuje povezavo do uradne dokumentacije. Zahteve za združitev, ki promovirajo izdelek, storitev, tečaj, glasilo ali osebni projekt, ki ga lekcija ne potrebuje, ne sodijo v obseg, razen če se je vzdrževalec z njimi predhodno strinjal v prijavi težave. Ne dodajajte partnerskih ali sledilnih povezav.

## Pregled in samodejna preverjanja

Vsako zahtevo za združitev pregleda vzdrževalec. Samodejna preverjanja vključujejo CodeQL, varnostni pregled zvezkov ter varnostne in brskalniške teste aplikacije kviza. Dependabot predlaga posodobitve odvisnosti. Za spremembe v `.github/`in spremembe v `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` ter `CODE_OF_CONDUCT.md`je vedno potreben pregled vzdrževalca.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->