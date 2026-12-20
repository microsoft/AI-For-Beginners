# မော်ဒယ် ကြိုတင်စစ်ဆေးမှုများ

ပံ့ပိုးသူတစ်ဦးက ရက်စွဲပါ အထောက်အထားဖြင့်
သင်ခန်းစာတစ်ခုတွင် မော်ဒယ်တစ်ခုကို အသုံးပြုနိုင်ကြောင်း ပြသရန် ကူညီပေးသော စစ်ဆေးမှုအသေးစား နှစ်ခုဖြစ်သည်။ မော်ဒယ်အပေါ် မူတည်သည့် နမူနာတစ်ခုကို
ပေါင်းစည်းခြင်း သို့မဟုတ် ထုတ်ဝေခြင်းမပြုမီ တစ်ခုကို လုပ်ဆောင်ပြီး ၎င်း၏ ရလဒ်ကို pull request နှင့်အတူ သိမ်းထားပါ။

| ကိရိယာ | ဖြေဆိုပေးသည့် မေးခွန်း | ဖိုင် |
|---|---|---|
| Lifecycle ကြိုတင်စစ်ဆေးမှု | ဤ cloud မော်ဒယ်သည် သုံးသပ်သည့်ရက်စွဲပြီးနောက် ပြက္ခဒိန်ခြောက်လတိတိတွင် ဤဗားရှင်း၊ ဒေသနှင့် deployment အမျိုးအစားအတိုင်း ဆက်လက်ပံ့ပိုးထားသလား။ | `lifecycle_preflight.py` |
| Foundry Local ကြိုတင်စစ်ဆေးမှု | ပင်ထိုးထားသော SDK ပါသည့် စက်တွင် Foundry Local alias ကို သင်ခန်းစာ၌ အသုံးပြုနိုင်သလား။ | `foundry_local_preflight.py` |

ကိရိယာနှစ်ခုလုံးသည် Python standard library ကိုသာ အသုံးပြုသည်။ ကိရိယာတစ်ခုစီတွင်
ရည်ညွှန်းရက်စွဲနှင့် ဒေတာကို လက်ခံပြီး ဆုံးဖြတ်ချက်နှင့်
အကြောင်းပြချက်များကို ပြန်ပေးသည့် သာမန် function များအပြင် ရိုးရှင်းသော command line ပါဝင်သည်။ Lifecycle ကြိုတင်စစ်ဆေးမှုသည် သင်ပေးထားသော JSON ဖိုင်နှစ်ခုကို ဖတ်ပြီး network call မပြုလုပ်ပါ။ Foundry Local ကြိုတင်စစ်ဆေးမှုသည်
သိမ်းဆည်းထားသော catalog ဖိုင်များကို ဖတ်သည်။ ရွေးချယ်နိုင်သော
စမ်းသပ်မှုတစ်ခုသာ `--live` ထည့်သွင်းထားသော SDK ကို အသုံးပြုသည်။
ကိရိယာနှစ်ခုလုံးသည် မော်ဒယ်ကို download လုပ်ခြင်း သို့မဟုတ် Foundry Local ဝန်ဆောင်မှုကို စတင်ခြင်း မပြုပါ။

| ထွက်ကုဒ် | ဆုံးဖြတ်ချက် | အဓိပ္ပာယ် |
|---|---|---|
| 0 | လက်ခံသည် | အရာတိုင်းသည် စည်းမျဉ်းတိုင်းကို အောင်မြင်ခဲ့သည်။ |
| 1 | ပယ်ချသည် | အနည်းဆုံး စည်းမျဉ်းတစ်ခုက အရာတစ်ခုကို ပယ်ချခဲ့သည်။ |
| 2 | လုပ်ဆောင်ခြင်းမရှိ | ဘာမျှ သက်သေမပြနိုင်ခဲ့ပါ- ဒေတာမရှိ၊ ကိရိယာမရှိ သို့မဟုတ် အကောင့်ဝင်ထားခြင်းမရှိပါ။ ဤသည်မှာ မအောင်မြင်ခြင်းလည်း မဟုတ်၊ အတည်ပြုခြင်းလည်း မဟုတ်ပါ။ ဖတ်ရှုမရသော command line သည်လည်း 2 ဖြင့် ထွက်သည်။ |

ကိရိယာတစ်ခုစီသည် ၎င်း၏ JSON ရလဒ်ကို stdout တွင်၊ အကျဉ်းချုပ်ကို stderr တွင် ထုတ်ပေးသည်။
PowerShell တွင် ထွက်ကုဒ်ကို `$LASTEXITCODE`. `--output PATH` လည်း
JSON ကို UTF-8 ဖိုင်တစ်ခုသို့ ရေးပေးသည်။

လက်ခံထားသော ရလဒ်သည် ရက်စွဲပါ မှတ်တမ်းတစ်ခုသာဖြစ်ပြီး အာမခံချက်မဟုတ်ပါ။ ပံ့ပိုးသူများသည်
အရေးပေါ်ပယ်ဖျက်မှုအပါအဝင် အချိန်ဇယားကို ပြောင်းလဲနိုင်သည်။ ကြိုတင်စစ်ဆေးမှုကို
ပေါင်းစည်းမီနှင့် ထုတ်ဝေမီ၊ ထို့နောက် လစဉ်၊ lifecycle အသိပေးချက်ရပြီးသည်နှင့် ချက်ချင်း ထပ်လုပ်ပါ။
“ဘေးကင်းသော” မော်ဒယ်များစာရင်းကို ရည်ရွယ်ချက်ရှိရှိ မထားပါ-
အထောက်အထားဆိုသည်မှာ ဆုံးဖြတ်ချက်ဖြစ်သည်။ ကြိုတင်စစ်ဆေးမှုများသည် cloud deployment ၏ ခွင့်ပြုချက်များ၊ quota၊
ချိတ်ဆက်မှုများ သို့မဟုတ် ကိရိယာပံ့ပိုးမှုကို မစစ်ဆေးပါ။

## စမ်းသပ်မှုများကို လုပ်ဆောင်ပါ

repository root မှ-

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

စမ်းသပ်မှုများအတွက် network၊ Azure subscription သို့မဟုတ် Foundry Local မလိုအပ်ပါ။ ၎င်းတို့သည်
ရှိ ဖိုင်များနှင့် `fixtures/` စမ်းသပ်အစားထိုးများကို အသုံးပြုပြီး ကြိုတင်စစ်ဆေးမှုက
network ချိတ်ဆက်မှု ဖွင့်ပါက မအောင်မြင်ပါ။ Python 3.10၊ 3.11၊ 3.12၊ 3.13၊ 3.14 နှင့် 3.15.2 တွင် အောင်မြင်သည်။
(2026-12-12 တွင် Windows ပေါ်တွင်သာ လုပ်ဆောင်သည်)။ အချို့စမ်းသပ်မှုများသည် ခဏတာအသုံးပြုမည့် `scratch-*`
ဖိုင်တွဲများကို စမ်းသပ်ဖိုင်များဘေးတွင် ဖန်တီးပြီး ၎င်းတို့ကို ဖယ်ရှားသည်။ လုပ်ဆောင်မှု
ပြတ်တောက်ပြီးနောက် ကျန်နေသည့် မည်သည့်ဖိုင်တွဲကိုမဆို ဖျက်ပါ။

## Lifecycle ကြိုတင်စစ်ဆေးမှု

### ဆုံးဖြတ်ပေးသည့်အရာ

