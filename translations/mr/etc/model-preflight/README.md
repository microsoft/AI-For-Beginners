# मॉडेलची पूर्वतपासणी

योगदानकर्त्याला दिनांकित पुराव्यासह हे दाखवण्यास मदत करणाऱ्या दोन छोट्या तपासण्या की
एखादे मॉडेल धड्यात वापरले जाऊ शकते. मॉडेलवर अवलंबून असलेला नमुना
विलीन किंवा प्रकाशित करण्यापूर्वी एक तपासणी चालवा आणि तिचा आउटपुट पुल रिक्वेस्टसोबत ठेवा.

| साधन | यातून कोणत्या प्रश्नाचे उत्तर मिळते | फाइल |
|---|---|---|
| जीवनचक्र पूर्वतपासणी | पुनरावलोकनाच्या तारखेनंतर सहा कॅलेंडर महिन्यांनी, याच अचूक आवृत्तीत, प्रदेशात आणि डिप्लॉयमेंट प्रकारात हे क्लाउड मॉडेल अद्याप उपलब्ध असेल का? | `lifecycle_preflight.py` |
| Foundry Local पूर्वतपासणी | पिन केलेल्या SDK असलेल्या मशीनवर धड्यात हा Foundry Local उपनाव वापरता येईल का? | `foundry_local_preflight.py` |

दोन्ही साधने फक्त Python मानक लायब्ररी वापरतात. प्रत्येक साधन म्हणजे साधी
फंक्शन्सचा संच आहे. ते संदर्भ तारीख आणि डेटा घेतात व
कारणांसह निर्णय देतात; सोबत एक हलकी कमांड लाइन असते. जीवनचक्र पूर्वतपासणी तुम्ही दिलेल्या दोन JSON फाइल्स वाचते
आणि कोणतेही नेटवर्क कॉल करत नाही. Foundry Local पूर्वतपासणी
जतन केलेल्या कॅटलॉग फाइल्स वाचते; फक्त ऐच्छिक `--live` प्रोबमध्ये इंस्टॉल केलेला SDK वापरला जातो.
कोणतेही साधन मॉडेल डाउनलोड करत नाही किंवा Foundry Local सेवा सुरू करत नाही.

| एक्झिट कोड | निर्णय | अर्थ |
|---|---|---|
| 0 | ACCEPTED | प्रत्येक घटकाने प्रत्येक नियम पूर्ण केला. |
| 1 | REJECTED | किमान एका नियमाने एखादा घटक नाकारला. |
| 2 | NOT EXECUTED | काहीही सिद्ध झाले नाही: डेटा, साधने किंवा साइन-इन उपलब्ध नव्हते. हा अपयश किंवा मान्यता नाही. पार्स करता न येणारी कमांड लाइनदेखील 2 या कोडने एक्झिट होते. |

प्रत्येक साधन त्याचा JSON परिणाम stdout वर आणि थोडक्यात सारांश stderr वर छापते. मध्ये
PowerShell मध्ये एक्झिट कोड `$LASTEXITCODE`. `--output PATH` देखील लिहिते
JSON UTF-8 फाइलमध्ये.

स्वीकृत परिणाम ही दिनांकित नोंद आहे, हमी नाही. प्रदाते वेळापत्रक बदलू शकतात,
यात आपत्कालीन निवृत्तीचाही समावेश आहे. विलीन करण्यापूर्वी आणि प्रकाशित करण्यापूर्वी,
त्यानंतर दर महिन्याला आणि जीवनचक्राची सूचना मिळाल्यावर लगेच पुन्हा पूर्वतपासणी चालवा.
"सुरक्षित" मॉडेल्सची यादी मुद्दाम दिलेली नाही:
पुरावा म्हणजे निर्णय. पूर्वतपासण्या क्लाउड डिप्लॉयमेंटच्या परवानग्या, कोटा,
कनेक्शन्स किंवा साधनांचे समर्थन तपासत नाहीत.

## चाचण्या चालवा

रिपॉझिटरीच्या मूळ फोल्डरमधून:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

चाचण्यांसाठी नेटवर्क, Azure सदस्यता किंवा Foundry Local लागत नाही. त्या
मधील फाइल्स `fixtures/` आणि चाचणीसाठी बनावट पर्याय वापरतात; पूर्वतपासणीने
नेटवर्क कनेक्शन उघडल्यास त्या अयशस्वी होतात. त्या Python 3.10, 3.11, 3.12, 3.13, 3.14 आणि 3.15.2 वर पास होतात
(फक्त Windows वर, 2026-12-12 रोजी चालवल्या). काही चाचण्या तात्पुरते `scratch-*`
फोल्डर चाचणी फाइल्सच्या शेजारी लिहितात आणि नंतर काढून टाकतात; मध्येच
थांबलेल्या रननंतर काही उरल्यास ती हटवा.

## जीवनचक्र पूर्वतपासणी

### ती काय ठरवते

प्रत्येक पाठवलेल्या नमुन्यासाठी पूर्वतपासणी मॉडेल, अचूक आवृत्ती,
स्थान, डिप्लॉयमेंट प्रकार आणि अपग्रेड धोरण यांचा संच घेते आणि त्याची तुलना जीवनचक्र
नोंदीशी करते. लपलेल्या अवलंबनांनाही (ग्रेडर, टूल मॉडेल, एजंट व्याख्या किंवा
राउटर) हेच नियम लागू होतात; एखादे अवलंबन अपयशी ठरल्यास नमुना नाकारला जातो. एखादे
डिप्लॉयमेंट नाव किंवा पर्यावरण चल ही मॉडेलची ओळख नाही: ते कशात रूपांतरित होते ते
नोंदवा.

