# Rulați un model lingvistic mic pe propriul computer cu Foundry Local

Bun venit! Această activitate suplimentară opțională vă arată cum să rulați un **model lingvistic** (un program care citește și scrie text) în întregime **pe propriul computer**. Parcurgerea lecției nu necesită cont, cheie sau plată, iar niciun model nu este descărcat până când nu vă dați acordul.

Veți da modelului două sarcini mici. Mai întâi, acesta sortează 20 de întrebări fictive despre asistența pentru curs în cinci categorii, iar apoi îi veți **evalua** răspunsurile folosind reguli Python simple. Apoi, răspunde la o întrebare apelând o funcție mică de căutare, doar pentru citire (un **instrument**) care indică lecția în care este tratat un subiect. Un model foarte mic face multe greșeli, iar acesta este scopul lecției: veți măsura greșelile, veți citi câteva dintre ele și veți decide câtă încredere puteți avea în model.

Niciuna dintre celelalte lecții nu depinde de aceasta, așa că o puteți omite acum și puteți reveni la ea oricând doriți.

## Ce veți învăța

* Ce este Foundry Local și cum să rulați un model cu SDK-ul său Python
* Cum să vedeți informațiile despre un model (dimensiunea, licența, dispozitivul) *înainte* de a accepta descărcarea
* Cum să trimiteți un mesaj de chat și să citiți răspunsul, numărul de tokenuri și durata
* Cum să evaluați un model pe 20 de întrebări etichetate și de ce un scor are nevoie de un *numitor* („6 din 20”, nu doar un procent)
* Cum să examinați manual un răspuns greșit și să decideți dacă este o eroare a modelului, o etichetă discutabilă sau o problemă a metodei de evaluare
* Cum poate un model să apeleze un instrument în siguranță: verificați argumentele, executați o funcție doar pentru citire și trimiteți rezultatul înapoi

## Ce este Foundry Local?

**Foundry Local** este un mediu de execuție Microsoft pentru rularea modelelor AI pe propriul dispozitiv. Oferă un **SDK** (kit de dezvoltare software: un pachet care permite codului să îl folosească), un catalog de modele pregătite pentru computere obișnuite și utilizarea automată a componentelor hardware, cu procesorul ca opțiune de rezervă. Fiecare model poate avea mai multe *variante*. O variantă este o versiune a unui model pentru un anumit tip de hardware: procesorul (CPU)placa grafică (GPU) sau unitatea de procesare neuronală (NPU). În această lecție se solicită întotdeauna varianta CPU, astfel încât toți cursanții să obțină același tip de rulare.

Cu SDK-ul, modelul rulează **în interiorul propriului program Python**, deci nu trebuie să porniți un server separat. Foundry Local are și un instrument de linie de comandă (încă în previzualizare) și un server web local opțional. Lecția nu le folosește.

Este privat? Documentația Microsoft afirmă că solicitările și răspunsurile sunt procesate pe dispozitiv și că Foundry Local poate folosi în continuare rețeaua pentru a descărca modele și componente, precum și pentru diagnosticare opțională. Nu este nevoie de un abonament Azure. Rularea locală păstrează textul pe computer, dar nu garantează că modelul este corect sau inofensiv, așa că citiți secțiunea Utilizare responsabilă înainte de a folosi un model pentru ceva real.

Câțiva termeni folosiți în această lecție:

| Termen | Ce înseamnă aici |
|---|---|
| model | fișierul mare cu numere care transformă textul în răspuns |
| alias | numele scurt al unui model din catalog, de exemplu `qwen2.5-0.5b` (cei `0.5b` înseamnă aproximativ jumătate de miliard de numere ajustabile, foarte puține în comparație cu modelele din spatele serviciilor de chat găzduite) |
| token | o mică bucată de text, aproximativ un cuvânt scurt sau o parte dintr-un cuvânt |
| etichetă de referință | răspunsul pe care l-am stabilit ca fiind corect *înainte ca* vreun model să vadă întrebarea |
| numitor | totalul la care se raportează un scor: în „6 din 20”, numitorul este 20 |
| instrument | o funcție obișnuită pe care modelul o poate *solicita* codului să o execute |

## Înainte de a începe

