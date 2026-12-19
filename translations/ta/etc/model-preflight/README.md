# மாடல் முன்சரிபார்ப்புகள்

ஒரு பங்களிப்பாளர் தேதியிட்ட ஆதாரத்துடன், ஒரு
மாடலைப் பாடத்தில் பயன்படுத்தலாம் என்பதைக் காட்ட உதவும் இரண்டு எளிய சரிபார்ப்புகள். மாடலைச் சார்ந்த மாதிரி
ஒன்றிணைக்கப்படுவதற்கு அல்லது வெளியிடப்படுவதற்கு முன் ஒன்றை இயக்கி, அதன் வெளியீட்டை pull request உடன் வைத்திருங்கள்.

| கருவி | இது பதிலளிக்கும் கேள்வி | கோப்பு |
|---|---|---|
| வாழ்நாள் முன்சரிபார்ப்பு | இந்தக் குறிப்பிட்ட பதிப்பு, பகுதி மற்றும் வரிசைப்படுத்தல் வகையிலுள்ள இந்தக் கிளவுட் மாடல், மதிப்பாய்வு தேதியிலிருந்து ஆறு காலண்டர் மாதங்களுக்குப் பிறகும் வழங்கப்படுமா? | `lifecycle_preflight.py` |
| Foundry Local முன்சரிபார்ப்பு | பொருத்தப்பட்ட SDK கொண்ட கணினியில், இந்த Foundry Local மாற்றுப்பெயரைப் பாடத்தில் பயன்படுத்தலாமா? | `foundry_local_preflight.py` |

இரண்டு கருவிகளும் Python தரநிலை நூலகத்தை மட்டுமே பயன்படுத்துகின்றன. ஒவ்வொன்றும் எளிய
செயல்பாடுகளின் தொகுப்பாகும். இவை குறிப்பு தேதியையும் தரவையும் பெற்று, காரணங்களுடன் ஒரு முடிவை வழங்குகின்றன; இதனுடன் ஒரு எளிய கட்டளை வரி இடைமுகமும் உள்ளது. வாழ்நாள் முன்சரிபார்ப்பு, நீங்கள் வழங்கும் இரண்டு JSON கோப்புகளைப் படித்து, பிணைய அழைப்புகள் எதையும் செய்யாது. Foundry Local முன்சரிபார்ப்பு,
சேமிக்கப்பட்ட பட்டியல் கோப்புகளைப் படிக்கிறது; விருப்பத்தேர்வான
சோதனை மட்டும்
நிறுவப்பட்ட SDK-ஐப் பயன்படுத்துகிறது. `--live` இரு கருவிகளும் மாடலைப் பதிவிறக்கவோ Foundry Local சேவையைத் தொடங்கவோ செய்யாது.
வெளியேறும் குறியீடு

| முடிவு | பொருள் | பொருள் |
|---|---|---|
| 0 | ஏற்கப்பட்டது | ஒவ்வொரு உருப்படியும் ஒவ்வொரு விதியிலும் தேர்ச்சி பெற்றது. |
| 1 | நிராகரிக்கப்பட்டது | குறைந்தது ஒரு விதியாவது ஓர் உருப்படியை நிராகரித்தது. |
| 2 | செயல்படுத்தப்படவில்லை | எதுவும் நிரூபிக்கப்படவில்லை: தரவு, கருவிகள் அல்லது உள்நுழைவு எதுவும் இல்லை. இது தோல்வியுமல்ல, ஒப்புதலுமல்ல. பாகுபடுத்த முடியாத கட்டளை வரியும் 2 என்ற குறியீட்டுடன் வெளியேறும். |

ஒவ்வொரு கருவியும் அதன் JSON முடிவை stdout-இலும், சுருக்கமான விளக்கத்தை stderr-இலும் அச்சிடும். PowerShell-இல், வெளியேறும் குறியீட்டை
படித்து, வெளியேறும் குறியீட்டை `$LASTEXITCODE`. `--output PATH` மேலும் எழுதுகிறது
JSON-ஐ UTF-8 கோப்பில் எழுதுகிறது.

ஏற்றுக்கொள்ளப்பட்ட முடிவு என்பது தேதியிடப்பட்ட பதிவு மட்டுமே; அது உத்தரவாதமல்ல. வழங்குநர்கள் அவசரமாக நிறுத்துவது உட்பட,
அட்டவணையை மாற்றக்கூடும். ஒன்றிணைப்பதற்கு முன்பும் வெளியிடுவதற்கு முன்பும், அதன் பிறகு மாதந்தோறும், மேலும் வாழ்நாள் தொடர்பான அறிவிப்பு வந்தவுடனும் முன்சரிபார்ப்பை மீண்டும் இயக்குங்கள்.
"பாதுகாப்பான" மாடல்களின் பட்டியல் என்று எதுவும் திட்டமிட்டு வைக்கப்படவில்லை:
ஆதாரம் என்பதே முடிவு. இந்த முன்சரிபார்ப்புகள் அனுமதிகள், ஒதுக்கீடு,
இணைப்புகள் அல்லது கிளவுட் வரிசைப்படுத்தலின் கருவி ஆதரவைச் சரிபார்ப்பதில்லை.
சோதனைகளை இயக்குங்கள்

## சோதனைகளை இயக்குங்கள்

களஞ்சியத்தின் மூலக் கோப்புறையிலிருந்து:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

சோதனைகளுக்கு பிணையமோ, Azure சந்தாவோ, Foundry Local-ஓ தேவையில்லை. இவை
உள்ள கோப்புகளையும் `fixtures/` சோதனை மாற்றுப் பொருள்களையும் பயன்படுத்துகின்றன; முன்சரிபார்ப்பு பிணைய இணைப்பைத் திறந்தால் தோல்வியடையும். இவை Python 3.10, 3.11, 3.12, 3.13, 3.14 மற்றும் 3.15.2 ஆகியவற்றில் தேர்ச்சி பெறுகின்றன.
Windows-இல் மட்டும், 2026-12-12 அன்று இயக்கப்பட்டன
(சில சோதனைகள் குறுகிய காலத்திற்கான கோப்புறைகளைச் சோதனைக் கோப்புகளுக்கு அருகில் உருவாக்கி, அவற்றை நீக்குகின்றன; இடைநிறுத்தப்பட்ட இயக்கத்திற்குப் பிறகும் எஞ்சியவற்றை நீக்குங்கள்.)இடைநிறுத்தப்பட்ட இயக்கத்திற்குப் பிறகும் எஞ்சியவற்றை நீக்குங்கள். `scratch-*`
வாழ்நாள் முன்சரிபார்ப்பு
இடைநிறுத்தப்பட்ட இயக்கத்திற்குப் பிறகும் எஞ்சியவற்றை நீக்குங்கள்.

## வாழ்நாள் முன்சரிபார்ப்பு

### இது எதை முடிவுசெய்கிறது

