# मॉडल प्रीफ़्लाइट

दो छोटी जाँचें, जो योगदानकर्ता को तारीख़ वाले साक्ष्य के साथ यह दिखाने में मदद करती हैं कि किसी
मॉडल का उपयोग पाठ में किया जा सकता है। मॉडल पर निर्भर नमूने को मर्ज या प्रकाशित करने से पहले इनमें से एक चलाएँ
और इसका आउटपुट पुल अनुरोध के साथ रखें।

| टूल | यह किस सवाल का जवाब देता है | फ़ाइल |
|---|---|---|
| लाइफ़साइकिल प्रीफ़्लाइट | क्या यह क्लाउड मॉडल, इस सटीक संस्करण, क्षेत्र और डिप्लॉयमेंट प्रकार के साथ, समीक्षा की तारीख़ के छह कैलेंडर महीने बाद भी उपलब्ध रहेगा? | `lifecycle_preflight.py` |
| Foundry Local प्रीफ़्लाइट | क्या पिन किए गए SDK वाले मशीन पर पाठ में इस Foundry Local उपनाम का उपयोग किया जा सकता है? | `foundry_local_preflight.py` |

दोनों टूल केवल Python की मानक लाइब्रेरी का उपयोग करते हैं। प्रत्येक सामान्य
फ़ंक्शनों का एक समूह है, जो संदर्भ तारीख़ और डेटा लेकर कारणों सहित निर्णय लौटाता है,
साथ में एक पतली कमांड लाइन भी है। लाइफ़साइकिल प्रीफ़्लाइट आपकी दी हुई दो JSON फ़ाइलें पढ़ता है
और कोई नेटवर्क कॉल नहीं करता। Foundry Local प्रीफ़्लाइट
सहेजी गई कैटलॉग फ़ाइलें पढ़ता है; केवल वैकल्पिक `--live` प्रोब इंस्टॉल किए गए SDK का उपयोग करता है।
कोई भी टूल मॉडल डाउनलोड नहीं करता और न ही Foundry Local सेवा शुरू करता है।

| एक्ज़िट कोड | निर्णय | अर्थ |
|---|---|---|
| 0 | स्वीकृत | हर आइटम ने हर नियम पास किया। |
| 1 | अस्वीकृत | कम-से-कम एक नियम ने किसी आइटम को अस्वीकार किया। |
| 2 | निष्पादित नहीं हुआ | कुछ भी साबित नहीं हुआ: डेटा, टूलिंग या साइन-इन उपलब्ध नहीं था। यह न तो विफलता है और न ही अनुमोदन। पार्स न की जा सकने वाली कमांड लाइन भी 2 के साथ बाहर निकलती है। |

हर टूल अपना JSON परिणाम stdout पर और एक संक्षिप्त सारांश stderr पर प्रिंट करता है।
PowerShell में एक्ज़िट कोड पढ़ने के लिए `$LASTEXITCODE`. `--output PATH` JSON को UTF-8 फ़ाइल में भी लिखता है।
JSON को UTF-8 फ़ाइल में लिखता है।

स्वीकृत परिणाम तारीख़ वाला रिकॉर्ड है, गारंटी नहीं। प्रदाता
आपातकालीन सेवानिवृत्ति सहित, समय-सारणी बदल सकते हैं। प्रीफ़्लाइट फिर से चलाएँ
मर्ज से पहले और प्रकाशन से पहले, उसके बाद हर महीने, और लाइफ़साइकिल सूचना मिलने पर तुरंत।
जान-बूझकर "सुरक्षित" मॉडलों की कोई सूची नहीं है: साक्ष्य ही निर्णय है।
प्रीफ़्लाइट क्लाउड डिप्लॉयमेंट की अनुमतियाँ, कोटा, कनेक्शन
या टूल सपोर्ट जाँचते नहीं हैं।

## परीक्षण चलाएँ

रिपॉज़िटरी के रूट से:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

परीक्षणों के लिए नेटवर्क, Azure सदस्यता या Foundry Local की आवश्यकता नहीं है। ये
में मौजूद फ़ाइलों `fixtures/` और परीक्षण डबल का उपयोग करते हैं, और यदि प्रीफ़्लाइट कोई
नेटवर्क कनेक्शन खोलता है तो विफल हो जाते हैं। ये Python 3.10, 3.11, 3.12, 3.13, 3.14 और 3.15.2 पर पास होते हैं।
(ये केवल Windows पर, 2026-12-12 को चलाए गए). कुछ परीक्षण परीक्षण फ़ाइलों के पास थोड़े समय के लिए `scratch-*`
फ़ोल्डर बनाते हैं और उन्हें हटा देते हैं; यदि बीच में चलना रुकने के बाद कोई बच जाए, तो उसे हटा दें।
बीच में रुके हुए रन के बाद बची फ़ाइलें हटा दें।

## लाइफ़साइकिल प्रीफ़्लाइट

### यह क्या तय करता है

