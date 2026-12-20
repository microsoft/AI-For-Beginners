# Provjera kompatibilnosti s Pythonom

Upotrijebite ovu mapu da biste odgovorili na jedno pitanje prije promjene verzije Pythona u
tečaju: **mogu li se sve datoteke sa zahtjevima u jednoj grupi instalirati iz wheel paketa za
taj Python?**

Provjera koristi pipov razrješivač. Nikad ne instalira pakete, ne gradi
ništa iz izvornog koda i ne pokreće kod bilježnice. Zato računalo s jednim Pythonom
može provjeriti Python 3.11, 3.12, 3.13, 3.14 i 3.15 na sustavima Windows i
Linux. Ciljni Python samo je broj koji se zadaje pipu.

> **Nacrt za pregled održavatelja.** Ništa u ovoj mapi ne pokreće se u CI-ju.
> Tijek rada u `ci-draft/` namjerno je izvan `.github/` .

## Sadržaj ove mape

| Putanja | Namjena |
|---|---|
| `check_lane.py` | Provjera. Koristi samo standardnu biblioteku Pythona. |
| `lanes.json` | Definicije grupa, skupovi zahtjeva, platforme i popis očekivanih neuspjeha. |
| `fixtures/` | Zabilježena pokretanja razrješivača, pa testovi i `--from-fixtures` rade izvanmrežno. |
| `tests/` | Izvanmrežni jedinični testovi. Nikad ne pokreću pip. |
| `ci-draft/lane-checks.yml` | Nacrt tijeka rada za GitHub Actions; nije aktivan. |

## Pokretanje grupe

1. U korijenu repozitorija stvorite malo okruženje za provjeru. Upotrijebite
   Python 3.10 ili noviji: jedinični testovi prolaze na verzijama 3.10, 3.11, 3.12, 3.13, 3.14
   i 3.15, a starije verzije nisu isprobane. Python za grupu ne mora biti
   instaliran.

   ```powershell
   python -m venv .venv-compat
   ```

   U sustavu Linux ili macOS upotrijebite `python3 -m venv .venv-compat`, a naredbe pokrenite
   `./.venv-compat/bin/python` gdje god se u nastavku navodi
   `.\.venv-compat\Scripts\python.exe`. Provjeri je potreban pipov `--report`
   prikaz, a testirana je samo s pipom 26.1 i 26.3, stoga upotrijebite pip 26 ili noviji.

2. Provjerite jednu ili sve grupe:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Za svaku datoteku sa zahtjevima pročitajte redak stanja (pogledajte tablicu u nastavku).
   izlazni je kod `0` ako se svaka datoteka može razriješiti ili je očekivani neuspjeh, `1`
   ako provjera grupe nije uspjela, a `2` ako nešto nije u redu s alatom,
   indeksom ili `lanes.json`. `2` ne dokazuje ništa o grupi: pokrenite provjeru ponovno.

pip čita indeks paketa iz **vlastite konfiguracije pipa**. Provjera
ne prihvaća opciju indeksa, nikad ne ispisuje adresu indeksa i nikad je
ne zapisuje u datoteku. Nemojte dodavati adresu indeksa, token ili vjerodajnicu u bilo koju
datoteku u ovoj mapi.

## Čitanje rezultata

| Stanje | Značenje |
|---|---|
| `RESOLVES` | pip je pronašao wheel paket za svaki paket za ovaj Python i platformu. |
| `NO WHEEL FOR <platform>` | Najmanje jedan zahtjev nema wheel paket koji se može instalirati. Redci s preprekama navode paket, verziju i razlog (primjerice `Requires-Python`, nema wheel paketa za ovu oznaku ili je dostupna samo kandidatska verzija). |
| `CONFLICT` | Svi paketi imaju wheel paket, no nije moguće istodobno zadovoljiti sva ograničenja verzija. Navode se paketi u sukobu. |
| `EXPECTED-FAIL` | Skup ne uspijeva, kako `lanes.json` i treba, a razlog je ispisan. |
| `UNEXPECTED-PASS` | Skup koji je naveden kao očekivani neuspjeh sada se može razriješiti. Uklonite ga iz `expected_fail` i proslavite. |
| `ERROR` | Došlo je do problema s alatom ili indeksom (istek vremena, HTTP pogreška). Pokušajte ponovno. |

