# Hollywood Heads Dataset ကို အသုံးပြု၍ ဦးခေါင်းများကို ရှာဖွေခြင်း

ဓာတ်ခွဲခန်းတာဝန်၊ [AI for Beginners သင်ရိုးညွှန်းတမ်း](https://github.com/microsoft/ai-for-beginners).

## လုပ်ငန်းတာဝန်

ဗီဒီယိုစောင့်ကြည့်ကင်မရာမှ ရရှိသော ဗီဒီယိုစီးကြောင်းတွင် လူအရေအတွက်ကို ရေတွက်ခြင်းသည် ဆိုင်တစ်ဆိုင်သို့ လာရောက်သူအရေအတွက်၊ စားသောက်ဆိုင်တစ်ဆိုင်တွင် လူအများဆုံးဖြစ်သောအချိန်များ စသည်တို့ကို ခန့်မှန်းနိုင်စေမည့် အရေးကြီးသော လုပ်ငန်းတစ်ခုဖြစ်သည်။ ဤလုပ်ငန်းကို ဖြေရှင်းရန် မတူညီသောထောင့်များမှ လူ့ဦးခေါင်းများကို ရှာဖွေဖော်ထုတ်နိုင်ရန် လိုအပ်သည်။ လူ့ဦးခေါင်းများကို ရှာဖွေဖော်ထုတ်နိုင်သည့် အရာဝတ္ထုရှာဖွေဖော်ထုတ်ရေးမော်ဒယ်တစ်ခုကို လေ့ကျင့်ရန် [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## ဒေတာအစု

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) တွင် ဟောလိဝုဒ်ရုပ်ရှင်များမှ ရုပ်ရှင်ဖရိမ် 224,740 ခုအတွင်း မှတ်သားထားသော လူ့ဦးခေါင်း 369,846 ခု ပါဝင်သည်။ ၎င်းကို [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ဖော်မတ်ဖြင့် ပံ့ပိုးထားပြီး၊ ပုံတစ်ပုံစီအတွက် အောက်ပါကဲ့သို့သော XML ဖော်ပြချက်ဖိုင်တစ်ခုလည်း ပါဝင်သည်-

```xml
<annotation>
	<folder>HollywoodHeads</folder>
	<filename>mov_021_149390.jpeg</filename>
	<source>
		<database>HollywoodHeads 2015 Database</database>
		<annotation>HollywoodHeads 2015</annotation>
		<image>WILLOW</image>
	</source>
	<size>
		<width>608</width>
		<height>320</height>
		<depth>3</depth>
	</size>
	<segmented>0</segmented>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>201</xmin>
			<ymin>1</ymin>
			<xmax>480</xmax>
			<ymax>263</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>3</xmin>
			<ymin>4</ymin>
			<xmax>241</xmax>
			<ymax>285</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
</annotation>
```

ဤဒေတာအစုတွင် အရာဝတ္ထုအမျိုးအစားတစ်မျိုးတည်းသာ ရှိသည် `head`ဖြစ်ပြီး၊ ဦးခေါင်းတစ်ခုစီအတွက် bounding box ၏ ကိုဩဒိနိတ်များကို ရရှိနိုင်သည်။ XML ကို Python စာကြည့်တိုက်များဖြင့် ခွဲခြမ်းစိတ်ဖြာနိုင်သည်၊ သို့မဟုတ် [ဤစာကြည့်တိုက်](https://pypi.org/project/pascal-voc/) ကို အသုံးပြု၍ PASCAL VOC ဖော်မတ်ကို တိုက်ရိုက် ကိုင်တွယ်နိုင်သည်။

## အရာဝတ္ထုရှာဖွေဖော်ထုတ်ရေးကို လေ့ကျင့်ခြင်း 

အောက်ပါနည်းလမ်းများထဲမှ တစ်ခုကို အသုံးပြု၍ အရာဝတ္ထုရှာဖွေဖော်ထုတ်ရေးမော်ဒယ်တစ်ခုကို လေ့ကျင့်နိုင်သည်-

* အသုံးပြု၍ [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) နှင့် ၎င်း၏ Python API ကို အသုံးပြုပြီး cloud ပေါ်တွင် မော်ဒယ်ကို အလိုအလျောက် လေ့ကျင့်ခြင်း။ Custom Vision သည် မော်ဒယ်ကို လေ့ကျင့်ရန် ပုံအနည်းငယ်ရာကျော်ထက် ပိုမိုအသုံးပြုနိုင်မည်မဟုတ်သောကြောင့် ဒေတာအစုကို ကန့်သတ်ရန် လိုအပ်နိုင်သည်။
* မှ ဥပမာကို အသုံးပြု၍ [Keras သင်ခန်းစာ](https://keras.io/examples/vision/retinanet/) RetinaNet မော်ဒယ်ကို လေ့ကျင့်ရန်။
* အသုံးပြု၍ [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) torchvision တွင် ပါဝင်ပြီးသား module။
* တွင် ဖော်ပြထားသည့်အတိုင်း torchvision မှ ကြိုတင်လေ့ကျင့်ထားသော detector ကို fine-tune လုပ်ခြင်း။ [TorchVision အရာဝတ္ထုရှာဖွေဖော်ထုတ်ရေး Fine-tuning သင်ခန်းစာ](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)။ ဤနည်းလမ်းသည် ဒေတာအစု၏ အပိုင်းငယ်တစ်ခုမှ ရလဒ်ကောင်းတစ်ခုကို အမြန်ဆုံးရရှိနိုင်စေသည်။ [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) မှတ်စုစာအုပ်တွင် ထိုကဲ့သို့သော detector ကို မည်သို့ load လုပ်၍ run လုပ်ရမည်ကို ပြထားသည်။

## အဓိကအချက်

အရာဝတ္ထုရှာဖွေဖော်ထုတ်ခြင်းသည် လုပ်ငန်းနယ်ပယ်တွင် မကြာခဏ လိုအပ်သော လုပ်ငန်းတစ်ခုဖြစ်သည်။ အရာဝတ္ထုရှာဖွေဖော်ထုတ်ရန် အသုံးပြုနိုင်သည့် ဝန်ဆောင်မှုအချို့ ရှိသော်လည်း (ဥပမာ [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))၊ အရာဝတ္ထုရှာဖွေဖော်ထုတ်ခြင်း မည်သို့လုပ်ဆောင်သည်ကို နားလည်ပြီး မိမိကိုယ်ပိုင်မော်ဒယ်များကို လေ့ကျင့်နိုင်ရန် အရေးကြီးသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->