வெளியிடப்படும் ஒவ்வொரு மாதிரிக்கும், மாடல், குறிப்பிட்ட பதிப்பு,
இடம், வரிசைப்படுத்தல் வகை மற்றும் மேம்படுத்தல் கொள்கை ஆகியவற்றின் தொகுப்பை முன்சரிபார்ப்பு எடுத்து, அதை வாழ்நாள் பதிவுடன் ஒப்பிடுகிறது.
மறைந்திருக்கும் சார்புகள் (மதிப்பீட்டாளர், கருவி மாடல், முகவர் வரையறை அல்லது
வழிப்படுத்தி) ஆகியவற்றுக்கும் இதே விதிகள் பொருந்தும்; தோல்வியடையும் சார்பு இருந்தால் மாதிரி நிராகரிக்கப்படும். வரிசைப்படுத்தல் பெயரோ சூழல் மாறியோ மாடலின் அடையாளமல்ல: அது எதற்குத் தீர்க்கப்படுகிறது என்பதைப் பதிவு செய்யுங்கள்.
வரிசைப்படுத்தல் பெயரோ சூழல் மாறியோ மாடலின் அடையாளமல்ல: அது எதற்குத் தீர்க்கப்படுகிறது என்பதைப் பதிவு செய்யுங்கள்.
வெட்டுத்தேதி என்பது குறிப்பு தேதியுடன் ஆறு காலண்டர் மாதங்களைக் கூட்டி, மாதத்தின் கடைசி நாளுக்குள் வரம்பிடுவதாகும்: 2026-12-11 என்றால் 2027-06-11; 2026-08-31 என்றால் 2027-02-28. ஒரு

மாதிரி, நீக்கல் தேதியும் ஓய்வுநீக்கத் தேதியும் வெட்டுத்தேதிக்குப் பிறகு இருந்தால் மட்டுமே ஏற்கப்படும்.
வெட்டுத்தேதியன்றே வரும் கட்டம் நிராகரிக்கப்படும். ஓய்வுநீக்கத்திற்குப் பிறகு, மாடலுக்கான கோரிக்கைகள்
கருவி பாதுகாப்பான பக்கத்திலேயே முடிவெடுக்கும். நிராகரிப்புக்கு இரண்டு வகைகள் உள்ளன:
வகை
எப்போது `410 Gone`.

பங்களிப்பாளர் என்ன செய்யலாம்

| வகை | எப்போது | பங்களிப்பாளர் என்ன செய்யலாம் |
|---|---|---|
| விலக்கப்பட்டது | மாடல் பொருந்தாது என்று ஆதாரம் காட்டுகிறது: முன்னோட்டம், மரபுவழி நிலை, நீக்கப்படவுள்ளது, நீக்கப்பட்டது அல்லது ஓய்வுநீக்கம் செய்யப்பட்ட நிலை; காலவரம்புக்குள் வரும் கட்டம்; அல்லது வேறு பதிப்புக்குச் செல்லக்கூடிய மேம்படுத்தல் கொள்கை அல்லது வரிசைப்படுத்தல். | வேறொரு மாடலைத் தேர்ந்தெடுக்கவும். |
| சரிபார்க்கப்படவில்லை | ஆதாரம் இல்லை, காலாவதியானது, முரண்பாடானது அல்லது வேறொரு பகுதி, வரிசைப்படுத்தல் வகை அல்லது பதிப்பைப் பற்றியது; அல்லது தேதி, வெட்டுத்தேதிக்குப் பிறகு இல்லை என்று உறுதிப்படுத்தாத கீழ்வரம்பு மட்டுமே. | ஆதாரத்தைச் சரிசெய்யுங்கள் அல்லது உள்ளகப் பயிற்சியை மட்டும் வழங்குங்கள். |

### கீழ்வரம்புகளும் நிலைகளும்

ஒரு பதிவு, தேதியை கீழ்வரம்பாகக் குறிக்கலாம்; அதாவது "இதற்கு முன்னதாக இல்லை" என்று பொருள். கீழ்வரம்பு
வெட்டுத்தேதிக்குப் பிறகு இருந்தால் தேர்ச்சி பெறும்; அதற்கு முந்தையதாகவோ அதே தேதியாகவோ இருந்தால் உண்மையான தேதி அதற்குப் பிறகு எனத் தெரியாததால் சரிபார்க்கப்படாததாகும். கீழ்வரம்புகள் அனுமதிக்கப்படுவது,
என்று பதிவு கூறினால் மட்டுமே
என்பது `cloud` ஆகவும் `public` என்பது `fine_tuned` ஆகவும் இருக்கும்போதுதான். `false`விதிவிலக்கான வாழ்நாள் கொள்கையை
வெளியீட்டாளர் பின்பற்றுகிறாரா என்பது மதிப்பாய்வாளரின் முடிவு; கருவியினுடையதல்ல.
கொள்கைக் கணக்கீட்டை மட்டும் கொண்டு கீழ்வரம்பை உருவாக்க வேண்டாம். வெளியிடப்பட்ட

ஓய்வுநீக்கத் தேதி
பதிப்பின் `gpt-5.2` பதிப்புக்கு `2025-12-11` 2027-06-08 ஆகும்; இது
பதிப்பு தேதியுடன் 18 மாதங்களைக் கூட்டிய தேதிக்கு (2027-06-11)மூன்று நாட்களுக்கு முன்பு. எனவே கொள்கையிலிருந்து கணக்கிடப்பட்ட தேதி, உண்மையான தேதியைவிடப் பிற்பட்டதாக இருக்கலாம். ஆவணம் உறுதியளிக்கும் இடங்களில் மட்டுமே கீழ்வரம்பைப் பதிவு செய்து, அந்த ஆவணத்தை ஆதாரத்தில் குறிப்பிடுங்கள்.
ஆவணம் உறுதியளிக்கும் இடங்களில் மட்டுமே கீழ்வரம்பைப் பதிவு செய்து, அந்த ஆவணத்தை ஆதாரத்தில் குறிப்பிடுங்கள்.
மட்டுமே

அல்லது `GenerallyAvailable` (தேர்ச்சி பெறும். Models API, `GA`) என்ற நிலையையும் தெரிவிக்கக்கூடும்; இதை முன்சரிபார்ப்பு சரிபார்க்கப்படாததாகக் கருதும்: ஓய்வுநீக்க அட்டவணையில் நிலையை உறுதிசெய்து,
`Stable`ஆதாரத்துடன் பதிவு செய்யுங்கள்.
உள்ளீடுகள் `GenerallyAvailable` உள்ளீடுகள்

### உள்ளீடுகள்

இரண்டு JSON கோப்புகள். இதில் உள்ள மாதிரிக் கோப்புகள் `fixtures/lifecycle/` ஒவ்வொரு புலத்தையும் காட்டுகின்றன.

பட்டியல் என்பது `samples` பட்டியலைக் கொண்ட பொருள் (வெறும் பட்டியலும் ஏற்கப்படும்)ஒவ்வொரு வெளியிடப்படும் மாதிரிக்கும் ஒரு
உள்ளீடு:

| புலம் | பொருள் |
|---|---|
| `sample_path` | மாடலைப் பயன்படுத்தும் notebook, script அல்லது பாடக் கோப்பு. |
| `publisher` | விருப்பத்தேர்வு. மாடலை வெளியிடுபவர். |
| `model` | வழங்குநர் வெளியிடும் மாடலின் பெயர். |
| `version` | மதிப்பாய்வு செய்யப்பட்ட குறிப்பிட்ட பதிப்பு. `latest`, `default`, `auto` மற்றும் வெற்றுப் பெறுமானம் ஆகியவை நிராகரிக்கப்படும். |
| `location` | வரிசைப்படுத்தலின் Azure பகுதி. |
| `deployment_type` | வரிசைப்படுத்தலின் SKU; எடுத்துக்காட்டாக `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` என்பதும் ஏற்கப்படும்). வரிசைப்படுத்தலை வேறொரு பதிப்புக்கு நகர்த்தக்கூடிய கொள்கை நிராகரிக்கப்படும். |
| `resolved_version` | விருப்பத்தேர்வு. தற்போது வரிசைப்படுத்தல் வழங்கும் பதிப்பு. இதிலிருந்து வேறுபடும் பெறுமானம் `version` மாற்றுப்பெயர் நகர்த்தப்பட்டதாகக் கருதப்பட்டு நிராகரிக்கப்படும். |
| `dependencies` | விருப்பத்தேர்வு. மறைந்திருக்கும் சார்புகள்; ஒவ்வொன்றிலும் `role` மற்றும் அதே தொகுப்புப் புலங்கள் இருக்கும். எடுத்துக்காட்டாக, மதிப்பீட்டாளர் மாடல். |

வாழ்நாள் தரவு என்பது `records` பட்டியலைக் கொண்ட பொருள் (வெறும் பட்டியலும் ஏற்கப்படும்)
மற்றும் `authenticated`:

| புலம் | பொருள் |
|---|---|
| `model`, `version`, `location`, `deployment_type` | பதிவு விவரிக்கும் தொகுப்பு. வேறொரு பகுதி அல்லது வரிசைப்படுத்தல் வகைக்கான பதிவு இதற்கான ஆதாரமல்ல. |
| `cloud`, `fine_tuned` | கீழ்வரம்பை அனுமதிக்க இரண்டும் தேவை: `public` மற்றும் `false`. |
| `stage` | `GenerallyAvailable` அல்லது `GA` தேர்ச்சி பெறும். `Preview` மற்றும் `Legacy` விலக்கப்படும்; அதேபோல் `Deprecating`, `Deprecated` மற்றும் `Retired`. |
| `deprecation_date`, `retirement_date` | போன்ற தேதியும் `2027-06-08` அல்லது தேதி மற்றும் நேரமும். விடுபட்ட அல்லது தவறான பெறுமானம் சரிபார்க்கப்படாததாகும். |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` தேதி கீழ்வரம்பாக மட்டுமே இருந்தால். |
| `deprecation_evidence`, `retirement_evidence` | ஒவ்வொரு தேதியும் எங்கிருந்து பெறப்பட்டது என்பதைக் கூறும் உரை. கட்டாயம். |
| `sources` | குறைந்தது ஒரு மூலம்: ஆவண இணைப்பு அல்லது இயக்கப்பட்ட கட்டளை. |
| `checked_utc` | தரவு வாசிக்கப்பட்ட UTC தேதி. குறிப்பு தேதியைவிட ஒரு காலண்டர் மாதத்திற்கு மேல் பழைய சரிபார்ப்பு காலாவதியானதாகும். |
| `authenticated` | சுயமாக அறிவிக்கப்பட்டது: முன்சரிபார்ப்பால் இதைச் சரிபார்க்க முடியாது. `false` தரவு உள்நுழையாமல் ஏற்றுமதி செய்யப்பட்டது என்பதைக் குறிக்கும்; இது ஆதாரமல்ல, இயக்கத்தின் முடிவு செயல்படுத்தப்படவில்லை என்பதாகும். |

### அதை இயக்குங்கள்

வெளியீடு ஒவ்வொரு நாளும் ஒரே மாதிரியாக இருக்க, `--reference-date` என்பதை வழங்குங்கள்; இன்றைய UTC தேதியைப் பயன்படுத்த அதை விடுங்கள்.
இன்றைய UTC தேதியைப் பயன்படுத்த அதை விடுங்கள்.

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

பின்னடைவு சரக்குப் பட்டியலில் `gpt-5.2` பதிப்பு `2025-12-11`, `gpt-4o-mini`
பதிப்பு `2024-07-18` நீக்கல், அட்டவணைக் குறிப்பில் மட்டுமே குறிப்பிடப்பட்டுள்ள Mistral மாடல் ஆகியவை உள்ளன. அந்தத் தேதியில் மூன்றும் நிராகரிக்கப்படுகின்றன:
அந்தத் தேதியில் மூன்றும் நிராகரிக்கப்படுகின்றன:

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

உள்நுழையாமல் ஏற்றுமதி செய்யப்பட்ட தரவு ஆதாரமல்ல. இயக்கம் செயல்படுத்தப்படாது; அது எந்தப் பிணைய அழைப்பையும் செய்யாது:
இயக்கம் செயல்படுத்தப்படாது; அது எந்தப் பிணைய அழைப்பையும் செய்யாது:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

உங்கள் சொந்த மாதிரிகளை மதிப்பாய்வு செய்ய, அதே கட்டளையை உங்கள் கோப்புகளுக்குச் சுட்டிக்காட்டுங்கள்:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

காலியான சரக்குப் பட்டியல், விடுபட்ட அல்லது படிக்க முடியாத கோப்பு, பதிவுகள் இல்லாத வாழ்நாள் கோப்பு ஆகியவையும் செயல்படுத்தப்படாதவையாகும்; ஏனெனில் எதுவும் சரிபார்க்கப்படவில்லை.
ஏனெனில் எதுவும் சரிபார்க்கப்படவில்லை.

### முடிவைப் படியுங்கள்

ஒவ்வொரு மாதிரிக்கும் JSON பட்டியலில் ஒரு மதிப்பாய்வுப் பதிவு கிடைக்கும் `review_records` அந்தப் பதிவை
pull request-இல் ஒட்டுங்கள்.

| மதிப்பாய்வுப் பதிவுப் புலம் | JSON விசை |
|---|---|
| மாதிரிப் பாதை | `sample_path` |
| மாடலும் பதிப்பும் | `model`, `version` மற்றும் `resolved_version` |
| இடம் | `location` மற்றும் `deployment_type` |
| நிலை | `stage` |
| இரண்டு கட்டங்களுக்குமான ஆதாரம் | `deprecation.evidence` மற்றும் `retirement.evidence`, ஒவ்வொன்றிலும் அதற்குரிய `date` மற்றும் `basis` (`exact` அல்லது `lower_bound`) |
| மூலங்கள் | `sources` |
| UTC சரிபார்ப்புத் தேதி | `checked_utc` |
| மதிப்பாய்வாளர் | `reviewer` |
| வெட்டுத்தேதி | `cutoff` |
| முடிவு | `decision`, `rejection_kind` மற்றும் `reasons` |
| அடுத்த மதிப்பாய்வு | `next_review`: குறிப்பு தேதியிலிருந்து ஒரு மாதத்திற்குப் பிறகு; அல்லது ஒரு கட்டம் காலவரம்புக்குள் வரவிருக்கும்போது அதற்கு முன்னதாக. ஏற்றுக்கொள்ளப்பட்ட மாதிரிக்கு மட்டுமே இது இருக்கும். |

மேல்நிலை விசை `network_calls` எப்போதும் `0`ஆகும். இது ஒரு மாறாத மதிப்பு;
அளவீடல்ல: எந்தக் கருவியும் பிணையத் தொகுதியை இறக்குமதி செய்யவில்லை என்றும், இயக்கம் எதுவும் socket-ஐத் திறக்கவில்லை என்றும் பாதுகாப்புச் சோதனைகள் உறுதிப்படுத்துகின்றன.
எந்தக் கருவியும் பிணையத் தொகுதியை இறக்குமதி செய்யவில்லை என்றும், இயக்கம் எதுவும் socket-ஐத் திறக்கவில்லை என்றும் பாதுகாப்புச் சோதனைகள் உறுதிப்படுத்துகின்றன.

### தரவை வாசிப்பு-மட்டும் முறையில் சேகரிக்கவும்

வாசிப்பு-மட்டும் மூலங்களைப் பயன்படுத்தி, அவற்றை `sources`:

- இல் குறிப்பிடுங்கள். மாடல் ஓய்வுநீக்க அட்டவணையும் Microsoft Learn-இல் உள்ள ஓய்வுநீக்கக் கொள்கையும்:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  மற்றும்
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- பிராந்திய மாடல் பட்டியல் (Models - List, API 2024-10-01), இது
  `lifecycleStatus` மற்றும் `deprecation.inference`ஓய்வுநீக்கத் தேதியைத் தெரிவிக்கிறது:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI வினவல் `az cognitiveservices model list --location <region>`
  பிராந்திய மாடல் மெட்டாடேட்டாவைப் படிக்கிறது. இந்தக் கருவிக்கான அதன் வெளியீட்டு வடிவம் சரிபார்க்கப்படவில்லை; ஆகவே பெறுமானங்களை JSON-இல் கைமுறையாக நகலெடுத்து, கட்டளையை மூலமாகக் குறிப்பிடுங்கள்.
  ஆதாரமாகக் கட்டளையைக் குறிப்பிடுங்கள்.
  ஆதாரமாகக் கட்டளையைக் குறிப்பிடுங்கள்.

Learn அனுமதிகள் குறிப்பு ஆவணத்தின்படி, மாடல்களைப் பட்டியலிடுவதற்கு
`Microsoft.CognitiveServices/locations/models/read` தேவை; வரிசைப்படுத்தல்களைப் பட்டியலிடுவதற்கு
தேவை. உள்ளமைக்கப்பட்ட `Microsoft.CognitiveServices/accounts/deployments/read`Reader பங்கில் கட்டுப்பாட்டு தளத்தில்
அனுமதி உள்ளது `*/read` எனவே அது இரண்டுக்கும் பொருந்தும். இது ஆவணத்திலிருந்து பெறப்பட்டது; சந்தாவைப் பயன்படுத்தி இயக்கிச் சரிபார்க்கப்படவில்லை.
இது ஆவணத்திலிருந்து பெறப்பட்டது; சந்தாவைப் பயன்படுத்தி இயக்கிச் சரிபார்க்கப்படவில்லை.

இந்தக் கோப்புகளில் விசைகள், டோக்கன்கள், tenant அல்லது subscription ID-கள், endpoint-கள் ஆகியவற்றை ஒருபோதும் வைக்க வேண்டாம்.
இந்தக் கோப்புறையிலுள்ள கோப்புகளில் GUID-கள், Azure வளப் பாதைகள் மற்றும்
endpoint புரவலர் பெயர்கள், bearer token-கள், விசையைப் போன்ற சரங்கள், பயனர் சுயவிவரப் பாதைகள் ஆகியவற்றைச் சோதனைகள் தேடுகின்றன;
ஆனால் உங்கள் சொந்தக் கோப்புகளை அவை சோதிக்க முடியாது.

### பகிரப்பட்ட வரிசைப்படுத்தலைச் சரிபார்க்கவும் (பயிற்றுவிப்பாளர்கள்)

ஒரு வகுப்பு, திட்ட இணைப்பு அல்லது நுழைவாயில் வழியாக அணுகும் வரிசைப்படுத்தலே பகிரப்பட்ட வரிசைப்படுத்தல் ஆகும்.
இந்தப் படிகள் மெட்டாடேட்டாவை மட்டுமே வாசிக்கின்றன:

1. deployment-இன் மாதிரிப் பெயர், பதிப்பு மற்றும் வெளியீட்டாளரைப் படிக்கவும் (`properties.model`),
   அதன் SKU (`sku.name`) மற்றும் அதன் மேம்படுத்தல் விருப்பத்தையும் (`properties.versionUpgradeOption`).
   Deployments - List குறிப்பு (API 2024-10-01) இவற்றை விவரிக்கிறது:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   deployment-களைப் பட்டியலிடுவதற்கான Azure CLI கட்டளை இங்கே சரிபார்க்கப்படவில்லை.
2. ஒரு inventory பதிவை எழுதவும். `deployment_type` என்பது SKU பெயர். நீங்கள் மதிப்பாய்வு செய்த பதிப்பை
   இல் `version` deployment இப்போது வழங்கும் பதிப்பை
   இல் `resolved_version`எனப் பதிவு செய்யவும்; பொருந்தாத பதிப்புகள் நிராகரிக்கப்படும். மேம்படுத்தல் கொள்கை
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` ஆக இருக்க வேண்டும்;
   `OnceCurrentVersionExpired` deployment-ஐ வேறொரு பதிப்புக்கு நகர்த்தலாம், மேலும்
   வெளிப்படையான பதிப்பு குறிப்பிடப்படாத deployment-க்கு மாறக்கூடிய இயல்புநிலைப் பதிப்பு ஒதுக்கப்படும்.