Tablica paketa navodi svaki razriješeni paket s njegovom verzijom i oznakom wheel paketa.
Oznaka `*` označava paket naveden u datoteci sa zahtjevima. Ostali paketi
dodani su kao ovisnosti.

Prepreka označena s `(needed by <package>)` ovisnost je koju je pip pronašao putem
nekog drugog paketa. Pipova napomena o preskočenim izdanjima ne navodi projekt kojem
pripada svako izdanje, pa provjera tu napomenu ne koristi za takvu prepreku
niti za bilo koju prepreku pronađenu pri provjeri više zahtjeva odjednom. Prikazuje
`no-wheel` osim ako sam pip ne kaže da paket zahtijeva drugu
verziju Pythona. Provjera koristi napomenu samo kada od pipa zatraži provjeru jednog zahtjeva
samostalno. Zato `--no-diagnose`, koja preskače ta pojedinačna pokretanja,
prikazuje paket čije najnovije izdanje zahtijeva drugu verziju Pythona kao `no-wheel`.

Da biste dobili potpunu sliku za jednu verziju Pythona, izravno provjerite datoteku sa zahtjevima:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Da biste popunili matricu s više verzija Pythona i platformi (ovo traje neko vrijeme;
`--record` sprema svaku ćeliju, a `--reuse` preskače ćelije koje su već spremljene):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Upotrijebite `--list` da biste vidjeli sve skupove zahtjeva, platforme i grupe.

## Kako funkcionira

Za svaku ćeliju (jedan skup zahtjeva, jedna verzija Pythona, jedna platforma) provjera pokreće

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

i čita JSON izvješće iz pipova izlaza. Ništa se ne instalira, a
izvješće (u kojem se nalaze adrese za preuzimanje) skraćuje se u memoriji, tako da te
adrese nikad ne dospiju u datoteku.

- **Zašto je to jeftino:** indeks pruža metapodatke o paketima, pa pip ne
  preuzima velike wheel pakete da bi ih razriješio.
- **Zašto `--only-binary=:all:`:** tečaj ne bi trebao prevoditi pakete na računalu
  polaznika. Paket koji ima samo izdanje izvornog koda računa se kao „nema wheel paketa”.
- **Oznake okruženja:** provjera pipu zadaje koje se vrijednosti `sys_platform`,
  `os_name` i slične vrijednosti primjenjuju na ciljnu platformu. Moguće je nadjačati samo oznake
  navedene u `allowed_marker_overrides` .
- **Preskočeni retci:** ako je vlastita oznaka retka neistinita za ciljnu verziju Pythona (na primjer
  primjerice `foundry-local-sdk>=2.5.0; python_version < "3.15"` provjereno na verziji 3.15),
  pip preskače redak bez ikakve pogreške. Provjera ispisuje `note:` za svaki
  preskočeni redak, tako da oznaka ne može slučajno sakriti nedostajući wheel paket. Da bi
  pip jasno javio pogrešku, navedite donju granicu bez oznake.
- **Pronalaženje uzroka:** kada cijela datoteka ne uspije, provjera zasebno testira svaki
  zahtjev, uklanja one koji ne uspiju i ponovno razrješava preostale.
  Tako jedno pokretanje provjere grupe može navesti nekoliko prepreka (i razlikovati stvarni sukob
  od nedostajućeg wheel paketa).
- **Kandidatska izdanja:** ako se može instalirati samo predizdanje, stanje
  je `NO WHEEL` osim ako skup ne zahtijeva `pre` u `lanes.json`.

### Platforme

