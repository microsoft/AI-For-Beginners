# Prethodne provjere modela

Dvije male provjere koje suradniku pomažu dokazati, datiranim dokazima, da se
model može upotrebljavati u lekciji. Pokrenite jednu prije nego što se uzorak koji ovisi o modelu
spoji ili objavi te sačuvajte njezin izlaz uz zahtjev za povlačenje.

| Alat | Na koje pitanje odgovara | Datoteka |
|---|---|---|
| Prethodna provjera životnog ciklusa | Poslužuje li se ovaj model u oblaku, na ovoj točnoj verziji, u ovoj regiji i vrsti implementacije, i dalje šest kalendarskih mjeseci nakon datuma pregleda? | `lifecycle_preflight.py` |
| Prethodna provjera Foundry Local | Može li se ovaj alias za Foundry Local upotrebljavati u lekciji na računalu s fiksiranom verzijom SDK-a? | `foundry_local_preflight.py` |

Oba alata upotrebljavaju samo standardnu biblioteku Pythona. Svaki je skup običnih
funkcija koje uzimaju referentni datum i podatke te vraćaju odluku s
razlozima, uz tanko sučelje naredbenog retka. Prethodna provjera životnog ciklusa čita dvije JSON datoteke
koje joj zadate i ne uspostavlja mrežnu vezu. Prethodna provjera Foundry Local čita
spremljene datoteke kataloga; samo neobavezna `--live` provjera koristi instalirani SDK.
Nijedan alat ne preuzima model niti pokreće uslugu Foundry Local.

| Izlazni kod | Odluka | Značenje |
|---|---|---|
| 0 | PRIHVAĆENO | Svaka je stavka prošla sva pravila. |
| 1 | ODBIJENO | Barem jedno pravilo odbacilo je stavku. |
| 2 | NIJE IZVRŠENO | Ništa nije dokazano: nije bilo podataka, alata ni prijave. To nije neuspjeh ni odobrenje. Naredbeni redak koji se ne može raščlaniti također završava kodom 2. |

Svaki alat ispisuje rezultat JSON-a na standardni izlaz, a kratak sažetak na standardnu pogrešku. U
PowerShellu očitajte izlazni kod iz `$LASTEXITCODE`. `--output PATH` također zapisuje
JSON u datoteku kodiranja UTF-8.

Prihvaćeni rezultat datirani je zapis, a ne jamstvo. Pružatelji mogu promijeniti
raspored, uključujući hitno povlačenje. Ponovno pokrenite prethodnu provjeru
prije spajanja i objave, zatim svaki mjesec te odmah nakon obavijesti o životnom ciklusu.
Namjerno ne postoji popis „sigurnih” modela:
dokaz je sama odluka. Prethodne provjere ne provjeravaju dozvole, kvotu,
veze ni podršku alata u implementaciji u oblaku.

## Pokrenite testove

Iz korijena repozitorija:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testovima nisu potrebni mreža, pretplata na Azure ni Foundry Local. Upotrebljavaju
datoteke iz `fixtures/` i lažne objekte te ne prolaze ako prethodna provjera otvori
mrežnu vezu. Prolaze u Pythonu 3.10, 3.11, 3.12, 3.13, 3.14 i 3.15.2
(pokreću se samo u sustavu Windows, 2026-12-12). Neki testovi stvaraju kratkotrajne `scratch-*`
mape pokraj testnih datoteka i uklanjaju ih; izbrišite sve koje ostanu nakon
prekinutog pokretanja.

## Prethodna provjera životnog ciklusa

### Što odlučuje

Za svaki objavljeni uzorak prethodna provjera uzima n-torku modela, točne verzije,
lokacije, vrste implementacije i pravila nadogradnje te je uspoređuje sa zapisom o životnom ciklusu.
Skrivene ovisnosti (ocjenjivač, model alata, definicija agenta ili
usmjerivač) podliježu istim pravilima, a ovisnost koja ne prođe provjeru uzrokuje odbacivanje uzorka. Naziv
implementacije ili varijabla okruženja nisu identitet modela: zabilježite
na što se razrješavaju.

