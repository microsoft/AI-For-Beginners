# Python संगतता जाँचकर्ता

Python संस्करण बदलने से पहले इस फ़ोल्डर का उपयोग इस सवाल का जवाब पाने के लिए करें
पाठ्यक्रम में: **क्या किसी lane की हर requirement फ़ाइल को
उस Python पर wheels से इंस्टॉल किया जा सकता है?**

यह जाँचकर्ता pip के resolver से पूछता है। यह कभी कोई पैकेज इंस्टॉल नहीं करता, स्रोत से कुछ भी बिल्ड नहीं करता
और notebook कोड नहीं चलाता। इसलिए एक Python वाला लैपटॉप Windows और
Linux पर Python 3.11, 3.12, 3.13, 3.14 और 3.15 की जाँच कर सकता है। लक्ष्य Python बस एक संख्या है, जिसके बारे में pip को बताया जाता है।
लक्ष्य Python बस एक संख्या है, जिसके बारे में pip को बताया जाता है।

> **मेंटेनर की समीक्षा के लिए मसौदा.** इस फ़ोल्डर की कोई चीज़ CI में नहीं चलती।
> में मौजूद वर्कफ़्लो `ci-draft/` को `.github/` जानबूझकर बाहर रखा गया है।

## इस फ़ोल्डर में क्या है

| पथ | उद्देश्य |
|---|---|
| `check_lane.py` | जाँचकर्ता। यह केवल Python की मानक लाइब्रेरी का उपयोग करता है। |
| `lanes.json` | Lane की परिभाषाएँ, requirement सेट, प्लेटफ़ॉर्म और अपेक्षित-विफलता सूची। |
| `fixtures/` | रिकॉर्ड किए गए resolver रन, ताकि परीक्षण और `--from-fixtures` ऑफ़लाइन चल सकें। |
| `tests/` | ऑफ़लाइन यूनिट परीक्षण। ये कभी pip शुरू नहीं करते। |
| `ci-draft/lane-checks.yml` | GitHub Actions वर्कफ़्लो का मसौदा, सक्रिय नहीं। |

## एक lane चलाएँ

1. repository के root से, जाँचकर्ता के लिए एक छोटा environment बनाएँ। इस्तेमाल करें
   Python 3.10 या नया: यूनिट परीक्षण 3.10, 3.11, 3.12, 3.13, 3.14
   और 3.15 पर पास होते हैं, जबकि पुराने संस्करणों को आज़माया नहीं गया। Lane का Python इंस्टॉल होना
   ज़रूरी नहीं है।

   ```powershell
   python -m venv .venv-compat
   ```

   Linux या macOS पर इस्तेमाल करें `python3 -m venv .venv-compat`, और चलाएँ
   `./.venv-compat/bin/python` जहाँ नीचे दिए गए कमांड में
   `.\.venv-compat\Scripts\python.exe`दिखाया गया हो। जाँचकर्ता को pip का `--report`
   विकल्प चाहिए और इसका परीक्षण केवल pip 26.1 और 26.3 के साथ किया गया है, इसलिए pip 26 या नया इस्तेमाल करें।

2. एक lane या सभी lanes की जाँच करें:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. हर requirement फ़ाइल के लिए स्थिति वाली पंक्ति पढ़ें (नीचे दी गई तालिका देखें)।
   exit code है `0` जब हर फ़ाइल resolve हो जाए या अपेक्षित रूप से विफल हो, `1`
   जब lane की जाँच विफल हो, और `2` जब टूल,
   index या `lanes.json`में कुछ गड़बड़ हो। `2` यह lane के बारे में कोई प्रमाण नहीं है: इसे फिर चलाएँ।

pip पैकेज index को यहाँ से पढ़ता है **आपका अपना pip कॉन्फ़िगरेशन**. जाँचकर्ता
कोई index विकल्प स्वीकार नहीं करता, index का पता कभी प्रिंट नहीं करता और उसे किसी फ़ाइल में कभी नहीं लिखता। इस
फ़ोल्डर की किसी भी फ़ाइल में index का पता, token या credential न जोड़ें।
इस फ़ोल्डर की किसी भी फ़ाइल में index का पता, token या credential न जोड़ें।

