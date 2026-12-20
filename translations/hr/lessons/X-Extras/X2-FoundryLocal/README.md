# Pokrenite mali jezični model na vlastitom računalu uz Foundry Local

Dobro došli! Ovaj neobavezni dodatak pokazuje vam kako pokrenuti **jezični model** (program koji čita tekst i piše tekst) u cijelosti **na vlastitom računalu**. Za obavezni dio nije potreban račun, ključ ni plaćanje, a model se neće preuzeti dok ne pristanete.

Modelu ćete zadati dva jednostavna zadatka. Najprije će razvrstati 20 izmišljenih pitanja za podršku na tečaju u pet oznaka, a vi ćete **ocijeniti** njegove odgovore jednostavnim Python pravilima. Zatim će odgovoriti na pitanje tako što će zatražiti od male funkcije za pretraživanje, koja samo čita podatke, da (a **alat**) kaže koja lekcija obrađuje određenu temu. Vrlo mali model često griješi i upravo je to poanta ove lekcije: izmjerit ćete pogreške, neke ćete ručno pregledati i odlučiti koliko modelu možete vjerovati.

Ostale lekcije ne ovise o ovoj, pa je sada možete preskočiti i vratiti joj se kad god poželite.

## Što ćete naučiti

* Što je Foundry Local i kako pokrenuti model pomoću njegova Python SDK-a
* Kako provjeriti podatke o modelu (veličina, licenca, uređaj) *prije nego što* pristanete na njegovo preuzimanje
* Kako poslati jednu poruku u razgovoru te pročitati odgovor, broj tokena i trajanje
* Kako ocijeniti model na 20 označenih pitanja i zašto rezultat treba imati *nazivnik* („6 od 20”, a ne samo postotak)
* Kako ručno pregledati jedan pogrešan odgovor i odlučiti je li riječ o pogrešci modela, dvojbenoj oznaci ili problemu s ocjenjivačem
* Kako model može sigurno pozvati alat: provjerite argumente, pokrenite funkciju koja samo čita podatke i pošaljite rezultat natrag

## Što je Foundry Local?

**Foundry Local** Microsoftovo je okruženje za pokretanje modela umjetne inteligencije na vlastitom uređaju. Nudi Python **SDK** (komplet za razvoj softvera: paket koji vašem kodu omogućuje da ga koristi), katalog modela pripremljenih za uobičajena računala i automatsko korištenje vašeg hardvera, uz CPU kao pričuvnu mogućnost. Svaki model može biti dostupan u nekoliko *varijanti*. Varijanta je jedna izvedba modela za određenu vrstu hardvera: procesor (CPU), grafička kartica (GPU) ili neuralna procesorska jedinica (NPU). U ovoj se lekciji uvijek odabire varijanta za CPU kako bi svi polaznici dobili jednaku vrstu izvođenja.

Uz SDK model se pokreće **unutar vašeg Python programa**, pa ne morate pokretati zaseban poslužitelj. Foundry Local ima i alat naredbenog retka (koji je još u pretpregledu) te neobavezni lokalni web-poslužitelj. Ova lekcija ne koristi ni jedno ni drugo.

Je li privatan? Microsoftova dokumentacija navodi da se upiti i odgovori obrađuju na uređaju te da Foundry Local i dalje može koristiti mrežu za preuzimanje modela i komponenti te za neobaveznu dijagnostiku. Pretplata na Azure nije potrebna. Lokalno izvođenje zadržava vaš tekst na računalu, ali ne jamči da je model točan ili bezopasan, stoga prije upotrebe modela za bilo što stvarno pročitajte odjeljak Odgovorna uporaba.

Nekoliko pojmova koji se koriste u ovoj lekciji:

| Pojam | Značenje u ovom kontekstu |
|---|---|
| model | velika datoteka s brojevima koja pretvara vaš tekst u odgovor |
| alias | kratki naziv modela u katalogu, primjerice `qwen2.5-0.5b` (to `0.5b` znači oko pola milijarde prilagodljivih brojeva, što je sićušno u usporedbi s modelima na kojima se temelje internetske usluge za razgovor) |
| token | mali dio teksta, otprilike kratka riječ ili dio riječi |
| zlatna oznaka | odgovor za koji smo odlučili da je točan *prije nego što* je ijedan model vidio pitanje |
| nazivnik | ukupan broj s kojim se uspoređuje rezultat: u izrazu „6 od 20” nazivnik je 20 |
| alat | obična funkcija koju model može *zatražiti* od vašeg koda da je pokrene |

## Prije početka

