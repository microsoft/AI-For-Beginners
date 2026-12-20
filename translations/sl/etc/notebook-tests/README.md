# Ponovljivo izvajanje zvezkov

Ta izvajalnik sodelavcem pomaga prikazati, katere celice zvezka so se dejansko izvedle, z uporabo
katere izvorne revizije in okolja Python. Shrani kopije izvedenih zvezkov
in poročilo JSON, ne da bi zamenjal izvorne zvezke.

Uspešna izvedba ni dokaz kakovosti modela. Preglejte učne
cilje, metodo vrednotenja in izmerjene rezultate ter poročilo o
izvedbi. Mape s prevodi so vedno izključene.

## Pripravite izolirano okolje

Uporabite različico Pythona, ki jo podpira lekcija, ki jo pregledujete. Navidezno
okolje loči njene pakete od paketov drugih lekcij in vašega sistemskega
Pythona. Najprej namestite združljive odvisnosti lekcije, nato pa orodja
za preverjanje iz te mape.

Na primer, iz korenske mape repozitorija v PowerShellu:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Za namestitve uporabite vir paketov ali usmerjevalni ovoj, ki ga je odobrila vaša organizacija.
URL-jev internih virov paketov ali poverilnic ne vpisujte v datoteke requirements.
Izvajalnik paketov ne namešča in namesto vas ne prenaša kode PR.

Orodja za preverjanje ne vključujejo PyTorch, TensorFlow, naborov podatkov ali uteži modelov.
Za vsak nezdružljiv sklad odvisnosti uporabite ločeno okolje. Okolj
TensorFlow in PyTorch ne združujte zgolj zato, da bi vse zbirke zagnali z enim
ukazom.

## Zaženite celoten zvezek

Najprej preglejte kodo zvezka: njeno izvajanje lahko prenese podatke, ustvari datoteke v
mapi lekcije in dostopa do vašega okolja. Izvajalnik ni peskovnik.
Vsak zvezek dobi novo jedro z isto izvedljivo datoteko Python, ki zažene
izvajalnik, ne glede na shranjeno ime jedra v zvezku.

Korenska mapa z izvorno kodo je lahko ta delovni izvod ali ločen delovni izvod točne
revizije PR. Izberite novo mapo za dokaze **zunaj** tega delovnega izvoda:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Uporabite `--notebook` večkrat, da zaženete več zvezkov. Druga možnost je, da izberete
eno vnaprej določeno zbirko:

