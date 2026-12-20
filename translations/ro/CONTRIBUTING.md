# Contribuții la AI for Beginners

Vă mulțumim că îi ajutați pe cei care învață. Puteți îmbunătăți o lecție, corecta un notebook, repara un link sau clarifica o explicație. Acest ghid explică cum să propuneți o modificare și ce urmăresc cei care o revizuiesc. Agenții de programare AI trebuie, de asemenea, să respecte [AGENTS.md](./AGENTS.md).

## Înainte de a începe

**Acordul de licență pentru contribuitori (CLA).** Pentru majoritatea contribuțiilor este necesar un CLA, prin care confirmați că aveți dreptul să ne acordați drepturile de utilizare a contribuției și că ni le acordați. Pentru detalii, vizitați <https://cla.opensource.microsoft.com>. Când deschideți o cerere de integrare, un bot verifică dacă trebuie să semnați și vă spune ce aveți de făcut. Semnați o singură dată pentru toate depozitele care folosesc CLA-ul Microsoft.

**Codul de conduită.** Acest proiect respectă [Codul de conduită Microsoft pentru software cu sursă deschisă](./CODE_OF_CONDUCT.md). Trimiteți întrebările sau sesizările la [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Întrebări și ajutor.** Consultați [SUPPORT.md](./SUPPORT.md). Raportați în privat o vulnerabilitate de securitate, conform descrierii din [SECURITY.md](./SECURITY.md) . Nu deschideți un tichet public pentru aceasta.

## Traducerile sunt generate automat

> **Vă rugăm să nu editați fișierele traduse.** Toate traducerile sunt realizate automat de [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) din sursa în engleză. Modificările manuale ale traducerilor nu sunt acceptate, iar traducătorul le suprascrie.

- Nu adăugați, editați, redenumiți sau ștergeți nimic din `translations/`, `translated_images/` sau din orice alt dosar numit `translations`.
- Pentru a corecta o greșeală care apare în toate limbile, modificați fișierul în engleză din acest depozit. Traducerile se actualizează automat.
- Pentru a raporta o problemă într-o singură limbă, cum ar fi formularea greșită, formatarea defectuoasă sau textul netradus, ori pentru a solicita o limbă nouă, deschideți un tichet în [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- O cerere de integrare care modifică fișiere traduse este închisă și indică această secțiune.

Mai multe detalii se găsesc în [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Cu ce puteți contribui

Contribuții utile:

- Corectați greșelile de scriere și gramatică, precum și linkurile defecte sau mutate.
- Reparați codul care nu mai rulează deoarece s-a schimbat o bibliotecă, un model a fost retras sau un set de date a fost mutat.
- Explicați mai clar un concept sau adăugați text alternativ, text descriptiv pentru linkuri și legende.
- Alegeți o temă din lista „Căutăm contribuții” din [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Deschideți un tichet și așteptați răspunsul unui responsabil de mentenanță înainte de a începe o lecție sau un proiect nou, de a adăuga o dependență sau un instrument nou, de a modifica site-ul, procesul de compilare sau CI ori de a rescrie mai multe lecții.

## Recomandări

### Păstrați modificările restrânse și explicați motivul

Faceți o singură modificare logică per cerere de integrare. Spuneți ce s-a schimbat și de ce („linkul a returnat 404”, „notebookul nu a funcționat cu versiunea curentă de Keras”). Cei care revizuiesc citesc mai întâi descrierea. Includeți un link către tichetul asociat.

### Asigurați-vă că codul rulează

Rulați fiecare notebook sau script pe care îl modificați, de la început până la sfârșit, într-un mediu nou, și menționați în cererea de integrare ce ați rulat. Folosiți Python 3.11 sau 3.12 (consultați [troubleshoot.md](./troubleshoot.md)). Etichetați fiecare verificare `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` sau `NOT RUN`, indicați comanda și mediul și nu prezentați o rulare de test rapid drept o rulare completă. [AGENTS.md](./AGENTS.md) definește etichetele, iar [etc/notebook-tests](./etc/notebook-tests/README.md) poate rula un notebook și salva dovezile.

### Folosiți modele actuale și acceptate

Niciun model pe care cursanții trebuie să-l folosească într-un exemplu, exercițiu sau laborator nu trebuie să fie depreciat, retras, învechit sau în versiune preliminară. În mod ideal, disponibilitatea publicată a modelului ar trebui să mai dureze cel puțin șase luni.

Dacă găsiți un model depreciat, înlocuiți-l. Apoi rulați din nou și corectați fiecare exemplu de cod și exercițiu care îl folosea și actualizați textul, rezultatele, capturile de ecran și întrebările din chestionare în care este menționat. Rulați [verificarea preliminară a modelului](./etc/model-preflight/README.md) și adăugați în cererea de integrare înregistrarea rezultată. Mențiunile istorice, precum „GPT-3 a apărut în 2020”, își păstrează numele originale. Regulile complete se găsesc în [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Fixați și sincronizați dependențele

Fixați pachetele la versiuni exacte în registrele publice (PyPI și npm). Păstrați `requirements.txt` și `.devcontainer/requirements.txt` identice. Binder are propriul `binder/requirements.txt`. Explicați orice dependență nouă în cererea de integrare și nu trimiteți niciodată acreditări sau URL-uri private către surse de pachete.

### Chestionare

Editați sursa chestionarului în engleză, `etc/quiz-src/questions-en.txt`. Nu editați fișierul JSON generat din `etc/quiz-app/src/assets/translations/`. Menționați în cererea de integrare că s-a modificat sursa chestionarului, pentru ca un responsabil de mentenanță să poată regenera fișierul JSON. Înainte de a modifica aplicația pentru chestionare, rulați `npm run lint` în `etc/quiz-app`.

### Linkuri, imagini și accesibilitate

Folosiți linkuri relative în interiorul depozitului și texte descriptive pentru linkuri. Verificați că fiecare link adăugat sau păstrat funcționează. Adăugați fiecărei imagini un text alternativ care descrie ce reprezintă.

### Fără secrete sau date cu caracter personal

Nu trimiteți chei, tokenuri, puncte finale, date cu caracter personal sau URL-uri private către surse de pachete și verificați că nici rezultatele notebookurilor nu le conțin.

## Listă de verificare pentru cererea de integrare

Șablonul pentru [cererea de integrare](./.github/PULL_REQUEST_TEMPLATE.md) conține aceeași listă.

- [ ] O singură modificare logică, iar descrierea explică de ce.
- [ ] Numai fișiere în engleză. Nicio modificare în `translations/`, `translated_images/` sau în orice alt dosar numit `translations`.
- [ ] Am rulat fiecare notebook sau script modificat și am precizat ce a fost rulat și ce nu.
- [ ] Toate modelele din exemplele modificate sunt actuale. Dacă am înlocuit un model, am rulat din nou tot ce îl folosea și am atașat înregistrarea verificării preliminare.
- [ ] Linkurile funcționează, iar imaginile au text alternativ.
- [ ] Dependențele sunt fixate la versiuni, iar cele două fișiere de cerințe corespund.
- [ ] Fără secrete, puncte finale sau date cu caracter personal.
- [ ] Am adăugat o linie în [changelog.md](./changelog.md) dacă modificarea va fi observată de cursanți.

## Domeniul editorial și produsele terților

Acest curs predă idei, nu produse. O lecție menționează un instrument, o bibliotecă, un model sau un serviciu atunci când îi ajută pe cursanți să înțeleagă un concept sau să finalizeze un exercițiu și trimite la documentația oficială. Cererile de integrare care promovează un produs, serviciu, curs, buletin informativ sau proiect personal de care lecția nu are nevoie nu se încadrează în domeniul cursului, cu excepția cazului în care un responsabil de mentenanță a fost de acord în prealabil într-un tichet. Nu adăugați linkuri afiliate sau de urmărire.

## Revizuirea și verificările automate

Un responsabil de mentenanță revizuiește fiecare cerere de integrare. Verificările automate includ CodeQL, o scanare de securitate a notebookurilor și teste de securitate și de browser pentru aplicația de chestionare. Dependabot propune actualizări ale dependențelor. Modificările din `.github/`, precum și cele aduse la `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` și `CODE_OF_CONDUCT.md`, necesită întotdeauna revizuirea unui responsabil de mentenanță.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->