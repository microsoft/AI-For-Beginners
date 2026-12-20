# Usporedba embeddinga s lokalnim modelom

Dobro došli! Ovaj neobavezni dodatak prati [lekciju 14, Embeddings](../../5-NLP/14-Embeddings/README.md). Omogućuje vam da isprobate **model za embedding** (model koji pretvara rečenicu u niz brojeva) na vlastitom računalu uz Foundry Local. Za ovaj postupak ne trebate račun ni ključ, ništa ne plaćate, a model se ne preuzima dok ne pristanete.

Usporedit ćete dva načina mjerenja sličnosti dviju rečenica. Prvi je običan **skup riječi** koji samo broji zajedničke riječi. Drugi je pravi embedding model. Oba se ocjenjuju na istih 20 izmišljenih pitanja za podršku polaznicima, kako biste sami vidjeli gdje svaki od njih griješi.

Nijedna druga lekcija ne ovisi o ovoj, pa je sada možete preskočiti i vratiti joj se kad god želite.

## Što ćete naučiti

* Kako pretvoriti tekst u vektore pomoću lokalnog embedding modela i kako izgleda vektor od 1024 broja
* Kako izmjeriti sličnost dvaju tekstova pomoću **kosinusne sličnosti**
* Kako u nekoliko redaka Pythona izraditi osnovni model skupa riječi za usporedbu s embedding modelom
* Kako ocijeniti metodu pomoću **najbližeg susjeda, izostavljanjem jednog primjera**, i zašto rezultat treba imati *nazivnik* („15 od 20”, a ne samo postotak)
* Kako ručno pregledati jedan pogrešan odgovor i odlučiti tko je pogriješio: metoda, oznaka ili podaci

## Nekoliko pojmova

| Riječ | Što ovdje znači |
|---|---|
| embedding | niz brojeva koji predstavlja značenje teksta, a izradio ga je model |
| vektor | bilo koji niz brojeva; ovdje 1024 broja za embedding i 232 broja pojavljivanja riječi za skup riječi |
| kosinusna sličnost | broj od -1 do 1 koji označava koliko su vektori usmjereni u istom smjeru; veći broj znači veću sličnost |
| skup riječi | brojanje učestalosti pojavljivanja svake riječi uz zanemarivanje redoslijeda |
| najbliži susjed | naj *sličnija* stavka |
| izostavljanje jednog primjera | svako se pitanje uspoređuje s preostalih 19, nikad sa samim sobom |
| točna oznaka | odgovor za koji smo odlučili da je točan prije nego što je ijedna metoda vidjela pitanje |
| nazivnik | ukupan broj stavki u rezultatu: u izrazu „15 od 20” nazivnik je 20 |
| alias | kratki naziv modela u katalogu Foundry Local |

## Prije početka

| Što vam treba | Pojedinosti |
|---|---|
| Python | od 3.11 do 3.14, raspon koji navodi zaključani SDK |
| Prostor na disku | oko 300 MB za Pythonove pakete i dodatnih 495 MB za preuzimanje modela (u našem pokretanju zauzimao je 511 MB na disku) |
| Memorija | u našem pokretanju skripta je na vrhuncu upotrijebila oko 1,6 GB (1556 MB) |
| Vrijeme | računajte na nekoliko minuta. U našim pokretanjima ugradnja 36 rečenica na CPU-u trajala je od 32 do 53 sekunde, a cijela skripta od 37 do 58 sekundi, uz već preuzet model |
| Račun, ključ ili plaćanje | ništa od toga |
| Testirano na | prijenosnom računalu sa sustavom Windows 11 x64, pri izvođenju modela na CPU-u (pogledajte odjeljak Razlike među platformama) |

Ako još niste postavili Python za ovaj tečaj, počnite s uputama [Kako pokrenuti kod](../../0-course-setup/how-to-run.md).

## Instalacija

Otvorite terminal u ovoj mapi (`lessons/X-Extras/X4-Embeddings`) i izradite **virtualno okruženje**, privatnu mapu paketa.

