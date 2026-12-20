# Hollywood Heads Dataset ကို အသုံးပြု၍ ဦးခေါင်းများကို ရှာဖွေခြင်း

ဓာတ်ခွဲခန်းတာဝန် [AI for Beginners Curriculum မှ](https://github.com/microsoft/ai-for-beginners).

## လုပ်ဆောင်ရမည့်တာဝန်

စောင့်ကြည့်ရေးကင်မရာမှ ရရှိသော ဗီဒီယိုထဲရှိ လူအရေအတွက်ကို ရေတွက်ခြင်းသည် ဆိုင်တစ်ဆိုင်သို့ လာရောက်သူအရေအတွက်၊ စားသောက်ဆိုင်တစ်ဆိုင်တွင် လူအများဆုံးလာရောက်သည့်အချိန်များ စသည်တို့ကို ခန့်မှန်းနိုင်စေမည့် အရေးကြီးသော လုပ်ငန်းတာဝန်တစ်ခုဖြစ်သည်။ ဤလုပ်ငန်းတာဝန်ကို ဖြေရှင်းရန် မတူညီသော ထောင့်များမှ လူ့ဦးခေါင်းများကို ရှာဖွေဖော်ထုတ်နိုင်ရန် လိုအပ်သည်။ လူ့ဦးခေါင်းများကို ရှာဖွေဖော်ထုတ်ရန် အရာဝတ္ထုရှာဖွေမှုမော်ဒယ်တစ်ခုကို လေ့ကျင့်ရန်အတွက် ကျွန်ုပ်တို့ အသုံးပြုနိုင်သည့် [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## ဒေတာအစု

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) တွင် ဟောလိဝုဒ်ရုပ်ရှင်များမှ ရုပ်ရှင်ဖရိမ် ၂၂၄,၇၄၀ ခုအတွင်း မှတ်သားအညွှန်းတပ်ထားသော လူ့ဦးခေါင်း ၃၆၉,၈၄၆ ခု ပါဝင်သည်။ ၎င်းကို [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) ဖော်မတ်ဖြင့် ပေးထားပြီး ပုံတစ်ပုံစီအတွက် အောက်ပါကဲ့သို့သော XML ဖော်ပြချက်ဖိုင်တစ်ခုလည်း ပါရှိသည်။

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

ဤဒေတာအစုတွင် အရာဝတ္ထုအမျိုးအစား `head`တစ်မျိုးတည်းသာ ရှိပြီး၊ ဦးခေါင်းတစ်ခုစီအတွက် ဘောင်ကွက်၏ ကိုဩဒိနိတ်များကို ရရှိနိုင်သည်။ XML ကို Python စာကြည့်တိုက်များဖြင့် ဖတ်ယူနိုင်သလို [ဤစာကြည့်တိုက်](https://pypi.org/project/pascal-voc/) ကို အသုံးပြု၍ PASCAL VOC ဖော်မတ်ကို တိုက်ရိုက် ကိုင်တွယ်နိုင်သည်။

## အရာဝတ္ထုရှာဖွေမှုကို လေ့ကျင့်ခြင်း 

အောက်ပါနည်းလမ်းများထဲမှ တစ်ခုကို အသုံးပြု၍ အရာဝတ္ထုရှာဖွေမှုမော်ဒယ်တစ်ခုကို လေ့ကျင့်နိုင်သည်။

* ဥပမာကို အသုံးပြု၍ [Keras tutorial](https://keras.io/examples/vision/retinanet/) မှ RetinaNet မော်ဒယ်ကို လေ့ကျင့်ခြင်း။
* အောက်ပါ [torchvision RetinaNet model](https://pytorch.org/vision/stable/models/retinanet.html).
* ကို အသုံးပြုပြီး ကြိုတင်လေ့ကျင့်ထားသော detector တစ်ခုကို ညှိနှိုင်းလေ့ကျင့်ရန်။ ဤနည်းလမ်းကို [TorchVision Object Detection Finetuning tutorial](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)တွင် ဖော်ပြထားသည်။ [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) notebook တွင် ကြိုတင်လေ့ကျင့်ထားသော detector တစ်ခုကို မည်သို့ ဖွင့်၍ လုပ်ဆောင်ရမည်ကို ပြသထားသည်။

Azure Custom Vision သည် ယခင်က အခြား cloud ရွေးချယ်စရာတစ်ခုဖြစ်ခဲ့သော်လည်း Microsoft သည် ၎င်းကို 2028 ခုနှစ်၊ စက်တင်ဘာလ 25 ရက်နေ့တွင် ရပ်ဆိုင်းမည်ဖြစ်သည်။ အောက်ပါ [ပြောင်းရွှေ့အသုံးပြုရန် လမ်းညွှန်ချက်](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) ကို ကြည့်ပါ။ ၎င်းကို အသုံးပြုနေပြီးသားဖြစ်ပါက အထက်ပါ ဒေသတွင်းနည်းလမ်းများအတွက် cloud စာရင်းသွင်းမှု မလိုအပ်ပါ။

## အဓိကအချက်

စက်မှုလုပ်ငန်းများတွင် အရာဝတ္ထုရှာဖွေခြင်းကို မကြာခဏ လိုအပ်သည်။ ၎င်း၏လုပ်ဆောင်ပုံကို နားလည်ထားခြင်းက သင့်ကိုယ်ပိုင်ဒေတာအတွက် မော်ဒယ်များကို အကဲဖြတ်ပြီး လေ့ကျင့်ရာတွင် အထောက်အကူဖြစ်စေသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->