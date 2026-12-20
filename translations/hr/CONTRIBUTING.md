# Doprinos projektu AI for Beginners

Hvala što pomažete novim polaznicima. Možete poboljšati lekciju, popraviti bilježnicu, ispraviti poveznicu ili jasnije objasniti nešto. Ovaj vodič objašnjava kako predložiti izmjenu i na što recenzenti obraćaju pozornost. AI agenti za kodiranje trebali bi se pridržavati i [AGENTS.md](./AGENTS.md).

## Prije nego što počnete

**Ugovor o licenci za doprinositelje (CLA).** Za većinu doprinosa potreban je CLA, kojim potvrđujete da imate pravo dati nam prava na korištenje svojeg doprinosa i da nam ih doista dajete. Pojedinosti potražite na stranici <https://cla.opensource.microsoft.com>. Kad otvorite zahtjev za povlačenjem, bot provjerava trebate li potpisati ugovor i govori vam što trebate učiniti. Potpisujete ga samo jednom za sva spremišta koja koriste Microsoftov CLA.

**Kodeks ponašanja.** Ovaj projekt pridržava se [Microsoftova kodeksa ponašanja za otvoreni kod](./CODE_OF_CONDUCT.md). Pitanja ili nedoumice pošaljite na adresu [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Pitanja i pomoć.** Pogledajte [SUPPORT.md](./SUPPORT.md). Sigurnosnu ranjivost prijavite privatno, kako je opisano u dokumentu [SECURITY.md](./SECURITY.md) . Nemojte otvarati javnu prijavu problema.

## Prijevodi se generiraju automatski

> **Nemojte uređivati prevedene datoteke.** Svi se prijevodi automatski izrađuju pomoću alata [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) iz izvornog teksta na engleskom. Ručne izmjene prijevoda nisu prihvaćene, a alat ih prepisuje.

- Nemojte dodavati, uređivati, preimenovati ni brisati ništa u mapi `translations/`, `translated_images/` ni u bilo kojoj drugoj mapi nazvanoj `translations`.
- Da biste ispravili pogrešku koja se pojavljuje na svim jezicima, uredite englesku datoteku u ovom spremištu. Prijevodi će se automatski ažurirati.
- Da biste prijavili problem na jednom jeziku, primjerice pogrešan izraz, neispravno oblikovanje ili neprevedeni tekst, ili zatražili novi jezik, otvorite prijavu problema u [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Zahtjev za povlačenjem koji mijenja prevedene datoteke zatvara se uz upućivanje na ovaj odjeljak.

Više pojedinosti nalazi se u dokumentu [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Čemu možete doprinijeti

Dobri doprinosi:

- Ispravite tipfelere, gramatičke pogreške te neispravne ili premještene poveznice.
- Popravite kod koji se više ne izvršava jer se promijenila biblioteka, model je povučen iz upotrebe ili je skup podataka premješten.
- Jasnije objasnite koncept ili dodajte alternativni tekst, opisni tekst poveznice i opise slika.
- Prihvatite se teme s popisa „Tražimo doprinose” u dokumentu [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Prije nego što počnete raditi na novoj lekciji ili projektu, novoj ovisnosti ili alatu, izmjeni web-mjesta, sustava za izgradnju ili CI-ja, odnosno preinaci koja obuhvaća nekoliko lekcija, otvorite prijavu problema i pričekajte odgovor održavatelja.

## Smjernice

### Neka izmjena bude mala i objasnite zašto

U svakom zahtjevu za povlačenjem napravite jednu logičku izmjenu. Navedite što se promijenilo i zašto („poveznica je vratila pogrešku 404”, „bilježnica nije radila s trenutačnom verzijom Kerasa”). Recenzenti najprije čitaju opis. Povežite prijavu problema na koju se izmjena odnosi.

### Provjerite radi li kod

Pokrenite svaku bilježnicu ili skriptu koju mijenjate, od početka do kraja, u čistom okruženju i navedite u zahtjevu za povlačenjem što ste pokrenuli. Koristite Python 3.11 ili 3.12 (pogledajte [troubleshoot.md](./troubleshoot.md)). Označite svaku provjeru `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` ili `NOT RUN`, navedite naredbu i okruženje te nemojte prikazivati probno pokretanje kao potpuno pokretanje. [AGENTS.md](./AGENTS.md) definira oznake, a [etc/notebook-tests](./etc/notebook-tests/README.md) može pokrenuti bilježnicu i spremiti dokaze.

### Koristite aktualne, podržane modele

Nijedan model koji se od polaznika traži u primjeru, vježbi ili laboratorijskoj vježbi ne smije biti zastario, povučen iz upotrebe, naslijeđen ni u pretpregledu. U idealnom slučaju trebao bi imati još najmanje šest mjeseci objavljene dostupnosti.

Ako pronađete zastarjeli model, zamijenite ga. Zatim ponovno pokrenite i popravite svaki primjer koda i vježbu u kojima je korišten te ažurirajte tekst, rezultate, snimke zaslona i pitanja u kvizu u kojima se spominje. Pokrenite [model preflight](./etc/model-preflight/README.md) i zalijepite zapis u zahtjev za povlačenjem. Povijesna spominjanja, poput „GPT-3 pojavio se 2020.”, zadržavaju izvorne nazive. Cjelovita pravila nalaze se u dokumentu [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Zaključajte i uskladite ovisnosti

Zaključajte pakete na točne verzije u javnim registrima (PyPI i npm). Neka `requirements.txt` i `.devcontainer/requirements.txt` budu jednaki. Binder ima vlastiti `binder/requirements.txt`. Objasnite svaku novu ovisnost u zahtjevu za povlačenjem i nikad nemojte predavati vjerodajnice ni URL-ove privatnih izvora paketa.

### Kvizovi

Uredite izvorni kviz na engleskom jeziku, `etc/quiz-src/questions-en.txt`. Nemojte uređivati generirani JSON u `etc/quiz-app/src/assets/translations/`. U zahtjevu za povlačenjem navedite da je izvor kviza izmijenjen kako bi održavatelj mogao ponovno generirati JSON. Prije izmjene aplikacije za kviz pokrenite `npm run lint` u `etc/quiz-app`.

### Poveznice, slike i pristupačnost

U spremištu koristite relativne poveznice i opisni tekst poveznica. Provjerite funkcioniraju li sve dodane ili zadržane poveznice. Svakoj slici dodajte alternativni tekst koji opisuje što prikazuje.

### Bez tajni i osobnih podataka

Nemojte predavati ključeve, tokene, krajnje točke, osobne podatke ni URL-ove privatnih izvora paketa i provjerite da ih nema ni u izlazima bilježnica.

## Kontrolni popis za zahtjev za povlačenjem

Isti popis nalazi se u [predlošku zahtjeva za povlačenjem](./.github/PULL_REQUEST_TEMPLATE.md) .

- [ ] Jedna logička izmjena, a opis objašnjava zašto.
- [ ] Samo datoteke na engleskom jeziku. Bez izmjena u mapi `translations/`, `translated_images/` ni u bilo kojoj drugoj mapi nazvanoj `translations`.
- [ ] Pokrenuo/la sam svaku bilježnicu ili skriptu koju sam mijenjao/la te naveo/la što se pokrenulo, a što nije.
- [ ] Svi modeli u izmijenjenim primjerima aktualni su. Ako sam neki model zamijenio/la, ponovno sam pokrenuo/la sve što ga je koristilo i priložio/la zapis preflight provjere.
- [ ] Poveznice funkcioniraju, a slike imaju alternativni tekst.
- [ ] Ovisnosti su zaključane, a dvije datoteke sa zahtjevima podudaraju se.
- [ ] Nema tajni, krajnjih točaka ni osobnih podataka.
- [ ] Dodao/la sam redak u [changelog.md](./changelog.md) ako će polaznici primijetiti izmjenu.

## Urednički opseg i proizvodi trećih strana

Ovaj tečaj podučava ideje, a ne proizvode. U lekciji se navodi alat, biblioteka, model ili usluga kad to polaznicima pomaže razumjeti koncept ili dovršiti vježbu, a pritom se upućuje na službenu dokumentaciju. Zahtjevi za povlačenjem kojima se promiče proizvod, usluga, tečaj, bilten ili osobni projekt koji nije potreban za lekciju nisu u opsegu, osim ako ih je održavatelj prethodno odobrio u prijavi problema. Nemojte dodavati partnerske ni praćene poveznice.

## Pregled i automatizirane provjere

Održavatelj pregledava svaki zahtjev za povlačenjem. Automatizirane provjere obuhvaćaju CodeQL, sigurnosno skeniranje bilježnica te sigurnosne provjere i testove preglednika za aplikaciju kviza. Dependabot predlaže ažuriranja ovisnosti. Izmjene u mapi `.github/`, kao i izmjene u `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` i `CODE_OF_CONDUCT.md`, uvijek zahtijevaju pregled održavatelja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->