3. மறைக்கப்பட்ட சார்புகளைப் பட்டியலிடவும் (மதிப்பீட்டாளர்கள், கருவி மாதிரிகள், agent வரையறைகள்,
   routers) ஆக `dependencies`.
4. ஒரு project இணைப்பு அல்லது gateway மாதிரிக்கு முன்பாக இருந்தால்,
   இரு முனைகளையும் உண்மையான backend பதிப்பையும் சரிபார்க்கவும். இணைப்பு செயல்படுவது மாதிரி
   அங்கீகரிக்கப்பட்டது என்பதற்குச் சான்றல்ல.
5. பதிப்பு, பகுதி அல்லது SKU மாற்றத்திற்குப் பிறகும்,
   வழங்குநர் அறிவிப்புக்குப் பிறகும், மாதந்தோறும் முன்சரிபார்ப்பை மீண்டும் இயக்கவும்.

## Foundry Local முன்சரிபார்ப்பு

### இது சரிபார்ப்பவை

சரிபார்ப்புகள் இந்த வரிசையில் இயங்கும். Python மற்றும் SDK ஆகியவை சூழலிலிருந்து பெறப்படுகின்றன;
catalog சரிபார்ப்புகள் சேமிக்கப்பட்ட இரண்டு catalog கோப்புகளிலிருந்தும், probe நேரடி இயக்கத்திலிருந்தும் பெறப்படுகின்றன:

1. Python 3.11 முதல் 3.14 வரை இருக்க வேண்டும்; இதுவே pin செய்யப்பட்ட SDK-இன் வரம்பு.
2. நிறுவப்பட்ட `foundry-local-sdk` pin செய்யப்பட்ட வெளியீட்டுடன் துல்லியமாகப் பொருந்துகிறது.
3. alias catalog-இல் உள்ளது. வேறு எந்த மாதிரியும் அதன் இடத்தில் பயன்படுத்தப்படாது.
4. alias மற்றும் அதன் CPU மாறுபாடு `Public` மூலத்திலிருந்து, அதில்
   `apache-2.0` அல்லது `MIT` உரிமம் இருக்க வேண்டும்; CPU மாறுபாட்டில் பதிவிறக்க அளவும் பட்டியலிடப்பட்டிருக்க வேண்டும். அந்த
   அளவு, பதிவிறக்கத்திற்கு முன்பே கற்றுக்கொள்பவர் அதைக் காணும்படி காட்டப்படும்.
