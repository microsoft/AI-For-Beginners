# Verificator de compatibilitate Python

Folosiți acest dosar pentru a răspunde la o întrebare înainte de a schimba o versiune Python în
curs: **poate fi instalat fiecare fișier de cerințe dintr-un set folosind roți
pe acel Python?**

Verificatorul interoghează rezolvitorul pip. Nu instalează niciodată un pachet, nu construiește
nimic din sursă și nu execută cod din notebookuri. Prin urmare, un laptop cu un singur Python
poate evalua Python 3.11, 3.12, 3.13, 3.14 și 3.15 pe Windows și
Linux. Python-ul țintă este doar un număr pe care pip este instruit să îl folosească.

> **Proiect de document pentru revizuirea responsabilului de mentenanță.** Nimic din acest dosar nu rulează în CI. Fluxul de lucru
> din `ci-draft/` este păstrat în afara `.github/` în mod intenționat.

## Ce conține acest dosar

| Cale | Scop |
|---|---|
| `check_lane.py` | Verificatorul. Folosește doar biblioteca standard Python. |
| `lanes.json` | Definițiile seturilor, seturile de cerințe, platformele și lista de eșecuri așteptate. |
| `fixtures/` | Rulările înregistrate ale rezolvitorului, astfel încât testele și `--from-fixtures` să funcționeze offline. |
| `tests/` | Teste unitare offline. Nu pornesc niciodată pip. |
| `ci-draft/lane-checks.yml` | Proiect de flux de lucru GitHub Actions, inactiv. |

## Rulați un set

1. Din rădăcina depozitului, creați un mediu mic pentru verificator. Folosiți
   Python 3.10 sau o versiune mai nouă: testele unitare trec pe 3.10, 3.11, 3.12, 3.13, 3.14
   și 3.15, iar versiunile mai vechi nu au fost încercate. Nu este necesar să instalați Python-ul
   setului.

   ```powershell
   python -m venv .venv-compat
   ```

   Pe Linux sau macOS, folosiți `python3 -m venv .venv-compat`, apoi rulați
   `./.venv-compat/bin/python` oriunde comenzile de mai jos indică
   `.\.venv-compat\Scripts\python.exe`. Verificatorul are nevoie de opțiunea `--report`
   pip și a fost testat doar cu pip 26.1 și 26.3, așadar folosiți pip 26 sau o versiune mai nouă.

2. Verificați un set sau toate seturile:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Citiți linia de stare pentru fiecare fișier de cerințe (consultați tabelul de mai jos). Codul de
   ieșire este `0` dacă toate fișierele se rezolvă sau reprezintă eșecuri așteptate, `1`
   dacă verificarea unui set a eșuat și `2` dacă este ceva în neregulă cu instrumentul,
   indexul sau `lanes.json`. Un `2` nu oferă dovezi despre set: rulați-l din nou.

pip citește indexul pachetelor din **configurația proprie a pip**. Verificatorul
nu acceptă o opțiune de index, nu afișează niciodată adresa indexului și nu o
scrie într-un fișier. Nu adăugați adrese de index, tokenuri sau acreditări în niciun
fișier din acest dosar.

## Interpretarea rezultatului

| Stare | Semnificație |
|---|---|
| `RESOLVES` | pip a găsit o roată pentru fiecare pachet pentru acest Python și această platformă. |
| `NO WHEEL FOR <platform>` | Cel puțin o cerință nu are nicio roată instalabilă. Liniile cu blocaje indică pachetul, versiunea și motivul (de exemplu `Requires-Python`, nu există roată pentru această etichetă sau este disponibilă doar o versiune candidată). |
| `CONFLICT` | Fiecare pachet are o roată, dar versiunile fixate nu pot fi respectate simultan. Pachetele aflate în conflict sunt indicate. |
| `EXPECTED-FAIL` | Setul eșuează așa cum `lanes.json` se așteaptă să eșueze, iar motivul este afișat. |
| `UNEXPECTED-PASS` | Un set care este listat ca eșec așteptat se rezolvă acum. Eliminați-l din `expected_fail` și sărbătoriți. |
| `ERROR` | A apărut o problemă la instrument sau la index (expirare așteptare, eroare HTTP). Rulați din nou. |

Tabelul pachetelor listează fiecare pachet rezolvat, împreună cu versiunea și eticheta roții.
Un `*` marchează un pachet menționat în fișierul de cerințe. Celelalte au fost
adăugate ca dependențe.

Un blocaj marcat cu `(needed by <package>)` este o dependență pe care pip a întâlnit-o prin intermediul
unui alt pachet. Nota pip despre versiunile omise nu indică proiectul căruia îi
aparține fiecare versiune, așa că verificatorul nu folosește acea notă pentru un astfel de blocaj
sau pentru vreun blocaj detectat într-o rulare cu mai multe cerințe. Raportează
`no-wheel` dacă pip însuși spune că pachetul necesită o versiune diferită de
Python. Verificatorul folosește nota doar când îi cere lui pip să verifice o singură cerință
individual. De aceea `--no-diagnose`, care omite acele rulări cu o singură cerință,
afișează un pachet a cărui versiune cea mai nouă necesită un alt Python ca `no-wheel`.

Pentru a obține imaginea completă pentru un Python, verificați direct un fișier de cerințe:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Pentru a completa o matrice cu mai multe versiuni Python și platforme (durează ceva timp;
`--record` salvează fiecare celulă, iar `--reuse` omite celulele deja salvate):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Folosiți `--list` pentru a vedea toate seturile de cerințe, platformele și seturile.

## Cum funcționează

Pentru fiecare celulă (un set de cerințe, un Python, o platformă) verificatorul rulează

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

