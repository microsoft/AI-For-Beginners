# Primerjava vektorskih predstavitev z lokalnim modelom

Dobrodošli! Ta neobvezna dodatna lekcija je povezana z lekcijo [14: Vektorske predstavitve](../../5-NLP/14-Embeddings/README.md). Omogoča vam, da preizkusite **model za vektorske predstavitve** (model, ki stavek pretvori v seznam števil) v svojem računalniku s programom Foundry Local. Za to ne potrebujete računa, ključa ali plačila, model pa se ne prenese, dokler tega ne odobrite.

Primerjali boste dva načina merjenja podobnosti med dvema stavkoma. Prvi je preprost **model vreče besed** , ki šteje le skupne besede. Drugi je pravi model za vektorske predstavitve. Oba ocenimo na istih 20 izmišljenih vprašanjih za podporo pri tečaju, da lahko sami ugotovite, kje vsak odpove.

Od te lekcije niso odvisne nobene druge lekcije, zato jo lahko zdaj preskočite in se k njej vrnete, kadar koli želite.

## Kaj se boste naučili

* Kako z lokalnim modelom za vektorske predstavitve pretvoriti besedilo v vektorje in kako je videti vektor z 1024 števili
* Kako izmeriti podobnost dveh besedil s pomočjo **kosinusne podobnosti**
* Kako z nekaj vrsticami Pythona izdelati osnovni model vreče besed, s katerim lahko primerjate model za vektorske predstavitve
* Kako oceniti metodo z uporabo **najbližjega soseda, pri čemer vsakič izpustimo en primer**, in zakaj mora imeti ocena svoj *imenovalec* (»15 od 20«, ne zgolj odstotek)
* Kako ročno prebrati en napačen odgovor in ugotoviti, kdo se je zmotil: metoda, oznaka ali podatki

## Nekaj izrazov

| Izraz | Kaj pomeni tukaj |
|---|---|
| vektorska predstavitev | seznam števil, ki predstavlja pomen besedila in ga izdela model |
| vektor | poljuben seznam števil; tukaj 1024 števil za vektorsko predstavitev in 232 števcev besed za model vreče besed |
| kosinusna podobnost | število od -1 do 1, ki pove, koliko sta vektorja usmerjena v isto smer; višja vrednost pomeni večjo podobnost |
| vreča besed | štetje, kako pogosto se pojavi vsaka beseda, pri čemer se vrstni red ne upošteva |
| najbližji sosed | najbolj podoben *drug* element |
| izpusti enega | vsako vprašanje primerjamo z drugimi 19, nikoli s samim seboj |
| zlata oznaka | odgovor, za katerega smo se odločili, da je pravilen, preden je katera koli metoda videla vprašanje |
| imenovalec | skupno število, od katerega je izračunana ocena: pri »15 od 20« je imenovalec 20 |
| vzdevek | kratko ime modela v katalogu Foundry Local |

## Preden začnete

| Kaj potrebujete | Podrobnosti |
|---|---|
| Python | od 3.11 do 3.14, obseg, ki ga določa zaklenjeni SDK |
| Prostor na disku | približno 300 MB za pakete Pythona in dodatnih 495 MB za prenos modela (v našem zagonu je na disku zasedel 511 MB) |
| Pomnilnik | skript je v našem zagonu na vrhuncu porabil približno 1,6 GB (1556 MB) |
| Čas | predvidite nekaj minut. V naših zagonih je vektorska predstavitev 36 stavkov na procesorju trajala od 32 do 53 sekund, celoten skript pa od 37 do 58 sekund, ko je bil model že prenesen |
| Račun, ključ ali plačilo | nič od tega |
| Preizkušeno na | prenosniku z Windows 11 x64, pri čemer se je model izvajal na procesorju (glejte Razlike med platformami) |

Če Pythona za tečaj še niste nastavili, začnite z lekcijo [Kako zagnati kodo](../../0-course-setup/how-to-run.md).

## Namestitev

