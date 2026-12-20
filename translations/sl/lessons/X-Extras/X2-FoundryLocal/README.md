# Zaženite majhen jezikovni model v svojem računalniku s storitvijo Foundry Local

Dobrodošli! Ta neobvezni dodatek vam pokaže, kako zagnati **jezikovni model** (program, ki bere in ustvarja besedilo) v celoti **v svojem računalniku**. Za obvezno pot ne potrebujete računa, ključa ali plačila, model pa se ne prenese, dokler tega ne potrdite.

Modelu boste zaupali dve manjši nalogi. Najprej bo razvrstil 20 izmišljenih vprašanj za podporo pri predmetu v pet oznak, vi pa boste **ocenili** njegove odgovore z navadnimi pravili v Pythonu. Drugič bo odgovoril na vprašanje tako, da bo poklical majhno iskalno funkcijo, ki samo bere podatke (imenovano **orodje**) in pove, katera lekcija obravnava določeno temo. Zelo majhen model dela veliko napak in prav to je bistvo te lekcije: napake boste izmerili, nekatere ročno pregledali in se odločili, koliko lahko modelu zaupate.

Nobena od drugih lekcij ni odvisna od te, zato jo lahko zdaj preskočite in se vrnete k njej, kadar koli želite.

## Kaj se boste naučili

* Kaj je Foundry Local in kako zagnati model z njegovim SDK-jem za Python
* Kako si ogledati podatke o modelu (velikost, licenca, naprava) *preden* se strinjate s prenosom
* Kako poslati eno sporočilo v klepet in prebrati odgovor, število žetonov ter čas izvajanja
* Kako oceniti model na 20 označenih vprašanjih in zakaj mora ocena vsebovati svoj *imenovalec* (»6 od 20«, ne le odstotka)
* Kako ročno pregledati en napačen odgovor in presoditi, ali gre za napako modela, sporno oznako ali težavo pri ocenjevanju
* Kako lahko model varno pokliče orodje: preverite argumente, zaženite funkcijo, ki samo bere podatke, in mu pošljite rezultat

## Kaj je Foundry Local?

**Foundry Local** je Microsoftovo izvajalno okolje za zagon modelov UI v vaši napravi. Ponuja SDK za Python **SDK** (komplet za razvoj programske opreme: paket, ki vaši kodi omogoča njegovo uporabo), katalog modelov, pripravljenih za običajne računalnike, in samodejno uporabo vaše strojne opreme, pri čemer se ob pomanjkanju drugih možnosti uporabi CPE. Vsak model je lahko na voljo v več *različicah*. Različica je ena od izvedb modela, namenjena določeni vrsti strojne opreme: procesorju (CPE), grafični kartici (GPE) ali nevronski procesni enoti (NPE). V tej lekciji vedno izberemo različico za CPE, tako da vsi udeleženci dobijo enako vrsto zagona.

S SDK-jem se model zažene **znotraj vašega programa v Pythonu**, zato vam ni treba zagnati ločenega strežnika. Foundry Local ima tudi orodje ukazne vrstice (ki je še v predogledu) in izbirni lokalni spletni strežnik. Ta lekcija ne uporablja ne enega ne drugega.

Ali je zasebno? Microsoftova dokumentacija navaja, da se pozivi in odgovori obdelujejo v napravi ter da lahko Foundry Local še vedno uporablja omrežje za prenos modelov in komponent ter za izbirno diagnostiko. Naročnine na Azure ne potrebuje. Z lokalnim izvajanjem vaše besedilo ostane v računalniku, vendar to ne pomeni, da je model pravilen ali neškodljiv, zato pred uporabo modela za kar koli resničnega preberite razdelek o odgovorni uporabi.

Nekaj izrazov, uporabljenih v tej lekciji:

| Izraz | Pomen v tem kontekstu |
|---|---|
| model | velika datoteka števil, ki vaše besedilo pretvori v odgovor |
| vzdevek | kratko ime modela v katalogu, na primer `qwen2.5-0.5b` (oznaka `0.5b` pomeni približno pol milijarde prilagodljivih števil, kar je zelo malo v primerjavi z modeli, ki poganjajo gostovane klepetalne storitve) |
| žeton | majhen del besedila, približno kratka beseda ali del besede |
| zlata oznaka | odgovor, za katerega smo se odločili, da je pravilen *preden* je kateri koli model videl vprašanje |
| imenovalec | skupno število, od katerega je podana ocena: pri »6 od 20« je imenovalec 20 |
| orodje | običajna funkcija, za katero lahko model *zaprosi* vašo kodo, da jo zažene |

## Pred začetkom

