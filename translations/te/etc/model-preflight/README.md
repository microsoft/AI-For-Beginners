# మోడల్ ముందస్తు తనిఖీలు

తేదీతో కూడిన ఆధారంతో, ఒక
మోడల్‌ను పాఠంలో ఉపయోగించవచ్చని సహకారికి చూపడంలో సహాయపడే రెండు చిన్న తనిఖీలు. మోడల్‌పై ఆధారపడే నమూనా
విలీనం చేయడానికి లేదా ప్రచురించడానికి ముందు ఒక తనిఖీని అమలు చేసి, దాని ఫలితాన్ని పుల్ రిక్వెస్ట్‌తో పాటు ఉంచండి.

| సాధనం | ఇది ఏ ప్రశ్నకు సమాధానం ఇస్తుంది | ఫైల్ |
|---|---|---|
| లైఫ్‌సైకిల్ ముందస్తు తనిఖీ | ఈ క్లౌడ్ మోడల్, ఖచ్చితమైన ఈ వెర్షన్, ప్రాంతం, డిప్లాయ్‌మెంట్ రకంలో సమీక్ష తేదీ తర్వాత ఆరు క్యాలెండర్ నెలల పాటు అందుబాటులో ఉంటుందా? | `lifecycle_preflight.py` |
| Foundry Local ముందస్తు తనిఖీ | పిన్ చేసిన SDK ఉన్న మెషీన్‌లోని పాఠంలో ఈ Foundry Local అలియాస్‌ను ఉపయోగించవచ్చా? | `foundry_local_preflight.py` |

రెండు సాధనాలూ Python ప్రామాణిక లైబ్రరీని మాత్రమే ఉపయోగిస్తాయి. ఒక్కొక్కటి సాధారణ
ఫంక్షన్ల సమాహారం; ఇవి సూచన తేదీ, డేటాను తీసుకుని కారణాలతో కూడిన నిర్ణయాన్ని
తిరిగి ఇస్తాయి, దానికి తోడు సన్నని కమాండ్-లైన్ ఇంటర్‌ఫేస్ ఉంటుంది. లైఫ్‌సైకిల్ ముందస్తు తనిఖీ మీరు ఇచ్చిన రెండు JSON ఫైళ్లను చదువుతుంది
మరియు నెట్‌వర్క్ కాల్ చేయదు. Foundry Local ముందస్తు తనిఖీ
సేవ్ చేసిన కేటలాగ్ ఫైళ్లను చదువుతుంది; ఐచ్ఛిక `--live` ప్రోబ్ మాత్రమే ఇన్‌స్టాల్ చేసిన SDKని ఉపయోగిస్తుంది.
ఏ సాధనమూ మోడల్‌ను డౌన్‌లోడ్ చేయదు లేదా Foundry Local సేవను ప్రారంభించదు.

| ఎగ్జిట్ కోడ్ | నిర్ణయం | అర్థం |
|---|---|---|
| 0 | ACCEPTED | ప్రతి అంశం ప్రతి నియమంలో ఉత్తీర్ణమైంది. |
| 1 | REJECTED | కనీసం ఒక నియమం ఒక అంశాన్ని తిరస్కరించింది. |
| 2 | NOT EXECUTED | ఏదీ నిరూపించబడలేదు: డేటా లేదు, సాధనం లేదు లేదా సైన్-ఇన్ కాలేదు. ఇది వైఫల్యమూ కాదు, ఆమోదమూ కాదు. పార్స్ చేయలేని కమాండ్ లైన్ కూడా 2తో ముగుస్తుంది. |

ప్రతి సాధనం తన JSON ఫలితాన్ని stdoutలో, సంక్షిప్త సారాంశాన్ని stderrలో ముద్రిస్తుంది.
PowerShellలో ఎగ్జిట్ కోడ్‌ను `$LASTEXITCODE`. `--output PATH` అలాగే
JSONను UTF-8 ఫైల్‌లో రాస్తుంది.

ఆమోదించబడిన ఫలితం తేదీతో కూడిన రికార్డు మాత్రమే; హామీ కాదు. ప్రొవైడర్లు
అత్యవసరంగా రిటైర్ చేయడంతో సహా, షెడ్యూల్‌ను మార్చవచ్చు. ముందస్తు తనిఖీని మళ్లీ అమలు చేయండి
విలీనానికి ముందు, ప్రచురణకు ముందు, ఆ తర్వాత ప్రతి నెలా, అలాగే లైఫ్‌సైకిల్ నోటీసు వచ్చిన వెంటనే.
ఉద్దేశపూర్వకంగానే “సురక్షితమైన” మోడళ్ల జాబితా లేదు:
ఆధారమే నిర్ణయం. ముందస్తు తనిఖీలు క్లౌడ్ డిప్లాయ్‌మెంట్ అనుమతులు, కోటా,
కనెక్షన్లు లేదా సాధన మద్దతును తనిఖీ చేయవు.

## పరీక్షలను అమలు చేయండి

రిపాజిటరీ రూట్ నుంచి:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

పరీక్షలకు నెట్‌వర్క్, Azure సబ్‌స్క్రిప్షన్ లేదా Foundry Local అవసరం లేదు. అవి
లోని ఫైళ్లను `fixtures/` మరియు పరీక్షా ప్రత్యామ్నాయాలను ఉపయోగిస్తాయి; ముందస్తు తనిఖీ
నెట్‌వర్క్ కనెక్షన్‌ను తెరిస్తే విఫలమవుతాయి. Python 3.10, 3.11, 3.12, 3.13, 3.14, 3.15.2లలో ఇవి ఉత్తీర్ణమవుతాయి
(2026-12-12న Windowsలో మాత్రమే అమలయ్యాయి). కొన్ని పరీక్షలు పరీక్షా ఫైళ్ల పక్కన తాత్కాలిక `scratch-*`
ఫోల్డర్లను రాసి, వాటిని తొలగిస్తాయి; మధ్యలో ఆగిపోయిన అమలు తర్వాత ఏవైనా మిగిలితే
వాటిని తొలగించండి.

## లైఫ్‌సైకిల్ ముందస్తు తనిఖీ

### ఇది ఏ నిర్ణయం తీసుకుంటుంది

