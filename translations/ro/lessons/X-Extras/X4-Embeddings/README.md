# Compară reprezentările vectoriale cu un model local

Bun venit! Acest material suplimentar opțional completează [lecția 14, Reprezentări vectoriale](../../5-NLP/14-Embeddings/README.md). Îți permite să încerci un **model de reprezentări vectoriale** (un model care transformă o propoziție într-o listă de numere) pe propriul computer, folosind Foundry Local. Traseul necesar nu cere cont, cheie sau plată, iar niciun model nu este descărcat înainte să accepți.

Vei compara două modalități de a măsura cât de asemănătoare sunt două propoziții. Prima este o simplă **metodă de tip „sac de cuvinte”** care numără doar cuvintele comune. A doua folosește un model real de reprezentări vectoriale. Ambele sunt evaluate pe aceleași 20 de întrebări fictive de asistență pentru curs, ca să poți vedea singur unde dă greș fiecare.

Niciuna dintre celelalte lecții nu depinde de aceasta, așa că o poți omite acum și poți reveni oricând dorești.

## Ce vei învăța

* Cum să transformi textul în vectori cu un model local de reprezentări vectoriale și cum arată un vector cu 1024 de numere
* Cum să măsori asemănarea dintre două texte folosind **similaritatea cosinus**
* Cum să creezi o metodă de referință bazată pe sacul de cuvinte în câteva rânduri de Python, pentru a avea cu ce compara modelul de reprezentări vectoriale
* Cum să evaluezi o metodă folosind **cel mai apropiat vecin, lăsând pe rând câte un element deoparte**, și de ce un scor are nevoie de un *numitor* („15 din 20”, nu doar de un procent)
* Cum să analizezi manual un răspuns greșit și să decizi cine a greșit: metoda, eticheta sau datele

## Câțiva termeni

| Termen | Ce înseamnă aici |
|---|---|
| reprezentare vectorială | o listă de numere care reprezintă sensul unui text, creată de un model |
| vector | orice listă de numere; aici, 1024 de numere pentru reprezentarea vectorială și 232 de numărători ale cuvintelor pentru sacul de cuvinte |
| similaritate cosinus | un număr între -1 și 1 care arată cât de mult indică doi vectori în aceeași direcție; o valoare mai mare înseamnă că sunt mai asemănători |
| sac de cuvinte | numărarea frecvenței fiecărui cuvânt și ignorarea ordinii |
| cel mai apropiat vecin | cel mai asemănător *alt* element |
| lăsarea pe rând a câte unui element deoparte | fiecare întrebare este comparată cu celelalte 19, niciodată cu ea însăși |
| eticheta de referință | răspunsul pe care l-am stabilit ca fiind corect înainte ca vreo metodă să vadă întrebarea |
| numitor | totalul la care se raportează un scor: în „15 din 20”, numitorul este 20 |
| alias | numele scurt al unui model din catalogul Foundry Local |

## Înainte să începi

| De ce ai nevoie | Detalii |
|---|---|
| Python | de la 3.11 la 3.14, intervalul declarat de SDK-ul fixat |
| Spațiu pe disc | aproximativ 300 MB pentru pachetele Python, plus 495 MB pentru descărcarea modelului (în rularea noastră, a ocupat 511 MB pe disc) |
| Memorie | în rularea noastră, scriptul a folosit aproximativ 1,6 GB în momentul de vârf (1556 MB) |
| Durată | rezervă câteva minute. În testele noastre, reprezentarea vectorială a celor 36 de propoziții pe CPU a durat între 32 și 53 de secunde, iar întregul script a durat între 37 și 58 de secunde, cu modelul deja descărcat |
| Cont, cheie sau plată | nimic din toate acestea |
| Testat pe | un laptop cu Windows 11 x64, cu modelul rulat pe CPU (consultă Diferențe între platforme) |

Dacă nu ai configurat încă Python pentru curs, începe cu [Cum să rulezi codul](../../0-course-setup/how-to-run.md).

