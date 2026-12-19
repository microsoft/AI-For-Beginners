# Executarea reproductibilă a notebookurilor

Acest program de execuție îi ajută pe colaboratori să arate ce celule din notebookuri au fost efectiv executate, folosind
revizia sursei și mediul Python utilizate. Salvează copii ale notebookurilor executate
și un raport JSON fără a înlocui notebookurile sursă.

O execuție reușită nu dovedește calitatea modelului. Analizați obiectivele de învățare,
metoda de evaluare și rezultatele măsurate, precum și raportul de execuție.
Folderele de traduceri sunt întotdeauna excluse.

## Pregătiți un mediu izolat

Folosiți versiunea Python acceptată de lecția pe care o analizați. Un mediu
virtual păstrează pachetele sale separate de cele ale altor lecții și de Python-ul
sistemului. Instalați mai întâi dependențele compatibile cu lecția, apoi instrumentele
harness-ului din acest folder.

De exemplu, din rădăcina depozitului, în PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Pentru instalări, folosiți sursa de pachete sau wrapperul de rutare aprobat de organizația dvs.
Nu includeți URL-uri interne ale fluxurilor de pachete sau acreditări în fișierele requirements.
Programul de execuție nu instalează pachete și nu descarcă în locul dvs. codul PR-ului.

Instrumentele harness-ului nu includ PyTorch, TensorFlow, seturi de date sau ponderi ale modelelor.
Folosiți un mediu separat pentru fiecare stivă de dependențe incompatibilă. Nu combinați
mediile lecțiilor TensorFlow și PyTorch doar pentru a rula toate suitele printr-o singură
comandă.

## Rulați un notebook complet

Mai întâi, analizați codul notebookului: executarea lui poate descărca date, crea fișiere în
directorul lecției și accesa mediul dvs. Programul de execuție nu este un sandbox.
Fiecare notebook primește un kernel nou, care folosește același executabil Python cu care este lansat
programul de execuție, indiferent de numele kernelului salvat în notebook.

Rădăcina sursei poate fi acest checkout sau un checkout separat al reviziei exacte a PR-ului
Alegeți un director nou pentru dovezi **în afara** acelui checkout:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Folosiți `--notebook` de mai multe ori pentru a rula mai multe notebookuri. Alternativ, selectați
o suită predefinită:

