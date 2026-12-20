# मोडेल पूर्व-जाँचहरू

योगदानकर्तालाई मिति उल्लेख गरिएको प्रमाणसहित देखाउन मद्दत गर्ने दुईवटा साना जाँचहरू कि
मोडेल पाठमा प्रयोग गर्न सकिन्छ। मोडेलमा निर्भर नमुना मर्ज वा प्रकाशित हुनुअघि एउटा चलाउनुहोस्
र यसको नतिजा पुल अनुरोधसँगै राख्नुहोस्।

| उपकरण | यसले कुन प्रश्नको जवाफ दिन्छ | फाइल |
|---|---|---|
| जीवनचक्र पूर्व-जाँच | यो क्लाउड मोडेल समीक्षा मितिपछि ठीक छ क्यालेन्डर महिनासम्म, यही संस्करण, क्षेत्र र डिप्लोयमेन्ट प्रकारमा उपलब्ध रहन्छ? | `lifecycle_preflight.py` |
| Foundry Local पूर्व-जाँच | पिन गरिएको SDK भएको मेसिनमा पाठमा यो Foundry Local उपनाम प्रयोग गर्न मिल्छ? | `foundry_local_preflight.py` |

दुवै उपकरणले Python को मानक लाइब्रेरी मात्र प्रयोग गर्छन्। प्रत्येक साधारण
फङ्सनहरूको समूह हो, जसले सन्दर्भ मिति र डेटा लिएर कारणसहितको निर्णय फर्काउँछ
र साथै एउटा पातलो कमान्ड लाइन पनि छ। जीवनचक्र पूर्व-जाँचले तपाईंले दिएको दुई JSON फाइल पढ्छ
र नेटवर्क कल गर्दैन। Foundry Local पूर्व-जाँचले
सुरक्षित गरिएका क्याटलग फाइलहरू पढ्छ; वैकल्पिक `--live` प्रोबले मात्र जडान गरिएको SDK प्रयोग गर्छ।
दुवै उपकरणले मोडेल डाउनलोड गर्दैनन् वा Foundry Local सेवा सुरु गर्दैनन्।

| निकास कोड | निर्णय | अर्थ |
|---|---|---|
| 0 | स्वीकृत | हरेक वस्तुले हरेक नियम पार गर्‍यो। |
| 1 | अस्वीकृत | कम्तीमा एउटा नियमले कुनै वस्तु अस्वीकार गर्‍यो। |
| 2 | कार्यान्वयन भएन | केही पनि प्रमाणित भएन: डेटा, उपकरण वा साइन-इन थिएन। यो असफलता होइन र स्वीकृति पनि होइन। पार्स गर्न नसकिने कमान्ड लाइनले पनि 2 सहित निकास गर्छ। |

प्रत्येक उपकरणले आफ्नो JSON नतिजा stdout मा र छोटो सारांश stderr मा छाप्छ।
PowerShell मा निकास कोड यहाँबाट पढ्नुहोस् `$LASTEXITCODE`. `--output PATH` लेख्छ
UTF-8 फाइलमा JSON पनि।

स्वीकृत नतिजा मितिसहितको अभिलेख हो, प्रत्याभूति होइन। प्रदायकहरूले
आकस्मिक सेवा-निवृत्तिसहित तालिका परिवर्तन गर्न सक्छन्। पूर्व-जाँच फेरि चलाउनुहोस्
मर्ज गर्नुअघि र प्रकाशन गर्नुअघि, त्यसपछि मासिक रूपमा, अनि जीवनचक्र सूचना आएपछि तुरुन्तै
। यहाँ जानाजानी “सुरक्षित” मोडेलहरूको सूची राखिएको छैन:
प्रमाण भनेको निर्णय हो। पूर्व-जाँचहरूले क्लाउड डिप्लोयमेन्टका अनुमति, कोटा,
जडान वा उपकरण समर्थन जाँच्दैनन्।

## परीक्षणहरू चलाउनुहोस्

रिपोजिटरीको मूल फोल्डरबाट:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

परीक्षणहरूलाई नेटवर्क, Azure सदस्यता वा Foundry Local चाहिँदैन। तिनले
भित्रका फाइलहरू `fixtures/` र परीक्षणका नक्कली वस्तुहरू प्रयोग गर्छन्, अनि पूर्व-जाँचले
नेटवर्क जडान खोल्यो भने असफल हुन्छन्। Python 3.10, 3.11, 3.12, 3.13, 3.14 र 3.15.2 मा सफल हुन्छन्
(2026-12-12 मा Windows मा मात्र चलाइयो)। केही परीक्षणले अस्थायी `scratch-*`
फोल्डरहरू परीक्षण फाइलहरूको छेउमा लेख्छन् र तिनलाई हटाउँछन्; बीचमै रोकिएको
चलाइपछि बाँकी रहेका कुनै पनि फोल्डर मेटाउनुहोस्।

## जीवनचक्र पूर्व-जाँच

### यसले के निर्णय गर्छ

प्रकाशित गरिने हरेक नमुनाका लागि पूर्व-जाँचले मोडेल, ठ्याक्कै संस्करण,
स्थान, डिप्लोयमेन्ट प्रकार र अपग्रेड नीतिको ट्युपल लिएर त्यसलाई जीवनचक्र
अभिलेखसँग जाँच्छ। लुकेका निर्भरताहरू— (ग्रेडर, उपकरण मोडेल, एजेन्ट परिभाषा वा
राउटर—) ले पनि उही नियम पाउँछन्, र असफल हुने कुनै निर्भरताले नमुना अस्वीकार गराउँछ।
डिप्लोयमेन्टको नाम वा वातावरण चर मोडेलको पहिचान होइन: त्यो केमा रूपान्तरण हुन्छ
त्यो लेख्नुहोस्।