Granični datum jest referentni datum uvećan za šest kalendarskih mjeseci, pri čemu se datum ograničava na zadnji dan mjeseca: 2026-12-11 daje 2027-06-11, a 2026-08-31 daje 2027-02-28. Uzorak
prihvaća se samo kada su i obustava i povlačenje
strogo nakon graničnog datuma. Prekretnica koja pada na granični datum uzrokuje odbacivanje. Nakon
povlačenja, zahtjevi modelu vraćaju
. `410 Gone`.

Alat ne prihvaća neprovjerene rezultate. Odbijanje ima jednu od dvije vrste:

| Vrsta | Kada | Što suradnik može učiniti |
|---|---|---|
| isključen | Dokazi upućuju na to da model nije prikladan: pretpregledna, zastarjela, u postupku obustave, obustavljena ili povučena faza, prekretnica unutar razdoblja ili pravilo nadogradnje odnosno implementacija koja može prijeći na drugu verziju. | Odaberite drugi model. |
| neprovjeren | Dokazi nedostaju, zastarjeli su, proturječni su ili se odnose na drugu regiju, vrstu implementacije ili verziju; ili je datum samo donja granica koja nije nakon graničnog datuma. | Ispravite dokaze ili ponudite samo lokalnu vježbu. |

### Donje granice i faze

Zapis može označiti datum kao donju granicu, što znači „ne prije od”. Donja
granica koja je nakon graničnog datuma prolazi; ona koja je na taj datum ili prije njega neprovjerena je jer
nije poznato je li stvarni datum kasniji. Donje granice dopuštene su samo kada zapis
navodi `cloud` kao `public` i `fine_tuned` kao `false`. Hoće li se
izdavač pridržavati iznimnog životnog ciklusa, odlučuje recenzent, a ne
alat.

Nemojte izvoditi donju granicu samo iz izračuna na temelju pravila. Objavljeni
datum povlačenja za `gpt-5.2` verziju `2025-12-11` jest 2027-06-08, tri dana prije
datuma verzije uvećanog za 18 mjeseci (2027-06-11), pa datum izračunat na temelju
pravila može biti kasniji od stvarnog datuma. Donju granicu zabilježite samo ako je
jamči neki dokument i navedite taj dokument u dokazima.

Samo `GenerallyAvailable` (ili `GA`) prolaze. API za modele može prijaviti i
`Stable`, što prethodna provjera smatra neprovjerenim: potvrdite fazu u rasporedu povlačenja i zabilježite
uz dokaze. `GenerallyAvailable` .

### Ulazni podaci

Dvije JSON datoteke. Primjeri u `fixtures/lifecycle/` prikazuju sva polja.

Inventar je objekt s `samples` popisom (može se upotrijebiti i samostalan popis), po jednim
unosom za svaki objavljeni uzorak:

| Polje | Značenje |
|---|---|
| `sample_path` | Datoteka bilježnice, skripte ili lekcije koja upotrebljava model. |
| `publisher` | Neobavezno. Izdavač modela. |
| `model` | Naziv modela kako ga objavljuje pružatelj. |
| `version` | Točna pregledana verzija. `latest`, `default`, `auto` i prazna vrijednost odbacuju se. |
| `location` | Regija Azure implementacije. |
| `deployment_type` | SKU implementacije, na primjer `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` prihvaća se i). Pravilo koje može premjestiti implementaciju na drugu verziju odbacuje se. |
| `resolved_version` | Neobavezno. Verzija koju implementacija trenutačno poslužuje. Vrijednost koja se razlikuje od `version` odbacuje se kao pomaknuti alias. |
| `dependencies` | Neobavezno. Skrivene ovisnosti, svaka s `role` i istim poljima n-torke, na primjer modelom ocjenjivača. |

Podaci o životnom ciklusu objekt su s `records` popisom (može se upotrijebiti i samostalan popis)
i `authenticated`:

| Polje | Značenje |
|---|---|
| `model`, `version`, `location`, `deployment_type` | N-torka koju zapis opisuje. Zapis za drugu regiju ili vrstu implementacije nije dokaz za ovu. |
| `cloud`, `fine_tuned` | Oba su potrebna da bi se dopustila donja granica: `public` i `false`. |
| `stage` | `GenerallyAvailable` ili `GA` prolaze. `Preview` i `Legacy` isključuju se, kao i `Deprecating`, `Deprecated` i `Retired`. |
| `deprecation_date`, `retirement_date` | Datum kao što je `2027-06-08` ili datum i vrijeme. Nedostajuća ili nevaljana vrijednost smatra se neprovjerenom. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` kada je datum samo donja granica. |
| `deprecation_evidence`, `retirement_evidence` | Tekst koji navodi izvor svakog datuma. Obavezno. |
| `sources` | Barem jedan izvor: poveznica na dokumentaciju ili pokrenuta naredba. |
| `checked_utc` | UTC datum očitanja podataka. Provjera starija od jednog kalendarskog mjeseca u odnosu na referentni datum smatra se zastarjelom. |
| `authenticated` | Samoprijavljeno: prethodna provjera to ne može provjeriti. `false` znači da su podaci izvezeni bez prijave; to nije dokaz i pokretanje ima status NIJE IZVRŠENO. |

### Pokrenite je

Navedite `--reference-date` kako bi izlaz bio jednak svakog dana; izostavite ga
da biste upotrijebili današnji datum u UTC-u.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

Regresijski inventar sadrži `gpt-5.2` verziju `2025-12-11`, `gpt-4o-mini`
verziju `2024-07-18` i Mistralov model čija se obustava spominje samo u fusnoti rasporeda. Sva tri odbacuju se tog datuma:
.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

Podaci izvezeni bez prijave nisu dokaz. Pokretanje ima status NIJE
IZVRŠENO i ne uspostavlja mrežnu vezu:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Da biste pregledali vlastite uzorke, usmjerite istu naredbu na vlastite datoteke:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Prazan inventar, nedostajuća ili nečitljiva datoteka te datoteka životnog ciklusa bez
zapisa također imaju status NIJE IZVRŠENO jer ništa nije provjereno.

### Pročitajte rezultat

Svaki uzorak dobiva jedan zapis pregleda u JSON `review_records` popisu. Zalijepite
zapis u zahtjev za povlačenje.

| Polje zapisa pregleda | Ključ JSON-a |
|---|---|
| Put uzorka | `sample_path` |
| Model i verzija | `model`, `version` i `resolved_version` |
| Lokacija | `location` i `deployment_type` |
| Faza | `stage` |
| Dokazi za obje prekretnice | `deprecation.evidence` i `retirement.evidence`, svaki sa svojim `date` i `basis` (`exact` ili `lower_bound`) |
| Izvori | `sources` |
| Datum provjere u UTC-u | `checked_utc` |
| Recenzent | `reviewer` |
| Granični datum | `cutoff` |
| Odluka | `decision`, `rejection_kind` i `reasons` |
| Sljedeći pregled | `next_review`: mjesec dana nakon referentnog datuma ili ranije ako se prekretnica uskoro nađe unutar razdoblja. Ima ga samo prihvaćeni uzorak. |

Ključ najviše razine `network_calls` uvijek je `0`. To je konstanta, a ne
mjerenje: zaštitni testovi provjeravaju da nijedan alat ne uvozi mrežni modul
i da se tijekom pokretanja ne otvara nijedna utičnica.

### Prikupite podatke samo za čitanje

Upotrebljavajte izvore samo za čitanje i navedite ih u `sources`:

- Raspored povlačenja modela i pravila povlačenja na Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  i
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Regionalni popis modela (Models - List, API 2024-10-01), koji izvješćuje o
  `lifecycleStatus` i `deprecation.inference`, datumu povlačenja:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI upit `az cognitiveservices model list --location <region>`
  čita metapodatke modela po regijama. Oblik njegova izlaza nije provjeren za ovaj
  alat, stoga ručno kopirajte vrijednosti u JSON i navedite naredbu kao
  izvor.

Prema referentnim informacijama o dozvolama na Learn, za popis modela potrebna je dozvola
`Microsoft.CognitiveServices/locations/models/read` , a za popis implementacija
potrebna je dozvola `Microsoft.CognitiveServices/accounts/deployments/read`. Ugrađena
uloga Čitač ima `*/read` na upravljačkoj ravnini pa pokriva oboje. To je preuzeto
iz dokumentacije; nije isprobano na pretplati.

U te datoteke nikada ne stavljajte ključeve, tokene, ID-ove klijenata ili pretplata ni krajnje točke.
Testovi pretražuju datoteke u ovoj mapi radi GUID-ova, putova resursa Azure i
naziva hostova krajnjih točaka, tokena nositelja, nizova nalik ključevima i putova korisničkih profila,
no ne mogu pretraživati vaše vlastite datoteke.

### Provjerite zajedničku implementaciju (instruktori)

Zajednička implementacija ona je do koje razred dolazi putem projektne veze ili
pristupnika. Ovi koraci samo čitaju metapodatke:

1. Pročitajte naziv modela deploymenta, njegovu verziju i izdavača (`properties.model`),
   njegov SKU (`sku.name`) i njegovu mogućnost nadogradnje (`properties.versionUpgradeOption`).
   Referenca za Deployments - List (API 2024-10-01) opisuje ih:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Naredba Azure CLI za popis deploymenta ovdje nije provjerena.
2. Zapišite jedan unos inventara. `deployment_type` je naziv SKU-a. U
   upišite verziju koju ste pregledali `version` a verziju koju deployment trenutačno poslužuje
   u `resolved_version`; nepodudaranje se odbacuje. Pravilo nadogradnje mora biti
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` i
   `OnceCurrentVersionExpired` može premjestiti deployment na drugu verziju, a
   deployment bez izričito navedene verzije dobiva zadanu vrijednost koja se može promijeniti.