| Zbirka | Pokritost izvorne kode | Povezani PR |
|---|---|---|
| `nlp` | Sedem zvezkov NLP s PyTorch, vključno z GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Uvod v Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Vektorske predstavitve Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Te zbirke določajo poti, ne pa odobrenih ali združenih implementacij. Zvezek, ki ga
v izbranem delovnem izvodu ni, povzroči izrecno napako, namesto da bi bil preskočen.
Usmerite `--root` na ustrezen pregledani delovni izvod PR, ko preizkušate dodatek.
Ohranite skript za preverjanje v tej veji in ga zaženite nad ločeno izvorno kodo:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` je časovna omejitev v sekundah **za posamezno celico**, vključno z učenjem/in prenosom
celic. Napaka ali prekoračitev časovne omejitve povzroči, da se ukaz konča z neničelno kodo, in ohrani
delno izvedeni zvezek. Obstoječe mape z dokazi se nikoli ne prepišejo.
Oznake zvezka, kot sta `skip-execution` ali `raises-exception` ne skrijejo napak.

## Rezultate hitrega preizkusa uporabite pošteno

Hitri preizkus izvede le prvih nekaj nepraznih kodnih celic. Hitro lahko odkrije
napako pri uvozu ali nastavitvi, ne dokazuje pa, da učenje,
vrednotenje ali poznejše vaje delujejo.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Poročilo navaja `smoke_passed`, nikoli `passed`, tudi če je zvezek krajši
od omejitve hitrega preizkusa. Celoten zagon nikoli ne sprejme `--max-cells`. Noben način
tiho ne prepisuje modelov, ne zmanjšuje števila epoh in ne nadomešča nedostopnih sredstev.

## Razložite dokaze

Preberite `report.json` skupaj z izvedenimi zvezki v `notebooks/`.
Poročila vključujejo revizijo Git in zastavico umazanega delovnega drevesa, zgoščene vrednosti SHA-256 izvornih datotek, izvedljivo datoteko Python,
različico/različice nameščenih paketov, zahtevano seme/in napravo, število celic,
pretečeni čas, skladnost odvisnosti in napake pri izvajanju.

Izvajalnik pred izvedbo počisti shranjene izhode in zahteva, da se `pip check` uspešno izvede;
privzeto uporablja nastavitve CUDA, vidne procesorju CPU, ter pred vsakim zvezkom nastavi semena za Python in nameščene pakete
NumPy/in PyTorch. Uporabite `--device auto` za ohranitev vidnosti GPE v
vašem okolju in `--seed` za spremembo začetnega semena. Koda zvezka
lahko te nastavitve prepiše; dokumentirajte njeno vedenje. Samo naključna semena ne
zagotavljajo enakih rezultatov na različni strojni opremi, z različicami paketov ali nabori podatkov.

Za ponovljivost uporabite čist delovni izvod ter ohranite specifikacijo združljivega okolja
in seznam različic. Zastavica umazanega delovnega drevesa opozarja, da
samo iz objave ni mogoče ponoviti izvorne kode: ohranite tudi pregledani popravek.
Popisi paketov vsebujejo imena/in različice, ne pa URL-jev zasebnih registrov.
Izvedeni izhodi in sporočila o napakah lahko še vedno vsebujejo občutljive podatke;
preden artefakte delite, jih preglejte.

Za pregledane prispevke uporabite še naslednja preverjanja:

| Področje | Dokazi, ki jih je treba pregledati poleg uspešne izvedbe |
|---|---|
| Odvisnosti NLP | Podprta različica Pythona, čista razrešitev odvisnosti, dejansko uporabljeni modeli in morebitni izpuščeni prenosi vnaprej naučenih vektorjev. Spremenjen ali delen zagon ni nespremenjen celoten zagon. |
| DQN | Nagrade pri učenju/in vrednotenju, število epizod, seme ter izmerjeni čas izvajanja na procesorju CPU. Odsotnost izjem ne pomeni, da je učenje konvergiralo. |
| NER | Dosledna obravnava neveljavnih/ali osirotelih oznak BIO v dekodirniku entitet in pri vrednotenju; majhen izrecen primer ter rezultati na zadržanem naboru na ravni entitet. |
| Lightning | Dejanski klici zank za učenje, validacijo in testiranje; izhod beleženja/in izrisovanja grafov. `trainer.fit(...)` ne preizkusi testne zanke. |
| Gensim | Članki, ki vsebujejo samo neznane besede, prazno združevanje v pakete in neodvisne začetne vektorske predstavitve za vsako primerjavo. |

Izvajalnik beleži, kaj se je zgodilo; teh
znanstvenih preverjanj ne potrjuje samodejno in ne razglasi nepodprtih kombinacij paketov za varne.

## Preizkusite orodje za preverjanje

Preizkusi izvajalnika zaženejo majhne ustvarjene zvezke v začasnih repozitorijih Git.
Dodatni preizkusi logike lekcij naložijo dejanske definicije iz zvezkov za uvod v
PyTorch in genetske algoritme, po potrebi pa uporabijo preproste nadomestke tenzorjev.
Potrebujejo odvisnosti orodja za preverjanje, ne pa paketov za strojno učenje,
naborov podatkov ali prenosov modelov.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Preizkusi pokrivajo ohranjanje izvorne kode, izbiro/delovne mape tolmača,
sveža jedra, vidne napake celic in prekoračitve časovne omejitve, manjkajoče zvezke, izrecno
poročanje o hitrem preizkusu, spore med odvisnostmi in izključene poti.
Preverjanja lekcij zajemajo posodobitve gradientov/parametrov, povratno iskanje za problem N-kraljic in
izhode modelov za segmentacijo v PyTorch. Pri zadnjem preverjanju preberejo izvorno kodo
zvezka in preverijo, ali modeli vračajo surove rezultate, kot to pričakujeta funkcija izgube in
prag maske. Ne dokazujejo, da se je PyTorch dejansko izvedel, niti
da je učenje konvergiralo.

Regresijski preizkusi pripomočka NLP in NER poleg tega zahtevajo NumPy iz odvisnosti lekcije,
ne pa PyTorch, TensorFlow, naborov podatkov ali prenosov modelov:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Ti naložijo dejanske pomožne funkcije in pripravljalne celice zvezka za/vrednotenje.
Preprosti nadomestki ogrodja preverjajo izgube, utežene po vzorcih, neznane
žetone, delitve povedi na učni in zadržani nabor ter maske za dopolnjevanje; izvajanje celotnega ogrodja
ostaja ločen korak preverjanja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->