U sustavu Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

U sustavu macOS ili Linux (testirali smo samo naredbe za Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` sadrži jedan redak: `foundry-local-sdk==2.4.1; python_version < "3.15"`. `==` namjerno fiksira jednu verziju: to je verzija koju smo testirali, a [lekcija X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) objašnjava zašto novija verzija nije automatski bolja. Ovaj laboratorij nismo isprobali sa SDK-om 2.5.0. Oznaka `python_version < "3.15"` zaustavlja pip ako se pokrene u verziji Pythona koju SDK ne podržava, a skripta se zatim zaustavlja uz jasnu poruku. Paket je `foundry-local-sdk`; paket pod nazivom `foundry-local` nešto je drugo.

## Prije preuzimanja

Model je velika datoteka, zato ga ovaj laboratorij nikad ne preuzima bez vašeg znanja. Najprije provjerite što nudi vaš katalog (ovo ništa ne preuzima):

```powershell
python 01_compare_embeddings.py --list
```

*Primjer izvođenja od 2026-12-12 na prijenosnom računalu sa sustavom Windows 11 x64, Python 3.13.14 i SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Upotrijebite manji model. Model 8b više je od deset puta veći, a nismo ga pokretali. Namjerno nema zadanog aliasa: vi birate model.

Zatim pokrenite skriptu s aliasom. Ako model nedostaje, a niste pristali na preuzimanje, skripta ispisuje pojedinosti, navodi da ništa nije preuzeto i zaustavlja se s izlaznim kodom 2:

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

Da biste pristali, dodajte zastavicu. Preuzimanje se obavlja jednom:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Napomena o provjeri modela u tečaju

Tečaj ima provjeru modela prije pokretanja [modela](../../../etc/model-preflight/README.md) koja provjerava model prije nego što ga lekcija upotrijebi. Za `qwen3-embedding-0.6b` prihvatila je podatke iz kataloga (varijantu za CPU, 495 MB, `apache-2.0`, javni izvor), no njezine aktivne provjere mogu testirati samo model za čavrljanje ili model za pozivanje alata. Nije mogla testirati embedding model, a nikad ništa ne preuzima. Zato je aktivna provjera za ovaj laboratorij sam laboratorij: ova skripta odbija model čiji zadatak nije `embeddings` ili čija licenca nije `apache-2.0` ili `mit`, a mi smo je jednom pokrenuli sa stvarnim modelom (pogledajte odjeljak Što smo testirali).

## 1. korak: prvo predvidite

Otvorite `support_questions.json`. Sadrži 20 izmišljenih pitanja, svako s točnom oznakom: `setup`, `notebook`, `concept`, `ethics` ili `other`. Primjerice, pitanje „Koja je razlika između prenaučenosti i podnaučenosti?” ima oznaku `concept`.

Prije nego što išta pokrenete, zapišite svoju procjenu: od 20 pitanja, koliko će ih imati najbližeg susjeda s *istom* oznakom, za skup riječi i za embedding model? Zatim pokrenite laboratorij i usporedite rezultate.

## 2. korak: pokrenite

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Skripta izvodi pet koraka ovim redoslijedom:

1. ispisuje pojedinosti o modelu i provjerava ih;
2. ugrađuje 20 pitanja i 16 rečenica iz `pairs.json` u jednom zahtjevu te ispisuje oblik i vrijeme;
3. izrađuje vektor skupa riječi za iste tekstove (rječnik od 232 riječi);
4. za svako pitanje pronalazi najsličnije *drugo* pitanje za svaku metodu i provjerava točne oznake;
5. ispisuje rezultat svake metode, tablicu parova i pitanja koja treba pregledati.

Korisne mogućnosti: `--limit 10` upotrebljava samo prvih 10 pitanja (rezultat se tada računa od 10), a `--results-json out.json` sprema rezultate i vremena, bez vektora.

*Primjer izvođenja (ulomak), prijenosno računalo sa sustavom Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

U četiri pokretanja na istom računalu oba su rezultata bila jednaka (7 od 20 i 15 od 20); mijenjala su se samo vremena. Ovo je **jedan** mali eksperiment: pogledajte odjeljak Iskrena ograničenja.

## 3. korak: isto značenje ili iste riječi?

`pairs.json` sadrži 8 izmišljenih parova rečenica. Četiri dijele značenje, ali imaju malo zajedničkih riječi (`same_meaning`), a četiri dijele riječi, ali ne i značenje (`shared_words`). Skripta za oba načina ispisuje kosinusnu sličnost svakog para:

| Par | Vrsta | Skup riječi | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Za četiri para `same_meaning` embedding je svaki put dao veću vrijednost od skupa riječi. Za p05 i p06 skup riječi dao je veću vrijednost, iako se značenja razlikuju. Pažljivo pogledajte p07 i p08: embedding je za p07 dao rezultat 0.964, što je visoko za par koji smo označili kao *ne* sa zajedničkim značenjem. To je rezultat vrijedan proučavanja, a ne skrivanja: otvorite `pairs.json` i odlučite jesu li pogrešni par, naša oznaka ili model. Imajte na umu i da se kosinusne vrijednosti različitih modela temelje na različitim ljestvicama, pa 0.6 jednog modela ne znači isto što i 0.6 drugog.

## 4. korak: ručno pregledajte jednu pogrešku

U našem pokretanju embedding metoda imala je 5 pogrešaka: q03↔q04, q06, q08 i q10. Primjerice, q03 („Koja je razlika između prenaučenosti i podnaučenosti?”, s točnom oznakom `concept`) imao je q04 („Kako skup podataka za učenje koji nedovoljno predstavlja neke skupine može dovesti do nepravednih rezultata?”, s točnom oznakom `ethics`) za najbližeg susjeda, uz kosinusnu vrijednost 0.581, a q04 je pokazivao natrag na q03. Oba su pitanja o tome kako model uči iz podataka, pa se može raspravljati o njihovim oznakama.

Odaberite jednu vlastitu pogrešku i postavite tri pitanja: je li *model* pogriješio, je li *oznaka* upitna ili su *podaci* premaleni da bi metoda pronašla boljeg susjeda? Za svako napišite jednu rečenicu. Samo je prvo pitanje pogreška modela.

## Kako čitati izlaz

* **Rezultat je broj koji se računa prema nazivniku.** „15 od 20” znači da je 15 od 20 pitanja imalo najbližeg susjeda s istom oznakom.
* **Svaki `ERR` redak** prikazuje pitanje, njegova najbližeg susjeda i kosinusnu vrijednost. Provjerite točnu oznaku susjeda.
* **Skripta namjerno završava upozorenjem:** riječ je o jednom pokretanju na malom skupu koji ne pokazuje koja je metoda bolja.

## Vježbe

1. **Promijenite rječnik.** U datoteci `embedding_tools.py`, pronađite `tokenize` i uklonite riječi `the`, `a`, `is`, `how` i `i`. Pokrenite izvanmrežne testove, a zatim laboratorij. Je li se promijenio rezultat skupa riječi? Navedite ga zajedno s nazivnikom.
2. **Napišite novi par.** Dodajte deveti par u `pairs.json` za koji očekujete da će skup riječi pogriješiti, a embedding pogoditi. Pokrenite laboratorij. Je li vaša pretpostavka bila točna?
3. **Promijenite oznaku.** Kopirajte `support_questions.json` u novu datoteku, promijenite jednu točnu oznaku za koju mislite da je upitna i pokrenite s `--questions your-file.json`. Kako se promijenio rezultat i što vam to govori o rezultatu na skupu od 20 stavki?
4. **Upotrijebite `--limit`.** Pokrenite s `--limit 10`. Zašto se rezultat od 10 ne može usporediti s rezultatom od 20?
5. **Isprobajte drugi model.** Ako imate 5773 MB slobodnog prostora na disku, pokrenite `--list` a zatim alias 8b s `--consent-download`. Usporedite *vrste* pogrešaka. Nikad ne uspoređujte vektor jednog modela s vektorom drugog.

## Iskrena ograničenja

* **20 je pitanja premalo za mjerilo usporedbe.** Jedan točan odgovor više ili manje mijenja rezultat za 5 postotnih bodova. Pitanja su napisali isti autori koji su dodijelili oznake.
* **Jedno pokretanje ne dokazuje koja je metoda bolja.** Rezultat vrijedi za ovaj model, ove podatke i ovo računalo.
* **Ovdje je skup riječi najjednostavniji mogući osnovni model.** Bolji osnovni model (primjerice, onaj koji veću težinu daje rijetkim riječima) mogao bi biti bolji, ali takav nismo testirali.
* **Vektori različitih modela ne mogu se međusobno** uspoređivati jer brojevi predstavljaju različite stvari.
* **Samo izmišljeni podaci.** Nemojte lijepiti stvarne poruke učenika ni povjerljive podatke u model ako nemate pravo na to. Upiti ostaju na vašem računalu jer skripta ne upotrebljava mrežne pozive za pretvaranje teksta u vektore. Preuzimanje modela upotrebljava mrežu, a SDK se i dalje može povezivati s mrežom radi vlastitih komponenti. Nismo pregledali mrežni promet.
* **Provjerite licencu.** Laboratorij prihvaća samo modele čiji metapodaci navode `apache-2.0` ili `mit`. Metapodaci su tvrdnja izdavača.

## Troškovi i sigurnost

| Stavka | Što očekivati |
|---|---|
| Novac | ništa. Nisu potrebni račun, ključ ni hostana usluga |
| Preuzimanje | jednom, oko 495 MB za `qwen3-embedding-0.6b` (oko 511 MB na disku u našem izvođenju) |
| Memorija | oko 1,6 GB u vršnoj potrošnji u našem izvođenju |
| Vrijeme procesora | 32 do 53 sekunde za pretvaranje 36 rečenica u vektore u naša četiri izvođenja |
| Mjesto pohrane modela | u mapi predmemorije nazvanoj prema laboratoriju: `.ai-for-beginners-x4` u vašoj korisničkoj mapi ako ne navedete `--cache-dir` |
| Kako ga izbrisati | zatvorite sve programe koji ga upotrebljavaju, a zatim izbrišite tu mapu. U sustavu Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. U sustavima macOS ili Linux: `rm -rf ~/.ai-for-beginners-x4`. Najprije provjerite put jer se brisanje ne može poništiti |

## Otklanjanje poteškoća

| Što vidite | Zašto se to događa | Što učiniti |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Ili pip ispisuje `Ignoring foundry-local-sdk: markers ...` | Vaša je verzija Pythona novija od verzija koje SDK podržava | Stvorite virtualno okruženje s Pythonom od 3.11 do 3.14 i ponovno instalirajte |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK nedostaje u okruženju iz kojeg se pokreće skripta | Instalirajte preduvjete u to okruženje |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias je pogrešno napisan ili ga nema u vašem katalogu | Pokrenite `--list` i iz njega kopirajte alias. Ništa nije preuzeto |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Ovo je korak za davanje suglasnosti, a ne pogreška | Prihvatite s `--consent-download` |
| `cached: False` iako ste već preuzeli model | SDK je tražio model u drugoj mapi | Dodajte `--cache-dir <folder with your downloaded models>` |
| Izvođenje traje minutu ili dulje | Pretvaranje u vektore na procesoru je sporo, a zauzeto računalo još je sporije | Pričekajte i zatvorite programe koji vam nisu potrebni |
| Vaši se rezultati razlikuju od primjera | Druga verzija SDK-a, datoteke modela ili hardver | Usporedite brojeve *s njihovim nazivnicima* i vrste pogrešaka |

## Razlike među platformama

Foundry Local podržava Windows, macOS (Apple silicon) i Linux, prema Microsoftovoj dokumentaciji. **Ovaj smo laboratorij izvodili na prijenosnom računalu sa sustavom Windows 11 x64, a model je radio na procesoru.** Nismo ga izvodili na sustavima macOS ili Linux niti smo upotrebljavali inačice za GPU ili NPU. Laboratorij namjerno traži inačicu za procesor kako bi svi polaznici imali istu vrstu izvođenja.

Stranica Microsoft Learn „Generiranje tekstnih vektorskih prikaza uz Foundry Local” prikazuje noviji način čitanja (jednog `embedding.dimensions` svojstva). To svojstvo ne postoji u fiksnoj verziji SDK-a 2.4.1 pa ovaj laboratorij sam dekodira sirove brojeve, u `01_compare_embeddings.py`. Ako prijeđete na noviji SDK, ponovno pokrenite izvanmrežne testove i laboratorij.

## Što smo testirali, a što nismo

| Što | Kako | Status |
|---|---|---|
| Matematiku, vreću riječi, najbližeg susjeda, bodovanje, oblikovanje, prilagodnik za SDK s lažnim SDK-om, tijek davanja suglasnosti i dokumente | Izvanmrežni testovi, bez SDK-a i bez modela: `python -W error -m unittest discover -s tests`, u sustavu Windows 11 x64 | Izvršeno: prošlo je 70 testova na Pythonu 3.11.18, 3.12.16, 3.13.14 i 3.14.10 |
| Stvarni model | Skripta, Windows 11 x64, procesor, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: četiri izvođenja, prvo je uključivalo preuzimanje | Izvršeno |
| `--list`, nepoznati alias i grana za davanje suglasnosti (prazna mapa predmemorije, ništa nije preuzeto) | Python 3.13.14 | Izvršeno |
| Model 8b | | **Nije pokrenuto** |
| macOS, Linux, GPU i NPU | | **Nije pokrenuto** |
| SDK 2.5.0 | | **Nije pokrenuto** |
| Naredbe bash u ovom README-u | | **Nije pokrenuto** |
| Predprovjere iz tečaja za ovaj model | Provjere kataloga su prošle; aktivne provjere ne primjenjuju se na model za vektorsko ugrađivanje (pogledajte napomenu iznad) | Djelomično pokrenuto |

## Pokrenite izvanmrežne testove

```powershell
python -W error -m unittest discover -s tests
```

Ne trebaju SDK ni model, a traju manje od sekunde.

## Što dalje

Ako umjesto toga želite isprobati hostani model, pogledajte dodatni sadržaj [Microsoft Foundry](../X3-Foundry/README.md). Za taj su pristup potrebni pretplata na Azure i mogući troškovi, a ovaj laboratorij ne ovisi o njemu. Da biste lokalno pokrenuli mali model za čavrljanje, pogledajte dodatni sadržaj [Foundry Local](../X2-FoundryLocal/README.md).

## Datoteke u ovoj mapi

| Datoteka | Što je to |
|---|---|
| `README.md` | Ovaj laboratorij |
| `01_compare_embeddings.py` | Skripta naredbenog retka i prilagodnik za Foundry Local |
| `embedding_tools.py` | Pomoćni kod: kosinus, vreća riječi, najbliži susjed, bodovanje, oblikovanje |
| `support_questions.json` | 20 izmišljenih pitanja s njihovim točnim oznakama (ista datoteka kao u X2) |
| `pairs.json` | 8 parova izmišljenih rečenica |
| `requirements.txt` | Fiksirana verzija SDK-a |
| `tests/test_tools.py` | Izvanmrežni testovi pomoćnog koda i podataka |
| `tests/test_lab.py` | Izvanmrežni testovi skripte s lažnim SDK-om |
| `tests/test_docs.py` | Izvanmrežni testovi koji usklađuju ovaj README i kod |

## Reference

* [Generiranje tekstnih vektorskih prikaza uz Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Što je Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Referenca za Foundry Local SDK](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lekcija 14: Vektorska ugrađivanja](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->