कटऑफ म्हणजे संदर्भ तारखेत सहा कॅलेंडर महिने जोडून, महिन्याच्या अखेरच्या
दिवसापर्यंत मर्यादित केलेली तारीख: 2026-12-11 दिल्यास 2027-06-11 आणि 2026-08-31 दिल्यास 2027-02-28. नमुना
फक्त अवमूल्यन आणि निवृत्ती या दोन्ही कटऑफनंतरच्या तारखा असतील तेव्हाच स्वीकारला जातो.
कटऑफच्या दिवशी असलेला टप्पा नाकारला जातो. निवृत्तीनंतर,
मॉडेलला केलेल्या विनंत्या `410 Gone`.

साधन सुरक्षित बाजूने निर्णय घेते. नकाराचे दोन प्रकार आहेत:

| प्रकार | कधी | योगदानकर्ता काय करू शकतो |
|---|---|---|
| वगळलेले | पुराव्यानुसार मॉडेल योग्य नाही: प्रिव्ह्यू, लेगसी, अवमूल्यन होत असलेला, अवमूल्यित किंवा निवृत्त टप्पा; कालमर्यादेतील टप्पा; किंवा दुसऱ्या आवृत्तीवर जाऊ शकणारे अपग्रेड धोरण अथवा डिप्लॉयमेंट. | दुसरे मॉडेल निवडा. |
| असत्यापित | पुरावा अनुपलब्ध, कालबाह्य, परस्परविरोधी किंवा दुसऱ्या प्रदेश, डिप्लॉयमेंट प्रकार अथवा आवृत्तीशी संबंधित आहे; किंवा तारीख ही केवळ खालची मर्यादा असून कटऑफनंतरची नाही. | पुरावा दुरुस्त करा किंवा फक्त स्थानिक सराव द्या. |

### खालच्या मर्यादा आणि टप्पे

नोंदीत तारीख खालची मर्यादा म्हणून दाखवली जाऊ शकते, म्हणजे "यापूर्वीची नाही". खालची
मर्यादा कटऑफनंतरची असल्यास ती पास होते; कटऑफच्या दिवशी किंवा त्यापूर्वीची असल्यास ती असत्यापित असते, कारण
खरी तारीख नंतरची आहे हे माहीत नसते. खालच्या मर्यादा फक्त तेव्हाच मान्य आहेत जेव्हा
नोंदीत असे म्हटले आहे की `cloud` आहे `public` आणि `fine_tuned` आहे `false`. अपवादात्मक जीवनचक्राचे
प्रकाशक पालन करतो की नाही, हा पुनरावलोकनकर्त्याचा निर्णय आहे;
साधनाचा नाही.

केवळ धोरणातील गणितावरून खालची मर्यादा ठरवू नका. प्रकाशित
निवृत्ती तारीख `gpt-5.2` आवृत्तीची `2025-12-11` 2027-06-08 आहे, म्हणजे
आवृत्तीच्या तारखेनंतर 18 महिन्यांनी येणाऱ्या तारखेच्या (2027-06-11)तीन दिवस आधी. त्यामुळे धोरणावरून काढलेली
तारीख प्रत्यक्ष तारखेपेक्षा नंतरची असू शकते. दस्तऐवजाने हमी दिली असेल तेव्हाच
खालची मर्यादा नोंदवा आणि पुराव्यात त्या दस्तऐवजाचे नाव द्या.

फक्त `GenerallyAvailable` (किंवा `GA`) पास होतात. Models API
`Stable`देखील नोंदवू शकते; पूर्वतपासणी त्याला असत्यापित मानते:
निवृत्ती वेळापत्रकात टप्प्याची खात्री करा आणि `GenerallyAvailable` पुराव्यासह नोंदवा.

### इनपुट

दोन JSON फाइल्स. मधील नमुना फाइल्स `fixtures/lifecycle/` प्रत्येक फील्ड दाखवतात.

इन्व्हेंटरी ही एक `samples` यादी असलेली ऑब्जेक्ट आहे (साधी यादी देखील चालते); प्रत्येक पाठवलेल्या नमुन्यासाठी एक
नोंद:

| फील्ड | अर्थ |
|---|---|
| `sample_path` | मॉडेल वापरणारी नोटबुक, स्क्रिप्ट किंवा धड्याची फाइल. |
| `publisher` | ऐच्छिक. मॉडेलचा प्रकाशक. |
| `model` | प्रदाता ज्या नावाने मॉडेल प्रकाशित करतो ते नाव. |
| `version` | पुनरावलोकन केलेली अचूक आवृत्ती. `latest`, `default`, `auto` आणि रिकामे मूल्य नाकारले जातात. |
| `location` | डिप्लॉयमेंटचा Azure प्रदेश. |
| `deployment_type` | डिप्लॉयमेंट SKU, उदाहरणार्थ `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` हे देखील स्वीकारले जाते). डिप्लॉयमेंट दुसऱ्या आवृत्तीकडे जाऊ शकणारे धोरण नाकारले जाते. |
| `resolved_version` | ऐच्छिक. डिप्लॉयमेंट सध्या देत असलेली आवृत्ती. यापेक्षा वेगळे मूल्य `version` बदललेले उपनाव म्हणून नाकारले जाते. |
| `dependencies` | ऐच्छिक. लपलेली अवलंबने; प्रत्येकात `role` आणि तेच संच फील्ड असतात, उदाहरणार्थ ग्रेडर मॉडेल. |

