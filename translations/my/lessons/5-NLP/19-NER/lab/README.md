# NER

မှ လက်တွေ့တာဝန် [စတင်သူများအတွက် AI သင်ရိုးညွှန်းတမ်း](https://github.com/microsoft/ai-for-beginners).

## လုပ်ငန်းတာဝန်

ဤလက်တွေ့ခန်းတွင် ဆေးဘက်ဆိုင်ရာ အသုံးအနှုန်းများအတွက် အမည်တပ်ထားသော အရာများကို ခွဲခြားသတ်မှတ်သည့် မော်ဒယ်တစ်ခုကို လေ့ကျင့်ပေးရပါမည်။

## ဒေတာအစု

NER မော်ဒယ်ကို လေ့ကျင့်ရန် ဆေးဘက်ဆိုင်ရာအရာများကို မှန်ကန်စွာ အညွှန်းတပ်ထားသော ဒေတာအစုတစ်ခု လိုအပ်ပါသည်။ [BC5CDR ဒေတာအစု](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) တွင် စာတမ်းပေါင်း ၁၅၀၀ ကျော်မှ ရောဂါများနှင့် ဓာတုပစ္စည်းများအဖြစ် အညွှန်းတပ်ထားသော အရာများ ပါဝင်သည်။ ၎င်းတို့၏ ဝဘ်ဆိုက်တွင် စာရင်းသွင်းပြီးနောက် ဒေတာအစုကို ဒေါင်းလုဒ်လုပ်နိုင်သည်။

BC5CDR ဒေတာအစုသည် အောက်ပါအတိုင်းဖြစ်သည်။

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

ဤဒေတာအစုတွင် ပထမစာကြောင်းနှစ်ကြောင်း၌ စာတမ်းခေါင်းစဉ်နှင့် အကျဉ်းချုပ် ပါရှိပြီး၊ ထို့နောက် ခေါင်းစဉ်နှင့် အကျဉ်းချုပ်အပိုင်းအတွင်းရှိ အစနှင့် အဆုံးနေရာများအပါအဝင် တစ်ခုချင်းစီသော အရာများ ပါရှိသည်။ အရာအမျိုးအစားအပြင် ဆေးဘက်ဆိုင်ရာ အွန်တိုလိုဂျီတစ်ခုအတွင်းရှိ ထိုအရာ၏ အွန်တိုလိုဂျီ ID ကိုလည်း ရရှိသည်။

၎င်းကို BIO ကုဒ်သတ်မှတ်မှုပုံစံသို့ ပြောင်းရန် Python ကုဒ်အချို့ ရေးသားရန် လိုအပ်ပါမည်။

## ကွန်ရက်

NER ကို ပထမဆုံး စမ်းသပ်ရန် သင်ခန်းစာအတွင်း မြင်တွေ့ခဲ့သည့် ကျွန်ုပ်တို့၏ ဥပမာကဲ့သို့ LSTM ကွန်ရက်ကို အသုံးပြုနိုင်သည်။ သို့သော် NLP လုပ်ငန်းများတွင်၊ [Transformer ဗိသုကာပုံစံ](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))၊ အထူးသဖြင့် [BERT ဘာသာစကားမော်ဒယ်များ](https://en.wikipedia.org/wiki/BERT_(language_model)) သည် ပိုမိုကောင်းမွန်သော ရလဒ်များကို ပေးစွမ်းသည်။ ကြိုတင်လေ့ကျင့်ထားသော BERT မော်ဒယ်များသည် ဘာသာစကားတစ်ခု၏ ယေဘုယျဖွဲ့စည်းပုံကို နားလည်ကြပြီး၊ ဒေတာအစုငယ်များနှင့် တွက်ချက်မှုကုန်ကျစရိတ် အတော်အတန်နည်းပါးစွာဖြင့် သီးခြားလုပ်ငန်းများအတွက် ထပ်မံညှိနှိုင်းလေ့ကျင့်နိုင်သည်။

ဆေးဘက်ဆိုင်ရာ အခြေအနေများတွင် NER ကို အသုံးချရန် ရည်ရွယ်ထားသောကြောင့် ဆေးဘက်ဆိုင်ရာစာသားများဖြင့် လေ့ကျင့်ထားသည့် BERT မော်ဒယ်ကို အသုံးပြုခြင်းသည် သင့်လျော်သည်။ Microsoft Research က [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (ယခင်က အမည်ပေးထားခဲ့သည့် *PubMedBERT*; အကြောင်းကို [ထုတ်ဝေထားသော စာတမ်း](https://arxiv.org/abs/2007.15779))ကို ကြည့်ပါ။ ၎င်းကို [PubMed](https://pubmed.ncbi.nlm.nih.gov/) သိုလှောင်ရုံမှ အကျဉ်းချုပ်များဖြင့် အစမှစ၍ ကြိုတင်လေ့ကျင့်ထားသည်။

ဖြစ်သော *လက်တွေ့တွင် အများလက်ခံအသုံးပြုသည့်* Transformer မော်ဒယ်များကို လေ့ကျင့်ရန် စံသတ်မှတ်ထားသည့် [Hugging Face Transformers](https://huggingface.co/) စာကြည့်တိုက်ဖြစ်သည်။ ၎င်းတွင် BiomedBERT အပါအဝင် အသိုင်းအဝိုင်းက ထိန်းသိမ်းထားသော ကြိုတင်လေ့ကျင့်ပြီး မော်ဒယ်များ၏ သိုလှောင်ရုံလည်း ပါဝင်သည်။ ဤမော်ဒယ်ကို ဖွင့်ပြီး အသုံးပြုရန် ကုဒ်လိုင်းအနည်းငယ်သာ လိုအပ်သည်။

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

၎င်းက ကျွန်ုပ်တို့အား `model` ကိုယ်တိုင်ကို ပေးစွမ်းပြီး၊ ၎င်းကို token အမျိုးအစားခွဲခြားသည့် လုပ်ငန်းအတွက် `classes` အတန်းအစားအရေအတွက်ဖြင့် တည်ဆောက်ထားသည့်အပြင် `tokenizer` ထည့်သွင်းစာသားကို token များအဖြစ် ခွဲပေးနိုင်သော အရာဝတ္ထုကိုလည်း ပေးစွမ်းသည်။ BiomedBERT ၏ token ခွဲခြားပုံကို ထည့်သွင်းစဉ်းစားကာ ဒေတာအစုကို BIO ပုံစံသို့ ပြောင်းရန် လိုအပ်ပါမည်။ [ဤ Python ကုဒ်အပိုင်း](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) ကို နမူနာယူနိုင်သည်။

## အဓိကအချက်

ဤလုပ်ငန်းတာဝန်သည် သဘာဝဘာသာစကားဖြင့် ရေးသားထားသော စာသားအမြောက်အမြားမှ ပိုမိုသိရှိနားလည်လိုပါက သင်အမှန်တကယ် လုပ်ဆောင်ရဖွယ်ရှိသော လုပ်ငန်းနှင့် အလွန်နီးစပ်သည်။ ကျွန်ုပ်တို့၏ အခြေအနေတွင် လေ့ကျင့်ထားသော မော်ဒယ်ကို [COVID နှင့်သက်ဆိုင်သော စာတမ်းများ၏ ဒေတာအစု](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) တွင် အသုံးချပြီး မည်သည့်အချက်အလက်များကို ရရှိနိုင်မည်ကို ကြည့်ရှုနိုင်သည်။ [ဤဘလော့ဂ်ပို့စ်](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) နှင့် [ဤစာတမ်း](https://www.mdpi.com/2504-2289/6/1/4) တို့တွင် NER ကို အသုံးပြု၍ ဤစာတမ်းစုအပေါ် မည်သို့သော သုတေသနများ လုပ်ဆောင်နိုင်သည်ကို ဖော်ပြထားသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->