| Suită | Acoperirea sursei | PR asociat |
|---|---|---|
| `nlp` | Șapte notebookuri NLP PyTorch, inclusiv GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Introducere în Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Încorporări Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Aceste suite identifică căi, nu implementări aprobate sau îmbinate. Un notebook
care lipsește din checkout-ul selectat eșuează explicit, în loc să fie omis.
Indicați `--root` checkout-ul PR-ului analizat corespunzător atunci când testați o adăugare.
Păstrați scriptul harness-ului pe această ramură și rulați-l asupra acelei surse separate:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` este o limită în secunde **per celulă**, inclusiv celulele de antrenare/și de descărcare
a datelor. O eroare sau expirarea timpului-limită face ca comanda să se încheie cu un cod diferit de zero și păstrează notebookul
executat parțial. Directoarele de dovezi existente nu sunt niciodată suprascrise.
Etichetele notebookului, precum `skip-execution` sau `raises-exception` nu ascund erorile.

## Interpretați cu onestitate rezultatele testului de fum

Un test de fum execută doar primele câteva celule de cod necompletate. Poate detecta rapid o
eroare de import sau de configurare, dar nu demonstrează că antrenarea,
evaluarea sau exercițiile ulterioare funcționează.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Raportul indică `smoke_passed`și niciodată `passed`, chiar dacă notebookul este mai scurt
decât limita testului de fum. O execuție completă nu acceptă niciodată `--max-cells`. Niciunul dintre moduri
nu rescrie în tăcere modelele, nu reduce numărul de epoci și nu înlocuiește resursele indisponibile.

## Interpretați dovezile

Citiți `report.json` alături de notebookurile executate din `notebooks/`.
Rapoartele includ revizia Git și indicatorul de modificări locale, hash-uri SHA-256 ale sursei, versiunea Python
executabilă/versiune, versiunile pachetelor instalate, seed-ul solicitat/dispozitiv, numărul de celule
executate, timpul scurs, consistența dependențelor și erorile de execuție.

Programul de execuție șterge ieșirile salvate înainte de execuție, impune ca `pip check` să fie transmis cu succes,
folosește în mod implicit setări CUDA vizibile pentru CPU și inițializează seed-urile Python și ale oricăror pachete
NumPy/și PyTorch instalate înainte de fiecare notebook. Folosiți `--device auto` pentru a păstra vizibilitatea GPU a
mediului dvs. și `--seed` pentru a schimba seed-ul inițial. Codul notebookului
poate suprascrie aceste setări; documentați-i comportamentul. Seed-urile aleatorii, singure, nu
garantează rezultate identice pe diferite echipamente hardware, versiuni de pachete sau seturi de date.

Pentru reproductibilitate, folosiți un checkout curat și păstrați specificația
compatibilă a mediului, precum și inventarul versiunilor. Un indicator de modificări locale avertizează că
doar commit-ul nu poate reproduce sursa: păstrați și patch-ul analizat.
Inventarele de pachete conțin nume/și versiuni, nu URL-uri ale registrelor private.
Ieșirile executate și mesajele de eroare pot conține în continuare informații sensibile;
analizați artefactele înainte de a le partaja.

Folosiți aceste verificări suplimentare pentru contribuțiile analizate:

| Domeniu | Dovezi de inspectat, pe lângă execuția reușită |
|---|---|
| Dependențe NLP | Versiunea Python acceptată, rezolvarea curată a dependențelor, modelele folosite efectiv și orice descărcări omise de vectori preantrenați. O execuție modificată sau parțială nu este o execuție completă neschimbată. |
| DQN | Antrenare/recompensele din evaluare, numărul de episoade, seed-ul și timpul măsurat de execuție pe CPU. Nu deduceți convergența din simpla absență a excepțiilor. |
| NER | Gestionarea consecventă a etichetelor BIO invalide/sau orfane între decodorul entităților și evaluare; un exemplu explicit restrâns, plus scoruri la nivel de entitate pe date de test nefolosite la antrenare. |
| Lightning | Apeluri efective ale buclelor de antrenare, validare și testare; loggerul/rezultatul reprezentării grafice. `trainer.fit(...)` nu exercită bucla de testare. |
| Gensim | Articole care conțin doar elemente necunoscute, grupare în loturi goală și încorporări inițiale independente pentru fiecare comparație. |

Programul de execuție înregistrează ce s-a întâmplat; nu certifică automat aceste
verificări științifice și nici nu declară sigure combinațiile de pachete neacceptate.

## Testați harness-ul

Testele programului de execuție rulează notebookuri minuscule generate în depozite Git temporare.
Testele suplimentare ale logicii lecțiilor încarcă definiții reale din notebookurile de introducere
în PyTorch și de algoritmi genetici, folosind obiecte tensoriale ușoare de substituție
acolo unde este necesar. Au nevoie de dependențele harness-ului, dar nu de pachete ML,
seturi de date sau descărcări de modele.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Testele acoperă păstrarea sursei, selectarea directorului de lucru al/interpretorului,
kerneluri noi, eșecuri vizibile ale celulelor și expirări ale timpului-limită, notebookuri lipsă, raportarea explicită a testului de fum, conflicte între dependențe și căi excluse.
Testele lecțiilor acoperă actualizările parametrilor
și ale gradientului, backtracking-ul pentru problema celor N regine și/ieșirea modelelor de segmentare PyTorch. Pentru ultimul caz, citesc
sursa notebookului și verifică dacă modelele returnează scoruri brute, așa cum se așteaptă funcția de pierdere și
pragul măștii. Ele nu demonstrează execuția PyTorch reală sau
convergența antrenării.
Regresiile pentru funcțiile ajutătoare NLP și NER necesită în plus NumPy din dependențele lecției,

dar nu PyTorch, TensorFlow, seturi de date sau descărcări de modele:
Acestea încarcă funcțiile ajutătoare reale și celulele de pregătire și

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

evaluare/din notebook. Substituenții ușori ai framework-ului verifică pierderile ponderate în funcție de numărul de exemple, tokenurile necunoscute
și măștile de padding; execuția completă a framework-ului
rămâne un pas de validare separat.
」

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->