## Instalare

Deschide un terminal în acest dosar (`lessons/X-Extras/X4-Embeddings`) și creează un **mediu virtual**, un dosar privat pentru pachete.

Pe Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

Pe macOS sau Linux (am testat doar comenzile pentru Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` conține o singură linie: `foundry-local-sdk==2.4.1; python_version < "3.15"`. `==` fixează intenționat o versiune: este versiunea pe care am testat-o, iar [lecția X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) explică de ce o versiune mai nouă nu este automat mai bună. Nu am încercat acest laborator cu SDK 2.5.0. Marcajul `python_version < "3.15"` oprește pip pe o versiune de Python pe care SDK-ul nu o acceptă, iar scriptul se oprește apoi cu un mesaj clar. Pachetul se numește `foundry-local-sdk`; un pachet numit `foundry-local` este un lucru diferit.

## Verifică înainte de descărcare

Un model este un fișier mare, așa că acest laborator nu îl descarcă niciodată pe ascuns. Mai întâi, vezi ce oferă catalogul tău (această comandă nu descarcă nimic):

```powershell
python 01_compare_embeddings.py --list
```

*Exemplu de rulare din 2026-12-12, pe un laptop cu Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Folosește modelul mai mic. Modelul 8b este de peste zece ori mai mare și nu l-am rulat. Aliasul implicit lipsește intenționat: tu alegi modelul.

Apoi rulează scriptul cu aliasul. Dacă modelul lipsește și nu ai acceptat descărcarea, scriptul afișează detaliile, spune că nu s-a descărcat nimic și se oprește cu codul de ieșire 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Pentru a accepta, adaugă indicatorul. Descărcarea are loc o singură dată:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### O notă despre verificarea modelului din curs

Cursul include o verificare preliminară a [modelului](../../../etc/model-preflight/README.md) care verifică un model înainte să fie folosit într-o lecție. Pentru `qwen3-embedding-0.6b` a acceptat detaliile din catalog (o variantă pentru CPU, de 495 MB, `apache-2.0`, o sursă publică), dar verificările sale în timp real pot testa doar un model de conversație sau unul care apelează instrumente. Nu a putut testa un model de reprezentări vectoriale și nu descarcă niciodată nimic. Așadar, verificarea în timp real pentru acest laborator este chiar laboratorul: acest script refuză un model a cărui sarcină nu este `embeddings` sau a cărui licență nu este `apache-2.0` sau `mit`, iar noi l-am rulat o dată cu modelul real (consultă Ce am testat).

## Pasul 1: Fă mai întâi o predicție

Deschide `support_questions.json`. Conține 20 de întrebări fictive, fiecare cu o etichetă de referință: `setup`, `notebook`, `concept`, `ethics` sau `other`. De exemplu, „Care este diferența dintre supraînvățare și subînvățare?” este `concept`.

Înainte să rulezi ceva, notează o estimare: din 20, câte întrebări vor avea un cel mai apropiat vecin cu aceeași *aceeași* etichetă, pentru sacul de cuvinte și pentru modelul de reprezentări vectoriale? Apoi rulează laboratorul și compară.

## Pasul 2: Rulează-l

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Scriptul face cinci lucruri, în această ordine:

1. afișează detaliile modelului și le verifică;
2. generează reprezentări vectoriale pentru cele 20 de întrebări și cele 16 propoziții din `pairs.json` într-o singură solicitare și afișează forma și durata;
3. creează un vector de tip sac de cuvinte pentru aceleași texte (un vocabular de 232 de cuvinte);
4. găsește pentru fiecare întrebare cel mai asemănător *altă* întrebare pentru fiecare metodă și verifică etichetele de referință;
5. afișează scorul fiecărei metode, tabelul perechilor și întrebările de revizuit.

Opțiuni utile: `--limit 10` folosește doar primele 10 întrebări (scorul se raportează atunci la 10), iar `--results-json out.json` salvează scorurile și duratele, fără vectori.

*Exemplu de rulare (fragment), pe un laptop cu Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

În patru rulări pe același computer, ambele scoruri au fost identice (7 din 20 și 15 din 20); s-au schimbat doar duratele. Acesta este **un** experiment mic: consultă Limite asumate.

## Pasul 3: Același sens sau aceleași cuvinte?

`pairs.json` conține 8 perechi fictive de propoziții. Patru au sensuri comune și puține cuvinte în comun (`same_meaning`), iar patru au cuvinte comune, dar nu și sensul (`shared_words`). Scriptul afișează similaritatea cosinus a fiecărei perechi pentru ambele metode:

| Pereche | Tip | Sac de cuvinte | Reprezentări vectoriale |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Pentru cele patru `same_meaning` perechi, reprezentarea vectorială a dat de fiecare dată o valoare mai mare decât sacul de cuvinte. Pentru p05 și p06, sacul de cuvinte a dat valoarea mai mare, deși sensurile diferă. Analizează cu atenție p07 și p08: reprezentarea vectorială a evaluat p07 cu 0.964, o valoare mare pentru o pereche pe care am etichetat-o ca *neavând* un sens comun. Este un rezultat care merită analizat, nu ascuns: deschide `pairs.json` și decide dacă problema ține de pereche, de eticheta noastră sau de model. Reține și că valorile cosinusului pentru modele diferite folosesc scări diferite, așa că 0.6 de la un model nu înseamnă același lucru ca 0.6 de la altul.

## Pasul 4: Analizează manual o eroare

În rularea noastră, metoda bazată pe reprezentări vectoriale a avut 5 erori: q03↔q04, q06, q08 și q10. De exemplu, q03 („Care este diferența dintre supraînvățare și subînvățare?”, cu eticheta de referință `concept`) a avut q04 („Cum poate un set de antrenare care reprezintă insuficient unele grupuri să ducă la rezultate incorecte?”, cu eticheta de referință `ethics`) drept cel mai apropiat vecin, cu o valoare cosinus de 0.581, iar q04 a indicat înapoi spre q03. Ambele întrebări vizează modul în care un model învață din date, așa că un cititor ar putea contesta etichetele.

Alege una dintre erori și pune-ți trei întrebări: este *modelul* greșit, este *eticheta* discutabilă sau sunt *datele* prea puține pentru ca metoda să găsească un vecin mai potrivit? Scrie câte o propoziție pentru fiecare. Doar prima situație este o eroare a modelului.

## Cum să interpretezi rezultatul

* **Un scor este un număr raportat la un numitor.** „15 din 20” înseamnă că 15 dintre cele 20 de întrebări au avut un cel mai apropiat vecin cu aceeași etichetă.
* **Fiecare `ERR` rând** arată întrebarea, cel mai apropiat vecin al acesteia și valoarea cosinusului. Verifică eticheta de referință a vecinului.
* **Scriptul se încheie intenționat cu un avertisment:** este o singură rulare pe un set minuscul și nu arată care metodă este mai bună.

## Exerciții

1. **Modifică vocabularul.** În `embedding_tools.py`, găsește `tokenize` și fă-l să elimine cuvintele `the`, `a`, `is`, `how` și `i`. Rulează testele offline, apoi laboratorul. S-a schimbat scorul sacului de cuvinte? Raportează-l împreună cu numitorul.
2. **Scrie o pereche nouă.** Adaugă o a noua pereche la `pairs.json` care crezi că va face sacul de cuvinte să greșească, iar reprezentarea vectorială să răspundă corect. Rulează laboratorul. A fost corectă predicția ta?
3. **Schimbă eticheta.** Copiază `support_questions.json` într-un fișier nou, schimbă o etichetă de referință pe care o consideri discutabilă și rulează cu `--questions your-file.json`. Cum s-a modificat scorul și ce îți spune asta despre un scor calculat pe 20 de elemente?
4. **Folosește `--limit`.** Rulează cu `--limit 10`. De ce un scor din 10 nu se poate compara cu un scor din 20?
5. **Încearcă celălalt model.** Dacă ai 5773 MB disponibili pe disc, rulează `--list` apoi aliasul 8b cu `--consent-download`. Compară *tipurile* de erori. Nu compara niciodată un vector de la un model cu un vector de la altul.

## Limite asumate

* **20 de întrebări sunt mult prea puține pentru un test comparativ.** O singură răspuns corect în plus sau în minus modifică scorul cu 5 puncte procentuale. Aceleași persoane au scris întrebările și etichetele.
* **O singură rulare nu demonstrează nimic despre metoda mai bună.** Rezultatul este valabil pentru acest model, aceste date și acest computer.
* **Sacul de cuvinte folosit aici este cea mai simplă metodă de referință posibilă.** O metodă de referință mai bună (de exemplu, una care acordă o pondere mai mare cuvintelor rare) ar putea funcționa mai bine, dar nu am testat-o.
* **Vectorii de la modele diferite nu se pot compara** între ei, deoarece numerele reprezintă lucruri diferite.
* **Doar date fictive.** Nu introduceți mesaje reale ale cursanților sau informații confidențiale într-un model decât dacă aveți dreptul să faceți acest lucru. Solicitările rămân pe computerul dvs., deoarece scriptul nu folosește apeluri de rețea pentru a crea reprezentări vectoriale ale textului. Descărcarea modelului folosește rețeaua, iar SDK-ul poate totuși să acceseze rețeaua pentru propriile componente. Nu am inspectat traficul de rețea.
* **Verificați licența.** Laboratorul acceptă doar modele ale căror metadate indică `apache-2.0` sau `mit`. Metadatele reprezintă afirmația editorului.

## Costuri și siguranță

| Element | La ce să vă așteptați |
|---|---|
| Cost | niciunul. Fără cont, cheie sau serviciu găzduit |
| Descărcare | o singură dată, aproximativ 495 MB pentru `qwen3-embedding-0.6b` (aproximativ 511 MB pe disc în testul nostru) |
| Memorie | aproximativ 1,6 GB la utilizarea maximă în testul nostru |
| Timp CPU | 32–53 de secunde pentru a crea reprezentări vectoriale pentru 36 de propoziții în cele patru teste ale noastre |
| Locul de stocare a modelului | într-un dosar cache numit după laborator: `.ai-for-beginners-x4` în dosarul dvs. de utilizator, dacă nu specificați `--cache-dir` |
| Cum îl ștergeți | închideți toate programele care îl folosesc, apoi ștergeți dosarul respectiv. În Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. În macOS sau Linux: `rm -rf ~/.ai-for-beginners-x4`. Verificați mai întâi calea, deoarece ștergerea nu poate fi anulată |

## Depanare

| Ce observați | De ce se întâmplă | Ce trebuie să faceți |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Sau pip afișează `Ignoring foundry-local-sdk: markers ...` | Versiunea dvs. de Python este mai nouă decât cele acceptate de SDK | Creați un mediu virtual cu Python 3.11–3.14 și instalați din nou |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK-ul lipsește din mediul în care rulează scriptul | Instalați cerințele în acel mediu |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Aliasul este scris greșit sau nu apare în catalogul dvs. | Rulați `--list` și copiați un alias din rezultat. Nu s-a descărcat nimic |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Acesta este pasul de consimțământ, nu o eroare | Acceptați cu `--consent-download` |
| `cached: False` deși ați descărcat deja modelul | SDK-ul a căutat într-un alt dosar | Adăugați `--cache-dir <folder with your downloaded models>` |
| Rularea durează un minut sau mai mult | Crearea reprezentărilor vectoriale pe CPU este lentă, iar un computer ocupat este și mai lent | Așteptați și închideți programele de care nu aveți nevoie |
| Scorurile dvs. diferă de exemple | O altă versiune a SDK-ului, alte fișiere ale modelului sau alt hardware | Comparați numerele *cu numitorii lor* și tipurile de greșeli |

## Diferențe între platforme

Foundry Local este compatibil cu Windows, macOS (cu cipuri Apple) și Linux, conform documentației Microsoft. **Am rulat acest laborator pe un laptop cu Windows 11 x64, folosind modelul pe CPU.** Nu l-am rulat pe macOS sau Linux și nu am folosit variante pentru GPU sau NPU. Laboratorul solicită în mod intenționat varianta pentru CPU, astfel încât fiecare cursant să obțină același tip de rezultat.

Pagina Microsoft Learn „Generare de reprezentări vectoriale pentru text cu Foundry Local” prezintă o metodă care pare mai nouă de citire a unei reprezentări vectoriale (o `embedding.dimensions` proprietate). Această proprietate nu există în SDK-ul fixat la versiunea 2.4.1, așa că acest laborator decodifică el însuși valorile brute, în `01_compare_embeddings.py`. Dacă treceți la o versiune mai nouă a SDK-ului, rulați din nou testele offline și laboratorul.

## Ce am testat și ce nu am testat

| Ce | Cum | Stare |
|---|---|---|
| Matematică, sac de cuvinte, cel mai apropiat vecin, scorare, formatare, adaptorul SDK cu un SDK fals, fluxul de consimțământ, documentele | Testele offline, fără SDK și fără model: `python -W error -m unittest discover -s tests`, pe Windows 11 x64 | Executat: 70 de teste reușite pe Python 3.11.18, 3.12.16, 3.13.14 și 3.14.10 |
| Modelul real | Scriptul, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: patru rulări, prima cu descărcarea | Executat |
| `--list`, aliasul necunoscut și ramura de consimțământ (dosar cache gol, nimic descărcat) | Python 3.13.14 | Executat |
| Modelul 8b | | **Netestat** |
| macOS, Linux, GPU și NPU | | **Netestat** |
| SDK 2.5.0 | | **Netestat** |
| Comenzile bash din acest README | | **Netestat** |
| Verificările preliminare ale cursului pentru acest model | Verificările catalogului au fost reușite; verificările live nu se aplică unui model de reprezentări vectoriale (consultați nota de mai sus) | Testat parțial |

## Rularea testelor offline

```powershell
python -W error -m unittest discover -s tests
```

Acestea nu necesită nici SDK, nici model și durează mai puțin de o secundă.

## Pașii următori

Dacă doriți să încercați în schimb un model găzduit, consultați [suplimentul Microsoft Foundry](../X3-Foundry/README.md). Această opțiune necesită un abonament Azure și poate costa bani, iar acest laborator nu depinde de ea. Pentru a rula local un model de conversație de mici dimensiuni, consultați [suplimentul Foundry Local](../X2-FoundryLocal/README.md).

## Fișierele din acest dosar

| Fișier | Descriere |
|---|---|
| `README.md` | Acest laborator |
| `01_compare_embeddings.py` | Scriptul în linie de comandă și adaptorul Foundry Local |
| `embedding_tools.py` | Codul auxiliar: cosinus, sac de cuvinte, cel mai apropiat vecin, scorare, formatare |
| `support_questions.json` | Cele 20 de întrebări fictive și etichetele lor de referință (același fișier ca în X2) |
| `pairs.json` | Cele 8 perechi de propoziții fictive |
| `requirements.txt` | SDK-ul fixat la o anumită versiune |
| `tests/test_tools.py` | Teste offline pentru codul auxiliar și date |
| `tests/test_lab.py` | Teste offline ale scriptului, cu un SDK fals |
| `tests/test_docs.py` | Teste offline care mențin README-ul și codul sincronizate |

## Referințe

* [Generarea reprezentărilor vectoriale pentru text cu Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Ce este Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Referință pentru SDK-ul Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lecția 14: Reprezentări vectoriale](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->