कटअफ भनेको सन्दर्भ मितिमा छ क्यालेन्डर महिना थपेर महिनाको अन्तिम दिनमा सीमित गरिएको मिति हो:
2026-12-11 ले 2027-06-11 दिन्छ र 2026-08-31 ले 2027-02-28 दिन्छ। कुनै
नमुना तब मात्र स्वीकृत हुन्छ जब अवमूल्यन र सेवा-निवृत्ति दुवै मिति
कटअफभन्दा कडाइका साथ पछिका हुन्छन्। कटअफकै दिनको माइलस्टोन अस्वीकृत हुन्छ। सेवा-निवृत्तिपछि
मोडेलमा गरिएका अनुरोधहरूले फर्काउँछन् `410 Gone`.

उपकरणले सुरक्षित पक्ष लिन्छ। अस्वीकृतिका दुई प्रकार छन्:

| प्रकार | कहिले | योगदानकर्ताले के गर्न सक्छ |
|---|---|---|
| बहिष्कृत | प्रमाणले मोडेल उपयुक्त छैन भन्छ: प्रिभ्यु, लेगेसी, अवमूल्यन हुँदै गरेको, अवमूल्यित वा सेवा-निवृत्त चरण; समयसीमाभित्र पर्ने माइलस्टोन; वा अर्को संस्करणमा पुग्न सक्ने अपग्रेड नीति वा डिप्लोयमेन्ट। | अर्को मोडेल छान्नुहोस्। |
| अपुष्ट | प्रमाण हराएको, पुरानो, विरोधाभासी वा अर्को क्षेत्र, डिप्लोयमेन्ट प्रकार अथवा संस्करणसँग सम्बन्धित छ; वा मिति केवल तल्लो सीमा हो र कटअफभन्दा पछिको छैन। | प्रमाण सच्याउनुहोस्, वा केवल स्थानीय अभ्यास उपलब्ध गराउनुहोस्। |

### तल्लो सीमाहरू र चरणहरू

अभिलेखले मितिलाई तल्लो सीमा भनेर चिनाउन सक्छ, जसको अर्थ “यसअघि होइन” हो। पछिको
तल्लो सीमा कटअफभन्दा पछिको भए पार हुन्छ; कटअफकै दिन वा त्यसअघिको भए अपुष्ट हुन्छ, किनकि
वास्तविक मिति पछिको हो भन्ने थाहा हुँदैन। तल्लो सीमा त्यतिबेला मात्र मान्य हुन्छ जब
अभिलेखले भन्छ `cloud` हो `public` र `fine_tuned` हो `false`। कुनै
प्रकाशकले अपवादस्वरूप जीवनचक्र पालना गर्छ कि गर्दैन भन्ने निर्णय समीक्षकको हो,
उपकरणको होइन।

नीतिको गणनाबाट मात्र तल्लो सीमा ननिकाल्नुहोस्। प्रकाशित
को सेवा-निवृत्ति मिति `gpt-5.2` संस्करणको `2025-12-11` 2027-06-08 हो, जुन
संस्करणको मितिमा 18 महिना थपेको मितिभन्दा तीन दिनअघि हो (2027-06-11); त्यसैले नीतिका आधारमा
गणना गरिएको मिति वास्तविक मितिभन्दा पछिको हुन सक्छ। तल्लो सीमा त्यस्तो अवस्थामा मात्र अभिलेख गर्नुहोस् जहाँ
कुनै दस्तावेजले यसको प्रत्याभूति दिन्छ, र प्रमाणमा त्यो दस्तावेजको नाम उल्लेख गर्नुहोस्।

केवल `GenerallyAvailable` (वा `GA`) मात्र पार हुन्छ। Models API ले
`Stable`पनि दिन सक्छ, जसलाई पूर्व-जाँचले अपुष्ट मान्छ: सेवा-निवृत्ति तालिकामा चरण पुष्टि गर्नुहोस् र
अभिलेख गर्नुहोस् `GenerallyAvailable` प्रमाणसँगै।

### इनपुटहरू

दुई JSON फाइलहरू। भण्डारमा रहेका नमुना फाइलहरूले `fixtures/lifecycle/` हरेक फिल्ड देखाउँछन्।

सूची भनेको `samples` सूची भएको वस्तु हो (साधारण सूची पनि चल्छ); प्रत्येक
प्रविष्टि प्रकाशित गरिने एउटा नमुनाका लागि:

| फिल्ड | अर्थ |
|---|---|
| `sample_path` | मोडेल प्रयोग गर्ने नोटबुक, स्क्रिप्ट वा पाठ फाइल। |
| `publisher` | वैकल्पिक। मोडेलको प्रकाशक। |
| `model` | प्रदायकले प्रकाशित गरेको मोडेलको नाम। |
| `version` | समीक्षा गरिएको ठ्याक्कै संस्करण। `latest`, `default`, `auto` र खाली मान अस्वीकार गरिन्छ। |
| `location` | डिप्लोयमेन्टको Azure क्षेत्र। |
| `deployment_type` | डिप्लोयमेन्ट SKU, उदाहरणका लागि `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` पनि स्वीकार गरिन्छ). डिप्लोयमेन्टलाई अर्को संस्करणमा लैजान सक्ने नीति अस्वीकार गरिन्छ। |
| `resolved_version` | वैकल्पिक। डिप्लोयमेन्टले अहिले उपलब्ध गराइरहेको संस्करण। `version` भन्दा फरक मानलाई सरेको उपनामका रूपमा अस्वीकार गरिन्छ। |
| `dependencies` | वैकल्पिक। लुकेका निर्भरताहरू, प्रत्येकमा `role` र ग्रेडर मोडेलजस्ता उही ट्युपल फिल्डहरू हुन्छन्। |

