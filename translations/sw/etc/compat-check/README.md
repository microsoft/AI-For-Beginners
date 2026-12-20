# Kikagua uoanifu wa Python

Tumia folda hii kujibu swali moja kabla ya kubadilisha toleo la Python katika
kozi: **je, kila faili la mahitaji katika mkondo linaweza kusakinishwa kutoka kwa wheel kwenye
Python hiyo?**

Kikagua huuliza kisuluhishi cha pip. Hakisakinishi kifurushi chochote, hakijengi
chochote kutoka kwa msimbo chanzo na hakiendeshi msimbo wa notebook. Kwa hiyo kompyuta mpakato yenye Python moja
inaweza kutathmini Python 3.11, 3.12, 3.13, 3.14 na 3.15 kwenye Windows na
Linux. Python lengwa ni nambari tu ambayo pip huambiwa itumie.

> **Rasimu ya kukaguliwa na msimamizi.** Hakuna chochote katika folda hii kinachoendeshwa katika CI.
> workflow katika `ci-draft/` imewekwa nje ya `.github/` kwa makusudi.

## Yaliyomo katika folda hii

| Njia | Madhumuni |
|---|---|
| `check_lane.py` | Kikagua. Hutumia maktaba ya kawaida ya Python pekee. |
| `lanes.json` | Ufafanuzi wa mikondo, seti za mahitaji, mifumo na orodha ya yaliyotarajiwa kushindwa. |
| `fixtures/` | Uendeshaji wa kisuluhishi uliorekodiwa, ili majaribio na `--from-fixtures` viweze kufanya kazi bila mtandao. |
| `tests/` | Majaribio ya vitengo ya nje ya mtandao. Hayawashi pip kamwe. |
| `ci-draft/lane-checks.yml` | Rasimu ya workflow ya GitHub Actions, si amilifu. |

## Endesha mkondo

1. Kutoka kwenye mzizi wa hifadhi, tengeneza mazingira madogo ya kikagua. Tumia
   Python 3.10 au mpya zaidi: majaribio ya vitengo yanafaulu kwenye 3.10, 3.11, 3.12, 3.13, 3.14
   na 3.15; matoleo ya zamani hayakujaribiwa. Python ya mkondo haihitaji
   kusakinishwa.

   ```powershell
   python -m venv .venv-compat
   ```

   Kwenye Linux au macOS tumia `python3 -m venv .venv-compat`, na endesha
   `./.venv-compat/bin/python` popote amri zilizo hapa chini zinapoonyesha
   `.\.venv-compat\Scripts\python.exe`. Kikagua kinahitaji chaguo la `--report`
   pip na kilijaribiwa tu kwa pip 26.1 na 26.3, kwa hiyo tumia pip 26 au mpya zaidi.

2. Kagua mkondo mmoja, au yote:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Soma mstari wa hali kwa kila faili la mahitaji (tazama jedwali lililo hapa chini). Msimbo wa
   kutoka ni `0` ikiwa kila faili litatatuliwa au ni hitilafu iliyotarajiwa, `1`
   ikiwa ukaguzi wa mkondo umeshindwa, na `2` ikiwa kuna tatizo na zana,
   faharasa au `lanes.json`. `2` si ushahidi kuhusu mkondo: iendeshe tena.

pip husoma faharasa ya vifurushi kutoka kwenye **usanidi wako wa pip**. Kikagua
hakikubali chaguo la faharasa, hakichapishi kamwe anwani ya faharasa na hakiandiki
kwenye faili. Usiongeze anwani ya faharasa, tokeni au kitambulisho cha siri kwenye faili yoyote
katika folda hii.

## Soma matokeo

| Hali | Maana |
|---|---|
| `RESOLVES` | pip imepata wheel kwa kila kifurushi kwenye Python na mfumo huu. |
| `NO WHEEL FOR <platform>` | Angalau hitaji moja halina wheel inayoweza kusakinishwa. Mistari ya vizuizi hutaja kifurushi, toleo na sababu (kwa mfano `Requires-Python`, hakuna wheel ya lebo hii, au kuna toleo tangulizi pekee). |
| `CONFLICT` | Kila kifurushi kina wheel, lakini matoleo yaliyobandikwa hayawezi kutimizwa yote pamoja. Vifurushi vinavyokinzana vimetajwa. |
| `EXPECTED-FAIL` | Seti inashindwa kama `lanes.json` inavyosema inavyopaswa, na sababu imechapishwa. |
| `UNEXPECTED-PASS` | Seti iliyoorodheshwa kama hitilafu iliyotarajiwa sasa inatatuliwa. Iondoe kwenye `expected_fail` na ufurahi. |
| `ERROR` | Zana au faharasa ilikuwa na tatizo (muda umeisha, hitilafu ya HTTP). Iendeshe tena. |