V tej mapi odprite terminal (`lessons/X-Extras/X4-Embeddings`) in ustvarite **navidezno okolje**, zasebno mapo paketov.

V sistemu Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

V sistemu macOS ali Linux (preizkusili smo samo ukaze za Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` vsebuje eno vrstico: `foundry-local-sdk==2.4.1; python_version < "3.15"`. Paket `==` namenoma določa eno različico: to je različica, ki smo jo preizkusili, in [lekcija X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) pojasni, zakaj novejša različica ni samodejno boljša. Te vaje nismo preizkusili s SDK 2.5.0. Oznaka `python_version < "3.15"` prepreči izvajanje pip v različici Pythona, ki je SDK ne podpira, nato pa se skript ustavi z jasnim sporočilom. Paket je `foundry-local-sdk`; paket z imenom `foundry-local` pa je nekaj drugega.

## Pred prenosom si oglejte možnosti

Model je velika datoteka, zato ga ta vaja nikoli ne prenese brez vaše vednosti. Najprej preverite, kaj ponuja vaš katalog (s tem se nič ne prenese):

```powershell
python 01_compare_embeddings.py --list
```

*Primer zagona 12. 12. 2026: prenosnik z Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Uporabite manjšega. Model 8b je več kot desetkrat večji in ga nismo zagnali. Privzetega vzdevka namenoma ni: model izberete sami.

Nato zaženite skript z vzdevkom. Če modela ni in prenosa niste odobrili, izpiše podatke, sporoči, da se ni nič preneslo, in se ustavi z izhodno kodo 2:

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

Če želite prenos odobriti, dodajte zastavico. Prenos se izvede enkrat:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Opomba o preverjanju modela v tečaju

Tečaj vključuje [predhodno preverjanje modela](../../../etc/model-preflight/README.md) ki preveri model, preden ga uporabi lekcija. Pri modelu `qwen3-embedding-0.6b` je sprejelo podatke iz kataloga (različica za procesor, 495 MB, `apache-2.0`, javni vir), vendar lahko njegove sprotne preizkusne poizvedbe preverijo samo klepetalni model ali model za klicanje orodij. Vektorskega modela ni moglo preizkusiti in nikoli ne prenaša datotek. Zato je za to vajo samo vaja sama sprotno preverjanje: ta skript zavrne model, katerega naloga ni `embeddings` ali katerega licenca ni `apache-2.0` ali `mit`, mi pa smo ga enkrat zagnali s pravim modelom (glejte Kaj smo preizkusili).

## 1. korak: najprej napovejte

Odprite datoteko `support_questions.json`. V njej je 20 izmišljenih vprašanj, vsako z zlato oznako: `setup`, `notebook`, `concept`, `ethics` ali `other`. Na primer, vprašanje »Kakšna je razlika med preprileganjem in premajhnim prileganjem?« ima oznako `concept`.

Preden karkoli zaženete, zapišite svojo napoved: koliko od 20 vprašanj bo imelo najbližjega soseda z *enako* oznako pri modelu vreče besed in pri modelu za vektorske predstavitve? Nato zaženite vajo in primerjajte rezultate.

## 2. korak: zaženite

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Skript izvede pet opravil v tem vrstnem redu:

1. izpiše podatke o modelu in jih preveri;
2. ustvari vektorske predstavitve za 20 vprašanj in 16 stavkov iz `pairs.json` v eni zahtevi ter izpiše obliko in čas;
3. iz istega besedila izdela vektor vreče besed (besedišče z 232 besedami);
4. za vsako vprašanje poišče najbolj podobno *drugo* vprašanje z vsako metodo in preveri zlate oznake;
5. izpiše oceno vsake metode, tabelo parov in vprašanja, ki jih je treba pregledati.

Uporabne možnosti: `--limit 10` uporabi samo prvih 10 vprašanj (ocena je nato od 10), in `--results-json out.json` shrani ocene in čase, ne pa vektorjev.

*Primer zagona (izsek), prenosnik z Windows 11 x64, procesor, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

V štirih zagonih na istem računalniku sta bili obe oceni enaki (7 od 20 in 15 od 20); spremenili so se samo časi. To je **en** majhen preizkus: glejte Omejitve in poštenost.

## 3. korak: enak pomen ali enake besede?

`pairs.json` vsebuje 8 izmišljenih parov stavkov. Štirje imajo enak pomen, vendar le malo skupnih besed (`same_meaning`), štirje pa imajo skupne besede, vendar ne tudi pomena (`shared_words`). Skript izpiše kosinusno podobnost vsakega para za obe metodi:

| Par | Vrsta | Vreča besed | Vektorska predstavitev |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Pri štirih parih `same_meaning` je vektorska predstavitev vsakič dala višjo vrednost kot vreča besed. Pri p05 in p06 je vreča besed dala višjo vrednost, čeprav se pomena razlikujeta. Pozorno si oglejte p07 in p08: vektorska predstavitev je paru p07 dodelila vrednost 0.964, kar je visoko za par, ki smo ga označili, da *si ne* deli pomena. Ta rezultat si je vredno ogledati, ne pa ga skrivati: odprite `pairs.json` in presodite, ali je težava v paru, naši oznaki ali modelu. Upoštevajte tudi, da so vrednosti kosinusne podobnosti pri različnih modelih na različnih lestvicah, zato 0.6 pri enem modelu ne pomeni enako kot 0.6 pri drugem.

## 4. korak: ročno preglejte eno napako

V našem zagonu je imela metoda z vektorskimi predstavitvami 5 napak: q03↔q04, q06, q08 in q10. Na primer, pri vprašanju q03 (»Kakšna je razlika med preprileganjem in premajhnim prileganjem?«, zlata oznaka `concept`) je bil najbližji sosed q04 (»Kako lahko učna množica, v kateri so nekatere skupine premalo zastopane, privede do nepravičnih rezultatov?«, zlata oznaka `ethics`) s kosinusno podobnostjo 0.581, q04 pa je kot najbližjega soseda navedel q03. Obe vprašanji se nanašata na to, kako se model uči iz podatkov, zato bi lahko kdo oporekal oznakam.

Izberite eno svojo napako in si zastavite tri vprašanja: ali se je zmotil *model* , ali je *oznaka* sporna ali pa je *podatkov* premalo, da bi metoda našla boljšega soseda? Za vsako vprašanje napišite en stavek. Napaka modela je samo prva možnost.

## Kako brati izpis

* **Ocena je število glede na imenovalec.** »15 od 20« pomeni, da je imelo 15 od 20 vprašanj najbližjega soseda z enako oznako.
* **Vsaka `ERR` vrstica** prikazuje vprašanje, njegovega najbližjega soseda in kosinusno podobnost. Preverite zlato oznako soseda.
* **Skript se namenoma konča z opozorilom:** gre za en zagon na majhnem naboru, ki ne pokaže, katera metoda je boljša.

## Vaje

1. **Spremenite besedišče.** V datoteki `embedding_tools.py`poiščite `tokenize` in poskrbite, da bo izločila besede `the`, `a`, `is`, `how` in `i`. Zaženite teste brez povezave, nato pa še vajo. Se je ocena vreče besed spremenila? Navedite jo skupaj z imenovalcem.
2. **Napišite nov par.** Datoteki `pairs.json` dodajte deveti par, za katerega pričakujete, da ga bo vreča besed napačno razvrstila, vektorska predstavitev pa pravilno. Zaženite vajo. Je bila vaša napoved pravilna?
3. **Spremenite oznako.** Kopirajte datoteko `support_questions.json` v novo datoteko, spremenite eno zlato oznako, ki se vam zdi sporna, in zaženite z možnostjo `--questions your-file.json`. Kako se je spremenila ocena in kaj vam to pove o oceni na 20 primerih?
4. **Uporabite `--limit`.** Zaženite z možnostjo `--limit 10`. Zakaj ocene od 10 ni mogoče primerjati z oceno od 20?
5. **Preizkusite drug model.** Če imate na disku 5773 MB prostora, zaženite `--list` in nato še vzdevek 8b z možnostjo `--consent-download`. Primerjajte *vrste* napak. Nikoli ne primerjajte vektorja enega modela z vektorjem drugega.

## Omejitve in poštenost

* **20 vprašanj je veliko premalo za primerjalno vrednotenje.** En pravilen odgovor več ali manj spremeni oceno za 5 odstotnih točk. Ista avtorja sta napisala vprašanja in oznake.
* **En zagon ne dokazuje, katera metoda je boljša.** Rezultat velja za ta model, te podatke in ta računalnik.
* **Tukaj je vreča besed najpreprostejša možna osnovna metoda.** Boljša osnovna metoda (na primer taka, ki daje večjo težo redkim besedam) bi se lahko odrezala bolje, vendar je nismo preizkusili.
* **Vektorjev različnih modelov ni mogoče primerjati** med seboj, ker številke pomenijo različne stvari.
* **Samo izmišljeni podatki.** V model ne vstavljajte sporočil resničnih učencev ali česar koli zaupnega, razen če imate za to dovoljenje. Pozivi ostanejo v vašem računalniku, saj skript za vdelavo besedila ne uporablja omrežnih klicev. Prenos modela uporablja omrežje, SDK pa se lahko še vedno poveže z omrežjem zaradi svojih komponent. Omrežnega prometa nismo pregledali.
* **Preverite licenco.** Laboratorij sprejema samo modele, katerih metapodatki navajajo `apache-2.0` ali `mit`. Metapodatki so trditev izdajatelja.

## Stroški in varnost

| Element | Kaj pričakovati |
|---|---|
| Denar | nič. Brez računa, ključa ali gostovane storitve |
| Prenos | enkrat, približno 495 MB za `qwen3-embedding-0.6b` (približno 511 MB na disku pri našem zagonu) |
| Pomnilnik | približno 1,6 GB na vrhuncu pri našem zagonu |
| Čas procesorja | 32 do 53 sekund za vdelavo 36 stavkov v naših štirih zagonih |
| Kje je model shranjen | v mapi predpomnilnika, poimenovani po laboratoriju: `.ai-for-beginners-x4` v uporabniški mapi, če ne podate `--cache-dir` |
| Kako ga izbrisati | zaprite vse programe, ki ga uporabljajo, nato izbrišite to mapo. V sistemu Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. V sistemih macOS ali Linux: `rm -rf ~/.ai-for-beginners-x4`. Najprej preverite pot, saj izbrisa ni mogoče razveljaviti |

## Odpravljanje težav

| Kaj vidite | Zakaj se to zgodi | Kaj storiti |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Ali pa pip izpiše `Ignoring foundry-local-sdk: markers ...` | Vaša različica Pythona je novejša od različic, ki jih podpira SDK | Ustvarite navidezno okolje s Pythonom 3.11 do 3.14 in znova namestite |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK manjka v okolju, v katerem se izvaja skript | Namestite zahteve v to okolje |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias je napačno zapisan ali pa ga vaš katalog ne navaja | Zaženite `--list` in iz njega prekopirajte alias. Nič ni bilo preneseno |
| `This model is not downloaded yet ... Nothing has been downloaded.` | To je korak potrditve, ne napaka | Strinjajte se z `--consent-download` |
| `cached: False` čeprav ste model že prenesli | SDK je iskal v drugi mapi | Dodajte `--cache-dir <folder with your downloaded models>` |
| Zagon traja minuto ali več | Vdelava na CPE je počasna, zaseden računalnik pa je še počasnejši | Počakajte in zaprite programe, ki jih ne potrebujete |
| Vaše ocene se razlikujejo od primerov | Druga različica SDK-ja, datoteke modela ali strojna oprema | Primerjajte številke *z njihovimi imenovalci* in vrstami napak |

## Razlike med platformami

Foundry Local podpira Windows, macOS (Apple silicon) in Linux, kot piše v Microsoftovi dokumentaciji. **Ta laboratorij smo izvedli na prenosniku z Windows 11 x64, pri čemer je model deloval na CPE.** Na sistemih macOS ali Linux ga nismo izvedli in nismo uporabili različic za GPU ali NPU. Laboratorij namenoma zahteva različico za CPE, da vsi učenci izvedejo enako vrsto zagona.

Stran Microsoft Learn »Generate text embeddings with Foundry Local« prikazuje novejši način branja vdelave (lastnost `embedding.dimensions` z vdelavo). Ta lastnost ne obstaja v pripeti različici SDK 2.4.1, zato ta laboratorij sam razčleni neobdelane številke v `01_compare_embeddings.py`. Če preidete na novejši SDK, znova zaženite preskuse brez povezave in laboratorij.

## Kaj smo preizkusili in česa nismo

| Kaj | Kako | Stanje |
|---|---|---|
| Matematika, vreča besed, najbližji sosed, ocenjevanje, oblikovanje, adapter SDK-ja z lažnim SDK-jem, potrditev in dokumenti | Preskusi brez povezave, brez SDK-ja in modela: `python -W error -m unittest discover -s tests`v sistemu Windows 11 x64 | Izvedeno: 70 preskusov je uspešno prestalo Python 3.11.18, 3.12.16, 3.13.14 in 3.14.10 |
| Dejanski model | Skript, Windows 11 x64, CPE, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: štirje zagoni, prvi s prenosom | Izvedeno |
| `--list`, neznani alias in veja potrditve (prazna mapa predpomnilnika, nič preneseno) | Python 3.13.14 | Izvedeno |
| Model 8b | | **Ni izvedeno** |
| macOS, Linux, GPU in NPU | | **Ni izvedeno** |
| SDK 2.5.0 | | **Ni izvedeno** |
| Ukazi bash v tem README-ju | | **Ni izvedeno** |
| Predhodna preverjanja tečaja za ta model | Preverjanja kataloga so bila uspešna; preverjanja v živo za model za vdelave niso relevantna (glejte zgornjo opombo) | Delno izvedeno |

## Zaženite preskuse brez povezave

```powershell
python -W error -m unittest discover -s tests
```

Ne potrebujejo SDK-ja ali modela in trajajo manj kot sekundo.

## Kam naprej

Če želite namesto tega preizkusiti gostovani model, glejte [dodatek Microsoft Foundry](../X3-Foundry/README.md). Ta možnost zahteva naročnino Azure in je lahko plačljiva, ta laboratorij pa ni odvisen od nje. Če želite lokalno zagnati majhen klepetalni model, glejte [dodatek Foundry Local](../X2-FoundryLocal/README.md).

## Datoteke v tej mapi

| Datoteka | Kaj je to |
|---|---|
| `README.md` | Ta laboratorij |
| `01_compare_embeddings.py` | Skript ukazne vrstice in adapter Foundry Local |
| `embedding_tools.py` | Pomožna koda: kosinus, vreča besed, najbližji sosed, ocenjevanje, oblikovanje |
| `support_questions.json` | 20 izmišljenih vprašanj z njihovimi pravilnimi oznakami (ista datoteka kot v X2) |
| `pairs.json` | 8 izmišljenih parov stavkov |
| `requirements.txt` | Pripeti SDK |
| `tests/test_tools.py` | Preskusi pomožne kode in podatkov brez povezave |
| `tests/test_lab.py` | Preskusi skripta brez povezave z lažnim SDK-jem |
| `tests/test_docs.py` | Preskusi brez povezave, ki skrbijo za usklajenost tega README-ja in kode |

## Viri

* [Generate text embeddings with Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Kaj je Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Referenca SDK-ja Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lekcija 14: Vdelave](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->