जीवनचक्र डेटा भनेको `records` सूची भएको वस्तु हो (साधारण सूची पनि चल्छ)
र `authenticated`:

| फिल्ड | अर्थ |
|---|---|
| `model`, `version`, `location`, `deployment_type` | अभिलेखले वर्णन गर्ने ट्युपल। अर्को क्षेत्र वा डिप्लोयमेन्ट प्रकारको अभिलेख यसका लागि प्रमाण होइन। |
| `cloud`, `fine_tuned` | तल्लो सीमा मान्य गर्न दुवै आवश्यक छन्: `public` र `false`. |
| `stage` | `GenerallyAvailable` वा `GA` पार हुन्छ। `Preview` र `Legacy` लाई बहिष्कृत गरिन्छ, साथै `Deprecating`, `Deprecated` र `Retired`. |
| `deprecation_date`, `retirement_date` | जस्तो मिति `2027-06-08` वा मिति र समय। हराएको वा अमान्य मान अपुष्ट हुन्छ। |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` मिति तल्लो सीमा मात्र हुँदा। |
| `deprecation_evidence`, `retirement_evidence` | हरेक मिति कहाँबाट आयो भन्ने पाठ। आवश्यक। |
| `sources` | कम्तीमा एउटा स्रोत: दस्तावेजको लिङ्क वा चलाइएको कमान्ड। |
| `checked_utc` | डेटा पढिएको UTC मिति। सन्दर्भ मितिभन्दा एक क्यालेन्डर महिनाभन्दा बढी पुरानो जाँचलाई बासी मानिन्छ। |
| `authenticated` | स्वघोषित: पूर्व-जाँचले यसको पुष्टि गर्न सक्दैन। `false` को अर्थ डेटा साइन इन नगरी निर्यात गरिएको हो; यो प्रमाण होइन र कार्यान्वयन भएन। |

### यसलाई चलाउनुहोस्

आउटपुट हरेक दिन उस्तै राख्न `--reference-date` दिनुहोस्; छोडेमा
आजको UTC मिति प्रयोग हुन्छ।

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

प्रतिगमन सूचीमा `gpt-5.2` संस्करण `2025-12-11`, `gpt-4o-mini`
संस्करण `2024-07-18` र एउटा Mistral मोडेल छन्, जसको अवमूल्यन केवल
तालिकाको पादटिप्पणीमा छ। त्यो मितिमा तीनैवटा अस्वीकृत हुन्छन्:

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

साइन इन नगरी निर्यात गरिएको डेटा प्रमाण होइन। कार्यान्वयन भएन र
कुनै नेटवर्क कल गर्दैन:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

आफ्नै नमुनाहरू समीक्षा गर्न यही कमान्ड आफ्नै फाइलहरूमा चलाउनुहोस्:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

खाली सूची, हराएको वा पढ्न नसकिने फाइल, र अभिलेख नभएको जीवनचक्र फाइललाई पनि
कार्यान्वयन भएन मानिन्छ, किनकि केही पनि जाँचिएको थिएन।

### नतिजा पढ्नुहोस्

प्रत्येक नमुनाले JSON को सूचीमा एउटा समीक्षा अभिलेख पाउँछ `review_records` । त्यो अभिलेख
पुल अनुरोधमा टाँस्नुहोस्।

| समीक्षा अभिलेखको फिल्ड | JSON कुञ्जी |
|---|---|
| नमुना पथ | `sample_path` |
| मोडेल र संस्करण | `model`, `version` र `resolved_version` |
| स्थान | `location` र `deployment_type` |
| चरण | `stage` |
| दुवै माइलस्टोनका प्रमाण | `deprecation.evidence` र `retirement.evidence`, प्रत्येकको आफ्नै `date` र `basis` (`exact` वा `lower_bound`) |
| स्रोतहरू | `sources` |
| UTC जाँच मिति | `checked_utc` |
| समीक्षक | `reviewer` |
| कटअफ | `cutoff` |
| निर्णय | `decision`, `rejection_kind` र `reasons` |
| अर्को समीक्षा | `next_review`: सन्दर्भ मितिपछि एक महिनामा, वा माइलस्टोन समयसीमाभित्र प्रवेश गर्न लाग्दा त्यसभन्दा अघि। स्वीकृत नमुनाको मात्र यस्तो मिति हुन्छ। |

शीर्ष-स्तरको कुञ्जी `network_calls` सधैँ `0`हुन्छ। यो स्थिर मान हो,
मापन होइन: सुरक्षा परीक्षणहरूले कुनै पनि उपकरणले नेटवर्किङ मोड्युल आयात नगरेको
र कुनै पनि चलाइले सकेट नखोलेको जाँच्छन्।

### डेटा पढेर सङ्कलन गर्नुहोस्

केवल-पढ्ने स्रोतहरू प्रयोग गर्नुहोस् र तिनलाई `sources`:

- मा उल्लेख गर्नुहोस्। Microsoft Learn मा रहेको मोडेल सेवा-निवृत्ति तालिका र सेवा-निवृत्ति नीति:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  र
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- क्षेत्रीय मोडेल सूची (Models - List, API 2024-10-01), जसले रिपोर्ट गर्छ
  `lifecycleStatus` र `deprecation.inference`, सेवा-निवृत्ति मिति:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI को क्वेरी `az cognitiveservices model list --location <region>`
  ले क्षेत्रीय मोडेल मेटाडेटा पढ्छ। यो उपकरणका लागि यसको आउटपुटको स्वरूप
  प्रमाणित गरिएको छैन, त्यसैले मानहरू हातैले JSON मा प्रतिलिपि गर्नुहोस् र कमान्डलाई
  स्रोतका रूपमा उल्लेख गर्नुहोस्।

Learn को अनुमति सन्दर्भअनुसार, मोडेल सूचीबद्ध गर्न
`Microsoft.CognitiveServices/locations/models/read` र डिप्लोयमेन्ट सूचीबद्ध गर्न
आवश्यक हुन्छ `Microsoft.CognitiveServices/accounts/deployments/read`. अन्तर्निर्मित
Reader भूमिकामा `*/read` नियन्त्रण तहमा छ, त्यसैले यसले दुवै काम समेट्छ। यो जानकारी
दस्तावेजबाट आएको हो; सदस्यतामा चलाएर जाँचिएको थिएन।

यी फाइलहरूमा कुञ्जी, टोकन, टेनेन्ट वा सदस्यता ID, अथवा एन्डपोइन्ट नराख्नुहोस्।
परीक्षणहरूले यस फोल्डरका फाइलहरूमा GUID, Azure स्रोत पथ र
एन्डपोइन्ट होस्टनाम, bearer टोकन, कुञ्जीजस्ता स्ट्रिङ र प्रयोगकर्ता-प्रोफाइल पथ खोज्छन्,
तर तपाईंका आफ्नै फाइलहरू जाँच्न सक्दैनन्।

### साझा डिप्लोयमेन्ट प्रमाणीकरण गर्नुहोस् (प्रशिक्षकहरू)

साझा डिप्लोयमेन्ट भनेको कक्षाले प्रोजेक्ट जडान वा गेटवेमार्फत पहुँच गर्ने डिप्लोयमेन्ट हो।
यी चरणहरूले मेटाडेटा मात्र पढ्छन्:

1. डिप्लोयमेन्टको मोडेलको नाम, संस्करण र प्रकाशक पढ्नुहोस् (`properties.model`),
   यसको SKU (`sku.name`) र यसको अपग्रेड विकल्प (`properties.versionUpgradeOption`).
   Deployments - List सन्दर्भ (API 2024-10-01) मा यी कुराहरू वर्णन गरिएका छन्:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   डिप्लोयमेन्टहरूको सूची बनाउने Azure CLI आदेश यहाँ प्रमाणित गरिएको थिएन।
2. एउटा इन्भेन्टरी प्रविष्टि लेख्नुहोस्। `deployment_type` SKU नाम हो।
   तपाईंले समीक्षा गरेको संस्करण `version` र डिप्लोयमेन्टले अहिले उपलब्ध गराउने संस्करण
   मा राख्नुहोस् `resolved_version`; नमिलेमा अस्वीकार गरिन्छ। अपग्रेड नीति
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` हुनुपर्छ
   `OnceCurrentVersionExpired` डिप्लोयमेन्टलाई अर्को संस्करणमा लैजान सक्छ, र
   स्पष्ट संस्करण नभएको डिप्लोयमेन्टले परिवर्तन हुन सक्ने पूर्वनिर्धारित संस्करण पाउँछ।