| Naziv u `lanes.json` | Što označava |
|---|---|
| `win_amd64` | Windows na arhitekturi x86-64. |
| `manylinux2014_x86_64` | Linux s najstarijom uobičajenom oznakom wheel paketa. |
| `manylinux_2_28_x86_64` | Linux s novijom verzijom glibca. Upotrijebite ovu platformu za Linux grupe: NumPy 2.3 i novije verzije objavljuju samo `manylinux_2_27` i `manylinux_2_28` wheel pakete, pa `manylinux2014_x86_64` za njih prikazuje pogrešne rezultate „nema wheel paketa”. |
| `macosx_14_0_arm64` | macOS na Appleovu čipu. |

## Promjena grupe

Sve se nalazi u `lanes.json`.

1. Da biste dodali skup zahtjeva, dodajte unos pod `requirement_sets`. Uputite ga
   na datoteku (`"file": "requirements.txt"`), na `pip:` popis iz datoteke conda
   (`"file": "environment.yml", "section": "pip"`)ili navedite retke u samom unosu
   (`"inline": ["numpy>=2"]`).
2. Da biste ga upotrijebili u grupi, dodajte njegov naziv u `sets`grupe. Ti se skupovi moraju moći razriješiti.
3. Da biste zabilježili poznati problem, premjestite skup u `expected_fail` s navedenim
   paketima i razlogom od najmanje jedne rečenice:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Ponovno pokrenite grupu. Kad se prepreka ukloni, vidjet ćete `UNEXPECTED-PASS`,
   što je znak da treba ažurirati `lanes.json` i plan.

## Bilježenje pokretanja za testove

Podaci za testiranje sadržavaju odgovore razrješivača bez ijedne adrese. Za svako pipovo
pokretanje podaci za testiranje čuvaju retke sa zahtjevima, izlazni kod, pipov tekst pogreške i
skraćeno izvješće: naziv paketa, verziju, naziv wheel datoteke i informaciju je li paket
zatražen, povučen ili ograničen s pomoću `Requires-Python`. Nikad ne čuva adresu za
preuzimanje, hash datoteke, adresu indeksa ni lokalnu putanju. Zabilježite ih ponovno
nakon promjene `lanes.json` ili datoteke sa zahtjevima:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Ponovno pokrenite bez pipa i mreže:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Podaci za testiranje „zastarjeli” su ako su se promijenili retci sa zahtjevima, verzija
Pythona, platforma ili nadjačavanja oznaka. Provjera vas o tome obavijesti, umjesto da
nagađa.

## Pokretanje testova

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testovi rade izvanmrežno. Provjeravaju i da nijedna isporučena datoteka ne sadrži URL,
vezu za preuzimanje, hash datoteke ni lokalnu putanju.

## Što provjera ne može utvrditi

- **Paketi Conda.** `pytorch`, `torchvision` i `opencv` u datotekama conda
  nisu pipovi paketi i ne provjeravaju se.
  `conda-pins-proxy` Skup samo traži od pipa da provjeri ista ograničenja verzija
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` i tako dalje). Conda
  međuverzije zasebne su, stoga taj skup smatrajte naznakom, a ne dokazom.
- **Hoće li se kod pokrenuti.** Skup koji se može razriješiti i dalje može izazvati pogrešku pri uvozu ili tijekom
  izvođenja. Upotrijebite `etc/notebook-tests` za pokretanje bilježnica.
- **Stvarno stanje u izvornom repozitoriju.** Rezultat opisuje indeks paketa koji je pip
  konfiguriran upotrebljavati. Na nekom drugom indeksu možda postoji noviji wheel paket, a indeks
  može kasniti za javnim registrom.
- **Javni CI.** Izvršitelji u GitHubovu hostingu koriste javni registar. Uspješno pokretanje
  ondje pokazuje što javni registar nudi. Ne dokazuje da indeks
  na vašem računalu nudi iste datoteke.
- **Paketi koji se instaliraju iz Gita.** Redci sa zahtjevima koji sadrže URL-ove ili putanje
  namjerno se odbijaju, pa datoteka sa zahtjevima ne može preusmjeriti provjeru na drugi indeks.

Ako prekinete pokretanje prije kraja, izbrišite mapu `.compat-check-work` koju ostavi
ili odaberite drugo mjesto pomoću `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->