जीवनचक्र डेटा ही एक `records` यादी असलेली ऑब्जेक्ट आहे (साधी यादी देखील चालते)
आणि `authenticated`:

| फील्ड | अर्थ |
|---|---|
| `model`, `version`, `location`, `deployment_type` | नोंद ज्या संचाचे वर्णन करते तो संच. दुसऱ्या प्रदेश किंवा डिप्लॉयमेंट प्रकाराची नोंद यासाठी पुरावा नाही. |
| `cloud`, `fine_tuned` | खालची मर्यादा मान्य करण्यासाठी दोन्ही आवश्यक आहेत: `public` आणि `false`. |
| `stage` | `GenerallyAvailable` किंवा `GA` पास होतात. `Preview` आणि `Legacy` वगळले जातात; तसेच `Deprecating`, `Deprecated` आणि `Retired`. |
| `deprecation_date`, `retirement_date` | यांसारखी तारीख `2027-06-08` किंवा तारीख आणि वेळ. गहाळ किंवा अवैध मूल्य असत्यापित असते. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` जेव्हा तारीख केवळ खालची मर्यादा असते. |
| `deprecation_evidence`, `retirement_evidence` | प्रत्येक तारीख कुठून आली याचा मजकूर. आवश्यक. |
| `sources` | किमान एक स्रोत: दस्तऐवजीकरणाची लिंक किंवा चालवलेली कमांड. |
| `checked_utc` | डेटा वाचल्याची UTC तारीख. संदर्भ तारखेपेक्षा एका कॅलेंडर महिन्याहून जुनी तपासणी कालबाह्य असते. |
| `authenticated` | स्वतः घोषित केलेले: पूर्वतपासणी याची पडताळणी करू शकत नाही. `false` म्हणजे डेटा साइन इन न करता निर्यात केला होता; तो पुरावा नाही आणि रन NOT EXECUTED असतो. |

### चालवा

आउटपुट दर दिवशी सारखाच ठेवण्यासाठी `--reference-date` द्या
आजची UTC तारीख वापरण्यासाठी.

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

प्रतिगमन इन्व्हेंटरीमध्ये `gpt-5.2` आवृत्ती `2025-12-11`, `gpt-4o-mini`
आवृत्ती `2024-07-18` आणि अवमूल्यनाची तारीख फक्त
वेळापत्रकाच्या तळटीपेत असलेले Mistral मॉडेल आहे. त्या तारखेला तिन्ही नाकारले जातात:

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

साइन इन न करता निर्यात केलेला डेटा पुरावा नाही. रन NOT
EXECUTED असतो आणि कोणताही नेटवर्क कॉल करत नाही:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

तुमच्या स्वतःच्या नमुन्यांचे पुनरावलोकन करण्यासाठी, तीच कमांड तुमच्या फाइल्सकडे निर्देशित करा:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

रिकामी इन्व्हेंटरी, गहाळ किंवा वाचता न येणारी फाइल आणि नोंदी नसलेली जीवनचक्र फाइल
यांचाही परिणाम NOT EXECUTED असतो, कारण काहीही तपासले गेले नाही.

### निकाल वाचा

प्रत्येक नमुन्यासाठी JSON मधील `review_records` यादीत एक पुनरावलोकन नोंद मिळते. ती
पुल रिक्वेस्टमध्ये पेस्ट करा.

| पुनरावलोकन नोंदीतील फील्ड | JSON की |
|---|---|
| नमुना मार्ग | `sample_path` |
| मॉडेल आणि आवृत्ती | `model`, `version` आणि `resolved_version` |
| स्थान | `location` आणि `deployment_type` |
| टप्पा | `stage` |
| दोन्ही टप्प्यांसाठीचा पुरावा | `deprecation.evidence` आणि `retirement.evidence`, प्रत्येकी त्याच्या `date` आणि `basis` (`exact` किंवा `lower_bound`) |
| स्रोत | `sources` |
| UTC तपासणी तारीख | `checked_utc` |
| पुनरावलोकनकर्ता | `reviewer` |
| कटऑफ | `cutoff` |
| निर्णय | `decision`, `rejection_kind` आणि `reasons` |
| पुढील पुनरावलोकन | `next_review`: संदर्भ तारखेनंतर एक महिन्याने किंवा एखादा टप्पा कालमर्यादेत येणार असेल तर त्याआधी. फक्त स्वीकृत नमुन्यालाच ही तारीख असते. |

सर्वोच्च स्तरावरील की `network_calls` नेहमी `0`असते. हे स्थिर मूल्य आहे,
मोजमाप नाही: गार्ड चाचण्या तपासतात की दोन्ही साधने नेटवर्किंग मॉड्यूल आयात करत नाहीत
आणि रनमध्ये कोणताही सॉकेट उघडला जात नाही.

### फक्त वाचनातून डेटा गोळा करा

फक्त वाचनाचे स्रोत वापरा आणि त्यांची नावे `sources`:

- मध्ये द्या. मॉडेल निवृत्तीचे वेळापत्रक आणि Microsoft Learn वरील निवृत्ती धोरण:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  आणि
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- प्रादेशिक मॉडेल यादी (Models - List, API 2024-10-01), जी नोंदवते
  `lifecycleStatus` आणि `deprecation.inference`, निवृत्ती तारीख:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI क्वेरी `az cognitiveservices model list --location <region>`
  प्रादेशिक मॉडेल मेटाडेटा वाचते. या
  साधनासाठी तिच्या आउटपुटचे स्वरूप पडताळलेले नाही; त्यामुळे मूल्ये JSON मध्ये स्वतः कॉपी करा आणि
  स्रोत म्हणून कमांडचे नाव द्या.

Learn परवानगी संदर्भानुसार, मॉडेल यादी करण्यासाठी
`Microsoft.CognitiveServices/locations/models/read` आणि डिप्लॉयमेंट यादी करण्यासाठी
आवश्यक आहे `Microsoft.CognitiveServices/accounts/deployments/read`. अंगभूत
Reader भूमिकेकडे कंट्रोल प्लेनवर `*/read` परवानगी आहे, त्यामुळे ती दोन्हींसाठी पुरेशी आहे. ही माहिती
दस्तऐवजीकरणातून घेतली आहे; सदस्यतेवर कमांड चालवलेली नाही.

या फाइल्समध्ये की, टोकन, टेनंट किंवा सदस्यता आयडी अथवा एंडपॉइंट कधीही ठेवू नका.
चाचण्या या फोल्डरमधील फाइल्समध्ये GUID, Azure संसाधन मार्ग आणि
एंडपॉइंट होस्ट नावे, बेअरर टोकन, कीसारख्या स्ट्रिंग आणि वापरकर्ता-प्रोफाइल मार्ग शोधतात,
पण त्या तुमच्या स्वतःच्या फाइल्स तपासू शकत नाहीत.

### सामायिक डिप्लॉयमेंटचे प्रमाणीकरण करा (प्रशिक्षकांसाठी)

सामायिक डिप्लॉयमेंट म्हणजे वर्ग प्रोजेक्ट कनेक्शन किंवा गेटवेद्वारे वापरतो असे डिप्लॉयमेंट.
या पायऱ्यांमध्ये फक्त मेटाडेटा वाचला जातो:

1. डिप्लॉयमेंटचे मॉडेल नाव, आवृत्ती आणि प्रकाशक वाचा (`properties.model`),
   त्याचा SKU (`sku.name`) आणि त्याचा अपग्रेड पर्याय (`properties.versionUpgradeOption`).
   Deployments - List संदर्भ (API 2024-10-01) यांचे वर्णन करतो:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   डिप्लॉयमेंटची यादी करण्यासाठीचा Azure CLI आदेश येथे पडताळलेला नाही.
2. एक इन्व्हेंटरी नोंद लिहा. `deployment_type` हे SKU नाव आहे. ठेवा
   तुम्ही तपासलेली आवृत्ती `version` आणि डिप्लॉयमेंट सध्या देत असलेली आवृत्ती
   मध्ये `resolved_version`; विसंगती आढळल्यास नकार दिला जातो. अपग्रेड धोरण असे असणे आवश्यक आहे
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` आणि
   `OnceCurrentVersionExpired` डिप्लॉयमेंट दुसऱ्या आवृत्तीवर हलवू शकते, तसेच
   स्पष्ट आवृत्ती नसलेल्या डिप्लॉयमेंटला बदलू शकणारी डीफॉल्ट आवृत्ती मिळते.