3. लुकेका निर्भरताहरू सूचीबद्ध गर्नुहोस् (ग्रेडरहरू, उपकरण मोडेलहरू, एजेन्ट परिभाषाहरू,
   राउटरहरू) लाई `dependencies`.
4. मोडेलको अगाडि प्रोजेक्ट जडान वा गेटवे राखिएको बेला जाँच्नुहोस्
   दुवै छेउ र वास्तविक ब्याकएन्ड संस्करण। जडानले काम गर्नु भनेको मोडेल स्वीकृत
   भएको भन्ने होइन।
5. संस्करण, क्षेत्र वा SKU परिवर्तन गरेपछि, प्रदायकको
   सूचना आएपछि र मासिक रूपमा प्रिफ्लाइट फेरि चलाउनुहोस्।

## Foundry Local प्रिफ्लाइट

### यसले के जाँच्छ

जाँचहरू यो क्रममा चल्छन्। Python र SDK वातावरणबाट आउँछन्,
каталогийн шалгалтууд хадгалिएका хоёр каталोगийн файлаас आउँछन्, проб भने प्रत्यक्ष रनबाट आउँछ:

1. Python 3.11 देखि 3.14 सम्म हुनुपर्छ, जुन पिन गरिएको SDK को दायरा हो।
2. स्थापित `foundry-local-sdk` पिन गरिएको संस्करणसँग ठ्याक्कै मेल खान्छ।
3. एलियास क्याटलगमा छ। अर्को कुनै मोडेल प्रतिस्थापन गरिँदैन।
4. एलियास र यसको CPU भेरियन्ट `Public` स्रोतबाट आउनुपर्छ, जसमा
   `apache-2.0` वा `MIT` लाइसेन्स छ, र CPU भेरियन्टमा डाउनलोड आकार उल्लेख छ।
   आकार देखाइन्छ, ताकि डाउनलोडअघि नै विद्यार्थीले त्यो देख्न सकोस्।
5. एजेन्ट पाठमा क्याटलगको tool-calling फ्ल्याग true हुनुपर्छ। false फ्ल्याग
   र क्याटलगले नजनाएको फ्ल्याग—दुवै अयोग्य ठहरिन्छन्।
6. प्रोब पास हुन्छ। मोडेललाई फ्ल्यागले होइन, त्यसले गर्ने कामले भर्ना गरिन्छ: मोडेलले
   फ्ल्याग true भएको जनाए पनि उपकरणसँगको राउन्ड ट्रिप असफल हुन सक्छ। च्याट पाठमा
   छोटो जवाफ चाहिन्छ भने एजेन्ट पाठमा उपकरणसँगको राउन्ड ट्रिप चाहिन्छ।