## नतीजा पढ़ें

| स्थिति | अर्थ |
|---|---|
| `RESOLVES` | pip को इस Python और प्लेटफ़ॉर्म के लिए हर पैकेज का wheel मिल गया। |
| `NO WHEEL FOR <platform>` | कम-से-कम एक requirement के लिए इंस्टॉल किया जा सकने वाला wheel नहीं है। अवरोधक वाली पंक्तियों में पैकेज, संस्करण और कारण का नाम दिया जाता है (उदाहरण के लिए `Requires-Python`, इस tag के लिए कोई wheel नहीं, या केवल release candidate). |
| `CONFLICT` | हर पैकेज के लिए wheel मौजूद है, लेकिन सभी pins एक साथ पूरी नहीं हो सकतीं। परस्पर विरोधी पैकेजों के नाम दिए गए हैं। |
| `EXPECTED-FAIL` | यह सेट विफल होता है, जैसा `lanes.json` कहता है, और कारण प्रिंट किया जाता है। |
| `UNEXPECTED-PASS` | अपेक्षित विफलता के रूप में सूचीबद्ध एक सेट अब resolve हो जाता है। उसे यहाँ से हटाएँ `expected_fail` और जश्न मनाएँ। |
| `ERROR` | टूल या index में समस्या थी (समय-सीमा समाप्त, HTTP त्रुटि). फिर से चलाएँ। |

पैकेज तालिका हर resolve हुए पैकेज का नाम, संस्करण और wheel tag दिखाती है।
एक `*` उस पैकेज को दर्शाता है जिसका उल्लेख requirement फ़ाइल में है। बाकी पैकेज
dependencies के रूप में आए।

एक अवरोधक जिस पर `(needed by <package>)` का निशान हो, वह dependency है जिसे pip ने
किसी दूसरे पैकेज के ज़रिए पूरा किया। pip की छोड़े गए releases वाली टिप्पणी यह नहीं बताती कि हर release किस project का है, इसलिए जाँचकर्ता ऐसी टिप्पणी का उपयोग ऐसे अवरोधक के लिए नहीं करता,
और न ही कई requirements के एक साथ चलने पर मिली किसी अवरोधक के लिए। यह रिपोर्ट करता है
जब तक pip स्वयं यह न कहे कि पैकेज को अलग
`no-wheel` Python की ज़रूरत है। जाँचकर्ता इस टिप्पणी का उपयोग केवल तब करता है जब वह pip से एक requirement
के बारे में अकेले पूछता है। यही वजह है कि
जो उन अकेली-requirement वाली जाँचों को छोड़ देता है, `--no-diagnose`वह ऐसा पैकेज दिखाता है जिसके नवीनतम release को अलग Python चाहिए
यह पाने के लिए कि एक Python के लिए पूरी स्थिति क्या है, सीधे किसी requirement फ़ाइल की जाँच करें: `no-wheel`.

यह पाने के लिए कि एक Python के लिए पूरी स्थिति क्या है, सीधे किसी requirement फ़ाइल की जाँच करें:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

कई Python और प्लेटफ़ॉर्म की matrix भरने के लिए (इसमें थोड़ा समय लगता है;
`--record` हर cell को सहेजता है, और `--reuse` पहले से सहेजे गए cell छोड़ देता है):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

इस्तेमाल करें `--list` हर requirement सेट, प्लेटफ़ॉर्म और lane देखने के लिए।

## यह कैसे काम करता है

हर cell के लिए (एक requirement सेट, एक Python, एक प्लेटफ़ॉर्म) जाँचकर्ता यह चलाता है

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

और pip के आउटपुट से JSON रिपोर्ट पढ़ता है। कुछ भी इंस्टॉल नहीं होता, और
रिपोर्ट (जिसमें डाउनलोड के पते होते हैं) को मेमोरी में छोटा किया जाता है, इसलिए वे
पते कभी किसी फ़ाइल तक नहीं पहुँचते।