రవాణా చేసిన ప్రతి నమూనా కోసం, ముందస్తు తనిఖీ మోడల్, ఖచ్చితమైన వెర్షన్,
స్థానం, డిప్లాయ్‌మెంట్ రకం, అప్‌గ్రేడ్ విధానం అనే సమ్మేళనాన్ని తీసుకుని, దాన్ని లైఫ్‌సైకిల్
రికార్డుతో పోలుస్తుంది. దాచిన డిపెండెన్సీలకు (గ్రేడర్, టూల్ మోడల్, ఏజెంట్ నిర్వచనం లేదా
రూటర్) అదే నియమాలు వర్తిస్తాయి; విఫలమయ్యే డిపెండెన్సీ నమూనాను తిరస్కరిస్తుంది. ఒక
డిప్లాయ్‌మెంట్ పేరు లేదా ఎన్విరాన్‌మెంట్ వేరియబుల్ మోడల్ గుర్తింపు కాదు: అది దేనికి పరిష్కారమవుతుందో
రాసి ఉంచండి.

కట్‌ఆఫ్ అనేది సూచన తేదీకి ఆరు క్యాలెండర్ నెలలు కలిపి, నెల చివరి రోజుకు పరిమితం చేసిన తేదీ:
2026-12-11 నుంచి 2027-06-11 వస్తుంది; 2026-08-31 నుంచి 2027-02-28 వస్తుంది. ఒక
నమూనా ఆమోదం పొందాలంటే, డిప్రికేషన్, రిటైర్మెంట్ రెండూ కట్‌ఆఫ్ కంటే
తప్పనిసరిగా తర్వాత ఉండాలి. కట్‌ఆఫ్ రోజునే ఉండే మైలురాయి తిరస్కరించబడుతుంది. రిటైర్మెంట్ తర్వాత, మోడల్‌కు చేసే అభ్యర్థనలు
తిరిగి ఇస్తాయి `410 Gone`.

ఈ సాధనం సురక్షిత వైఫల్య విధానాన్ని అనుసరిస్తుంది. తిరస్కరణకు రెండు రకాల్లో ఒకటి ఉంటుంది:

| రకం | ఎప్పుడు | సహకారి ఏమి చేయవచ్చు |
|---|---|---|
| మినహాయించబడింది | ఆధారం ప్రకారం మోడల్ సరిపోదు: ప్రివ్యూ, లెగసీ, డిప్రికేటింగ్, డిప్రికేటెడ్ లేదా రిటైర్డ్ దశ; గడువులోకి వచ్చే మైలురాయి; లేదా వేరే వెర్షన్‌కు మారగల అప్‌గ్రేడ్ విధానం లేదా డిప్లాయ్‌మెంట్. | మరో మోడల్‌ను ఎంచుకోండి. |
| ధృవీకరించబడలేదు | ఆధారం లేదు, పాతది, పరస్పర విరుద్ధమైనది లేదా వేరే ప్రాంతం, డిప్లాయ్‌మెంట్ రకం లేదా వెర్షన్‌కు సంబంధించినది; లేదా తేదీ కట్‌ఆఫ్ కంటే తర్వాత లేని కనిష్ఠ పరిమితి మాత్రమే. | ఆధారాన్ని సరిచేయండి లేదా స్థానిక అభ్యాసాన్ని మాత్రమే అందించండి. |

### కనిష్ఠ పరిమితులు, దశలు

ఒక రికార్డు తేదీని కనిష్ఠ పరిమితిగా గుర్తించవచ్చు; దాని అర్థం “దీనికంటే ముందుగా కాదు”.
కట్‌ఆఫ్ తర్వాత ఉన్న కనిష్ఠ పరిమితి ఉత్తీర్ణమవుతుంది; దానికి సమానమైనది లేదా దాని ముందు ఉన్నది ధృవీకరించబడనిదిగా ఉంటుంది, ఎందుకంటే
నిజమైన తేదీ దాని తర్వాత ఉందో లేదో తెలియదు. కనిష్ఠ పరిమితులను అనుమతించేది రికార్డులో
అని పేర్కొంటేనే `cloud` అయితే `public` మరియు `fine_tuned` అయితే `false`మాత్రమే. అసాధారణమైన లైఫ్‌సైకిల్‌ను
ప్రచురణకర్త అనుసరిస్తాడో లేదో నిర్ణయించేది సమీక్షకుడే;
సాధనం కాదు.

విధానంలోని లెక్కల ఆధారంగా మాత్రమే కనిష్ఠ పరిమితిని నిర్ణయించవద్దు. ప్రచురితమైన
రిటైర్మెంట్ తేదీ `gpt-5.2` వెర్షన్ `2025-12-11` 2027-06-08; ఇది
వెర్షన్ తేదీకి 18 నెలలు కలిపిన తేదీ కంటే మూడు రోజుల ముందు (2027-06-11)ఉంది. అందువల్ల విధానం ఆధారంగా లెక్కించిన తేదీ నిజమైన తేదీ కంటే
తర్వాత ఉండవచ్చు. ఒక పత్రం హామీ ఇచ్చినప్పుడే కనిష్ఠ పరిమితిని నమోదు చేసి,
ఆధారంలో ఆ పత్రం పేరును పేర్కొనండి.

ఇవి మాత్రమే `GenerallyAvailable` (లేదా `GA`) ఉత్తీర్ణమవుతుంది. Models API కూడా
`Stable`అని నివేదించవచ్చు; ముందస్తు తనిఖీ దీన్ని ధృవీకరించబడనిదిగా పరిగణిస్తుంది:
రిటైర్మెంట్ షెడ్యూల్‌లో దశను నిర్ధారించి, `GenerallyAvailable` దాన్ని ఆధారంతో నమోదు చేయండి.

### ఇన్‌పుట్‌లు

రెండు JSON ఫైళ్లు. లోని నమూనా ఫైళ్లు `fixtures/lifecycle/` ప్రతి ఫీల్డ్‌ను చూపిస్తాయి.

ఇన్వెంటరీ అనేది ఒక `samples` జాబితా కలిగిన ఆబ్జెక్ట్ (సాదా జాబితా కూడా పనిచేస్తుంది); అందులో ప్రతి షిప్ చేసిన నమూనాకు ఒక
ఎంట్రీ ఉంటుంది:

