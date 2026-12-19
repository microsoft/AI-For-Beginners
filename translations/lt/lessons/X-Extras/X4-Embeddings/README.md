# Palyginkite įterpinius naudodami vietinį modelį

Sveiki! Šis pasirenkamas papildomas užsiėmimas skirtas [14 pamokai „Įterpiniai“](../../5-NLP/14-Embeddings/README.md). Jame galėsite išbandyti **įterpinių modelį** (modelį, kuris sakinį paverčia skaičių sąrašu) savo kompiuteryje, naudodami Foundry Local. Šiam būdui nereikia paskyros, rakto ar mokėjimo, o modelis neatsisiunčiamas, kol tam nepritariate.

Palyginsite du būdus, kaip įvertinti dviejų sakinių panašumą. Pirmasis – paprastas **žodžių maišas** , kuriame tik suskaičiuojami bendri žodžiai. Antrasis – tikras įterpinių modelis. Abu metodai vertinami pagal tuos pačius 20 išgalvotų klausimų apie pagalbą mokantis, kad galėtumėte patys pamatyti, kur kiekvienas jų klysta.

Nuo šios pamokos nepriklauso nė viena kita pamoka, todėl galite ją praleisti ir grįžti prie jos kada panorėję.

## Ko išmoksite

* Kaip tekstą paversti vektoriais naudojant vietinį įterpinių modelį ir kaip atrodo 1024 skaičių vektorius
* Kaip išmatuoti dviejų tekstų panašumą naudojant **kosinusinį panašumą**
* Kaip keliomis Python eilutėmis sukurti žodžių maišo bazinį metodą, su kuriuo būtų galima palyginti įterpinių modelį
* Kaip įvertinti metodą naudojant **artimiausią kaimyną, paliekant po vieną**, ir kodėl įvertinimui reikia *vardiklio* („15 iš 20“, o ne vien procentinės dalies)
* Kaip rankiniu būdu išnagrinėti vieną neteisingą atsakymą ir nuspręsti, kas suklydo: metodas, žyma ar duomenys

## Keletas sąvokų

| Žodis | Ką jis čia reiškia |
|---|---|
| įterpinys | modelio sukurtas skaičių sąrašas, perteikiantis teksto reikšmę |
| vektorius | bet koks skaičių sąrašas; čia – 1024 skaičiai įterpiniui ir 232 žodžių skaičiai žodžių maišui |
| kosinusinis panašumas | skaičius nuo -1 iki 1, rodantis, kiek panašia kryptimi nukreipti du vektoriai; kuo didesnis skaičius, tuo jie panašesni |
| žodžių maišas | kiekvieno žodžio pasikartojimų skaičiavimas neatsižvelgiant į jų tvarką |
| artimiausias kaimynas | panašiausias *kitas* elementas |
| paliekant po vieną | kiekvienas klausimas lyginamas su kitais 19, bet niekada su savimi |
| teisinga žyma | atsakymas, kurį nusprendėme esant teisingą dar prieš bet kuriam metodui pamatant klausimą |
| vardiklis | bendras įvertinimo skaičius: „15 iš 20“ atveju vardiklis yra 20 |
| alternatyvusis vardas | trumpasis modelio pavadinimas Foundry Local kataloge |

## Prieš pradedant

| Ko reikės | Išsami informacija |
|---|---|
| Python | nuo 3.11 iki 3.14 – toks diapazonas nurodytas prisegtoje SDK versijoje |
| Vieta diske | apie 300 MB Python paketams ir dar 495 MB modeliui atsisiųsti (mūsų bandyme jis diske užėmė 511 MB) |
| Atmintis | mūsų bandyme didžiausias scenarijaus atminties naudojimas buvo apie 1,6 GB (1556 MB) |
| Laikas | skirkite kelias minutes. Mūsų bandymuose 36 sakinių įterpimas CPU užtruko nuo 32 iki 53 sekundžių, o visas scenarijus – nuo 37 iki 58 sekundžių, kai modelis jau buvo atsisiųstas |
| Paskyra, raktas ar mokėjimas | nereikia |
| Išbandyta naudojant | nešiojamąjį kompiuterį su Windows 11 x64, kuriame modelis veikė CPU (žr. „Platformų skirtumai“) |

Jei dar neparuošėte Python kursui, pradėkite nuo [Kaip paleisti kodą](../../0-course-setup/how-to-run.md).

## Diegimas

