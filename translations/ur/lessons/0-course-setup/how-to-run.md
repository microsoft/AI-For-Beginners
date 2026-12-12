# کوڈ کیسے چلائیں

اس نصاب میں چلانے کے قابل بہت سی مثالیں اور مشقیں شامل ہیں، جنہیں آپ چلانا چاہیں گے۔ ایسا کرنے کے لیے آپ کو اس نصاب کے حصے کے طور پر فراہم کردہ Jupyter Notebooks میں Python کوڈ چلانے کی صلاحیت درکار ہوگی۔ کوڈ چلانے کے لیے آپ کے پاس کئی اختیارات ہیں:

## اپنے کمپیوٹر پر مقامی طور پر چلائیں

اپنے کمپیوٹر پر مقامی طور پر کوڈ چلانے کے لیے Python انسٹال ہونا ضروری ہے۔ ایک تجویز یہ ہے کہ **[miniconda](https://conda.io/en/latest/miniconda.html)** انسٹال کریں—یہ نسبتاً ہلکی پھلکی انسٹالیشن ہے جو `conda` مختلف Python کے لیے پیکیج مینیجر کی معاونت کرتی ہے **ورچوئل ماحول**.

miniconda انسٹال کرنے کے بعد، اس ذخیرے کو کلون کریں اور اس کورس کے لیے استعمال ہونے والا ورچوئل ماحول بنائیں:

```bash
git clone http://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

> **Windows کے لیے نوٹ**: اگر انسٹال کرتے وقت ماحول بنانے کا عمل ناکام ہو جائے `gdk-pixbuf` کے ساتھ ایک `UnicodeDecodeError` جس میں `gbk` کوڈیک کا ذکر ہو، تو اپنے ٹرمینل میں Python کا UTF-8 موڈ فعال کریں اور دوبارہ کوشش کریں۔ آپ جو ٹرمینل استعمال کر رہے ہیں، اس کے لیے درست نحو استعمال کریں:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Command Prompt (`cmd.exe`) یا Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash، بشمول Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> اگر ناکام کوشش کے بعد `ai4beg` ماحول باقی رہ گیا ہو، تو دوبارہ کوشش کرنے سے پہلے اسے غیر فعال کرکے ہٹا دیں۔ جب ماحول فعال ہو تو پہلے `conda deactivate` استعمال کریں:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Python Extension کے ساتھ Visual Studio Code استعمال کرنا

اس نصاب کو کھول کر استعمال کرنا زیادہ بہتر ہے [Visual Studio Code](http://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) کے ساتھ [Python Extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste).

> **نوٹ**: ذخیرے کو کلون کرکے ڈائریکٹری VS Code میں کھولنے کے بعد، یہ خودکار طور پر آپ کو Python ایکسٹینشنز انسٹال کرنے کی تجویز دے گا۔ آپ کو اوپر بیان کردہ طریقے کے مطابق miniconda بھی انسٹال کرنا ہوگا۔

> **نوٹ**: اگر VS Code آپ کو ذخیرے کو کنٹینر میں دوبارہ کھولنے کی تجویز دے، تو مقامی Python انسٹالیشن استعمال کرنے کے لیے اسے مسترد کریں۔ 

### براؤزر میں Jupyter استعمال کرنا

آپ اپنے کمپیوٹر پر براؤزر کے ذریعے بھی Jupyter ماحول استعمال کر سکتے ہیں۔ روایتی Jupyter اور JupyterHub دونوں ایک سہل ترقیاتی ماحول فراہم کرتے ہیں، جس میں خودکار تکمیل، کوڈ کی نمایاں کاری وغیرہ شامل ہیں۔

Jupyter کو مقامی طور پر شروع کرنے کے لیے، کورس کی ڈائریکٹری میں جائیں اور یہ چلائیں:

```bash
jupyter notebook
```
یا
```bash
jupyterhub
```
اس کے بعد آپ کسی بھی `.ipynb` فائل پر جا سکتے ہیں، اسے کھول سکتے ہیں اور کام شروع کر سکتے ہیں۔

### کنٹینر میں چلانا

Python انسٹال کرنے کا ایک متبادل یہ ہے کہ کوڈ کو کنٹینر میں چلایا جائے۔ چونکہ ہمارے ذخیرے میں ایک خاص `.devcontainer` فولڈر موجود ہے جو اس ذخیرے کے لیے کنٹینر بنانے کی ہدایات دیتا ہے، اس لیے VS Code کوڈ کو کنٹینر میں دوبارہ کھولنے کا اختیار فراہم کرتا ہے۔ اس کے لیے Docker انسٹال کرنا ہوگا، اور یہ طریقہ قدرے پیچیدہ بھی ہے؛ اس لیے ہم اسے زیادہ تجربہ کار صارفین کے لیے تجویز کرتے ہیں۔

## کلاؤڈ میں چلانا

اگر آپ مقامی طور پر Python انسٹال نہیں کرنا چاہتے اور آپ کو کلاؤڈ کے کچھ وسائل تک رسائی حاصل ہے، تو کوڈ کو کلاؤڈ میں چلانا ایک اچھا متبادل ہوگا۔ ایسا کرنے کے کئی طریقے ہیں:

* استعمال کریں **[GitHub Codespaces](https://github.com/features/codespaces)**, جو GitHub پر آپ کے لیے بنایا گیا ورچوئل ماحول ہے اور VS Code کے براؤزر انٹرفیس کے ذریعے قابلِ رسائی ہے۔ اگر آپ کو Codespaces تک رسائی حاصل ہے، تو آپ صرف ذخیرے میں **Code** بٹن پر کلک کرکے codespace شروع کر سکتے ہیں اور فوراً کام شروع کر سکتے ہیں۔
* استعمال کریں **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) آپ جیسے لوگوں کو GitHub پر کچھ کوڈ آزمانے کے لیے کلاؤڈ میں مفت کمپیوٹنگ وسائل فراہم کرتا ہے۔ صفحۂ اول پر ذخیرے کو Binder میں کھولنے کا ایک بٹن موجود ہے—اس سے آپ تیزی سے Binder کی سائٹ پر پہنچ جائیں گے، جہاں بنیادی کنٹینر بنایا جائے گا اور آپ کے لیے Jupyter کا ویب انٹرفیس شروع ہو جائے گا۔

> **نوٹ**: غلط استعمال روکنے کے لیے، Binder نے کچھ ویب وسائل تک رسائی مسدود کر رکھی ہے۔ اس کے باعث کچھ کوڈ کام نہیں کرے گا، کیونکہ وہ ماڈلز اور/یا عوامی انٹرنیٹ سے ڈیٹاسیٹس حاصل کرتا ہے۔ آپ کو کچھ متبادل طریقے تلاش کرنے پڑ سکتے ہیں۔ اس کے علاوہ، Binder کے فراہم کردہ کمپیوٹنگ وسائل کافی محدود ہیں، اس لیے تربیت کا عمل سست ہوگا، خصوصاً بعد کے زیادہ پیچیدہ اسباق میں۔

## GPU کے ساتھ کلاؤڈ میں چلانا

اس نصاب کے بعد کے کچھ اسباق GPU کی معاونت سے بہت فائدہ اٹھائیں گے۔ مثال کے طور پر، اس کے بغیر ماڈل کی تربیت انتہائی سست ہو سکتی ہے۔ آپ کے لیے چند اختیارات ہیں، خصوصاً اگر آپ کو کلاؤڈ تک رسائی حاصل ہو، چاہے وہ [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)کے ذریعے ہو یا آپ کے ادارے کے ذریعے:

* بنائیں [Data Science Virtual Machine](https://docs.microsoft.com/learn/modules/intro-to-azure-data-science-virtual-machine/?WT.mc_id=academic-77998-cacaste) اور Jupyter کے ذریعے اس سے جڑیں۔ پھر آپ ذخیرے کو براہِ راست مشین پر کلون کرکے سیکھنا شروع کر سکتے ہیں۔ NC-series VMs میں GPU کی معاونت موجود ہے۔

> **نوٹ**: کچھ سبسکرپشنز، بشمول Azure for Students، میں پہلے سے GPU کی معاونت موجود نہیں ہوتی۔ آپ کو تکنیکی معاونت کی درخواست کے ذریعے اضافی GPU cores کی درخواست دینی پڑ سکتی ہے۔

* بنائیں [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) اور پھر وہاں Notebook فیچر استعمال کریں۔ [یہ ویڈیو](https://azure-for-academics.github.io/quickstart/azureml-papers/) دکھاتی ہے کہ Azure ML notebook میں ذخیرے کو کیسے کلون کیا جائے اور اسے استعمال کرنا کیسے شروع کیا جائے۔

آپ Google Colab بھی استعمال کر سکتے ہیں، جس میں کچھ مفت GPU معاونت شامل ہے، اور وہاں Jupyter Notebooks اپ لوڈ کرکے انہیں ایک ایک کرکے چلا سکتے ہیں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->