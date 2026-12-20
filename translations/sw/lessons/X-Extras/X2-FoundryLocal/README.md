# Endesha Modeli Ndogo ya Lugha kwenye Kompyuta Yako Mwenyewe kwa Kutumia Foundry Local

Karibu! Sehemu hii ya ziada ya hiari hukuonyesha jinsi ya kuendesha **modeli ya lugha** (programu inayosoma maandishi na kuandika maandishi) kabisa **kwenye kompyuta yako mwenyewe**. Njia inayohitajika haihitaji akaunti, ufunguo wala malipo, na hakuna modeli itakayopakuliwa hadi useme ndiyo.

Utaipa modeli kazi mbili ndogo. Kwanza, inapanga maswali 20 ya kubuni kuhusu usaidizi wa kozi katika lebo tano, kisha uta **pima** majibu yake kwa kutumia kanuni rahisi za Python. Pili, inajibu swali kwa kuuliza kitendaji kidogo cha kutafuta, cha kusoma pekee, (kitendea **zana**) kinachotafuta ni somo gani linalohusu mada fulani. Modeli ndogo sana hufanya makosa mengi, na hilo ndilo kusudi la somo hili: utapima makosa hayo, utasoma baadhi yake mwenyewe, na kuamua ni kwa kiwango gani unaweza kuiamini modeli.

Hakuna somo jingine linalotegemea hili, kwa hivyo unaweza kuliruka sasa na kurudi wakati wowote upendapo.

## Utajifunza Nini

* Foundry Local ni nini, na jinsi ya kuendesha modeli kwa SDK yake ya Python
* Jinsi ya kuona taarifa za modeli (ukubwa, leseni, kifaa) *kabla* ya kukubali kuipakua
* Jinsi ya kutuma ujumbe mmoja wa mazungumzo na kusoma jibu, hesabu ya tokeni na muda
* Jinsi ya kupima modeli kwa maswali 20 yenye lebo, na kwa nini alama inahitaji *kipeuo* ("6 kati ya 20", si asilimia pekee)
* Jinsi ya kukagua mwenyewe jibu moja lisilo sahihi na kuamua ikiwa ni kosa la modeli, lebo inayoweza kujadiliwa au tatizo la kipimaji
* Jinsi modeli inavyoweza kuita zana kwa usalama: kagua hoja, endesha kitendaji cha kusoma pekee, kisha tuma matokeo tena

## Foundry Local Ni Nini?

**Foundry Local** ni mazingira ya Microsoft ya kuendesha modeli za AI kwenye kifaa chako mwenyewe. Inakupa SDK ya Python **SDK** (kifurushi cha kutengeneza programu kinachoruhusu msimbo wako kuitumia), katalogi ya modeli zilizotayarishwa kwa kompyuta za kawaida, na matumizi ya kiotomatiki ya maunzi yako, huku CPU ikitumika kama mbadala. Kila modeli inaweza kuwa na *matoleo*. Toleo ni muundo mmoja wa modeli kwa aina moja ya maunzi: kichakataji (CPU), kadi ya michoro (GPU) au kitengo cha uchakataji wa neva (NPU). Somo hili hutumia toleo la CPU kila wakati, ili kila mwanafunzi apate aina ileile ya uendeshaji.

Kwa SDK, modeli huendeshwa **ndani ya programu yako ya Python**, kwa hivyo huhitaji kuanzisha seva tofauti. Foundry Local pia ina zana ya mstari wa amri (ambayo bado iko katika toleo la majaribio) na seva ya wavuti ya ndani ya hiari. Somo hili halitumii chochote kati ya hivyo.

Je, ni ya faragha? Nyaraka za Microsoft zinasema kwamba maelekezo na majibu huchakatwa kwenye kifaa, na kwamba Foundry Local bado inaweza kutumia mtandao kupakua modeli na vipengele, na kwa uchunguzi wa hiari. Haihitaji usajili wa Azure. Kuendesha modeli ndani ya kompyuta yako kunahakikisha maandishi yako yanabaki kwenye kompyuta hiyo, lakini hakufanyi modeli iwe sahihi au salama, kwa hivyo soma sehemu ya Matumizi Yanayowajibika kabla ya kutumia modeli kwa jambo lolote halisi.

Maneno machache yanayotumiwa katika somo hili:

| Neno | Maana yake hapa |
|---|---|
| modeli | faili kubwa la namba linalobadilisha maandishi yako kuwa jibu |
| jina mbadala | jina fupi la modeli kwenye katalogi, kama vile `qwen2.5-0.5b` (hiyo `0.5b` inamaanisha takriban nusu bilioni ya namba zinazoweza kurekebishwa, ambayo ni ndogo sana ikilinganishwa na modeli zinazotumiwa na huduma za mazungumzo zinazopangishwa) |
| tokeni | kipande kidogo cha maandishi, takriban neno fupi au sehemu ya neno |
| lebo sahihi | jibu tuliloamua kuwa sahihi *kabla* modeli yoyote haijaona swali |
| kipeuo | jumla ambayo alama inatolewa kati yake: katika "6 kati ya 20", kipeuo ni 20 |
| zana | kitendaji cha kawaida ambacho modeli inaweza *kuomba* msimbo wako ukitekeleze |

## Kabla ya Kuanza