| Što vam je potrebno | Pojedinosti |
|---|---|
| Python | od 3.11 do 3.14, raspon koji navodi zaključana verzija SDK-a. Lekciju smo pokrenuli sa stvarnim modelom na Pythonu 3.13.14, a jedinične testove na svakoj verziji u tom rasponu (pogledajte [Što smo testirali, a što nismo](#what-we-tested-and-what-we-did-not)) |
| Prostor na disku | oko 300 MB za Python pakete, uz dodatnih 822 MB za testirani model nakon što pristanete na njegovo preuzimanje |
| Memorija | u našim izvođenjima skripta je u najvećem opterećenju koristila oko 1,6 GB |
| Vrijeme | računajte na nekoliko minuta. U našim je izvođenjima pokretanje SDK-a trajalo od 20 do 36 sekundi, a cijela lekcija 97 sekundi (najbrže izvođenje naše skripte) do 213 sekundi (izvođenje bilježnice) na opterećenom računalu |
| Račun, ključ ili plaćanje | ništa od navedenog |
| Testirano na | prijenosnom računalu sa sustavom Windows 11 x64, s modelom koji se izvodio na CPU-u (pogledajte Razlike među platformama) |

Ako još niste postavili Python za tečaj, počnite s uputama [Kako pokrenuti kod](../../0-course-setup/how-to-run.md).

## Instalacija

Otvorite terminal u ovoj mapi (`lessons/X-Extras/X2-FoundryLocal`) i izradite **virtualno okruženje**. To je zasebna mapa za pakete pa ova lekcija neće mijenjati vaša druga Python okruženja.

U sustavu Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

U sustavu macOS ili Linux (testirali smo samo naredbe za Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` mora ispisati verziju od 3.11 do 3.14. Ako umjesto toga koristite conda okruženje tečaja, pokrenite `python --version` ondje jer se ovaj SDK ne instalira na starije ni novije verzije. `pip install -r requirements.txt` zatim instalira SDK i sve što mu je potrebno; to je jedini korak instalacije. Ne morate instalirati alat Foundry Local za naredbeni redak.

Skripti ne treba ništa drugo. Da biste pokrenuli **bilježnicu** iz novog virtualnog okruženja, tom je okruženju potrebna i jezgra bilježnice: pokrenite `pip install ipykernel` ondje (bilježnicu smo pokrenuli pomoću `ipykernel` 7.4.0), a možete koristiti i conda okruženje tečaja, koje to već uključuje.

### Zašto baš ova verzija SDK-a?

`requirements.txt` sadrži jedan redak: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** namjerno zaključava jednu verziju. Odabrali smo najnoviju verziju koja je prošla naše provjere, a ne najnoviju postojeću verziju: 11. 12. 2026. najnovija verzija u indeksu paketa koji smo koristili bila je 2.5.0. U malom testu alata koji nije dio ove mape (jedan alat za vremensku prognozu, a zatim drugi zahtjev koji šalje rezultat alata natrag), verzija 2.4.1 upotrijebila je rezultat u odgovoru, dok je verzija 2.5.0 pozvala isti alat, a zatim odgovorila: „Žao mi je, ali ne mogu pomoći s tim zahtjevom.” Taj smo test pokrenuli na verzijama 2.4.1 i 2.5.0, 11. 12. 2026. Ranije provjere verzija 2.2.1, 2.3.0, 2.3.1 i 2.4.0 također su dale točan odgovor, no nismo ih ponavljali. Obični razgovor funkcionirao je na verziji 2.5.0. U testu je korišten jedan vrlo mali model pa ne možemo reći utječe li to na veće modele, a vlastitu skriptu ove lekcije nismo pokrenuli na verziji 2.5.0. Zaključavamo verziju 2.4.1. Ako poslije želite noviji SDK, ponovno pokrenite jedinične testove i korak s alatom prije nego što mu povjerujete.
* **`; python_version < "3.15"`** je *oznaka*. Ona govori alatu pip da ovaj redak koristi samo u Pythonu starijem od 3.15 jer metapodaci samog SDK-a navode podršku za Python od 3.11 do 3.14. U Pythonu 3.15 pip ispisuje `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` i ne instalira ništa, pa se skripta zaustavlja uz jasnu poruku (pogledajte odjeljak Rješavanje problema).
* Paket se zove **`foundry-local-sdk`**. Paket pod nazivom `foundry-local` (bez `-sdk`) nije ovaj SDK, stoga ga nemojte instalirati.

### Provjera instalacije (Model se ne preuzima)

```powershell
python foundry_local_labeller.py --list
```

Ovo pokreće Foundry Local, ispisuje modele koje ova lekcija može koristiti i ne preuzima nijedan model. U našim je izvođenjima prvo pokretanje trajalo od 20 do 36 sekundi. Popis je namjerno ograničen: licenca modela mora biti označena kao `apache-2.0` ili `mit`, mora imati varijantu za CPU i mora biti tekstualni model za razgovor ili programiranje.

*Primjer izvođenja 11. 12. 2026., prijenosno računalo sa sustavom Windows 11 x64, Python 3.13.14, SDK 2.4.1 (izvadak: tri retka stvarnog izlaza `--list` naredbe, uz izostavljene ostale retke):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

U svakom se retku prikazuju alias, veličina preuzimanja, je li SDK pronašao model u mapi koju je pretražio (`downloaded`)te navodi li katalog da model podržava pozivanje alata. Taj je posljednji podatak tvrdnja izdavača, a ne dokaz, pa lekcija to provjerava stvarnim kružnim slanjem u odjeljku „Dopustite modelu da pozove alat”. Testirali smo samo `qwen2.5-0.5b`. Ostali su retci uključeni kako biste vidjeli što nudi vaš katalog.

Ovdje `downloaded=no` je to ispisano iako se model već nalazio na tom računalu jer skripti nismo rekli gdje se nalaze modeli. Odjeljci „Provjerite prije preuzimanja” i „Rješavanje problema” objašnjavaju zašto.

## Provjerite prije preuzimanja

Model je velika datoteka, pa je lekcija nikada ne bi smjela preuzeti bez vašeg znanja. Ova lekcija to nikada ne čini. Kad god model nedostaje, skripta najprije ispisuje podatke i zaustavlja se, a preuzima ga samo ako dodate `--consent-download` (u bilježnici, ako promijenite `I_CONSENT_TO_DOWNLOAD` u `True`).

| Situacija | Što se događa |
|---|---|
| Model je već na vašem računalu | Nema ništa za preuzimanje i lekcija se nastavlja |
| Model nedostaje, a niste pristali na preuzimanje | Skripta ispisuje podatke, navodi da ništa nije preuzeto i zaustavlja se uz izlazni kod 2 |
| Model nedostaje, a dodali ste `--consent-download` | Skripta ga preuzima, ispisujući jedan redak za svakih 10 posto, pa nastavlja |

Podaci obuhvaćaju alias, točnu varijantu, uređaj, veličinu preuzimanja, licencu i mapu u koju bi se datoteke spremile. Evo što smo vidjeli na računalu na kojem je zadana mapa modela SDK-a bila prazna:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Primjer izvođenja 11. 12. 2026., prijenosno računalo sa sustavom Windows 11 x64, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (stvarni izlaz, izlazni kod 2, ništa nije preuzeto):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Pročitajte ove podatke prije nego što pristanete. Provjerite imate li dovoljno prostora na disku i vezu koju ste spremni koristiti te pročitajte licencu modela. Navedena licenca tvrdnja je izdavača, stoga prije nego što išta izradite na temelju modela pročitajte stvarnu licencu. Za pristanak:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Nismo pokrenuli samo preuzimanje jer se model već nalazio na računalu koje smo koristili, pa nemamo stvarni izlaz preuzimanja za prikaz. Logika odlučivanja obuhvaćena je jediničnim testovima koji koriste lažni model.

Ako ste već preuzeli modele pomoću alata Foundry Local za naredbeni redak, SDK možda traži modele u drugoj mapi od one koju je koristio taj alat. Na našem računalu bilo je tako: SDK je naveo `cached: False` dok nismo dodali `--cache-dir <folder with your downloaded models>`. Alat za naredbeni redak u odjeljku `foundry cache location` prikazuje svoju mapu.

## ✍️ Primjer: [Označavanje pitanja i pozivanje alata uz Foundry Local](X2-FoundryLocal.ipynb)

Otvorite [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) bilježnicu i pokrećite je ćeliju po ćeliju. Odaberite jezgru (Python okruženje) u kojem ste pokrenuli `pip install -r requirements.txt`. Bilježnica usput objašnjava svaki korak, a sadrži i spremljeni izlaz jednog stvarnog izvođenja kako biste mogli usporediti svoje rezultate. Nijedan se model neće preuzeti osim ako ne promijenite `I_CONSENT_TO_DOWNLOAD`.

Više volite terminal? Pokrenite istu lekciju kao skriptu iz ove mape:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Mogućnost | Što radi |
|---|---|
| `--alias` | Alias modela koji želite koristiti. Obavezan je i nema zadanu vrijednost. `qwen2.5-0.5b` alias koji smo *testirali*, nije preporuka |
| `--list` | Navodi modele koje ova lekcija može koristiti, a zatim se zaustavlja |
| `--cache-dir` | Mapa u kojoj se nalaze preuzeti modeli. Izostavite je da biste koristili zadanu mapu SDK-a |
| `--consent-download` | Daje pristanak na preuzimanje modela ako nedostaje |
| `--system-prompt-file` | Umjesto ugrađenog upita sustava koristi vaš upit iz tekstne datoteke |
| `--limit N` | Koristi samo prvih N pitanja. N se zatim koristi kao nazivnik pri izračunu rezultata |
| `--skip-tool` | Preskače kružno slanje alatu |
| `--results-json` | Zapisuje sirove odgovore, vremena i rezultat u JSON datoteku |
| `--questions` | Upotrebljava drugu datoteku s označenim pitanjima |

Skripta završava s kodom 0 ako je dovršila posao, 1 ako je nešto pošlo po zlu, a 2 ako je preskočila radnju (primjerice, pseudonim koji nije u katalogu ili model koji nije preuzet, a pristanak nije dan).

`qwen2.5-0.5b` vrlo je malen model iz starije obitelji. Noviji mali model mogao bi se pokazati boljim, ali nismo isprobali nijedan drugi model, a za svaki novi model trebalo bi zasebno odlučiti o preuzimanju i provesti zasebne provjere.

Ispisi u nastavku potječu iz naših pokretanja skripte i bilježnice. Svi su stvarni i nijedan nije uređen, osim ondje gdje je blok označen kao „izvadak”.

> **Primjer pokretanja 2026-12-11, prijenosno računalo sa sustavom Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB memorije; model se izvodio na CPU-u; računalo je dijelilo resurse s drugim programima i u tom je trenutku bilo opterećeno), Python 3.13.14, `foundry-local-sdk` 2.4.1, pseudonim `qwen2.5-0.5b`.** Model je već bio na ovom računalu, a mi smo pokazali `--cache-dir` na njega. Vaša će se vremena razlikovati.

## Jedan chat completion

Jedan **chat completion** jedno je pitanje i jedan odgovor. Skripta učitava model u memoriju (9,2 sekunde u pokretanju bilježnice) i traži od njega da u jednoj rečenici objasni perceptron, uz ograničenje odgovora na 80 tokena kako sporo računalo ne bi moralo čekati dugačak esej.

*Primjer pokretanja 2026-12-11, SDK 2.4.1, pseudonim `qwen2.5-0.5b` (pokretanje skripte, izvadak):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Na što obratiti pozornost:

* Odgovor staje usred rečenice. `finish: length` znači da ga je prekinulo naše ograničenje od 80 tokena, a ne model. `finish: stop` značilo bi da je model samostalno dovršio odgovor.
* Zatražili smo *jednu* rečenicu, a dobili smo ih nekoliko. Mali modeli često zanemaruju upute o duljini.
* Tekst koji tečno zvuči ne mora biti točan. „Binarna klasifikacija” znači dvije klase, a ipak odgovor kaže „dvije ili više skupina”. Uglađen tekst može prikriti pogrešku, zato se u ostatku lekcije odgovori ocjenjuju umjesto da se vjeruje njihovu izgledu.
* Temperatura je 0, što znači da model uvijek odabire najvjerojatniji sljedeći token, pa bi isto pitanje trebalo dati isti odgovor. To rezultate čini *ponovljivima*. No to ih ne čini točnima.

## Označavanje pitanja i ocjenjivanje odgovora

`support_questions.json` sadrži 20 **izmišljenih** pitanja koja bi polaznik mogao poslati ovom tečaju, bez stvarnih podataka o polaznicima. Svako pitanje ima referentnu oznaku. Oznaka ih je pet (`setup`, `notebook`, `concept`, `ethics` i `other`) po četiri pitanja za svaku oznaku. Program koji bi uvijek pogađao *istu* oznaku pogodio bi 4 od 20 odgovora, a u prosjeku bi toliko pogodilo i nasumično pogađanje (jedan od pet). To je rezultat koji model mora nadmašiti kako bi pokazao da je ičemu koristan.

Uputa **system prompt** uputa je koju model čita prije svakog pitanja. Evo ugrađene upute:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Svako se pitanje šalje modelu kao `Question: <the question>` nakon čega slijedi `Label:`, u novoj sesiji razgovora, tako da nijedno pitanje ne može vidjeti neko drugo. Odgovor svakog pitanja ograničen je na 16 tokena.

Modeli ne odgovaraju uvijek jednom jasnim riječju, pa je ocjenjivač strog i jednostavan. `normalise_answer` uklanja razmake s oba kraja, pretvara odgovor u mala slova i zadržava njegov **prvi niz slova**. Tako `Setup.` i `**Setup**` postaju `setup`, a `I think this is about ethics` postaje `i`, što nije oznaka. Prazan odgovor ili odgovor koji nije jedna od pet oznaka računa se kao **nevaljan**. Odgovor je netočan i svejedno se ubraja u ukupnih 20. Možda se ne slažete s tim pravilom. To je pravilo koje *smo* napisali, a drukčije pravilo dalo bi drukčiji rezultat.

`score_labels` uspoređuje normalizirane odgovore s referentnim oznakama. Vraća broj točnih odgovora, ukupan broj (nazivnik), broj nevaljanih odgovora i **matricu zabune**: s jednim retkom za svaku referentnu oznaku i jednim stupcem za svaki odgovor, tako da se točni odgovori nalaze na dijagonali. Ne ispisuje postotak jer bi postotak od 20 pitanja djelovao preciznije nego što jest.

*Primjer pokretanja 2026-12-11, SDK 2.4.1, pseudonim `qwen2.5-0.5b` (pokretanje skripte s ugrađenom uputom, izvadak):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Kako ovo čitati:

* Model je točno odgovorio na **6 od 20** pitanja, u usporedbi s 4 od 20 ako bi uvijek pogađao jednu oznaku. Dva odgovora više **nisu** dokaz da je klasifikator dobar, a kad ima samo 20 pitanja, jedan ili dva odgovora mogu promijeniti rezultat.
* Model **nikad** nije odgovorio `concept` ili `other`. Odgovorio je `notebook` 8 puta, a `ethics` 7 puta, pa je u 15 od 20 odgovora upotrijebio samo te dvije riječi.
* 3 od 20 odgovora bila su **nevaljana**: `activation`, `convolutions` dok su `language` riječi preuzete iz pitanja, a ne oznake.
* Odgovori su kratki (37 tokena u odgovorima za svih 20 pitanja), ali se u svakom pozivu ponovno šalju upute i pitanje. Zato ima 2636 tokena u upitu.
* Vremena su izmjerena na opterećenom računalu koje se dijelilo s drugima. Isti niz od 20 pitanja trajao je 70,21 sekundu u ovom pokretanju skripte i 84,74 sekunde u pokretanju bilježnice, koje je dalo istih 20 sirovih odgovora.

### Iskren prikaz jedne promjene upute

Nakon prvog pokretanja isprobali smo **jednu** promjenu upute: posljednji redak, `Reply with the label only: one lowercase word and nothing else.`, postao je `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Evo svih pokretanja koja smo proveli:

| Pokretanje (skripta ili bilježnica) | Uputa | Točno | Nevaljano | Vrijeme za 20 poziva |
|---|---|---|---|---|
| Skripta | Ugrađena | 6 od 20 | 3 od 20 | 70,21 s |
| Bilježnica | Ugrađena | 6 od 20 | 3 od 20 | 84,74 s |
| Skripta | Promijenjen posljednji redak | 7 od 20 | 4 od 20 | 47,83 s |

* Promijenjeni redak promijenio je **15 od 20 odgovora** (samo je 5 ostalo isto nakon normalizacije), no rezultat se promijenio za jedno pitanje (sa 6 na 7 od 20) a broj nevaljanih odgovora porastao je s 3 na 4. Promjena rezultata za jedno pitanje od 20 šum je, a ne napredak.
* Slijepa točka modela pomaknula se. S ugrađenom uputom nikad nije odgovorio `concept` ili `other`. S promijenjenim retkom nikad nije odgovorio `setup` ili `notebook`.
* Uredili smo uputu *nakon što smo* pregledali pogreške modela na tih istih 20 pitanja, pa rezultat 7 od 20 **nije poštena procjena** uspješnosti promijenjene upute na novim pitanjima. Pitanja i uputu napisali su i isti autori. Sve ove brojke smatrajte vježbom za nastavu, a ne mjerilom uspješnosti.

## Ručno pregledajte jednu pogrešku

Rezultat skriva *zašto* je odgovor bio netočan, pa skripta završava označavanje popisom svih pitanja koja nije ocijenila točnima (14 od 20 u prethodnom pokretanju), uz sirovi odgovor. Vaš je zadatak da neka od njih sami pročitate. Evo jednog primjera pregleda, korak po korak.

*Primjer pokretanja 2026-12-11, SDK 2.4.1, pseudonim `qwen2.5-0.5b` (pokretanje skripte, izvadak: 2 od 14 stavki):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Detaljan pregled pitanja q17**

1. **Pročitajte pitanje.** U njemu se spominju određena bilježnica lekcije i ćelija u njoj. Uputa kaže da `notebook` znači „problem ili pitanje o pokretanju određene bilježnice lekcije”, pa se referentna oznaka slaže s uputom.
2. **Pročitajte ostale definicije u uputi.** `setup` znači „instaliranje ili konfiguriranje softvera, okruženja, jezgri, hardvera ili radnih prostora u oblaku”. Navodi *jezgre*, a jezgra koja se neprestano ponovno pokreće pri učitavanju slika može upućivati na problem s memorijom, što je pitanje hardvera. Uputa upućuje na obje mogućnosti.
3. **Dajte svoju procjenu.** Ovo je **sporna referentna oznaka** uz definicije oznaka koje se preklapaju. Nije riječ o jasnoj pogrešci modela: drugi bi čitatelj razumno mogao odabrati `setup`.
4. **Odlučite što učiniti.** Zadržite postojeću referentnu oznaku. Promjena oznake nakon što vidite odgovor modela povisila bi rezultat iz pogrešnog razloga. Ako želite promijeniti oznaku ili definiciju, učinite to *prije* pokretanja, a zatim ponovno ocijenite svih 20 pitanja.

**Nije svaka pogreška poput ove.** Pročitajte q03, „Koja je razlika između prenaučavanja i podnaučavanja?”, na koje je dobiven odgovor `ethics`. Ne postoji tumačenje tog pitanja zbog kojeg bi `ethics` bio točan, pa je riječ o običnoj pogrešci modela. Razvrstavanje pogrešaka po vrsti govori vam više nego sam rezultat. A kad bi referentna oznaka za q17 bila `setup`, prvo bi pokretanje ostvarilo 7 od 20 umjesto 6: jedna sporna oznaka može promijeniti rezultat za čitavo pitanje, što pokazuje koliko malo možete saznati iz samo 20 pitanja.

## Dopustite modelu da pozove alat

Alat **alata** (koji se naziva i *pozivom funkcije*) obična je Pythonova funkcija koju model može zatražiti od vašeg koda da pokrene. Model nikad ništa ne pokreće sam: ispisuje naziv alata i neke argumente, a **vaš kod odlučuje** hoće li ga pokrenuti. Alat u ovoj lekciji je `lookup_lesson(topic)`. Namjerno je malen i siguran: čita samo tablicu zapisanu unutar `foundry_local_labeller.py`, ne otvara datoteke, ne upotrebljava mrežu i vraća naslov i putanju lekcije ili `error`.

Cijeli postupak ima četiri koraka:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Nikad ne vjerujte argumentima koje šalje model.** Oni stižu kao tekst, a tekst može biti prazan, predugačak, pogrešne vrste ili čak ne biti JSON. `run_tool_call` provjerava naziv alata i argumente *prije* pokretanja pretraživanja: točno jedan ključ, `topic`, koji sadrži niz od 1 do 60 znakova. Te smo pozive izmislili mi (oni nisu izlaz modela):

*Primjer pokretanja 2026-12-11, SDK 2.4.1 (pokretanje bilježnice; u ovom bloku ne sudjeluje nijedan model):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Sada slijedi stvarni postupak s modelom. Mi *prisiljavamo* prvi korak pomoću `ToolChoice.REQUIRED`, tako da se u demonstraciji uvijek prikaže poziv alata.

*Primjer pokretanja 2026-12-11, SDK 2.4.1, pseudonim `qwen2.5-0.5b` (pokretanje skripte):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Na što obratiti pozornost:

* **Cijeli je postupak uspio.** Model je ispisao `{"topic":"perceptron"}`, naš ga je kod provjerio, pokrenuo pretraživanje i poslao rezultat natrag. Budući da smo prisilili prvi korak, ovo nam pokretanje ne govori bi li model sam odlučio upotrijebiti alat. To nismo ispitali.
* **Usporedite završni tekst s rezultatom alata.** Prva rečenica odgovara naslovu `Perceptron` i mapi `lessons/3-NeuralNetworks/03-Perceptron/` (model je izostavio naziv datoteke `README.md`). Druga rečenica **nije** došla iz alata, koji je vratio samo naslov i putanju. Dodao ju je model, a ona govori vrlo malo. Rezultat alata može potkrijepiti dio odgovora, ali ne nužno i cijeli odgovor.
* **`True` u posljednjem retku slaba je provjera.** Samo govori da se u odgovoru spominje mapa ili putanja lekcije. Ne govori da su sve tvrdnje u odgovoru potkrijepljene.

## Vježbe

Svaka se vježba oslanja samo na bilježnicu, skriptu i ovu mapu te ne zahtijeva dodatna preuzimanja.

1. **Ručno pregledajte jednu pogrešku.** Odaberite jedno pitanje s popisa pogrešaka koje nije *q17. Zapišite pitanje, referentnu oznaku, sirovi odgovor i svoju procjenu:* pogreška modela *sporna referentna oznaka*, *ocjenjivač je previše strog*, *ili* nejasna uputa *Ako odaberete „sporna referentna oznaka”, navedite koju biste oznaku dodijelili i zašto. Predložak:*. Nadmašite osnovni rezultat

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Usporedite rezultat modela s rezultatom „uvijek pogađaj jednu oznaku”, koji iznosi 4 od 20. Kad imate samo 20 pitanja, je li razlika dovoljno velika da nešto znači? Što biste još trebali saznati??** Usporedite rezultat modela s rezultatom „uvijek pogađaj jednu oznaku”, koji iznosi 4 od 20. Kad imate samo 20 pitanja, je li razlika dovoljno velika da nešto znači? Što biste još trebali saznati?
3. **Promijenite upit, a zatim pošteno provjerite rezultat.** Kopirajte sistemski upit u vlastitu tekstnu datoteku, promijenite formulaciju i pokrenite skriptu s `--system-prompt-file`. Zabilježite svaku formulaciju koju isprobate. Ako prilagođavate formulaciju dok gledate ovih 20 pitanja, novi rezultat više nije poštena procjena. Napišite 5 do 10 **novih** pitanja s referentnim oznakama *prije* nego što ih pokrenete te navedite oba rezultata i njihove nazivnike.
4. **Naučite alat novu riječ.** Alat još ne poznaje riječ "neuron", pa `lookup_lesson("neuron")` vraća pogrešku. U `foundry_local_labeller.py`, dodajte `"neuron"` u ključne riječi unosa Perceptron u `LESSONS` tablicu, pozovite `lookup_lesson("neuron")` i provjerite vraća li sada lekciju o Perceptronu. Zatim pokrenite jedinične testove iz ove mape: `python -m unittest discover -s tests`. Nije im potreban SDK ni model. Naposljetku promijenite ključnu riječ tako da počinje `"Neuron"` velikim slovom i ponovno pokrenite testove. Koji test ne prolazi i zašto ni pretraživanje ne uspijeva? (Savjet: pretraživanje pretvara temu u mala slova prije usporedbe.)

## Odgovorna uporaba

* **Model s pola milijarde parametara nije dobar klasifikator.** Gornji rezultat to potvrđuje. To je ujedno rezultat na 20 izmišljenih pitanja koja su napisali isti autori kao i upit, stoga ga smatrajte vježbom za učionicu, a ne mjerilom. Nemojte koristiti ovakav model za donošenje odluka o stvarnim ljudima, uključujući poruke stvarnih polaznika.
* **Provjerite što model kaže, čak i nakon poziva alata.** Završni tekst u odjeljku "Let the Model Call a Tool" sadrži tvrdnju koju alat nikad nije vratio. Usporedite odgovor s rezultatom alata prije nego što ga ponovite.
* **Koristite izmišljene podatke ili podatke za koje imate pristanak.** Nemojte lijepiti poruke stvarnih polaznika, osobne podatke ni išta povjerljivo u model, osim ako za to imate pravo i znate kamo tekst odlazi. Lokalno pokretanje zadržava *model* na vašem računalu. Lekcija govori SDK-u da ne šalje neobavezne telemetrijske podatke, ali nismo pregledali mrežni promet pa ne možemo jamčiti da ništa ne napušta vaše računalo. Preuzimanje modela koristi mrežu.
* **Postavite zaštitne mjere za alate.** Provjeravajte ono što model šalje, izlažite samo ono što je potrebno, alate ostavite samo za čitanje osim ako ih osoba ne odobri te bilježite što je pokrenuto. `lookup_lesson` čita fiksnu tablicu i ništa drugo.
* **Provjerite licencu.** Lekcija prihvaća samo modele čiji metapodaci navode `apache-2.0` ili `mit`. Metapodaci odražavaju tvrdnju izdavača, stoga pročitajte licencu svakog modela prije nego što ga počnete koristiti.
* **Navedite što ste mjerili.** Uvijek navedite rezultat zajedno s nazivnikom, modelom, verzijom SDK-a i upitom te recite jeste li promijenili upit nakon što ste vidjeli pogreške.

## Rješavanje problema

Sve što je navedeno u nastavku uobičajeno je kad isprobavate nešto novo i ništa od toga nije vaša pogreška.

| Što vidite | Zašto se to događa | Što učiniti |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Ili pip ispisuje `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Vaša je verzija Pythona novija od raspona koji SDK podržava | Stvorite novo virtualno okruženje s Pythonom 3.11 do 3.14 i ponovno instalirajte |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK nedostaje u okruženju u kojem se izvršava kod. U bilježnici je to okruženje jezgre, a ne vašeg terminala | Instalirajte zahtjeve u to okruženje i ponovno pokrenite jezgru |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias je pogrešno napisan ili ga nema u vašem katalogu | Pokrenite `--list` i prekopirajte alias iz njega. Nijedan model nije preuzet |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Ovo je korak za davanje pristanka, a ne pogreška | Prihvatite s `--consent-download`, ili pročitajte sljedeći redak |
| `cached: False` ili `downloaded=no`, ali model ste već preuzeli | SDK je tražio model u drugoj mapi od one u kojoj se nalazi | Dodajte `--cache-dir <folder with your downloaded models>` (u bilježnicu, postavite `CACHE_DIR`) |
| Promijenili ste `CACHE_DIR` u bilježnici, ali ništa se nije promijenilo | SDK već radi u ovoj jezgri i zadržava prvu postavku | Ponovno pokrenite jezgru i pokrenite ćelije ponovno od početka |
| Prvo pokretanje sporo je ili cijelo izvođenje traje nekoliko minuta | Pokretanje SDK-a u našim je izvođenjima trajalo 20 do 36 sekundi, a na sporom računalu traje dulje | Pričekajte i zatvorite programe koji vam nisu potrebni. Skripta je u našim izvođenjima u trenutku najveće potrošnje koristila oko 1,6 GB memorije |
| Odgovor staje usred rečenice i prikazuje `finish: length` | Dosegnuto je ograničenje broja tokena | Povećajte `max_output_tokens`, ili prihvatite takav odgovor, kao što namjerno čini korak označavanja |
| Vaši se rezultati razlikuju od ovdje navedenih primjera | Druga verzija SDK-a, datoteke modela, hardver ili upit daju drukčije odgovore | Usporedite brojeve *s njihovim nazivnicima*, i usporedite vrste pogrešaka, a ne točan rezultat |
| Nakon što sami nadogradite SDK, korak s alatom odgovara: "I'm sorry, but I can't assist with that request." | To smo uočili na SDK-u 2.5.0 u malom testu alata (pogledajte odjeljak "Why This Exact Version of the SDK?") | Vratite se na zaključanu verziju ili ponovno pokrenite korak s alatom i jedinične testove prije nego što se pouzdate u novu verziju |
| Korak s alatom zaustavlja se uz pogrešku koja spominje `multi-call assistant turn` (skripta ispisuje `FAILED: FoundryLocalException: ...`) | Model je u jednom odgovoru zatražio dva poziva alata, ali `ask_with_tool` vraća rezultat samo za prvi poziv, a SDK očekuje rezultat za svaki poziv. To nismo vidjeli u naša tri izvođenja ove lekcije (dva pokretanja skripte i jedno pokretanje bilježnice) | Preskočite korak pomoću `--skip-tool`, ili promijenite `ask_with_tool` tako da odgovori na svaki poziv: po jedan `ToolResultItem` za svaki ID poziva, sve u istom naknadnom zahtjevu |

## Razlike među platformama

Prema Microsoftovoj dokumentaciji, Foundry Local podržava Windows, macOS (s Appleovim čipovima) i Linux. **Ovu smo lekciju izvodili na prijenosnom računalu s Windowsom 11 x64, a model se izvodio na CPU-u.** Prijenosno računalo ima i grafičke procesore (GPU-ove) i neuralnu procesorsku jedinicu (NPU), ali ih nismo koristili. Nismo je izvodili na macOS-u ni Linuxu, pa ne možemo reći instalira li se zaključana verzija SDK-a ondje ni nalaze li se isti alias i CPU varijanta u vašem katalogu. Pokrenite `--list` da biste vidjeli što vaše računalo nudi. Ako alias nedostaje, skripta se zaustavlja uz jasnu poruku i ništa ne preuzima.

Lekcija traži **CPU varijantu** modela namjerno, kako bi svi polaznici dobili istu vrstu izvođenja. Katalog može nuditi i GPU i NPU varijante. Nismo ih testirali; mogu biti brže ili se ponašati drukčije. Naredbe za stvaranje i aktivaciju virtualnog okruženja razlikuju se u sustavima Windows i macOS ili Linux (pogledajte odjeljak Install), a zadana mapa za preuzete modele ovisi o vašem sustavu, stoga dodajte `--cache-dir` ako skripta ne može pronaći model koji ste već preuzeli.

## Što smo testirali, a što nismo

| Što | Kako | Status |
|---|---|---|
| Bodovanje, alat za pretraživanje, provjera argumenata, normalizacija odgovora, odluke o pristanku | 62 jedinična testa s lažnim modelom, bez SDK-a i modela: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Izvedeno |
| Isti 62 jedinična testa na ostalim verzijama iz raspona | Ista naredba u sustavu Windows 11 x64 s Pythonom 3.11.18, 3.12.16, 3.14.10 i 3.15.2, u okruženjima bez SDK-a (testovima on nije potreban) | Izvedeno |
| Instaliranje SDK-a na Python 3.14 | U novom virtualnom okruženju s Pythonom 3.14.10, `pip install -r requirements.txt` instalirani su `foundry-local-sdk` 2.4.1 i `onnxruntime` 1.31.0 i oba su se uvezla. I ondje je prošlo svih 62 testa. Nije učitan nijedan model | Izvedeno (brzi test) |
| Dovršetak razgovora, označavanje 20 pitanja i razmjena poziva alata sa stvarnim modelom | Skripta, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (dva izvođenja, jedno s promijenjenim upitom) | Izvedeno |
| Bilježnica | Jednom pokrenuta od početka do kraja u novoj jezgri, s modelom koji je već na računalu | Izvedeno |
| Grana za pristanak | Skripta na računalu na kojem u zadanoj mapi SDK-a nije bilo modela | Izvedeno |
| Poruke o preskakanju | Nepostojeći alias (Python 3.13.14) i Python 3.15.2 (suha provjera pipom i skripta, bez SDK-a) | Izvedeno |
| Samo preuzimanje | | **Nije pokrenuto** (model je već bio na računalu) |
| Skripta sa stvarnim modelom u Pythonu 3.11, 3.12 i 3.14 te instalacija SDK-a na 3.11 i 3.12 | | **Nije pokrenuto** |
| macOS, Linux te GPU i NPU varijante | | **Nije pokrenuto** |
| Bilo koji model osim `qwen2.5-0.5b`; prepuštanje modelu da sam odabere alat | | **Nije pokrenuto** |
| Mali test alata na SDK-u 2.4.1 i 2.5.0, koji nije dio ove mape | Jedan vremenski alat, zatim drugi zahtjev koji vraća rezultat: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Izvedeno |
| SDK 2.5.0 s vlastitom skriptom ove lekcije | | **Nije pokrenuto** (pogledajte odjeljak "Why This Exact Version of the SDK?") |

## Što dalje

Ako želite isprobati model na hostingu, pogledajte [dodatak Microsoft Foundry](../X3-Foundry/README.md). Za tu je mogućnost potrebna pretplata na Azure i može se naplaćivati, a ova lekcija ne ovisi o njoj. Da biste vidjeli kako lokalni model pretvara rečenice u vektore, isprobajte [dodatak za ugrađivanja](../X4-Embeddings/README.md).

## Datoteke u ovoj mapi

| Datoteka | Što je to |
|---|---|
| `README.md` | Ova lekcija |
| `X2-FoundryLocal.ipynb` | Bilježnica sa spremljenim izlazom jednog stvarnog izvođenja |
| `foundry_local_labeller.py` | Pomoćni kod i skripta naredbenog retka: bodovanje, alat za pretraživanje i prilagodnik za Foundry Local |
| `support_questions.json` | 20 izmišljenih pitanja s referentnim oznakama |
| `requirements.txt` | Zaključani SDK |
| `tests/test_scorer.py` | Izvanmrežni jedinični testovi |

## Reference

* [Što je Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Početak rada s Foundry Localom](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Referenca za Foundry Local SDK](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Referenca za Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (alat naredbenog retka dostupan je u pretpregledu)
* [Foundry Local na GitHubu](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->