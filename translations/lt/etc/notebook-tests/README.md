# Pakartojamas užrašinės vykdymas

Ši vykdymo priemonė padeda bendraautoriams parodyti, kurie užrašinės langeliai iš tikrųjų buvo vykdomi, naudojant
kurią šaltinio reviziją ir Python aplinką. Ji išsaugo įvykdytų užrašinių kopijas
ir JSON ataskaitą, nepakeisdama pradinių užrašinių.

Sėkmingas vykdymas neįrodo modelio kokybės. Peržiūrėkite mokymosi
tikslus, vertinimo metodą ir išmatuotus rezultatus, taip pat vykdymo
ataskaitą. Vertimų aplankai visada neįtraukiami.

## Paruoškite izoliuotą aplinką

Naudokite peržiūrimoje pamokoje palaikomą Python versiją. Virtualioji
aplinka laiko jos paketus atskirai nuo kitų pamokų ir jūsų sistemos
Python. Pirmiausia įdiekite su pamoka suderinamas priklausomybes, tada šio aplanko karkaso
įrankius.

Pavyzdžiui, iš saugyklos šakninio katalogo PowerShell aplinkoje:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Diegdami naudokite organizacijos patvirtintą paketų šaltinį arba maršrutizavimo apvalkalą.
Nedėkite vidinių paketų kanalų URL ar prisijungimo duomenų į requirements failus.
Vykdymo priemonė už jus neįdiegia paketų ir neatsisiunčia PR kodo.

Karkaso įrankiuose nėra PyTorch, TensorFlow, duomenų rinkinių ar modelių svorių.
Kiekvienam nesuderinamų priklausomybių rinkiniui naudokite atskirą aplinką. Nemaišykite
TensorFlow ir PyTorch pamokų aplinkų vien tam, kad visus rinkinius paleistumėte viena
komanda.

## Paleiskite visą užrašinę

Pirmiausia peržiūrėkite užrašinės kodą: jį vykdant gali būti atsisiunčiami duomenys, kuriami failai
pamokos kataloge ir pasiekiama jūsų aplinka. Vykdymo priemonė nėra smėliadėžė.
Kiekviena užrašinė gauna naują branduolį, naudojant tą patį Python vykdomąjį failą, kuris paleidžia
vykdymo priemonę, neatsižvelgiant į užrašinėje išsaugotą branduolio pavadinimą.

Šaltinio šaknis gali būti šis checkout arba atskiras tikslios PR
revizijos checkout. Pasirinkite naują įrodymų katalogą **už** to checkout ribų:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Naudokite `--notebook` daugiau nei kartą, kad paleistumėte kelias užrašines. Arba pasirinkite
vieną iš anksto apibrėžtą rinkinį:

| Rinkinys | Šaltinio aprėptis | Susijęs PR |
|---|---|---|
| `nlp` | Septynios NLP užrašinės su PyTorch, įskaitant GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightning įvadas | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim įterpiniai | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Šie rinkiniai nurodo kelius, o ne patvirtintas ar sujungtas realizacijas. Užrašinė,
kurios nėra pasirinktame checkout, aiškiai nurodoma kaip klaida, o ne praleidžiama.
Nurodykite `--root` atitinkamą peržiūrėto PR checkout, kai bandote papildymą.
Palikite karkaso scenarijų šioje šakoje ir paleiskite jį su ta atskira šaltinio kopija:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` yra sekundėmis nurodytas limitas **vienam langeliui**, įskaitant mokymo/atsisiuntimo
langelius. Dėl klaidos arba skirtojo laiko viršijimo komanda baigiasi ne nuliu ir išsaugo
dalinai įvykdytą užrašinę. Esami įrodymų katalogai niekada neperrašomi.
Užrašinės žymos, tokios kaip `skip-execution` arba `raises-exception` neslepia klaidų.

## Sąžiningai interpretuokite greitojo patikrinimo rezultatus

Greitojo patikrinimo paleidimas vykdo tik kelis pirmuosius netuščius kodo langelius. Jis gali greitai atskleisti
importavimo arba sąrankos klaidą, tačiau neįrodo, kad mokymas,
vertinimas ar vėlesnės užduotys veikia.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Ataskaitoje rašoma `smoke_passed`, niekada `passed`, net jei užrašinė trumpesnė
už greitojo patikrinimo limitą. Viso paleidimo metu niekada nepriimama `--max-cells`. Nė vienas režimas
tyliai neperrašo modelių, nesumažina epochų ir nepakeičia neprieinamų išteklių.

## Įvertinkite įrodymus

Skaitykite `report.json` kartu su įvykdytomis užrašinėmis, esančiomis `notebooks/`.
Ataskaitose pateikiama Git revizija ir nešvarių pakeitimų žyma, šaltinio SHA-256 maišos, Python
vykdomojo failo/versija, įdiegtų paketų versijos, prašyta pradinė reikšmė/įrenginys, langelių
skaičius, trukmė, priklausomybių suderinamumas ir vykdymo klaidos.

Vykdymo priemonė prieš vykdymą išvalo išsaugotus rezultatus, reikalauja, kad `pip check` būtų sėkmingai įvykdytas,
pagal numatytuosius nustatymus naudoja CPU matomus CUDA nustatymus ir nustato Python bei visų įdiegtų
ir/paketų pradines reikšmes prieš kiekvieną užrašinę. Naudokite `--device auto` , kad išsaugotumėte savo
ir naudokite `--seed` pradinei reikšmei pakeisti. Užrašinės
kodas gali pakeisti šiuos nustatymus; dokumentuokite jo elgseną. Vien atsitiktinės reikšmės pradžiai
negarantuoja identiškų rezultatų skirtingoje aparatinėje įrangoje, naudojant skirtingas paketų versijas ar duomenų rinkinius.

Kad rezultatai būtų atkuriami, naudokite švarų checkout ir išsaugokite suderinamos aplinkos
specifikaciją bei versijų sąrašą. Nešvarių pakeitimų žyma įspėja, kad
vien pagal commit negalima atkurti šaltinio: taip pat išsaugokite peržiūrėtą pataisą.
Paketų sąrašuose pateikiami pavadinimai/ir versijos, o ne privačių registrų URL.
Įvykdytų užrašinių išvestyse ir klaidų pranešimuose vis tiek gali būti neskelbtinos informacijos;
prieš dalindamiesi peržiūrėkite artefaktus.

Peržiūrėkite šiuos papildomus tikrinimus dėl peržiūrimų pakeitimų:

| Sritis | Be sėkmingo vykdymo tikrintini įrodymai |
|---|---|
| NLP priklausomybės | Palaikoma Python versija, švarus priklausomybių išsprendimas, iš tikrųjų naudoti modeliai ir bet kokie praleisti iš anksto parengtų vektorių atsisiuntimai. Pakeistas arba dalinis paleidimas nėra nepakeistas visas paleidimas. |
| DQN | Mokymo/ir vertinimo apdovanojimai, epizodų skaičius, pradinė reikšmė ir išmatuotas CPU vykdymo laikas. Nedarykite išvados apie konvergenciją vien dėl to, kad nebuvo išimčių. |
| NER | Nuoseklus netinkamų/arba našlaičių BIO žymų apdorojimas tarp esybių dekoderio ir vertinimo; mažas aiškus pavyzdys ir atskirai paliktų duomenų esybių lygmens balai. |
| Lightning | Tikri mokymo, validavimo ir testavimo ciklų iškvietimai; registravimo įrankio/braižymo išvestis. `trainer.fit(...)` neišbando testavimo ciklo. |
| Gensim | Tik nežinomų žetonų turintys straipsniai, tuščias grupavimas ir nepriklausomi pradiniai įterpiniai kiekvienam palyginimui. |

Vykdymo priemonė užfiksuoja, kas įvyko; ji automatiškai nepatvirtina šių
mokslinių patikrų ir nepaskelbia nepalaikomų paketų derinių saugiais.

## Patikrinkite karkasą

Vykdymo priemonės testai vykdo mažas sugeneruotas užrašines laikinosiose Git saugyklose.
Papildomi pamokų logikos testai įkelia tikruosius apibrėžimus iš PyTorch
įvado ir genetinių algoritmų užrašinių, prireikus naudodami lengvus tensorų imitatorius.
Jiems reikia karkaso priklausomybių, bet ne ML paketų,
duomenų rinkinių ar modelių atsisiuntimų.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Testai apima šaltinio išsaugojimą, interpretatoriaus/darbinio katalogo parinkimą,
naujus branduolius, matomas langelių klaidas ir skirtųjų laikų viršijimus, trūkstamas užrašines, aiškų
greitojo patikrinimo ataskaitų teikimą, priklausomybių konfliktus ir neįtrauktus kelius.
Pamokų patikros apima parametrų/gradientų atnaujinimus, N karalienių grįžtamąją paiešką ir
PyTorch segmentavimo modelių išvestį. Pastaruoju atveju jos nuskaito
užrašinės šaltinį ir patikrina, ar modeliai grąžina neapdorotus balus, kaip tikisi nuostolio funkcija ir
kaukės slenkstis. Jos neįrodo tikro PyTorch vykdymo ar
mokymo konvergencijos.

NLP pagalbinės funkcijos ir NER regresijos testams papildomai reikia NumPy iš pamokos
priklausomybių, bet ne PyTorch, TensorFlow, duomenų rinkinių ar modelių atsisiuntimų:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Šie testai įkelia tikrąsias pagalbines funkcijas ir užrašinės paruošimo/vertinimo
langelius. Lengvi karkasų imitatoriai tikrina pagal pavyzdžių svorius apskaičiuojamus nuostolius, nežinomus
žetonus, atskirtus sakinių rinkinius ir užpildo kaukes; visas vykdymas tikruoju karkasu
lieka atskiru patvirtinimo etapu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->