| Unachohitaji | Maelezo |
|---|---|
| Python | 3.11 hadi 3.14, masafa yaliyotajwa na SDK iliyobainishwa. Tulijaribu somo kwa modeli halisi kwenye Python 3.13.14, na majaribio ya vitengo kwenye kila toleo katika masafa hayo (tazama [Tuliyojaribu na Tusiyojaribu](#what-we-tested-and-what-we-did-not)) |
| Nafasi ya diski | takriban MB 300 kwa vifurushi vya Python, pamoja na MB 822 kwa modeli tuliyoijaribu, baada ya kukubali kuipakua |
| Kumbukumbu | katika majaribio yetu, hati ilitumia takriban GB 1.6 katika kilele cha matumizi |
| Muda | tenga dakika chache. Katika majaribio yetu, SDK ilichukua sekunde 20 hadi 36 kuanza, na somo lote lilichukua sekunde 97 (uendeshaji wetu wa hati uliokuwa wa haraka zaidi) hadi sekunde 213 (uendeshaji wa daftari) kwenye kompyuta yenye shughuli nyingi |
| Akaunti, ufunguo au malipo | hakuna |
| Ilijaribiwa kwenye | kompyuta mpakato ya Windows 11 x64, huku modeli ikiendeshwa kwenye CPU (tazama Tofauti za Majukwaa) |

Ikiwa bado hujaiweka Python kwa ajili ya kozi, anza na [Jinsi ya kuendesha msimbo](../../0-course-setup/how-to-run.md).

## Sakinisha

Fungua terminali kwenye folda hii (`lessons/X-Extras/X2-FoundryLocal`) na uunde **mazingira pepe**. Hiyo ni folda ya faragha ya vifurushi, ili somo hili lisibadilishe mazingira yako mengine ya Python.

Kwenye Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

Kwenye macOS au Linux (tulijaribu amri za Windows pekee):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` lazima ichapishe toleo kati ya 3.11 na 3.14. Ikiwa badala yake unatumia mazingira ya conda ya kozi, endesha `python --version` kwanza humo, kwa sababu SDK hii haisakinishwi kwenye matoleo ya zamani au mapya zaidi. `pip install -r requirements.txt` kisha husakinisha SDK na mahitaji yake, ambalo ndilo hatua pekee ya usakinishaji. Huhitaji kusakinisha zana ya mstari wa amri ya Foundry Local.

Hati haihitaji kitu kingine. Ili kuendesha **daftari** kutoka kwenye mazingira mapya pepe, mazingira hayo pia yanahitaji kiini cha daftari: endesha `pip install ipykernel` humo (tuliendesha daftari kwa kutumia `ipykernel` 7.4.0), au tumia mazingira ya conda ya kozi, ambayo tayari yanajumuisha kiini hicho.

### Kwa Nini Toleo Hili Mahususi la SDK?

`requirements.txt` ina mstari mmoja: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** hubainisha toleo moja kimakusudi. Tulichagua toleo jipya zaidi lililofaulu ukaguzi wetu, ambalo si toleo jipya zaidi lililopo: tarehe 2026-12-11, toleo jipya zaidi kwenye faharasa ya vifurushi tuliyotumia lilikuwa 2.5.0. Katika jaribio dogo la zana ambalo halipo kwenye folda hii (zana moja ya hali ya hewa, kisha ombi la pili linalotuma matokeo ya zana tena), toleo la 2.4.1 lilitumia matokeo katika jibu lake, lakini toleo la 2.5.0 lilifanya wito uleule wa zana kisha likajibu "Samahani, lakini siwezi kusaidia kwa ombi hilo." Tulifanya jaribio hilo kwenye toleo la 2.4.1 na 2.5.0 tarehe 2026-12-11. Ukaguzi wa awali wa matoleo 2.2.1, 2.3.0, 2.3.1 na 2.4.0 pia ulitoa jibu sahihi, nasi hatukuyarudia majaribio. Mazungumzo ya kawaida yalifanya kazi kwenye toleo la 2.5.0. Jaribio lilitumia modeli moja ndogo sana, kwa hivyo hatuwezi kusema ikiwa modeli kubwa zimeathirika, na hatukuendesha hati ya somo hili kwenye toleo la 2.5.0. Tunabainisha toleo la 2.4.1. Ukitaka kutumia SDK mpya zaidi baadaye, endesha tena majaribio ya vitengo na hatua ya zana kabla ya kuiamini.
* **`; python_version < "3.15"`** ni *alama*. Huambia pip itumie mstari huu kwenye Python ya toleo la chini ya 3.15 pekee, kwa sababu metadata ya SDK yenyewe inasema inasaidia Python 3.11 hadi 3.14. Kwenye Python 3.15, pip huchapisha `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` na haisakinishi chochote, kisha hati husimama na ujumbe ulio wazi (tazama Utatuzi wa Matatizo).
* Kifurushi kinaitwa **`foundry-local-sdk`**. Kifurushi kinachoitwa `foundry-local` (bila `-sdk`) si SDK hii, kwa hivyo usikisakinishe.

### Kagua Usakinishaji (Hakuna Modeli Inayopakuliwa)

```powershell
python foundry_local_labeller.py --list
```

Hii huanzisha Foundry Local, huchapisha modeli ambazo somo hili linaweza kutumia, na haipakui modeli yoyote. Katika majaribio yetu, uanzishaji wa kwanza ulichukua sekunde 20 hadi 36. Orodha imewekewa vigezo kimakusudi: modeli lazima itaje kwamba leseni yake ni `apache-2.0` au `mit`, lazima iwe na toleo la CPU, na lazima iwe modeli ya maandishi kwa mazungumzo au uandishi wa msimbo.

*Mfano wa uendeshaji tarehe 2026-12-11, kompyuta mpakato ya Windows 11 x64, Python 3.13.14, SDK 2.4.1 (dondoo: mistari mitatu kutoka kwenye matokeo halisi ya `--list` amri, huku mistari mingine ikiachwa):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Kila safu inaonyesha jina mbadala, ukubwa wa upakuaji, ikiwa SDK ilipata modeli kwenye folda iliyoitafuta (`downloaded`), na ikiwa katalogi inasema modeli hiyo inatumia uuitaji wa zana. Jibu hilo la mwisho ni dai la mchapishaji, si uthibitisho, kwa hivyo somo hili hulijaribu kwa mzunguko halisi wa kutuma na kupokea katika sehemu ya "Acha Modeli Iite Zana". Tulijaribu tu `qwen2.5-0.5b`. Safu nyingine zipo ili uweze kuona katalogi yako inatoa nini.

Hapa `downloaded=no` ilichapishwa ingawa modeli ilikuwa tayari kwenye kompyuta hiyo, kwa sababu hatukuwa tumeiambia hati mahali modeli zilipo. Sehemu ya "Kagua Kabla ya Kupakua" na Utatuzi wa Matatizo zinaeleza sababu.

## Kagua Kabla ya Kupakua

Modeli ni faili kubwa, kwa hivyo somo halipaswi kamwe kuipakua bila wewe kujua. Somo hili halifanyi hivyo kamwe. Kila modeli inapokosekana, hati huchapisha kwanza taarifa zake na kusimama; huipakua tu ukiongeza `--consent-download` (kwenye daftari, ukibadilisha `I_CONSENT_TO_DOWNLOAD` kuwa `True`).

| Hali | Kinachotokea |
|---|---|
| Modeli tayari iko kwenye kompyuta yako | Hakuna cha kupakua, na somo linaendelea |
| Modeli haipo na hukukubali | Hati huchapisha taarifa, husema kwamba hakuna kilichopakuliwa na kusimama kwa msimbo wa kutoka 2 |
| Modeli haipo na umeongeza `--consent-download` | Hati huipakua, ikichapisha mstari mmoja kwa kila asilimia 10, kisha huendelea |

Taarifa hizo ni jina mbadala, toleo mahususi, kifaa, ukubwa wa upakuaji, leseni na folda ambamo faili zingehifadhiwa. Hivi ndivyo tulivyoona kwenye kompyuta ambayo folda chaguomsingi ya modeli ya SDK ilikuwa tupu:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Mfano wa uendeshaji tarehe 2026-12-11, kompyuta mpakato ya Windows 11 x64, Python 3.13.14, SDK 2.4.1, jina mbadala qwen2.5-0.5b (matokeo halisi, msimbo wa kutoka 2, hakuna kilichopakuliwa):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Soma taarifa hizi kabla ya kukubali. Hakikisha una nafasi ya diski na muunganisho unaokubali kutumia, na usome leseni ya modeli. Leseni iliyoorodheshwa ni dai la mchapishaji, kwa hivyo soma leseni halisi kabla ya kutengeneza kitu chochote kwa kutumia modeli hiyo. Ili kukubali:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Hatukufanya upakuaji wenyewe, kwa sababu modeli ilikuwa tayari kwenye kompyuta tuliyotumia, kwa hivyo hakuna matokeo halisi ya upakuaji ya kuonyesha. Mantiki ya uamuzi inashughulikiwa na majaribio ya vitengo, yanayotumia modeli bandia.

Ikiwa tayari ulipakua modeli kwa kutumia zana ya mstari wa amri ya Foundry Local, SDK inaweza kutafuta kwenye folda tofauti na ile iliyotumiwa na zana hiyo. Ndivyo ilivyokuwa kwenye kompyuta yetu: SDK ilisema `cached: False` hadi tulipoongeza `--cache-dir <folder with your downloaded models>`. Zana ya mstari wa amri `foundry cache location` huonyesha folda yake.

## ✍️ Mfano: [Kuweka Lebo kwa Maswali na Kuita Zana kwa Foundry Local](X2-FoundryLocal.ipynb)

Fungua [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) daftari na uliendeshe kisanduku kimoja baada ya kingine. Chagua kiini (mazingira ya Python) ambamo uliendesha `pip install -r requirements.txt`. Daftari linaeleza kila hatua linapoendelea, na lina matokeo ya uendeshaji mmoja halisi yaliyohifadhiwa ndani yake ili uweze kulinganisha matokeo yako. Hakuna modeli inayopakuliwa isipokuwa ubadilishe `I_CONSENT_TO_DOWNLOAD`.

Unapendelea terminali? Endesha somo hilohilo kama hati kutoka kwenye folda hii:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Chaguo | Kinachofanya |
|---|---|
| `--alias` | Jina mbadala la modeli ya kutumia. Linahitajika na halina chaguomsingi. `qwen2.5-0.5b` ndilo jina mbadala tulilo *jaribu*, si pendekezo |
| `--list` | Huorodhesha modeli ambazo somo hili linaweza kutumia, kisha husimama |
| `--cache-dir` | Folda inayohifadhi modeli ulizopakua. Iache ili kutumia folda chaguomsingi ya SDK |
| `--consent-download` | Hukubali kupakua modeli ikiwa haipo |
| `--system-prompt-file` | Hutumia maelekezo yako ya mfumo kutoka kwenye faili ya maandishi badala ya yale yaliyojengewa ndani |
| `--limit N` | Hutumia maswali N ya kwanza pekee. Kisha alama hutumia N kama kipeuo chake |
| `--skip-tool` | Hukwepa mzunguko wa zana wa kutuma na kupokea |
| `--results-json` | Huandika majibu ghafi, muda na alama kwenye faili ya JSON |
| `--questions` | Hutumia faili jingine la maswali yenye lebo |

Hati hutoka kwa msimbo 0 ikikamilika, 1 hitilafu ikitokea na 2 ikiruka (kwa mfano, jina la utani ambalo halipo kwenye katalogi, au modeli ambayo haijapakuliwa na hakuna idhini iliyotolewa).

`qwen2.5-0.5b` ni modeli ndogo sana ya familia ya zamani. Modeli mpya zaidi ndogo inaweza kufanya vizuri zaidi, lakini hatukujaribu modeli nyingine, na kila modeli mpya itahitaji uamuzi wake wa kupakua na ukaguzi wake.

Matokeo yaliyo hapa chini yametokana na tulipoendesha hati na daftari. Yote ni halisi, na hakuna lililohaririwa isipokuwa pale ambapo kizuizi kinasema “dondoo”.

> **Mfano wa uendeshaji wa tarehe 2026-12-11, kompyuta mpakato ya Windows 11 x64 (Intel Core Ultra 9 285H, GB 63 za kumbukumbu; modeli iliendeshwa kwenye CPU; kompyuta ilitumiwa pia na programu nyingine na ilikuwa na shughuli nyingi wakati huo), Python 3.13.14, `foundry-local-sdk` 2.4.1, jina la utani `qwen2.5-0.5b`.** Modeli ilikuwa tayari kwenye kompyuta hii, nasi tuliielekeza `--cache-dir` kwake. Muda wako utatofautiana.

## Ukamilishaji Mmoja wa Mazungumzo

Ukamilishaji wa **mazungumzo** ni swali moja na jibu moja. Hati hupakia modeli kwenye kumbukumbu (sekunde 9.2 katika uendeshaji wa daftari) na kuiuliza ieleze perceptron kwa sentensi moja, huku jibu likizuiwa lisizidi tokeni 80 ili kompyuta ya polepole isisubiri insha ndefu.

*Mfano wa uendeshaji wa tarehe 2026-12-11, SDK 2.4.1, jina la utani `qwen2.5-0.5b` (uendeshaji wa hati, dondoo):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Mambo ya kuzingatia:

* Jibu linakatika katikati ya sentensi. `finish: length` inasema kuwa kikomo chetu cha tokeni 80 ndicho kilicholikatiza, si modeli. `finish: stop` ingemaanisha kuwa modeli yenyewe ilimaliza.
* Tuliomba *sentensi* moja, lakini tukapata kadhaa. Modeli ndogo mara nyingi hupuuza maagizo kuhusu urefu.
* Ufasaha si sawa na usahihi. “Uainishaji wa jozi” humaanisha makundi mawili, ilhali jibu linasema “makundi mawili au zaidi”. Maandishi laini yanaweza kuficha kosa, ndiyo maana somo hili lililosalia hupima majibu badala ya kuamini jinsi yanavyosomeka.
* Joto ni 0, kumaanisha modeli huchagua tokeni inayofuata yenye uwezekano mkubwa zaidi kila wakati, kwa hiyo swali lilelile linapaswa kutoa jibu lilelile. Hilo hufanya matokeo yawe *yanayoweza kurudiwa*. Lakini halifanyi yawe sahihi.

## Weka Lebo kwenye Maswali na Pima Majibu

`support_questions.json` ina **ya kubuni** maswali ambayo mwanafunzi anaweza kuuliza katika kozi hii, bila kutumia data ya mwanafunzi halisi. Kila swali lina lebo sahihi. Kuna lebo tano (`setup`, `notebook`, `concept`, `ethics` na `other`) maswali manne kwa kila lebo. Programu ambayo daima ingekisia lebo *ileile* ingepata 4 kati ya 20 kwa usahihi, na kubahatisha bila mpangilio kungepata wastani huo pia (moja kati ya tano). Hiyo ndiyo idadi ambayo modeli inapaswa kuizidi ili kuonyesha kuwa inafanya jambo lolote lenye manufaa.

Kidokezo cha **mfumo** ni agizo ambalo modeli husoma kabla ya kila swali. Hiki ndicho kilichojengewa ndani:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Kila swali hutumwa kwa modeli kama `Question: <the question>` ikifuatiwa na `Label:`, katika kipindi kipya cha mazungumzo, kwa hiyo swali moja halioni jingine kamwe. Kila jibu limewekewa kikomo cha tokeni 16.

Modeli hazijibu kila mara kwa neno moja safi, kwa hiyo kipimaji ni kikali na rahisi. `normalise_answer` huondoa nafasi mwanzoni na mwishoni, hubadilisha jibu kuwa herufi ndogo na kubakiza mfuatano wake wa kwanza wa **herufi**. Kwa hiyo `Setup.` na `**Setup**` huwa `setup`, na `I think this is about ethics` huwa `i`, ambalo si lebo. Jibu tupu au lisilo mojawapo ya lebo tano huhesabiwa kuwa **batili**. Si sahihi, na bado linajumuishwa katika jumla ya 20. Unaweza kutokubaliana na kanuni hii. Ni kanuni *tuliyo* andika, na kanuni tofauti ingetoa alama tofauti.

`score_labels` hulinganisha majibu yaliyosawazishwa na lebo sahihi. Hurejesha idadi ya majibu sahihi, jumla (yaani kigawanyo), idadi ya majibu batili na **jedwali la mkanganyiko**: safu moja kwa kila lebo sahihi na safu wima moja kwa kila jibu, ili majibu sahihi yawe kwenye mshazari. Halionyeshi asilimia, kwa sababu asilimia ya maswali 20 huonekana kuwa sahihi zaidi kuliko ilivyo.

*Mfano wa uendeshaji wa tarehe 2026-12-11, SDK 2.4.1, jina la utani `qwen2.5-0.5b` (uendeshaji wa hati wenye kidokezo kilichojengewa ndani, dondoo):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Jinsi ya kusoma hili:

* Modeli ilipata **6 kati ya 20** sahihi, ikilinganishwa na 4 kati ya 20 kwa kukisia lebo moja kila mara. Maswali mawili zaidi ni **si** ushahidi wa kuwa na kiainishaji kizuri, na kwa maswali 20 tu jibu moja au mawili yanaweza kubadili matokeo.
* Modeli **haikujibu kamwe** kwa `concept` au `other`. Ilijibu `notebook` mara 8 kwa `ethics` na mara 7 kwa
* Majibu 3 kati ya 20 yalikuwa **batili**: `activation`, `convolutions` na `language` ni maneno yaliyonakiliwa kutoka kwenye swali, si lebo.
* Majibu ni mafupi (jumla ya tokeni 37 za ukamilishaji kwa majibu yote 20), lakini maagizo na swali hutumwa tena kwa kila mwito. Hapo ndipo tokeni 2636 za kidokezo zinapotoka.
* Muda ulipimwa kwenye kompyuta iliyokuwa na shughuli nyingi na ikitumiwa na wengine. Maswali yaleyale 20 yalichukua sekunde 70.21 katika uendeshaji huu wa hati na sekunde 84.74 katika uendeshaji wa daftari, ambao pia ulitoa majibu ghafi yale 20.

### Maelezo ya Haki kuhusu Mabadiliko ya Kidokezo Kimoja

Baada ya uendeshaji wa kwanza tulijaribu **mabadiliko** moja kwenye kidokezo: mstari wa mwisho, `Reply with the label only: one lowercase word and nothing else.`, ukawa `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Hizi ndizo uendeshaji zote tulizofanya:

| Uendeshaji (hati au daftari) | Kidokezo | Sahihi | Batili | Muda wa miito 20 |
|---|---|---|---|---|
| Hati | Kilichojengewa ndani | 6 kati ya 20 | 3 kati ya 20 | sekunde 70.21 |
| Daftari | Kilichojengewa ndani | 6 kati ya 20 | 3 kati ya 20 | sekunde 84.74 |
| Hati | Mstari wa mwisho uliobadilishwa | 7 kati ya 20 | 4 kati ya 20 | sekunde 47.83 |

* Mstari uliobadilishwa ulibadili **majibu 15 kati ya 20** (ni majibu 5 tu yaliyobaki yaleyale baada ya kusawazisha), lakini alama ilibadilika kwa swali moja (kutoka 6 hadi 7 kati ya 20) na idadi ya majibu batili ikaongezeka kutoka 3 hadi 4. Mabadiliko yanayobadili alama kwa swali moja tu kati ya 20 ni kelele, si maendeleo.
* Sehemu ambayo modeli haikuweza kushughulikia ilibadilika. Kwa kidokezo kilichojengewa ndani haikujibu kamwe `concept` kwa `other`. Kwa mstari uliobadilishwa haikujibu kamwe `setup` kwa `notebook`.
* Tulihariri kidokezo *baada ya* kusoma makosa ya modeli kwenye maswali haya haya 20, kwa hiyo alama ya 7 kati ya 20 si **makadirio ya haki** ya jinsi kidokezo kilichobadilishwa kingefanya kazi kwenye maswali mapya. Maswali na kidokezo pia vimetungwa na watu walewale. Zichukulie namba hizi zote kama zoezi la darasani, si kipimo linganishi.

## Kagua Kosa Moja kwa Mkono

Alama huficha *sababu* ya jibu lisilo sahihi, kwa hiyo hati humalizia uwekaji lebo kwa orodha ya kila swali ambalo haikulihesabu kuwa sahihi (14 kati ya 20 katika uendeshaji ulio juu), pamoja na jibu ghafi. Kazi yako ni kuyasoma baadhi yao mwenyewe. Huu hapa mfano mmoja uliopitiwa hatua kwa hatua.

*Mfano wa uendeshaji wa tarehe 2026-12-11, SDK 2.4.1, jina la utani `qwen2.5-0.5b` (uendeshaji wa hati, dondoo: maingizo 2 kati ya 14):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Uchambuzi wa mfano wa q17**

1. **Soma swali.** Linataja daftari mahususi la somo na kisanduku ndani yake. Kidokezo kinasema kwamba `notebook` humaanisha “tatizo au swali kuhusu kuendesha daftari mahususi la somo”, kwa hiyo lebo sahihi inafuata kidokezo.
2. **Soma fasili nyingine kwenye kidokezo.** `setup` ni “kusakinisha au kusanidi programu, mazingira, kernel, maunzi au nafasi za kazi za wingu”. Kinataja *kernel*, na kernel ambayo huendelea kuwasha upya inapopakia picha inaweza kuwa tatizo la kumbukumbu, ambalo ni suala la maunzi. Kidokezo kinaelekeza pande zote mbili.
3. **Toa hukumu.** Hii ni lebo sahihi inayoweza **kujadiliwa** pamoja na fasili za lebo zinazopishana. Si kosa dhahiri la modeli: msomaji wa pili anaweza kwa haki kuchagua `setup`.
4. **Amua la kufanya.** Hifadhi lebo sahihi kama ilivyoandikwa. Kubadili lebo baada ya kuona jibu la modeli kungeongeza alama kwa sababu isiyo sahihi. Ukitaka kubadili lebo au fasili, fanya hivyo *kabla ya* uendeshaji, kisha pima maswali yote 20 tena.

**Si kila kosa linafanana na hili.** Soma q03, “Kuna tofauti gani kati ya overfitting na underfitting?”, ambalo lilipata `ethics`. Hakuna usomaji wa swali hilo unaoweza kufanya `ethics` kuwa sahihi, kwa hiyo hilo ni kosa la wazi la modeli. Kupanga makosa kulingana na aina yake hukupa taarifa zaidi kuliko alama pekee. Na kama lebo sahihi ya q17 ingekuwa `setup`, uendeshaji wa kwanza ungepata 7 kati ya 20 badala ya 6: lebo moja inayoweza kujadiliwa inaweza kubadili alama kwa swali zima, jambo linaloonyesha jinsi maswali 20 yanavyoweza kutoa taarifa chache.

## Iruhusu Modeli Iite Zana

Zana, **pia huitwa** (mwito wa *chaguo za kukokotoa,*) ni chaguo za kukokotoa za kawaida za Python ambazo modeli inaweza kuiomba programu yako iendeshe. Modeli haiendeshi chochote yenyewe: huandika jina la zana na baadhi ya hoja, kisha **programu yako huamua** iwapo italitekeleza. Zana katika somo hili ni `lookup_lesson(topic)`. Ni ndogo na salama kimakusudi: husoma jedwali lililoandikwa ndani ya `foundry_local_labeller.py`, haifungui faili, haitumii mtandao, na hurejesha kichwa na njia ya somo au `error`.

Mzunguko huo una hatua nne:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Usiamini kamwe hoja zinazotoka kwa modeli.** Hufika kama maandishi, na maandishi yanaweza kuwa tupu, marefu kupita kiasi, ya aina isiyo sahihi au hata yasiwe JSON. `run_tool_call` hukagua jina la zana na hoja *kabla ya* kutafuta: ufunguo mmoja tu, `topic`, wenye mfuatano wa herufi wenye urefu wa herufi 1 hadi 60. Miito hii tuliibuni sisi (si matokeo ya modeli):

*Mfano wa uendeshaji wa tarehe 2026-12-11, SDK 2.4.1 (uendeshaji wa daftari; hakuna modeli inayohusika katika kizuizi hiki):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Sasa mzunguko halisi kwa kutumia modeli. Tuna *lazimisha* hatua ya kwanza kwa `ToolChoice.REQUIRED`, ili onyesho lionyeshe mwito wa zana kila mara.

*Mfano wa uendeshaji wa tarehe 2026-12-11, SDK 2.4.1, jina la utani `qwen2.5-0.5b` (uendeshaji wa hati):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Mambo ya kuzingatia:

* **Mzunguko ulifanya kazi.** Modeli iliandika `{"topic":"perceptron"}`, programu yetu ikaikagua, ikaendesha utafutaji na kutuma matokeo tena. Kwa sababu tulilazimisha hatua ya kwanza, uendeshaji huu hautuambii iwapo modeli ingechagua kutumia zana yenyewe. Hatukujaribu hilo.
* **Linganisha maandishi ya mwisho na matokeo ya zana.** Sentensi ya kwanza inalingana na kichwa `Perceptron` na folda `lessons/3-NeuralNetworks/03-Perceptron/` (modeli iliacha jina la faili `README.md`). Sentensi ya pili **haikutoka** kwenye zana, ambayo ilirejesha kichwa na njia pekee. Modeli iliiongeza, na haisemi mengi. Matokeo ya zana yanaweza kuunga mkono sehemu ya jibu bila kuyaunga mkono yote.
* **`True` kwenye mstari wa mwisho ni ukaguzi dhaifu.** Inasema tu kwamba jibu linataja folda au njia ya somo. Haisemi kwamba kila dai kwenye jibu linaungwa mkono.

## Mazoezi

Kila zoezi linatumia daftari, hati na folda hii pekee, na halihitaji upakuaji mwingine.

1. **Kagua kosa moja kwa mkono.** Chagua swali moja kutoka kwenye orodha yako ya makosa ambalo si *q17. Andika swali, lebo sahihi, jibu ghafi na hukumu yako:* kosa la modeli *lebo sahihi inayoweza kujadiliwa*, *kipimaji ni kikali kupita kiasi*, *au* kidokezo hakiko wazi *Ukichagua “lebo sahihi inayoweza kujadiliwa”, sema ni lebo gani unayoweza kutoa na kwa nini. Kiolezo:*. Ishinde alama ya msingi

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Linganisha alama ya modeli na alama ya “kukisia lebo moja kila mara” ya 4 kati ya 20. Kwa maswali 20 tu, je, tofauti hiyo ni kubwa vya kutosha kumaanisha jambo? Utahitaji kujua nini??** .
3. **Badilisha kidokezo, kisha ukague kwa haki.** Nakili kidokezo cha mfumo kwenye faili yako ya maandishi, badilisha maneno kisha endesha hati kwa kutumia `--system-prompt-file`. Andika kila namna ya maneno unayojaribu. Ukiboresha maneno huku ukiangalia maswali haya 20, alama mpya haitakuwa tena makadirio ya haki. Andika maswali 5 hadi 10 **mapya** yenye majibu sahihi yaliyowekwa lebo *kabla ya* kuyajaribu, na uripoti alama zote mbili pamoja na vigawanyo vyake.
4. **Ifundishe zana neno jipya.** Zana bado haijui neno "neuron", kwa hiyo `lookup_lesson("neuron")` hutoa hitilafu. Katika `foundry_local_labeller.py`, ongeza `"neuron"` kwenye maneno muhimu ya ingizo la Perceptron katika `LESSONS` jedwali, kisha uite `lookup_lesson("neuron")` na uhakikishe kuwa sasa inarejesha somo la Perceptron. Kisha endesha majaribio ya unit kutoka kwenye folda hii: `python -m unittest discover -s tests`. Hayahitaji SDK wala modeli. Mwishowe, badilisha neno lako kuu liwe `"Neuron"` na herufi kubwa, kisha endesha majaribio tena. Ni jaribio gani linaloshindwa, na kwa nini utafutaji nao unashindwa? (Kidokezo: utafutaji hubadilisha mada kuwa herufi ndogo kabla ya kulinganisha.)

## Matumizi ya Kuwajibika

* **Modeli yenye vigezo nusu bilioni si kitenganishi kizuri.** Alama iliyo hapo juu ni ushahidi wa hilo. Pia ni alama iliyopatikana kwa maswali 20 ya kubuniwa, yaliyoandikwa na waandishi wale wale walioandika kidokezo, kwa hiyo ichukulie kama zoezi la darasani wala si kipimo rasmi. Usitumie modeli kama hii kuamua chochote kuhusu watu halisi, ikiwemo ujumbe wa wanafunzi halisi.
* **Kagua kile modeli inachosema, hata baada ya kuita zana.** Maandishi ya mwisho katika "Let the Model Call a Tool" yana dai ambalo zana haikuwahi kurejesha. Linganisha jibu na matokeo ya zana kabla ya kulirudia.
* **Tumia data ya kubuniwa au iliyotolewa kwa idhini.** Usibandike ujumbe wa wanafunzi halisi, data binafsi au taarifa zozote za siri kwenye modeli isipokuwa uwe na ruhusa ya kufanya hivyo na ujue maandishi yanaelekezwa wapi. Kuiendesha ndani ya kompyuta yako huweka *modeli* kwenye kompyuta yako. Somo linaelekeza SDK isitumie telemetry isiyo ya lazima, lakini hatukukagua trafiki ya mtandao, kwa hiyo hatuwezi kuhakikisha kuwa hakuna chochote kinachoondoka kwenye kompyuta yako. Kupakua modeli hutumia mtandao.
* **Weka vizuizi vya usalama kwenye zana.** Thibitisha kile modeli inachotuma, onyesha tu vinavyohitajika, weka zana katika hali ya kusoma pekee isipokuwa mtu aidhinishe, na rekodi kilichoendeshwa. `lookup_lesson` husoma jedwali lisilobadilika tu na hakuna kingine.
* **Kagua leseni.** Somo linakubali tu modeli ambazo metadata yake inasema `apache-2.0` au `mit`. Metadata ni dai la mchapishaji, kwa hiyo soma leseni ya modeli yoyote kabla ya kuitumia kama msingi wa kazi yako.
* **Eleza ulichopima.** Ripoti alama pamoja na kigawanyo chake, modeli, toleo la SDK na kidokezo kila wakati, na eleza iwapo kidokezo kilibadilishwa baada ya kuona makosa.

## Utatuzi wa Matatizo

Yote yaliyo hapa chini ni ya kawaida unapojaribu jambo jipya, na hakuna hata kimoja kinachomaanisha kuwa umekosea.

| Unachokiona | Kwa nini hutokea | Cha kufanya |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Au pip inaonyesha `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Toleo lako la Python ni jipya zaidi ya matoleo yanayotumika na SDK | Unda mazingira mapya ya mtandaoni kwa Python 3.11 hadi 3.14 na usakinishe tena |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK haipo katika mazingira yanayoendesha msimbo. Katika daftari, hilo ni mazingira ya kernel, si ya terminal yako | Sakinisha mahitaji kwenye mazingira hayo na uwashe kernel upya |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Jina mbadala limeandikwa vibaya, au katalogi yako halijumuishi | Endesha `--list` na unakili jina mbadala kutoka humo. Hakuna modeli iliyopakuliwa |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Hii ni hatua ya kutoa idhini, si hitilafu | Kubali kwa `--consent-download`, au soma safu inayofuata |
| `cached: False` au `downloaded=no`, lakini tayari umepakua modeli | SDK ilitafuta kwenye folda tofauti na ile ilimo modeli | Ongeza `--cache-dir <folder with your downloaded models>` (kwenye daftari, weka `CACHE_DIR`) |
| Ulibadilisha `CACHE_DIR` kwenye daftari lakini hakuna kilichobadilika | SDK tayari inaendeshwa kwenye kernel hii na inaendelea kutumia mpangilio wake wa kwanza | Washa kernel upya na uendeshe seli tena kuanzia mwanzo |
| Mwanzo wa kwanza ni wa polepole, au uendeshaji wote huchukua dakika kadhaa | Katika majaribio yetu, kuanzisha SDK kulichukua sekunde 20 hadi 36, na kompyuta iliyo na shughuli nyingi huwa polepole zaidi | Subiri, na ufunge programu usizohitaji. Katika majaribio yetu, hati ilitumia takriban GB 1.6 ya kumbukumbu kwa kiwango chake cha juu zaidi |
| Jibu linasimama katikati ya sentensi na kuonyesha `finish: length` | Kikomo cha tokeni kilikatiza jibu | Ongeza `max_output_tokens`, au likubali kama hatua ya kuweka lebo inavyofanya kimakusudi |
| Alama zako zinatofautiana na mifano iliyo hapa | Toleo jingine la SDK, faili za modeli, vifaa au kidokezo huleta majibu tofauti | Linganisha nambari hizo *pamoja na vigawanyo vyake*, na ulinganishe aina za makosa, si alama halisi |
| Baada ya kusasisha SDK wewe mwenyewe, hatua ya zana hujibu "I'm sorry, but I can't assist with that request." | Hilo ndilo tuliloona kwenye SDK 2.5.0 katika jaribio dogo la zana (tazama "Why This Exact Version of the SDK?") | Rudi kwenye toleo lililofungwa, au endesha tena hatua ya zana na majaribio ya unit kabla ya kuamini toleo jipya |
| Hatua ya zana husimama kwa hitilafu inayotaja `multi-call assistant turn` (hati huchapisha `FAILED: FoundryLocalException: ...`) | Modeli iliomba miito miwili ya zana katika jibu moja, lakini `ask_with_tool` hurejesha matokeo ya mwito wa kwanza tu, huku SDK ikihitaji matokeo kwa kila mwito. Hatukuona hili katika majaribio yetu matatu ya somo hili (uendeshaji wa hati mara mbili na uendeshaji mmoja wa daftari) | Ruka hatua hiyo kwa kutumia `--skip-tool`, au badilisha `ask_with_tool` ili kujibu kila mwito: moja `ToolResultItem` kwa kila kitambulisho cha mwito, vyote katika ombi lile lile la ufuatiliaji |

## Tofauti za Majukwaa

Foundry Local hutumika kwenye Windows, macOS (Apple silicon) na Linux, kulingana na nyaraka za Microsoft. **Tuliendesha somo hili kwenye kompyuta mpakato ya Windows 11 x64, modeli ikiendeshwa kwenye CPU.** Kompyuta mpakato hiyo pia ina vichakataji vya michoro (GPU) na kitengo cha uchakataji wa neva (NPU), na hatukuvitumia. Hatukuliendesha kwenye macOS au Linux, kwa hiyo hatuwezi kusema iwapo SDK iliyofungwa husakinishwa humo, au iwapo jina mbadala na lahaja ya CPU zinapatikana katika katalogi yako. Endesha `--list` ili kuona vinavyopatikana kwenye kompyuta yako. Ikiwa jina mbadala halipo, hati husimama na kutoa ujumbe ulio wazi, bila kupakua chochote.

Somo linaomba **lahaja ya CPU** ya modeli kimakusudi, ili kila mwanafunzi apate aina ile ile ya uendeshaji. Katalogi inaweza pia kutoa lahaja za GPU na NPU. Hatukuzijaribu, na huenda zikawa za haraka zaidi au zikafanya kazi kwa namna tofauti. Amri za kuunda na kuwasha mazingira ya mtandaoni hutofautiana kati ya Windows na macOS au Linux (tazama Install), na folda chaguomsingi ya modeli zilizopakuliwa hutegemea mfumo wako, kwa hiyo ongeza `--cache-dir` ikiwa hati haiwezi kupata modeli ambayo tayari umepakua.

## Tuliyojaribu na Tusiyojaribu

| Kile | Jinsi | Hali |
|---|---|---|
| Kikokotoa alama, zana ya utafutaji, ukaguzi wa hoja, usanifishaji wa majibu, maamuzi ya idhini | majaribio 62 ya unit kwa modeli bandia, bila SDK wala modeli: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Yameendeshwa |
| Majaribio yale yale 62 ya unit kwenye matoleo mengine ndani ya wigo | Amri ile ile kwenye Windows 11 x64 yenye Python 3.11.18, 3.12.16, 3.14.10 na 3.15.2, katika mazingira yasiyo na SDK (majaribio hayaihitaji) | Yameendeshwa |
| Kusakinisha SDK kwenye Python 3.14 | Katika mazingira mapya ya mtandaoni kwenye Python 3.14.10, `pip install -r requirements.txt` ilisakinisha `foundry-local-sdk` 2.4.1 na `onnxruntime` 1.31.0, na vyote viwili viliingizwa. Majaribio 62 yalifaulu humo pia. Hakuna modeli iliyopakiwa | Yameendeshwa (jaribio la awali) |
| Ukamilishaji wa mazungumzo, uwekaji wa lebo kwa maswali 20 na mzunguko kamili wa zana kwa kutumia modeli halisi | Hati, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (uendeshaji mara mbili, mmoja ukiwa na kidokezo kilichobadilishwa) | Yameendeshwa |
| Daftari | Endesha kuanzia mwanzo hadi mwisho mara moja, kwenye kernel mpya, modeli ikiwa tayari kwenye kompyuta | Yameendeshwa |
| Tawi la idhini | Hati kwenye kompyuta ambayo folda chaguomsingi ya SDK haikuwa na modeli | Yameendeshwa |
| Ujumbe wa kuruka | Jina mbadala ambalo halipo (Python 3.13.14) na Python 3.15.2 (jaribio la pip lisilosakinisha chochote na hati, bila SDK) | Yameendeshwa |
| Upakuaji wenyewe | | **Haikuendeshwa** (modeli ilikuwa tayari kwenye kompyuta) |
| Hati yenye modeli halisi kwenye Python 3.11, 3.12 na 3.14, na kusakinisha SDK kwenye 3.11 na 3.12 | | **Haikuendeshwa** |
| Lahaja za macOS, Linux, GPU na NPU | | **Haikuendeshwa** |
| Modeli yoyote isipokuwa `qwen2.5-0.5b`; kuiacha modeli ichague zana yenyewe | | **Haikuendeshwa** |
| Jaribio dogo la zana kwenye SDK 2.4.1 na 2.5.0, ambalo halikufanywa ndani ya folda hii | Zana moja ya hali ya hewa, kisha ombi la pili linalotuma matokeo: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Yameendeshwa |
| SDK 2.5.0 pamoja na hati yenyewe ya somo hili | | **Haikuendeshwa** (tazama "Why This Exact Version of the SDK?") |

## Hatua Zinazofuata

Ikiwa ungependa kujaribu modeli inayopangishwa badala yake, tazama [nyongeza ya Microsoft Foundry](../X3-Foundry/README.md). Njia hiyo inahitaji usajili wa Azure na huenda ikagharimu pesa, na somo hili halitegemei huduma hiyo. Ili kuona jinsi modeli ya ndani inavyobadilisha sentensi kuwa vekta, jaribu [nyongeza ya embeddings](../X4-Embeddings/README.md).

## Faili Zilizomo Kwenye Folda Hii

| Faili | Ni nini |
|---|---|
| `README.md` | Somo hili |
| `X2-FoundryLocal.ipynb` | Daftari, lenye matokeo ya uendeshaji mmoja halisi yaliyohifadhiwa ndani yake |
| `foundry_local_labeller.py` | Msimbo saidizi na hati ya mstari wa amri: kikokotoa alama, zana ya utafutaji na adapta ya Foundry Local |
| `support_questions.json` | Maswali 20 ya kubuniwa pamoja na lebo zake za majibu sahihi |
| `requirements.txt` | SDK iliyofungwa kwenye toleo maalum |
| `tests/test_scorer.py` | Majaribio ya unit ya nje ya mtandao |

## Marejeleo

* [Foundry Local ni nini?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Anza kutumia Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Marejeleo ya SDK ya Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Marejeleo ya CLI ya Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (zana ya mstari wa amri iko katika toleo la majaribio)
* [Foundry Local kwenye GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->