5. agent பாடத்திற்கு catalog-இன் tool-calling கொடி true ஆக இருக்க வேண்டும். false கொடியும்
   catalog தெரிவிக்காத கொடியும் தகுதியற்றதாகக் கருதப்படும்.
6. probe வெற்றியடைகிறது. ஒரு மாதிரி என்ன செய்கிறது என்பதன் அடிப்படையில்தான் அது ஏற்கப்படும்; கொடியின் அடிப்படையில் அல்ல: ஒரு மாதிரி
   கொடி true எனக் காட்டினாலும் tool சுற்றுப் பயணத்தில் தோல்வியடையலாம். chat பாடத்திற்கு
   குறுகிய பதிலும், agent பாடத்திற்கு tool சுற்றுப் பயணமும் தேவை.

இல்லையெனில் `--live` probe செய்ய முடியாது; எனவே சிறந்த முடிவு NOT EXECUTED
(`probe_not_run`அல்லது `sdk_not_installed` SDK இல்லாதபோது)ஆகும். வெற்றிகரமான
probe மட்டுமே ACCEPTED ஆகும். நிராகரிப்பு எப்போதும் NOT EXECUTED காரணத்தைவிட முன்னுரிமை பெறும்; இரண்டும்
பட்டியலிடப்படும்.

இங்கே alias இல்லாதது நிராகரிப்புக்குக் காரணம். பாடத்தில், இயக்க நேரத்தில் குறியீட்டில் alias-ஐத் தீர்மானித்து, தெளிவான செய்தியுடன் தவிர்க்கவும்; வேறு மாதிரியை ஒருபோதும் மாற்றாகப் பயன்படுத்த வேண்டாம்.
வேறு மாதிரியை ஒருபோதும் மாற்றாகப் பயன்படுத்த வேண்டாம்.

### catalog-ஐச் சேமிக்கவும்

கருவி Foundry Local CLI-இலிருந்து சேமிக்கப்பட்ட இரண்டு கோப்புகளில் உள்ள catalog-ஐப் படிக்கிறது:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

அந்த CLI-ஐ முதன்முறையாக இயக்கும்போது Foundry Local சேவை தொடங்கப்பட்டு,
செயலாக்க வழங்குநர்கள் பதிவிறக்கப்படலாம். முன்சரிபார்ப்பு ஒருபோதும் CLI-ஐ இயக்காது. Windows PowerShell 5.1-இல்
ஐப் பயன்படுத்தி redirect செய்தால் UTF-16 எழுதப்படும்; `>`கருவி UTF-8-ஐ மட்டுமே படிக்கும், மேலும்
`catalog_unreadable` ஊகிப்பதற்குப் பதிலாக அதைப் புகாரளிக்கும்.

### இதை இயக்கவும்

catalog கொடி false ஆக உள்ள alias-ஐப் பயன்படுத்தும் agent பாடம்:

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

சரிபார்க்கப்பட்ட தேதி UTC-இல் இன்றைய தேதியாகும். இந்தக் கணினியில் Foundry Local இல்லை; எனவே
NOT EXECUTED காரணத்துடன் நிராகரிப்பும் பட்டியலிடப்படுகிறது. Foundry Local இல்லாத கணினியில் அனைத்து catalog சரிபார்ப்புகளிலும் தேர்ச்சி பெறும் alias
NOT EXECUTED எனக் குறிக்கப்படும்; இது
ஒருபோதும் தோல்வியோ பதிவிறக்கமோ அல்ல:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python மற்றும் SDK

| Python | நிறுவப்பட்ட SDK | முடிவு |
|---|---|---|
| 3.11 முதல் 3.14 வரை | `foundry-local-sdk` 2.4.1 | catalog சரிபார்ப்புகளைத் தொடரவும். |
| 3.11 முதல் 3.14 வரை | வேறு எந்தப் பதிப்பும் | REJECTED, `sdk_outside_pin`. |
| 3.11 முதல் 3.14 வரை | எதுவுமில்லை | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 அல்லது அதற்குப் பிந்தைய பதிப்பு, அல்லது 3.11-க்குக் கீழ் | எதுவாக இருந்தாலும் | REJECTED, `python_version_unsupported`. |

பாடத்தின் requirements-இல் SDK-ஐ இவ்வாறு pin செய்யவும்:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 மற்றும் 2.5.0 wheels ஆகியவை `Requires-Python: <3.15,>=3.11`எனக் குறிப்பிடுகின்றன. அந்த
குறியீடு இல்லையெனில், Python 3.15-இல் pip அமைதியாகப் பழைய 1.2.x வரிசையைத் தேர்ந்தெடுக்கும். (1.2.4 பதிப்பு
காணப்பட்டது) தோல்வியடைவதற்குப் பதிலாக. இதைச் சேர்த்தால் pip தெளிவாகத் தோல்வியடையும். ஒருபோதும் இயக்க வேண்டாம்
`pip install foundry-local`: அந்தப் பெயர் தொடர்பில்லாத மூன்றாம் தரப்பு placeholder ஆகும்.
உங்கள் நிறுவனத்தால் அங்கீகரிக்கப்பட்ட package மூலத்திலிருந்து நிறுவவும். முன்சரிபார்ப்பு
pip-ஐவிடக் கடுமையானது `==`: முன்வெளியீடு, பிந்தைய வெளியீடு அல்லது உள்ளூர் பதிப்பு, எடுத்துக்காட்டாக
`2.4.1+cpu` ஆக இருந்தால் அது `sdk_outside_pin`.

pin தேர்ந்தெடுக்கப்பட்டபோது பதிவு செய்யப்பட்ட smoke சோதனைகளில், அதிகாரப்பூர்வ weather கருவி
பின்வருவனவற்றில் சரியாகப் பதிலளித்தது `qwen2.5-0.5b` SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
மற்றும் 2.4.1 பதிப்புகளில்; SDK 2.5.0 அதைப் பயன்படுத்த மறுத்தது. pin-ஐ மாற்றுவதற்கு முன் நேரடி probe-ஐ இயக்கவும்.
pin-ஐ மாற்றுவதற்கு முன்.

### நேரடி probe

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

உடன் `--live` மற்றும் catalog கோப்புகள் இல்லாதபோது, alias மற்றும் மாறுபாட்டுப் பட்டியல்கள்
நிறுவப்பட்ட SDK-இலிருந்து பெறப்படும். இரண்டு catalog கோப்புகளும் இருந்தால், அவை catalog-ஐ வழங்கும்; probe-க்காக மட்டுமே SDK
பயன்படுத்தப்படும். `--cache-dir` SDK-ஐ மாதிரி cache-ஐ நோக்கித் திருப்புகிறது.

- மாறுபாடு ஏற்கெனவே உள்ளூர் cache-இல் இருக்க வேண்டும். cache செய்யப்படாத மாறுபாடு
  தவிர்க்கப்படும் (NOT EXECUTED எனக் குறிக்கப்படும்; `probe_skipped`) ஒருபோதும் பதிவிறக்கப்படாது.
