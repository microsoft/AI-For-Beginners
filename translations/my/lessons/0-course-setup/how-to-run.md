# ကုဒ်ကို မည်သို့ လုပ်ဆောင်ရမည်

ဤသင်ရိုးတွင် လုပ်ဆောင်နိုင်သော နမူနာများနှင့် လက်တွေ့လေ့ကျင့်ခန်းများစွာ ပါဝင်ပြီး၊ ၎င်းတို့ကို သင် လုပ်ဆောင်ကြည့်လိုပေမည်။ ထိုသို့လုပ်ရန် ဤသင်ရိုး၏ အစိတ်အပိုင်းတစ်ခုအဖြစ် ပေးထားသော Jupyter Notebooks တွင် Python ကုဒ်ကို လုပ်ဆောင်နိုင်ရန် လိုအပ်သည်။ ကုဒ်ကို လုပ်ဆောင်ရန် ရွေးချယ်စရာ အများအပြားရှိသည်။

## သင့်ကွန်ပျူတာတွင် တိုက်ရိုက်လုပ်ဆောင်ခြင်း

သင့်ကွန်ပျူတာတွင် ကုဒ်ကို တိုက်ရိုက်လုပ်ဆောင်ရန် Python ကို ထည့်သွင်းထားရန် လိုအပ်သည်။ အကြံပြုလိုသည့်နည်းတစ်ခုမှာ **[miniconda](https://conda.io/en/latest/miniconda.html)** ကို ထည့်သွင်းခြင်းဖြစ်သည်။ ၎င်းသည် ပေါ့ပါးသော ထည့်သွင်းမှုတစ်ခုဖြစ်ပြီး၊ `conda` မတူညီသော Python **virtual environment များအတွက် ပက်ကေ့ဂျ်မန်နေဂျာ**.

miniconda ကို ထည့်သွင်းပြီးနောက်၊ repository ကို clone လုပ်ပြီး ဤသင်တန်းအတွက် အသုံးပြုမည့် virtual environment တစ်ခုကို ဖန်တီးပါ။

```bash
git clone http://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

> **Windows အတွက် မှတ်ချက်**: ထည့်သွင်းနေစဉ် environment ဖန်တီးမှု မအောင်မြင်ပါက `gdk-pixbuf` ကို `UnicodeDecodeError` တွင် ဖော်ပြထားသော `gbk` codec ပါဝင်ပါက၊ terminal တွင် Python ၏ UTF-8 mode ကို ဖွင့်ပြီး ထပ်မံကြိုးစားပါ။ သင်အသုံးပြုနေသော terminal အတွက် သင့်လျော်သည့် syntax ကို အသုံးပြုပါ။
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Command Prompt (`cmd.exe`) သို့မဟုတ် Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Git Bash အပါအဝင် Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> မအောင်မြင်သော ကြိုးစားမှုကြောင့် `ai4beg` environment ကျန်ခဲ့ပါက၊ ထို environment ကို ပိတ်ပြီး ဖျက်ပစ်ကာမှ ထပ်မံကြိုးစားပါ။ `conda deactivate` environment တစ်ခု အသက်ဝင်နေပါက ဦးစွာ အသုံးပြုပါ။
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Python Extension ဖြင့် Visual Studio Code ကို အသုံးပြုခြင်း

ဤသင်ရိုးကို [Visual Studio Code](http://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) တွင် ဖွင့်သုံးခြင်းဖြင့် အကောင်းဆုံး အသုံးချနိုင်သည်။ [Python Extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste).

> **မှတ်ချက်**: repository ကို clone လုပ်ပြီး VS Code တွင် လမ်းညွှန်ကို ဖွင့်လိုက်သည်နှင့် Python extensions များကို ထည့်သွင်းရန် အလိုအလျောက် အကြံပြုလိမ့်မည်။ အထက်တွင် ဖော်ပြထားသည့်အတိုင်း miniconda ကိုလည်း ထည့်သွင်းရန် လိုအပ်သည်။

> **မှတ်ချက်**: repository ကို container ထဲတွင် ပြန်ဖွင့်ရန် VS Code က အကြံပြုပါက၊ ဒေသတွင်း Python installation ကို အသုံးပြုရန် ထိုအကြံပြုချက်ကို ငြင်းပယ်ပါ။ 

### Browser တွင် Jupyter ကို အသုံးပြုခြင်း

သင့်ကွန်ပျူတာပေါ်ရှိ browser မှတစ်ဆင့် Jupyter environment ကိုလည်း အသုံးပြုနိုင်သည်။ ရိုးရိုး Jupyter နှင့် JupyterHub နှစ်မျိုးစလုံးတွင် အလိုအလျောက်ဖြည့်စွက်ခြင်း၊ ကုဒ်အရောင်ခွဲပြခြင်း စသည်တို့ပါဝင်သည့် အဆင်ပြေသော ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်ကို ပေးထားသည်။

Jupyter ကို စက်တွင်းတွင် စတင်ရန် သင်တန်း၏ လမ်းညွှန်သို့ သွားပြီး အောက်ပါအတိုင်း လုပ်ဆောင်ပါ။

```bash
jupyter notebook
```
သို့မဟုတ်
```bash
jupyterhub
```
ထို့နောက် မည်သည့် `.ipynb` ဖိုင်ကိုမဆို သွားရောက်ရွေးချယ်ဖွင့်ကာ စတင်လုပ်ဆောင်နိုင်သည်။

### container တွင် လုပ်ဆောင်ခြင်း

Python ကို ထည့်သွင်းခြင်းအစား ကုဒ်ကို container တစ်ခုတွင် လုပ်ဆောင်နိုင်သည်။ ကျွန်ုပ်တို့၏ repository တွင် ဤ repo အတွက် container တည်ဆောက်ပုံကို ညွှန်ကြားပေးသည့် သီးသန့် `.devcontainer` ဖိုင်တွဲတစ်ခု ပါဝင်သောကြောင့် VS Code တွင် ကုဒ်ကို container ထဲတွင် ပြန်ဖွင့်နိုင်သည်။ ဤနည်းလမ်းအတွက် Docker ကို ထည့်သွင်းရန် လိုအပ်ပြီး ပိုမိုရှုပ်ထွေးနိုင်သဖြင့် အတွေ့အကြုံပိုရှိသော အသုံးပြုသူများကိုသာ အကြံပြုသည်။

## Cloud တွင် လုပ်ဆောင်ခြင်း

Python ကို စက်တွင်းတွင် မထည့်သွင်းလိုဘဲ cloud ရင်းမြစ်များကို အသုံးပြုခွင့်ရှိပါက ကုဒ်ကို cloud တွင် လုပ်ဆောင်ခြင်းသည် ကောင်းမွန်သော အခြားရွေးချယ်စရာဖြစ်သည်။ ထိုသို့လုပ်ဆောင်နိုင်သည့် နည်းလမ်းအချို့မှာ—

* အသုံးပြုခြင်း **[GitHub Codespaces](https://github.com/features/codespaces)**, သည် GitHub တွင် သင့်အတွက် ဖန်တီးပေးထားသော virtual environment ဖြစ်ပြီး၊ VS Code ၏ browser interface မှတစ်ဆင့် ဝင်ရောက်အသုံးပြုနိုင်သည်။ Codespaces ကို အသုံးပြုခွင့်ရှိပါက **Code** ခလုတ်ကို repo တွင် နှိပ်ပြီး codespace တစ်ခု စတင်လိုက်ရုံဖြင့် အချိန်တိုအတွင်း စတင်လုပ်ဆောင်နိုင်သည်။
* အသုံးပြုခြင်း **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) သည် သင်ကဲ့သို့သူများ GitHub ပေါ်ရှိ ကုဒ်အချို့ကို စမ်းသပ်ကြည့်နိုင်ရန် cloud မှတစ်ဆင့် အခမဲ့ ကွန်ပျူတာရင်းမြစ်များ ပေးထားသည်။ ပင်မစာမျက်နှာတွင် repository ကို Binder တွင် ဖွင့်ရန် ခလုတ်တစ်ခုရှိသည်။ ၎င်းက သင့်အား Binder ဆိုက်သို့ အလျင်အမြန် ခေါ်ဆောင်သွားမည်ဖြစ်ပြီး၊ ထိုနေရာတွင် နောက်ခံ container တစ်ခုကို တည်ဆောက်ကာ Jupyter web interface ကို အဆင်ပြေစွာ စတင်ပေးမည်ဖြစ်သည်။

> **မှတ်ချက်**: အလွဲသုံးစားမှုကို ကာကွယ်ရန် Binder တွင် အချို့သော web ရင်းမြစ်များသို့ ဝင်ရောက်ခွင့်ကို ပိတ်ထားသည်။ ထို့ကြောင့် အများသုံး Internet မှ model များနှင့်/သို့မဟုတ် dataset များကို ရယူသည့် ကုဒ်အချို့ အလုပ်မလုပ်နိုင်ပါ။ အခြားနည်းလမ်းများကို ရှာဖွေရန် လိုအပ်နိုင်သည်။ ထို့အပြင် Binder မှ ပေးသော ကွန်ပျူတာရင်းမြစ်များမှာ အခြေခံအဆင့်သာရှိသဖြင့်၊ အထူးသဖြင့် နောက်ပိုင်းရှိ ပိုမိုရှုပ်ထွေးသော သင်ခန်းစာများတွင် လေ့ကျင့်မှုသည် နှေးကွေးမည်ဖြစ်သည်။

## GPU ပါဝင်သော Cloud တွင် လုပ်ဆောင်ခြင်း

ဤသင်ရိုး၏ နောက်ပိုင်းသင်ခန်းစာအချို့သည် GPU ပံ့ပိုးမှုရှိပါက များစွာအကျိုးရှိမည်ဖြစ်သည်။ ဥပမာအားဖြင့် model လေ့ကျင့်မှုသည် GPU မရှိလျှင် အလွန်နှေးကွေးနိုင်သည်။ လိုက်နာနိုင်သည့် နည်းလမ်းအချို့ရှိပြီး၊ အထူးသဖြင့် cloud ကို [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)မှတစ်ဆင့်ဖြစ်စေ၊ သင့်အဖွဲ့အစည်းမှတစ်ဆင့်ဖြစ်စေ အသုံးပြုခွင့်ရှိပါက—

* ဖန်တီးပါ [Data Science Virtual Machine](https://docs.microsoft.com/learn/modules/intro-to-azure-data-science-virtual-machine/?WT.mc_id=academic-77998-cacaste) ပြီး Jupyter မှတစ်ဆင့် ချိတ်ဆက်ပါ။ ထို့နောက် repo ကို စက်ထဲသို့ clone လုပ်ပြီး သင်ယူမှုကို စတင်နိုင်သည်။ NC-series VM များတွင် GPU ပံ့ပိုးမှု ပါဝင်သည်။

> **မှတ်ချက်**: Azure for Students အပါအဝင် အချို့သော subscription များတွင် GPU ပံ့ပိုးမှုကို မူလအတိုင်း မပေးထားပါ။ နည်းပညာဆိုင်ရာ အကူအညီတောင်းခံမှုမှတစ်ဆင့် GPU core များ ထပ်မံတောင်းဆိုရန် လိုအပ်နိုင်သည်။

* ဖန်တီးပါ [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) ပြီး ထိုနေရာရှိ Notebook အင်္ဂါရပ်ကို အသုံးပြုပါ။ [ဤဗီဒီယို](https://azure-for-academics.github.io/quickstart/azureml-papers/) တွင် repository တစ်ခုကို Azure ML notebook ထဲသို့ clone လုပ်ပြီး စတင်အသုံးပြုပုံကို ပြထားသည်။

အခမဲ့ GPU ပံ့ပိုးမှုအချို့ ပါဝင်သည့် Google Colab ကိုလည်း အသုံးပြုနိုင်ပြီး၊ Jupyter Notebooks များကို ထိုနေရာသို့ တင်ကာ တစ်ခုချင်းစီ လုပ်ဆောင်နိုင်သည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->