3. लपलेल्या अवलंबित्वांची यादी करा (ग्रेडर, टूल मॉडेल, एजंट व्याख्या,
   राउटर) म्हणून `dependencies`.
4. प्रोजेक्ट कनेक्शन किंवा गेटवे मॉडेलच्या आधी असल्यास, तपासा
   दोन्ही टोके आणि प्रत्यक्ष बॅकएंड आवृत्ती. कनेक्शन कार्यरत असणे म्हणजे मॉडेलची
   मान्यता मिळाली असे नाही.
5. आवृत्ती, प्रदेश किंवा SKU बदलल्यानंतर,
   प्रदाता सूचना मिळाल्यानंतर आणि दर महिन्याला पूर्वतपासणी पुन्हा चालवा.

## Foundry Local पूर्वतपासणी

### यात काय तपासले जाते

तपासण्या या क्रमाने चालतात. Python आणि SDK पर्यावरणातून घेतले जातात,
कॅटलॉग तपासण्या जतन केलेल्या दोन कॅटलॉग फाइलमधून आणि प्रोब प्रत्यक्ष रनमधून घेतला जातो:

1. Python 3.11 ते 3.14 या पिन केलेल्या SDK च्या श्रेणीत आहे.
2. इंस्टॉल केलेला `foundry-local-sdk` पिन केलेल्या रिलीजशी तंतोतंत जुळतो.
3. उपनाव कॅटलॉगमध्ये आहे. त्याऐवजी दुसरे कोणतेही मॉडेल वापरले जात नाही.
4. उपनाव आणि त्याचा CPU प्रकार `Public` स्रोतामधून आलेले असून त्याला
   `apache-2.0` किंवा `MIT` परवाना आहे, आणि CPU प्रकारात डाउनलोडचा आकार नमूद आहे. हा
   आकार नोंदवला जातो, जेणेकरून कोणतेही डाउनलोड होण्यापूर्वी शिकणाऱ्याला तो दिसेल.
5. एजंटच्या धड्यासाठी कॅटलॉगमधील टूल-कॉलिंग फ्लॅग true असणे आवश्यक आहे. false फ्लॅग
   आणि कॅटलॉगमध्ये नोंद नसलेला फ्लॅग, दोन्ही अपात्र ठरवतात.