- 1 முதல் 40 சொற்கள் வரையிலான பதில் கிடைத்தால் chat பாடம் தேர்ச்சி பெறும்.
- agent பாடம், படிக்க மட்டுமே அனுமதிக்கும் கருவியுடன் சுற்றுப் பயணத்தில் தேர்ச்சி பெறும்,
  `lookup_course_topic`: மாதிரி கருவியை அழைக்க வேண்டும், சரியான பெயரையும்
  செல்லுபடியான வாதங்களையும் பயன்படுத்த வேண்டும், தேடலில் தலைப்பு கிடைக்க வேண்டும், இறுதிப் பதிலில்
  முடிவைப் பயன்படுத்த வேண்டும்.
- probe பிழை உரை 500 எழுத்துகளாகச் சுருக்கப்படும். அதில் உள்ளூர் பாதைகள் இருக்கக்கூடும்; எனவே
  பகிர்வதற்கு முன் அதை வாசிக்கவும்.
- மாதிரி அல்லது
  செயலாக்க வழங்குநர்களைப் பதிவிறக்கும், மாதிரியைப் பதிவுசெய்யும் அல்லது இணையச் சேவையைத் தொடங்கும் SDK செயல்பாடுகளை முன்சரிபார்ப்பு ஒருபோதும் அழைக்காது. குறியீட்டில் அந்தப் பெயர்களில் ஏதேனும்
  இடம் பெற்றால் சோதனை தோல்வியடையும்.
- உண்மையான SDK-இல் நேரடி இயக்கப் பாதை சோதிக்கப்படவில்லை. இந்தக் கோப்பின் இறுதிப் பகுதியைப் பார்க்கவும்.

### உள்ளூர் மாதிரியின் வாழ்க்கைச் சுழற்சி

Foundry Local வாழ்க்கைச் சுழற்சி அல்லது ஓய்வுபெறும் கொள்கை எதுவும் கிடைக்கவில்லை. pull request-இல் நீங்கள் சரிபார்த்த தேதி மற்றும் ஆதாரங்களுடன்
"அறிவிப்பு எதுவும் கிடைக்கவில்லை" என்று பதிவு செய்து, வெளியீட்டுக்கு முன்பும் மாதந்தோறும் மீண்டும் சரிபார்க்கவும்.
முன்சரிபார்ப்பு இதை உங்களுக்காகச் செய்ய முடியாது.
ஒரு alias catalog-இலிருந்து நீக்கப்பட்டிருப்பதை மட்டுமே அது கண்டறிய முடியும் (`alias_missing`).

ஒரு `phi-3` alias எச்சரிக்கையைச் சேர்க்கிறது `older_family`: புதிய
மாதிரிகளில் புதிய family-ஐ விரும்பிப் பயன்படுத்தவும். இது புதுப்பித்த தன்மைக்கான விருப்பம் மட்டுமே; ஓய்வுபெறும் அறிவிப்பு அல்ல, மேலும் எச்சரிக்கை
ஒருபோதும் முடிவை மாற்றாது.

## விதிகளும் அவற்றுக்கான சோதனைகளும்

ஒவ்வொரு விதி, NOT EXECUTED காரணம் மற்றும் எச்சரிக்கைக்கும் பெயரிடப்பட்ட சோதனை உண்டு `test_` அதனுடன் தொடர்புடைய
குறியீடும் உண்டு. இதில் உள்ள guard சோதனை `tests/test_guards.py` இந்த அட்டவணைகளும்
குறியீடும் முரண்பட்டால் தோல்வியடையும்.

### வாழ்க்கைச் சுழற்சி விதிகள்

