# قابلِ تکرار نوٹ بُک اجرا

یہ رنر معاونین کو یہ دکھانے میں مدد دیتا ہے کہ نوٹ بُک کے کون سے سیلز حقیقتاً چلے، اور
کس سورس ریویژن اور Python ماحول میں۔ یہ چلائی گئی نوٹ بُکس کی نقول
اور JSON رپورٹ محفوظ کرتا ہے، بغیر سورس نوٹ بُکس کی جگہ لیے۔

کامیاب اجرا ماڈل کے معیار کا ثبوت نہیں ہے۔ سیکھنے کے
مقاصد، جانچ کے طریقے اور ناپے گئے نتائج کا بھی جائزہ لیں، ساتھ ہی اجرا
کی رپورٹ بھی۔ ترجمے کے فولڈرز کو ہمیشہ خارج رکھا جاتا ہے۔

## الگ تھلگ ماحول تیار کریں

جس سبق کا آپ جائزہ لے رہے ہیں، اس کے لیے معاون Python ورژن استعمال کریں۔ ایک ورچوئل
ماحول اس کے پیکیجز کو دوسرے اسباق اور آپ کے سسٹم کے
Python سے الگ رکھتا ہے۔ پہلے سبق کے موافق dependencies انسٹال کریں، پھر اس فولڈر سے
harness کے ٹولز انسٹال کریں۔

مثال کے طور پر، PowerShell میں repository کے root سے:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

انسٹالیشن کے لیے اپنی تنظیم کا منظور شدہ package source یا routing wrapper استعمال کریں۔
requirements فائلوں میں اندرونی package-feed URLs یا اسناد شامل نہ کریں۔
رنر آپ کے لیے پیکیجز انسٹال یا PR کوڈ ڈاؤن لوڈ نہیں کرتا۔

harness کے ٹولز میں PyTorch، TensorFlow، datasets یا model weights شامل نہیں ہیں۔
ہر غیر موافق dependency stack کے لیے الگ ماحول استعمال کریں۔
تمام suites ایک ہی
کمانڈ سے چلانے کے لیے TensorFlow اور PyTorch کے اسباق کے ماحول آپس میں نہ ملائیں۔

## مکمل نوٹ بُک چلائیں

پہلے نوٹ بُک کے کوڈ کا جائزہ لیں: اسے چلانے سے ڈیٹا ڈاؤن لوڈ ہو سکتا ہے، سبق کی
ڈائریکٹری میں فائلیں بن سکتی ہیں اور آپ کے ماحول تک رسائی ہو سکتی ہے۔ رنر sandbox نہیں ہے۔
ہر نوٹ بُک کو ایک نیا kernel ملتا ہے، جو اسی Python executable کو استعمال کرتا ہے جس سے
رنر شروع کیا گیا ہو، چاہے نوٹ بُک میں محفوظ kernel کا نام کچھ بھی ہو۔

سورس root یہ checkout یا عین PR
ریویژن کا کوئی دوسرا checkout ہو سکتا ہے۔ ایک نئی شواہد ڈائریکٹری منتخب کریں، **جو** اس checkout سے باہر ہو:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

استعمال کریں `--notebook` کئی نوٹ بُکس چلانے کے لیے ایک سے زیادہ بار۔ متبادل طور پر، منتخب کریں
ایک پہلے سے متعین suite:

| Suite | سورس کوریج | متعلقہ PR |
|---|---|---|
| `nlp` | NLP کی سات PyTorch نوٹ بُکس، بشمول GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightning کا تعارف | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim embeddings | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