3. Navedite skrivene ovisnosti (ocjenjivače, modele alata, definicije agenata,
   usmjerivače) kao `dependencies`.
4. Kada se ispred modela nalazi veza projekta ili pristupnik, provjerite
   oba kraja i stvarnu pozadinsku verziju. To što veza radi ne znači da je model
   odobren.
5. Ponovno pokrenite prethodnu provjeru nakon svake promjene verzije, regije ili SKU-a, nakon
   obavijesti pružatelja usluge i jednom mjesečno.

## Prethodna provjera za Foundry Local

### Što se provjerava

Provjere se izvode ovim redoslijedom. Python i SDK preuzimaju se iz okruženja,
provjere kataloga iz dviju spremljenih datoteka kataloga, a ispitivanje iz aktivnog pokretanja:

1. Python je verzije 3.11 do 3.14, što je raspon prikvačenog SDK-a.
2. Instalirani `foundry-local-sdk` točno je izdanje koje je prikvačeno.
3. Alias se nalazi u katalogu. Ne zamjenjuje se drugim modelom.
4. Alias i njegova CPU inačica dolaze iz izvora `Public` s licencom
   `apache-2.0` ili `MIT` , a za CPU inačicu navedena je veličina preuzimanja. Prijavljuje se
   veličina kako bi polaznik mogao vidjeti kolika je prije preuzimanja.
5. Za lekciju o agentima oznaka pozivanja alata u katalogu mora biti istinita. Lažna oznaka
   i oznaka koju katalog ne navodi jednako znače da model nije prihvatljiv.
6. Ispitivanje prolazi. Model se prihvaća na temelju onoga što radi, a ne oznake: model
   može prijaviti da je oznaka istinita, a ipak ne proći povratni ciklus alata. Za lekciju o čavrljanju
   potreban je kratak odgovor, a za lekciju o agentima povratni ciklus alata.

Bez `--live` nema ispitivanja, pa je najbolji rezultat NOT EXECUTED
(`probe_not_run`, odnosno `sdk_not_installed` ako SDK nedostaje). Samo ispitivanje koje prođe daje rezultat
ACCEPTED. Odbijanje uvijek ima prednost pred razlogom NOT EXECUTED, a oba
se navode.