ပို့ဆောင်ထားသော နမူနာတစ်ခုစီအတွက် ကြိုတင်စစ်ဆေးမှုသည် မော်ဒယ်၊ တိကျသောဗားရှင်း၊
တည်နေရာ၊ deployment အမျိုးအစားနှင့် upgrade မူဝါဒတို့ကို ယူပြီး lifecycle
မှတ်တမ်းတစ်ခုနှင့် တိုက်စစ်သည်။ ဝှက်ထားသော မှီခိုမှုများဖြစ်သည့် (အဆင့်သတ်မှတ်သူ၊ tool မော်ဒယ်၊ agent သတ်မှတ်ချက် သို့မဟုတ်
router) တို့ကိုလည်း တူညီသော စည်းမျဉ်းများဖြင့် စစ်ဆေးပြီး မှီခိုမှုတစ်ခုခု မအောင်မြင်ပါက နမူနာကို ပယ်ချသည်။
deployment အမည် သို့မဟုတ် environment variable သည် မော်ဒယ်၏ အထောက်အထားမဟုတ်ပါ- ၎င်းက ဘာကို ရည်ညွှန်းသည်ကို မှတ်တမ်းတင်ပါ။
။

ဖြတ်တောက်ရက်သည် ရည်ညွှန်းရက်စွဲပြီးနောက် ပြက္ခဒိန်ခြောက်လဖြစ်ပြီး လကုန်ရက်ထက် ကျော်လျှင် လကုန်ရက်၌ ကန့်သတ်သည်။
2026-12-11 မှ 2027-06-11 ဖြစ်ပြီး 2026-08-31 မှ 2027-02-28 ဖြစ်သည်။ နမူနာတစ်ခုကို
ကန့်သတ်ရက်ထက် နောက်ကျသော deprecation နှင့် retirement နှစ်ခုစလုံးရှိမှသာ လက်ခံသည်။
ကန့်သတ်ရက်နှင့် တူညီသော milestone ကို ပယ်ချသည်။
retirement ပြီးနောက် မော်ဒယ်ထံ ပေးပို့သော တောင်းဆိုမှုများသည် `410 Gone`.

ကိရိယာသည် မသေချာလျှင် လက်ခံမထားပါ။ ပယ်ချမှုတွင် အမျိုးအစား နှစ်မျိုးရှိသည်-

| အမျိုးအစား | ဖြစ်ပွားသည့်အခါ | ပံ့ပိုးသူက လုပ်ဆောင်နိုင်သည့်အရာ |
|---|---|---|
| မပါဝင်နိုင် | အထောက်အထားအရ မော်ဒယ်သည် မသင့်တော်ပါ- preview၊ legacy၊ deprecating၊ deprecated သို့မဟုတ် retired အဆင့်၊ အချိန်ကာလအတွင်း ကျရောက်သော milestone၊ သို့မဟုတ် အခြားဗားရှင်းသို့ ရောက်သွားနိုင်သည့် upgrade မူဝါဒ သို့မဟုတ် deployment ဖြစ်သည်။ | အခြားမော်ဒယ်တစ်ခုကို ရွေးပါ။ |
| အတည်မပြုရသေး | အထောက်အထား ပျောက်ဆုံးနေခြင်း၊ ဟောင်းနွမ်းနေခြင်း၊ ဆန့်ကျင်နေခြင်း၊ သို့မဟုတ် အခြားဒေသ၊ deployment အမျိုးအစား သို့မဟုတ် ဗားရှင်းအကြောင်း ဖြစ်နေခြင်း၊ သို့မဟုတ် ရက်စွဲသည် ကန့်သတ်ရက်ထက် နောက်ကျကြောင်း မသေချာသည့် အောက်ဆုံးကန့်သတ်ရက်သာ ဖြစ်နေခြင်း။ | အထောက်အထားကို ပြင်ဆင်ပါ၊ သို့မဟုတ် local လေ့ကျင့်ခန်းကိုသာ ကမ်းလှမ်းပါ။ |

### အောက်ဆုံးကန့်သတ်ရက်များနှင့် အဆင့်များ

မှတ်တမ်းတစ်ခုတွင် ရက်စွဲကို အောက်ဆုံးကန့်သတ်ရက်အဖြစ် သတ်မှတ်နိုင်ပြီး “ဤရက်ထက် စောမည်မဟုတ်” ဟု အဓိပ္ပာယ်ရသည်။
ကန့်သတ်ရက်ထက် နောက်ကျသော အောက်ဆုံးကန့်သတ်ရက်သည် အောင်မြင်သည်။ ၎င်းနှင့် တူညီသောရက် သို့မဟုတ် ထိုရက်မတိုင်မီရက် ဖြစ်ပါက
အမှန်တကယ်ရက်စွဲသည် နောက်ကျကြောင်း မသိနိုင်သောကြောင့် အတည်မပြုရသေးဟု သတ်မှတ်သည်။ အောက်ဆုံးကန့်သတ်ရက်ကို
မှတ်တမ်းတွင် `cloud` ဟု `public` သတ်မှတ်ထားပြီး `fine_tuned` ဟု `false`သတ်မှတ်ထားမှသာ ခွင့်ပြုသည်။ ထူးခြားသော lifecycle အခြေအနေတွင်
ထုတ်ဝေသူက လိုက်နာမလိုက်နာကို ဆုံးဖြတ်ခြင်းသည် သုံးသပ်သူ၏ တာဝန်ဖြစ်ပြီး
ကိရိယာ၏ တာဝန်မဟုတ်ပါ။

မူဝါဒဆိုင်ရာ တွက်ချက်မှုများကိုသာ အခြေခံ၍ အောက်ဆုံးကန့်သတ်ရက်ကို မသတ်မှတ်ပါနှင့်။ ထုတ်ပြန်ထားသော
retirement ရက်စွဲသည် `gpt-5.2` ဗားရှင်းအတွက် `2025-12-11` 2027-06-08 ဖြစ်ပြီး၊
ဗားရှင်းရက်စွဲပေါင်း 18 လထက် သုံးရက်စောသည် (2027-06-11)။ ထို့ကြောင့် မူဝါဒအရ တွက်ချက်ထားသော
ရက်စွဲသည် အမှန်တကယ်ရက်စွဲထက် နောက်ကျနိုင်သည်။ စာရွက်စာတမ်းတစ်ခုက အာမခံသည့်အခါမှသာ
အောက်ဆုံးကန့်သတ်ရက်ကို မှတ်တမ်းတင်ပြီး ထိုစာရွက်စာတမ်းအမည်ကို အထောက်အထားတွင် ဖော်ပြပါ။

သာ `GenerallyAvailable` (သို့မဟုတ် `GA`) အောင်မြင်သည်။ Models API သည်လည်း
`Stable`ကို ပြန်ပေးနိုင်ပြီး ကြိုတင်စစ်ဆေးမှုက ၎င်းကို အတည်မပြုရသေးဟု သတ်မှတ်သည်-
retirement အချိန်ဇယားတွင် အဆင့်ကို အတည်ပြုပြီး `GenerallyAvailable` အထောက်အထားနှင့်အတူ မှတ်တမ်းတင်ပါ။

### ထည့်သွင်းချက်များ

JSON ဖိုင်နှစ်ခု။ `fixtures/lifecycle/` ရှိ fixture များတွင် အကွက်တိုင်းကို ပြထားသည်။

inventory သည် `samples` စာရင်းပါသော အရာဝတ္ထုဖြစ်သည်။ (စာရင်းသက်သက်ကိုလည်း အသုံးပြုနိုင်သည်။)ပို့ဆောင်ထားသော နမူနာတစ်ခုစီအတွက်
ထည့်သွင်းချက်တစ်ခုစီ ပါဝင်သည်-