6. प्रोब यशस्वी होतो. मॉडेल काय करते यावरून ते स्वीकारले जाते, फ्लॅगवरून नाही: मॉडेल
   फ्लॅग true असल्याचे सांगू शकते, तरीही टूल राउंड ट्रिप अयशस्वी होऊ शकते. चॅटच्या धड्यासाठी
   लहान उत्तर आवश्यक आहे, तर एजंटच्या धड्यासाठी टूल राउंड ट्रिप आवश्यक आहे.

याशिवाय `--live` प्रोब होत नाही, त्यामुळे सर्वोत्तम निकाल NOT EXECUTED
(`probe_not_run`, किंवा `sdk_not_installed` SDK नसल्यास). फक्त यशस्वी
प्रोब ACCEPTED असतो. NOT EXECUTED कारणापेक्षा नकार नेहमीच वरचढ असतो आणि दोन्ही
नोंदवले जातात.

येथे उपनाव नसल्यास नकार दिला जातो. धड्यात, रनटाइमला कोडमध्ये उपनाव शोधा
आणि स्पष्ट संदेशासह पुढे जाणे टाळा; दुसरे मॉडेल कधीही वापरू नका.

### कॅटलॉग जतन करा

हे टूल Foundry Local CLI मधून जतन केलेल्या दोन फाइलमधून कॅटलॉग वाचते:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

त्या CLI च्या पहिल्या रनमध्ये Foundry Local सेवा सुरू होते आणि कार्यवाही प्रदाते
डाउनलोड होऊ शकतात. पूर्वतपासणी CLI चालवत नाही. Windows PowerShell 5.1
तुम्ही आउटपुट पुनर्निर्देशित केल्यास UTF-16 लिहिते `>`; टूल फक्त UTF-8 वाचते आणि अंदाज बांधण्याऐवजी
`catalog_unreadable` त्रुटी नोंदवते.

### ते चालवा

कॅटलॉग फ्लॅग false असलेल्या उपनावावर एजंटचा धडा:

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

तपासणीची तारीख म्हणजे UTC मधील आजची तारीख. या मशीनवर Foundry Local नाही, त्यामुळे
नकार NOT EXECUTED कारणाच्या शेजारी नोंदवला आहे. Foundry Local नसलेल्या मशीनवर
कॅटलॉगच्या सर्व तपासण्या उत्तीर्ण करणारे उपनाव NOT EXECUTED असते; याचा अर्थ
ते कधीही अपयश किंवा डाउनलोड नसते:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python आणि SDK

| Python | इंस्टॉल केलेला SDK | निकाल |
|---|---|---|
| 3.11 ते 3.14 | `foundry-local-sdk` 2.4.1 | कॅटलॉग तपासण्या पुढे सुरू ठेवा. |
| 3.11 ते 3.14 | इतर कोणतीही आवृत्ती | REJECTED, `sdk_outside_pin`. |
| 3.11 ते 3.14 | काहीही नाही | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 किंवा त्यापुढील, अथवा 3.11 पेक्षा कमी | काहीही | REJECTED, `python_version_unsupported`. |

धड्याच्या requirements मध्ये SDK अशी पिन करा:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 आणि 2.5.0 व्हीलमध्ये `Requires-Python: <3.15,>=3.11`घोषित केले आहे. हे नसल्यास
Python 3.15 वरील pip शांतपणे जुन्या 1.2.x मालिकेची आवृत्ती निवडते (1.2.4 आवृत्ती
आढळली) अयशस्वी होण्याऐवजी. हे असल्यास pip स्पष्टपणे अपयशी ठरते. कधीही चालवू नका
`pip install foundry-local`: ते नाव एका असंबंधित तृतीय-पक्षाच्या प्लेसहोल्डरचे आहे.
तुमच्या संस्थेने मान्यता दिलेल्या पॅकेज स्रोतावरून इंस्टॉल करा. पूर्वतपासणी
pip पेक्षा अधिक कठोर आहे `==`: प्री-रिलीज, पोस्ट-रिलीज किंवा स्थानिक आवृत्ती, जसे
`2.4.1+cpu` असते `sdk_outside_pin`.

पिन निवडताना नोंदवलेल्या स्मोक चाचण्यांमध्ये अधिकृत हवामान टूल
प्रवाहाने योग्य उत्तर दिल्याचे दिसले `qwen2.5-0.5b` SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
आणि 2.4.1 वर; SDK 2.5.0 ने ते नाकारले. पिन बदलण्यापूर्वी प्रत्यक्ष प्रोब चालवा
.

### प्रत्यक्ष प्रोब

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

यासह `--live` आणि कॅटलॉग फाइल नसल्यास, उपनाव आणि प्रकारांच्या याद्या
इंस्टॉल केलेल्या SDK मधून येतात. दोन्ही कॅटलॉग फाइल असल्यास, कॅटलॉग त्या फाइलमधून घेतला जातो आणि SDK
फक्त प्रोबसाठी वापरला जातो. `--cache-dir` SDK ला मॉडेल कॅशेकडे निर्देशित करते.

- प्रकार स्थानिक कॅशेमध्ये आधीपासून असणे आवश्यक आहे. कॅशेमध्ये नसलेला प्रकार
  वगळला जातो (NOT EXECUTED, `probe_skipped`) आणि कधीही डाउनलोड केला जात नाही.
- चॅटचा धडा 1 ते 40 शब्दांचे उत्तर मिळाल्यास उत्तीर्ण होतो.
- एजंटचा धडा केवळ-वाचन टूलसह राउंड ट्रिप उत्तीर्ण करतो,
  `lookup_course_topic`: मॉडेलने टूल कॉल करणे, योग्य नाव आणि
  वैध युक्तिवाद वापरणे आवश्यक आहे; लुकअपमध्ये विषय सापडला पाहिजे आणि अंतिम उत्तरात
  निकालाचा वापर केला पाहिजे.