हर प्रकाशित नमूने के लिए, प्रीफ़्लाइट मॉडल, सटीक संस्करण,
स्थान, डिप्लॉयमेंट प्रकार और अपग्रेड नीति का ट्यूपल लेता है और उसे लाइफ़साइकिल
रिकॉर्ड से जाँचता है। छिपी हुई निर्भरताएँ (जैसे ग्रेडर, टूल मॉडल, एजेंट परिभाषा या
राउटर) पर भी वही नियम लागू होते हैं, और विफल निर्भरता के कारण नमूना अस्वीकार हो जाता है।
डिप्लॉयमेंट का नाम या एनवायरनमेंट वेरिएबल मॉडल की पहचान नहीं है: लिखें
कि वह किस मॉडल पर रिज़ॉल्व होता है।

कटऑफ़ संदर्भ तारीख़ से छह कैलेंडर महीने आगे की तारीख़ है, जिसे महीने के अंतिम दिन तक सीमित किया जाता है:
2026-12-11 से 2027-06-11 और 2026-08-31 से 2027-02-28। नमूना तभी स्वीकार होता है जब
डिप्रिकेशन और रिटायरमेंट, दोनों कटऑफ़ के
बाद हों। कटऑफ़ की तारीख़ वाला पड़ाव अस्वीकार होता है। रिटायरमेंट के बाद
मॉडल को किए गए अनुरोध विफल हो जाते हैं। `410 Gone`.

टूल सुरक्षित तरीके से विफल होता है। अस्वीकृति के दो प्रकार हैं:

| प्रकार | कब | योगदानकर्ता क्या कर सकता है |
|---|---|---|
| बहिष्कृत | साक्ष्य बताता है कि मॉडल उपयुक्त नहीं है: प्रीव्यू, लेगेसी, डिप्रिकेट हो रहा, डिप्रिकेटेड या रिटायर्ड चरण; विंडो के भीतर का पड़ाव; या ऐसी अपग्रेड नीति अथवा डिप्लॉयमेंट जो किसी दूसरे संस्करण पर जा सकता है। | कोई दूसरा मॉडल चुनें। |
| असत्यापित | साक्ष्य अनुपलब्ध, पुराना, परस्पर विरोधी या किसी दूसरे क्षेत्र, डिप्लॉयमेंट प्रकार अथवा संस्करण से संबंधित है; या तारीख़ केवल निचली सीमा है जो कटऑफ़ के बाद की नहीं है। | साक्ष्य ठीक करें, या केवल स्थानीय अभ्यास उपलब्ध कराएँ। |

### निचली सीमाएँ और चरण

रिकॉर्ड किसी तारीख़ को निचली सीमा के रूप में चिह्नित कर सकता है, जिसका अर्थ है "इससे पहले नहीं"। कोई निचली
सीमा कटऑफ़ के बाद की हो तो पास होती है; कटऑफ़ पर या उससे पहले की होने पर असत्यापित होती है, क्योंकि
यह ज्ञात नहीं है कि वास्तविक तारीख़ इसके बाद की है। निचली सीमाओं की अनुमति केवल तभी है जब
रिकॉर्ड में `cloud` हो `public` और `fine_tuned` हो `false`। क्या कोई
प्रकाशक असाधारण लाइफ़साइकिल का पालन करता है, यह समीक्षक का निर्णय है,
टूल का नहीं।

केवल नीति की गणना से निचली सीमा न निकालें। प्रकाशित
रिटायरमेंट तारीख़ `gpt-5.2` संस्करण `2025-12-11` की 2027-06-08 है, जो
संस्करण की तारीख़ से 18 महीने बाद (2027-06-11)से तीन दिन पहले है, इसलिए नीति
के आधार पर गणना की गई तारीख़ वास्तविक तारीख़ से बाद की हो सकती है। निचली सीमा केवल वहीं दर्ज करें जहाँ कोई
दस्तावेज़ इसकी गारंटी देता हो, और साक्ष्य में उस दस्तावेज़ का नाम दें।

केवल `GenerallyAvailable` (या `GA`) पास होता है। Models API यह भी बता सकता है
`Stable`, जिसे प्रीफ़्लाइट असत्यापित मानता है: चरण की पुष्टि
रिटायरमेंट समय-सारणी में करें और साक्ष्य के साथ `GenerallyAvailable` दर्ज करें।

### इनपुट

दो JSON फ़ाइलें। इसमें मौजूद फ़िक्स्चर `fixtures/lifecycle/` हर फ़ील्ड दिखाते हैं।

इन्वेंटरी एक ऑब्जेक्ट है जिसमें `samples` सूची होती है (सादी सूची भी काम करती है), और इसमें हर प्रकाशित नमूने के लिए एक
एंट्री होती है:

| फ़ील्ड | अर्थ |
|---|---|
| `sample_path` | नोटबुक, स्क्रिप्ट या पाठ फ़ाइल जो मॉडल का उपयोग करती है। |
| `publisher` | वैकल्पिक। मॉडल का प्रकाशक। |
| `model` | मॉडल का नाम, जैसा प्रदाता प्रकाशित करता है। |
| `version` | समीक्षा किया गया सटीक संस्करण। `latest`, `default`, `auto` और खाली मान अस्वीकार किए जाते हैं। |
| `location` | डिप्लॉयमेंट का Azure क्षेत्र। |
| `deployment_type` | डिप्लॉयमेंट SKU, उदाहरण के लिए `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` भी स्वीकार किया जाता है). ऐसी नीति जो डिप्लॉयमेंट को किसी दूसरे संस्करण पर ले जा सकती है, अस्वीकार की जाती है। |
| `resolved_version` | वैकल्पिक। वह संस्करण जिसे डिप्लॉयमेंट अभी उपलब्ध कराता है। यदि मान `version` से अलग है, तो इसे बदला हुआ उपनाम मानकर अस्वीकार किया जाता है। |
| `dependencies` | वैकल्पिक। छिपी हुई निर्भरताएँ, जिनमें से हर एक के पास `role` और वही ट्यूपल फ़ील्ड होते हैं, उदाहरण के लिए ग्रेडर मॉडल। |