| ఫీల్డ్ | అర్థం |
|---|---|
| `sample_path` | మోడల్‌ను ఉపయోగించే నోట్‌బుక్, స్క్రిప్ట్ లేదా పాఠం ఫైల్. |
| `publisher` | ఐచ్ఛికం. మోడల్ ప్రచురణకర్త. |
| `model` | ప్రొవైడర్ ప్రచురించిన మోడల్ పేరు. |
| `version` | సమీక్షించిన ఖచ్చితమైన వెర్షన్. `latest`, `default`, `auto` మరియు ఖాళీ విలువ తిరస్కరించబడతాయి. |
| `location` | డిప్లాయ్‌మెంట్ ఉన్న Azure ప్రాంతం. |
| `deployment_type` | డిప్లాయ్‌మెంట్ SKU, ఉదాహరణకు `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` కూడా ఆమోదించబడుతుంది). డిప్లాయ్‌మెంట్‌ను మరో వెర్షన్‌కు మార్చగల విధానం తిరస్కరించబడుతుంది. |
| `resolved_version` | ఐచ్ఛికం. ప్రస్తుతం డిప్లాయ్‌మెంట్ అందిస్తున్న వెర్షన్. దీని విలువ `version` నుంచి భిన్నంగా ఉంటే, అలియాస్ మారినట్లు పరిగణించి తిరస్కరిస్తారు. |
| `dependencies` | ఐచ్ఛికం. దాచిన డిపెండెన్సీలు; ఒక్కొక్కటి `role` మరియు అదే సమ్మేళన ఫీల్డ్‌లను కలిగి ఉంటాయి; ఉదాహరణకు గ్రేడర్ మోడల్. |

లైఫ్‌సైకిల్ డేటా అనేది ఒక `records` జాబితా కలిగిన ఆబ్జెక్ట్ (సాదా జాబితా కూడా పనిచేస్తుంది)
మరియు `authenticated`:

| ఫీల్డ్ | అర్థం |
|---|---|
| `model`, `version`, `location`, `deployment_type` | రికార్డు వివరించే సమ్మేళనం. మరో ప్రాంతం లేదా డిప్లాయ్‌మెంట్ రకానికి సంబంధించిన రికార్డు దీనికి ఆధారం కాదు. |
| `cloud`, `fine_tuned` | కనిష్ఠ పరిమితిని అనుమతించడానికి ఈ రెండూ అవసరం: `public` మరియు `false`. |
| `stage` | `GenerallyAvailable` లేదా `GA` ఉత్తీర్ణమవుతుంది. `Preview` మరియు `Legacy` మినహాయించబడతాయి; అలాగే `Deprecating`, `Deprecated` మరియు `Retired`. |
| `deprecation_date`, `retirement_date` | ఇలాంటి తేదీ `2027-06-08` లేదా తేదీ, సమయం. విలువ లేకపోయినా లేదా చెల్లనిదైనా, అది ధృవీకరించబడనిదిగా పరిగణించబడుతుంది. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` తేదీ కనిష్ఠ పరిమితి మాత్రమే అయినప్పుడు. |
| `deprecation_evidence`, `retirement_evidence` | ప్రతి తేదీ ఎక్కడి నుంచి వచ్చిందో తెలిపే వచనం. తప్పనిసరి. |
| `sources` | కనీసం ఒక మూలం: డాక్యుమెంటేషన్ లింక్ లేదా అమలు చేసిన కమాండ్. |
| `checked_utc` | డేటాను చదివిన UTC తేదీ. సూచన తేదీ కంటే ఒక క్యాలెండర్ నెలకంటే ఎక్కువ పాత తనిఖీని పాతదిగా పరిగణిస్తారు. |
| `authenticated` | స్వయంగా ప్రకటించినది: ముందస్తు తనిఖీ దీన్ని ధృవీకరించలేదు. `false` డేటాను సైన్-ఇన్ చేయకుండా ఎగుమతి చేశారని అర్థం; ఇది ఆధారం కాదు, అమలు NOT EXECUTED అవుతుంది. |

### అమలు చేయండి

అన్ని రోజుల్లో ఫలితం ఒకేలా ఉండేందుకు `--reference-date` ను ఇవ్వండి;
UTCలో నేటి తేదీని ఉపయోగించడానికి దీన్ని వదిలేయండి.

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

రిగ్రెషన్ ఇన్వెంటరీలో `gpt-5.2` వెర్షన్ `2025-12-11`, `gpt-4o-mini`
వెర్షన్ `2024-07-18` మరియు డిప్రికేషన్ తేదీ షెడ్యూల్ ఫుట్‌నోట్‌లో మాత్రమే ఉన్న Mistral మోడల్ ఉన్నాయి.
ఆ తేదీన ఈ మూడూ తిరస్కరించబడతాయి:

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

సైన్-ఇన్ చేయకుండా ఎగుమతి చేసిన డేటా ఆధారం కాదు. అమలు NOT
EXECUTED అవుతుంది; నెట్‌వర్క్ కాల్ చేయదు:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

మీ స్వంత నమూనాలను సమీక్షించడానికి, అదే కమాండ్‌ను మీ స్వంత ఫైళ్లకు సూచించండి:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

ఖాళీ ఇన్వెంటరీ, లేని లేదా చదవలేని ఫైల్, అలాగే రికార్డులు లేని లైఫ్‌సైకిల్ ఫైల్
కూడా NOT EXECUTED అవుతాయి, ఎందుకంటే ఏదీ తనిఖీ చేయబడలేదు.

### ఫలితాన్ని చదవండి

ప్రతి నమూనాకు JSONలో ఒక సమీక్ష రికార్డు ఉంటుంది `review_records` జాబితా. రికార్డును కాపీ చేసి
పుల్ రిక్వెస్ట్‌లో చేర్చండి.

| సమీక్ష రికార్డు ఫీల్డ్ | JSON కీ |
|---|---|
| నమూనా మార్గం | `sample_path` |
| మోడల్, వెర్షన్ | `model`, `version` మరియు `resolved_version` |
| స్థానం | `location` మరియు `deployment_type` |
| దశ | `stage` |
| రెండు మైలురాళ్లకు ఆధారం | `deprecation.evidence` మరియు `retirement.evidence`; ఒక్కొక్కదానికి దాని `date` మరియు `basis` (`exact` లేదా `lower_bound`) |
| మూలాలు | `sources` |
| UTC తనిఖీ తేదీ | `checked_utc` |
| సమీక్షకుడు | `reviewer` |
| కట్‌ఆఫ్ | `cutoff` |
| నిర్ణయం | `decision`, `rejection_kind` మరియు `reasons` |
| తదుపరి సమీక్ష | `next_review`: సూచన తేదీకి ఒక నెల తర్వాత, లేదా మైలురాయి గడువులోకి రాబోతున్నప్పుడు అంతకంటే ముందుగా. ఆమోదించిన నమూనాకు మాత్రమే ఇది ఉంటుంది. |

టాప్-లెవల్ కీ `network_calls` ఎల్లప్పుడూ `0`గా ఉంటుంది. ఇది స్థిర విలువ;
కొలత కాదు: ఏ సాధనమూ నెట్‌వర్కింగ్ మాడ్యూల్‌ను దిగుమతి చేసుకోదని, అమలు ఏ సాకెట్‌నూ తెరవదని గార్డ్ పరీక్షలు తనిఖీ చేస్తాయి.
సేకరించండి.

### డేటాను చదవండి మాత్రమే

చదవడానికి మాత్రమే అనుమతించే మూలాలను ఉపయోగించి, వాటిని `sources`:

- లో పేర్కొనండి. Microsoft Learnలోని మోడల్ రిటైర్మెంట్ షెడ్యూల్, రిటైర్మెంట్ విధానం:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  మరియు
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- ప్రాంతీయ మోడళ్ల జాబితా (Models - List, API 2024-10-01)ఇది
  `lifecycleStatus` మరియు `deprecation.inference`రిటైర్మెంట్ తేదీని నివేదిస్తుంది:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI ప్రశ్న `az cognitiveservices model list --location <region>`
  ప్రాంతీయ మోడల్ మెటాడేటాను చదువుతుంది. ఈ సాధనం కోసం దాని అవుట్‌పుట్ ఆకృతి
  ధృవీకరించబడలేదు; అందువల్ల విలువలను చేతితో JSONలోకి కాపీ చేసి, కమాండ్‌ను
  మూలంగా పేర్కొనండి.

Learn అనుమతుల రిఫరెన్స్ ప్రకారం, మోడళ్లను జాబితా చేయడానికి
`Microsoft.CognitiveServices/locations/models/read` మరియు డిప్లాయ్‌మెంట్‌లను జాబితా చేయడానికి
అవసరం. అంతర్నిర్మిత `Microsoft.CognitiveServices/accounts/deployments/read`Reader పాత్రకు కంట్రోల్ ప్లేన్‌లో
అనుమతి ఉంది `*/read` కాబట్టి అది రెండింటికీ సరిపోతుంది. ఈ సమాచారం
డాక్యుమెంటేషన్ నుంచి వచ్చింది; సబ్‌స్క్రిప్షన్‌పై అమలు చేయలేదు.

ఈ ఫైళ్లలో కీలు, టోకెన్‌లు, టెనెంట్ లేదా సబ్‌స్క్రిప్షన్ IDలు, ఎండ్‌పాయింట్‌లను ఎప్పుడూ ఉంచవద్దు.
ఈ ఫోల్డర్‌లోని ఫైళ్లను పరీక్షలు GUIDలు, Azure రిసోర్స్ మార్గాలు,
ఎండ్‌పాయింట్ హోస్ట్ పేర్లు, బేరర్ టోకెన్‌లు, కీల్లాంటి స్ట్రింగ్‌లు, వినియోగదారు ప్రొఫైల్ మార్గాల కోసం స్కాన్ చేస్తాయి;
కానీ మీ స్వంత ఫైళ్లను స్కాన్ చేయలేవు.

### భాగస్వామ్య డిప్లాయ్‌మెంట్‌ను ధృవీకరించండి (బోధకులు)

ప్రాజెక్ట్ కనెక్షన్ లేదా గేట్‌వే ద్వారా తరగతి ఉపయోగించే డిప్లాయ్‌మెంట్‌ను భాగస్వామ్య డిప్లాయ్‌మెంట్ అంటారు.
ఈ దశలు మెటాడేటాను మాత్రమే చదువుతాయి:

1. deployment యొక్క model పేరు, version మరియు publisher‌ను చదవండి (`properties.model`),
   దాని SKU (`sku.name`) మరియు దాని upgrade ఎంపికను (`properties.versionUpgradeOption`).
   Deployments - List reference (API 2024-10-01) వాటిని ఇలా వివరిస్తుంది:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   deployments‌ను జాబితా చేసే Azure CLI కమాండ్ ఇక్కడ ధృవీకరించబడలేదు.
2. ఒక inventory ఎంట్రీని రాయండి. `deployment_type` అనేది SKU పేరు. మీరు సమీక్షించిన
   version‌ను `version` లో, deployment ప్రస్తుతం అందిస్తున్న version‌ను
   లో ఉంచండి `resolved_version`; సరిపోలకపోతే తిరస్కరించబడుతుంది. Upgrade policy తప్పనిసరిగా
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` గా ఉండాలి మరియు
   `OnceCurrentVersionExpired` deployment‌ను మరో version‌కు మార్చగలదు, అలాగే
   స్పష్టమైన version లేని deployment‌కు మారవచ్చే default ఉంటుంది.