Jedwali la vifurushi huorodhesha kila kifurushi kilichotatuliwa pamoja na toleo lake na lebo ya wheel.
Alama ya `*` huonyesha kifurushi kilichoandikwa katika faili la mahitaji. Vingine vililetwa
kama vitegemezi.

Kizuizi kilichowekwa alama ya `(needed by <package>)` ni tegemezi ambacho pip ilikidhi kupitia
kifurushi kingine. Dokezo la pip kuhusu matoleo yaliyorukwa halitaji mradi ambao
kila toleo linahusiana nao, kwa hiyo kikagua hakitumii dokezo hilo kwa kizuizi cha aina hiyo,
au kwa kizuizi chochote kinachopatikana katika uendeshaji wa mahitaji kadhaa. Huripoti
`no-wheel` isipokuwa pip yenyewe iseme kwamba kifurushi hicho kinahitaji
Python tofauti. Kikagua hutumia dokezo hilo tu kinapouliza pip kuhusu hitaji moja
peke yake. Ndiyo maana `--no-diagnose`, ambayo huruka uendeshaji huo wa hitaji moja,
huonyesha kifurushi ambacho toleo lake jipya zaidi linahitaji Python nyingine kama `no-wheel`.

Ili kupata picha kamili ya Python moja, kagua faili la mahitaji moja kwa moja:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Ili kujaza matriki ya Python na mifumo kadhaa (hili huchukua muda;
`--record` huhifadhi kila kisanduku, na `--reuse` huruka visanduku ambavyo tayari vimehifadhiwa):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Tumia `--list` kuona kila seti ya mahitaji, mfumo na mkondo.

## Jinsi inavyofanya kazi

Kwa kila kisanduku (seti moja ya mahitaji, Python moja, mfumo mmoja) kikagua huendesha

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

na kusoma ripoti ya JSON kutoka kwenye matokeo ya pip. Hakuna kinachosakinishwa, na
ripoti (yenye anwani za upakuaji) hukata sehemu zake zisizohitajika ikiwa bado iko kwenye kumbukumbu, kwa hiyo
anwani hizo hazifikii faili kamwe.

- **Kwa nini ni nafuu:** faharasa hutoa metadata ya vifurushi, kwa hiyo pip haifanyi
  upakuaji wa wheel kubwa ili kuvitatua.
- **Kwa nini `--only-binary=:all:`:** kozi haipaswi kukusanya vifurushi kwenye kompyuta ya
  mwanafunzi. Kifurushi chenye toleo la msimbo chanzo pekee huhesabiwa kuwa “hakina wheel”.
- **Alama za mazingira:** kikagua huambia pip ni thamani zipi za `sys_platform`,
  `os_name` na zinazofanana nazo zinazotumika kwa mfumo lengwa. Alama zilizo
  katika `allowed_marker_overrides` ndizo pekee zinazoweza kubatilishwa.
- **Mistari iliyorukwa:** ikiwa alama ya mstari yenyewe si kweli kwa Python lengwa (kwa
  mfano `foundry-local-sdk>=2.5.0; python_version < "3.15"` imekaguliwa kwenye 3.15),
  pip huruka mstari huo bila hitilafu yoyote. Kikagua huchapisha `note:` kwa kila
  mstari uliorukwa, kwa hiyo alama haiwezi kuficha wheel inayokosekana kwa bahati mbaya. Ili kufanya
  pip ishindwe waziwazi, weka kiwango cha chini kisicho na alama na uache alama hiyo.
- **Kutafuta chanzo cha tatizo:** faili zima linaposhindwa, kikagua hujaribu kila
  hitaji peke yake, huondoa yale yanayoshindwa, kisha hutatua yaliyosalia tena.
  Hivyo ndivyo uendeshaji mmoja wa mkondo unavyoweza kutaja vizuizi kadhaa (na jinsi mgongano halisi
  unavyotofautishwa na wheel inayokosekana).
- **Matoleo tangulizi:** ikiwa toleo tangulizi pekee ndilo linaloweza kusakinishwa, hali
  ni `NO WHEEL` isipokuwa seti iombe `pre` katika `lanes.json`.

### Mifumo