बिना `--live` प्रोब हुँदैन, त्यसैले उत्कृष्ट नतिजा NOT EXECUTED हुन्छ
(`probe_not_run`, वा `sdk_not_installed` SDK नभएको अवस्थामा)। पास भएको
प्रोब मात्र ACCEPTED हुन्छ। अस्वीकारको कारणले सधैँ NOT EXECUTED कारणलाई प्राथमिकता दिन्छ, र दुवै
सूचीबद्ध गरिन्छन्।

यहाँ एलियास नभेटिनु अस्वीकारको कारण हो। पाठमा रनटाइममा कोडमार्फत एलियास समाधान गर्नुहोस्
र स्पष्ट सन्देशसहित छोड्नुहोस्; अर्को मोडेल कहिल्यै प्रतिस्थापन नगर्नुहोस्।

### क्याटलग सुरक्षित गर्नुहोस्

यो उपकरणले Foundry Local CLI बाट सुरक्षित गरिएका दुई फाइलबाट क्याटलग पढ्छ:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

त्यो CLI पहिलो पटक चलाउँदा Foundry Local सेवा सुरु हुन्छ र कार्यान्वयन प्रदायकहरू
डाउनलोड हुन सक्छन्। प्रिफ्लाइटले CLI कहिल्यै चलाउँदैन। Windows PowerShell 5.1 ले
पुनर्निर्देशन गर्दा UTF-16 लेख्छ `>`; उपकरणले UTF-8 मात्र पढ्छ र अड्कल गर्नुको सट्टा
`catalog_unreadable` रिपोर्ट गर्छ।

### यसलाई चलाउनुहोस्

क्याटलग फ्ल्याग false भएको एलियासमा एजेन्ट पाठ:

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

जाँच गरिएको मिति आजको UTC मिति हो। यो मेसिनमा Foundry Local छैन, त्यसैले
अस्वीकृति NOT EXECUTED कारणसँगै सूचीबद्ध हुन्छ। Foundry Local नभएको मेसिनमा
सबै क्याटलग जाँच पास गर्ने एलियासको नतिजा NOT EXECUTED हुन्छ, जुन
कहिल्यै असफलता वा डाउनलोड होइन:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python र SDK

| Python | स्थापित SDK | नतिजा |
|---|---|---|
| 3.11 देखि 3.14 | `foundry-local-sdk` 2.4.1 | क्याटलग जाँचहरू जारी राख्नुहोस्। |
| 3.11 देखि 3.14 | अन्य कुनै संस्करण | REJECTED, `sdk_outside_pin`. |
| 3.11 देखि 3.14 | कुनै पनि छैन | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 वा पछिको, अथवा 3.11 भन्दा पुरानो | जे भए पनि | REJECTED, `python_version_unsupported`. |

पाठको requirements यसरी पिन गर्नुहोस्:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 र 2.5.0 व्हीलहरूले `Requires-Python: <3.15,>=3.11`घोषणा गर्छन्।
मार्करबिना, Python 3.15 मा pip ले चुपचाप पुरानो 1.2.x लाइन छान्छ (1.2.4 देखिएको थियो
देखिएको) असफल हुनुको सट्टा। यो राखेमा pip ले स्पष्ट रूपमा असफल हुन्छ। कहिल्यै चलाउनु हुँदैन
`pip install foundry-local`: त्यो नाम असम्बन्धित तेस्रो-पक्षको प्लेसहोल्डर हो।
आफ्नो संस्थाले स्वीकृत गरेको प्याकेज स्रोतबाट स्थापना गर्नुहोस्। प्रिफ्लाइट
pip भन्दा कडा छ `==`: प्रि-रिलिज, पोस्ट-रिलिज वा स्थानीय संस्करण, जस्तै
`2.4.1+cpu` अस्वीकार हुन्छ `sdk_outside_pin`.

पिन छनोट गर्दा रेकर्ड गरिएका स्मोक परीक्षणहरूले आधिकारिक weather tool
प्रवाहले सही जवाफ दिएको देखाएका थिए `qwen2.5-0.5b` SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
र 2.4.1 मा, र SDK 2.5.0 ले त्यसलाई अस्वीकार गरेको थियो। पिन परिवर्तन गर्नुअघि
प्रत्यक्ष प्रोब चलाउनुहोस्।

### प्रत्यक्ष प्रोब

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

सँग `--live` र क्याटलग फाइलहरू नभएको अवस्थामा, एलियास र भेरियन्ट सूचीहरू
स्थापित SDK बाट आउँछन्। दुवै क्याटलग फाइल हुँदा, फाइलहरूले क्याटलग दिन्छन् र SDK
प्रोबका लागि मात्र प्रयोग हुन्छ। `--cache-dir` SDK लाई मोडेल क्यासतर्फ निर्देशित गर्छ।

- भेरियन्ट पहिले नै स्थानीय क्यासमा हुनुपर्छ। क्यासमा नभएको भेरियन्ट
  छोडिन्छ (NOT EXECUTED, `probe_skipped`) र कहिल्यै डाउनलोड हुँदैन।
- च्याट पाठ 1 देखि 40 शब्दको जवाफ दिएमा पास हुन्छ।
- एजेन्ट पाठ पढ्न-मात्र उपकरणसँगको राउन्ड ट्रिपमा पास हुन्छ,
  `lookup_course_topic`: मोडेलले उपकरण बोलाउनुपर्छ, सही नाम र
  मान्य आर्गुमेन्टहरू प्रयोग गर्नुपर्छ, खोजले विषय फेला पार्नुपर्छ, र अन्तिम जवाफले
  नतिजा प्रयोग गर्नुपर्छ।