Alias koji nedostaje ovdje znači odbijanje. U lekciji alias razriješite u kodu tijekom
izvođenja i preskočite ga uz jasnu poruku; nikada ga nemojte zamijeniti drugim modelom.

### Spremanje kataloga

Alat čita katalog iz dviju datoteka spremljenih iz CLI-ja za Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Prvo pokretanje tog CLI-ja pokreće uslugu Foundry Local i može preuzeti
pružatelje izvođenja. Prethodna provjera nikad ne pokreće CLI. Windows PowerShell 5.1
zapisuje UTF-16 pri preusmjeravanju pomoću `>`; alat čita samo UTF-8 i prijavljuje
`catalog_unreadable` umjesto da nagađa.

### Pokretanje

Lekcija o agentima s aliasom čija je kataloška oznaka netočna:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

Provjereni datum današnji je datum u UTC-u. Na ovom računalu nema Foundry Local, pa
se odbijanje navodi uz razlog NOT EXECUTED. Alias koji prolazi
sve provjere kataloga na računalu bez Foundry Local ima status NOT EXECUTED, što
nikad nije neuspjeh niti preuzimanje:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python i SDK

| Python | Instalirani SDK | Rezultat |
|---|---|---|
| 3.11 do 3.14 | `foundry-local-sdk` 2.4.1 | Nastavite s provjerama kataloga. |
| 3.11 do 3.14 | Bilo koja druga verzija | REJECTED, `sdk_outside_pin`. |
| 3.11 do 3.14 | Nijedan | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 ili novija, ili niža od 3.11 | Bilo što | REJECTED, `python_version_unsupported`. |

Prikvačite SDK u datoteci requirements lekcije ovako:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Paketi wheel verzija 2.4.1 i 2.5.0 navode `Requires-Python: <3.15,>=3.11`. Bez oznake
pip na Pythonu 3.15 neprimjetno odabire staru liniju 1.2.x (umjesto verzije 1.2.4
uočena je) . S tom oznakom pip javlja pogrešku. Nikad nemojte pokretati
`pip install foundry-local`: taj naziv označava nepovezani rezervirani paket treće strane.
Instalirajte iz odobrenog izvora paketa svoje organizacije. Prethodna provjera stroža je
od pipova `==`: pretizdanje, naknadno izdanje ili lokalna verzija kao što je
`2.4.1+cpu` ne prolazi `sdk_outside_pin`.

Testovi funkcionalnosti zabilježeni prilikom odabira prikvačene verzije pokazali su da službeni tijek rada
vremenskog alata ispravno odgovara uz `qwen2.5-0.5b` na SDK-u 2.2.1, 2.3.0, 2.3.1, 2.4.0
i 2.4.1, dok ga SDK 2.5.0 odbija. Prije promjene prikvačene verzije pokrenite
aktivno ispitivanje.

### Aktivno ispitivanje

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Uz `--live` i bez datoteka kataloga, popisi aliasa i inačica dolaze iz
instaliranog SDK-a. Ako su prisutne obje datoteke kataloga, one daju katalog, a SDK
služi samo za ispitivanje. `--cache-dir` usmjerava SDK na predmemoriju modela.

- Inačica već mora biti u lokalnoj predmemoriji. Inačica koja nije u predmemoriji
  preskače se (uz status NOT EXECUTED, `probe_skipped`) i nikad se ne preuzima.
- Lekcija o čavrljanju prolazi ako odgovor ima od 1 do 40 riječi.
- Lekcija o agentima prolazi ako se dovrši povratni ciklus s alatom samo za čitanje,
  `lookup_course_topic`: model mora pozvati alat, upotrijebiti ispravan naziv i
  valjane argumente, dohvat mora pronaći temu, a završni odgovor mora
  upotrijebiti rezultat.
- Tekst pogreške ispitivanja skraćuje se na 500 znakova. Može sadržavati lokalne putanje, pa
  pročitajte ga prije dijeljenja.