| De ce aveți nevoie | Detalii |
|---|---|
| Python | 3.11–3.14, intervalul declarat de SDK-ul fixat. Am rulat lecția cu modelul real pe Python 3.13.14 și testele unitare pe fiecare versiune din interval (consultați [Ce am testat și ce nu am testat](#what-we-tested-and-what-we-did-not)) |
| Spațiu pe disc | aproximativ 300 MB pentru pachetele Python, plus 822 MB pentru modelul testat, după ce acceptați descărcarea |
| Memorie | în rulările noastre, scriptul a folosit maximum aproximativ 1,6 GB |
| Durată | rezervați câteva minute. În rulările noastre, SDK-ul a avut nevoie de 20–36 de secunde pentru pornire, iar lecția completă a durat 97 de secunde (cea mai rapidă rulare a scriptului nostru) până la 213 secunde (rularea notebookului) pe un computer ocupat |
| Cont, cheie sau plată | niciunul |
| Testat pe | un laptop cu Windows 11 x64, cu modelul rulat pe CPU (consultați Diferențe între platforme) |

Dacă nu ați configurat încă Python pentru curs, începeți cu [Cum se rulează codul](../../0-course-setup/how-to-run.md).

## Instalare

Deschideți un terminal în acest folder (`lessons/X-Extras/X2-FoundryLocal`) și creați un **mediu virtual**. Acesta este un folder privat pentru pachete, astfel încât lecția să nu modifice celelalte medii Python.

Pe Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

Pe macOS sau Linux (am testat doar comenzile pentru Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` trebuie să afișeze o versiune între 3.11 și 3.14. Dacă folosiți în schimb mediul conda al cursului, rulați `python --version` mai întâi acolo, deoarece acest SDK nu se instalează pe versiuni mai vechi sau mai noi. `pip install -r requirements.txt` apoi instalează SDK-ul și dependențele sale, singurul pas de instalare. Nu trebuie să instalați instrumentul Foundry Local pentru linia de comandă.

Scriptul nu mai are nevoie de nimic. Pentru a rula **notebookul** dintr-un mediu virtual nou, mediul respectiv are nevoie și de un nucleu pentru notebook: rulați `pip install ipykernel` acolo (noi am rulat notebookul cu `ipykernel` 7.4.0)sau folosiți mediul conda al cursului, care îl include deja.

### De ce această versiune exactă a SDK-ului?

`requirements.txt` conține o singură linie: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** fixează intenționat o anumită versiune. Am ales cea mai nouă versiune care a trecut verificările noastre, nu cea mai nouă versiune existentă: la 2026-12-11, 2.5.0 era cea mai nouă versiune din indexul de pachete pe care l-am folosit. Într-un test mic al instrumentului, care nu face parte din acest folder (un instrument meteo, urmat de o a doua solicitare care trimite înapoi rezultatul instrumentului), versiunea 2.4.1 a folosit rezultatul în răspuns, dar versiunea 2.5.0 a făcut același apel de instrument și apoi a răspuns „Îmi pare rău, dar nu pot ajuta cu această solicitare.” Am rulat testul respectiv cu versiunile 2.4.1 și 2.5.0 la 2026-12-11. Verificările anterioare cu versiunile 2.2.1, 2.3.0, 2.3.1 și 2.4.0 au dat și ele un răspuns corect, dar nu le-am repetat. Chatul obișnuit a funcționat cu versiunea 2.5.0. Testul a folosit un singur model foarte mic, deci nu putem spune dacă sunt afectate și modelele mai mari și nu am rulat scriptul propriu al acestei lecții cu versiunea 2.5.0. Fixăm versiunea 2.4.1. Dacă doriți să folosiți ulterior un SDK mai nou, rulați din nou testele unitare și pasul cu instrumentul înainte de a avea încredere în el.
* **`; python_version < "3.15"`** este un *marcaj*. Îi spune lui pip să folosească această linie doar în versiunile Python anterioare lui 3.15, deoarece metadatele SDK-ului declară că acesta acceptă Python 3.11–3.14. În Python 3.15, pip afișează `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` și nu instalează nimic, iar apoi scriptul se oprește cu un mesaj clar (consultați Depanare).
* Pachetul se numește **`foundry-local-sdk`**. Un pachet numit `foundry-local` (fără `-sdk`) nu este acest SDK, așa că nu îl instalați.

### Verificați instalarea (Nu se descarcă niciun model)

```powershell
python foundry_local_labeller.py --list
```

Aceasta pornește Foundry Local, afișează modelele pe care le poate folosi lecția și nu descarcă niciun model. În rulările noastre, prima pornire a durat 20–36 de secunde. Lista este limitată intenționat: licența modelului trebuie să fie declarată ca `apache-2.0` sau `mit`, trebuie să aibă o variantă CPU și să fie un model text pentru chat sau programare.

*Exemplu de rulare la 2026-12-11, pe un laptop cu Windows 11 x64, Python 3.13.14 și SDK 2.4.1 (fragment: trei linii din rezultatul real al comenzii `--list` , cu celelalte rânduri omise):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Fiecare rând afișează aliasul, dimensiunea descărcării, dacă SDK-ul a găsit modelul în folderul în care l-a căutat (`downloaded`)și dacă, potrivit catalogului, modelul acceptă apelarea instrumentelor. Ultimul răspuns reprezintă afirmația editorului, nu o dovadă, așa că lecția o verifică printr-o interacțiune reală dus-întors în secțiunea „Lăsați modelul să apeleze un instrument”. Am testat doar `qwen2.5-0.5b`. Celelalte rânduri sunt incluse pentru a vedea ce oferă catalogul dumneavoastră.

Aici `downloaded=no` a fost afișat chiar dacă modelul era deja pe computer, deoarece nu îi spuseserăm scriptului unde se aflau modelele. Secțiunile „Verificați înainte de a descărca” și „Depanare” explică de ce.

## Verificați înainte de a descărca

Un model este un fișier mare, așa că o lecție nu ar trebui să îl descarce pe ascuns. Lecția aceasta nu o face niciodată. Dacă modelul lipsește, scriptul afișează mai întâi informațiile și se oprește; îl descarcă numai dacă adăugați `--consent-download` (în notebook, dacă schimbați `I_CONSENT_TO_DOWNLOAD` în `True`).

| Situație | Ce se întâmplă |
|---|---|
| Modelul este deja pe computer | Nu este nimic de descărcat, iar lecția continuă |
| Modelul lipsește și nu v-ați dat acordul | Scriptul afișează informațiile, spune că nu s-a descărcat nimic și se oprește cu codul de ieșire 2 |
| Modelul lipsește și ați adăugat `--consent-download` | Scriptul îl descarcă, afișând câte o linie la fiecare 10 procente, apoi continuă |

Informațiile sunt aliasul, varianta exactă, dispozitivul, dimensiunea descărcării, licența și folderul în care ar fi stocate fișierele. Iată ce am observat pe un computer pe care folderul implicit de modele al SDK-ului era gol:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Exemplu de rulare la 2026-12-11, pe un laptop cu Windows 11 x64, Python 3.13.14 și SDK 2.4.1, aliasul qwen2.5-0.5b (rezultat real, cod de ieșire 2, nu s-a descărcat nimic):*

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

Citiți aceste informații înainte de a vă da acordul. Verificați dacă aveți suficient spațiu pe disc și dacă sunteți de acord să folosiți conexiunea la internet, apoi citiți licența modelului. Licența afișată este cea declarată de editor, așa că citiți licența propriu-zisă înainte de a construi ceva pe baza modelului. Pentru a vă da acordul:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Nu am rulat descărcarea propriu-zisă, deoarece modelul era deja pe computerul folosit, așa că nu există un rezultat real al descărcării pe care să îl putem afișa. Logica deciziei este acoperită de testele unitare, care folosesc un model fictiv.

Dacă ați descărcat deja modele cu instrumentul Foundry Local pentru linia de comandă, SDK-ul poate căuta într-un folder diferit de cel folosit de instrument. Așa s-a întâmplat pe computerul nostru: SDK-ul a indicat `cached: False` până când am adăugat `--cache-dir <folder with your downloaded models>`. Instrumentul pentru linia de comandă afișează folderul său cu `foundry cache location` .

## ✍️ Exemplu: [Etichetarea întrebărilor și apelarea unui instrument cu Foundry Local](X2-FoundryLocal.ipynb)

Deschideți notebookul [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) și executați celulele una câte una. Selectați nucleul (mediul Python) în care ați rulat `pip install -r requirements.txt`. Notebookul explică fiecare pas pe măsură ce îl parcurgeți și include rezultatul salvat al unei rulări reale, astfel încât să vă puteți compara rezultatele. Nu se descarcă niciun model decât dacă schimbați `I_CONSENT_TO_DOWNLOAD`.

Preferiți un terminal? Rulați aceeași lecție ca script din acest folder:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Opțiune | Ce face |
|---|---|
| `--alias` | Aliasul modelului de utilizat. Este obligatoriu și nu are o valoare implicită. `qwen2.5-0.5b` este aliasul pe care l-am *testat*, nu este o recomandare |
| `--list` | Afișează modelele pe care le poate folosi lecția, apoi se oprește |
| `--cache-dir` | Folderul în care sunt păstrate modelele descărcate. Omiteți-l pentru a folosi folderul implicit al SDK-ului |
| `--consent-download` | Acceptă descărcarea modelului dacă acesta lipsește |
| `--system-prompt-file` | Folosește propriul prompt de sistem, dintr-un fișier text, în locul celui încorporat |
| `--limit N` | Folosește doar primele N întrebări. Scorul folosește atunci N drept numitor |
| `--skip-tool` | Omite interacțiunea dus-întors cu instrumentul |
| `--results-json` | Scrie răspunsurile brute, duratele și scorul într-un fișier JSON |
| `--questions` | Folosește un alt fișier de întrebări etichetate |

Scriptul se încheie cu codul 0 dacă s-a terminat, cu 1 dacă ceva nu a funcționat și cu 2 dacă a omis ceva (de exemplu, un alias care nu se află în catalog sau un model care nu este descărcat și pentru care nu s-a acordat consimțământul).

`qwen2.5-0.5b` este un model foarte mic dintr-o familie mai veche. Un model mic mai nou s-ar putea descurca mai bine, dar nu am testat niciun alt model, iar fiecare model nou ar necesita propria decizie de descărcare și propriile verificări.

Rezultatele de mai jos provin din rulările scriptului și ale notebookului nostru. Sunt toate reale și niciunul nu a fost modificat, cu excepția cazurilor în care un bloc spune „extras”.

> **Exemplu de rulare din 2026-12-11, laptop cu Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB de memorie; modelul a rulat pe CPU; computerul era partajat cu alte programe și ocupat în acel moment), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Modelul era deja pe acest computer, iar noi l-am indicat `--cache-dir` acolo. Duratele tale vor fi diferite.

## O singură completare de chat

O **completare de chat** constă într-o întrebare și un răspuns. Scriptul încarcă modelul în memorie (9,2 secunde în rularea din notebook) și îi cere să explice un perceptron într-o singură propoziție, limitând răspunsul la 80 de tokenuri, astfel încât un computer lent să nu aștepte un eseu lung.

*Exemplu de rulare din 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (rulare a scriptului, extras):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Ce trebuie observat:

* Răspunsul se întrerupe la mijlocul unei propoziții. `finish: length` arată că limita noastră de 80 de tokenuri l-a oprit, nu modelul. `finish: stop` ar însemna că modelul s-a oprit de la sine.
* Am cerut *o* propoziție, dar am primit mai multe. Modelele mici ignoră adesea instrucțiunile privind lungimea.
* Fluența nu înseamnă corectitudine. „Clasificare binară” înseamnă două clase, dar răspunsul spune „două sau mai multe grupuri”. Un text cursiv poate ascunde o greșeală, de aceea restul lecției evaluează răspunsurile în loc să se încreadă în felul în care sună.
* Temperatura este 0, ceea ce înseamnă că modelul alege întotdeauna următorul token cel mai probabil, așa că aceeași întrebare ar trebui să dea același răspuns. Astfel, rezultatele sunt *reproductibile*. Dar asta nu le face corecte.

## Etichetează întrebările și evaluează răspunsurile

`support_questions.json` conține 20 de **inventate** întrebări pe care un cursant le-ar putea trimite acestui curs, fără date reale despre cursanți. Fiecare are o etichetă de referință. Există cinci etichete (`setup`, `notebook`, `concept`, `ethics` și `other`) și câte patru întrebări pentru fiecare etichetă. Un program care ar ghici întotdeauna aceeași *aceeași* etichetă ar nimeri 4 din 20, la fel ca ghicitul aleatoriu în medie: (una din cinci). Acesta este scorul pe care modelul trebuie să-l depășească pentru a demonstra că face ceva util.

Solicitarea de **sistem** este instrucțiunea pe care modelul o citește înaintea fiecărei întrebări. Iată instrucțiunea încorporată:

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

Fiecare întrebare este trimisă modelului ca `Question: <the question>` urmată de `Label:`, într-o sesiune de chat nouă, astfel încât o întrebare să nu o vadă niciodată pe alta. Fiecare răspuns este limitat la 16 tokenuri.

Modelele nu răspund întotdeauna cu un singur cuvânt clar, așa că evaluatorul este strict și simplu. `normalise_answer` elimină spațiile de la ambele capete, transformă răspunsul în litere mici și păstrează prima secvență de **litere**. Astfel, `Setup.` și `**Setup**` devin `setup`, iar `I think this is about ethics` devine `i`, ceea ce nu este o etichetă. Un răspuns gol sau care nu este una dintre cele cinci etichete este considerat **nevalid**. Este greșit și tot intră în totalul de 20. Poți să nu fii de acord cu această regulă. Este o regulă pe care *noi* am stabilit-o, iar o regulă diferită ar da un scor diferit.

`score_labels` compară răspunsurile normalizate cu etichetele de referință. Returnează numărul de răspunsuri corecte, totalul (numitorul), numărul de răspunsuri nevalide și un **tabel de confuzie**: cu câte un rând pentru fiecare etichetă de referință și câte o coloană pentru fiecare răspuns, astfel încât răspunsurile corecte să se afle pe diagonală. Nu afișează niciun procent, deoarece un procent calculat pe baza a 20 de întrebări pare mai exact decât este în realitate.

*Exemplu de rulare din 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (rulare a scriptului cu solicitarea încorporată, extras):*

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

Cum se interpretează:

* Modelul a nimerit **6 din 20** răspunsuri, față de 4 din 20 dacă ar ghici mereu aceeași etichetă. Două răspunsuri în plus nu reprezintă **o** dovadă că este un clasificator bun, iar cu numai 20 de întrebări, unul sau două răspunsuri pot schimba rezultatul.
* Modelul nu a răspuns **niciodată** cu `concept` sau `other`. A răspuns cu `notebook` de 8 ori și cu `ethics` de 7 ori, deci 15 dintre cele 20 de răspunsuri au folosit doar aceste două cuvinte.
* 3 dintre cele 20 de răspunsuri au fost **nevalide**: `activation`, `convolutions` și `language` sunt cuvinte preluate din întrebare, nu etichete.
* Răspunsurile sunt scurte (37 de tokenuri în răspuns pentru toate cele 20 de întrebări), dar instrucțiunile și întrebarea sunt retrimise la fiecare apel. De aici provin cele 2636 de tokenuri din solicitări.
* Duratele sunt măsurate pe un computer ocupat și partajat. Aceleași 20 de întrebări au durat 70,21 secunde în această rulare a scriptului și 84,74 secunde în rularea din notebook, care a dat și aceleași 20 de răspunsuri brute.

### O relatare sinceră despre o modificare a solicitării

După prima rulare, am încercat **o** modificare a solicitării: ultima linie, `Reply with the label only: one lowercase word and nothing else.`, a devenit `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Iată toate rulările pe care le-am făcut:

| Rulare (script sau notebook) | Solicitare | Corecte | Nevalide | Durata pentru 20 de apeluri |
|---|---|---|---|---|
| Script | Încorporată | 6 din 20 | 3 din 20 | 70,21 s |
| Notebook | Încorporată | 6 din 20 | 3 din 20 | 84,74 s |
| Script | Ultima linie modificată | 7 din 20 | 4 din 20 | 47,83 s |

* Linia modificată a schimbat **15 dintre cele 20 de răspunsuri** (doar 5 au rămas la fel după normalizare), dar scorul a crescut cu o întrebare (de la 6 la 7 din 20) iar numărul răspunsurilor nevalide a crescut de la 3 la 4. O modificare care schimbă scorul cu un răspuns din 20 este zgomot, nu progres.
* Punctul slab al modelului s-a schimbat. Cu solicitarea încorporată, nu a răspuns niciodată cu `concept` sau `other`. Cu linia modificată, nu a răspuns niciodată cu `setup` sau `notebook`.
* Am modificat solicitarea *după* ce am citit greșelile modelului la aceleași 20 de întrebări, așa că scorul de 7 din 20 nu este **o estimare corectă** a modului în care s-ar descurca solicitarea modificată la întrebări noi. Întrebările și solicitarea au fost scrise și de aceiași autori. Privește toate aceste cifre ca pe un exercițiu de clasă, nu ca pe un test de referință.

## Analizează manual o greșeală

Un scor nu arată *de ce* a fost greșit un răspuns, așa că scriptul încheie etichetarea cu o listă a tuturor întrebărilor pe care nu le-a considerat corecte (14 din 20 în rularea de mai sus), împreună cu răspunsul brut. Sarcina ta este să citești singur câteva dintre ele. Iată o analiză pas cu pas.

*Exemplu de rulare din 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (rulare a scriptului, extras: 2 dintre cele 14 intrări):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Analiza detaliată a q17**

1. **Citește întrebarea.** Aceasta numește un anumit notebook de lecție și o celulă din acesta. Solicitarea spune că `notebook` înseamnă „o problemă sau o întrebare despre rularea unui anumit notebook de lecție”, deci eticheta de referință este conformă cu solicitarea.
2. **Citește celelalte definiții din solicitare.** `setup` înseamnă „instalarea sau configurarea software-ului, a mediilor, a nucleelor, a hardware-ului sau a spațiilor de lucru în cloud”. Sunt enumerate *nucleele*, iar un nucleu care tot repornește în timp ce încarcă imagini poate avea o problemă de memorie, ceea ce ține de hardware. Solicitarea indică ambele variante.
3. **Formulează un verdict.** Aceasta este o **etichetă de referință discutabilă** în combinație cu definiții de etichete care se suprapun. Nu este o greșeală clară a modelului: un al doilea cititor ar putea alege în mod rezonabil `setup`.
4. **Decide ce să faci.** Păstrează eticheta de referință așa cum este. Modificarea unei etichete după ce vezi răspunsul modelului ar crește scorul dintr-un motiv greșit. Dacă vrei să modifici o etichetă sau o definiție, fă-o *înaintea* unei rulări, apoi evaluează din nou toate cele 20 de întrebări.

**Nu toate greșelile sunt ca aceasta.** Citește q03: „Care este diferența dintre supraînvățare și subînvățare?”, care a primit răspunsul `ethics`. Nicio interpretare a acelei întrebări nu face ca `ethics` să fie corect, așa că aceea este o simplă greșeală a modelului. Clasificarea greșelilor după tip îți spune mai multe decât scorul singur. Iar dacă eticheta de referință pentru q17 ar fi `setup`, prima rulare ar obține 7 din 20 în loc de 6: o singură etichetă discutabilă poate modifica scorul cu o întrebare întreagă, ceea ce arată cât de puține informații oferă 20 de întrebări.

## Lasă modelul să apeleze un instrument

Un **instrument** (numit și *apel de funcție*) este o funcție Python obișnuită pe care modelul îi poate cere codului tău să o execute. Modelul nu execută niciodată nimic de unul singur: scrie numele unui instrument și câteva argumente, iar **codul tău decide** dacă să-l execute. Instrumentul din această lecție este `lookup_lesson(topic)`. Este conceput să fie mic și sigur: citește doar un tabel scris în interiorul `foundry_local_labeller.py`, nu deschide fișiere, nu folosește rețeaua și returnează titlul și calea unei lecții sau un `error`.

Schimbul are patru pași:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Nu avea niciodată încredere în argumentele primite de la un model.** Acestea sosesc ca text, iar textul poate fi gol, prea lung, de tip greșit sau nici măcar JSON. `run_tool_call` verifică numele instrumentului și argumentele *înainte ca* căutarea să aibă loc: exact o cheie, `topic`, care conține un șir de 1–60 de caractere. Aceste apeluri au fost inventate de noi (nu sunt rezultatul modelului):

*Exemplu de rulare din 2026-12-11, SDK 2.4.1 (rulare din notebook; acest bloc nu implică niciun model):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Acum, schimbul real cu modelul. Noi *forțăm* primul pas cu `ToolChoice.REQUIRED`, astfel încât demonstrația să afișeze întotdeauna un apel de instrument.

*Exemplu de rulare din 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (rulare a scriptului):*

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

Ce trebuie observat:

* **Schimbul a funcționat.** Modelul a scris `{"topic":"perceptron"}`, codul nostru l-a verificat, a efectuat căutarea și a trimis rezultatul înapoi. Deoarece am forțat primul pas, această rulare nu ne spune dacă modelul ar fi ales singur să folosească instrumentul. Nu am testat asta.
* **Compară textul final cu rezultatul instrumentului.** Prima propoziție corespunde titlului `Perceptron` și dosarului `lessons/3-NeuralNetworks/03-Perceptron/` (modelul a omis numele fișierului `README.md`). A doua propoziție nu **a** provenit de la instrument, care a returnat doar un titlu și o cale. A adăugat-o modelul și spune foarte puțin. Rezultatul unui instrument poate susține o parte dintr-un răspuns fără să-l susțină în întregime.
* **`True` de pe ultima linie este o verificare slabă.** Spune doar că răspunsul menționează dosarul sau calea lecției. Nu spune că fiecare afirmație din răspuns este susținută.

## Exerciții

Fiecare exercițiu folosește doar notebookul, scriptul și acest dosar și nu necesită descărcări suplimentare.

1. **Analizează manual o greșeală.** Alege o întrebare din lista ta de greșeli, alta decât *q17* . Notează întrebarea, eticheta de referință, răspunsul brut și verdictul tău: *greșeală a modelului*, *etichetă de referință discutabilă*, *evaluator prea strict* sau *solicitare neclară*. Dacă alegi „etichetă de referință discutabilă”, spune ce etichetă ai alege și de ce. Un șablon:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Depășește reperul de bază?** Compară scorul modelului cu scorul de 4 din 20 obținut prin „ghicirea permanentă a unei singure etichete”. Cu doar 20 de întrebări, este diferența suficient de mare ca să însemne ceva? Ce ar trebui să afli?
3. **Modifică promptul, apoi verifică în mod echitabil.** Copiază promptul de sistem în propriul fișier text, modifică formularea și rulează scriptul cu `--system-prompt-file`. Notează fiecare formulare pe care o încerci. Dacă ajustezi formularea în timp ce analizezi aceste 20 de întrebări, noul scor nu mai este o estimare echitabilă. Scrie 5–10 **noi** întrebări cu etichetele corecte *înainte să* le rulezi și raportează ambele scoruri împreună cu numitorii lor.
4. **Învață instrumentul un cuvânt nou.** Instrumentul nu cunoaște încă cuvântul „neuron”, așa că `lookup_lesson("neuron")` returnează o eroare. În `foundry_local_labeller.py`, adaugă `"neuron"` la cuvintele-cheie ale intrării Perceptron din `LESSONS` tabel, apelează `lookup_lesson("neuron")` și verifică dacă acum returnează lecția despre Perceptron. Apoi rulează testele unitare din acest dosar: `python -m unittest discover -s tests`. Nu au nevoie de SDK sau de un model. În final, modifică-ți cuvântul-cheie `"Neuron"` astfel încât să înceapă cu majusculă și rulează din nou testele. Ce test eșuează și de ce eșuează și căutarea? (Indiciu: căutarea transformă subiectul în litere mici înainte de a-l compara.)

## Utilizare responsabilă

* **Un model cu jumătate de miliard de parametri nu este un clasificator bun.** Scorul de mai sus este o dovadă în acest sens. Este, de asemenea, un scor obținut pe 20 de întrebări inventate, scrise de aceiași autori ca promptul, așa că tratează-l ca pe un exercițiu pentru clasă, nu ca pe un etalon. Nu folosi un model de acest fel pentru a lua decizii despre persoane reale, inclusiv pe baza mesajelor unor cursanți reali.
* **Verifică ce spune modelul, chiar și după apelarea unui instrument.** Textul final din „Lasă modelul să apeleze un instrument” conține o afirmație pe care instrumentul nu a returnat-o niciodată. Compară răspunsul cu rezultatul instrumentului înainte de a-l repeta.
* **Folosește date inventate sau obținute cu consimțământ.** Nu introduce în model mesaje ale cursanților reali, date personale sau informații confidențiale decât dacă ai dreptul să faci asta și știi unde ajung textele. Rularea locală păstrează *modelul* pe computerul tău. Lecția îi spune SDK-ului să nu trimită telemetrie neesențială, dar nu am inspectat traficul de rețea, așa că nu putem garanta că nimic nu părăsește computerul. Descărcarea unui model folosește totuși rețeaua.
* **Protejează instrumentele.** Validează ce trimite modelul, expune doar ce este necesar, păstrează instrumentele doar pentru citire dacă nu aprobă o persoană și înregistrează ce s-a rulat. `lookup_lesson` citește un tabel fix și nimic altceva.
* **Verifică licența.** Lecția acceptă doar modele ale căror metadate indică `apache-2.0` sau `mit`. Metadatele reprezintă afirmația editorului, așa că citește licența oricărui model înainte de a-l folosi ca bază.
* **Spune ce ai măsurat.** Raportează întotdeauna scorul împreună cu numitorul, modelul, versiunea SDK-ului și promptul și precizează dacă ai modificat promptul după ce ai văzut erorile.

## Depanare

Tot ce urmează este normal când încerci ceva nou și nimic de aici nu înseamnă că ai făcut o greșeală.

| Ce observi | De ce se întâmplă | Ce trebuie să faci |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Sau pip afișează `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Versiunea ta de Python este mai nouă decât intervalul acceptat de SDK | Creează un mediu virtual nou cu Python 3.11–3.14 și instalează din nou |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK-ul lipsește din mediul în care rulează codul. Într-un notebook, acesta este mediul kernelului, nu cel al terminalului | Instalează cerințele în acel mediu și repornește kernelul |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Aliasul este scris greșit sau catalogul tău nu îl conține | Rulează `--list` și copiază un alias din rezultat. Nu s-a descărcat niciun model |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Acesta este pasul de consimțământ, nu o eroare | Acceptă cu `--consent-download`, sau citește rândul următor |
| `cached: False` sau `downloaded=no`, dar modelul a fost deja descărcat | SDK-ul a căutat într-un alt dosar decât cel în care se află modelul | Adaugă `--cache-dir <folder with your downloaded models>` (în notebook, setează `CACHE_DIR`) |
| Ai modificat `CACHE_DIR` în notebook, dar nu s-a schimbat nimic | SDK-ul rulează deja în acest kernel și păstrează prima setare | Repornește kernelul și rulează din nou celulele de la început |
| Prima pornire durează mult sau rularea completă ia câteva minute | În testele noastre, pornirea SDK-ului a durat între 20 și 36 de secunde, iar pe un computer ocupat durează mai mult | Așteaptă și închide programele de care nu ai nevoie. În testele noastre, scriptul a folosit aproximativ 1,6 GB de memorie în punctul de consum maxim |
| Un răspuns se oprește la mijlocul unei propoziții și afișează `finish: length` | Limita de tokenuri a întrerupt răspunsul | Mărește `max_output_tokens`, sau acceptă răspunsul, așa cum face intenționat etapa de etichetare |
| Scorurile tale diferă de exemplele de aici | O altă versiune a SDK-ului, alte fișiere de model, alt hardware sau alt prompt produc răspunsuri diferite | Compară valorile *împreună cu numitorii lor*, și compară tipurile de greșeli, nu scorul exact |
| După ce actualizezi singur SDK-ul, pasul instrumentului răspunde „Îmi pare rău, dar nu pot ajuta cu această solicitare.” | Asta am observat cu SDK 2.5.0 într-un test restrâns al instrumentului (vezi „De ce această versiune exactă a SDK-ului?”) | Revino la versiunea fixată sau rulează din nou pasul instrumentului și testele unitare înainte de a avea încredere în cea nouă |
| Pasul instrumentului se oprește cu o eroare care menționează `multi-call assistant turn` (scriptul afișează `FAILED: FoundryLocalException: ...`) | Modelul a solicitat două apeluri de instrument într-un singur răspuns, dar `ask_with_tool` returnează un rezultat doar pentru primul apel, iar SDK-ul așteaptă un rezultat pentru fiecare apel. Nu am întâlnit acest lucru în cele trei rulări ale acestei lecții (două rulări ale scriptului și una a notebookului) | Omite pasul cu `--skip-tool`, sau modifică `ask_with_tool` astfel încât să răspundă la fiecare apel: câte un `ToolResultItem` pentru fiecare ID de apel, toate în aceeași solicitare de urmărire |

## Diferențe între platforme

Conform documentației Microsoft, Foundry Local acceptă Windows, macOS (cu Apple silicon) și Linux. **Am rulat această lecție pe un laptop cu Windows 11 x64, cu modelul rulând pe CPU.** Laptopul are și procesoare grafice (GPU-uri) și o unitate de procesare neuronală (NPU), dar nu le-am folosit. Nu am rulat lecția pe macOS sau Linux, așa că nu putem spune dacă SDK-ul fixat se instalează acolo sau dacă în catalogul tău există același alias și aceeași variantă pentru CPU. Rulează `--list` pentru a vedea ce oferă computerul tău. Dacă lipsește un alias, scriptul se oprește cu un mesaj clar și nu descarcă nimic.

Lecția solicită în mod intenționat varianta **pentru CPU** a unui model, astfel încât fiecare cursant să obțină același tip de rulare. Un catalog poate oferi și variante pentru GPU și NPU. Nu le-am testat și este posibil să fie mai rapide sau să se comporte diferit. Comenzile pentru crearea și activarea unui mediu virtual diferă între Windows și macOS sau Linux (vezi Instalare), iar dosarul implicit pentru modelele descărcate depinde de sistemul tău, așa că adaugă `--cache-dir` dacă scriptul nu găsește un model pe care l-ai descărcat deja.

## Ce am testat și ce nu am testat

| Ce | Cum | Stare |
|---|---|---|
| Evaluatorul, instrumentul de căutare, verificările argumentelor, normalizarea răspunsurilor, deciziile privind consimțământul | 62 de teste unitare cu un model simulat, fără SDK și fără model: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Executat |
| Aceleași 62 de teste unitare pe celelalte versiuni din interval | Aceeași comandă pe Windows 11 x64 cu Python 3.11.18, 3.12.16, 3.14.10 și 3.15.2, în medii fără SDK (testele nu au nevoie de el) | Executat |
| Instalarea SDK-ului pe Python 3.14 | Într-un mediu virtual nou cu Python 3.14.10, `pip install -r requirements.txt` s-au instalat `foundry-local-sdk` 2.4.1 și `onnxruntime` 1.31.0, iar ambele s-au importat. Și acolo au trecut cele 62 de teste. Nu s-a încărcat niciun model | Executat (de verificare rapidă) |
| Completarea conversației, etichetarea a 20 de întrebări și ciclul complet al instrumentului cu modelul real | Scriptul, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (două rulări, una cu promptul modificat) | Executat |
| Notebookul | O rulare de sus până jos, într-un kernel nou, cu modelul deja pe computer | Executat |
| Ramura de consimțământ | Scriptul pe un computer în care dosarul implicit al SDK-ului nu conținea niciun model | Executat |
| Mesaje de omitere | Un alias care nu există (Python 3.13.14) și Python 3.15.2 (o simulare pip și scriptul, fără SDK) | Executat |
| Descărcarea propriu-zisă | | **Nu a fost rulat** (modelul era deja pe computer) |
| Scriptul cu un model real pe Python 3.11, 3.12 și 3.14, precum și instalarea SDK-ului pe 3.11 și 3.12 | | **Nu a fost rulat** |
| macOS, Linux, variantele GPU și NPU | | **Nu a fost rulat** |
| Orice model în afară de `qwen2.5-0.5b`; permiterea modelului să aleagă singur instrumentul | | **Nu a fost rulat** |
| Un test restrâns al instrumentului cu SDK 2.4.1 și 2.5.0, care nu face parte din acest dosar | Un instrument meteo, apoi o a doua solicitare care trimite rezultatul înapoi: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Executat |
| SDK 2.5.0 cu scriptul propriu al acestei lecții | | **Nu a fost rulat** (vezi „De ce această versiune exactă a SDK-ului?”) |

## Ce poți face în continuare

Dacă vrei să încerci în schimb un model găzduit, consultă [suplimentul Microsoft Foundry](../X3-Foundry/README.md). Această opțiune necesită un abonament Azure și poate costa bani, iar lecția nu depinde de ea. Pentru a vedea cum transformă un model local propozițiile în vectori, încearcă [suplimentul despre embeddings](../X4-Embeddings/README.md).

## Fișierele din acest dosar

| Fișier | Descriere |
|---|---|
| `README.md` | Această lecție |
| `X2-FoundryLocal.ipynb` | Notebookul, cu rezultatul unei rulări reale salvat în el |
| `foundry_local_labeller.py` | Codul ajutător și scriptul în linie de comandă: evaluatorul, instrumentul de căutare și adaptorul Foundry Local |
| `support_questions.json` | Cele 20 de întrebări inventate împreună cu etichetele corecte |
| `requirements.txt` | SDK-ul fixat |
| `tests/test_scorer.py` | Testele unitare offline |

## Referințe

* [Ce este Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Primii pași cu Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Referința SDK-ului Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Referința CLI-ului Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (instrumentul în linie de comandă este în previzualizare)
* [Foundry Local pe GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->