- प्रोबको त्रुटि पाठ 500 वर्णमा काटिन्छ। यसमा स्थानीय पथहरू हुन सक्छन्, त्यसैले
  साझा गर्नुअघि पढ्नुहोस्।
- प्रिफ्लाइटले मोडेल वा कार्यान्वयन प्रदायकहरू डाउनलोड गर्ने,
  मोडेल दर्ता गर्ने वा वेब सेवा सुरु गर्ने SDK प्रकार्यहरू कहिल्यै बोलाउँदैन। कोडमा
  यीमध्ये कुनै नाम देखिएमा परीक्षण असफल हुन्छ।
- वास्तविक SDK विरुद्ध प्रत्यक्ष पथ चलाइएको छैन। यो फाइलको अन्त्य हेर्नुहोस्।

### स्थानीय-मोडेल जीवनचक्र

Foundry Local को जीवनचक्र वा अवकाश नीति फेला परेन। पुल अनुरोधमा मिति र जाँच गरिएका स्रोतहरूसहित
"कुनै सूचना फेला परेन" अभिलेख गर्नुहोस्, अनि प्रकाशनअघि र मासिक रूपमा
फेरि जाँच्नुहोस्। प्रिफ्लाइटले यो तपाईंका लागि गर्न सक्दैन।
यसले एलियास क्याटलगबाट हटेको कुरा मात्र पहिचान गर्न सक्छ (`alias_missing`).

एउटा `phi-3` एलियासले चेतावनी थप्छ `older_family`: नयाँ
नमुनाहरूमा नयाँ परिवारलाई प्राथमिकता दिनुहोस्। यो ताजापनसम्बन्धी प्राथमिकता हो, अवकाश सूचना होइन, र चेतावनीले
निर्णय कहिल्यै बदल्दैन।

## नियमहरू र तिनका परीक्षणहरू

हरेक नियम, NOT EXECUTED कारण र चेतावनीको परीक्षणको नाम `test_` र यसको
कोड छ। `tests/test_guards.py` को गार्ड परीक्षणले यी तालिका र
कोडबीच असहमति भएमा असफल हुन्छ।

### जीवनचक्रका नियमहरू