- प्रोबमधील त्रुटी मजकूर 500 अक्षरांवर कापला जातो. त्यात स्थानिक पथ असू शकतात, त्यामुळे
  तो शेअर करण्यापूर्वी वाचा.
- पूर्वतपासणी मॉडेल किंवा
  कार्यवाही प्रदाते डाउनलोड करणारी, मॉडेल नोंदवणारी किंवा वेब सेवा सुरू करणारी SDK कार्ये कधीही कॉल करत नाही. कोडमध्ये यांपैकी एखादे नाव
  आढळल्यास चाचणी अयशस्वी होते.
- प्रत्यक्ष SDK विरुद्ध प्रत्यक्ष मार्ग चालवलेला नाही. या फाइलचा शेवट पाहा.

### स्थानिक मॉडेलचे जीवनचक्र

Foundry Local चे जीवनचक्र किंवा निवृत्ती धोरण सापडले नाही. पुल रिक्वेस्टमध्ये तारीख आणि तुम्ही तपासलेले स्रोत यांसह
"कोणतीही सूचना आढळली नाही" अशी नोंद करा आणि
प्रकाशनापूर्वी तसेच दर महिन्याला पुन्हा तपासा. पूर्वतपासणी हे तुमच्यासाठी करू शकत नाही.
ती फक्त उपनाव कॅटलॉगमधून काढले गेले आहे हे लक्षात आणून देऊ शकते (`alias_missing`).

नवीन `phi-3` उपनावामुळे ही चेतावणी जोडली जाते `older_family`: नवीन
नमुन्यांमध्ये अधिक नवीन कुटुंबाला प्राधान्य द्या. ही ताजेपणासाठीची पसंती आहे, निवृत्तीची सूचना नाही; चेतावणीमुळे
निकाल कधीही बदलत नाही.

## नियम आणि त्यांच्या चाचण्या

प्रत्येक नियम, NOT EXECUTED कारण आणि चेतावणीसाठी नावाची चाचणी आहे `test_` आणि त्याचा
कोड. मधील संरक्षक चाचणी `tests/test_guards.py` या तक्त्यांमध्ये आणि
कोडमध्ये विसंगती आढळल्यास अपयशी ठरते.

### जीवनचक्राचे नियम