लाइफ़साइकिल डेटा एक ऑब्जेक्ट है जिसमें `records` सूची होती है (सादी सूची भी काम करती है)
और `authenticated`:

| फ़ील्ड | अर्थ |
|---|---|
| `model`, `version`, `location`, `deployment_type` | वह ट्यूपल जिसका रिकॉर्ड वर्णन करता है। किसी दूसरे क्षेत्र या डिप्लॉयमेंट प्रकार का रिकॉर्ड इस मामले का साक्ष्य नहीं है। |
| `cloud`, `fine_tuned` | निचली सीमा की अनुमति देने के लिए दोनों आवश्यक हैं: `public` और `false`. |
| `stage` | `GenerallyAvailable` या `GA` पास होता है। `Preview` और `Legacy` बहिष्कृत हैं, साथ ही `Deprecating`, `Deprecated` और `Retired`. |
| `deprecation_date`, `retirement_date` | कोई तारीख़ जैसे `2027-06-08` या तारीख़ और समय। अनुपलब्ध या अमान्य मान असत्यापित होता है। |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` जब तारीख़ केवल निचली सीमा हो। |
| `deprecation_evidence`, `retirement_evidence` | यह बताने वाला पाठ कि हर तारीख़ कहाँ से आई। आवश्यक। |
| `sources` | कम-से-कम एक स्रोत: दस्तावेज़ीकरण लिंक या चलाया गया कमांड। |
| `checked_utc` | वह UTC तारीख़ जब डेटा पढ़ा गया। संदर्भ तारीख़ से एक कैलेंडर महीने से अधिक पुरानी जाँच को पुराना माना जाता है। |
| `authenticated` | स्वयं घोषित: प्रीफ़्लाइट इसकी जाँच नहीं कर सकता। `false` का अर्थ है कि डेटा बिना साइन-इन किए एक्सपोर्ट किया गया था; यह साक्ष्य नहीं है और रन निष्पादित नहीं हुआ। |

### इसे चलाएँ

आउटपुट हर दिन एक जैसा रखने के लिए `--reference-date` पास करें; आज की UTC तारीख़ इस्तेमाल करने के लिए इसे छोड़ दें।
आज की UTC तारीख़ इस्तेमाल करने के लिए इसे छोड़ दें।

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

रिग्रेशन इन्वेंटरी में `gpt-5.2` संस्करण `2025-12-11`, `gpt-4o-mini`
संस्करण `2024-07-18` और एक Mistral मॉडल है, जिसका डिप्रिकेशन केवल एक
समय-सारणी के फ़ुटनोट में है। उस तारीख़ पर तीनों अस्वीकार हो जाते हैं:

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

बिना साइन-इन किए एक्सपोर्ट किया गया डेटा साक्ष्य नहीं है। रन निष्पादित नहीं होता
और कोई नेटवर्क कॉल नहीं करता:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

अपने नमूनों की समीक्षा के लिए, यही कमांड अपनी फ़ाइलों पर चलाएँ:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

खाली इन्वेंटरी, अनुपलब्ध या अपठनीय फ़ाइल, और बिना रिकॉर्ड वाली लाइफ़साइकिल फ़ाइल भी
निष्पादित नहीं हुई मानी जाती हैं, क्योंकि कुछ भी जाँचा नहीं गया।

### परिणाम पढ़ें

हर नमूने को JSON `review_records` सूची में एक समीक्षा रिकॉर्ड मिलता है।
रिकॉर्ड को पुल अनुरोध में चिपकाएँ।

| समीक्षा रिकॉर्ड फ़ील्ड | JSON कुंजी |
|---|---|
| नमूने का पथ | `sample_path` |
| मॉडल और संस्करण | `model`, `version` और `resolved_version` |
| स्थान | `location` और `deployment_type` |
| चरण | `stage` |
| दोनों पड़ावों के साक्ष्य | `deprecation.evidence` और `retirement.evidence`, प्रत्येक के साथ उसका `date` और `basis` (`exact` या `lower_bound`) |
| स्रोत | `sources` |
| UTC जाँच की तारीख़ | `checked_utc` |
| समीक्षक | `reviewer` |
| कटऑफ़ | `cutoff` |
| निर्णय | `decision`, `rejection_kind` और `reasons` |
| अगली समीक्षा | `next_review`: संदर्भ तारीख़ से एक महीने बाद, या उससे पहले यदि कोई पड़ाव विंडो में प्रवेश करने वाला हो। केवल स्वीकृत नमूने में यह होता है। |

शीर्ष-स्तरीय कुंजी `network_calls` हमेशा `0`होती है। यह एक स्थिर मान है,
माप नहीं: गार्ड परीक्षण जाँचते हैं कि कोई भी टूल नेटवर्किंग मॉड्यूल इम्पोर्ट नहीं करता
और कोई रन सॉकेट नहीं खोलता।

### केवल-पठन तरीके से डेटा एकत्र करें

केवल-पठन स्रोतों का उपयोग करें और उन्हें `sources`:

- में नाम सहित दर्ज करें। Microsoft Learn पर मॉडल रिटायरमेंट समय-सारणी और रिटायरमेंट नीति:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  और
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- क्षेत्रीय मॉडल सूची (Models - List, API 2024-10-01), जो रिपोर्ट करता है
  `lifecycleStatus` और `deprecation.inference`, रिटायरमेंट तारीख़:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI क्वेरी `az cognitiveservices model list --location <region>`
  क्षेत्रीय मॉडल मेटाडेटा पढ़ती है। इस टूल के लिए इसके आउटपुट का प्रारूप सत्यापित नहीं किया गया है,
  इसलिए मानों को हाथ से JSON में कॉपी करें और कमांड को
  स्रोत के रूप में नाम दें।

Learn की अनुमतियों के संदर्भ के अनुसार, मॉडल सूचीबद्ध करने के लिए
`Microsoft.CognitiveServices/locations/models/read` और डिप्लॉयमेंट सूचीबद्ध करने के लिए
की आवश्यकता है। अंतर्निहित `Microsoft.CognitiveServices/accounts/deployments/read`Reader भूमिका के पास कंट्रोल प्लेन पर
अनुमति है `*/read` इसलिए यह दोनों कामों के लिए पर्याप्त है। यह जानकारी
दस्तावेज़ीकरण से ली गई है; इसे किसी सदस्यता पर चलाकर सत्यापित नहीं किया गया।

इन फ़ाइलों में कभी भी कुंजियाँ, टोकन, टेनेंट या सदस्यता ID, या एंडपॉइंट न रखें।
परीक्षण इस फ़ोल्डर की फ़ाइलों में GUID, Azure संसाधन पथ और
एंडपॉइंट होस्ट नाम, bearer टोकन, कुंजी जैसे स्ट्रिंग और उपयोगकर्ता प्रोफ़ाइल पथ खोजते हैं,
लेकिन वे आपकी अपनी फ़ाइलें नहीं जाँच सकते।

### साझा डिप्लॉयमेंट मान्य करें (प्रशिक्षक)

साझा डिप्लॉयमेंट वह होता है, जिसे कक्षा प्रोजेक्ट कनेक्शन या
गेटवे के माध्यम से एक्सेस करती है। इन चरणों में केवल मेटाडेटा पढ़ा जाता है:

1. deployment का model name, version और publisher पढ़ें (`properties.model`),
   उसका SKU (`sku.name`) और उसका upgrade विकल्प (`properties.versionUpgradeOption`).
   Deployments - List संदर्भ (API 2024-10-01) इनका वर्णन करता है:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   deployments सूचीबद्ध करने के लिए Azure CLI command की यहाँ पुष्टि नहीं की गई।
2. एक inventory प्रविष्टि लिखें। `deployment_type` SKU का नाम है। इसमें
   आपने जिस version की समीक्षा की है, उसे `version` में और deployment द्वारा अभी दिए जा रहे version को
   में लिखें `resolved_version`; अंतर होने पर अनुरोध अस्वीकार कर दिया जाता है। Upgrade नीति
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` होनी चाहिए और
   `OnceCurrentVersionExpired` deployment को किसी अन्य version पर ले जा सकती है, और
   स्पष्ट version के बिना deployment को एक default मिलता है, जो बदल सकता है।