| အကွက် | အဓိပ္ပာယ် |
|---|---|
| `sample_path` | မော်ဒယ်ကို အသုံးပြုသည့် notebook၊ script သို့မဟုတ် သင်ခန်းစာဖိုင်။ |
| `publisher` | ရွေးချယ်နိုင်သည်။ မော်ဒယ်ထုတ်ဝေသူ။ |
| `model` | ပံ့ပိုးသူက ထုတ်ပြန်သည့် မော်ဒယ်အမည်။ |
| `version` | သုံးသပ်ထားသည့် တိကျသောဗားရှင်း။ `latest`, `default`, `auto` နှင့် ဗလာတန်ဖိုးကို ပယ်ချသည်။ |
| `location` | deployment ၏ Azure ဒေသ။ |
| `deployment_type` | deployment SKU၊ ဥပမာ `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` ကိုလည်း လက်ခံသည်။)deployment ကို အခြားဗားရှင်းသို့ ရွှေ့နိုင်သည့် မူဝါဒကို ပယ်ချသည်။ |
| `resolved_version` | ရွေးချယ်နိုင်သည်။ လက်ရှိ deployment က ပေးဆောင်နေသော ဗားရှင်း။ တန်ဖိုးသည် `version` နှင့် မတူပါက alias ပြောင်းရွှေ့သွားသည်ဟု ပယ်ချသည်။ |
| `dependencies` | ရွေးချယ်နိုင်သည်။ ဝှက်ထားသော မှီခိုမှုတစ်ခုစီတွင် `role` နှင့် အဆင့်သတ်မှတ်မော်ဒယ်ကဲ့သို့ တူညီသော tuple အကွက်များ ပါဝင်သည်။ |

lifecycle ဒေတာသည် `records` စာရင်းပါသော အရာဝတ္ထုဖြစ်သည်။ (စာရင်းသက်သက်ကိုလည်း အသုံးပြုနိုင်သည်။)
ပါဝင်ပြီး `authenticated`:

| အကွက် | အဓိပ္ပာယ် |
|---|---|
| `model`, `version`, `location`, `deployment_type` | မှတ်တမ်းက ဖော်ပြသော tuple ဖြစ်သည်။ အခြားဒေသ သို့မဟုတ် deployment အမျိုးအစားအတွက် မှတ်တမ်းသည် ဤအရာအတွက် အထောက်အထားမဟုတ်ပါ။ |
| `cloud`, `fine_tuned` | အောက်ဆုံးကန့်သတ်ရက်ကို ခွင့်ပြုရန် နှစ်ခုလုံး လိုအပ်သည်- `public` နှင့် `false`. |
| `stage` | `GenerallyAvailable` သို့မဟုတ် `GA` အောင်မြင်သည်။ `Preview` နှင့် `Legacy` တို့ကို ပယ်ချပြီး `Deprecating`, `Deprecated` တို့ကိုလည်း ပယ်ချသည်။ `Retired`. |
| `deprecation_date`, `retirement_date` | ရက်စွဲတစ်ခုဖြစ်သည့် `2027-06-08` သို့မဟုတ် ရက်စွဲနှင့် အချိန်။ ပျောက်နေသော သို့မဟုတ် မမှန်ကန်သော တန်ဖိုးကို အတည်မပြုရသေးဟု သတ်မှတ်သည်။ |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` ရက်စွဲသည် အောက်ဆုံးကန့်သတ်ရက်သာ ဖြစ်သည့်အခါ။ |
| `deprecation_evidence`, `retirement_evidence` | ရက်စွဲတစ်ခုစီကို မည်သည့်နေရာမှ ရယူခဲ့ကြောင်း ဖော်ပြသည့် စာသား။ မဖြစ်မနေ လိုအပ်သည်။ |
| `sources` | အနည်းဆုံး အရင်းအမြစ်တစ်ခု- စာရွက်စာတမ်းလင့်ခ် သို့မဟုတ် လုပ်ဆောင်ခဲ့သော command။ |
| `checked_utc` | ဒေတာကို ဖတ်ခဲ့သည့် UTC ရက်စွဲ။ ရည်ညွှန်းရက်စွဲထက် ပြက္ခဒိန်တစ်လကျော် ဟောင်းနွမ်းနေသော စစ်ဆေးမှုကို stale ဟု သတ်မှတ်သည်။ |
| `authenticated` | ကိုယ်တိုင်ကြေညာထားသည်- ကြိုတင်စစ်ဆေးမှုက ၎င်းကို မစစ်ဆေးနိုင်ပါ။ `false` ဆိုသည်မှာ ဒေတာကို အကောင့်ဝင်ခြင်းမရှိဘဲ တင်ပို့ထားခြင်းဖြစ်သည်။ ၎င်းသည် အထောက်အထားမဟုတ်ဘဲ လုပ်ဆောင်မှုကို လုပ်ဆောင်ခြင်းမရှိဟု သတ်မှတ်သည်။ |

### လုပ်ဆောင်ပါ

အထွက်ကို နေ့တိုင်းတူညီနေစေရန် `--reference-date` ကို ဖြည့်ပါ။ UTC ရှိ ယနေ့ရက်စွဲကို အသုံးပြုရန်
၎င်းကို ချန်ထားပါ။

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

ဆုတ်ယုတ်မှုစစ်ဆေးမှု inventory တွင် `gpt-5.2` ဗားရှင်း `2025-12-11`, `gpt-4o-mini`
ဗားရှင်း `2024-07-18` နှင့် deprecation ကို
အချိန်ဇယားအောက်ခြေမှတ်စုတွင်သာ ဖော်ပြထားသော Mistral မော်ဒယ်တစ်ခု ပါဝင်သည်။ ထိုရက်စွဲတွင် သုံးခုစလုံးကို ပယ်ချသည်-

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

အကောင့်ဝင်ခြင်းမရှိဘဲ တင်ပို့ထားသော ဒေတာသည် အထောက်အထားမဟုတ်ပါ။ လုပ်ဆောင်မှုကို
လုပ်ဆောင်ခြင်းမရှိဟု သတ်မှတ်ပြီး network call မပြုလုပ်ပါ-

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

သင့်နမူနာများကို သုံးသပ်ရန် တူညီသော command ကို သင့်ဖိုင်များသို့ ညွှန်ပြပါ-

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

ဗလာ inventory၊ ပျောက်ဆုံးနေသော သို့မဟုတ် ဖတ်မရသော ဖိုင်နှင့် မှတ်တမ်းမပါသော lifecycle ဖိုင်တို့ကိုလည်း
ဘာမျှ စစ်ဆေးမထားသောကြောင့် လုပ်ဆောင်ခြင်းမရှိဟု သတ်မှတ်သည်။

### ရလဒ်ကို ဖတ်ပါ

နမူနာတစ်ခုစီသည် JSON `review_records` စာရင်းတွင် သုံးသပ်ချက်မှတ်တမ်းတစ်ခုစီ ရရှိသည်။
ထိုမှတ်တမ်းကို pull request ထဲသို့ ကူးထည့်ပါ။

| သုံးသပ်ချက်မှတ်တမ်းအကွက် | JSON key |
|---|---|
| နမူနာလမ်းကြောင်း | `sample_path` |
| မော်ဒယ်နှင့် ဗားရှင်း | `model`, `version` နှင့် `resolved_version` |
| တည်နေရာ | `location` နှင့် `deployment_type` |
| အဆင့် | `stage` |
| မှတ်တိုင်နှစ်ခုစလုံးအတွက် အထောက်အထား | `deprecation.evidence` နှင့် `retirement.evidence`တို့အနက် တစ်ခုစီတွင် ၎င်း၏ `date` နှင့် `basis` (`exact` သို့မဟုတ် `lower_bound`) |
| အရင်းအမြစ်များ | `sources` |
| UTC စစ်ဆေးသည့်ရက်စွဲ | `checked_utc` |
| သုံးသပ်သူ | `reviewer` |
| ကန့်သတ်ရက် | `cutoff` |
| ဆုံးဖြတ်ချက် | `decision`, `rejection_kind` နှင့် `reasons` |
| နောက်တစ်ကြိမ် သုံးသပ်ရမည့်ရက် | `next_review`: ရည်ညွှန်းရက်စွဲပြီး တစ်လအကြာ သို့မဟုတ် မှတ်တိုင်တစ်ခု အချိန်ကာလအတွင်း ကျရောက်တော့မည်ဆိုပါက ထိုထက်စောသောရက်။ လက်ခံထားသော နမူနာတစ်ခုတွင်သာ ဤတန်ဖိုးရှိသည်။ |

ထိပ်ဆုံးအဆင့် key `network_calls` သည် အမြဲ `0`ဖြစ်သည်။ ၎င်းသည်
တိုင်းတာချက်မဟုတ်ဘဲ အမြဲတမ်းသတ်မှတ်ထားသော တန်ဖိုးဖြစ်သည်။ ကာကွယ်ရေးစမ်းသပ်မှုများသည် ကိရိယာနှစ်ခုလုံးက network module ကို import မလုပ်ကြောင်း
နှင့် လုပ်ဆောင်မှုတစ်ခုက socket မဖွင့်ကြောင်း စစ်ဆေးသည်။

### ဒေတာကို ဖတ်ရှုရန်သာ စုဆောင်းပါ

ဖတ်ရှုရန်သာ ရင်းမြစ်များကို အသုံးပြုပြီး ၎င်းတို့ကို `sources`:

- တွင် ဖော်ပြပါ။ မော်ဒယ် retirement အချိန်ဇယားနှင့် Microsoft Learn ရှိ retirement မူဝါဒ-
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  နှင့်
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- ဒေသအလိုက် မော်ဒယ်စာရင်း (Models - List, API 2024-10-01)၊ ၎င်းက
  `lifecycleStatus` နှင့် `deprecation.inference`တို့ကို retirement ရက်စွဲနှင့်အတူ ပြန်ပေးသည်-
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI query `az cognitiveservices model list --location <region>`
  သည် ဒေသအလိုက် မော်ဒယ် metadata ကို ဖတ်သည်။ ဤကိရိယာအတွက် ၎င်း၏ output ပုံစံကို
  အတည်မပြုရသေးပါ။ ထို့ကြောင့် တန်ဖိုးများကို JSON ထဲသို့ ကိုယ်တိုင်ကူးထည့်ပြီး command ကို
  အရင်းအမြစ်အဖြစ် ဖော်ပြပါ။

Learn ခွင့်ပြုချက်ဆိုင်ရာ ကိုးကားစာတမ်းအရ မော်ဒယ်စာရင်းပြုစုရန်
`Microsoft.CognitiveServices/locations/models/read` လိုအပ်ပြီး deployment စာရင်းပြုစုရန်
လိုအပ်သည်။ `Microsoft.CognitiveServices/accounts/deployments/read`ပါဝင်ပြီးသား
Reader အခန်းကဏ္ဍတွင် `*/read` control plane ပေါ်၌ ရှိသောကြောင့် နှစ်ခုစလုံးအတွက် လုံလောက်သည်။ ဤအချက်သည်
စာရွက်စာတမ်းမှ ရယူထားခြင်းဖြစ်ပြီး subscription တစ်ခုတွင် လက်တွေ့လုပ်ဆောင်စမ်းသပ်ထားခြင်း မဟုတ်ပါ။

ဤဖိုင်များထဲတွင် key၊ token၊ tenant သို့မဟုတ် subscription ID၊ endpoint များကို ဘယ်တော့မှ မထည့်ပါနှင့်။
စမ်းသပ်မှုများသည် ဤဖိုင်တွဲရှိ ဖိုင်များကို GUID၊ Azure resource လမ်းကြောင်းနှင့်
endpoint host အမည်များ၊ bearer token၊ key ကဲ့သို့သော စာသားများနှင့် အသုံးပြုသူပရိုဖိုင်လမ်းကြောင်းများအတွက် စစ်ဆေးသည်။
သို့သော် သင့်ကိုယ်ပိုင်ဖိုင်များကို စစ်ဆေး၍ မရပါ။

### မျှဝေထားသော deployment ကို အတည်ပြုပါ (သင်ကြားပို့ချသူများ)

မျှဝေထားသော deployment ဆိုသည်မှာ အတန်းတစ်ခုက project connection သို့မဟုတ်
gateway မှတစ်ဆင့် ရောက်ရှိအသုံးပြုသော deployment ဖြစ်သည်။ ဤအဆင့်များသည် metadata ကိုသာ ဖတ်ရှုသည်။

1. deployment ၏ model name၊ version နှင့် publisher ကို ဖတ်ပါ (`properties.model`),
   ၎င်း၏ SKU (`sku.name`) နှင့် ၎င်း၏ upgrade option (`properties.versionUpgradeOption`).
   Deployments - List ကိုးကားချက် (API 2024-10-01) တွင် ၎င်းတို့ကို ဖော်ပြထားသည်-
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   deployment များကို စာရင်းပြုစုရန် Azure CLI command ကို ဤနေရာတွင် အတည်မပြုရသေးပါ။
2. စာရင်းထဲရှိ entry တစ်ခုကို ရေးပါ။ `deployment_type` သည် SKU name ဖြစ်သည်။
   သင်စစ်ဆေးခဲ့သော version ကို `version` နှင့် deployment က ယခုအသုံးပြုနေသော version ကို
   တွင် ထည့်ပါ `resolved_version`; မတူညီပါက ပယ်ချမည်။ upgrade policy သည်
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` ဖြစ်ရမည်၊
   `OnceCurrentVersionExpired` deployment ကို အခြား version သို့ ရွှေ့ပြောင်းနိုင်ပြီး
   ရှင်းလင်းစွာ သတ်မှတ်ထားသော version မရှိသည့် deployment သည် ပြောင်းလဲနိုင်သော default တစ်ခုကို ရရှိသည်။