Atidarykite terminalą šiame aplanke (`lessons/X-Extras/X4-Embeddings`) ir sukurkite **virtualiąją aplinką**, atskirą paketų aplanką.

Windows sistemoje (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

macOS arba Linux sistemoje (išbandėme tik Windows komandas):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` yra viena eilutė: `foundry-local-sdk==2.4.1; python_version < "3.15"`. Ši versija `==` prisegta specialiai: tai mūsų išbandyta versija, o [X2 pamokoje](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) paaiškinama, kodėl naujesnė versija ne visada geresnė. Šios praktinės užduoties neišbandėme su SDK 2.5.0. Žymeklis `python_version < "3.15"` neleidžia pip veikti naudojant Python versiją, kurios SDK nepalaiko, o tada scenarijus sustoja ir pateikia aiškų pranešimą. Paketas yra `foundry-local-sdk`; paketas, vadinamas `foundry-local` , yra visai kas kita.

## Prieš atsisiųsdami pasižiūrėkite

Modelis yra didelis failas, todėl ši praktinė užduotis niekada jo neatsisiunčia slapta. Pirmiausia patikrinkite, ką siūlo jūsų katalogas (tai nieko neatsisiunčia):

```powershell
python 01_compare_embeddings.py --list
```

*Pavyzdinis paleidimas: 2026-12-12, nešiojamasis kompiuteris su Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Rinkitės mažesnį modelį. 8b modelis yra daugiau nei dešimt kartų didesnis, o mes jo nepaleidome. Sąmoningai nenurodytas numatytasis alternatyvusis vardas: modelį pasirenkate jūs.

Tada paleiskite scenarijų su alternatyviuoju vardu. Jei modelio nėra ir nesutikote jo atsisiųsti, scenarijus pateikia informaciją, praneša, kad nieko neatsisiųsta, ir sustoja su išėjimo kodu 2:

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

Norėdami sutikti, pridėkite vėliavėlę. Atsisiunčiama vieną kartą:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Pastaba apie kurso modelio patikrą

Kurše yra [išankstinė modelio patikra](../../../etc/model-preflight/README.md) kuri patikrina modelį prieš naudojant jį pamokoje. Modelio `qwen3-embedding-0.6b` katalogo duomenys buvo priimti (CPU variantas, 495 MB, `apache-2.0`, viešasis šaltinis), tačiau tikrinant veikiančią sistemą galima testuoti tik pokalbių arba įrankius naudojantį modelį. Įterpinių modelio patikrinti nepavyko, o jis niekada neatsisiunčiamas. Taigi šios praktinės užduoties veikiančios sistemos patikra yra pati užduotis: šis scenarijus atmeta modelį, kurio užduotis nėra `embeddings` arba kurio licencija nėra `apache-2.0` arba `mit`, o mes jį vieną kartą paleidome su tikru modeliu (žr. „Ką išbandėme“).

## 1 žingsnis: pirmiausia nuspėkite

Atidarykite `support_questions.json`. Jame yra 20 išgalvotų klausimų, kiekvienam priskirta teisinga žyma: `setup`, `notebook`, `concept`, `ethics` arba `other`. Pavyzdžiui, klausimas „Kuo skiriasi persimokymas nuo nepakankamo išmokimo?“ pažymėtas kaip `concept`.

Prieš ką nors paleisdami užrašykite spėjimą: kiek iš 20 klausimų artimiausias kaimynas turės *tokią pačią* žymą, jei naudosime žodžių maišą ir įterpinių modelį? Tada paleiskite praktinę užduotį ir palyginkite.

## 2 žingsnis: paleiskite

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Scenarijus šia tvarka atlieka penkis veiksmus:

1. pateikia modelio informaciją ir ją patikrina;
2. viena užklausa įterpia 20 klausimų ir 16 sakinių iš `pairs.json` bei pateikia matmenis ir trukmę;
3. tiems patiems tekstams sukuria žodžių maišo vektorių ((232 žodžių žodynas));
4. kiekvienam klausimui, naudodamas kiekvieną metodą, randa panašiausią *kitą* klausimą ir patikrina teisingas žymas;
5. pateikia kiekvieno metodo įvertinimą, porų lentelę ir peržiūrėtinus klausimus.

Naudingos parinktys: `--limit 10` naudoja tik pirmuosius 10 klausimų (tada įvertinimas skaičiuojamas iš 10), o `--results-json out.json` išsaugo įvertinimus ir trukmę, bet ne vektorius.

*Pavyzdinis paleidimas (ištrauka), nešiojamasis kompiuteris su Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

keturiuose paleidimuose tame pačiame kompiuteryje abu įvertinimai buvo vienodi (7 iš 20 ir 15 iš 20); keitėsi tik trukmė. Tai **vienas** nedidelis eksperimentas: žr. „Sąžiningos ribos“.

## 3 žingsnis: ta pati reikšmė ar tie patys žodžiai?

`pairs.json` yra 8 išgalvotos sakinių poros. Keturios perteikia tą pačią reikšmę, bet turi nedaug bendrų žodžių (`same_meaning`), o keturiose yra bendrų žodžių, bet reikšmės skiriasi (`shared_words`). Scenarijus pateikia kiekvienos poros kosinusinį panašumą, apskaičiuotą abiem metodais:

| Pora | Tipas | Žodžių maišas | Įterpinys |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Keturioms `same_meaning` poroms įterpinių metodas kiekvieną kartą pateikė didesnę reikšmę nei žodžių maišas. P05 ir p06 atvejais didesnę reikšmę pateikė žodžių maišas, nors reikšmės skiriasi. Atidžiai peržiūrėkite p07 ir p08: įterpinių metodas p07 įvertino 0.964 – tai didelė reikšmė porai, kurią pažymėjome kaip *neturinčią* bendros reikšmės. Tai rezultatas, kurį verta išnagrinėti, o ne slėpti: atidarykite `pairs.json` ir nuspręskite, kas kaltas – pora, mūsų žyma ar modelis. Taip pat atminkite, kad skirtingų modelių kosinusinės reikšmės apskaičiuojamos skirtingose skalėse, todėl vieno modelio 0.6 nereiškia to paties, ką kito modelio 0.6.

## 4 žingsnis: rankiniu būdu išnagrinėkite vieną klaidą

Mūsų paleidime įterpinių metodas suklydo 5 kartus: q03↔q04, q06, q08 ir q10. Pavyzdžiui, q03 („Kuo skiriasi persimokymas nuo nepakankamo išmokimo?“, teisinga žyma `concept`) artimiausiu kaimynu laikė q04 („Kaip nepakankamai kai kurioms grupėms atstovaujantis mokymo rinkinys gali lemti nesąžiningus rezultatus?“, teisinga žyma `ethics`) o q04 atveju artimiausiu kaimynu buvo q03. Kosinusinė reikšmė buvo 0.581. Abu klausimai susiję su tuo, kaip modelis mokosi iš duomenų, todėl skaitytojai gali ginčytis dėl žymų.

Pasirinkite vieną savo klaidą ir atsakykite į tris klausimus: ar *modelis* neteisingas, ar *žyma* diskutuotina, ar *duomenų* per mažai, kad metodas rastų geresnį kaimyną? Parašykite po vieną sakinį kiekvienam klausimui. Tik pirmuoju atveju tai modelio klaida.

## Kaip skaityti išvestį

* **Įvertinimas – skaičius iš vardiklio.** „15 iš 20“ reiškia, kad 15 iš 20 klausimų artimiausias kaimynas turėjo tokią pačią žymą.
* **Kiekvienoje `ERR` eilutėje** pateiktas klausimas, jo artimiausias kaimynas ir kosinusinė reikšmė. Patikrinkite kaimyno teisingą žymą.
* **Scenarijus tyčia baigiamas įspėjimu:** tai vienas paleidimas su mažu duomenų rinkiniu ir jis neparodo, kuris metodas geresnis.

## Pratimai

1. **Pakeiskite žodyną.** Faile `embedding_tools.py`raskite `tokenize` ir nurodykite, kad būtų pašalinti žodžiai `the`, `a`, `is`, `how` ir `i`. Paleiskite neprisijungus vykdomus testus, o tada praktinę užduotį. Ar pasikeitė žodžių maišo įvertinimas? Pateikite jį kartu su vardikliu.
2. **Sukurkite naują porą.** Pridėkite devintą porą prie `pairs.json` , kuri, jūsų manymu, suklaidins žodžių maišą, bet ne įterpinių metodą. Paleiskite praktinę užduotį. Ar jūsų spėjimas pasitvirtino?
3. **Pakeiskite žymą.** Nukopijuokite `support_questions.json` į naują failą, pakeiskite vieną, jūsų manymu, ginčytiną teisingą žymą ir paleiskite su `--questions your-file.json`. Kaip pasikeitė įvertinimas ir ką tai pasako apie 20 elementų rinkinio įvertinimą?
4. **Naudokite `--limit`.** Paleiskite su `--limit 10`. Kodėl įvertinimo iš 10 negalima lyginti su įvertinimu iš 20?
5. **Išbandykite kitą modelį.** Jei diske turite 5773 MB laisvos vietos, paleiskite `--list` o tada 8b alternatyvųjį vardą su `--consent-download`. Palyginkite klaidų *tipus* . Niekada nelyginkite vieno modelio vektoriaus su kito modelio vektoriumi.

## Sąžiningos ribos

* **20 klausimų – gerokai per mažai lyginamajam bandymui.** Vienu teisingu atsakymu daugiau ar mažiau įvertinimas pakinta 5 procentiniais punktais. Klausimus ir žymas parašė tie patys autoriai.
* **Vienas paleidimas nieko neįrodo apie tai, kuris metodas geresnis.** Rezultatas gautas naudojant šį modelį, šiuos duomenis ir šį kompiuterį.
* **Čia naudojamas kuo paprastesnis žodžių maišo bazinis metodas.** Geresnis bazinis metodas (pavyzdžiui, toks, kuriame daugiau svorio suteikiama retiems žodžiams) galėtų veikti geriau, tačiau tokio metodo neišbandėme.
* **Skirtingų modelių vektorių negalima lyginti** tarpusavyje, nes skaičiai reiškia skirtingus dalykus.
* **Tik išgalvoti duomenys.** Nekopijuokite į modelį tikrų mokinių žinučių ar jokios konfidencialios informacijos, nebent turite tam teisę. Raginimai lieka jūsų kompiuteryje, nes tekstui įterpti scenarijus nenaudoja tinklo. Modelio atsisiuntimui naudojamas tinklas, o SDK vis tiek gali prisijungti prie tinklo dėl savo komponentų. Tinklo srauto netikrinome.
* **Patikrinkite licenciją.** Laboratorija priima tik tuos modelius, kurių metaduomenyse nurodyta `apache-2.0` arba `mit`. Metaduomenys tėra leidėjo teiginys.

## Išlaidos ir sauga

| Elementas | Ko tikėtis |
|---|---|
| Kaina | nieko. Nereikia paskyros, rakto ar priglobtosios paslaugos |
| Atsisiuntimas | vieną kartą, apie 495 MB, skirtas `qwen3-embedding-0.6b` (mūsų bandyme diske užėmė apie 511 MB) |
| Atmintis | mūsų bandyme didžiausias sunaudojimas siekė apie 1,6 GB |
| CPU laikas | keturiuose mūsų bandymuose 36 sakiniams įterpti prireikė 32–53 sekundžių |
| Kur saugomas modelis | talpyklos aplanke, pavadintame pagal laboratoriją: `.ai-for-beginners-x4` jūsų naudotojo aplanke, jei nenurodote `--cache-dir` |
| Kaip jį ištrinti | uždarykite visas jį naudojančias programas, tada ištrinkite tą aplanką. Sistemoje Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. Sistemoje macOS arba Linux: `rm -rf ~/.ai-for-beginners-x4`. Pirmiausia patikrinkite kelią, nes ištrynimo atšaukti negalima |

## Trikčių šalinimas

| Ką matote | Kodėl taip nutinka | Ką daryti |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Arba pip pateikia `Ignoring foundry-local-sdk: markers ...` | Jūsų Python versija naujesnė, nei palaiko SDK | Sukurkite virtualiąją aplinką su Python 3.11–3.14 ir įdiekite dar kartą |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Aplinkoje, kurioje vykdomas scenarijus, trūksta SDK | Įdiekite reikiamus paketus į tą aplinką |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Slapyvardis parašytas neteisingai arba jo nėra jūsų kataloge | Paleiskite `--list` ir nukopijuokite iš jo slapyvardį. Nieko nebuvo atsisiųsta |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Tai sutikimo veiksmas, o ne klaida | Sutikite su `--consent-download` |
| `cached: False` nors modelį jau atsisiuntėte | SDK ieškojo kitame aplanke | Pridėkite `--cache-dir <folder with your downloaded models>` |
| Vykdymas trunka minutę ar ilgiau | CPU atliekamas įterpimas lėtas, o užimtas kompiuteris veikia dar lėčiau | Palaukite ir uždarykite nereikalingas programas |
| Jūsų balai skiriasi nuo pavyzdžių | Kita SDK versija, modelio failai arba aparatinė įranga | Palyginkite skaičius *su jų vardikliais* ir klaidų rūšimis |

## Platformų skirtumai

Microsoft dokumentacijoje nurodoma, kad Foundry Local palaiko Windows, macOS (Apple silicon) ir Linux. **Šią laboratoriją vykdėme nešiojamajame kompiuteryje su Windows 11 x64, naudodami CPU modelį.** Jos nevykdėme sistemose macOS ar Linux ir nenaudojome GPU ar NPU variantų. Laboratorijoje sąmoningai prašoma naudoti CPU variantą, kad visi mokiniai atliktų vienodo pobūdžio bandymą.

Microsoft Learn puslapyje „Generate text embeddings with Foundry Local“ pateikiamas naujesnis būdas nuskaityti įterpinį (tai yra `embedding.dimensions` savybę). Šios savybės nėra užfiksuotoje SDK 2.4.1 versijoje, todėl šioje laboratorijoje neapdoroti skaičiai iškoduojami patiems, naudojant `01_compare_embeddings.py`. Jei pereisite prie naujesnės SDK versijos, dar kartą paleiskite neprisijungus atliekamus testus ir laboratoriją.

## Ką išbandėme ir ko neišbandėme

| Kas | Kaip | Būsena |
|---|---|---|
| Matematika, žodžių krepšys, artimiausias kaimynas, vertinimas, formatavimas, SDK adapteris su netikru SDK, sutikimo eiga, dokumentai | Neprisijungus atliekami testai, be SDK ir modelio: `python -W error -m unittest discover -s tests`, sistemoje Windows 11 x64 | Vykdyta: 70 testų sėkmingai išlaikyta naudojant Python 3.11.18, 3.12.16, 3.13.14 ir 3.14.10 |
| Tikrasis modelis | Scenarijus, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: keturi vykdymai, pirmą kartą atsisiunčiant modelį | Vykdyta |
| `--list`, nežinomas slapyvardis ir sutikimo šaka (tuščias talpyklos aplankas, nieko neatsisiųsta) | Python 3.13.14 | Vykdyta |
| 8b modelis | | **Nevykdyta** |
| macOS, Linux, GPU ir NPU | | **Nevykdyta** |
| SDK 2.5.0 | | **Nevykdyta** |
| Šio README bash komandos | | **Nevykdyta** |
| Kurso išankstinės patikros zondai su šiuo modeliu | Katalogo patikros pavyko; tiesioginės patikros netaikomos įterpinių modeliui (žr. pastabą pirmiau) | Vykdyta iš dalies |

## Paleiskite neprisijungus atliekamus testus

```powershell
python -W error -m unittest discover -s tests
```

Jiems nereikia nei SDK, nei modelio, o vykdymas trunka mažiau nei sekundę.

## Kas toliau

Jei norite išbandyti priglobtą modelį, žr. [papildomą medžiagą apie Microsoft Foundry](../X3-Foundry/README.md). Šiam būdui reikia Azure prenumeratos ir jis gali kainuoti; ši laboratorija nuo jo nepriklauso. Jei norite vietoje paleisti nedidelį pokalbių modelį, žr. [papildomą medžiagą apie Foundry Local](../X2-FoundryLocal/README.md).

## Šiame aplanke esantys failai

| Failas | Kas tai |
|---|---|
| `README.md` | Ši laboratorija |
| `01_compare_embeddings.py` | Komandinės eilutės scenarijus ir Foundry Local adapteris |
| `embedding_tools.py` | Pagalbinis kodas: kosinusas, žodžių krepšys, artimiausias kaimynas, vertinimas, formatavimas |
| `support_questions.json` | 20 išgalvotų klausimų su teisingomis žymomis (tas pats failas kaip X2) |
| `pairs.json` | 8 išgalvotos sakinių poros |
| `requirements.txt` | Užfiksuota SDK versija |
| `tests/test_tools.py` | Pagalbinio kodo ir duomenų testai, atliekami neprisijungus |
| `tests/test_lab.py` | Scenarijaus testai su netikru SDK, atliekami neprisijungus |
| `tests/test_docs.py` | Testai, užtikrinantys, kad šis README ir kodas būtų suderinti |

## Šaltiniai

* [Generate text embeddings with Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [What is Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [14 pamoka. Įterpiniai](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->