| விதி | வகை | இதன் பொருள் | சோதனை |
|---|---|---|---|
| `inventory_incomplete` | சரிபார்க்கப்படாதது | மாதிரிப் பாதை, மாதிரி, இருப்பிடம் அல்லது deployment வகை விடுபட்டுள்ளது. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | சரிபார்க்கப்படாதது | பதிப்பு காலியாக உள்ளது, அல்லது latest, default, auto எனக் குறிப்பிடப்பட்டுள்ளது; மதிப்பாய்வு செய்யப்பட்ட துல்லியமான பதிப்பு அல்ல. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | விலக்கப்பட்டது | deployment தீர்மானிக்கும் பதிப்பு, மதிப்பாய்வு செய்த பதிப்பிலிருந்து வேறுபடுகிறது. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | விலக்கப்பட்டது | மேம்படுத்தல் கொள்கை deployment-ஐ வேறொரு பதிப்புக்கு நகர்த்தக்கூடும். | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | சரிபார்க்கப்படாதது | மேம்படுத்தல் கொள்கை எதுவும் பதிவு செய்யப்படவில்லை. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | சரிபார்க்கப்படாதது | இந்த மாதிரி மற்றும் பதிப்புக்கான வாழ்க்கைச் சுழற்சிப் பதிவு இல்லை. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | சரிபார்க்கப்படாதது | பதிவுகள் வேறொரு இருப்பிடத்தைப் பற்றியவை; எனவே இந்த இருப்பிடத்திற்கான ஆதாரம் எதுவும் இல்லை. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | சரிபார்க்கப்படாதது | பதிவுகள் வேறொரு deployment வகையைப் பற்றியவை; எனவே இந்த வகைக்கான ஆதாரம் எதுவும் இல்லை. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | சரிபார்க்கப்படாதது | ஒரே tuple-க்கான இரண்டு பதிவுகளில் நிலை அல்லது தேதிகள் முரண்படுகின்றன. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | விலக்கப்பட்டது | நிலை முன்னோட்டப் பதிப்பாகும். | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | விலக்கப்பட்டது | நிலை மரபுவழிப் பழைய பதிப்பாகும். | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | விலக்கப்பட்டது | நிலை படிப்படியாக நிறுத்தப்படுகிறது, நிறுத்தப்பட்டுள்ளது அல்லது ஓய்வுபெற்றுள்ளது. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | சரிபார்க்கப்படாதது | நிலை பொதுவாகக் கிடைக்கக்கூடியதல்ல; மேலும் முன்சரிபார்ப்புக்குத் தெரிந்த நிலைகளில் ஒன்றுமல்ல (எடுத்துக்காட்டாக Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | சரிபார்க்கப்படாதது | நிறுத்தல் தேதி விடுபட்டுள்ளது அல்லது அது தேதியாக இல்லை. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | சரிபார்க்கப்படாதது | ஓய்வுபெறும் தேதி விடுபட்டுள்ளது அல்லது அது தேதியாக இல்லை. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | விலக்கப்பட்டது | நிறுத்தல் தேதி cutoff தேதியன்று அல்லது அதற்கு முந்தையதாகும் (தேதி கீழ்வரம்பாக இருக்கும்போது சரிபார்க்கப்படாதது). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | விலக்கப்பட்டது | ஓய்வுபெறும் தேதி cutoff தேதியன்று அல்லது அதற்கு முந்தையதாகும் (தேதி கீழ்வரம்பாக இருக்கும்போது சரிபார்க்கப்படாதது). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | சரிபார்க்கப்படாதது | கீழ்வரம்பு என்பது public cloud-க்கும் fine-tuned செய்யப்படாத மாதிரிக்கும் மட்டுமே செல்லுபடியாகும். | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | சரிபார்க்கப்படாதது | ஒரு மைல்கல்லின் தேதி எங்கிருந்து பெறப்பட்டது என்பதைக் கூறும் ஆதார உரை இல்லை. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | சரிபார்க்கப்படாதது | பதிவில் எந்த ஆதாரமும் பட்டியலிடப்படவில்லை. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | சரிபார்க்கப்படாதது | UTC சரிபார்ப்புத் தேதி விடுபட்டுள்ளது, தேதியாக இல்லை அல்லது குறிப்பு தேதிக்குப் பிந்தையது. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | சரிபார்க்கப்படாதது | குறிப்பு தேதியைவிட ஒரு காலண்டர் மாதத்திற்கும் மேலாகப் பழைய சரிபார்ப்பு இது. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | விலக்கப்பட்டது; அல்லது சார்பு | மறைக்கப்பட்ட சார்பு (மதிப்பீட்டாளர், கருவி மாதிரி, agent வரையறை, router) இதே விதிகளின்படி தோல்வியடைந்தபோது சரிபார்க்கப்படாதது | `LifecycleRuleTests.test_ineligible_dependency` |

### வாழ்க்கைச் சுழற்சி: NOT EXECUTED

| காரணம் | வகை | இதன் பொருள் | சோதனை |
|---|---|---|---|
| `no_inventory` | இயக்கப்படவில்லை | inventory-இல் அனுப்பப்பட்ட மாதிரி எதுவும் பட்டியலிடப்படவில்லை; எனவே எதுவும் சரிபார்க்கப்படவில்லை. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | இயக்கப்படவில்லை | வாழ்க்கைச் சுழற்சிப் பதிவுகள் எதுவும் இல்லை; எனவே எதற்கும் ஆதாரம் வழங்க முடியாது. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | இயக்கப்படவில்லை | உள்நுழையாமல் வாழ்க்கைச் சுழற்சித் தரவு ஏற்றுமதி செய்யப்பட்டது; அது ஆதாரமல்ல. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | இயக்கப்படவில்லை | தரவுக் கோப்பு விடுபட்டுள்ளது, UTF-8 JSON வடிவில் இல்லை அல்லது தவறான கட்டமைப்பைக் கொண்டுள்ளது. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local விதிகள்

| விதி | வகை | இதன் பொருள் | சோதனை |
|---|---|---|---|
| `python_version_unsupported` | நிராகரிக்கப்பட்டது | Python பதிப்பு 3.11 முதல் 3.14 வரையிலான, pin செய்யப்பட்ட SDK-இன் வரம்பிற்கு வெளியே உள்ளது. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | நிராகரிக்கப்பட்டது | நிறுவப்பட்ட foundry-local-sdk, pin செய்யப்பட்ட வெளியீட்டுடன் துல்லியமாகப் பொருந்தவில்லை. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | நிராகரிக்கப்பட்டது | alias catalog-இல் இல்லை. வேறு எந்த மாதிரியும் அதன் இடத்தில் பயன்படுத்தப்படாது. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | நிராகரிக்கப்பட்டது | alias பதிவு அல்லது அதன் CPU மாறுபாடு Public மூலத்திலிருந்து வரவில்லை. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | நிராகரிக்கப்பட்டது | உரிமம் விடுபட்டுள்ளது அல்லது apache-2.0 அல்லது MIT உரிமங்களில் ஒன்றாக இல்லை. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | நிராகரிக்கப்பட்டது | alias-இல் CPU மாறுபாடு இல்லை. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | நிராகரிக்கப்பட்டது | CPU மாறுபாட்டில் பதிவிறக்க அளவு பட்டியலிடப்படவில்லை. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | நிராகரிக்கப்பட்டது | ஒரு agent பாடத்திற்கு tool calling தேவை, ஆனால் catalog flag false ஆக உள்ளது. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | நிராகரிக்கப்பட்டது | ஒரு agent பாடத்திற்கு tool calling தேவை, ஆனால் catalog-இல் flag இல்லை. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | நிராகரிக்கப்பட்டது | probe இயக்கப்பட்டது, flag என்ன சொன்னாலும் மாடல் அதில் தேர்ச்சி பெறவில்லை. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: இயக்கப்படவில்லை

| காரணம் | வகை | இதன் பொருள் | சோதனை |
|---|---|---|---|
| `sdk_not_installed` | இயக்கப்படவில்லை | foundry-local-sdk நிறுவப்படவில்லை; எனவே இங்கு Foundry Local இல்லை. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | இயக்கப்படவில்லை | Catalog தரவு எதுவும் வழங்கப்படவில்லை. இரு catalog கோப்புகளையும் வழங்கவும் அல்லது --live பயன்படுத்தவும். | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | இயக்கப்படவில்லை | Catalog கோப்பு ஒன்று காணவில்லை, UTF-8 JSON வடிவில் இல்லை அல்லது தவறான கட்டமைப்பைக் கொண்டுள்ளது. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | இயக்கப்படவில்லை | நேரடி probe கோரப்படவில்லை. variant-ஐ cache-இல் வைத்துக்கொண்டு --live வழங்கவும். | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | இயக்கப்படவில்லை | variant உள்ளூர் model cache-இல் இல்லை; இந்த முன்சோதனை எதையும் பதிவிறக்காது. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | இயக்கப்படவில்லை | நேரடி runtime-ஐத் திறக்க முடியவில்லை. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: எச்சரிக்கைகள்

| எச்சரிக்கை | வகை | இதன் பொருள் | சோதனை |
|---|---|---|---|
| `older_family` | எச்சரிக்கை | phi-3 குடும்பம் பழையது; புதிய மாதிரிகள் புதிய குடும்பத்தை முன்னுரிமை அளிக்க வேண்டும். | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | எச்சரிக்கை | probe முடிந்தது, ஆனால் SDK-ஐ மூடுவதில் தோல்வி ஏற்பட்டது. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## பிற நிகழ்வுகளும் அவற்றின் சோதனைகளும்

| நிகழ்வு | சோதனை |
|---|---|
| ஆதாரமுள்ள தகுதியான tuple-இல் இரு மைல்கற்களும் பிந்தையதாக இருந்தால் ஏற்கப்படும் | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| வெட்டுத் தேதியிலேயே உள்ள மைல்கல் நிராகரிக்கப்படும் | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| வெட்டுத் தேதிக்கு ஒரு நாள் பிந்தைய கீழ் வரம்பு ஏற்கப்படும் | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| காலவரம்புக்குள் வரும் எந்த மைல்கல்லும் மாதிரியை நிராகரிக்கும் | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| வெட்டுத் தேதி மாத இறுதி வரை வரையறுக்கப்படும் | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` 2025-12-11 பதிப்பு; 2027-06-08 அன்று ஓய்வுபெறுகிறது | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` 2024-07-18 பதிப்பு | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| அடிக்குறிப்பில் மட்டுமே காட்டப்படும் நீக்கல் அறிவிப்பு | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| ஒவ்வொரு நிராகரிப்பு fixture-மும் அதற்குரிய விதியைத் தூண்டுகிறது | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| ஏற்கெனவே நீக்கப்பட்ட grader மாதிரியை நிராகரிக்கும் | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| அங்கீகரிக்கப்படாத ஏற்றுமதி இயக்கப்படவில்லை | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| ஒவ்வொரு lifecycle முடிவும் பூஜ்ய நெட்வொர்க் அழைப்புகளைப் புகாரளிக்கிறது | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| தேர்ச்சி பெற்ற probe-க்குப் பிறகே chat பாடம் ஏற்கப்படும் | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| தேர்ச்சி பெற்ற tool round trip-க்குப் பிறகே agent பாடம் ஏற்கப்படும் | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Foundry Local இல்லாத கணினியில் இயக்கப்படாது; எதுவும் திறக்கப்படாது | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| நேரடி இயக்கம் cache-இல் இல்லாத variant-ஐ அப்படியே விடுகிறது | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixture-கள்

அனைத்து fixture-களும் offline JSON; அவற்றில் `description`. எதிலும் tenant,
subscription, deployment பெயர், key அல்லது endpoint இல்லை.

| Fixture | உள்ளடக்கம் |
|---|---|
| `lifecycle/records.json` | Lifecycle பதிவுகள். இந்த `gpt-5.2`, `gpt-4o-mini` மற்றும் `mistral-document-ai-2512` பதிவுகளில் 2026-12-11 அன்று பிராந்திய model பட்டியலிலிருந்தும் ஓய்வுபெறும் அட்டவணையிலிருந்தும் படிக்கப்பட்ட மதிப்புகள் உள்ளன (அந்த `gpt-5.2` நீக்கல் அறிவிப்பு கீழ் வரம்பாகும்). ஒவ்வொரு `example-*` பதிவும் SYNTHETIC ஆகும். |
| `lifecycle/records_unauthenticated.json` | உள்நுழையாமல் ஏற்றுமதி செய்ய முயன்றது. |
| `lifecycle/inventory_eligible.json` | 2026-12-11 அன்று ஏற்கப்படும் SYNTHETIC மாதிரிகள். |
| `lifecycle/inventory_regression.json` | மூன்று பின்னடைவு மாதிரிகளும் 2026-12-11 அன்று நிராகரிக்கப்பட்டன. |
| `lifecycle/inventory_rejections.json` | ஒவ்வொன்றும் ஒரு விதியைத் தூண்டும் SYNTHETIC மாதிரிகள். |
| `lifecycle/inventory_empty.json` | மாதிரிகள் இல்லை: இயக்கப்படவில்லை. |
| `foundry_local/aliases.json` | இதன் வடிவம் `foundry model list -o json`: உண்மையான ஏற்றுமதியிலிருந்து நகலெடுக்கப்பட்ட ஒன்பது பதிவுகளும் மூன்று SYNTHETIC `example-*` மூலம், உரிமம் மற்றும் அளவு விதிகளுக்கான பதிவுகளும். |
| `foundry_local/variants.json` | இதன் வடிவம் `foundry model list --variants -o json`, அதே உண்மையான மற்றும் SYNTHETIC பிரிப்புடன். |
| `foundry_local/environments.json` | Python 3.15 மற்றும் 2.5.0, 1.2.4 SDK-கள் உட்பட பெயரிடப்பட்ட Python மற்றும் SDK சேர்க்கைகள். இவை விளக்கங்கள்; உண்மையான interpreters அல்ல. |
| `foundry_local/probe_results.json` | சோதனை மாற்றுப் பொருட்களாகப் பயன்படுத்தப்பட்ட probe முடிவுகள். இரண்டு தோல்விகளும் SDK 2.5.0-இலிருந்து பதிவு செய்யப்பட்டவை; தேர்ச்சி மற்றும் cache-இல் இல்லாத வடிவங்கள் உருவாக்கப்பட்டவை. |

பட்டியல்களில் உள்ள பாதைகள் ஒதுக்கிடங்கள் மட்டுமே; இந்த repository-யில் உள்ள கோப்புகள் அல்ல.
உண்மையான பதிவுகளிலுள்ள தேதிகள் 2026-12-11 அன்று படிக்கப்பட்டவை; அவை காலாவதியாகிவிடும்: அவற்றை நம்புவதற்கு முன்
புதிய முடிவெடுப்பில் பயன்படுத்த, மூலங்களிலிருந்து அவற்றைப் புதுப்பிக்கவும்.

## சரிபார்க்கப்படாதவை

- உண்மையான SDK-ஐக் கொண்டு நேரடி Foundry Local probe இன்னும் இயக்கப்படவில்லை. சோதனைகள்
  போலி SDK வழியாக மட்டுமே அதைச் சோதிக்கின்றன (`tests/_fake_sdk.py`).
- SDK-ஐத் தொடங்குவது அல்லது அதன் catalog-ஐப் பட்டியலிடுவது
  நெட்வொர்க் கோரிக்கைகளைச் செய்கிறதா என்பது சரிபார்க்கப்படவில்லை. இதை `--live` நெட்வொர்க்கைப் பயன்படுத்தக்கூடும் எனக் கருதவும்.
- SDK catalog எவ்வாறு `Public` மூலத்துடன் பொருந்துகிறது என்பது சரிபார்க்கப்படவில்லை. ஒரு
  பதிவு செய்யப்பட்ட இயக்கத்தில், CLI 53-ஐப் பட்டியலிட்டபோது SDK 52 alias-களைப் பட்டியலிட்டது; ஆனால்
  `deepseek-r1-1.5b`இல்லாமல். நேரடி catalog அந்த alias-ஐ `alias_missing` என்றும்,
  CLI ஏற்றுமதி அதை `no_cpu_variant`என்றும் தெரிவிக்கிறது. இரண்டும் நிராகரிக்கின்றன.
- இதன் வெளியீட்டு வடிவங்களும் `az cognitiveservices model list` மற்றும்
  deployment-களைப் பட்டியலிடும் கட்டளையின் வடிவமும் சரிபார்க்கப்படவில்லை.
- பதிவு செய்யப்பட்ட தோல்விகள் pinned 2.4.1 அல்ல, SDK 2.5.0-ஐப் பயன்படுத்துகின்றன. அந்த
  `lookup_course_topic` probe 2.4.1-இல் இயக்கப்படவில்லை.
- ஒவ்வொரு alias-க்கும் ஒரு CPU variant இருப்பதாகக் கருதப்படுகிறது: பட்டியலில் முதலாவதாக இருப்பது.
- நேர மண்டல offset இல்லாத தேதி மற்றும் நேரம் UTC எனப் படிக்கப்படுகிறது.
- காவல் சோதனைகள் எச்சரிக்கைத் தூண்டிகள் மட்டுமே; நிரூபணங்கள் அல்ல. அவை imports மற்றும் பெயர்களைப் பார்த்து
  எந்தக் குறியீட்டுப் பாதையும் நெட்வொர்க்கை அணுகாது என்பதை உறுதிப்படுத்த முடியாது.
- சோதனைகள் Windows-இல் மட்டுமே, Python 3.10 முதல் 3.15.2 வரை இயக்கப்பட்டன. Python 3.15-இல் Foundry Local முன்சோதனை
  வழக்கு விவரிக்கப்பட்ட சூழலைக் கொண்டு சரிபார்க்கப்பட்டது; உண்மையான 3.15 interpreter-இல் உள்ள SDK-ஐக் கொண்டு அல்ல, ஏனெனில் pinned SDK
  3.15-ஐ ஆதரிக்காது.
  3.15-ஐ ஆதரிக்காது.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->