| नियम | प्रकार | अर्थ | चाचणी |
|---|---|---|---|
| `inventory_incomplete` | पडताळणी न केलेले | नमुन्याचा मार्ग, मॉडेल, स्थान किंवा डिप्लॉयमेंट प्रकार उपलब्ध नाही. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | पडताळणी न केलेले | आवृत्ती रिकामी आहे किंवा ती latest, default अथवा auto आहे; तपासलेली अचूक आवृत्ती नाही. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | वगळलेले | डिप्लॉयमेंटमधून मिळणारी आवृत्ती तपासलेल्या आवृत्तीपेक्षा वेगळी आहे. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | वगळलेले | अपग्रेड धोरणामुळे डिप्लॉयमेंट दुसऱ्या आवृत्तीवर जाऊ शकते. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | पडताळणी न केलेले | अपग्रेड धोरणाची नोंद नाही. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | पडताळणी न केलेले | या मॉडेल आणि आवृत्तीसाठी जीवनचक्राची नोंद नाही. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | पडताळणी न केलेले | नोंदींमध्ये दुसऱ्या स्थानाचा समावेश आहे, त्यामुळे या स्थानासाठी कोणताही पुरावा नाही. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | पडताळणी न केलेले | नोंदींमध्ये दुसऱ्या डिप्लॉयमेंट प्रकाराचा समावेश आहे, त्यामुळे या प्रकारासाठी कोणताही पुरावा नाही. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | पडताळणी न केलेले | एकाच ट्युपलसाठीच्या दोन नोंदींमध्ये टप्पा किंवा तारखांबाबत मतभेद आहेत. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | वगळलेले | टप्पा preview आहे. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | वगळलेले | टप्पा legacy आहे. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | वगळलेले | टप्पा deprecating, deprecated किंवा retired आहे. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | पडताळणी न केलेले | टप्पा सर्वसाधारण उपलब्धतेचा नाही आणि पूर्वतपासणीला माहीत असलेला टप्पाही नाही (उदाहरणार्थ Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | पडताळणी न केलेले | नापसंतीची तारीख नाही किंवा ती वैध तारीख नाही. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | पडताळणी न केलेले | निवृत्तीची तारीख नाही किंवा ती वैध तारीख नाही. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | वगळलेले | नापसंतीची तारीख कटऑफच्या दिवशी किंवा त्यापूर्वीची आहे (तारीख खालची मर्यादा असल्यास पडताळणी न केलेले). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | वगळलेले | निवृत्तीची तारीख कटऑफच्या दिवशी किंवा त्यापूर्वीची आहे (तारीख खालची मर्यादा असल्यास पडताळणी न केलेले). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | पडताळणी न केलेले | खालची मर्यादा फक्त सार्वजनिक क्लाउडसाठी आणि फाइन-ट्यून न केलेल्या मॉडेलसाठीच वैध आहे. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | पडताळणी न केलेले | एखाद्या महत्त्वाच्या टप्प्याच्या तारखेचा स्रोत कुठला हे सांगणारा पुरावा मजकूर नाही. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | पडताळणी न केलेले | नोंदीत कोणताही स्रोत दिलेला नाही. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | पडताळणी न केलेले | UTC तपासणीची तारीख नाही, ती वैध तारीख नाही किंवा संदर्भ तारखेनंतरची आहे. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | पडताळणी न केलेले | संदर्भ तारखेच्या तुलनेत तपासणीला एका कॅलेंडर महिन्यापेक्षा अधिक काळ झाला आहे. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | अवलंबित्व असल्यास वगळलेले, अन्यथा पडताळणी न केलेले | लपलेले अवलंबित्व (ग्रेडर, टूल मॉडेल, एजंट व्याख्या, राउटर) त्याच नियमांनुसार अपयशी ठरले. | `LifecycleRuleTests.test_ineligible_dependency` |

### जीवनचक्र: NOT EXECUTED

| कारण | प्रकार | अर्थ | चाचणी |
|---|---|---|---|
| `no_inventory` | चालवलेले नाही | इन्व्हेंटरीमध्ये पाठवलेला नमुना नाही, त्यामुळे काहीही तपासले गेले नाही. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | चालवलेले नाही | जीवनचक्राच्या नोंदी नाहीत, त्यामुळे कोणताही पुरावा देता येत नाही. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | चालवलेले नाही | साइन इन न करता जीवनचक्र डेटा निर्यात केला होता; तो पुरावा नाही. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | चालवलेले नाही | डेटा फाइल गहाळ आहे, UTF-8 JSON नाही किंवा तिची रचना चुकीची आहे. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local चे नियम

| नियम | प्रकार | अर्थ | चाचणी |
|---|---|---|---|
| `python_version_unsupported` | नाकारलेले | Python ही पिन केलेल्या SDK च्या 3.11 ते 3.14 या श्रेणीबाहेर आहे. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | नाकारलेले | इंस्टॉल केलेले foundry-local-sdk पिन केलेल्या रिलीजशी तंतोतंत जुळत नाही. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | नाकारलेले | उपनाव कॅटलॉगमध्ये नाही. त्याऐवजी दुसरे कोणतेही मॉडेल वापरले जात नाही. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | नाकारलेले | उपनावाची नोंद किंवा त्याचा CPU प्रकार Public स्रोतामधून आलेला नाही. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | नाकारलेले | परवाना नाही किंवा तो apache-2.0 अथवा MIT नाही. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | नाकारलेले | उपनावासाठी CPU प्रकार नाही. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | नाकारलेले | CPU प्रकारात डाउनलोडचा आकार नमूद केलेला नाही. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | नाकारले | एजंट धड्यासाठी tool calling आवश्यक आहे आणि catalog flag false आहे. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | नाकारले | एजंट धड्यासाठी tool calling आवश्यक आहे आणि catalog मध्ये flag नाही. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | नाकारले | चाचणी चालवली गेली आणि flag काहीही सांगत असला तरी मॉडेल त्यात उत्तीर्ण झाले नाही. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: चालवले नाही

| कारण | प्रकार | याचा अर्थ | चाचणी |
|---|---|---|---|
| `sdk_not_installed` | चालवले नाही | foundry-local-sdk स्थापित नाही, त्यामुळे येथे Foundry Local उपलब्ध नाही. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | चालवले नाही | catalog डेटा दिलेला नाही. दोन्ही catalog फाइल द्या किंवा --live वापरा. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | चालवले नाही | catalog फाइल गहाळ आहे, UTF-8 JSON नाही किंवा तिचा आकार चुकीचा आहे. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | चालवले नाही | live probe ची विनंती केलेली नाही. variant cache केलेला असताना --live द्या. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | चालवले नाही | variant स्थानिक model cache मध्ये नाही; ही पूर्वतपासणी कधीही डाउनलोड करत नाही. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | चालवले नाही | live runtime उघडता आले नाही. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: इशारे

| इशारा | प्रकार | याचा अर्थ | चाचणी |
|---|---|---|---|
| `older_family` | इशारा | phi-3 family जुनी आहे; नवीन नमुन्यांसाठी अधिक नवीन family वापरणे श्रेयस्कर आहे. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | इशारा | probe पूर्ण झाली, पण SDK बंद करताना त्रुटी आली. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## इतर प्रकरणे आणि त्यांच्या चाचण्या

| प्रकरण | चाचणी |
|---|---|
| दोन्ही milestones नंतरच्या तारखांना असलेला पुराव्याने सिद्ध पात्र tuple स्वीकारला जातो | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| cutoff च्या तारखेला असलेला milestone नाकारला जातो | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| cutoff नंतर एक दिवसाची lower bound स्वीकारली जाते | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| window मध्ये येणाऱ्या कोणत्याही milestone मुळे नमुना नाकारला जातो | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| cutoff महिन्याच्या अखेरच्या दिवसापर्यंत मर्यादित होतो | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` आवृत्ती 2025-12-11, निवृत्ती 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` आवृत्ती 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| फक्त तळटीपेत दिसणारी अवमूल्यनाची सूचना | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| प्रत्येक नकार चाचणी स्वतःचा नियम लागू करते | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| आधीच अवमूल्यित असलेला grader नमुना नाकारतो | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| प्रमाणीकरण न केलेली निर्यात चालवली जात नाही | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| प्रत्येक lifecycle परिणामात नेटवर्क कॉलची संख्या शून्य असल्याचे कळवले जाते | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| chat धडा फक्त probe उत्तीर्ण झाल्यानंतर स्वीकारला जातो | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| agent धडा फक्त tool round trip उत्तीर्ण झाल्यानंतर स्वीकारला जातो | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Foundry Local नसलेल्या मशीनवर काहीही चालवले जात नाही आणि काहीही उघडले जात नाही | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| live run cache न केलेल्या variant ला हात लावत नाही | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## चाचणीसाठीचे नमुने

सर्व चाचणी नमुने एका सह ऑफलाइन JSON स्वरूपात आहेत `description`. त्यांपैकी कोणत्याहीमध्ये tenant,
subscription, deployment नाव, key किंवा endpoint नाही.

| चाचणी नमुना | सामग्री |
|---|---|
| `lifecycle/records.json` | Lifecycle नोंदी. या `gpt-5.2`, `gpt-4o-mini` आणि `mistral-document-ai-2512` नोंदींमध्ये 2026-12-11 रोजी प्रादेशिक model सूची आणि निवृत्ती वेळापत्रकातून वाचलेली मूल्ये आहेत (ही `gpt-5.2` अवमूल्यनाची सूचना lower bound आहे). प्रत्येक `example-*` नोंद SYNTHETIC आहे. |
| `lifecycle/records_unauthenticated.json` | साइन इन न करता निर्यात करण्याचा प्रयत्न. |
| `lifecycle/inventory_eligible.json` | 2026-12-11 रोजी स्वीकारले गेलेले SYNTHETIC नमुने. |
| `lifecycle/inventory_regression.json` | तीन regression नमुने; 2026-12-11 रोजी तिन्ही नाकारले गेले. |
| `lifecycle/inventory_rejections.json` | प्रत्येक एक नियम लागू करणारे SYNTHETIC नमुने. |
| `lifecycle/inventory_empty.json` | नमुने नाहीत: चालवले नाही. |
| `foundry_local/aliases.json` | रचना `foundry model list -o json`: वास्तविक निर्यातीतून कॉपी केलेल्या नऊ नोंदी आणि तीन SYNTHETIC `example-*` source, licence आणि size नियमांसाठीच्या नोंदी. |
| `foundry_local/variants.json` | रचना `foundry model list --variants -o json`, वास्तविक आणि SYNTHETIC नमुन्यांचे तेच विभाजन. |
| `foundry_local/environments.json` | Python आणि SDK च्या नामनिर्दिष्ट जोड्या, ज्यात Python 3.15 आणि 2.5.0 व 1.2.4 SDK समाविष्ट आहेत. ही वर्णने आहेत, वास्तविक interpreters नाहीत. |
| `foundry_local/probe_results.json` | चाचणीसाठी दुहेरी म्हणून वापरलेले probe परिणाम. दोन अपयश SDK 2.5.0 मधून नोंदवले आहेत; उत्तीर्ण आणि cache नसलेल्या रचना तयार केलेल्या आहेत. |

यादींमधील मार्ग हे केवळ placeholders आहेत; या repository मधील फाइल नाहीत.
वास्तविक नोंदींमधील तारखा 2026-12-11 रोजी वाचल्या होत्या आणि त्या कालबाह्य होतील: निर्णयासाठी त्यांवर अवलंबून राहण्यापूर्वी स्रोतांमधून
त्या पुन्हा अद्ययावत करा.

## कशाची पडताळणी झाली नाही

- वास्तविक SDK वर live Foundry Local probe चालवलेली नाही. चाचण्या
  त्याची चाचणी फक्त बनावट SDK द्वारे करतात (`tests/_fake_sdk.py`).
- SDK सुरू केल्याने किंवा त्याचा catalog सूचीबद्ध केल्याने
  नेटवर्क विनंत्या होतात का याची पडताळणी झालेली नाही. असे गृहीत धरा की `--live` नेटवर्क वापरले जाऊ शकते.
- SDK catalog चे `Public` source शी नकाशीकरण कसे होते याची पडताळणी झालेली नाही. एका
  नोंदवलेल्या run मध्ये CLI ने 53 aliases दाखवले असताना SDK ने 52 aliases दाखवले, पण
  `deepseek-r1-1.5b`नाही. live catalog त्या alias ला `alias_missing` आणि
  CLI export ला `no_cpu_variant`असे दाखवतो. दोन्ही नाकारतात.
- चे output आकार `az cognitiveservices model list` आणि deployments सूचीबद्ध करणाऱ्या command चे
  पडताळलेले नाहीत.
- नोंदवलेली अपयशे pinned 2.4.1 ऐवजी SDK 2.5.0 वापरतात. 2.4.1 वर
  `lookup_course_topic` probe चालवलेली नाही.
- प्रत्येक alias साठी एक CPU variant गृहीत धरले आहे: सूचीतील पहिला.
- offset नसलेली तारीख आणि वेळ UTC म्हणून वाचली जाते.
- guard चाचण्या या इशारा देणाऱ्या चाचण्या आहेत, पुरावे नाहीत. त्या imports आणि नावे तपासतात आणि
  कोणताही code path नेटवर्कपर्यंत पोहोचत नाही हे दाखवू शकत नाहीत.
- चाचण्या फक्त Windows वर, Python 3.10 ते 3.15.2 मध्ये चालवल्या. Python 3.15 साठी Foundry Local पूर्वतपासणीचे
  प्रकरण वर्णन केलेल्या वातावरणात तपासले आहे,
  प्रत्यक्ष 3.15 interpreter वरील SDK वापरून नाही, कारण pinned SDK
  3.15 ला समर्थन देत नाही.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->