3. దాచిన dependencies‌ను జాబితా చేయండి (graders, tool models, agent definitions,
   routers) వాటిలా `dependencies`.
4. project connection లేదా gateway model‌కు ముందు ఉంటే,
   రెండు చివరలను మరియు వాస్తవ backend version‌ను తనిఖీ చేయండి. పనిచేసే connection అంటే model
   ఆమోదించబడిందని కాదు.
5. ఏదైనా version, region లేదా SKU మారిన తర్వాత, provider నోటీసు వచ్చిన తర్వాత, మరియు ప్రతి నెలా
   preflight‌ను మళ్లీ అమలు చేయండి.

## Foundry Local preflight

### ఇది ఏమి తనిఖీ చేస్తుంది

తనిఖీలు ఈ క్రమంలో జరుగుతాయి. Python మరియు SDK పర్యావరణం నుంచి వస్తాయి,
catalog తనిఖీలు సేవ్ చేసిన రెండు catalog ఫైళ్ల నుంచి వస్తాయి, probe ప్రత్యక్ష రన్ నుంచి వస్తుంది:

1. Python 3.11 నుంచి 3.14 మధ్య ఉండాలి; ఇదే pin చేసిన SDK పరిధి.
2. ఇన్‌స్టాల్ చేసిన `foundry-local-sdk` ఖచ్చితంగా pin చేసిన release అయి ఉండాలి.
3. alias catalog‌లో ఉండాలి. దాని స్థానంలో మరే ఇతర model‌ను ఉపయోగించరు.
4. alias మరియు దాని CPU variant `Public` source నుంచి,
   `apache-2.0` లేదా `MIT` లైసెన్స్‌తో రావాలి; CPU variant‌లో download పరిమాణం జాబితా చేయబడి ఉండాలి. ఆ
   పరిమాణం నివేదించబడుతుంది, తద్వారా download‌కు ముందు అభ్యాసకుడు దాన్ని చూడగలడు.