3. မြင်ကွင်းမရသော မှီခိုမှုများကို စာရင်းပြုစုပါ (grader များ၊ tool model များ၊ agent definition များ၊
   router များ) အဖြစ် `dependencies`.
4. project connection သို့မဟုတ် gateway တစ်ခုက model ရှေ့တွင် ရှိနေပါက
   အစွန်းနှစ်ဖက်စလုံးနှင့် အမှန်တကယ် backend version ကို စစ်ဆေးပါ။ connection အလုပ်လုပ်နေခြင်းသည် model ကို
   အတည်ပြုထားခြင်း မဟုတ်ပါ။
5. version၊ region သို့မဟုတ် SKU ပြောင်းလဲမှုတိုင်းပြီးနောက်၊
   provider သတိပေးချက်ရပြီးနောက်နှင့် လစဉ် preflight ကို ထပ်မံလုပ်ဆောင်ပါ။

## Foundry Local ကြိုတင်စစ်ဆေးမှု

### စစ်ဆေးသည့်အရာများ

စစ်ဆေးမှုများကို ဤအစီအစဉ်အတိုင်း လုပ်ဆောင်သည်။ Python နှင့် SDK ကို environment မှ ရယူပြီး၊
catalog စစ်ဆေးမှုများကို သိမ်းဆည်းထားသော catalog ဖိုင်နှစ်ခုမှ၊ probe ကို တိုက်ရိုက်လုပ်ဆောင်မှုမှ ရယူသည်-

1. Python သည် pinned SDK ၏ သတ်မှတ်ထားသော အပိုင်းအခြားဖြစ်သည့် 3.11 မှ 3.14 အတွင်း ဖြစ်သည်။
2. ထည့်သွင်းထားသော `foundry-local-sdk` သည် pinned release နှင့် အတိအကျ တူညီသည်။
3. alias သည် catalog ထဲတွင် ရှိသည်။ အခြား model ကို အစားထိုးအသုံးမပြုပါ။
4. alias နှင့် ၎င်း၏ CPU variant ကို `Public` ရင်းမြစ်မှ ရယူပြီး
   `apache-2.0` သို့မဟုတ် `MIT` လိုင်စင် ရှိရမည်၊ CPU variant တွင် download size ကို ဖော်ပြထားရမည်။
   download မလုပ်မီ သင်ယူသူက မြင်နိုင်ရန် size ကို ဖော်ပြသည်။
