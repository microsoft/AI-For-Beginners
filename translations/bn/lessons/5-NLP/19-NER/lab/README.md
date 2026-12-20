# NER

ল্যাব অ্যাসাইনমেন্ট, [শুরুরদের জন্য AI পাঠ্যক্রম](https://github.com/microsoft/ai-for-beginners).

## কাজ

এই ল্যাবে, আপনাকে চিকিৎসাবিষয়ক পরিভাষার জন্য একটি নামযুক্ত সত্তা শনাক্তকরণ মডেল প্রশিক্ষণ দিতে হবে।

## ডেটাসেট

NER মডেল প্রশিক্ষণের জন্য, চিকিৎসাবিষয়ক সত্তাগুলো যথাযথভাবে লেবেল করা ডেটাসেট দরকার। [BC5CDR ডেটাসেট](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) ১৫০০টিরও বেশি গবেষণাপত্র থেকে লেবেলযুক্ত রোগ ও রাসায়নিক সত্তা রয়েছে এতে। তাদের ওয়েবসাইটে নিবন্ধন করার পর আপনি ডেটাসেটটি ডাউনলোড করতে পারেন।

BC5CDR ডেটাসেটটি দেখতে এমন:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

এই ডেটাসেটে, প্রথম দুটি লাইনে গবেষণাপত্রের শিরোনাম ও সারসংক্ষেপ রয়েছে, এরপর রয়েছে স্বতন্ত্র সত্তাগুলো এবং শিরোনাম+সারসংক্ষেপের অংশের মধ্যে তাদের শুরু ও শেষের অবস্থান। সত্তার ধরন ছাড়াও, কোনো চিকিৎসাবিষয়ক অন্টোলজির মধ্যে সেই সত্তার অন্টোলজি আইডি দেওয়া আছে।

এটিকে BIO এনকোডিংয়ে রূপান্তর করতে আপনাকে কিছু Python কোড লিখতে হবে।

## নেটওয়ার্ক

NER-এর প্রথম প্রচেষ্টা LSTM নেটওয়ার্ক ব্যবহার করে করা যেতে পারে, যেমন পাঠের সময় দেখা উদাহরণে। তবে, NLP কাজগুলিতে, [ট্রান্সফরমার স্থাপত্য](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))এবং বিশেষ করে [BERT ভাষা মডেলগুলো](https://en.wikipedia.org/wiki/BERT_(language_model)) অনেক ভালো ফল দেয়। আগে থেকে প্রশিক্ষিত BERT মডেল ভাষার সাধারণ কাঠামো বোঝে এবং তুলনামূলকভাবে ছোট ডেটাসেট ও কম গণনামূলক ব্যয় ব্যবহার করে নির্দিষ্ট কাজের জন্য ফাইন-টিউন করা যায়।

যেহেতু আমরা চিকিৎসাবিষয়ক ক্ষেত্রে NER প্রয়োগ করার পরিকল্পনা করছি, তাই চিকিৎসাবিষয়ক লেখার ওপর প্রশিক্ষিত BERT মডেল ব্যবহার করাই যুক্তিযুক্ত। Microsoft Research আগে থেকে প্রশিক্ষিত একটি মডেল প্রকাশ করেছে, যার নাম [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (যার আগের নাম ছিল *PubMedBERT*; দেখুন [প্রকাশনাটি](https://arxiv.org/abs/2007.15779))। এটি শুরু থেকে প্রশিক্ষিত হয়েছিল [PubMed](https://pubmed.ncbi.nlm.nih.gov/) রিপোজিটরির সারসংক্ষেপের ওপর।

ট্রান্সফরমার মডেল প্রশিক্ষণের *প্রচলিত* মান হলো [Hugging Face Transformers](https://huggingface.co/) লাইব্রেরি। এতে BiomedBERT-সহ কমিউনিটির রক্ষণাবেক্ষণ করা আগে থেকে প্রশিক্ষিত মডেলের একটি রিপোজিটরিও রয়েছে। এই মডেলটি লোড করে ব্যবহার করতে আমাদের মাত্র কয়েক লাইন কোড দরকার:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

এতে আমরা পাই `model` টোকেন শ্রেণিবিন্যাসের কাজের জন্য তৈরি `classes` সংখ্যক শ্রেণি, পাশাপাশি `tokenizer` এমন একটি অবজেক্ট, যা ইনপুট টেক্সটকে টোকেনে ভাগ করতে পারে। BiomedBERT-এর টোকেনাইজেশন বিবেচনায় রেখে আপনাকে ডেটাসেটটিকে BIO ফরম্যাটে রূপান্তর করতে হবে। অনুপ্রেরণা হিসেবে আপনি ব্যবহার করতে পারেন [Python কোডের এই অংশটি](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) ।

## মূল কথা

এই কাজটি সেই বাস্তব কাজের খুব কাছাকাছি, যা প্রাকৃতিক ভাষার বিপুল পরিমাণ লেখা থেকে আরও অন্তর্দৃষ্টি পেতে চাইলে আপনাকে করতে হতে পারে। আমাদের ক্ষেত্রে, প্রশিক্ষিত মডেলটি প্রয়োগ করতে পারি [কোভিড-সম্পর্কিত গবেষণাপত্রের ডেটাসেটে](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) এবং দেখতে পারি, কী কী অন্তর্দৃষ্টি পাওয়া যায়। [এই ব্লগ পোস্টটি](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) এবং [এই গবেষণাপত্রটি](https://www.mdpi.com/2504-2289/6/1/4) NER ব্যবহার করে গবেষণাপত্রের এই কর্পাসে কী ধরনের গবেষণা করা যেতে পারে, তা বর্ণনা করে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->