یہ suites راستوں کی نشاندہی کرتے ہیں، منظور شدہ یا merge شدہ implementations کی نہیں۔ کوئی نوٹ بُک
اگر منتخب checkout میں موجود نہ ہو تو اسے چھوڑنے کے بجائے واضح طور پر ناکام قرار دیا جاتا ہے۔
نشاندہی کریں `--root` اضافہ آزماتے وقت جائزہ شدہ مناسب PR checkout کی طرف۔
harness اسکرپٹ کو اسی branch پر رکھیں اور اسے اس الگ سورس کے خلاف چلائیں:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` سیکنڈ میں ایک حد ہے **فی cell**, بشمول training/ڈاؤن لوڈ
cells۔ کوئی خرابی یا timeout کمانڈ کو nonzero exit status کے ساتھ ختم کرتا ہے اور
جزوی طور پر چلائی گئی نوٹ بُک محفوظ رکھتا ہے۔ موجودہ شواہد ڈائریکٹریز کبھی overwrite نہیں کی جاتیں۔
نوٹ بُک کے tags، مثلاً `skip-execution` یا `raises-exception` ناکامیوں کو نہیں چھپاتے۔

## smoke test کے نتائج دیانت داری سے استعمال کریں

smoke run صرف ابتدائی چند غیر خالی code cells چلاتا ہے۔ یہ کسی
import یا setup کی خرابی جلد سامنے لا سکتا ہے، لیکن اس سے یہ ثابت نہیں ہوتا کہ training،
evaluation یا بعد کی مشقیں درست کام کرتی ہیں۔

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

رپورٹ بتاتی ہے `smoke_passed`، کبھی نہیں `passed`، چاہے نوٹ بُک smoke limit سے چھوٹی ہو
۔ مکمل run کبھی قبول نہیں کرتا `--max-cells`۔ دونوں میں سے کوئی بھی طریقہ
خاموشی سے ماڈلز کو دوبارہ نہیں لکھتا، epochs کم نہیں کرتا یا غیر دستیاب assets کی جگہ کچھ اور نہیں رکھتا۔

## شواہد کی تشریح کریں

پڑھیں `report.json` کے ساتھ، ان کے تحت موجود چلائی گئی نوٹ بُکس سمیت `notebooks/`.
رپورٹس میں Git revision اور dirty flag، سورس کے SHA-256 hashes، Python
executable/کا ورژن، نصب شدہ پیکیجز کے ورژن، مطلوبہ seed/اور device، نیز cells کی
تعداد، گزرا ہوا وقت، dependencies کی مطابقت اور اجرا کی خرابیاں شامل ہیں۔

رنر اجرا سے پہلے محفوظ شدہ outputs صاف کرتا ہے، تقاضا کرتا ہے کہ `pip check` کامیاب ہو،
بطورِ طے شدہ CPU کو نظر آنے والی CUDA ترتیبات استعمال کرتا ہے، اور ہر نوٹ بُک سے پہلے Python اور نصب شدہ
NumPy/اور PyTorch پیکیجز میں seed مقرر کرتا ہے۔ استعمال کریں `--device auto` اپنے ماحول کی
GPU visibility برقرار رکھنے کے لیے، اور `--seed` ابتدائی seed بدلنے کے لیے۔ نوٹ بُک کا
کوڈ ان ترتیبات کو بدل سکتا ہے؛ اس کے رویے کو دستاویزی شکل دیں۔ صرف random seeds سے
مختلف hardware، package versions یا datasets پر یکساں نتائج کی ضمانت نہیں ملتی۔

قابلِ تکرار نتائج کے لیے صاف checkout استعمال کریں اور موافق ماحول کی
تفصیلات کے ساتھ ورژن کی فہرست بھی محفوظ رکھیں۔ dirty flag اس بات کی تنبیہ ہے کہ
صرف commit سے سورس دوبارہ تیار نہیں کیا جا سکتا: جائزہ شدہ patch بھی محفوظ رکھیں۔
پیکیج کی فہرستوں میں نام اور/ورژن ہوتے ہیں، نجی registry URLs نہیں۔
چلائے گئے outputs اور خرابی کے پیغامات میں اب بھی حساس معلومات ہو سکتی ہیں؛
انہیں شیئر کرنے سے پہلے artifacts کا جائزہ لیں۔

جائزہ شدہ contributions کے لیے یہ اضافی جانچیں بھی کریں:

| شعبہ | کامیاب اجرا کے علاوہ جن شواہد کا معائنہ کرنا ہے |
|---|---|
| NLP dependencies | معاون Python ورژن، صاف dependency resolution، حقیقتاً استعمال کیے گئے ماڈلز، اور pretrained vectors کے کوئی چھوڑے گئے downloads۔ تبدیل شدہ یا جزوی run، بغیر تبدیلی کے مکمل run نہیں ہوتا۔ |
| DQN | training/اور evaluation کے rewards، episodes کی تعداد، seed اور ناپا گیا CPU runtime۔ exceptions نہ آنے کو convergence کا ثبوت نہ سمجھیں۔ |
| NER | غلط/یا یتیم BIO tags کو entity decoder اور evaluation میں یکساں طور پر سنبھالنا؛ نیز ایک چھوٹی واضح مثال اور held-out entity-level scores۔ |
| Lightning | حقیقی training، validation اور test-loop calls؛ logger/اور plotting کا output۔ `trainer.fit(...)` test loop نہیں چلاتا۔ |
| Gensim | صرف نامعلوم الفاظ والے مضامین، خالی batching، اور ہر موازنے کے لیے الگ ابتدائی embeddings۔ |

رنر درج کرتا ہے کہ کیا ہوا؛ یہ خودکار طور پر ان
سائنسی جانچوں کی توثیق نہیں کرتا اور نہ ہی غیر معاون package combinations کو محفوظ قرار دیتا ہے۔

## harness کی جانچ کریں

رنر کے tests عارضی Git repositories میں خودکار طور پر بنائی گئی چھوٹی نوٹ بُکس چلاتے ہیں۔
اضافی lesson-logic tests، PyTorch
کے تعارفی اور genetic-algorithms نوٹ بُکس سے اصل definitions لوڈ کرتے ہیں، اور جہاں ضروری ہو
وہاں ہلکے tensor doubles استعمال کرتے ہیں۔ انہیں harness dependencies درکار ہیں، لیکن ML packages،
datasets یا model downloads کی ضرورت نہیں۔

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

یہ tests سورس کے تحفظ، interpreter/اور working-directory کے انتخاب،
نئے kernels، نمایاں cell failures اور timeouts، غائب نوٹ بُکس، واضح
smoke رپورٹنگ، dependency conflicts اور خارج کیے گئے راستوں کی جانچ کرتے ہیں۔
سبق کی جانچوں میں parameters کے/gradient updates، N-queens backtracking، اور
PyTorch segmentation models کے output کی جانچ شامل ہے۔ آخری جانچ کے لیے وہ
نوٹ بُک کا سورس پڑھتے ہیں اور دیکھتے ہیں کہ ماڈلز خام scores واپس کرتے ہیں، جیسا کہ loss اور
mask threshold توقع کرتے ہیں۔ ان سے حقیقی PyTorch اجرا یا
training convergence ثابت نہیں ہوتی۔

NLP helper اور NER regressions کے لیے اضافی طور پر سبق کی dependencies میں موجود NumPy درکار ہے،
لیکن PyTorch، TensorFlow، datasets یا model downloads نہیں:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

یہ اصل helper functions اور نوٹ بُک کے preparation/اور evaluation
cells لوڈ کرتے ہیں۔ ہلکے framework doubles، sample-weighted losses، نامعلوم
tokens، held-out sentence splits اور padding masks کی جانچ کرتے ہیں؛ مکمل framework execution
ایک الگ validation مرحلہ رہتا ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->