3. छिपी हुई निर्भरताएँ सूचीबद्ध करें (graders, tool models, agent definitions,
   routers) के रूप में `dependencies`.
4. जब कोई project connection या gateway model के सामने हो, तो जाँचें
   कि दोनों सिरों और वास्तविक backend version की पुष्टि हो। काम करने वाला connection, model की
   स्वीकृति नहीं है।
5. किसी भी version, region या SKU परिवर्तन के बाद, provider की
   सूचना के बाद, और हर महीने preflight फिर से चलाएँ।

## Foundry Local preflight

### यह क्या जाँचता है

जाँचें इसी क्रम में चलती हैं। Python और SDK, environment से आते हैं;
catalog की जाँचें, सहेजी गई दो catalog फ़ाइलों से; और probe, live run से आता है:

1. Python 3.11 से 3.14 तक है, जो pin किए गए SDK की सीमा है।
2. इंस्टॉल किया गया `foundry-local-sdk` pin की गई release से बिल्कुल मेल खाता है।
3. alias catalog में है। इसके बदले कोई दूसरा model नहीं चुना जाता।
4. alias और उसका CPU variant, `Public` स्रोत से आते हैं, जिसमें
   `apache-2.0` या `MIT` लाइसेंस हो, और CPU variant में download size सूचीबद्ध हो।
   size की जानकारी दी जाती है ताकि learner किसी भी download से पहले उसे देख सके।