- Prethodna provjera nikad ne poziva funkcije SDK-a koje preuzimaju model ili
  pružatelje izvođenja, registriraju model ili pokreću web-uslugu. Test ne prolazi ako
  se u kodu pojavljuje jedan od tih naziva.
- Aktivni put nije pokrenut sa stvarnim SDK-om. Pogledajte kraj ove datoteke.

### Životni ciklus lokalnog modela

Nije pronađeno pravilo o životnom ciklusu ili povlačenju za Foundry Local. U zahtjevu za povlačenje zabilježite „nije pronađena obavijest
” te datum i izvore koje ste provjerili, a provjeru ponovite prije objave i jednom mjesečno.
Prethodna provjera to ne može učiniti
umjesto vas. Može samo uočiti da je alias uklonjen iz kataloga (`alias_missing`).

Alias `phi-3` dodaje upozorenje `older_family`: pri izradi novih uzoraka prednost dajte novijoj obitelji
. To je prednost koja se daje novijim verzijama, a ne obavijest o povlačenju; upozorenje
nikad ne mijenja odluku.

## Pravila i njihovi testovi

Svako pravilo, razlog NOT EXECUTED i upozorenje imaju test naziva `test_` te pripadajući
kod. Zaštitni test u `tests/test_guards.py` ne prolazi ako se te tablice ne podudaraju s
kodom.

### Pravila životnog ciklusa