5. agent పాఠానికి catalog‌లోని tool-calling flag true అయి ఉండాలి. false flag
   మరియు catalog నివేదించని flag రెండూ అనర్హమైనవి.
6. probe విజయవంతం కావాలి. model ఏం చేస్తుందో దాని ఆధారంగానే దాన్ని అనుమతిస్తారు, flag ఆధారంగా కాదు: model
   flag true అని నివేదించినా tool round trip‌లో విఫలమవవచ్చు. chat పాఠానికి
   చిన్న సమాధానం అవసరం; agent పాఠానికి tool round trip అవసరం.

లేకపోతే `--live` probe ఉండదు, కాబట్టి ఉత్తమ ఫలితం NOT EXECUTED
(`probe_not_run`, లేదా `sdk_not_installed` SDK లేకపోతే). విజయవంతమైన
probe మాత్రమే ACCEPTED అవుతుంది. NOT EXECUTED కారణం కంటే తిరస్కరణకు ఎల్లప్పుడూ ప్రాధాన్యం ఉంటుంది; రెండూ
జాబితా చేయబడతాయి.

ఇక్కడ alias లేకపోతే అది తిరస్కరణ. పాఠంలో, రన్ సమయంలో code‌లో alias‌ను పరిష్కరించి, స్పష్టమైన సందేశంతో దాటవేయండి; మరొక model‌ను ఎప్పుడూ ప్రత్యామ్నాయంగా ఉపయోగించవద్దు.
ఏదైనా ఇతర model‌ను ప్రత్యామ్నాయంగా ఉపయోగించవద్దు.

### catalog‌ను సేవ్ చేయండి

ఈ సాధనం Foundry Local CLI నుంచి సేవ్ చేసిన రెండు ఫైళ్లలోని catalog‌ను చదువుతుంది:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

ఆ CLIని మొదటిసారి అమలు చేసినప్పుడు Foundry Local service ప్రారంభమవుతుంది; execution providers‌ను download చేయవచ్చు.
preflight ఎప్పుడూ CLIని అమలు చేయదు. Windows PowerShell 5.1
తో redirect చేసినప్పుడు UTF-16 రాస్తుంది `>`; ఈ సాధనం UTF-8 మాత్రమే చదివి, ఊహించకుండా
`catalog_unreadable` అని నివేదిస్తుంది.

### దీన్ని అమలు చేయండి

catalog flag false అయిన alias‌పై agent పాఠం:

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

తనిఖీ చేసిన తేదీ UTCలో నేటి తేదీ. ఈ యంత్రంలో Foundry Local లేదు, కాబట్టి
తిరస్కరణ NOT EXECUTED కారణం పక్కన జాబితా చేయబడింది. అన్ని catalog తనిఖీల్లో ఉత్తీర్ణమైన alias
Foundry Local లేని యంత్రంలో NOT EXECUTED అవుతుంది; ఇది
ఎప్పుడూ వైఫల్యం కాదు, download కూడా కాదు:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python మరియు SDK

| Python | ఇన్‌స్టాల్ చేసిన SDK | ఫలితం |
|---|---|---|
| 3.11 నుంచి 3.14 వరకు | `foundry-local-sdk` 2.4.1 | catalog తనిఖీలను కొనసాగించండి. |
| 3.11 నుంచి 3.14 వరకు | ఇతర ఏ version అయినా | REJECTED, `sdk_outside_pin`. |
| 3.11 నుంచి 3.14 వరకు | ఏదీ లేదు | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 లేదా అంతకంటే కొత్తది, లేదా 3.11 కంటే పాతది | ఏదైనా | REJECTED, `python_version_unsupported`. |

పాఠం యొక్క requirements‌లో SDKని ఇలా pin చేయండి:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 మరియు 2.5.0 wheels‌లో `Requires-Python: <3.15,>=3.11`ఉన్నట్లు ప్రకటించబడింది. ఈ
marker లేకపోతే, Python 3.15లోని pip మౌనంగా పాత 1.2.x శ్రేణిని ఎంచుకుంటుంది (1.2.4 కనిపించింది
దానికి) బదులుగా. దీన్ని ఉపయోగిస్తే, pip స్పష్టంగా విఫలమవుతుంది. ఎప్పుడూ అమలు చేయవద్దు
`pip install foundry-local`: ఆ పేరు సంబంధం లేని మూడవ పక్ష placeholder.
మీ సంస్థ ఆమోదించిన package source నుంచి ఇన్‌స్టాల్ చేయండి. preflight, pip కంటే
కఠినమైనది `==`: pre-release, post-release లేదా local version, ఉదాహరణకు
`2.4.1+cpu` అనుమతించబడదు `sdk_outside_pin`.

pin ఎంచుకున్నప్పుడు నమోదు చేసిన smoke tests‌లో, అధికారిక weather tool
ప్రవాహం సరిగ్గా సమాధానం ఇచ్చినట్లు చూపింది `qwen2.5-0.5b` SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
మరియు SDK 2.5.0లో అది నిరాకరించినట్లు చూపింది. pin మార్చే ముందు ప్రత్యక్ష
probe‌ను అమలు చేయండి.

### ప్రత్యక్ష probe

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

తో `--live` మరియు catalog ఫైళ్లు ఏవీ లేకపోతే, alias మరియు variant జాబితాలు
ఇన్‌స్టాల్ చేసిన SDK నుంచి వస్తాయి. రెండు catalog ఫైళ్లు ఉంటే, catalog‌ను ఫైళ్లు అందిస్తాయి; SDK
probe కోసం మాత్రమే ఉపయోగించబడుతుంది. `--cache-dir` SDKను model cache‌కు సూచిస్తుంది.

- variant ఇప్పటికే local cache‌లో ఉండాలి. cache‌లో లేని variant
  దాటవేయబడుతుంది (NOT EXECUTED, `probe_skipped`) మరియు ఎప్పుడూ download చేయబడదు.