5. agent သင်ခန်းစာတစ်ခုအတွက် catalog ၏ tool-calling flag သည် true ဖြစ်ရမည်။ false ဖြစ်သော flag
   နှင့် catalog က မဖော်ပြသော flag နှစ်မျိုးစလုံးသည် အရည်အချင်းမပြည့်မီပါ။
6. probe အောင်မြင်သည်။ model တစ်ခုကို flag အရမဟုတ်ဘဲ ၎င်း၏လုပ်ဆောင်ပုံအရ လက်ခံသည်- model
   တစ်ခုသည် flag ကို true ဟု ဖော်ပြသော်လည်း tool အသွားအပြန်ကို မအောင်မြင်နိုင်ပါ။ chat သင်ခန်းစာ
   တစ်ခုအတွက် တိုတောင်းသော အဖြေတစ်ခု လိုအပ်ပြီး agent သင်ခန်းစာတစ်ခုအတွက် tool အသွားအပြန် လိုအပ်သည်။

မရှိပါက `--live` probe မရှိသဖြင့် အကောင်းဆုံးရလဒ်မှာ NOT EXECUTED ဖြစ်သည်
(`probe_not_run`သို့မဟုတ် `sdk_not_installed` SDK မရှိသည့်အခါ)။ အောင်မြင်သော
probe တစ်ခုတည်းကိုသာ ACCEPTED ဟု သတ်မှတ်သည်။ ပယ်ချမှုသည် NOT EXECUTED အကြောင်းပြချက်ထက် အမြဲဦးစားပေးပြီး နှစ်ခုစလုံးကို
စာရင်းပြုစုထားသည်။

alias မရှိပါက ဤနေရာတွင် ပယ်ချသည်။ သင်ခန်းစာတစ်ခုတွင် alias ကို code ထဲတွင်
လုပ်ဆောင်ချိန်၌ ရှာဖွေပြီး ရှင်းလင်းသောစာဖြင့် ကျော်သွားပါ။ အခြား model ကို ဘယ်တော့မှ အစားထိုးမသုံးပါနှင့်။

### catalog ကို သိမ်းဆည်းပါ

ဤ tool သည် Foundry Local CLI မှ သိမ်းဆည်းထားသော ဖိုင်နှစ်ခုမှ catalog ကို ဖတ်သည်-

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

ထို CLI ကို ပထမဆုံးအကြိမ် လုပ်ဆောင်သောအခါ Foundry Local service ကို စတင်ပြီး
execution provider များကို download လုပ်နိုင်သည်။ preflight သည် CLI ကို ဘယ်တော့မှ မလုပ်ဆောင်ပါ။ Windows PowerShell 5.1 သည်
redirect လုပ်သည့်အခါ UTF-16 ဖြင့် ရေးသားသည် `>`; tool သည် UTF-8 ကိုသာ ဖတ်ပြီး
`catalog_unreadable` ခန့်မှန်းမည့်အစား ၎င်းအကြောင်းကို ဖော်ပြသည်။

### ၎င်းကို လုပ်ဆောင်ပါ

catalog flag သည် false ဖြစ်သော alias တစ်ခုအတွက် agent သင်ခန်းစာ-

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

စစ်ဆေးသည့်ရက်စွဲသည် UTC အရ ယနေ့ရက်စွဲဖြစ်သည်။ ဤစက်တွင် Foundry Local မရှိသောကြောင့်
ပယ်ချမှုကို NOT EXECUTED အကြောင်းပြချက်နှင့်အတူ စာရင်းပြုစုထားသည်။
Foundry Local မရှိသည့်စက်တွင် catalog စစ်ဆေးမှုအားလုံး အောင်မြင်သော alias တစ်ခုသည် NOT EXECUTED ဖြစ်သည်။ ၎င်းသည်
ဘယ်တော့မှ အမှားဖြစ်ခြင်း သို့မဟုတ် download လုပ်ခြင်း မဟုတ်ပါ-

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python နှင့် SDK

| Python | ထည့်သွင်းထားသော SDK | ရလဒ် |
|---|---|---|
| 3.11 မှ 3.14 | `foundry-local-sdk` 2.4.1 | catalog စစ်ဆေးမှုများကို ဆက်လုပ်ပါ။ |
| 3.11 မှ 3.14 | အခြား မည်သည့် version မဆို | REJECTED၊ `sdk_outside_pin`. |
| 3.11 မှ 3.14 | မည်သည့်အရာမျှ မရှိပါ | NOT EXECUTED၊ `sdk_not_installed`. |
| 3.15 သို့မဟုတ် နောက်ပိုင်း၊ သို့မဟုတ် 3.11 ထက် နိမ့်သည် | မည်သည့်အရာမဆို | REJECTED၊ `python_version_unsupported`. |

သင်ခန်းစာတစ်ခု၏ requirements ထဲတွင် SDK ကို ဤကဲ့သို့ pin လုပ်ပါ-

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 နှင့် 2.5.0 wheel များတွင် `Requires-Python: <3.15,>=3.11`ကို ကြေညာထားသည်။
marker မရှိပါက Python 3.15 တွင် pip သည် အဟောင်းဖြစ်သော 1.2.x လိုင်းကို တိတ်တဆိတ် ရွေးချယ်သည် (1.2.4 ကို
တွေ့ရှိခဲ့သည်) အမှားဖြစ်မည့်အစား။ ၎င်းရှိပါက pip သည် အမှားကို ထင်ရှားစွာ ပြသသည်။
`pip install foundry-local`ကို ဘယ်တော့မှ မလုပ်ဆောင်ပါနှင့်- ထိုအမည်သည် သက်ဆိုင်မှုမရှိသော ပြင်ပအဖွဲ့အစည်း placeholder တစ်ခုဖြစ်သည်။
သင့်အဖွဲ့အစည်းက အတည်ပြုထားသော package ရင်းမြစ်မှ ထည့်သွင်းပါ။ preflight သည်
pip ၏ `==`ထက် ပိုမိုတင်းကျပ်သည်- pre-release၊ post-release သို့မဟုတ်
`2.4.1+cpu` ကဲ့သို့သော local version သည် `sdk_outside_pin`.

pin ကို ရွေးချယ်စဉ် မှတ်တမ်းတင်ထားသော smoke test များတွင် တရားဝင် weather tool
လုပ်ဆောင်စဉ်သည် `qwen2.5-0.5b` SDK 2.2.1၊ 2.3.0၊ 2.3.1၊ 2.4.0
နှင့် 2.4.1 တွင် မှန်ကန်စွာ အဖြေပေးပြီး SDK 2.5.0 တွင် ၎င်းကို ငြင်းပယ်ကြောင်း ပြသခဲ့သည်။
pin ကို မပြောင်းမီ တိုက်ရိုက် probe ကို လုပ်ဆောင်ပါ။

### တိုက်ရိုက် probe

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

ဖြင့် `--live` catalog ဖိုင်မရှိပါက alias နှင့် variant စာရင်းများကို
ထည့်သွင်းထားသော SDK မှ ရယူသည်။ catalog ဖိုင်နှစ်ခုစလုံးရှိပါက catalog ကို ဖိုင်များက ပံ့ပိုးပြီး SDK ကို
probe အတွက်သာ အသုံးပြုသည်။ `--cache-dir` သည် SDK ကို model cache သို့ ညွှန်ပြသည်။

- variant သည် local cache ထဲတွင် ရှိနှင့်ပြီးဖြစ်ရမည်။ cache ထဲတွင် မရှိသော variant ကို
  ကျော်သွားမည် (NOT EXECUTED၊ `probe_skipped`) download လုပ်မည်မဟုတ်ပါ။
- chat သင်ခန်းစာတစ်ခုသည် စကားလုံး 1 လုံးမှ 40 လုံးအထိရှိသော အဖြေတစ်ခုဖြင့် အောင်မြင်သည်။
- agent သင်ခန်းစာတစ်ခုသည် ဖတ်ရန်သာခွင့်ပြုထားသော tool ဖြင့် အသွားအပြန်ကို အောင်မြင်ရမည်၊
  `lookup_course_topic`- model သည် tool ကို ခေါ်ရမည်၊ မှန်ကန်သောအမည်နှင့်
  မှန်ကန်သော argument များကို အသုံးပြုရမည်၊ lookup သည် topic ကို ရှာတွေ့ရမည်၊ နောက်ဆုံးအဖြေသည်
  ရလဒ်ကို အသုံးပြုရမည်။