și citește raportul JSON din rezultatul pip. Nu se instalează nimic, iar
raportul (care conține adrese de descărcare) este trunchiat în memorie, astfel încât acele
adrese nu ajung niciodată într-un fișier.

- **De ce este rapid:** indexul furnizează metadatele pachetelor, astfel încât pip nu
  descarcă roți mari pentru a le rezolva.
- **De ce `--only-binary=:all:`:** cursul nu ar trebui să compileze pachete pe laptopul unui
  cursant. Un pachet care are doar o versiune sursă este considerat „fără roată”.
- **Marcatori de mediu:** verificatorul îi indică lui pip care `sys_platform`,
  `os_name` și valori similare se aplică platformei țintă. Pot fi suprascriși doar marcatorii
  enumerați în `allowed_marker_overrides` .
- **Linii omise:** dacă propriul marcator al unei linii este fals pentru versiunea Python țintă (de
  exemplu `foundry-local-sdk>=2.5.0; python_version < "3.15"` verificată pe 3.15),
  pip omite linia fără nicio eroare. Verificatorul afișează un `note:` pentru fiecare linie
  omisă, astfel încât un marcator să nu poată ascunde accidental lipsa unei roți. Pentru a face
  pip să eșueze explicit, păstrați o limită inferioară simplă și nu folosiți marcatorul.
- **Identificarea vinovatului:** când un fișier întreg eșuează, verificatorul testează fiecare
  cerință individual, le elimină pe cele care eșuează și rezolvă din nou restul.
  Așa poate o singură rulare a unui set să indice mai multe blocaje (și cum un conflict real
  se distinge de lipsa unei roți).
- **Versiuni candidate:** dacă se poate instala doar o versiune preliminară, starea
  este `NO WHEEL` cu excepția cazului în care setul solicită `pre` în `lanes.json`.

### Platforme

| Numele din `lanes.json` | Semnificație |
|---|---|
| `win_amd64` | Windows pe x86-64. |
| `manylinux2014_x86_64` | Linux cu cea mai veche etichetă de roată uzuală. |
| `manylinux_2_28_x86_64` | Linux cu o versiune glibc actuală. Folosiți-o pentru seturile Linux: NumPy 2.3 și versiunile mai noi publică doar roți `manylinux_2_27` și `manylinux_2_28` , așa că `manylinux2014_x86_64` afișează rezultate false de tipul „fără roată” pentru acestea. |
| `macosx_14_0_arm64` | macOS pe Apple silicon. |

## Modificarea unui set

Totul se află în `lanes.json`.

1. Pentru a adăuga un set de cerințe, adăugați o intrare sub `requirement_sets`. Indicați-l
   către un fișier (`"file": "requirements.txt"`), către `pip:` lista dintr-un fișier conda
   (`"file": "environment.yml", "section": "pip"`)sau listați liniile direct
   (`"inline": ["numpy>=2"]`).
2. Pentru a-l folosi într-un set, adăugați-i numele la `sets`setului. Aceste seturi trebuie să se rezolve.
3. Pentru a înregistra o problemă cunoscută, mutați setul în `expected_fail` împreună cu
   pachetele și un motiv de cel puțin o propoziție:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Rulați din nou setul. Când un blocaj dispare, veți vedea `UNEXPECTED-PASS`,
   ceea ce indică faptul că trebuie actualizate `lanes.json` și planul.

## Înregistrarea rulărilor pentru teste

Datele de test sunt răspunsurile rezolvitorului, cu toate adresele eliminate. Pentru fiecare rulare pip,
o înregistrare păstrează liniile de cerințe, codul de ieșire, textul erorii pip și
un raport trunchiat: numele pachetului, versiunea, numele fișierului roții și dacă acesta a fost
solicitat, retras sau limitat de `Requires-Python`. Nu păstrează niciodată o adresă
de descărcare, un hash de fișier, adresa indexului sau o cale locală. Înregistrați-le din nou
după ce modificați `lanes.json` sau un fișier de cerințe:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Rejucați fără pip sau rețea:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

O înregistrare este „învechită” când s-au schimbat liniile de cerințe, versiunea
Python, platforma sau suprascrierile marcatorilor. Verificatorul vă spune acest lucru în loc să
ghicească.

## Rularea testelor

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testele funcționează offline. De asemenea, verifică să nu conțină niciun fișier distribuit un URL, un
link de descărcare, un hash de fișier sau o cale locală.

## Ce nu vă poate spune verificatorul

- **Pachete Conda.** `pytorch`, `torchvision` și `opencv` din fișierele conda
  nu sunt pachete pip și nu sunt verificate. Setul
  `conda-pins-proxy` verifică doar cu pip aceleași versiuni fixate
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` și așa mai departe). Compilările conda
  sunt separate, așadar considerați acel set un indiciu, nu o dovadă.
- **Dacă rulează codul.** Un set rezolvat poate totuși să eșueze la importare sau în timpul
  . Folosiți `etc/notebook-tests` pentru a rula notebookurile.
- **Realitatea din amonte.** Rezultatul descrie indexul de pachete pe care pip este
  configurat să îl folosească. Este posibil să existe o roată mai nouă pe alt index, iar un index
  poate rămâne în urmă față de registrul public.
- **CI public.** Runner-ele găzduite de GitHub folosesc registrul public. O rulare reușită
  acolo arată ce oferă registrul public. Nu dovedește că indexul
  de pe propriul calculator oferă aceleași fișiere.
- **Pachete instalate din Git.** Liniile de cerințe cu URL-uri sau căi sunt
  respinse intenționat, astfel încât un fișier de cerințe să nu poată redirecționa verificatorul către alt index.

Dacă opriți o rulare înainte de final, ștergeți dosarul `.compat-check-work` pe care îl lasă
în urmă sau alegeți o altă locație cu `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->