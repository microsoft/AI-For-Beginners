# Utekelezaji wa daftari la kazi unaoweza kurudiwa

Mkimbizaji huu huwasaidia wachangiaji kuonyesha seli zipi za daftari la kazi zilitekelezwa hasa, kwa kutumia
toleo gani la chanzo na mazingira gani ya Python. Huhifadhi nakala za daftari zilizotekelezwa
na ripoti ya JSON bila kubadilisha daftari za chanzo.

Utekelezaji uliofanikiwa si uthibitisho wa ubora wa modeli. Kagua
malengo ya ujifunzaji, mbinu ya tathmini na matokeo yaliyopimwa pamoja na
ripoti ya utekelezaji. Folda za tafsiri hazijumuishwi kamwe.

## Andaa mazingira yaliyotengwa

Tumia toleo la Python linalotumika na somo unalokagua. Mazingira pepe
hutenganisha vifurushi vyake na masomo mengine na Python ya mfumo wako.
Sakinisha kwanza vitegemezi vinavyooana na somo, kisha zana za harness
kutoka kwenye folda hii.

Kwa mfano, kutoka kwenye mzizi wa hazina katika PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Tumia chanzo cha vifurushi au kifuniko cha uelekezaji kilichoidhinishwa na shirika lako kwa usakinishaji.
Usiweke URL za milisho ya vifurushi vya ndani au vitambulisho katika faili za requirements.
Mkimbizaji hasakinishi vifurushi wala kupakua msimbo wa PR kwa niaba yako.

Zana za harness hazijumuishi PyTorch, TensorFlow, seti za data au uzani wa modeli.
Tumia mazingira tofauti kwa kila mrundikano wa vitegemezi visivyooana. Usichanganye
mazingira ya masomo ya TensorFlow na PyTorch kwa lengo tu la kuendesha seti zote katika
amri moja.

## Endesha daftari lote

Kagua kwanza msimbo wa daftari: kuutekeleza kunaweza kupakua data, kuunda faili katika
saraka ya somo na kufikia mazingira yako. Mkimbizaji si sandbox.
Kila daftari hupata kernel mpya inayotumia kitekelezaji kilekile cha Python kinachoanzisha
mkimbizaji, bila kujali jina la kernel lililohifadhiwa kwenye daftari.

Mzizi wa chanzo unaweza kuwa checkout hii au checkout tofauti ya toleo halisi la
PR. Chagua saraka mpya ya ushahidi **nje ya** checkout hiyo:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Tumia `--notebook` zaidi ya mara moja ili kuendesha daftari kadhaa. Vinginevyo, chagua
seti moja iliyofafanuliwa awali:

| Seti | Ufunikaji wa chanzo | PR inayohusiana |
|---|---|---|
| `nlp` | Daftari saba za NLP PyTorch, ikijumuisha GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Utangulizi wa Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Vekta za Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Seti hizi hutaja njia za faili, si utekelezaji ulioidhinishwa au kuunganishwa. Daftari
lisilokuwepo kwenye checkout iliyochaguliwa litaonyesha hitilafu wazi badala ya kurukwa.
Elekeza `--root` kwenye checkout ya PR iliyokaguliwa inayofaa unapojaribu nyongeza.
Weka hati ya harness kwenye tawi hili na uiendeshe dhidi ya chanzo hicho tofauti:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` ni kikomo cha sekunde **kwa kila seli**, pamoja na seli za mafunzo/na upakuaji
wa seli. Hitilafu au muda kuisha husababisha amri kutoka ikiwa na hali isiyo sifuri na huhifadhi
daftari lililotekelezwa kwa sehemu. Saraka zilizopo za ushahidi hazibadilishwi kamwe.
Lebo za daftari kama vile `skip-execution` au `raises-exception` hazifichi hitilafu.

## Tumia matokeo ya majaribio ya haraka kwa uaminifu

Jaribio la haraka hutekeleza seli chache tu za kwanza zisizo tupu za msimbo. Linaweza kufichua
hitilafu ya uingizaji au usanidi haraka, lakini halithibitishi kwamba mafunzo,
tathmini au mazoezi ya baadaye yanafanya kazi.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Ripoti inasema `smoke_passed`, kamwe `passed`, hata kama daftari ni fupi
kuliko kikomo cha jaribio la haraka. Utekelezaji kamili haukubali kamwe `--max-cells`. Hakuna hali yoyote
inayobadilisha modeli kimyakimya, kupunguza enzi za mafunzo au kuchukua nafasi ya rasilimali zisizopatikana.

## Tafsiri ushahidi

Soma `report.json` pamoja na daftari zilizotekelezwa chini ya `notebooks/`.
Ripoti zinajumuisha toleo la Git na kiashiria cha mabadiliko yasiyowekwa kwenye commit, heshi za SHA-256 za chanzo, kitekelezaji cha Python
na toleo lake/pamoja na matoleo ya vifurushi vilivyosakinishwa, mbegu iliyoombwa/kifaa, idadi ya seli
muda uliotumika, ulinganifu wa vitegemezi na hitilafu za utekelezaji.

Mkimbizaji hufuta matokeo yaliyohifadhiwa kabla ya utekelezaji, huhitaji `pip check` ifaulu,
hutumia mipangilio chaguomsingi ya CUDA inayoonekana kwa CPU, na huweka mbegu ya Python na vifurushi vyovyote vya
NumPy/PyTorch vilivyosakinishwa kabla ya kila daftari. Tumia `--device auto` ili kuhifadhi mwonekano wa GPU wa
mazingira yako na `--seed` kubadilisha mbegu ya awali. Msimbo wa daftari
unaweza kubatilisha mipangilio hiyo; andika tabia yake. Mbegu nasibu pekee hazihakikishi
matokeo yanayofanana katika vifaa, matoleo ya vifurushi au seti za data tofauti.

Ili kurudia matokeo, tumia checkout safi na uhifadhi maelezo ya mazingira yanayooana
pamoja na orodha ya matoleo. Kiashiria cha mabadiliko ni onyo kwamba
commit pekee haiwezi kurudia chanzo: hifadhi pia kiraka kilichokaguliwa.
Orodha za vifurushi zina majina/na matoleo, si URL za sajili za faragha.
Matokeo yaliyotekelezwa na ujumbe wa hitilafu bado vinaweza kuwa na taarifa nyeti;
kagua vizalia vya utekelezaji kabla ya kuvishiriki.

Tumia ukaguzi huu wa ziada kwa michango iliyokaguliwa:

| Eneo | Ushahidi wa kukagua pamoja na utekelezaji uliofanikiwa |
|---|---|
| Vitegemezi vya NLP | Toleo la Python linalotumika, utatuzi safi wa vitegemezi, modeli zilizotumika kweli na upakuaji wowote wa vekta zilizofunzwa awali ulioachwa. Utekelezaji uliorekebishwa au wa sehemu si utekelezaji kamili usiobadilishwa. |
| DQN | Mafunzo/zawadi za tathmini, idadi ya vipindi, mbegu na muda wa CPU uliopimwa. Usihitimishe kuwa muunganiko umefikiwa kwa sababu tu hakuna vighairi vilivyotokea. |
| NER | Ushughulikiaji thabiti wa/lebo za BIO zisizo halali au zilizobaki peke yake kati ya dekoda ya huluki na tathmini; mfano mdogo ulio wazi pamoja na alama za kiwango cha huluki kwenye data iliyotengwa kwa majaribio. |
| Lightning | Mafunzo halisi, uthibitishaji na miito ya mizunguko ya majaribio; matokeo ya/uchoraji wa grafu wa logger. `trainer.fit(...)` haijaribu mzunguko wa majaribio. |
| Gensim | Makala zenye maneno yasiyojulikana pekee, upangaji wa makundi ulio tupu na vekta za mwanzo zinazojitegemea kwa kila ulinganisho. |

Mkimbizaji hurekodi kilichotokea; hauidhinishi kiotomatiki ukaguzi huu wa
kisayansi wala kutangaza mchanganyiko wa vifurushi visivyotumika kuwa salama.

## Jaribu harness

Majaribio ya mkimbizaji hutekeleza daftari madogo yaliyoundwa ndani ya hazina za Git za muda.
Majaribio ya ziada ya mantiki ya masomo hupakia fasili halisi kutoka kwenye daftari za utangulizi wa
PyTorch na kanuni za kijeni, yakitumia vibadala vyepesi vya tensor
inapohitajika. Yanahitaji vitegemezi vya harness, lakini si vifurushi vya ML,
seti za data au upakuaji wa modeli.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Majaribio hukagua uhifadhi wa chanzo, uteuzi wa/saraka ya kufanya kazi ya kitekelezaji,
kernels mpya, hitilafu za seli zinazoonekana na muda kuisha, daftari zinazokosekana,
ripoti ya wazi ya jaribio la haraka, migongano ya vitegemezi na njia zilizotengwa.
Ukaguzi wa somo hushughulikia vigezo/sasisho za gradienti, urejeaji wa nyuma wa N-queens na
matokeo ya modeli za ugawaji za PyTorch. Kwa mfano wa mwisho, husoma
chanzo cha daftari na kuthibitisha kuwa modeli hurejesha alama ghafi, kama inavyotarajiwa na chaguo za kukokotoa za hasara na
kizingiti cha barakoa. Hauthibitishi utekelezaji halisi wa PyTorch wala
muunganiko wa mafunzo.

Majaribio ya urejeshi ya kisaidizi cha NLP na NER pia yanahitaji NumPy kutoka kwenye vitegemezi vya somo,
lakini si PyTorch, TensorFlow, seti za data au upakuaji wa modeli:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Haya hupakia chaguo za kukokotoa halisi za visaidizi na seli za maandalizi ya/tathmini
za daftari. Vibadala vyepesi vya mifumo hukagua hasara zenye uzani kulingana na sampuli, tokeni zisizojulikana, migawanyo ya sentensi zilizotengwa kwa majaribio na barakoa za padding; utekelezaji kamili wa mfumo
hubaki kuwa hatua tofauti ya uthibitishaji.
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->