- probe အမှားစာသားကို အက္ခရာ 500 အထိ ဖြတ်တောက်ထားသည်။ ၎င်းတွင် local path များ ပါဝင်နိုင်သောကြောင့်
  မျှဝေမီ ဖတ်ရှုပါ။
- preflight သည် model သို့မဟုတ် execution provider များကို download လုပ်သည့် SDK function များကို ဘယ်တော့မှ မခေါ်ပါ၊
  model ကို register လုပ်ခြင်း သို့မဟုတ် web service စတင်ခြင်းလည်း မလုပ်ပါ။ အဆိုပါအမည်များအနက် တစ်ခုခု code ထဲတွင် ပါဝင်ပါက
  စမ်းသပ်မှု မအောင်မြင်ပါ။
- တိုက်ရိုက်လုပ်ဆောင်မှုလမ်းကြောင်းကို တကယ့် SDK ဖြင့် မစမ်းသပ်ရသေးပါ။ ဤဖိုင်၏ အဆုံးကို ကြည့်ပါ။

### စက်တွင်း model ၏ lifecycle

Foundry Local lifecycle သို့မဟုတ် retirement policy ကို ရှာမတွေ့ခဲ့ပါ။ pull request ထဲတွင်
စစ်ဆေးခဲ့သော ရင်းမြစ်များနှင့် ရက်စွဲကို "သတိပေးချက် မတွေ့ရှိ" ဟု မှတ်တမ်းတင်ပြီး
ထုတ်ဝေမီနှင့် လစဉ် ပြန်လည်စစ်ဆေးပါ။ preflight က သင့်အတွက် ဤအရာကို မလုပ်ဆောင်နိုင်ပါ။
၎င်းသည် alias တစ်ခု catalog မှ ပျောက်ကွယ်သွားကြောင်းကိုသာ သတိပြုနိုင်သည် (`alias_missing`).

A `phi-3` alias သည် သတိပေးချက်ကို ထည့်ပေးသည် `older_family`: နမူနာအသစ်များတွင် ပိုသစ်သော မျိုးဆက်ကို ဦးစားပေးပါ။
ဤသည်မှာ အသစ်ဖြစ်မှုကို ဦးစားပေးခြင်းသာဖြစ်ပြီး retirement သတိပေးချက် မဟုတ်ပါ။ သတိပေးချက်သည်
ဆုံးဖြတ်ချက်ကို ဘယ်တော့မှ မပြောင်းလဲစေပါ။

## စည်းမျဉ်းများနှင့် ၎င်းတို့၏ စမ်းသပ်မှုများ

စည်းမျဉ်း၊ NOT EXECUTED အကြောင်းပြချက်နှင့် သတိပေးချက်တိုင်းတွင် အမည်ပေးထားသော စမ်းသပ်မှုတစ်ခု `test_` နှင့် ၎င်း၏
code ရှိသည်။ `tests/test_guards.py` ရှိ guard test သည် ဤဇယားများနှင့်
code မကိုက်ညီပါက မအောင်မြင်ပါ။

### Lifecycle စည်းမျဉ်းများ

