# Ponovljivo izvršavanje bilježnica

Ovaj pokretač pomaže suradnicima pokazati koje su se ćelije bilježnice doista izvršile, koristeći
koju reviziju izvornog koda i koje Python okruženje. Sprema izvršene kopije bilježnica
i JSON izvješće, a da pritom ne zamjenjuje izvorne bilježnice.

Uspješno izvršavanje nije dokaz kvalitete modela. Pregledajte ciljeve učenja,
metodu evaluacije i izmjerene rezultate, kao i izvješće o izvršavanju.
Mape s prijevodima uvijek su izuzete.

## Pripremite izolirano okruženje

Upotrijebite verziju Pythona koju podržava lekcija koju pregledavate. Virtualno
okruženje drži svoje pakete odvojenima od paketa drugih lekcija i vašeg sustavskog
Pythona. Najprije instalirajte kompatibilne ovisnosti lekcije, a zatim alate
za testiranje iz ove mape.

Na primjer, iz korijena repozitorija u PowerShellu:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Za instalacije upotrijebite odobreni izvor paketa ili usmjeravajući omotač svoje organizacije.
Nemojte stavljati URL-ove internih izvora paketa ni vjerodajnice u datoteke requirements.
Pokretač ne instalira pakete niti preuzima PR kod umjesto vas.

Alati za testiranje ne uključuju PyTorch, TensorFlow, skupove podataka ni težine modela.
Za svaki nekompatibilni skup ovisnosti upotrijebite zasebno okruženje. Nemojte miješati
okruženja lekcija za TensorFlow i PyTorch samo da biste sve skupove pokrenuli jednom
naredbom.

## Pokrenite cijelu bilježnicu

Najprije pregledajte kod bilježnice: njegovo izvršavanje može preuzimati podatke, stvarati datoteke u
mapi lekcije i pristupati vašem okruženju. Pokretač nije izolirano okruženje.
Svaka bilježnica dobiva novu jezgru koja upotrebljava istu izvršnu datoteku Pythona kojom se pokreće
pokretač, neovisno o spremljenom nazivu jezgre bilježnice.

Korijen izvornog koda može biti ova radna kopija ili zasebna radna kopija točne revizije PR-a.
Odaberite novi direktorij za dokaze **izvan** te radne kopije:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Upotrijebite `--notebook` više puta da biste pokrenuli nekoliko bilježnica. Umjesto toga možete odabrati
jedan unaprijed definirani skup:

| Skup | Obuhvat izvornog koda | Povezani PR |
|---|---|---|
| `nlp` | Sedam NLP bilježnica za PyTorch, uključujući GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | DQN za CartPole | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER za PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Uvod u Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Ugradnje Gensima | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Ovi skupovi navode putanje, a ne odobrene ili spojene implementacije. Bilježnica koja
nedostaje u odabranoj radnoj kopiji izričito će uzrokovati pogrešku, a neće biti preskočena.
Usmjerite `--root` na odgovarajuću pregledanu radnu kopiju PR-a prilikom testiranja dodatka.
Zadržite skriptu za testiranje na ovoj grani i pokrenite je nad tim zasebnim izvorom:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` je ograničenje u sekundama **po ćeliji**, uključujući ćelije za treniranje/i preuzimanje
ćelijama. Pogreška ili prekoračenje vremena uzrokuje izlaznu vrijednost različitu od nule i čuva
djelomično izvršenu bilježnicu. Postojeći direktoriji s dokazima nikad se ne prepisuju.
Oznake bilježnice kao što su `skip-execution` ili `raises-exception` ne skrivaju pogreške.

## Ispravno tumačite rezultate kratkog probnog izvršavanja

Kratko probno izvršavanje pokreće samo nekoliko prvih nepraznih ćelija koda. Može brzo otkriti
pogrešku pri uvozu ili postavljanju okruženja, ali ne dokazuje da treniranje,
evaluacija ili kasnije vježbe funkcioniraju.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Izvješće navodi `smoke_passed`, nikad `passed`, čak i ako je bilježnica kraća
od ograničenja kratkog probnog izvršavanja. Potpuno izvršavanje nikad ne prihvaća `--max-cells`. Nijedan način rada
ne prepisuje tiho modele, ne smanjuje broj epoha niti zamjenjuje nedostupne resurse.

## Protumačite dokaze

Pročitajte `report.json` zajedno s izvršenim bilježnicama u `notebooks/`.
Izvješća uključuju Git reviziju i oznaku nečistog radnog stabla, SHA-256 sažetke izvornog koda, izvršnu datoteku
verziju/verzije instaliranih paketa, zatraženo sjeme/uređaj, broj ćelija
proteklo vrijeme, dosljednost ovisnosti i pogreške pri izvršavanju.

Pokretač briše spremljene izlaze prije izvršavanja, zahtijeva da `pip check` uspješno prođe,
prema zadanim postavkama upotrebljava postavke CUDA-e vidljive CPU-u te postavlja sjeme za Python i sve instalirane
NumPy/i pakete PyTorcha prije svake bilježnice. Upotrijebite `--device auto` kako biste zadržali vidljivost GPU-a u svom okruženju i
za promjenu početnog sjemena. Kod bilježnice `--seed` može nadjačati te postavke; zabilježite njegovo ponašanje. Sama slučajna sjemena ne
jamče jednake rezultate na različitom hardveru, s različitim verzijama paketa ili skupovima podataka.
Za ponovljivost upotrijebite čistu radnu kopiju i sačuvajte specifikaciju kompatibilnog okruženja

kao i popis verzija. Oznaka nečistog radnog stabla upozorava da
sama predaja ne može reproducirati izvorni kod: sačuvajte i pregledanu zakrpu.
Popisi paketa sadrže nazive
i verzije, a ne URL-ove privatnih registara./Izlazi izvršavanja i poruke o pogreškama i dalje mogu sadržavati osjetljive podatke;
pregledajte artefakte prije nego što ih podijelite.
Za pregledane doprinose provedite i ove dodatne provjere:

Područje

| Dokazi koje treba provjeriti osim uspješnog izvršavanja | Ovisnosti NLP-a |
|---|---|
| Podržana verzija Pythona, uredno razrješavanje ovisnosti, modeli koji su doista upotrijebljeni i sva izostavljena preuzimanja unaprijed treniranih vektora. Izmijenjeno ili djelomično izvršavanje nije neizmijenjeno potpuno izvršavanje. | DQN |
| Nagrade pri treniranju | nagrade pri evaluaciji, broj epizoda, sjeme i izmjereno vrijeme izvođenja na CPU-u. Nemojte zaključivati da je došlo do konvergencije samo zato što nije bilo iznimki./NER |
| Dosljedno postupanje s nevaljanim | ili osirotjelim BIO oznakama između dekodera entiteta i evaluacije; mali izričit primjer te rezultati na razini entiteta za izdvojeni skup./Lightning |
| Stvarni pozivi petlji za treniranje, validaciju i testiranje; izlaz zapisivača | i iscrtavanja grafikona./ne izvršava testnu petlju. `trainer.fit(...)` Gensim |
| Članci koji sadrže samo nepoznate riječi, prazno grupiranje u serije i neovisna početna ugradivanja za svaku usporedbu. | Pokretač bilježi što se dogodilo; ne potvrđuje automatski valjanost tih |

znanstvenih provjera niti proglašava nepodržane kombinacije paketa sigurnima.
Testirajte alat za testiranje

## Testovi pokretača izvršavaju sićušne generirane bilježnice u privremenim Git repozitorijima.

Dodatni testovi logike lekcija učitavaju stvarne definicije iz bilježnica za uvod u
PyTorch i genetske algoritme, uz lagane zamjene za tenzore
gdje je to potrebno. Potrebne su im ovisnosti alata za testiranje, ali ne i ML paketi,
skupovi podataka ni preuzimanja modela.
Testovi obuhvaćaju očuvanje izvornog koda, odabir radnog

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

direktorija tumača,/nove jezgre, vidljive pogreške i prekoračenja vremena u ćelijama, nedostajuće bilježnice, izričito
izvješćivanje o kratkom probnom izvršavanju, sukobe ovisnosti i izuzete putanje.
Provjere lekcija obuhvaćaju ažuriranja parametara
i gradijenata, povratno pretraživanje za problem N-kraljica te/izlaz PyTorchovih modela za segmentaciju. Za posljednje provjere čitaju izvorni kod
bilježnice i provjeravaju vraćaju li modeli sirove rezultate, kako očekuju funkcija gubitka i
prag maske. One ne potvrđuju stvarno izvršavanje PyTorcha ni
konvergenciju treniranja.
Regresijski testovi NLP pomoćnih funkcija i NER-a dodatno zahtijevaju NumPy iz ovisnosti lekcije,

ali ne zahtijevaju PyTorch, TensorFlow, skupove podataka ni preuzimanja modela:
Ovi testovi učitavaju stvarne pomoćne funkcije i ćelije bilježnice za pripremu

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

i evaluaciju/uzoraka. Lagane zamjene za okvire provjeravaju gubitke ponderirane brojem uzoraka, nepoznate
tokene, podjele rečenica za izdvojeni skup i maske za nadopunjavanje; potpuno izvršavanje okvira
ostaje zaseban korak validacije.
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->