| Jina katika `lanes.json` | Maana yake |
|---|---|
| `win_amd64` | Windows kwenye x86-64. |
| `manylinux2014_x86_64` | Linux yenye lebo ya wheel ya kawaida ya zamani zaidi. |
| `manylinux_2_28_x86_64` | Linux yenye glibc ya sasa. Tumia hii kwa mikondo ya Linux: NumPy 2.3 na mpya zaidi huchapisha `manylinux_2_27` na `manylinux_2_28` wheel, kwa hiyo `manylinux2014_x86_64` hutoa matokeo yasiyo sahihi ya “hakuna wheel” kwao. |
| `macosx_14_0_arm64` | macOS kwenye Apple silicon. |

## Badilisha mkondo

Kila kitu kiko katika `lanes.json`.

1. Ili kuongeza seti ya mahitaji, ongeza ingizo chini ya `requirement_sets`. Elekeza
   kwenye faili (`"file": "requirements.txt"`), kwenye `pip:` orodha ya faili la conda
   (`"file": "environment.yml", "section": "pip"`), au orodhesha mistari moja kwa moja
   (`"inline": ["numpy>=2"]`).
2. Ili kuitumia katika mkondo, ongeza jina lake kwenye `sets`. Seti hizo lazima zituliwe.
3. Ili kurekodi tatizo linalojulikana, hamishia seti kwenye `expected_fail` pamoja na
   vifurushi na sababu ya angalau sentensi moja:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Endesha mkondo tena. Kizuizi kinapoondolewa utaona `UNEXPECTED-PASS`,
   ambayo ni ishara ya kusasisha `lanes.json` na mpango.

## Rekodi uendeshaji kwa ajili ya majaribio

Faili saidizi zina majibu ya kisuluhishi huku anwani zote zikiondolewa. Kwa kila uendeshaji wa pip,
faili saidizi huhifadhi mistari ya mahitaji, msimbo wa kutoka, maandishi ya hitilafu ya pip na
ripoti iliyopunguzwa: jina la kifurushi, toleo, jina la faili la wheel, na iwapo kiliombwa,
kiliondolewa au kilizuiliwa na `Requires-Python`. Halihifadhi kamwe anwani ya upakuaji,
hashi ya faili, anwani ya faharasa au njia ya ndani. Rekodi faili hizo tena
baada ya kubadilisha `lanes.json` au faili la mahitaji:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Cheza tena bila pip au mtandao:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Faili saidizi huwa “limepitwa na wakati” mistari ya mahitaji, toleo la Python,
mfumo au ubatilishaji wa alama unapobadilika. Kikagua husema hivyo badala ya
kubahatisha.

## Endesha majaribio

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Majaribio hayahitaji mtandao. Pia hukagua kwamba hakuna faili iliyojumuishwa iliyo na URL,
kiungo cha upakuaji, hashi ya faili au njia ya ndani.

## Mambo ambayo kikagua hakiwezi kukuambia

- **Vifurushi vya Conda.** `pytorch`, `torchvision` na `opencv` katika faili za conda
  si vifurushi vya pip na havikaguliwi. Seti ya
  `conda-pins-proxy` huuliza tu pip kuhusu matoleo yale yale yaliyobandikwa
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` na kadhalika). Miundo ya conda
  ni tofauti, kwa hiyo ichukulie seti hiyo kama kidokezo, si uthibitisho.
- **Iwapo msimbo unaendeshwa.** Seti iliyotatuliwa bado inaweza kushindwa wakati wa kuingiza au kuendesha
  msimbo. Tumia `etc/notebook-tests` kuendesha notebook.
- **Ukweli wa chanzo cha awali.** Matokeo yanaeleza faharasa ya vifurushi ambayo pip yako
  imesanidiwa kutumia. Wheel mpya zaidi inaweza kuwepo kwenye faharasa nyingine, na faharasa
  inaweza kuchelewa kusasishwa ikilinganishwa na sajili ya umma.
- **CI ya umma.** Vifuatiliaji vinavyopangishwa na GitHub hutumia sajili ya umma. Uendeshaji uliofaulu
  huko huonyesha kile kinachotolewa na sajili ya umma. Haithibitishi kwamba faharasa
  kwenye kompyuta yako inatoa faili zilezile.
- **Vifurushi vinavyosakinishwa kutoka Git.** Mistari ya mahitaji yenye URL au njia
  hukatalia kwa makusudi, kwa hiyo faili la mahitaji haliwezi kuelekeza kikagua kwenye faharasa nyingine.

Ukisimamisha uendeshaji mapema, futa folda ya `.compat-check-work` inayoiacha
nyuma, au uchague eneo jingine kwa kutumia `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->