| စည်းမျဉ်း | အမျိုးအစား | အဓိပ္ပာယ် | စမ်းသပ်မှု |
|---|---|---|---|
| `inventory_incomplete` | အတည်မပြုရသေး | နမူနာလမ်းကြောင်း၊ model၊ တည်နေရာ သို့မဟုတ် deployment အမျိုးအစား ပျောက်နေသည်။ | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | အတည်မပြုရသေး | version သည် ဗလာဖြစ်နေသည်၊ latest၊ default သို့မဟုတ် auto ဖြစ်နေသည်၊ သို့မဟုတ် စစ်ဆေးအတည်ပြုထားသော version အတိအကျ မဟုတ်ပါ။ | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | ဖယ်ထုတ်ထားသည် | deployment သည် စစ်ဆေးခဲ့သော version နှင့် မတူသည့် version သို့ ဖြေရှင်းသတ်မှတ်ထားသည်။ | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | ဖယ်ထုတ်ထားသည် | upgrade policy သည် deployment ကို အခြား version သို့ ရွှေ့ပြောင်းနိုင်သည်။ | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | အတည်မပြုရသေး | upgrade policy ကို မှတ်တမ်းတင်မထားပါ။ | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | အတည်မပြုရသေး | model နှင့် version အတွက် lifecycle မှတ်တမ်း မရှိပါ။ | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | အတည်မပြုရသေး | မှတ်တမ်းများသည် အခြားတည်နေရာကို အကျုံးဝင်သောကြောင့် ဤတည်နေရာအတွက် အထောက်အထား မရှိပါ။ | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | အတည်မပြုရသေး | မှတ်တမ်းများသည် အခြား deployment အမျိုးအစားကို အကျုံးဝင်သောကြောင့် ဤအမျိုးအစားအတွက် အထောက်အထား မရှိပါ။ | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | အတည်မပြုရသေး | တူညီသော tuple အတွက် မှတ်တမ်းနှစ်ခု၏ stage သို့မဟုတ် ရက်စွဲများ ကွဲလွဲနေသည်။ | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | ဖယ်ထုတ်ထားသည် | stage သည် preview ဖြစ်သည်။ | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | ဖယ်ထုတ်ထားသည် | stage သည် legacy ဖြစ်သည်။ | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | ဖယ်ထုတ်ထားသည် | stage သည် deprecating၊ deprecated သို့မဟုတ် retired ဖြစ်သည်။ | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | အတည်မပြုရသေး | stage သည် ယေဘုယျရရှိနိုင်သောအဆင့် မဟုတ်သလို preflight သိထားသည့်အဆင့်လည်း မဟုတ်ပါ (ဥပမာ Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | အတည်မပြုရသေး | deprecation ရက်စွဲ ပျောက်နေသည် သို့မဟုတ် ရက်စွဲမဟုတ်ပါ။ | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | အတည်မပြုရသေး | retirement ရက်စွဲ ပျောက်နေသည် သို့မဟုတ် ရက်စွဲမဟုတ်ပါ။ | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | ဖယ်ထုတ်ထားသည် | deprecation ရက်စွဲသည် ဖြတ်တောက်ရက်စွဲနှင့် တူညီသည် သို့မဟုတ် ၎င်းထက် စောသည် (ရက်စွဲသည် အနိမ့်ဆုံးသတ်မှတ်ချက်ဖြစ်ပါက အတည်မပြုရသေး). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | ဖယ်ထုတ်ထားသည် | retirement ရက်စွဲသည် ဖြတ်တောက်ရက်စွဲနှင့် တူညီသည် သို့မဟုတ် ၎င်းထက် စောသည် (ရက်စွဲသည် အနိမ့်ဆုံးသတ်မှတ်ချက်ဖြစ်ပါက အတည်မပြုရသေး). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | အတည်မပြုရသေး | အနိမ့်ဆုံးသတ်မှတ်ချက်တစ်ခုသည် public cloud နှင့် fine-tuned မလုပ်ထားသော model တစ်ခုအတွက်သာ အကျုံးဝင်သည်။ | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | အတည်မပြုရသေး | milestone တစ်ခုတွင် ၎င်း၏ရက်စွဲ ဘယ်နေရာမှရသည်ကို ဖော်ပြသော အထောက်အထားစာသား မရှိပါ။ | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | အတည်မပြုရသေး | မှတ်တမ်းတွင် ရင်းမြစ် မဖော်ပြထားပါ။ | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | အတည်မပြုရသေး | UTC စစ်ဆေးသည့်ရက်စွဲ ပျောက်နေသည်၊ ရက်စွဲမဟုတ်ပါ သို့မဟုတ် ရည်ညွှန်းရက်စွဲထက် နောက်ကျနေသည်။ | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | အတည်မပြုရသေး | စစ်ဆေးမှုသည် ရည်ညွှန်းရက်စွဲထက် ပြက္ခဒိန်လတစ်လကျော် ပိုဟောင်းနေသည်။ | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | မှီခိုမှုသည် | ဖြစ်ပါက ဖယ်ထုတ်ထားသည်၊ သို့မဟုတ် အတည်မပြုရသေး (ဝှက်ထားသော မှီခိုမှုတစ်ခု) တူညီသော စည်းမျဉ်းများအရ မအောင်မြင်ခဲ့သည်။ | `LifecycleRuleTests.test_ineligible_dependency` |

### Lifecycle: NOT EXECUTED

| အကြောင်းရင်း | အမျိုးအစား | အဓိပ္ပာယ် | စမ်းသပ်မှု |
|---|---|---|---|
| `no_inventory` | မလုပ်ဆောင်ရသေး | စာရင်းတွင် ဖြန့်ချိထားသော နမူနာ မပါရှိသဖြင့် မည်သည့်အရာကိုမျှ မစစ်ဆေးခဲ့ပါ။ | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | မလုပ်ဆောင်ရသေး | lifecycle မှတ်တမ်းများ မရှိသဖြင့် မည်သည့်အရာကိုမျှ သက်သေပြ၍ မရပါ။ | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | မလုပ်ဆောင်ရသေး | ဝင်ရောက်မထားဘဲ lifecycle data ကို export လုပ်ထားသောကြောင့် ၎င်းသည် အထောက်အထား မဟုတ်ပါ။ | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | မလုပ်ဆောင်ရသေး | data ဖိုင် ပျောက်နေသည်၊ UTF-8 JSON မဟုတ်ပါ သို့မဟုတ် ပုံစံမှားနေသည်။ | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local စည်းမျဉ်းများ

| စည်းမျဉ်း | အမျိုးအစား | အဓိပ္ပာယ် | စမ်းသပ်မှု |
|---|---|---|---|
| `python_version_unsupported` | ပယ်ချသည် | Python သည် pinned SDK ၏ သတ်မှတ်ထားသော အပိုင်းအခြားဖြစ်သည့် 3.11 မှ 3.14 အတွင်း မရှိပါ။ | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | ပယ်ချသည် | ထည့်သွင်းထားသော foundry-local-sdk သည် pinned release နှင့် အတိအကျ မတူညီပါ။ | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | ပယ်ချသည် | alias သည် catalog ထဲတွင် မရှိပါ။ အခြား model ကို အစားထိုးအသုံးမပြုပါ။ | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | ပယ်ချသည် | alias မှတ်တမ်း သို့မဟုတ် ၎င်း၏ CPU variant သည် Public ရင်းမြစ်မှ မဟုတ်ပါ။ | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | ပယ်ချသည် | လိုင်စင် ပျောက်နေသည် သို့မဟုတ် apache-2.0၊ MIT မဟုတ်ပါ။ | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | ပယ်ချသည် | alias တွင် CPU variant မရှိပါ။ | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | ပယ်ချသည် | CPU variant တွင် download size ကို ဖော်ပြမထားပါ။ | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | ပယ်ချထားသည် | agent lesson တစ်ခုတွင် tool calling လိုအပ်သော်လည်း catalog flag သည် false ဖြစ်သည်။ | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | ပယ်ချထားသည် | agent lesson တစ်ခုတွင် tool calling လိုအပ်သော်လည်း catalog တွင် flag မရှိပါ။ | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | ပယ်ချထားသည် | probe ကို လုပ်ဆောင်ခဲ့ပြီး flag က မည်သို့ပင်ဆိုစေကာမူ model သည် ၎င်းကို မအောင်မြင်ခဲ့ပါ။ | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: မလုပ်ဆောင်ရသေး

| အကြောင်းရင်း | အမျိုးအစား | ဆိုလိုသည်မှာ | စမ်းသပ်မှု |
|---|---|---|---|
| `sdk_not_installed` | မလုပ်ဆောင်ရသေး | foundry-local-sdk ကို ထည့်သွင်းထားခြင်းမရှိသောကြောင့် ဤနေရာတွင် Foundry Local မရှိပါ။ | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | မလုပ်ဆောင်ရသေး | catalog ဒေတာ မပေးထားပါ။ catalog ဖိုင်နှစ်ခုလုံးကို ပေးပါ သို့မဟုတ် --live ကို အသုံးပြုပါ။ | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | မလုပ်ဆောင်ရသေး | catalog ဖိုင်တစ်ခု ပျောက်နေသည်၊ UTF-8 JSON မဟုတ်ပါ၊ သို့မဟုတ် ပုံစံမှားနေသည်။ | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | မလုပ်ဆောင်ရသေး | live probe ကို တောင်းဆိုထားခြင်းမရှိပါ။ variant ကို cache ထဲတွင်ထားပြီး --live ကို ပေးပါ။ | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | မလုပ်ဆောင်ရသေး | variant သည် local model cache ထဲတွင် မရှိပါ။ ဤ preflight သည် မည်သည့်အရာကိုမျှ ဒေါင်းလုဒ်လုပ်မည်မဟုတ်ပါ။ | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | မလုပ်ဆောင်ရသေး | live runtime ကို ဖွင့်၍မရခဲ့ပါ။ | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: သတိပေးချက်များ

| သတိပေးချက် | အမျိုးအစား | ဆိုလိုသည်မှာ | စမ်းသပ်မှု |
|---|---|---|---|
| `older_family` | သတိပေးချက် | phi-3 family သည် ပိုဟောင်းနေပြီဖြစ်သည်။ နမူနာအသစ်များတွင် ပိုသစ်သော family ကို ဦးစားပေးသင့်သည်။ | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | သတိပေးချက် | probe ပြီးဆုံးခဲ့သော်လည်း SDK ကို ပိတ်ရာတွင် အမှားဖြစ်ခဲ့သည်။ | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## အခြားအခြေအနေများနှင့် ၎င်းတို့၏ စမ်းသပ်မှုများ

| အခြေအနေ | စမ်းသပ်မှု |
|---|---|
| အထောက်အထားရှိပြီး အကျုံးဝင်သော tuple တစ်ခုကို milestone နှစ်ခုစလုံးက နောက်ကျနေပါက လက်ခံသည် | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| cutoff ရက်စွဲနှင့် တူညီသော milestone ကို ပယ်ချသည် | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| cutoff ပြီးနောက် တစ်ရက်တွင်ရှိသော အောက်ဆုံးကန့်သတ်ချက်ကို လက်ခံသည် | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| window အတွင်းရှိ milestone တစ်ခုခုရှိပါက နမူနာကို ပယ်ချသည် | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| cutoff ကို လကုန်ရက်အထိ ကန့်သတ်ထားသည် | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` 2025-12-11 ဗားရှင်း၊ 2027-06-08 တွင် ရပ်ဆိုင်းမည် | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` 2024-07-18 ဗားရှင်း | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| အောက်ခြေမှတ်စုတွင်သာ ဖော်ပြထားသော deprecation | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| ပယ်ချမှု fixture တစ်ခုစီက ၎င်းနှင့်သက်ဆိုင်သည့် စည်းမျဉ်းကို ဖြစ်ပေါ်စေသည် | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| deprecate လုပ်ပြီးသား grader သည် နမူနာကို ပယ်ချသည် | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| အထောက်အထားမပြုရသေးသော export ကို မလုပ်ဆောင်ရသေး | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| lifecycle ရလဒ်တိုင်းတွင် network call အရေအတွက် သုညဟု ဖော်ပြသည် | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| chat lesson ကို probe အောင်မြင်ပြီးမှသာ လက်ခံသည် | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| agent lesson ကို tool round trip အောင်မြင်ပြီးမှသာ လက်ခံသည် | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Foundry Local မရှိသော စက်တွင် မလုပ်ဆောင်ရသေးဟု သတ်မှတ်ပြီး မည်သည့်အရာကိုမျှ ဖွင့်မထားပါ | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| live run သည် cache မရှိသော variant ကို မထိပါ | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixture များ

fixture အားလုံးသည် အော့ဖ်လိုင်း JSON များဖြစ်ပြီး `description`မည်သည့် tenant၊
subscription၊ deployment အမည်၊ key သို့မဟုတ် endpoint ကိုမျှ မပါဝင်ပါ။

| Fixture | အကြောင်းအရာ |
|---|---|
| `lifecycle/records.json` | Lifecycle မှတ်တမ်းများ။ `gpt-5.2`, `gpt-4o-mini` နှင့် `mistral-document-ai-2512` မှတ်တမ်းများတွင် ဒေသဆိုင်ရာ model စာရင်းနှင့် 2026-12-11 ရက်နေ့က retirement အချိန်ဇယားမှ ဖတ်ယူထားသော တန်ဖိုးများ ပါရှိသည် (ထို `gpt-5.2` deprecation သည် အောက်ဆုံးကန့်သတ်ချက်ဖြစ်သည်)။ မှတ်တမ်းတိုင်းသည် `example-*` SYNTHETIC ဖြစ်သည်။ |
| `lifecycle/records_unauthenticated.json` | လက်မှတ်မထိုးဘဲ export လုပ်ရန် ကြိုးစားခဲ့သည်။ |
| `lifecycle/inventory_eligible.json` | 2026-12-11 တွင် လက်ခံထားသော SYNTHETIC နမူနာများ။ |
| `lifecycle/inventory_regression.json` | regression နမူနာ သုံးခုဖြစ်ပြီး 2026-12-11 တွင် အားလုံးကို ပယ်ချခဲ့သည်။ |
| `lifecycle/inventory_rejections.json` | တစ်ခုစီက စည်းမျဉ်းတစ်ခုကို ဖြစ်ပေါ်စေသော SYNTHETIC နမူနာများ။ |
| `lifecycle/inventory_empty.json` | နမူနာမရှိပါ: မလုပ်ဆောင်ရသေး။ |
| `foundry_local/aliases.json` | ပုံစံ `foundry model list -o json`အစစ်အမှန် export တစ်ခုမှ ကူးယူထားသော မှတ်တမ်း ကိုးခုနှင့် SYNTHETIC `example-*` source၊ licence နှင့် size စည်းမျဉ်းများအတွက် မှတ်တမ်းများ။ |
| `foundry_local/variants.json` | ပုံစံ `foundry model list --variants -o json`အစစ်အမှန်နှင့် SYNTHETIC ခွဲခြားမှု တူညီသည်။ |
| `foundry_local/environments.json` | Python နှင့် SDK ပေါင်းစပ်မှု အမည်များဖြစ်ပြီး Python 3.15 နှင့် 2.5.0၊ 1.2.4 SDK များ ပါဝင်သည်။ ၎င်းတို့သည် ဖော်ပြချက်များသာဖြစ်ပြီး အမှန်တကယ် interpreter များ မဟုတ်ပါ။ |
| `foundry_local/probe_results.json` | စမ်းသပ်မှုအတုအစားထိုးများအဖြစ် အသုံးပြုသော probe ရလဒ်များ။ မအောင်မြင်မှုနှစ်ခုကို SDK 2.5.0 မှ မှတ်တမ်းတင်ထားပြီး အောင်မြင်မှုနှင့် cache မရှိသည့် ပုံစံများကို တည်ဆောက်ထားသည်။ |

စာရင်းများရှိ လမ်းကြောင်းများသည် နမူနာနေရာယူစာသားများသာဖြစ်ပြီး ဤ repository ထဲရှိ ဖိုင်များ မဟုတ်ပါ။
အစစ်အမှန်မှတ်တမ်းများရှိ ရက်စွဲများကို 2026-12-11 တွင် ဖတ်ယူထားပြီး အချိန်ကြာလာသည်နှင့် မမှန်တော့နိုင်ပါ။ အားကိုးမီ
ဆုံးဖြတ်ချက်အသစ်ချရန်အတွက် ၎င်းတို့ကို source များမှ ပြန်လည်မွမ်းမံပါ။

## အတည်မပြုရသေးသည့်အရာများ

- Foundry Local live probe ကို အမှန်တကယ် SDK နှင့် စမ်းသပ်လုပ်ဆောင်ရသေးခြင်းမရှိပါ။ စမ်းသပ်မှုများသည်
  ၎င်းကို fake SDK မှတစ်ဆင့်သာ စမ်းသပ်သည် (`tests/_fake_sdk.py`).
- SDK ကို စတင်ပြင်ဆင်ခြင်း သို့မဟုတ် ၎င်း၏ catalog ကို စာရင်းပြုစုခြင်းက
  network တောင်းဆိုမှုများ ပြုလုပ်ခြင်းရှိမရှိ အတည်မပြုရသေးပါ။ `--live` network ကို အသုံးပြုနိုင်သည်ဟု ယူဆပါ။
- SDK catalog က `Public` source နှင့် မည်သို့ချိတ်ဆက်ထားသည်ကို အတည်မပြုရသေးပါ။ မှတ်တမ်းတင်ထားသော run တစ်ခုတွင်
  CLI က 53 ခုစာရင်းပြုစုခဲ့သော်လည်း SDK က alias 52 ခုကို စာရင်းပြုစုခဲ့ပြီး၊
  `deepseek-r1-1.5b`မပါဝင်ပါ။ live catalog တွင် ထို alias ကို `alias_missing` အဖြစ်၊
  CLI export တွင် `no_cpu_variant`အဖြစ် ဖော်ပြထားသည်။ နှစ်ခုစလုံးကို ပယ်ချသည်။
- output ပုံစံများနှင့် `az cognitiveservices model list` deployment များကို စာရင်းပြုစုသည့် command ၏
  output ပုံစံများကို အတည်မပြုရသေးပါ။
- မှတ်တမ်းတင်ထားသော မအောင်မြင်မှုများသည် သတ်မှတ်ထားသည့် 2.4.1 မဟုတ်ဘဲ SDK 2.5.0 ကို အသုံးပြုထားသည်။
  `lookup_course_topic` probe ကို 2.4.1 တွင် လုပ်ဆောင်ရသေးခြင်းမရှိပါ။
- alias တစ်ခုစီအတွက် CPU variant တစ်ခုသာ ရှိသည်ဟု ယူဆထားသည်။ စာရင်းတွင် ပထမဆုံးပါသော variant ဖြစ်သည်။
- offset မပါသော ရက်စွဲနှင့် အချိန်ကို UTC ဟု သတ်မှတ်သည်။
- guard စမ်းသပ်မှုများသည် အန္တရာယ်သတိပေးသည့် tripwire များသာဖြစ်ပြီး သက်သေပြချက်များ မဟုတ်ပါ။ ၎င်းတို့သည် import များနှင့် အမည်များကို စစ်ဆေးပြီး
  မည်သည့် code path ကမျှ network သို့ မရောက်ကြောင်း မပြနိုင်ပါ။
- စမ်းသပ်မှုများကို Windows တွင်သာ၊ Python 3.10 မှ 3.15.2 အထိ အသုံးပြုပြီး လုပ်ဆောင်ခဲ့သည်။ Python 3.15
  အတွက် Foundry Local preflight ကို ဖော်ပြထားသော environment ဖြင့် စစ်ဆေးထားပြီး၊
  သတ်မှတ်ထားသည့် SDK က 3.15 ကို
  မပံ့ပိုးသောကြောင့် အမှန်တကယ် 3.15 interpreter ပေါ်ရှိ SDK ဖြင့် မစစ်ဆေးထားပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->