- **यह कम खर्चीला क्यों है:** index पैकेज का metadata देता है, इसलिए pip उन्हें resolve करने के लिए बड़े
  wheels डाउनलोड नहीं करता।
- **क्यों `--only-binary=:all:`:** पाठ्यक्रम को सीखने वाले के लैपटॉप पर पैकेज compile नहीं करने चाहिए। जिस पैकेज का केवल source release उपलब्ध हो, उसे “wheel नहीं” माना जाता है।
  पाठ्यक्रम को सीखने वाले के लैपटॉप पर पैकेज compile नहीं करने चाहिए। जिस पैकेज का केवल source release उपलब्ध हो, उसे “wheel नहीं” माना जाता है।
- **Environment markers:** जाँचकर्ता pip को बताता है कि लक्ष्य प्लेटफ़ॉर्म पर कौन-से `sys_platform`,
  `os_name` और उनसे मिलते-जुलते मान लागू होते हैं। केवल
  में सूचीबद्ध markers `allowed_marker_overrides` को override किया जा सकता है।
- **छोड़ी गई पंक्तियाँ:** अगर किसी पंक्ति का अपना marker लक्ष्य Python पर false हो (उदाहरण के लिए
  मिसाल के तौर पर `foundry-local-sdk>=2.5.0; python_version < "3.15"` 3.15 पर जाँचा गया),
  तो pip उस पंक्ति को बिना किसी त्रुटि के छोड़ देता है। जाँचकर्ता हर छोड़ी गई पंक्ति के लिए एक `note:` प्रिंट करता है
  ताकि किसी marker की वजह से अनजाने में कोई wheel न मिलने की बात छिप न जाए। pip को
  स्पष्ट रूप से विफल करने के लिए, बिना marker के एक साधारण न्यूनतम संस्करण सीमा रखें।
- **समस्या का कारण ढूँढ़ना:** जब पूरी फ़ाइल विफल होती है, तो जाँचकर्ता हर
  requirement को अकेले जाँचता है, विफल होने वालों को हटाता है और बाकी को फिर resolve करता है।
  इसी तरह एक lane रन कई अवरोधकों के नाम बता सकता है (और असली टकराव
  को wheel न मिलने से अलग पहचाना जा सकता है).
- **Release candidates:** अगर केवल pre-release ही इंस्टॉल किया जा सकता है, तो स्थिति
  है `NO WHEEL` जब तक सेट में `pre` की माँग न हो `lanes.json`.

### प्लेटफ़ॉर्म

| इस नाम से `lanes.json` | इसका अर्थ |
|---|---|
| `win_amd64` | x86-64 पर Windows। |
| `manylinux2014_x86_64` | सबसे पुराने आम wheel tag वाला Linux। |
| `manylinux_2_28_x86_64` | मौजूदा glibc वाला Linux। Linux lanes के लिए इसे इस्तेमाल करें: NumPy 2.3 और नए संस्करण केवल `manylinux_2_27` और `manylinux_2_28` wheels प्रकाशित करते हैं, इसलिए `manylinux2014_x86_64` उनके लिए गलत “wheel नहीं” नतीजे दिखाता है। |
| `macosx_14_0_arm64` | Apple silicon पर macOS। |

## एक lane बदलें

सारी चीज़ें यहाँ हैं `lanes.json`.

1. Requirement सेट जोड़ने के लिए, यहाँ एक entry जोड़ें `requirement_sets`. उसे जोड़ें
   किसी फ़ाइल से (`"file": "requirements.txt"`), किसी conda फ़ाइल की `pip:` सूची से
   (`"file": "environment.yml", "section": "pip"`), या पंक्तियों को सीधे सूचीबद्ध करें
   (`"inline": ["numpy>=2"]`).