5. agent पाठ के लिए catalog का tool-calling flag true होना ज़रूरी है। false flag
   और catalog द्वारा रिपोर्ट न किया गया flag—दोनों ही अयोग्य हैं।
6. probe सफल होता है। किसी model को उसके काम के आधार पर स्वीकार किया जाता है, flag के आधार पर नहीं: model
   flag को true बता सकता है, फिर भी tool का पूरा round trip विफल हो सकता है। chat पाठ
   के लिए छोटा जवाब और agent पाठ के लिए tool का पूरा round trip ज़रूरी है।

इसके बिना `--live` probe नहीं होता, इसलिए सबसे अच्छा नतीजा NOT EXECUTED
(`probe_not_run`या `sdk_not_installed` होता है, जब SDK मौजूद नहीं होता). केवल सफल
probe को ACCEPTED माना जाता है। अस्वीकृति का कारण हमेशा NOT EXECUTED कारण पर प्राथमिकता रखता है, और दोनों
सूचीबद्ध होते हैं।

यहाँ कोई alias न मिलना अस्वीकृति है। पाठ में, alias को run
के समय code में resolve करें और स्पष्ट संदेश के साथ छोड़ दें; कभी भी दूसरा model न चुनें।

### catalog सहेजें

यह tool, Foundry Local CLI से सहेजी गई दो फ़ाइलों से catalog पढ़ता है:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

उस CLI का पहला run, Foundry Local service शुरू करता है और execution
providers डाउनलोड कर सकता है। preflight कभी CLI नहीं चलाता। Windows PowerShell 5.1
जब आप `>`से redirect करते हैं, तो UTF-16 लिखता है; tool केवल UTF-8 पढ़ता है और
`catalog_unreadable` अंदाज़ा लगाने के बजाय इसकी सूचना देता है।

### इसे चलाएँ

ऐसे alias पर agent पाठ, जिसका catalog flag false है:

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

जाँची गई तारीख, UTC में आज की तारीख है। इस machine पर Foundry Local नहीं है, इसलिए
अस्वीकृति को NOT EXECUTED कारण के साथ सूचीबद्ध किया गया है। ऐसा alias जो
Foundry Local के बिना machine पर सभी catalog जाँचें पास करता है, NOT EXECUTED होता है, जो
कभी विफलता नहीं और न ही download है:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python और SDK

| Python | इंस्टॉल किया गया SDK | नतीजा |
|---|---|---|
| 3.11 से 3.14 | `foundry-local-sdk` 2.4.1 | catalog जाँचों के साथ आगे बढ़ें। |
| 3.11 से 3.14 | कोई भी अन्य version | REJECTED, `sdk_outside_pin`. |
| 3.11 से 3.14 | कोई नहीं | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 या बाद का, अथवा 3.11 से कम | कुछ भी | REJECTED, `python_version_unsupported`. |

पाठ की requirements में SDK को इस तरह pin करें:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 और 2.5.0 wheels में `Requires-Python: <3.15,>=3.11`घोषित है। इसके बिना
Python 3.15 पर pip चुपचाप पुराने 1.2.x संस्करण पर चला जाता है (1.2.4 को
देखा गया) विफल होने के बजाय। इसे जोड़ने पर pip स्पष्ट रूप से विफल होता है। कभी न चलाएँ
`pip install foundry-local`: वह नाम किसी असंबंधित तृतीय-पक्ष placeholder का है।
अपने संगठन के स्वीकृत package स्रोत से इंस्टॉल करें। preflight, pip से
ज़्यादा सख्त है `==`: कोई pre-release, post-release या local version, जैसे
`2.4.1+cpu` अस्वीकार `sdk_outside_pin`.

pin चुने जाने के समय दर्ज smoke tests में दिखा कि आधिकारिक weather tool
flow ने सही जवाब दिया, जब `qwen2.5-0.5b` SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
और 2.4.1 पर चलाया गया, जबकि SDK 2.5.0 ने इसे अस्वीकार कर दिया। pin बदलने से पहले
live probe चलाएँ।

### Live probe

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

के साथ `--live` और कोई catalog फ़ाइल न होने पर, alias और variant सूचियाँ
इंस्टॉल किए गए SDK से आती हैं। दोनों catalog फ़ाइलें होने पर, catalog फ़ाइलों से मिलता है और SDK
का उपयोग केवल probe के लिए होता है। `--cache-dir` SDK को model cache पर निर्देशित करता है।

- variant पहले से local cache में होना चाहिए। cache में न मौजूद variant को
  छोड़ दिया जाता है (NOT EXECUTED, `probe_skipped`) और कभी डाउनलोड नहीं किया जाता।
- chat पाठ 1 से 40 शब्दों के जवाब के साथ पास होता है।
- agent पाठ, read-only tool के साथ round trip पास करता है,
  `lookup_course_topic`: model को tool बुलाना होगा, सही नाम और
  मान्य arguments का उपयोग करना होगा, lookup में विषय मिलना चाहिए, और अंतिम जवाब में
  नतीजे का उपयोग होना चाहिए।
- probe की त्रुटि का पाठ 500 अक्षरों तक सीमित किया जाता है। इसमें local paths हो सकते हैं, इसलिए
  साझा करने से पहले इसे पढ़ें।
