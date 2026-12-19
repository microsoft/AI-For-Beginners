# Prisidėjimas prie „AI for Beginners“

Ačiū, kad padedate naujiems besimokantiesiems. Galite patobulinti pamoką, pataisyti bloknotą, sutaisyti nuorodą arba paaiškinti aiškiau. Šiame vadove paaiškinama, kaip pasiūlyti pakeitimą ir į ką atsižvelgia peržiūrintieji. AI kodavimo agentai taip pat turėtų laikytis [AGENTS.md](./AGENTS.md).

## Prieš pradedant

**Bendraautorio licencijos sutartis (CLA).** Daugumai pakeitimų reikia CLA, kurioje nurodoma, kad turite teisę suteikti mums teises naudoti savo indėlį ir jas suteikiate. Išsamesnės informacijos rasite <https://cla.opensource.microsoft.com>. Kai sukursite pull request, robotas patikrins, ar turite pasirašyti sutartį, ir nurodys, ką daryti. Sutartį pasirašote vieną kartą visoms saugykloms, kuriose taikoma „Microsoft CLA“.

**Elgesio kodeksas.** Šiame projekte laikomasi [„Microsoft“ atvirojo kodo elgesio kodekso](./CODE_OF_CONDUCT.md). Klausimus ar susirūpinimą keliančius dalykus siųskite adresu [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Klausimai ir pagalba.** Žr. [SUPPORT.md](./SUPPORT.md). Apie saugumo pažeidžiamumą praneškite privačiai, kaip aprašyta faile [SECURITY.md](./SECURITY.md) . Viešos problemos dėl to nekurkite.

## Vertimai generuojami automatiškai

> **Neredaguokite išverstų failų.** Visus vertimus automatiškai parengia [„Microsoft Co-op Translator“](https://github.com/Azure/co-op-translator) iš angliško šaltinio. Rankiniai vertimų pakeitimai nepriimami, o vertėjas juos perrašo.

- Nepridėkite, neredaguokite, nepervadinkite ir netrinkite nieko aplanke `translations/`, `translated_images/` arba kitame aplanke tokiu pavadinimu `translations`.
- Jei norite ištaisyti klaidą, pasitaikančią visomis kalbomis, pataisykite anglišką failą šioje saugykloje. Vertimai bus atnaujinti automatiškai.
- Jei norite pranešti apie vienos kalbos problemą, pavyzdžiui, netinkamą formuluotę, sugadintą formatavimą ar neišverstą tekstą, arba paprašyti naujos kalbos, sukurkite problemą saugykloje [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Pull request, kuriuo keičiami išversti failai, bus uždarytas ir pateikta nuoroda į šią skiltį.

Daugiau informacijos rasite faile [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Kuo prisidėti

Naudingi indėliai:

- Taisykite rašybos ir gramatikos klaidas bei neveikiančias ar perkeltas nuorodas.
- Taisykite kodą, kuris nebeveikia dėl pasikeitusios bibliotekos, nebenaudojamo modelio ar perkeltų duomenų rinkinių.
- Aiškiau paaiškinkite sąvoką arba pridėkite alternatyvųjį tekstą, aprašomąjį nuorodos tekstą ir antraštes.
- Imkitės temos iš sąrašo „Ieškome prisidėti norinčiųjų“, esančio faile [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Prieš pradėdami kurti naują pamoką ar projektą, pridėti naują priklausomybę ar įrankį, keisti svetainę, komponavimą ar CI arba perrašyti kelias pamokas, sukurkite problemą ir palaukite, kol atsakys prižiūrėtojas.

## Gairės

### Pakeitimai turi būti nedideli, o priežastis – aiški

Kiekviename pull request atlikite vieną logišką pakeitimą. Nurodykite, kas pakeista ir kodėl („nuoroda grąžino 404 klaidą“, „bloknotas neveikė su dabartine Keras versija“). Peržiūrintieji pirmiausia perskaito aprašą. Pateikite susijusios problemos nuorodą.

### Užtikrinkite, kad kodas veiktų

Paleiskite kiekvieną pakeistą bloknotą ar scenarijų nuo pradžios iki galo naujoje aplinkoje ir pull request apraše nurodykite, ką paleidote. Naudokite Python 3.11 arba 3.12 (žr. [troubleshoot.md](./troubleshoot.md)). Pažymėkite kiekvieną patikrą `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` arba `NOT RUN`, nurodykite komandą ir aplinką, o greito patikrinimo nepateikite kaip viso paleidimo. [AGENTS.md](./AGENTS.md) apibrėžia žymas, o [etc/notebook-tests](./etc/notebook-tests/README.md) gali paleisti bloknotą ir išsaugoti įrodymus.

### Naudokite aktualius, palaikomus modelius

Joks modelis, kurį prašoma naudoti pavyzdyje, pratime ar praktiniame darbe, negali būti pasenęs, nebenaudojamas, senstelėjęs ar bandomasis. Geriausia, jei iki jo prieinamumo pabaigos lieka bent šeši mėnesiai.

Jei aptikote nebenaudojamą modelį, pakeiskite jį. Tada iš naujo paleiskite ir pataisykite visus kodo pavyzdžius bei pratimus, kuriuose jis naudotas, ir atnaujinkite su juo susijusį tekstą, išvestis, ekrano kopijas bei viktorinos klausimus. Paleiskite [model preflight](./etc/model-preflight/README.md) ir įkelkite jo įrašą į pull request. Istoriniuose paminėjimuose, pavyzdžiui, „GPT-3 pasirodė 2020 m.“, palikite originalius pavadinimus. Visos taisyklės pateiktos faile [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Užfiksuokite priklausomybių versijas ir jas sinchronizuokite

Užfiksuokite tikslias paketų versijas viešuosiuose registruose (PyPI ir npm). Pasirūpinkite, kad `requirements.txt` ir `.devcontainer/requirements.txt` sutaptų. „Binder“ turi atskirą `binder/requirements.txt`. Pull request paaiškinkite kiekvieną naują priklausomybę ir niekada neįkelkite prisijungimo duomenų ar privačių paketų šaltinių URL.

### Viktorinos

Redaguokite anglišką viktorinos šaltinio failą, `etc/quiz-src/questions-en.txt`. Neredaguokite sugeneruoto JSON failo, esančio `etc/quiz-app/src/assets/translations/`. Pull request nurodykite, kad pakeitėte viktorinos šaltinio failą, kad prižiūrėtojas galėtų iš naujo sugeneruoti JSON. Prieš keisdami viktorinos programą, paleiskite `npm run lint` kataloge `etc/quiz-app`.

### Nuorodos, vaizdai ir prieinamumas

Saugykloje naudokite santykines nuorodas ir aprašomuosius nuorodų tekstus. Patikrinkite, ar visos pridėtos arba paliktos nuorodos vis dar veikia. Prie kiekvieno vaizdo pridėkite alternatyvųjį tekstą, nusakantį, kas jame pavaizduota.

### Jokių paslapčių ar asmens duomenų

Neįkelkite raktų, žetonų, galinių taškų, asmens duomenų ar privačių paketų šaltinių URL; taip pat patikrinkite, ar jų nėra bloknotų išvestyse.

## Pull request kontrolinis sąrašas

Toks pats sąrašas pateiktas faile [pull request template](./.github/PULL_REQUEST_TEMPLATE.md) .

- [ ] Atliktas vienas logiškas pakeitimas ir apraše nurodyta kodėl.
- [ ] Keičiami tik angliški failai. Nieko nekeičiama aplanke `translations/`, `translated_images/` arba kitame aplanke tokiu pavadinimu `translations`.
- [ ] Paleidau kiekvieną pakeistą bloknotą ar scenarijų ir nurodžiau, kas buvo paleista, o kas ne.
- [ ] Kiekviename pakeistame pavyzdyje naudojamas aktualus modelis. Jei modelį pakeičiau, iš naujo paleidau viską, kur jis buvo naudotas, ir pridėjau išankstinės patikros įrašą.
- [ ] Nuorodos veikia, o vaizdai turi alternatyvųjį tekstą.
- [ ] Priklausomybių versijos užfiksuotos, o abu reikalavimų failai sutampa.
- [ ] Nėra paslapčių, galinių taškų ar asmens duomenų.
- [ ] Pridėjau įrašą į failą [changelog.md](./changelog.md) jei besimokantieji pastebės pakeitimą.

## Redakcinė aprėptis ir trečiųjų šalių produktai

Šiame kurse mokoma idėjų, o ne produktų. Pamokoje įrankis, biblioteka, modelis ar paslauga įvardijami tada, kai tai padeda besimokantiesiems suprasti sąvoką arba atlikti pratimą, ir pateikiama nuoroda į oficialią dokumentaciją. Pull request, kuriais reklamuojamas pamokai nereikalingas produktas, paslauga, kursas, naujienlaiškis ar asmeninis projektas, nepatenka į šio kurso aprėptį, nebent prižiūrėtojas su tuo iš anksto sutiko problemos aptarime. Nedėkite partnerių ar sekimo nuorodų.

## Peržiūra ir automatinės patikros

Kiekvieną pull request peržiūri prižiūrėtojas. Automatinės patikros apima CodeQL, bloknotų saugumo skenavimą ir viktorinos programos saugumo bei naršyklės testus. „Dependabot“ siūlo priklausomybių atnaujinimus. Pakeitimus aplanke `.github/`, taip pat pakeitimus faile `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` ir `CODE_OF_CONDUCT.md`, visada turi peržiūrėti prižiūrėtojas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->