- 1 నుంచి 40 పదాల సమాధానం ఇస్తే chat పాఠం ఉత్తీర్ణమవుతుంది.
- read-only tool‌తో round trip పూర్తి చేస్తే agent పాఠం ఉత్తీర్ణమవుతుంది,
  `lookup_course_topic`: model తప్పనిసరిగా tool‌ను పిలవాలి, సరైన పేరును ఉపయోగించాలి మరియు
  చెల్లుబాటు అయ్యే arguments ఇవ్వాలి; lookup‌లో విషయం కనుగొనబడాలి, చివరి సమాధానం
  ఫలితాన్ని ఉపయోగించాలి.
- probe లోప సందేశం 500 అక్షరాలకు కుదించబడుతుంది. అందులో స్థానిక మార్గాలు ఉండవచ్చు, కాబట్టి
  దాన్ని పంచుకునే ముందు చదవండి.
- model లేదా
  execution providers‌ను download చేయడం, model‌ను నమోదు చేయడం లేదా web service‌ను ప్రారంభించడం వంటి SDK functions‌ను preflight ఎప్పుడూ పిలవదు. ఈ పేర్లలో ఏదైనా
  code‌లో కనిపిస్తే ఒక test విఫలమవుతుంది.
- నిజమైన SDKతో ప్రత్యక్ష మార్గం ఇంకా అమలు చేయబడలేదు. ఈ ఫైల్ చివర చూడండి.

### స్థానిక model జీవితచక్రం

Foundry Local జీవితచక్రం లేదా విరమణ విధానం ఏదీ కనుగొనబడలేదు. pull request‌లో తనిఖీ చేసిన తేదీ మరియు మూలాలతో పాటు "నోటీసు
కనుగొనబడలేదు" అని నమోదు చేసి, ప్రచురణకు ముందు మరియు ప్రతి నెలా మళ్లీ తనిఖీ చేయండి.
ఇది మీ కోసం preflight చేయలేడు.
alias catalog నుంచి తొలగించబడిందని మాత్రమే ఇది గుర్తించగలదు (`alias_missing`).

ఒక `phi-3` alias ఈ హెచ్చరికను జోడిస్తుంది `older_family`: కొత్త
నమూనాల్లో కొత్త familyకి ప్రాధాన్యం ఇవ్వండి. ఇది తాజాదనానికి సంబంధించిన ప్రాధాన్యత మాత్రమే, విరమణ నోటీసు కాదు; హెచ్చరిక
ఎప్పుడూ నిర్ణయాన్ని మార్చదు.

## నియమాలు మరియు వాటి tests

ప్రతి నియమం, NOT EXECUTED కారణం మరియు హెచ్చరికకు `test_` దాని
code‌తో కూడిన test పేరు ఉంటుంది. లో `tests/test_guards.py` ఈ పట్టికలు మరియు
code సరిపోకపోతే విఫలమయ్యే guard test ఉంది.

### జీవితచక్ర నియమాలు