- preflight कभी ऐसे SDK functions को नहीं बुलाता जो model या
  execution providers डाउनलोड करते हों, model पंजीकृत करते हों या web service शुरू करते हों। code में
  इनमें से किसी नाम के आने पर test विफल हो जाता है।
- वास्तविक SDK के विरुद्ध live path नहीं चलाया गया है। इस फ़ाइल के अंत में देखें।

### Local-model का जीवनचक्र

Foundry Local के जीवनचक्र या उसे बंद करने की कोई नीति नहीं मिली। pull request में
जाँची गई तारीख और स्रोतों के साथ “कोई सूचना नहीं मिली” दर्ज करें, और
प्रकाशन से पहले तथा हर महीने फिर से जाँचें। preflight आपके लिए यह नहीं कर सकता।
यह केवल यह देख सकता है कि कोई alias catalog से हट गया है (`alias_missing`).

एक `phi-3` alias चेतावनी जोड़ता है `older_family`: नए
नमूनों में नया family पसंद करें। यह नवीनता से जुड़ी प्राथमिकता है, बंद करने की सूचना नहीं, और चेतावनी
कभी भी निर्णय नहीं बदलती।

## नियम और उनके tests

हर नियम, NOT EXECUTED कारण और चेतावनी के लिए एक test है, जिसका नाम `test_` और उसका
code है। `tests/test_guards.py` में मौजूद guard test विफल हो जाता है, यदि ये तालिकाएँ और
code आपस में मेल न खाएँ।

### जीवनचक्र के नियम