| Pravilo | Vrsta | Značenje | Test |
|---|---|---|---|
| `inventory_incomplete` | nepotvrđeno | Nedostaje put uzorka, model, lokacija ili vrsta deploymenta. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | nepotvrđeno | Verzija je prazna, latest, default ili auto, a ne točna pregledana verzija. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | isključeno | Razriješena verzija deploymenta razlikuje se od pregledane verzije. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | isključeno | Pravilo nadogradnje može premjestiti deployment na drugu verziju. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | nepotvrđeno | Nije zabilježeno pravilo nadogradnje. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | nepotvrđeno | Ne postoji zapis životnog ciklusa za model i verziju. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | nepotvrđeno | Zapisi se odnose na drugu lokaciju, pa za ovu nema dokaza. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | nepotvrđeno | Zapisi se odnose na drugu vrstu deploymenta, pa za ovu nema dokaza. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | nepotvrđeno | Dva zapisa za isti skup vrijednosti nisu suglasna u pogledu faze ili datuma. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | isključeno | Faza je pretpregledna. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | isključeno | Faza je naslijeđena. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | isključeno | Faza je u postupku zastarijevanja, zastarjela ili povučena. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | nepotvrđeno | Faza nije općenito dostupna niti je jedna od onih koje prethodna provjera prepoznaje (primjerice Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | nepotvrđeno | Datum zastarijevanja nedostaje ili nije valjan datum. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | nepotvrđeno | Nedostaje datum povlačenja ili nije valjan datum. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | isključeno | Zastarijevanje je na datum krajnjeg roka ili prije njega (nepotvrđeno ako je datum donja granica). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | isključeno | Povlačenje je na datum krajnjeg roka ili prije njega (nepotvrđeno ako je datum donja granica). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | nepotvrđeno | Donja granica valjana je samo za javni oblak i model koji nije fino podešen. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | nepotvrđeno | Za ključnu točku nema teksta s dokazom o izvoru datuma. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | nepotvrđeno | U zapisu nije naveden izvor. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | nepotvrđeno | Nedostaje datum provjere u UTC-u, nije valjan datum ili je nakon referentnog datuma. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | nepotvrđeno | Provjera je starija od referentnog datuma za više od jednog kalendarskog mjeseca. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | isključeno ili nepotvrđeno kada je ovisnost | Skrivena ovisnost (ocjenjivač, model alata, definicija agenta, usmjerivač) nije prošla ista pravila. | `LifecycleRuleTests.test_ineligible_dependency` |

### Životni ciklus: NOT EXECUTED

| Razlog | Vrsta | Značenje | Test |
|---|---|---|---|
| `no_inventory` | nije izvršeno | U inventaru nema isporučenog uzorka, pa ništa nije provjereno. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | nije izvršeno | Nema zapisa životnog ciklusa, pa se ništa ne može potkrijepiti dokazima. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | nije izvršeno | Podaci o životnom ciklusu izvezeni su bez prijave; nisu dokaz. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | nije izvršeno | Datoteka s podacima nedostaje, nije UTF-8 JSON ili je pogrešnog oblika. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Pravila za Foundry Local

| Pravilo | Vrsta | Značenje | Test |
|---|---|---|---|
| `python_version_unsupported` | odbijeno | Python je izvan raspona 3.11 do 3.14, koji podržava prikvačeni SDK. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | odbijeno | Instalirani foundry-local-sdk nije točno izdanje koje je prikvačeno. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | odbijeno | Alias nije u katalogu. Ne zamjenjuje se drugim modelom. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | odbijeno | Zapis aliasa ili njegova CPU inačica ne potječe iz izvora Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | odbijeno | Licenca nedostaje ili nije apache-2.0 ni MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | odbijeno | Alias nema CPU inačicu. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | odbijeno | Za CPU inačicu nije navedena veličina preuzimanja. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | odbijeno | Za lekciju agenta potrebno je pozivanje alata, a zastavica kataloga postavljena je na false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | odbijeno | Za lekciju agenta potrebno je pozivanje alata, a u katalogu nema zastavice. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | odbijeno | Provjera je pokrenuta, ali model je nije prošao, bez obzira na vrijednost zastavice. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NIJE IZVRŠENO

| Razlog | Vrsta | Značenje | Test |
|---|---|---|---|
| `sdk_not_installed` | nije izvršeno | foundry-local-sdk nije instaliran, pa Foundry Local nije dostupan. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | nije izvršeno | Nisu navedeni podaci kataloga. Navedite obje datoteke kataloga ili upotrijebite --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | nije izvršeno | Datoteka kataloga nedostaje, nije valjani UTF-8 JSON ili ima pogrešnu strukturu. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | nije izvršeno | Nije zatražena provjera uživo. Navedite --live uz predmemoriranu varijantu. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | nije izvršeno | Varijanta nije u lokalnoj predmemoriji modela; ova preliminarna provjera nikad ništa ne preuzima. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | nije izvršeno | Nije bilo moguće otvoriti okruženje za izvršavanje uživo. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: upozorenja

| Upozorenje | Vrsta | Značenje | Test |
|---|---|---|---|
| `older_family` | upozorenje | Obitelj phi-3 starija je; za nove primjere prednost treba dati novijoj obitelji. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | upozorenje | Provjera je završila, ali zatvaranje SDK-a nije uspjelo. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Ostali slučajevi i njihovi testovi

| Slučaj | Test |
|---|---|
| Prihvaća se potkrijepljena prihvatljiva kombinacija s oba kasnija važna datuma | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Važan datum na graničnom datumu odbacuje se | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Prihvaća se donja granica koja je jedan dan nakon graničnog datuma | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Uzorak se odbacuje ako je bilo koji važan datum unutar vremenskog razdoblja | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Granični datum pomiče se na kraj mjeseca | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` verzija 2025-12-11 povlači se 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` verzija 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Zastarjelost koju pokazuje samo fusnota | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Svaka testna situacija za odbijanje aktivira vlastito pravilo | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Uzorak se odbacuje ako je ocjenjivač već zastario | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Izvoz bez autentifikacije NIJE IZVRŠEN | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Za svaki ishod životnog ciklusa prijavljuje se nula mrežnih poziva | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Lekcija čavrljanja prihvaća se samo nakon uspješne provjere | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Lekcija agenta prihvaća se samo nakon uspješnog povratnog poziva alata | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Na računalu bez Foundry Locala status je NIJE IZVRŠENO i ništa se ne otvara | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Pokretanje uživo ne dira varijantu koja nije u predmemoriji | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Testni primjeri

Svi su testni primjeri izvanmrežne JSON datoteke s `description`. Nijedna ne sadrži klijenta,
pretplatu, naziv implementacije, ključ ni krajnju točku.

| Testni primjer | Sadržaj |
|---|---|
| `lifecycle/records.json` | Zapisi životnog ciklusa. Zapisi `gpt-5.2`, `gpt-4o-mini` i `mistral-document-ai-2512` sadrže vrijednosti preuzete s regionalnog popisa modela i rasporeda povlačenja 2026-12-11 (pri čemu `gpt-5.2` zastarjelost predstavlja donju granicu). Svaki `example-*` je zapis SINTETIČKI. |
| `lifecycle/records_unauthenticated.json` | Pokušaj izvoza bez prijave. |
| `lifecycle/inventory_eligible.json` | SINTETIČKI uzorci prihvaćeni 2026-12-11. |
| `lifecycle/inventory_regression.json` | Tri regresijska uzorka, svi odbijeni 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SINTETIČKI uzorci od kojih svaki aktivira jedno pravilo. |
| `lifecycle/inventory_empty.json` | Nema uzoraka: NIJE IZVRŠENO. |
| `foundry_local/aliases.json` | Struktura `foundry model list -o json`: devet zapisa kopiranih iz stvarnog izvoza i tri SINTETIČKA `example-*` zapisa za pravila izvora, licence i veličine. |
| `foundry_local/variants.json` | Struktura `foundry model list --variants -o json`, s jednakom podjelom na stvarne i SINTETIČKE zapise. |
| `foundry_local/environments.json` | Navedene kombinacije Pythona i SDK-a, uključujući Python 3.15 te SDK-ove 2.5.0 i 1.2.4. To su opisi, a ne stvarni interpreteri. |
| `foundry_local/probe_results.json` | Rezultati provjera upotrijebljeni kao zamjenski objekti u testovima. Dva neuspjeha zabilježena su uz SDK 2.5.0; oblici za uspješan prolaz i nedostupnost u predmemoriji konstruirani su. |

Putanje u inventarima rezervirana su mjesta, a ne datoteke u ovom repozitoriju.
Datumi u stvarnim zapisima očitani su 2026-12-11 i s vremenom će zastarjeti: osvježite
ih iz izvora prije nego što se na njih oslonite pri donošenju nove odluke.

## Što nije provjereno

- Provjera Foundry Locala uživo nije pokrenuta uz stvarni SDK. Testovi
  provjeravaju je samo pomoću lažnog SDK-a (`tests/_fake_sdk.py`).
- Nije provjereno šalje li se mrežni zahtjev pri inicijalizaciji SDK-a ili pri ispisu njegova kataloga. Smatrajte da
  može koristiti mrežu. `--live` može koristiti mrežu.
- Nije provjereno kako se katalog SDK-a povezuje s izvorom `Public` . U jednom
  zabilježenom pokretanju SDK je prikazao 52 pseudonima, a CLI 53, bez
  `deepseek-r1-1.5b`. Katalog uživo prikazuje taj pseudonim kao `alias_missing` i
  izvoz CLI-ja kao `no_cpu_variant`. Oba se odbacuju.
- Oblici izlaza naredbe `az cognitiveservices model list` i naredbe koja
  prikazuje implementacije nisu provjereni.
- Zabilježeni neuspjesi odnose se na SDK 2.5.0, a ne na fiksiranu verziju 2.4.1. Provjera
  `lookup_course_topic` nije pokrenuta na verziji 2.4.1.
- Pretpostavlja se jedna CPU-varijanta po pseudonimu: prva na popisu.
- Datum i vrijeme bez pomaka vremenske zone tumače se kao UTC.
- Zaštitni testovi služe kao okidači upozorenja, a ne kao dokazi. Oni provjeravaju uvoze i nazive te
  ne mogu pokazati da nijedna putanja koda ne pristupa mreži.
- Testovi su pokrenuti samo u sustavu Windows, na Pythonu od verzije 3.10 do 3.15.2. Slučaj Pythona 3.15
  za preliminarnu provjeru Foundry Locala provjeren je pomoću opisanog okruženja,
  a ne pomoću SDK-a na stvarnom interpreteru 3.15 jer fiksirana verzija SDK-a
  ne podržava 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->