| నియమం | రకం | దాని అర్థం | Test |
|---|---|---|---|
| `inventory_incomplete` | ధృవీకరించబడలేదు | నమూనా మార్గం, model, స్థానం లేదా deployment రకం లేదు. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | ధృవీకరించబడలేదు | version ఖాళీగా ఉంది, latest, default లేదా autoగా ఉంది; సమీక్షించిన ఖచ్చితమైన version కాదు. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | మినహాయించబడింది | deployment పరిష్కరించబడిన version, సమీక్షించిన version‌కు భిన్నంగా ఉంది. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | మినహాయించబడింది | upgrade policy deployment‌ను మరో version‌కు మార్చగలదు. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | ధృవీకరించబడలేదు | upgrade policy నమోదు చేయబడలేదు. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | ధృవీకరించబడలేదు | model మరియు version‌కు జీవితచక్ర రికార్డు లేదు. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | ధృవీకరించబడలేదు | రికార్డులు మరో స్థానానికి సంబంధించినవి; కాబట్టి ఈ స్థానానికి ఆధారం లేదు. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | ధృవీకరించబడలేదు | రికార్డులు మరో deployment రకానికి సంబంధించినవి; కాబట్టి ఈ రకానికి ఆధారం లేదు. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | ధృవీకరించబడలేదు | అదే tuple‌కు చెందిన రెండు రికార్డుల్లో దశ లేదా తేదీలపై విభేదం ఉంది. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | మినహాయించబడింది | దశ preview. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | మినహాయించబడింది | దశ legacy. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | మినహాయించబడింది | దశ deprecating, deprecated లేదా retired. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | ధృవీకరించబడలేదు | దశ సాధారణ లభ్యతలో లేదు; preflight‌కు తెలిసిన దశల్లోనూ ఒకటి కాదు (ఉదాహరణకు Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | ధృవీకరించబడలేదు | deprecation తేదీ లేదు లేదా అది తేదీ కాదు. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | ధృవీకరించబడలేదు | retirement తేదీ లేదు లేదా అది తేదీ కాదు. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | మినహాయించబడింది | deprecation తేదీ cutoff తేదీన లేదా దానికి ముందే ఉంది (తేదీ దిగువ పరిమితి అయితే ధృవీకరించబడలేదు). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | మినహాయించబడింది | retirement cutoff తేదీన లేదా దానికి ముందే ఉంది (తేదీ దిగువ పరిమితి అయితే ధృవీకరించబడలేదు). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | ధృవీకరించబడలేదు | దిగువ పరిమితి public cloud‌కు మరియు fine-tuned కాని model‌కు మాత్రమే చెల్లుతుంది. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | ధృవీకరించబడలేదు | ఒక milestone తేదీ ఎక్కడి నుంచి వచ్చిందో తెలిపే ఆధార వచనం లేదు. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | ధృవీకరించబడలేదు | రికార్డులో మూలం ఏదీ లేదు. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | ధృవీకరించబడలేదు | UTC తనిఖీ తేదీ లేదు, అది తేదీ కాదు లేదా reference తేదీ కంటే తర్వాతిది. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | ధృవీకరించబడలేదు | తనిఖీ, reference తేదీ కంటే ఒక క్యాలెండర్ నెలకు మించి పాతది. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | dependency | అనే దాచిన dependency (grader, tool model, agent definition, router) అదే నియమాల ప్రకారం విఫలమైంది. | `LifecycleRuleTests.test_ineligible_dependency` |

### జీవితచక్రం: NOT EXECUTED

| కారణం | రకం | దాని అర్థం | Test |
|---|---|---|---|
| `no_inventory` | అమలు చేయబడలేదు | inventoryలో పంపిణీ చేసిన నమూనా ఏదీ లేదు, కాబట్టి ఏదీ తనిఖీ చేయలేదు. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | అమలు చేయబడలేదు | జీవితచక్ర రికార్డులు లేవు, కాబట్టి దేనికీ ఆధారం చూపలేము. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | అమలు చేయబడలేదు | సైన్ ఇన్ చేయకుండా జీవితచక్ర డేటా ఎగుమతి చేయబడింది; ఇది ఆధారం కాదు. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | అమలు చేయబడలేదు | డేటా ఫైల్ లేదు, UTF-8 JSON కాదు లేదా దాని నిర్మాణం తప్పుగా ఉంది. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local నియమాలు

| నియమం | రకం | దాని అర్థం | Test |
|---|---|---|---|
| `python_version_unsupported` | తిరస్కరించబడింది | Python, pin చేసిన SDK పరిధి అయిన 3.11 నుంచి 3.14 వెలుపల ఉంది. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | తిరస్కరించబడింది | ఇన్‌స్టాల్ చేసిన foundry-local-sdk ఖచ్చితంగా pin చేసిన release కాదు. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | తిరస్కరించబడింది | alias catalog‌లో లేదు. దాని స్థానంలో మరే ఇతర model‌ను ఉపయోగించరు. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | తిరస్కరించబడింది | alias రికార్డు లేదా దాని CPU variant Public source నుంచి వచ్చినది కాదు. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | తిరస్కరించబడింది | లైసెన్స్ లేదు లేదా అది apache-2.0 లేదా MIT కాదు. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | తిరస్కరించబడింది | alias‌కు CPU variant లేదు. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | తిరస్కరించబడింది | CPU variant‌లో download పరిమాణం జాబితా చేయబడలేదు. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | తిరస్కరించబడింది | ఏజెంట్ పాఠానికి టూల్ కాలింగ్ అవసరం, కానీ కేటలాగ్ ఫ్లాగ్ falseగా ఉంది. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | తిరస్కరించబడింది | ఏజెంట్ పాఠానికి టూల్ కాలింగ్ అవసరం, కానీ కేటలాగ్‌లో ఫ్లాగ్ లేదు. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | తిరస్కరించబడింది | ప్రోబ్ నడిచింది, ఫ్లాగ్ విలువతో సంబంధం లేకుండా మోడల్ దానిలో ఉత్తీర్ణం కాలేదు. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: అమలు చేయలేదు

| కారణం | రకం | అర్థం | పరీక్ష |
|---|---|---|---|
| `sdk_not_installed` | అమలు చేయలేదు | foundry-local-sdk ఇన్‌స్టాల్ కాలేదు, అందువల్ల ఇక్కడ Foundry Local లేదు. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | అమలు చేయలేదు | కేటలాగ్ డేటా ఇవ్వలేదు. రెండు కేటలాగ్ ఫైళ్లను ఇవ్వండి లేదా --live ఉపయోగించండి. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | అమలు చేయలేదు | కేటలాగ్ ఫైల్ లేదు, UTF-8 JSON కాదు లేదా దాని నిర్మాణం తప్పుగా ఉంది. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | అమలు చేయలేదు | లైవ్ ప్రోబ్ కోరలేదు. వేరియంట్ క్యాష్‌లో ఉన్నప్పుడు --live ఇవ్వండి. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | అమలు చేయలేదు | వేరియంట్ స్థానిక మోడల్ క్యాష్‌లో లేదు; ఈ ప్రీఫ్లైట్ ఎప్పుడూ డౌన్‌లోడ్ చేయదు. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | అమలు చేయలేదు | లైవ్ రన్‌టైమ్‌ను తెరవలేకపోయారు. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: హెచ్చరికలు

| హెచ్చరిక | రకం | అర్థం | పరీక్ష |
|---|---|---|---|
| `older_family` | హెచ్చరిక | phi-3 ఫ్యామిలీ పాతది; కొత్త నమూనాల కోసం మరింత కొత్త ఫ్యామిలీని ఎంచుకోవాలి. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | హెచ్చరిక | ప్రోబ్ పూర్తయింది, కానీ SDKను మూసివేయడం విఫలమైంది. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## ఇతర సందర్భాలు మరియు వాటి పరీక్షలు

| సందర్భం | పరీక్ష |
|---|---|
| తరువాతి తేదీల్లో రెండు మైలురాళ్లూ ఉన్న, ఆధారాలతో నిర్ధారించిన అర్హమైన టపుల్ ఆమోదించబడుతుంది | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| కటాఫ్ తేదీ రోజునే ఉన్న మైలురాయి తిరస్కరించబడుతుంది | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| కటాఫ్ తర్వాత ఒక రోజు నుంచి ప్రారంభమయ్యే దిగువ పరిమితి ఆమోదించబడుతుంది | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| కాలవ్యవధిలో ఏదైనా మైలురాయి ఉంటే నమూనా తిరస్కరించబడుతుంది | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| కటాఫ్ నెల చివరి రోజుకు పరిమితం అవుతుంది | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` 2025-12-11 వెర్షన్, 2027-06-08న రిటైర్ అవుతుంది | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` 2024-07-18 వెర్షన్ | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| ఫుట్‌నోట్‌లో మాత్రమే కనిపించే నిలిపివేత | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| ప్రతి తిరస్కరణ ఫిక్చర్ దానికి సంబంధించిన నియమాన్ని అమలు చేస్తుంది | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| ఇప్పటికే నిలిపివేయబడిన గ్రేడర్ నమూనాను తిరస్కరిస్తుంది | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| ప్రామాణీకరణ లేని ఎగుమతి అమలు చేయలేదు | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| ప్రతి లైఫ్‌సైకిల్ ఫలితం సున్నా నెట్‌వర్క్ కాల్‌లను నివేదిస్తుంది | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| చాట్ పాఠం, ప్రోబ్‌లో ఉత్తీర్ణమైన తర్వాత మాత్రమే ఆమోదించబడుతుంది | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| టూల్ రౌండ్ ట్రిప్‌లో ఉత్తీర్ణమైన తర్వాత మాత్రమే ఏజెంట్ పాఠం ఆమోదించబడుతుంది | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Foundry Local లేని యంత్రంలో అమలు చేయలేదు; ఏదీ తెరవబడదు | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| లైవ్ రన్ క్యాష్‌లో లేని వేరియంట్‌ను అలాగే వదిలేస్తుంది | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## ఫిక్చర్లు

అన్ని ఫిక్చర్లు ఒక ఆఫ్‌లైన్ JSON `description`తో ఉంటాయి. వాటిలో ఏదీ టెనెంట్,
సబ్‌స్క్రిప్షన్, డిప్లాయ్‌మెంట్ పేరు, కీ లేదా ఎండ్‌పాయింట్‌ను కలిగి ఉండదు.

| ఫిక్చర్ | విషయం |
|---|---|
| `lifecycle/records.json` | లైఫ్‌సైకిల్ రికార్డులు. `gpt-5.2`, `gpt-4o-mini` మరియు `mistral-document-ai-2512` రికార్డుల్లో 2026-12-11న ప్రాంతీయ మోడల్ జాబితా మరియు రిటైర్మెంట్ షెడ్యూల్ నుంచి చదివిన విలువలు ఉన్నాయి (ఆ `gpt-5.2` నిలిపివేత తేదీ దిగువ పరిమితి). ప్రతి `example-*` రికార్డు సింథటిక్. |
| `lifecycle/records_unauthenticated.json` | సైన్ ఇన్ చేయకుండానే ఎగుమతికి ప్రయత్నించారు. |
| `lifecycle/inventory_eligible.json` | 2026-12-11న ఆమోదించబడిన సింథటిక్ నమూనాలు. |
| `lifecycle/inventory_regression.json` | మూడు రిగ్రెషన్ నమూనాలూ 2026-12-11న తిరస్కరించబడ్డాయి. |
| `lifecycle/inventory_rejections.json` | ఒక్కొక్కటి ఒక్కో నియమాన్ని అమలు చేసే సింథటిక్ నమూనాలు. |
| `lifecycle/inventory_empty.json` | నమూనాలు లేవు: అమలు చేయలేదు. |
| `foundry_local/aliases.json` | దాని నిర్మాణం `foundry model list -o json`: నిజమైన ఎగుమతి నుంచి కాపీ చేసిన తొమ్మిది రికార్డులు, సింథటిక్ `example-*` మరియు మూలం, లైసెన్స్, పరిమాణ నియమాల కోసం మూడు సింథటిక్ రికార్డులు. |
| `foundry_local/variants.json` | దాని నిర్మాణం `foundry model list --variants -o json`, ఇదే నిజమైన మరియు సింథటిక్ విభజనతో. |
| `foundry_local/environments.json` | Python 3.15, 2.5.0 మరియు 1.2.4 SDKలతో సహా, పేరుతో పేర్కొన్న Python మరియు SDK కలయికలు. ఇవి వివరణలు మాత్రమే, నిజమైన ఇంటర్‌ప్రెటర్లు కావు. |
| `foundry_local/probe_results.json` | పరీక్షలలో డబుల్‌లుగా ఉపయోగించిన ప్రోబ్ ఫలితాలు. రెండు వైఫల్యాలు SDK 2.5.0 నుంచి నమోదు చేయబడ్డాయి; ఉత్తీర్ణమైన మరియు క్యాష్‌లో లేని ఆకృతులు నిర్మించబడ్డాయి. |

ఇన్వెంటరీలలోని పాత్‌లు ప్రత్యామ్నాయ స్థానాలు మాత్రమే; ఈ రిపాజిటరీలోని ఫైళ్లు కావు.
నిజమైన రికార్డుల్లోని తేదీలు 2026-12-11న చదవబడ్డాయి, అవి త్వరలో పాతబడతాయి: కొత్త నిర్ణయం కోసం వాటిపై ఆధారపడే ముందు
వాటిని మూలాల నుంచి మళ్లీ తాజా చేయండి.

## ధృవీకరించనివి

- నిజమైన SDKతో లైవ్ Foundry Local ప్రోబ్‌ను ఇంకా అమలు చేయలేదు. పరీక్షలు
  నకిలీ SDK ద్వారా మాత్రమే దాన్ని పరీక్షిస్తాయి (`tests/_fake_sdk.py`).
- SDKను ప్రారంభించడం లేదా దాని కేటలాగ్‌ను జాబితా చేయడం వల్ల
  నెట్‌వర్క్ అభ్యర్థనలు జరుగుతాయా అనేది ధృవీకరించలేదు. `--live` నెట్‌వర్క్‌ను ఉపయోగించే అవకాశం ఉందని భావించండి.
- SDK కేటలాగ్, `Public` మూలానికి ఎలా మ్యాప్ అవుతుందో ధృవీకరించలేదు. ఒక
  నమోదు చేసిన రన్‌లో CLI 53 చూపించిన చోట SDK 52 మారుపేర్లను జాబితా చేసింది; అయితే
  `deepseek-r1-1.5b`లేకుండా. లైవ్ కేటలాగ్ ఆ మారుపేరును `alias_missing` గా, CLI ఎగుమతి
  గా నివేదిస్తుంది `no_cpu_variant`. రెండూ తిరస్కరిస్తాయి.
- దీని అవుట్‌పుట్ ఆకృతులు `az cognitiveservices model list` మరియు డిప్లాయ్‌మెంట్‌లను
  జాబితా చేసే కమాండ్‌ది ధృవీకరించలేదు.
- నమోదు చేసిన వైఫల్యాలు పిన్ చేసిన 2.4.1 కాకుండా SDK 2.5.0ను ఉపయోగించాయి.
  `lookup_course_topic` ప్రోబ్‌ను 2.4.1లో అమలు చేయలేదు.
- ప్రతి మారుపేరుకు ఒక CPU వేరియంట్ ఉంటుందని భావించారు: జాబితాలో మొదటిది.
- ఆఫ్‌సెట్ లేని తేదీ, సమయాన్ని UTCగా పరిగణిస్తారు.
- గార్డ్ పరీక్షలు ట్రిప్‌వైర్లు మాత్రమే, రుజువులు కావు. అవి ఇంపోర్ట్‌లు, పేర్లను పరిశీలిస్తాయి;
  ఏ కోడ్ పాత్ కూడా నెట్‌వర్క్‌ను చేరదని నిరూపించలేవు.
- పరీక్షలు Windowsలో మాత్రమే, Python 3.10 నుంచి 3.15.2 వరకు అమలు చేయబడ్డాయి. Python 3.15
  లో Foundry Local ప్రీఫ్లైట్ సందర్భాన్ని వర్ణించిన వాతావరణంతో తనిఖీ చేశారు;
  నిజమైన 3.15 ఇంటర్‌ప్రెటర్‌లోని SDKతో కాదు, ఎందుకంటే పిన్ చేసిన SDK
  3.15కు మద్దతు ఇవ్వదు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->