2. किसी lane में उसका उपयोग करने के लिए, उसका नाम lane की `sets`में जोड़ें। वे सेट resolve होने चाहिए।
3. किसी ज्ञात समस्या को दर्ज करने के लिए, सेट को यहाँ ले जाएँ `expected_fail` और शामिल करें
   पैकेजों के नाम और कम-से-कम एक वाक्य का कारण:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Lane फिर चलाएँ। जब कोई अवरोधक दूर हो जाएगा, तो आपको यह दिखेगा `UNEXPECTED-PASS`,
   जो अपडेट करने का संकेत है `lanes.json` और योजना को।

## परीक्षणों के लिए रन रिकॉर्ड करें

Fixtures, resolver के वे जवाब हैं जिनमें हर पता हटा दिया गया है। हर pip
रन के लिए एक fixture में requirement पंक्तियाँ, exit code, pip का त्रुटि-पाठ और
एक छोटी की गई रिपोर्ट रहती है: पैकेज का नाम, संस्करण, wheel फ़ाइल का नाम और यह कि उसे
अनुरोध किया गया था, yanked किया गया था या `Requires-Python`से सीमित किया गया था। इसमें डाउनलोड का कोई
पता, फ़ाइल hash, index का पता या स्थानीय पथ नहीं रखा जाता। इन्हें फिर से रिकॉर्ड करें
जब आप `lanes.json` या कोई requirement फ़ाइल बदलें:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

बिना pip या नेटवर्क के दोबारा चलाएँ:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

जब requirement पंक्तियाँ, Python संस्करण,
प्लेटफ़ॉर्म या marker overrides बदल गए हों, तो fixture “stale” होता है। अनुमान लगाने के बजाय जाँचकर्ता यह बताता है।
प्लेटफ़ॉर्म या marker overrides बदल गए हों, तो fixture “stale” होता है। अनुमान लगाने के बजाय जाँचकर्ता यह बताता है।

## परीक्षण चलाएँ

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

परीक्षण ऑफ़लाइन चलते हैं। वे यह भी जाँचते हैं कि भेजी गई किसी फ़ाइल में URL,
डाउनलोड लिंक, फ़ाइल hash या स्थानीय पथ मौजूद न हो।

## जाँचकर्ता आपको क्या नहीं बता सकता

- **Conda पैकेज.** `pytorch`, `torchvision` और `opencv` conda फ़ाइलों में
  pip पैकेज नहीं हैं और उनकी जाँच नहीं होती।
  `conda-pins-proxy` सेट केवल pip से उन्हीं संस्करण pins के बारे में पूछता है
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` और इसी तरह)। Conda
  बिल्ड अलग-अलग हैं, इसलिए उस सेट को संकेत मानें, प्रमाण नहीं।
- **क्या कोड चलता है.** Resolve हुआ सेट भी import या चलाने के
  समय विफल हो सकता है। इस्तेमाल करें `etc/notebook-tests` notebook चलाने के लिए।
- **अपस्ट्रीम की वास्तविक स्थिति.** नतीजा उस पैकेज index का वर्णन करता है जिसे आपका pip
  इस्तेमाल करने के लिए कॉन्फ़िगर किया गया है। किसी दूसरे index पर नया wheel हो सकता है, और कोई index
  सार्वजनिक registry से पीछे रह सकता है।
- **सार्वजनिक CI.** GitHub-hosted runners सार्वजनिक registry का उपयोग करते हैं। वहाँ सफल रन
  दिखाता है कि सार्वजनिक registry क्या उपलब्ध कराती है। इससे यह साबित नहीं होता कि
  आपकी मशीन का index भी वही फ़ाइलें उपलब्ध कराता है।
- **Git से इंस्टॉल होने वाले पैकेज.** URL या पथ वाली requirement पंक्तियाँ
  जानबूझकर अस्वीकार की जाती हैं, ताकि कोई requirement फ़ाइल जाँचकर्ता को किसी दूसरे index पर न भेज सके।

अगर आप कोई रन बीच में रोक दें, तो उसके द्वारा छोड़ा गया `.compat-check-work` फ़ोल्डर मिटा दें
या कोई दूसरी जगह चुनें `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->