| नियम | प्रकार | यसको अर्थ | परीक्षण |
|---|---|---|---|
| `inventory_incomplete` | अपुष्ट | नमुनाको पथ, मोडेल, स्थान वा डिप्लोयमेन्ट प्रकार उपलब्ध छैन। | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | अपुष्ट | संस्करण खाली छ, latest, default वा auto छ; समीक्षा गरिएको ठ्याक्कै संस्करण होइन। | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | बहिष्कृत | डिप्लोयमेन्टले समीक्षा गरिएको भन्दा फरक संस्करण निर्धारण गर्छ। | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | बहिष्कृत | अपग्रेड नीतिले डिप्लोयमेन्टलाई अर्को संस्करणमा लैजान सक्छ। | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | अपुष्ट | अपग्रेड नीति अभिलेख गरिएको छैन। | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | अपुष्ट | मोडेल र संस्करणका लागि जीवनचक्र अभिलेख छैन। | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | अपुष्ट | अभिलेखहरूले अर्को स्थान समेट्छन्, त्यसैले यस स्थानका लागि कुनै प्रमाण छैन। | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | अपुष्ट | अभिलेखहरूले अर्को डिप्लोयमेन्ट प्रकार समेट्छन्, त्यसैले यसका लागि कुनै प्रमाण छैन। | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | अपुष्ट | एउटै tuple का दुई अभिलेखमा चरण वा मितिबारे असहमति छ। | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | बहिष्कृत | चरण पूर्वावलोकन हो। | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | बहिष्कृत | चरण लेगेसी हो। | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | बहिष्कृत | चरण अवमूल्यन हुँदैछ, अवमूल्यन गरिएको छ वा अवकाशप्राप्त छ। | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | अपुष्ट | चरण सामान्य रूपमा उपलब्ध छैन र प्रिफ्लाइटले चिनेको चरणहरूमध्ये पनि होइन (उदाहरणका लागि Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | अपुष्ट | अवमूल्यन मिति छैन वा मिति होइन। | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | अपुष्ट | अवकाश मिति छैन वा मिति होइन। | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | बहिष्कृत | अवमूल्यन मिति कटअफ मितिमा वा त्यसअघि छ (मिति तल्लो सीमा हुँदा अपुष्ट). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | बहिष्कृत | अवकाश मिति कटअफ मितिमा वा त्यसअघि छ (मिति तल्लो सीमा हुँदा अपुष्ट). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | अपुष्ट | तल्लो सीमा सार्वजनिक क्लाउड र फाइन-ट्युन नगरिएको मोडेलका लागि मात्र मान्य हुन्छ। | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | अपुष्ट | माइलस्टोनको मिति कहाँबाट आएको हो भन्ने पाठ्य प्रमाण छैन। | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | अपुष्ट | अभिलेखमा कुनै स्रोत सूचीबद्ध छैन। | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | अपुष्ट | UTC जाँच मिति छैन, मिति होइन वा सन्दर्भ मितिभन्दा पछिको छ। | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | अपुष्ट | जाँच सन्दर्भ मितिभन्दा एक क्यालेन्डर महिनाभन्दा बढी पुरानो छ। | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | निर्भरता | हुँदा बहिष्कृत, नत्र अपुष्ट (लुकेको निर्भरता) उही नियमहरूमा असफल भयो। | `LifecycleRuleTests.test_ineligible_dependency` |

### जीवनचक्र: NOT EXECUTED

| कारण | प्रकार | यसको अर्थ | परीक्षण |
|---|---|---|---|
| `no_inventory` | कार्यान्वयन भएन | इन्भेन्टरीमा पठाइएको नमुना सूचीबद्ध छैन, त्यसैले केही जाँचिएन। | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | कार्यान्वयन भएन | जीवनचक्रका अभिलेख छैनन्, त्यसैले कुनै प्रमाण प्रस्तुत गर्न सकिँदैन। | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | कार्यान्वयन भएन | जीवनचक्र डेटा साइन इन नगरी निर्यात गरिएको थियो; यो प्रमाण होइन। | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | कार्यान्वयन भएन | डेटा फाइल हराएको छ, UTF-8 JSON होइन वा यसको संरचना गलत छ। | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local का नियमहरू

| नियम | प्रकार | यसको अर्थ | परीक्षण |
|---|---|---|---|
| `python_version_unsupported` | अस्वीकृत | Python पिन गरिएको SDK को दायरा 3.11 देखि 3.14 बाहिर छ। | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | अस्वीकृत | स्थापित foundry-local-sdk पिन गरिएको संस्करणसँग ठ्याक्कै मेल खाँदैन। | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | अस्वीकृत | एलियास क्याटलगमा छैन। अर्को कुनै मोडेल प्रतिस्थापन गरिँदैन। | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | अस्वीकृत | एलियास रेकर्ड वा यसको CPU भेरियन्ट Public स्रोतबाट आएको होइन। | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | अस्वीकृत | लाइसेन्स छैन वा apache-2.0 अथवा MIT होइन। | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | अस्वीकृत | एलियाससँग CPU भेरियन्ट छैन। | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | अस्वीकृत | CPU भेरियन्टमा डाउनलोड आकार उल्लेख छैन। | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | अस्वीकृत | एजेन्ट पाठका लागि उपकरण कलिङ आवश्यक हुन्छ र क्याटलग फ्ल्याग false छ। | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | अस्वीकृत | एजेन्ट पाठका लागि उपकरण कलिङ आवश्यक हुन्छ र क्याटलगमा फ्ल्याग छैन। | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | अस्वीकृत | जाँच चलाइयो र फ्ल्यागले जे भने पनि मोडेलले त्यसमा उत्तीर्ण हुन सकेन। | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: कार्यान्वयन गरिएन

| कारण | प्रकार | यसको अर्थ | परीक्षण |
|---|---|---|---|
| `sdk_not_installed` | कार्यान्वयन गरिएन | foundry-local-sdk स्थापना गरिएको छैन, त्यसैले यहाँ Foundry Local छैन। | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | कार्यान्वयन गरिएन | कुनै क्याटलग डेटा दिइएको थिएन। दुवै क्याटलग फाइल दिनुहोस् वा --live प्रयोग गर्नुहोस्। | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | कार्यान्वयन गरिएन | क्याटलग फाइल हराएको छ, UTF-8 JSON होइन वा यसको संरचना गलत छ। | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | कार्यान्वयन गरिएन | लाइभ जाँच अनुरोध गरिएको थिएन। क्यास गरिएको variant सहित --live दिनुहोस्। | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | कार्यान्वयन गरिएन | variant स्थानीय मोडेल क्यासमा छैन; यो पूर्वजाँचले कहिल्यै डाउनलोड गर्दैन। | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | कार्यान्वयन गरिएन | लाइभ रनटाइम खोल्न सकिएन। | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: चेतावनीहरू

| चेतावनी | प्रकार | यसको अर्थ | परीक्षण |
|---|---|---|---|
| `older_family` | चेतावनी | phi-3 परिवार पुरानो छ; नयाँ नमुनाहरूमा नयाँ परिवारलाई प्राथमिकता दिनुपर्छ। | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | चेतावनी | जाँच पूरा भयो तर SDK बन्द गर्दा त्रुटि आयो। | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## अन्य अवस्थाहरू र तिनका परीक्षणहरू

| अवस्था | परीक्षण |
|---|---|
| प्रमाणसहितको योग्य टुपल, जसका दुवै माइलस्टोन पछि छन्, स्वीकार गरिन्छ | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| कटअफ मितिमा पर्ने माइलस्टोन अस्वीकार गरिन्छ | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| कटअफ मितिभन्दा एक दिन पछिको तल्लो सीमा स्वीकार गरिन्छ | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| समयावधिभित्र पर्ने कुनै पनि माइलस्टोनले नमुना अस्वीकार गर्छ | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| कटअफ महिनाको अन्तिम दिनमा सीमित हुन्छ | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` संस्करण 2025-12-11 को अवकाश मिति 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` संस्करण 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| फुटनोटमा मात्र देखिने बहिष्करण | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| अस्वीकृतिका प्रत्येक परीक्षण नमुनाले आफ्नै नियम सक्रिय गर्छ | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| पहिल्यै बहिष्कृत भइसकेको ग्रेडरले नमुना अस्वीकार गर्छ | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| प्रमाणीकरण नगरिएको निर्यात कार्यान्वयन गरिएन | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| प्रत्येक जीवनचक्र परिणामले शून्य नेटवर्क कलहरू देखाउँछ | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| उत्तीर्ण जाँचपछि मात्र च्याट पाठ स्वीकार गरिन्छ | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| उत्तीर्ण उपकरण राउन्ड ट्रिपपछि मात्र एजेन्ट पाठ स्वीकार गरिन्छ | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Foundry Local नभएको मेसिनमा कार्यान्वयन गरिँदैन र केही पनि खोलिँदैन | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| लाइभ रनले क्यास नभएको variant लाई जस्ताको तस्तै छोड्छ | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## परीक्षण नमुनाहरू

सबै परीक्षण नमुनाहरू एउटा सहित अफलाइन JSON हुन् `description`. कुनैमा पनि tenant,
subscription, deployment name, key वा endpoint हुँदैन।

| परीक्षण नमुना | सामग्री |
|---|---|
| `lifecycle/records.json` | जीवनचक्रका अभिलेखहरू। `gpt-5.2`, `gpt-4o-mini` र `mistral-document-ai-2512` अभिलेखहरूमा 2026-12-11 मा क्षेत्रीय मोडेल सूची र अवकाश तालिकाबाट पढिएका मानहरू छन् (उक्त `gpt-5.2` बहिष्करण तल्लो सीमा हो). प्रत्येक `example-*` अभिलेख SYNTHETIC हो। |
| `lifecycle/records_unauthenticated.json` | साइन इन नगरी निर्यात गर्ने प्रयास। |
| `lifecycle/inventory_eligible.json` | 2026-12-11 मा स्वीकार गरिएका SYNTHETIC नमुनाहरू। |
| `lifecycle/inventory_regression.json` | तीनवटा रिग्रेसन नमुना, सबै 2026-12-11 मा अस्वीकृत। |
| `lifecycle/inventory_rejections.json` | प्रत्येकले एउटा नियम सक्रिय गर्ने SYNTHETIC नमुनाहरू। |
| `lifecycle/inventory_empty.json` | कुनै नमुना छैन: कार्यान्वयन गरिएन। |
| `foundry_local/aliases.json` | को संरचना `foundry model list -o json`: वास्तविक निर्यातबाट नक्कल गरिएका नौ अभिलेख र तीनवटा SYNTHETIC `example-*` स्रोत, इजाजतपत्र र आकारसम्बन्धी नियमका अभिलेखहरू। |
| `foundry_local/variants.json` | को संरचना `foundry model list --variants -o json`, वास्तविक र SYNTHETIC नमुनाको उही विभाजनसहित। |
| `foundry_local/environments.json` | Python र SDK का नामसहितका संयोजनहरू, जसमा Python 3.15 र 2.5.0 तथा 1.2.4 SDK हरू समावेश छन्। यी विवरण हुन्, वास्तविक interpreter होइनन्। |
| `foundry_local/probe_results.json` | परीक्षणका लागि दोहोरोका रूपमा प्रयोग गरिएका जाँचका नतिजाहरू। दुईवटा असफलता SDK 2.5.0 बाट अभिलेख गरिएका हुन्; उत्तीर्ण र क्यास नगरिएका संरचनाहरू निर्माण गरिएका हुन्। |

सूचीहरूमा भएका पथहरू उदाहरणका लागि मात्र हुन्, यस repository का फाइल होइनन्।
वास्तविक अभिलेखका मितिहरू 2026-12-11 मा पढिएका थिए र ती पुराना हुनेछन्: नयाँ निर्णयका लागि तिनमा भर पर्नुअघि
तिनलाई स्रोतहरूबाट अद्यावधिक गर्नुहोस्।

## के प्रमाणित गरिएको थिएन

- वास्तविक SDK विरुद्ध लाइभ Foundry Local जाँच चलाइएको छैन। परीक्षणहरूले
  यसलाई नक्कली SDK मार्फत मात्र जाँच्छन् (`tests/_fake_sdk.py`).
- SDK सुरु गर्दा वा यसको क्याटलग सूचीबद्ध गर्दा
  नेटवर्क अनुरोधहरू हुन्छन् कि हुँदैनन् भन्ने प्रमाणित गरिएको छैन। `--live` नेटवर्क प्रयोग हुन सक्ने मान्नुहोस्।
- SDK क्याटलगले `Public` स्रोतसँग कसरी मिलान गर्छ भन्ने प्रमाणित गरिएको छैन। एउटा
  अभिलेख गरिएको रनमा SDK ले 52 वटा उपनाम देखायो भने CLI ले 53 वटा देखायो, तर
  `deepseek-r1-1.5b`बिना। लाइभ क्याटलगले उक्त उपनामलाई `alias_missing` र एउटा
  CLI निर्यातले `no_cpu_variant`भनेर देखाउँछ। दुवैले अस्वीकार गर्छन्।
- को आउटपुट संरचना `az cognitiveservices model list` र deployment हरू
  सूचीबद्ध गर्ने आदेशको आउटपुट संरचना प्रमाणित गरिएको छैन।
- अभिलेख गरिएका असफलताहरू pinned 2.4.1 होइन, SDK 2.5.0 का हुन्।
  `lookup_course_topic` जाँच 2.4.1 मा चलाइएको छैन।
- प्रत्येक उपनाममा एउटा CPU variant हुन्छ भन्ने मानिएको छ: सूचीमा पहिलो।
- offset नभएको मिति र समयलाई UTC का रूपमा लिइन्छ।
- गार्ड परीक्षणहरू चेतावनीका लागि हुन्, प्रमाण होइनन्। तिनले आयात र नामहरू हेर्छन् र
  कुनै पनि कोड पथले नेटवर्कमा पहुँच गर्दैन भनेर देखाउन सक्दैनन्।
- परीक्षणहरू Windows मा मात्र, Python 3.10 देखि 3.15.2 सम्म चलाइएका हुन्। Python 3.15 को
  Foundry Local पूर्वजाँचको अवस्थालाई वर्णित वातावरण प्रयोग गरेर जाँचिएको हो,
  वास्तविक 3.15 interpreter मा SDK प्रयोग गरेर होइन, किनभने pinned SDK ले 3.15 लाई
  समर्थन गर्दैन।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->