# ကုဒ်ကို မည်သို့ လုပ်ဆောင်မည်နည်း

ဤသင်ရိုးတွင် သင်လုပ်ဆောင်ကြည့်လိုမည့် လုပ်ဆောင်နိုင်သော ဥပမာများနှင့် လက်တွေ့ခန်းများစွာ ပါဝင်သည်။ ထိုသို့လုပ်ဆောင်ရန် ဤသင်ရိုး၏ တစ်စိတ်တစ်ပိုင်းအဖြစ် ပံ့ပိုးထားသော Jupyter Notebooks တွင် Python ကုဒ်ကို လုပ်ဆောင်နိုင်ရန် လိုအပ်သည်။ ကုဒ်ကို လုပ်ဆောင်ရန် နည်းလမ်းအချို့ရှိသည်-

## သင့်ကွန်ပျူတာတွင် စက်တွင်း၌ လုပ်ဆောင်ခြင်း

ကုဒ်ကို သင့်ကွန်ပျူတာတွင် စက်တွင်း၌ လုပ်ဆောင်ရန် Python ကို ထည့်သွင်းထားရန် လိုအပ်သည်။ အကြံပြုထားသော နည်းလမ်းတစ်ခုမှာ **[miniconda](https://conda.io/en/latest/miniconda.html)** ကို ထည့်သွင်းခြင်းဖြစ်သည်။ ၎င်းသည် အတော်လေးပေါ့ပါးပြီး အောက်ပါအရာကို ပံ့ပိုးပေးသည်- `conda` Python ပက်ကေ့ဂျ်များအတွက် ပက်ကေ့ဂျ်စီမံခန့်ခွဲမှုနှင့် မတူညီသော **virtual environment များ**.

miniconda ကို ထည့်သွင်းပြီးနောက် repository ကို clone လုပ်ကာ ဤသင်တန်းအတွက် အသုံးပြုမည့် virtual environment တစ်ခု ဖန်တီးပါ-

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

ဤသင်တန်းတွင် TensorFlow 2.21၊ NumPy 1.26၊ SciPy 1.13 နှင့် pandas 2.2.2 ကို အသုံးပြုသည်။ `environment.yml` ဖိုင်တွင် Python 3.12 ကို သတ်မှတ်ထားပြီး Binder environment တွင် 3.11 ကို အသုံးပြုသည်။ သင်ကိုယ်တိုင် environment တစ်ခု ဖန်တီးမည်ဆိုလျှင် သတ်မှတ်ထားသော ပက်ကေ့ဂျ်အားလုံးကို အတူတကွ ထည့်သွင်းနိုင်ရန် Python 3.11 သို့မဟုတ် 3.12 ကို အသုံးပြုပါ။

အချို့သင်ခန်းစာများကို TensorFlow သို့မဟုတ် PyTorch ၏ အခြားဗားရှင်းများအတွက် ရေးသားထားပြီး၊ အချို့တွင် README သို့မဟုတ် notebook ၌ ထိုအကြောင်း ဖော်ပြထားသည်။ အပိုပက်ကေ့ဂျ်များ မထည့်သွင်းမီ ထိုမှတ်ချက်များကို ဖတ်ပါ။ သင်ခန်းစာတစ်ခုအတွက် ဗားရှင်းကွဲပြားရန် လိုအပ်ပါက ပက်ကေ့ဂျ်များကို အဆင့်မြှင့်တင်မည့်အစား သီးခြား environment တစ်ခု ဖန်တီးပါ `ai4beg`.

> **Windows အသုံးပြုသူများအတွက် မှတ်ချက်**: ထည့်သွင်းနေစဉ် environment ဖန်တီးမှု မအောင်မြင်ပါက `gdk-pixbuf` ကို `UnicodeDecodeError` တွင် `gbk` codec ဟူသော အကြောင်းကြားချက် ပါလာပါက သင့် terminal တွင် Python ၏ UTF-8 mode ကို ဖွင့်ပြီး ထပ်မံကြိုးစားပါ။ သင်အသုံးပြုနေသော terminal အတွက် သင့်လျော်သည့် syntax ကို အသုံးပြုပါ-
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
> မအောင်မြင်သော ကြိုးစားမှုကြောင့် `ai4beg` environment ကျန်ခဲ့ပါက ထပ်မံမကြိုးစားမီ ၎င်းကို deactivate လုပ်ပြီး ဖယ်ရှားပါ။ `conda deactivate` environment တစ်ခု အသုံးပြုနေပါက အရင်ဆုံး
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Python Extension ဖြင့် Visual Studio Code ကို အသုံးပြုခြင်း

သင်ရိုးကို [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) နှင့် [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) အပြင် [Jupyter extension](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

တို့တွင် ဖွင့်ပါ။ Notebook တစ်ခုကို ဖွင့်ပြီး **Kernel ကို ရွေးချယ်ရန်** ၎င်း၏ ညာဘက်အပေါ်ထောင့်ရှိ ခလုတ်ကို နှိပ်ကာ
သင့် `ai4beg` environment ကို ရွေးပါ။ Kernel ဆိုသည်မှာ notebook ၏
cell များကို လုပ်ဆောင်ပေးသော Python process ဖြစ်သည်။ မှန်ကန်သည့် kernel ကို ရွေးချယ်ခြင်းဖြင့် သင်ထည့်သွင်းထားသော ပက်ကေ့ဂျ်များကို အသုံးပြုနိုင်မည်ဖြစ်သည်။
environment မပေါ်လာပါက [VS Code notebook လမ်းညွှန်](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) ကို ကြည့်ပါ။

> **မှတ်ချက်**: VS Code က repository ကို container ထဲတွင် ပြန်ဖွင့်ရန် အကြံပြုပါက စက်တွင်းရှိ Python installation ကို အသုံးပြုရန် ထိုအကြံပြုချက်ကို ငြင်းပယ်ပါ။ 

### Browser တွင် Jupyter ကို အသုံးပြုခြင်း

သင့်ကိုယ်ပိုင်ကွန်ပျူတာပေါ်ရှိ browser တွင် Jupyter Notebook သို့မဟုတ် JupyterLab ကိုလည်း အသုံးပြုနိုင်သည်။
နှစ်မျိုးလုံးတွင် notebook cell များကို တည်းဖြတ်ပြီး လုပ်ဆောင်နိုင်သည့် အပြန်အလှန်တုံ့ပြန်နိုင်သော ပတ်ဝန်းကျင်တစ်ခု ပါဝင်သည်။

Jupyter ကို စက်တွင်း၌ စတင်ရန် သင့် environment ကို အသက်သွင်းပြီး `conda activate ai4beg`၊ သင်တန်း၏ လမ်းညွှန်သို့ သွားကာ အောက်ပါအမိန့်ကို လုပ်ဆောင်ပါ-

```bash
jupyter notebook
```
သို့မဟုတ်
```bash
jupyter lab
```
ထို့နောက် မည်သည့် `.ipynb` ဖိုင်ကိုမဆို သွားရောက်ဖွင့်ပြီး စတင်လုပ်ဆောင်နိုင်သည်။

ဥပမာတစ်ခုကို စစ်ဆေးသည့်အခါ အသစ်စတင်ထားသော kernel တွင် cell များကို အပေါ်မှအောက်သို့ လုပ်ဆောင်ပါ။ ယခင်ရလဒ်များသည် လက်ရှိကုဒ် အလုပ်လုပ်ကြောင်း မပြသပါ။ မလုပ်ဆောင်မီ ကုဒ်ကို စစ်ဆေးပြီး ယုံကြည်စိတ်ချရမှုမရှိသော ရင်းမြစ်များမှ notebook သို့မဟုတ် ဒေါင်းလုဒ်လုပ်ထားသော model များကို မဖွင့်ပါနှင့်။

> **ပါဝင်ကူညီသူများအတွက်**: notebook များကို စမ်းသပ်ပြီး ရလဒ်များ မှတ်တမ်းတင်ရန် [notebook လုပ်ဆောင်မှုလမ်းညွှန်](../../etc/notebook-tests/README.md).

### Container တွင် လုပ်ဆောင်ခြင်း

Python ကို ထည့်သွင်းခြင်းအစား ကုဒ်ကို container တစ်ခုတွင် လုပ်ဆောင်နိုင်သည်။ ကျွန်ုပ်တို့၏ repository တွင် `.devcontainer` ဤ repo အတွက် container တည်ဆောက်ပုံကို ညွှန်ကြားသည့် အထူးဖိုင်တွဲတစ်ခု ပါဝင်သောကြောင့် VS Code က ကုဒ်ကို container ထဲတွင် ပြန်ဖွင့်ရန် ရွေးချယ်ခွင့်ပေးသည်။ ၎င်းအတွက် Docker ကို ထည့်သွင်းရန် လိုအပ်ပြီး ပိုမိုရှုပ်ထွေးနိုင်သောကြောင့် အတွေ့အကြုံပိုရှိသူများကိုသာ ဤနည်းလမ်းကို အကြံပြုပါသည်။

## Cloud တွင် လုပ်ဆောင်ခြင်း

Python ကို စက်တွင်း၌ မထည့်သွင်းလိုပါက၊ cloud ရင်းမြစ်အချို့ကို အသုံးပြုခွင့်ရှိလျှင် ကုဒ်ကို cloud တွင် လုပ်ဆောင်ခြင်းသည် ကောင်းမွန်သော အခြားရွေးချယ်စရာတစ်ခုဖြစ်သည်။ ထိုသို့လုပ်ဆောင်ရန် နည်းလမ်းများစွာရှိသည်-

* အသုံးပြုခြင်း **[GitHub Codespaces](https://github.com/features/codespaces)**, သည် GitHub ပေါ်တွင် သင့်အတွက် ဖန်တီးပေးထားသော virtual environment ဖြစ်ပြီး browser ရှိ VS Code interface မှတစ်ဆင့် အသုံးပြုနိုင်သည်။ Codespaces ကို အသုံးပြုခွင့်ရှိပါက repository ရှိ **Code** ခလုတ်ကို နှိပ်၍ codespace တစ်ခု စတင်လိုက်ရုံဖြင့် ချက်ချင်း စတင်လုပ်ဆောင်နိုင်သည်။
* အသုံးပြုခြင်း **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) သည် သင်ကဲ့သို့သောသူများ GitHub ပေါ်ရှိ ကုဒ်အချို့ကို စမ်းသပ်ကြည့်နိုင်ရန် cloud မှ အခမဲ့ကွန်ပျူတာရင်းမြစ်များ ပံ့ပိုးပေးသည်။ ပင်မစာမျက်နှာတွင် repository ကို Binder ဖြင့်ဖွင့်ရန် ခလုတ်တစ်ခုရှိသည်။ ၎င်းကိုနှိပ်လိုက်ပါက Binder ဝဘ်ဆိုက်သို့ လျင်မြန်စွာ ရောက်ရှိသွားမည်ဖြစ်ပြီး၊ ထိုနေရာတွင် အခြေခံ container တစ်ခုကို တည်ဆောက်ကာ သင့်အတွက် Jupyter ဝဘ်အင်တာဖေ့စ်ကို အလိုအလျောက် စတင်ပေးမည်ဖြစ်သည်။

> **မှတ်ချက်**: Binder သည် ဝဘ်ရင်းမြစ်အချို့ကို ဝင်ရောက်အသုံးပြုခွင့် ပိတ်ပင်ထားသောကြောင့် model သို့မဟုတ် dataset များကို ဒေါင်းလုဒ်လုပ်သည့် notebook များသည် ထိုနေရာတွင် အလုပ်မလုပ်နိုင်ပါ။ ကန့်သတ်ချက်များကို ကျော်လွှားရန် ကြိုးစားမည့်အစား ကိုက်ညီသော စက်တွင်း environment သို့မဟုတ် သင်အသုံးပြုခွင့်ရှိသည့် cloud ဝန်ဆောင်မှုကို အသုံးပြုပါ။ Binder တွင် ကွန်ပျူတာရင်းမြစ်လည်း အကန့်အသတ်ရှိသဖြင့် နောက်ပိုင်းသင်ခန်းစာများတွင် training လုပ်ဆောင်မှု နှေးကွေးနိုင်သည်။

## GPU ပါဝင်သော Cloud တွင် လုပ်ဆောင်ခြင်း

ဤသင်ရိုး၏ နောက်ပိုင်းသင်ခန်းစာအချို့တွင် GPU အထောက်အပံ့သည် များစွာအကျိုးရှိနိုင်သည်။ ဥပမာအားဖြင့် GPU မရှိပါက model training သည် အလွန်နှေးကွေးနိုင်သည်။ အထူးသဖြင့် cloud ကို အသုံးပြုခွင့်ရှိပါက လိုက်နာနိုင်သည့် ရွေးချယ်စရာအချို့ရှိသည်၊ ဥပမာ [ကျောင်းသားများအတွက် Azure](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)သို့မဟုတ် သင့်အဖွဲ့အစည်းမှတစ်ဆင့် အသုံးပြုခြင်း-

* ဖန်တီးပါ [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) ပြီးလျှင် Jupyter မှတစ်ဆင့် ချိတ်ဆက်ပါ။ ထို့နောက် repository ကို ထိုစက်ထဲသို့ တိုက်ရိုက် clone လုပ်ပြီး စတင်လေ့လာနိုင်သည်။ NC-series VM များတွင် GPU အထောက်အပံ့ ပါဝင်သည်။

> **မှတ်ချက်**: Azure for Students အပါအဝင် အချို့ subscription များတွင် GPU အထောက်အပံ့ကို မူလအတိုင်း မပေးထားပါ။ နည်းပညာအကူအညီ တောင်းခံမှုတစ်ခု တင်သွင်းပြီး GPU core များ ထပ်မံတောင်းဆိုရန် လိုအပ်နိုင်သည်။

* ဖန်တီးပါ [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) ထို့နောက် ထိုနေရာရှိ Notebook အင်္ဂါရပ်ကို အသုံးပြုပါ။ [ဤဗီဒီယို](https://azure-for-academics.github.io/quickstart/azureml-papers/) တွင် repository တစ်ခုကို Azure ML notebook ထဲသို့ clone လုပ်ပြီး စတင်အသုံးပြုပုံကို ပြသထားသည်။

အခမဲ့ GPU အထောက်အပံ့အချို့ ပါဝင်သော Google Colab ကိုလည်း အသုံးပြုနိုင်ပြီး Jupyter Notebook များကို ထိုနေရာသို့ တင်ကာ တစ်ခုချင်းစီ လုပ်ဆောင်နိုင်သည်။

**GPU ကို အသုံးပြုမည်ဆိုပါက ကြိုတင်သိထားရန်**

* GPU ရရှိနိုင်မှုသည် သင့် hardware၊ ဝန်ဆောင်မှု quota များနှင့် subscription အပေါ် မူတည်သည်။ ကုန်ကျစရိတ်ကို စစ်ဆေးပြီး အလုပ်ပြီးပါက cloud ကွန်ပျူတာရင်းမြစ်များကို ရပ်တန့်ပါ။
* TensorFlow 2.11 နှင့် နောက်ပိုင်းဗားရှင်းများသည် မူရင်း Windows တွင် CUDA GPU ကို အသုံးမပြုနိုင်ပါ။ WSL2 သို့မဟုတ် Linux ကို အသုံးပြုပါ၊ သို့မဟုတ် CPU ဖြင့် လုပ်ဆောင်ပါ။
* သင့် platform အတွက် [TensorFlow ထည့်သွင်းမှုလမ်းညွှန်](https://www.tensorflow.org/install/pip) သို့မဟုတ် [PyTorch ထည့်သွင်းမှုရွေးချယ်ကိရိယာ](https://pytorch.org/get-started/locally/) ကို လိုက်နာပါ။ CUDA ပက်ကေ့ဂျ်ဗားရှင်းများကို ရောနှောမသုံးပါနှင့်။

## ရွေးချယ်နိုင်သည်- language model အပိုဆောင်းများ

Jupyter လုပ်ဆောင်သည့်နေရာနှင့် language model လုပ်ဆောင်သည့်နေရာသည် သီးခြားရွေးချယ်မှုများဖြစ်သည်။ Azure အကောင့်၊ subscription သို့မဟုတ် model API key မရှိဘဲ သင့်ကွန်ပျူတာတွင် အဓိကသင်တန်းကို လိုက်လုပ်နိုင်သည်။ သင်ခန်းစာများနှင့်အတူ language model တစ်ခုကို စမ်းသုံးလိုပါက ရွေးချယ်နိုင်သော အပိုဆောင်းနှစ်မျိုး ရှိသည်- [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) သည် သင့်ကွန်ပျူတာပေါ်တွင် model တစ်ခုကို လုပ်ဆောင်ပေးပြီး [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) သည် သင့်ကိုယ်ပိုင် Azure subscription ရှိ model deployment တစ်ခုကို အသုံးပြုသည်။ ၎င်းအတွက် ကုန်ကျစရိတ် ရှိနိုင်သည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->