| Kaj potrebujete | Podrobnosti |
|---|---|
| Python | različice od 3.11 do 3.14, ki jih navaja zaklenjena različica SDK-ja. Lekcijo smo izvedli z dejanskim modelom v Pythonu 3.13.14, enotske teste pa v vseh različicah iz navedenega razpona (glejte [Kaj smo preizkusili in česa nismo](#what-we-tested-and-what-we-did-not)) |
| Prostor na disku | približno 300 MB za pakete Python in dodatnih 822 MB za preizkušeni model, ko potrdite njegov prenos |
| Pomnilnik | skript je med našimi zagoni na vrhuncu uporabil približno 1,6 GB |
| Čas | računajte na nekaj minut. V naših poskusih je zagon SDK-ja trajal od 20 do 36 sekund, celotna lekcija pa 97 sekund (najhitrejši zagon skripta) do 213 sekund (zagon zvezka) v obremenjenem računalniku |
| Račun, ključ ali plačilo | nič od tega |
| Preizkušeno v okolju | prenosni računalnik z operacijskim sistemom Windows 11 x64, pri čemer je model deloval na CPE-ju (glejte Razlike med platformami) |

Če za tečaj še niste nastavili Pythona, začnite z navodili [Kako zagnati kodo](../../0-course-setup/how-to-run.md).

## Namestitev

Odprite terminal v tej mapi (`lessons/X-Extras/X2-FoundryLocal`) in ustvarite **navidezno okolje**. To je zasebna mapa za pakete, zato ta lekcija ne bo spreminjala drugih okolij Python.

V sistemu Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

V sistemu macOS ali Linux (preizkusili smo samo ukaze za Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` mora izpisati različico med 3.11 in 3.14. Če namesto tega uporabljate okolje conda za tečaj, ukaz zaženite `python --version` najprej tam, saj se ta SDK ne namesti v starejših ali novejših različicah. `pip install -r requirements.txt` nato namesti SDK in vse, kar potrebuje, kar je edini korak namestitve. Orodja ukazne vrstice Foundry Local vam ni treba namestiti.

Skript ne potrebuje ničesar drugega. Če želite zagnati **zvezek** v novem navideznem okolju, potrebuje to okolje tudi jedro za zvezek: zaženite `pip install ipykernel` tam (zvezek smo zagnali z `ipykernel` 7.4.0), lahko pa uporabite okolje conda za tečaj, ki ga že vsebuje.

### Zakaj prav ta različica SDK-ja?

`requirements.txt` vsebuje eno vrstico: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** namenoma zaklene eno različico. Izbrali smo najnovejšo različico, ki je prestala naše preverjanje, ne pa najnovejše obstoječe različice: 11. 12. 2026 je bila na uporabljenem indeksu paketov najnovejša različica 2.5.0. V majhnem preizkusu orodja, ki ni del te mape (eno vremensko orodje, nato pa še drugo zahtevo, ki pošlje rezultat orodja nazaj), je različica 2.4.1 uporabila rezultat v odgovoru, različica 2.5.0 pa je izvedla enak klic orodja in nato odgovorila: »Žal vam pri tej zahtevi ne morem pomagati.« Ta preizkus smo izvedli z različicama 2.4.1 in 2.5.0 dne 11. 12. 2026. Tudi prejšnja preverjanja različic 2.2.1, 2.3.0, 2.3.1 in 2.4.0 so dala pravilen odgovor, vendar jih nismo ponovili. Navaden klepet je deloval z različico 2.5.0. Preizkus je uporabljal en zelo majhen model, zato ne moremo reči, ali to vpliva tudi na večje modele, prav tako pa nismo zagnali skripta iz te lekcije z različico 2.5.0. Zaklenili smo različico 2.4.1. Če boste pozneje želeli novejši SDK, pred uporabo znova zaženite enotske teste in preizkusite korak z orodjem.
* **`; python_version < "3.15"`** je *oznaka*. pip-u naroča, naj uporabi to vrstico samo v Pythonu, starejšem od različice 3.15, saj metapodatki samega SDK-ja navajajo podporo za Python od 3.11 do 3.14. V Pythonu 3.15 pip izpiše `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` in ne namesti ničesar, nato pa se skript ustavi z jasnim sporočilom (glejte Odpravljanje težav).
* Paket se imenuje **`foundry-local-sdk`**. Paket z imenom `foundry-local` (brez `-sdk`) ni ta SDK, zato ga ne namestite.

### Preverite namestitev (Model se ne prenese)

```powershell
python foundry_local_labeller.py --list
```

Ta ukaz zažene Foundry Local, izpiše modele, ki jih lahko uporabi ta lekcija, in ne prenese nobenega modela. V naših poskusih je prvi zagon trajal od 20 do 36 sekund. Seznam je namenoma omejen: licenca modela mora biti označena kot `apache-2.0` ali `mit`, model mora imeti različico za CPE in mora biti besedilni model za klepet ali programiranje.

*Primer zagona z dne 11. 12. 2026: prenosni računalnik z operacijskim sistemom Windows 11 x64, Python 3.13.14, SDK 2.4.1 (izsek: tri vrstice dejanskega izpisa ukaza `--list` , druge vrstice so izpuščene):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

V vsaki vrstici so prikazani vzdevek, velikost prenosa in podatek, ali je SDK našel model v iskani mapi (`downloaded`), ter podatek, ali je v katalogu navedeno, da model podpira klicanje orodij. Ta zadnji podatek je trditev izdajatelja, ne dokaz, zato lekcija to preveri z dejanskim povratnim klicem v razdelku »Dovolite modelu, da pokliče orodje«. Preizkusili smo samo `qwen2.5-0.5b`. Druge vrstice so vključene, da si lahko ogledate ponudbo svojega kataloga.

Tukaj `downloaded=no` je bilo izpisano, čeprav je bil model že v računalniku, ker skriptu nismo povedali, kje so modeli. Razdelka »Poglejte, preden prenesete« in »Odpravljanje težav« pojasnjujeta zakaj.

## Poglejte, preden prenesete

Model je velika datoteka, zato je ne smemo prenesti brez vaše vednosti. Ta lekcija je nikoli ne prenese samodejno. Če model manjka, skript najprej izpiše podatke in se ustavi; prenese ga samo, če dodate `--consent-download` (v zvezku, če spremenite `I_CONSENT_TO_DOWNLOAD` v `True`).

| Primer | Kaj se zgodi |
|---|---|
| Model je že v vašem računalniku | Ničesar ni treba prenesti in lekcija se nadaljuje |
| Model manjka, vi pa niste potrdili prenosa | Skript izpiše podatke, sporoči, da ni bilo nič preneseno, in se ustavi z izhodno kodo 2 |
| Model manjka, vi pa ste dodali `--consent-download` | Skript ga prenese, pri čemer izpiše eno vrstico na vsakih 10 odstotkov, nato pa nadaljuje |

Podatki so vzdevek, točna različica, naprava, velikost prenosa, licenca in mapa, v kateri bi bile shranjene datoteke. Takole je bilo videti v računalniku, kjer je bila privzeta mapa modelov SDK-ja prazna:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Primer zagona z dne 11. 12. 2026: prenosni računalnik z operacijskim sistemom Windows 11 x64, Python 3.13.14, SDK 2.4.1, vzdevek qwen2.5-0.5b (dejanski izpis, izhodna koda 2, nič prenesenega):*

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

Preden se strinjate, preberite te podatke. Preverite, ali imate dovolj prostora na disku in ali vam ustreza uporabljena povezava, ter preberite licenco modela. Navedena licenca je trditev izdajatelja, zato pred uporabo modela za kar koli preberite dejansko licenco. Za potrditev:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Prenosa nismo izvedli, ker je bil model že v uporabljenem računalniku, zato nimamo dejanskega izpisa prenosa, ki bi ga lahko prikazali. Logiko odločanja pokrivajo enotski testi, ki uporabljajo ponarejen model.

Če ste modele že prenesli z orodjem ukazne vrstice Foundry Local, lahko SDK išče v drugi mapi kot orodje. Na našem računalniku je bilo tako: SDK je sporočil `cached: False` dokler nismo dodali `--cache-dir <folder with your downloaded models>`. Orodje ukazne vrstice z ukazom `foundry cache location` prikaže svojo mapo.

## ✍️ Primer: [Označevanje vprašanj in klicanje orodja s storitvijo Foundry Local](X2-FoundryLocal.ipynb)

Odprite [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) zvezek in ga zaženite celico za celico. Izberite jedro (okolje Python) v katerem ste zagnali `pip install -r requirements.txt`. Zvezek sproti pojasnjuje vsak korak in vsebuje shranjen izpis enega dejanskega zagona, tako da lahko primerjate svoje rezultate. Model se ne prenese, razen če spremenite `I_CONSENT_TO_DOWNLOAD`.

Raje uporabljate terminal? Isto lekcijo zaženite kot skript iz te mape:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Možnost | Kaj naredi |
|---|---|
| `--alias` | Vzdevek modela za uporabo. Obvezen je in nima privzete vrednosti. `qwen2.5-0.5b` je vzdevek, ki smo ga *preizkusili*, ni priporočilo |
| `--list` | Izpiše modele, ki jih lahko uporabi ta lekcija, in se nato ustavi |
| `--cache-dir` | Mapa, v kateri so vaši preneseni modeli. Če je ne navedete, se uporabi privzeta mapa SDK-ja |
| `--consent-download` | Potrdi prenos modela, če manjka |
| `--system-prompt-file` | Namesto vgrajenega sistemskega poziva uporabi vaš poziv iz besedilne datoteke |
| `--limit N` | Uporabi samo prvih N vprašanj. Imenovalec ocene je nato N |
| `--skip-tool` | Preskoči povratni klic orodja |
| `--results-json` | Zapiše neobdelane odgovore, čase in rezultat v datoteko JSON |
| `--questions` | Uporabi drugo datoteko z označenimi vprašanji |

Skripta se zaključi z izhodno kodo 0, če se je izvajanje uspešno končalo, 1, če je prišlo do napake, in 2, če je bilo preskočeno (na primer vzdevek, ki ga ni v katalogu, ali model, ki ni prenesen, uporabnik pa za prenos ni dal soglasja).

`qwen2.5-0.5b` je zelo majhen model iz starejše družine. Novejši majhen model bi se lahko odrezal bolje, vendar nismo preizkusili nobenega drugega modela, vsak nov model pa bi zahteval svojo odločitev o prenosu in lastna preverjanja.

Spodnji izpisi izhajajo iz naših izvajanj skripte in beležnice. Vsi so resnični in nobeden ni bil urejen, razen tam, kjer je navedeno »izvleček«.

> **Primer izvajanja 11. 12. 2026, prenosnik z Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB pomnilnika; model je deloval na procesorju; računalnik je bil v skupni rabi z drugimi programi in je bil takrat obremenjen), Python 3.13.14, `foundry-local-sdk` 2.4.1, vzdevek `qwen2.5-0.5b`.** Model je bil že v tem računalniku, mi pa smo ga usmerili `--cache-dir` nanj. Vaši časi bodo drugačni.

## En klepetalni odgovor

En **klepetalni odgovor** je eno vprašanje in en odgovor. Skripta naloži model v pomnilnik (9,2 sekunde pri izvajanju v beležnici) in ga prosi, naj v enem stavku razloži perceptron, pri čemer je odgovor omejen na 80 žetonov, da počasnemu računalniku ni treba čakati na dolg esej.

*Primer izvajanja 11. 12. 2026, SDK 2.4.1, vzdevek `qwen2.5-0.5b` (izvajanje skripte, izvleček):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Na kaj bodite pozorni:

* Odgovor se konča sredi stavka. `finish: length` pove, da ga je prekinila naša omejitev 80 žetonov, ne pa model. `finish: stop` bi pomenilo, da je model končal sam.
* Prosili smo za *en* stavek, dobili pa smo jih več. Majhni modeli pogosto ne upoštevajo navodil glede dolžine.
* Tekoče besedilo ni isto kot pravilno besedilo. »Binarna klasifikacija« pomeni dva razreda, odgovor pa pravi »dve ali več skupin«. Gladko besedilo lahko prikrije napako, zato v nadaljevanju lekcije odgovore točkujemo, namesto da bi zaupali temu, kako se berejo.
* Temperatura je 0, kar pomeni, da model vedno izbere najverjetnejši naslednji žeton, zato bi moralo isto vprašanje dati isti odgovor. Rezultati so tako *ponovljivi*. To pa še ne pomeni, da so pravilni.

## Označevanje vprašanj in točkovanje odgovorov

`support_questions.json` vsebuje 20 **izmišljenih** vprašanj, ki bi jih lahko zastavil udeleženec tega tečaja, brez podatkov o resničnih udeležencih. Vsako ima pravilno oznako. Oznak je pet (`setup`, `notebook`, `concept`, `ethics` in `other`) za vsako oznako so po štiri vprašanja. Program, ki bi vedno ugibal *isto* oznako, bi pravilno odgovoril na 4 od 20 vprašanj; enak rezultat bi v povprečju doseglo tudi naključno ugibanje (eno od petih). Model mora ta rezultat preseči, da pokaže, da počne kaj koristnega.

Sistemski **poziv** je navodilo, ki ga model prebere pred vsakim vprašanjem. To je vgrajeno navodilo:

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

Vsako vprašanje je modelu poslano kot `Question: <the question>` čemur sledi `Label:`, v novi klepetalni seji, zato model pri nobenem vprašanju ne vidi drugih vprašanj. Vsak odgovor je omejen na 16 žetonov.

Modeli ne odgovorijo vedno z eno samo čisto besedo, zato je ocenjevalnik strog in preprost. `normalise_answer` odstrani presledke na začetku in koncu, pretvori odgovor v male črke in obdrži njegov **prvi niz črk**. Tako `Setup.` in `**Setup**` postaneta `setup`, `I think this is about ethics` pa postane `i`, kar ni oznaka. Prazen odgovor ali odgovor, ki ni ena od petih oznak, se šteje za **neveljaven**. Odgovor je napačen in se še vedno šteje med vseh 20. S tem pravilom se morda ne strinjate. To je pravilo, ki smo ga *mi* določili, drugačno pravilo pa bi dalo drugačen rezultat.

`score_labels` primerja normalizirane odgovore s pravilnimi oznakami. Vrne število pravilnih odgovorov, skupno število (imenovalec), število neveljavnih odgovorov in **zmednostno matriko**: z eno vrstico za vsako pravilno oznako in enim stolpcem za vsak odgovor, tako da so pravilni odgovori na diagonali. Odstotka ne izpiše, saj je odstotek pri 20 vprašanjih videti natančnejši, kot je v resnici.

*Primer izvajanja 11. 12. 2026, SDK 2.4.1, vzdevek `qwen2.5-0.5b` (izvajanje skripte z vgrajenim pozivom, izvleček):*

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

Kako to razumeti:

* Model je pravilno odgovoril na **6 od 20** vprašanj, pri čemer bi jih z vedno isto oznako pravilno uganil 4 od 20. Dve vprašanji več sta **ne** dokaz, da gre za dober klasifikator; pri samo 20 vprašanjih lahko rezultat spremeni že en ali dva odgovora.
* Model **nikoli** ni odgovoril z `concept` ali `other`. Odgovoril je z `notebook` 8-krat in `ethics` 7-krat, tako da je bilo 15 od 20 odgovorov sestavljenih le iz teh dveh besed.
* 3 od 20 odgovorov je bilo **neveljavnih**: `activation`, `convolutions` in `language` so bile besede, prepisane iz vprašanja, ne pa oznake.
* Odgovori so kratki (vseh 20 odgovorov je skupaj obsegalo 37 žetonov), vendar se navodila in vprašanje pošljejo znova ob vsakem klicu. Od tod izvira 2636 žetonov poziva.
* Časi veljajo za obremenjen računalnik v skupni rabi. Istih 20 vprašanj je pri tem izvajanju skripte trajalo 70,21 sekunde, pri izvajanju v beležnici pa 84,74 sekunde; tudi takrat je bilo vseh 20 neobdelanih odgovorov enakih.

### Iskren prikaz ene spremembe poziva

Po prvem izvajanju smo poskusili **eno** spremembo poziva: zadnja vrstica, `Reply with the label only: one lowercase word and nothing else.`, je postala `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Tu so vsa naša izvajanja:

| Izvajanje (skripta ali beležnica) | Poziv | Pravilni | Neveljavni | Čas za 20 klicev |
|---|---|---|---|---|
| Skripta | Vgrajeni | 6 od 20 | 3 od 20 | 70,21 s |
| Beležnica | Vgrajeni | 6 od 20 | 3 od 20 | 84,74 s |
| Skripta | Spremenjena zadnja vrstica | 7 od 20 | 4 od 20 | 47,83 s |

* Spremenjena vrstica je spremenila **15 od 20 odgovorov** (po normalizaciji jih je ostalo enakih le 5), rezultat pa se je kljub temu spremenil za eno vprašanje (s 6 na 7 od 20) število neveljavnih odgovorov pa se je povečalo s 3 na 4. Sprememba, ki spremeni rezultat za eno vprašanje od 20, je šum, ne napredek.
* Slepa pega modela se je premaknila. Z vgrajenim pozivom nikoli ni odgovoril z `concept` ali `other`. S spremenjeno vrstico nikoli ni odgovoril z `setup` ali `notebook`.
* Poziv smo uredili *po* tem, ko smo prebrali napake modela pri teh istih 20 vprašanjih, zato rezultat 7 od 20 **ni poštena ocena** tega, kako bi se spremenjeni poziv obnesel pri novih vprašanjih. Vprašanja in poziv imajo tudi iste avtorje. Vse te številke obravnavajte kot vajo v učilnici, ne kot primerjalno merilo.

## Ročno preglejte eno napako

Rezultat ne pokaže, *zakaj* je bil odgovor napačen, zato skripta označevanje zaključi s seznamom vseh vprašanj, pri katerih odgovor ni bil ocenjen kot pravilen (14 od 20 v zgornjem izvajanju), skupaj z neobdelanim odgovorom. Nekaj jih preberite sami. Tukaj je en pregled, korak za korakom.

*Primer izvajanja 11. 12. 2026, SDK 2.4.1, vzdevek `qwen2.5-0.5b` (izvajanje skripte, izvleček: 2 od 14 zapisov):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Podroben pregled q17**

1. **Preberite vprašanje.** V njem sta navedena določena beležnica lekcije in celica v njej. V pozivu piše, da `notebook` pomeni »težavo ali vprašanje glede izvajanja določene beležnice lekcije«, zato je pravilna oznaka skladna s pozivom.
2. **Preberite druge definicije v pozivu.** `setup` pomeni »nameščanje ali konfiguriranje programske opreme, okolij, jeder, strojne opreme ali delovnih prostorov v oblaku«. Med primeri so navedena *jedra*, in jedro, ki se med nalaganjem slik vedno znova zaganja, je lahko težava s pomnilnikom, to pa je povezano s strojno opremo. Poziv dopušča obe razlagi.
3. **Podajte presojo.** To je **sporna pravilna oznaka** zaradi prekrivanja definicij oznak. Ne gre za očitno napako modela: drugi bralec bi lahko razumno izbral `setup`.
4. **Odločite se, kaj storiti.** Ohranite zapisano pravilno oznako. Če bi jo spremenili po tem, ko ste videli odgovor modela, bi se rezultat zvišal iz napačnega razloga. Če želite spremeniti oznako ali definicijo, to storite *pred* izvajanjem, nato pa znova ocenite vseh 20 vprašanj.

**Vse napake niso takšne.** Preberite q03: »Kakšna je razlika med prekomernim in nezadostnim prilagajanjem?« Model je pri njem dobil oznako `ethics`. Pri tem vprašanju ni mogoče utemeljiti oznake `ethics` , zato je to navadna napaka modela. Razvrščanje napak po vrsti pove več kot sam rezultat. Če bi bila pravilna oznaka za q17 `setup`, bi bil rezultat prvega izvajanja 7 od 20 namesto 6: ena sporna oznaka lahko spremeni rezultat za celo vprašanje, kar pokaže, kako malo nam lahko pove 20 vprašanj.

## Dovolite modelu, da pokliče orodje

Orodje **orodje** (imenovano tudi *klic funkcije*) je običajna funkcija Python, za katero lahko model zahteva, da jo zažene vaša koda. Model sam nikoli ničesar ne zažene: zapiše ime orodja in nekaj argumentov, **vaša koda pa odloči** ali naj ga zažene. Orodje v tej lekciji je `lookup_lesson(topic)`. Namenoma je majhno in varno: bere le tabelo, zapisano v `foundry_local_labeller.py`, ne odpira datotek, ne uporablja omrežja in vrne naslov ter pot do lekcije ali `error`.

Izmenjava poteka v štirih korakih:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Argumentom iz modela nikoli ne zaupajte.** Prispejo kot besedilo, ki je lahko prazno, predolgo, napačne vrste ali sploh ni JSON. `run_tool_call` preveri ime orodja in argumente *preden* se izvede iskanje: natanko en ključ, `topic`, ki vsebuje niz z 1 do 60 znaki. Te klice smo si izmislili sami (niso izhod modela):

*Primer izvajanja 11. 12. 2026, SDK 2.4.1 (izvajanje v beležnici; v tem bloku ni vključen noben model):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Zdaj pa prava izmenjava z modelom. Prvi korak *vsilimo* z uporabo `ToolChoice.REQUIRED`, tako da je v predstavitvi vedno prikazan klic orodja.

*Primer izvajanja 11. 12. 2026, SDK 2.4.1, vzdevek `qwen2.5-0.5b` (izvajanje skripte):*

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

Na kaj bodite pozorni:

* **Izmenjava je uspela.** Model je zapisal `{"topic":"perceptron"}`, naša koda ga je preverila, izvedla iskanje in mu poslala rezultat. Ker smo prvi korak vsilili, nam to izvajanje ne pove, ali bi se model sam odločil za uporabo orodja. Tega nismo preizkusili.
* **Primerjajte končno besedilo z rezultatom orodja.** Prvi stavek se ujema z naslovom `Perceptron` in mapo `lessons/3-NeuralNetworks/03-Perceptron/` (model je izpustil ime datoteke `README.md`). Drugi stavek pa ni **prišel** iz orodja, ki je vrnilo samo naslov in pot. Dodal ga je model, vendar ne pove veliko. Rezultat orodja lahko podpre del odgovora, ne da bi podpiral celoten odgovor.
* **`True` v zadnji vrstici je šibko preverjanje.** Pove le, da odgovor omenja mapo ali pot do lekcije. Ne pove pa, da je podprta vsaka trditev v odgovoru.

## Vaje

Pri vsaki vaji uporabite samo beležnico, skripto in to mapo; dodaten prenos ni potreben.

1. **Ročno preglejte eno napako.** Na seznamu napak izberite eno vprašanje, ki ni *q17. Zapišite vprašanje, pravilno oznako, neobdelani odgovor in svojo presojo:* napaka modela *sporna pravilna oznaka*, *prestrogo točkovanje*, *ali* nejasen poziv *Če izberete »sporna pravilna oznaka«, navedite, katero oznako bi določili in zakaj. Predloga:*. Presezite osnovni rezultat

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Primerjajte rezultat modela z rezultatom »vedno ugibaj eno oznako«, ki znaša 4 od 20. Ali je pri samo 20 vprašanjih razlika dovolj velika, da kaj pomeni? Kaj bi morali še ugotoviti??** Primerjajte rezultat modela z rezultatom »vedno ugibaj eno oznako«, ki znaša 4 od 20. Ali je pri samo 20 vprašanjih razlika dovolj velika, da kaj pomeni? Kaj bi morali še ugotoviti?
3. **Spremenite poziv, nato pošteno preverite.** Kopirajte sistemski poziv v svojo besedilno datoteko, spremenite besedilo in zaženite skript z `--system-prompt-file`. Zabeležite vsako različico besedila, ki jo preizkusite. Če besedilo prilagajate ob pregledovanju teh 20 vprašanj, nova ocena ni več poštena ocena. Pred zagonom napišite 5 do 10 **novih** vprašanj z referenčnimi oznakami *preden* jih zaženete, in navedite obe oceni skupaj z imenovalcema.
4. **Naučite orodje novo besedo.** Orodje besede »neuron« še ne pozna, zato `lookup_lesson("neuron")` vrne napako. V `foundry_local_labeller.py`dodajte `"neuron"` med ključne besede vnosa Perceptron v `LESSONS` pokličite `lookup_lesson("neuron")` in preverite, ali zdaj vrne lekcijo o Perceptronu. Nato iz te mape zaženite enotske teste: `python -m unittest discover -s tests`. Ne potrebujejo SDK-ja ali modela. Nazadnje spremenite ključno besedo v `"Neuron"` z veliko začetnico in znova zaženite teste. Kateri test spodleti in zakaj tudi iskanje ne deluje? (Namig: iskanje temo pred primerjavo pretvori v male črke.)

## Odgovorna uporaba

* **Model s pol milijarde parametrov ni dober klasifikator.** Zgornja ocena je dokaz za to. Poleg tega gre za oceno na podlagi 20 izmišljenih vprašanj, ki so jih napisali isti avtorji kot poziv, zato jo obravnavajte kot učno vajo, ne kot merilo. Takšnega modela ne uporabljajte za odločanje o resničnih ljudeh, vključno s sporočili resničnih učencev.
* **Preverite, kaj model pove, tudi po klicu orodja.** Končno besedilo v razdelku »Naj model pokliče orodje« vsebuje trditev, ki je orodje ni nikoli vrnilo. Preden odgovor ponovite, ga primerjajte z rezultatom orodja.
* **Uporabljajte izmišljene podatke ali podatke, za katere imate soglasje.** V model ne prilepite sporočil resničnih učencev, osebnih podatkov ali česar koli zaupnega, razen če imate za to dovoljenje in veste, kam gre besedilo. Lokalno izvajanje ohrani *model* v vašem računalniku. Lekcija SDK-ju naroči, naj ne pošilja nebistvenih telemetrijskih podatkov, vendar omrežnega prometa nismo pregledali, zato ne moremo zagotoviti, da nič ne zapusti vašega računalnika. Pri prenosu modela se omrežje uporablja.
* **Orodjem postavite varovala.** Preverite, kaj model pošilja, izpostavite samo potrebno, orodja ohranite samo za branje, razen če jih oseba odobri, in beležite, kaj se je izvedlo. `lookup_lesson` bere nespremenljivo tabelo in nič drugega.
* **Preverite licenco.** Lekcija sprejema samo modele, katerih metapodatki navajajo `apache-2.0` ali `mit`. Metapodatki izražajo trditev izdajatelja, zato pred uporabo katerega koli modela preberite njegovo licenco.
* **Povejte, kaj ste merili.** Oceno vedno navedite skupaj z imenovalcem, modelom, različico SDK-ja in pozivom ter povejte, ali ste poziv spremenili po tem, ko ste videli napake.

## Odpravljanje težav

Vse spodaj našteto je običajno, ko poskusite kaj novega, in nič od tega ni vaša napaka.

| Kaj vidite | Zakaj se to zgodi | Kaj storiti |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Ali pa pip izpiše `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Vaša različica Pythona je novejša od razpona, ki ga SDK podpira | Ustvarite novo navidezno okolje s Pythonom od 3.11 do 3.14 in znova namestite |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | V okolju, v katerem se izvaja koda, manjka SDK. V zvezku je to okolje jedra, ne okolje terminala | V to okolje namestite zahtevane pakete in znova zaženite jedro |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Vzdevek je napačno zapisan ali pa ga ni v vašem katalogu | Zaženite `--list` in prekopirajte enega od vzdevkov. Noben model ni bil prenesen |
| `This model is not downloaded yet ... Nothing has been downloaded.` | To je korak za soglasje, ne napaka | Sprejmite `--consent-download`ali preberite naslednjo vrstico |
| `cached: False` ali `downloaded=no`, vendar ste model že prenesli | SDK je iskal v drugi mapi, kot je tista, v kateri je model | Dodajte `--cache-dir <folder with your downloaded models>` (v zvezek, nastavite `CACHE_DIR`) |
| Spremenili ste `CACHE_DIR` v zvezku, vendar se ni nič spremenilo | SDK se v tem jedru že izvaja in ohrani prvo nastavitev | Znova zaženite jedro in celice ponovno zaženite od začetka |
| Prvi zagon je počasen ali pa celotno izvajanje traja več minut | V naših preizkusih je zagon SDK-ja trajal od 20 do 36 sekund, obremenjen računalnik pa deluje počasneje | Počakajte in zaprite programe, ki jih ne potrebujete. V naših preizkusih je skript na vrhuncu porabil približno 1,6 GB pomnilnika |
| Odgovor se konča sredi stavka in prikaže `finish: length` | Omejitev števila žetonov ga je prekinila | Povečajte `max_output_tokens`ali pa ga sprejmite, kot to namenoma počne korak označevanja |
| Vaše ocene se razlikujejo od tukajšnjih primerov | Druga različica SDK-ja, datoteke modela, strojna oprema ali poziv dajo drugačne odgovore | Primerjajte številke *skupaj z imenovalci*, in primerjajte vrste napak, ne pa natančne ocene |
| Po lastni nadgradnji SDK-ja korak z orodjem odgovori: »Oprostite, pri tej zahtevi ne morem pomagati.« | To smo opazili v manjšem preizkusu orodja z različico SDK 2.5.0 (glejte »Zakaj prav ta različica SDK-ja?«) | Vrnite se na zaklenjeno različico ali pa znova izvedite korak z orodjem in enotske teste, preden zaupate novi različici |
| Korak z orodjem se ustavi z napako, ki omenja `multi-call assistant turn` (skript izpiše `FAILED: FoundryLocalException: ...`) | Model je v enem odgovoru zahteval dva klica orodja, vendar `ask_with_tool` vrne rezultat samo za prvi klic, SDK pa zahteva rezultat za vsak klic. Tega nismo opazili v naših treh izvedbah te lekcije (dveh izvedbah skripta in eni izvedbi zvezka) | Preskočite korak z `--skip-tool`ali spremenite `ask_with_tool` tako, da odgovori na vsak klic: en `ToolResultItem` za vsak ID klica, vsi v isti nadaljnji zahtevi |

## Razlike med platformami

Foundry Local podpira Windows, macOS (z Applovim čipom) in Linux, kot piše v Microsoftovi dokumentaciji. **To lekcijo smo izvedli na prenosniku z operacijskim sistemom Windows 11 x64, pri čemer je model deloval na procesorju.** Prenosnik ima tudi grafične procesorje (GPU-je) in nevronsko procesno enoto (NPU), vendar jih nismo uporabili. Lekcije nismo izvedli v sistemih macOS ali Linux, zato ne moremo povedati, ali se tam namesti zaklenjeni SDK oziroma ali sta v vašem katalogu na voljo isti vzdevek in različica za procesor. Zaženite `--list` in preverite, kaj ponuja vaš računalnik. Če vzdevka ni, se skript ustavi z jasnim sporočilom in ne prenese ničesar.

Lekcija zahteva **različico za procesor** modela namenoma, da bi vsak učenec izvedel enako vrsto postopka. Katalog lahko ponuja tudi različice za GPU in NPU. Nismo jih preizkusili; lahko so hitrejše ali pa delujejo drugače. Ukazi za ustvarjanje in aktiviranje navideznega okolja se v sistemih Windows in macOS ali Linux razlikujejo (glejte razdelek Namestitev), privzeta mapa za prenesene modele pa je odvisna od vašega sistema, zato dodajte `--cache-dir` če skript ne najde modela, ki ste ga že prenesli.

## Kaj smo preizkusili in česa nismo

| Kaj | Kako | Stanje |
|---|---|---|
| Ocenjevalnik, orodje za iskanje, preverjanje argumentov, normalizacija odgovorov, odločitve o soglasju | 62 enotskih testov z navideznim modelom, brez SDK-ja in modela: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Izvedeno |
| Isti 62 enotskih testov na drugih različicah v razponu | Isti ukaz v sistemu Windows 11 x64 s Pythonom 3.11.18, 3.12.16, 3.14.10 in 3.15.2, v okoljih brez SDK-ja (testi ga ne potrebujejo) | Izvedeno |
| Namestitev SDK-ja v Python 3.14 | V novem navideznem okolju s Pythonom 3.14.10 je `pip install -r requirements.txt` namestil `foundry-local-sdk` 2.4.1 in `onnxruntime` 1.31.0, uvoz obeh pa je uspel. Tudi tam je bilo 62 testov uspešnih. Noben model ni bil naložen | Izvedeno (preizkus delovanja) |
| Dopolnjevanje klepeta, označevanje 20 vprašanj in izmenjava zahtev ter odgovorov z orodjem z uporabo pravega modela | Skript, Windows 11 x64, procesor, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (dve izvedbi, ena s spremenjenim pozivom) | Izvedeno |
| Zvezek | Enkratni zagon od začetka do konca v svežem jedru, ko je model že v računalniku | Izvedeno |
| Veja za soglasje | Skript v računalniku, v privzeti mapi SDK-ja ni bilo modela | Izvedeno |
| Sporočila za preskok | Neobstoječi vzdevek (Python 3.13.14) in Python 3.15.2 (suhi zagon ukaza pip in skript brez SDK-ja) | Izvedeno |
| Sam prenos | | **Ni izvedeno** (model je bil že v računalniku) |
| Skript z resničnim modelom v Pythonu 3.11, 3.12 in 3.14 ter namestitev SDK-ja v različici 3.11 in 3.12 | | **Ni izvedeno** |
| različice za macOS, Linux, GPU in NPU | | **Ni izvedeno** |
| Kateri koli model, razen `qwen2.5-0.5b`; modelu prepustiti, da sam izbere orodje | | **Ni izvedeno** |
| Manjši preizkus orodja z različicama SDK 2.4.1 in 2.5.0, ki ni del te mape | Eno vremensko orodje, nato druga zahteva, ki pošlje rezultat nazaj: Windows 11 x64, procesor, Python 3.13.14, `qwen2.5-0.5b` | Izvedeno |
| SDK 2.5.0 z lastnim skriptom te lekcije | | **Ni izvedeno** (glejte »Zakaj prav ta različica SDK-ja?«) |

## Kam naprej

Če želite namesto tega preizkusiti gostovani model, si oglejte dodatek [Microsoft Foundry](../X3-Foundry/README.md). Ta možnost zahteva naročnino na Azure in lahko povzroči stroške, vendar lekcija od nje ni odvisna. Če želite videti, kako lokalni model pretvori stavke v vektorje, preizkusite dodatek [za vdelave](../X4-Embeddings/README.md).

## Datoteke v tej mapi

| Datoteka | Kaj je to |
|---|---|
| `README.md` | Ta lekcija |
| `X2-FoundryLocal.ipynb` | Zvezek z shranjenim izpisom ene dejanske izvedbe |
| `foundry_local_labeller.py` | Pomožna koda in skript ukazne vrstice: ocenjevalnik, orodje za iskanje in prilagojevalnik Foundry Local |
| `support_questions.json` | 20 izmišljenih vprašanj z referenčnimi oznakami |
| `requirements.txt` | Zaklenjeni SDK |
| `tests/test_scorer.py` | Enotski testi brez povezave |

## Viri

* [Kaj je Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Uvod v Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Referenca SDK-ja Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Referenca CLI-ja Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (orodje ukazne vrstice je v predogledni različici)
* [Foundry Local na GitHubu](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->