| नियम | प्रकार | इसका अर्थ | Test |
|---|---|---|---|
| `inventory_incomplete` | सत्यापित नहीं | नमूने का path, model, location या deployment प्रकार मौजूद नहीं है। | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | सत्यापित नहीं | version खाली है, latest, default या auto है—समीक्षा किया गया सटीक version नहीं। | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | बहिष्कृत | deployment, समीक्षा किए गए version से अलग version पर resolve होता है। | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | बहिष्कृत | upgrade नीति deployment को किसी अन्य version पर ले जा सकती है। | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | सत्यापित नहीं | कोई upgrade नीति दर्ज नहीं है। | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | सत्यापित नहीं | इस model और version के लिए कोई जीवनचक्र रिकॉर्ड नहीं है। | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | सत्यापित नहीं | रिकॉर्ड किसी अन्य location को कवर करते हैं, इसलिए इस location के लिए कुछ भी प्रमाणित नहीं है। | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | सत्यापित नहीं | रिकॉर्ड किसी अन्य deployment प्रकार को कवर करते हैं, इसलिए इस प्रकार के लिए कुछ भी प्रमाणित नहीं है। | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | सत्यापित नहीं | एक ही tuple के दो रिकॉर्ड, stage या तारीखों के बारे में असहमत हैं। | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | बहिष्कृत | stage preview है। | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | बहिष्कृत | stage legacy है। | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | बहिष्कृत | stage deprecating, deprecated या retired है। | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | सत्यापित नहीं | stage आम तौर पर उपलब्ध नहीं है और न ही ऐसा stage है जिसे preflight पहचानता हो (उदाहरण के लिए Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | सत्यापित नहीं | deprecation की तारीख मौजूद नहीं है या तारीख नहीं है। | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | सत्यापित नहीं | retirement की तारीख मौजूद नहीं है या तारीख नहीं है। | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | बहिष्कृत | deprecation cutoff की तारीख पर या उससे पहले है (जब तारीख एक निचली सीमा हो, तो सत्यापित नहीं). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | बहिष्कृत | retirement cutoff की तारीख पर या उससे पहले है (जब तारीख एक निचली सीमा हो, तो सत्यापित नहीं). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | सत्यापित नहीं | निचली सीमा केवल public cloud और ऐसे model के लिए मान्य है जिसे fine-tune नहीं किया गया हो। | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | सत्यापित नहीं | किसी milestone के प्रमाण-पाठ में यह नहीं बताया गया है कि उसकी तारीख कहाँ से आई। | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | सत्यापित नहीं | रिकॉर्ड में कोई स्रोत सूचीबद्ध नहीं है। | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | सत्यापित नहीं | UTC जाँच की तारीख मौजूद नहीं है, तारीख नहीं है या संदर्भ तारीख के बाद की है। | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | सत्यापित नहीं | जाँच, संदर्भ तारीख से एक कैलेंडर महीने से भी अधिक पुरानी है। | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | बहिष्कृत, या निर्भरता होने पर सत्यापित नहीं | एक छिपी हुई निर्भरता (grader, tool model, agent definition, router) उसी नियमों पर विफल हुआ। | `LifecycleRuleTests.test_ineligible_dependency` |

### जीवनचक्र: NOT EXECUTED

| कारण | प्रकार | इसका अर्थ | Test |
|---|---|---|---|
| `no_inventory` | निष्पादित नहीं | inventory में कोई भेजा गया नमूना सूचीबद्ध नहीं है, इसलिए कुछ भी जाँचा नहीं गया। | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | निष्पादित नहीं | जीवनचक्र रिकॉर्ड नहीं हैं, इसलिए कुछ भी प्रमाणित नहीं किया जा सकता। | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | निष्पादित नहीं | साइन इन किए बिना जीवनचक्र डेटा export किया गया था; यह प्रमाण नहीं है। | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | निष्पादित नहीं | डेटा फ़ाइल मौजूद नहीं है, UTF-8 JSON नहीं है या उसका आकार सही नहीं है। | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local के नियम

| नियम | प्रकार | इसका अर्थ | Test |
|---|---|---|---|
| `python_version_unsupported` | अस्वीकृत | Python, 3.11 से 3.14 के बाहर है, जो pin किए गए SDK की सीमा है। | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | अस्वीकृत | इंस्टॉल किया गया foundry-local-sdk, pin की गई release से बिल्कुल मेल नहीं खाता। | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | अस्वीकृत | alias catalog में नहीं है। इसके बदले कोई दूसरा model नहीं चुना जाता। | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | अस्वीकृत | alias रिकॉर्ड या उसका CPU variant Public स्रोत से नहीं है। | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | अस्वीकृत | लाइसेंस मौजूद नहीं है या apache-2.0 अथवा MIT नहीं है। | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | अस्वीकृत | alias में CPU variant नहीं है। | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | अस्वीकृत | CPU variant में download size सूचीबद्ध नहीं है। | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | अस्वीकृत | एजेंट पाठ के लिए टूल कॉलिंग आवश्यक है और कैटलॉग फ़्लैग false है। | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | अस्वीकृत | एजेंट पाठ के लिए टूल कॉलिंग आवश्यक है और कैटलॉग में कोई फ़्लैग नहीं है। | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | अस्वीकृत | जाँच चली और मॉडल उसमें सफल नहीं हुआ, फ़्लैग चाहे जो भी कहे। | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: निष्पादित नहीं हुआ

| कारण | प्रकार | इसका अर्थ | परीक्षण |
|---|---|---|---|
| `sdk_not_installed` | निष्पादित नहीं हुआ | foundry-local-sdk इंस्टॉल नहीं है, इसलिए यहाँ Foundry Local उपलब्ध नहीं है। | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | निष्पादित नहीं हुआ | कैटलॉग डेटा नहीं दिया गया। दोनों कैटलॉग फ़ाइलें दें या --live का उपयोग करें। | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | निष्पादित नहीं हुआ | कैटलॉग फ़ाइल गुम है, UTF-8 JSON नहीं है या उसका आकार गलत है। | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | निष्पादित नहीं हुआ | लाइव जाँच का अनुरोध नहीं किया गया। --live दें और वैरिएंट को कैश में रखें। | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | निष्पादित नहीं हुआ | वैरिएंट स्थानीय मॉडल कैश में नहीं है; यह प्रीफ़्लाइट कभी डाउनलोड नहीं करता। | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | निष्पादित नहीं हुआ | लाइव रनटाइम खोला नहीं जा सका। | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: चेतावनियाँ

| चेतावनी | प्रकार | इसका अर्थ | परीक्षण |
|---|---|---|---|
| `older_family` | चेतावनी | phi-3 परिवार पुराना है; नए नमूनों में नए परिवार को प्राथमिकता देनी चाहिए। | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | चेतावनी | जाँच पूरी हुई, लेकिन SDK बंद करने में विफलता हुई। | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## अन्य मामले और उनके परीक्षण

| मामला | परीक्षण |
|---|---|
| दोनों माइलस्टोन बाद के हों, ऐसा साक्ष्ययुक्त पात्र टपल स्वीकार किया जाता है | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| कटऑफ़ की तारीख़ पर पड़ने वाला माइलस्टोन अस्वीकार किया जाता है | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| कटऑफ़ के एक दिन बाद की निचली सीमा स्वीकार की जाती है | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| विंडो के भीतर पड़ने वाला कोई भी माइलस्टोन नमूने को अस्वीकार करता है | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| कटऑफ़ को महीने के अंत तक सीमित किया जाता है | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` संस्करण 2025-12-11, जिसकी सेवा-निवृत्ति 2027-06-08 को है | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` संस्करण 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| ऐसी पदावनति जो केवल फ़ुटनोट में दिखाई गई हो | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| अस्वीकृति का प्रत्येक फ़िक्स्चर अपने ही नियम को सक्रिय करता है | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| पहले से पदावनत ग्रेडर नमूने को अस्वीकार करता है | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| बिना प्रमाणीकरण वाला निर्यात निष्पादित नहीं हुआ | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| हर लाइफ़साइकल परिणाम में नेटवर्क कॉल की संख्या शून्य बताई जाती है | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| चैट पाठ केवल सफल जाँच के बाद स्वीकार किया जाता है | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| एजेंट पाठ केवल सफल टूल राउंड ट्रिप के बाद स्वीकार किया जाता है | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| जिस मशीन पर Foundry Local नहीं है, वहाँ निष्पादन नहीं होता और कुछ भी नहीं खोला जाता | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| लाइव रन बिना कैश वाले वैरिएंट को नहीं छूता | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## फ़िक्स्चर

सभी फ़िक्स्चर ऑफ़लाइन JSON हैं, जिनमें एक `description`. इनमें किसी में भी कोई टेनेंट,
सब्सक्रिप्शन, डिप्लॉयमेंट नाम, कुंजी या एंडपॉइंट नहीं है।

| फ़िक्स्चर | सामग्री |
|---|---|
| `lifecycle/records.json` | लाइफ़साइकल रिकॉर्ड। `gpt-5.2`, `gpt-4o-mini` और `mistral-document-ai-2512` रिकॉर्ड में क्षेत्रीय मॉडल सूची और 2026-12-11 की सेवा-निवृत्ति अनुसूची से पढ़े गए मान हैं (यह `gpt-5.2` पदावनति की एक निचली सीमा है). प्रत्येक `example-*` रिकॉर्ड SYNTHETIC है। |
| `lifecycle/records_unauthenticated.json` | बिना साइन इन किए निर्यात करने का प्रयास। |
| `lifecycle/inventory_eligible.json` | 2026-12-11 को स्वीकार किए गए SYNTHETIC नमूने। |
| `lifecycle/inventory_regression.json` | तीन रिग्रेशन नमूने, सभी 2026-12-11 को अस्वीकृत। |
| `lifecycle/inventory_rejections.json` | SYNTHETIC नमूने, जिनमें से हर एक एक नियम को सक्रिय करता है। |
| `lifecycle/inventory_empty.json` | कोई नमूना नहीं: निष्पादित नहीं हुआ। |
| `foundry_local/aliases.json` | का आकार `foundry model list -o json`: वास्तविक निर्यात से कॉपी किए गए नौ रिकॉर्ड और तीन SYNTHETIC `example-*` स्रोत, लाइसेंस और आकार के नियमों के लिए रिकॉर्ड। |
| `foundry_local/variants.json` | का आकार `foundry model list --variants -o json`, वास्तविक और SYNTHETIC का वही विभाजन रखते हुए। |
| `foundry_local/environments.json` | नामित Python और SDK संयोजन, जिनमें Python 3.15 और SDK 2.5.0 तथा 1.2.4 शामिल हैं। ये विवरण हैं, वास्तविक इंटरप्रेटर नहीं। |
| `foundry_local/probe_results.json` | परीक्षण के लिए उपयोग किए गए प्रोब परिणाम। दोनों विफलताएँ SDK 2.5.0 से दर्ज की गई हैं; सफल और कैश में न होने वाले आकार बनाए गए हैं। |

सूचियों में दिए गए पथ प्लेसहोल्डर हैं, इस रिपॉज़िटरी की फ़ाइलें नहीं।
वास्तविक रिकॉर्ड की तारीख़ें 2026-12-11 को पढ़ी गई थीं और वे पुरानी पड़ जाएँगी: इन्हें स्रोतों से
ताज़ा करें, इससे पहले कि किसी नए निर्णय के लिए इन पर भरोसा करें।

## क्या सत्यापित नहीं किया गया

- वास्तविक SDK के विरुद्ध लाइव Foundry Local प्रोब नहीं चलाया गया है। परीक्षण
  इसे केवल नकली SDK के ज़रिए जाँचते हैं (`tests/_fake_sdk.py`).
- यह सत्यापित नहीं है कि SDK को शुरू करने या उसका कैटलॉग सूचीबद्ध करने पर
  नेटवर्क अनुरोध होते हैं या नहीं। मानें कि `--live` नेटवर्क का उपयोग कर सकता है।
- SDK कैटलॉग का `Public` स्रोत से मैप होना सत्यापित नहीं है। एक
  दर्ज रन में SDK ने 52 उपनाम सूचीबद्ध किए, जबकि CLI ने 53 सूचीबद्ध किए; इसमें
  `deepseek-r1-1.5b`नहीं था। लाइव कैटलॉग उस उपनाम को `alias_missing` और एक
  CLI निर्यात को `no_cpu_variant`बताता है। दोनों अस्वीकार करते हैं।
- के आउटपुट आकार `az cognitiveservices model list` और उस कमांड का, जो
  डिप्लॉयमेंट सूचीबद्ध करता है, सत्यापित नहीं है।
- दर्ज विफलताएँ SDK 2.5.0 का उपयोग करती हैं, पिन किए गए 2.4.1 का नहीं।
  `lookup_course_topic` प्रोब 2.4.1 पर नहीं चलाया गया है।
- यह माना गया है कि हर उपनाम के लिए एक CPU वैरिएंट है: सूची में सबसे पहला।
- बिना ऑफ़सेट की तारीख़ और समय को UTC माना जाता है।
- गार्ड परीक्षण चेतावनी देने वाले ट्रिपवायर हैं, प्रमाण नहीं। वे इम्पोर्ट और नाम देखते हैं और
  यह नहीं दिखा सकते कि कोई कोड पथ नेटवर्क तक नहीं पहुँचता।
- परीक्षण केवल Windows पर, Python 3.10 से 3.15.2 तक चलाए गए। Python 3.15
  के मामले में Foundry Local प्रीफ़्लाइट की जाँच वर्णित परिवेश से की गई है,
  वास्तविक 3.15 इंटरप्रेटर पर SDK के साथ नहीं, क्योंकि पिन किया गया SDK
  3.15 का समर्थन नहीं करता।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->