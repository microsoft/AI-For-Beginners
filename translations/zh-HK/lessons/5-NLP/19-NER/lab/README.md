# NER

實驗作業，取自 [AI 初學者課程](https://github.com/microsoft/ai-for-beginners).

## 任務

在這個實驗中，你需要訓練一個用於醫學術語的命名實體識別模型。

## 資料集

要訓練 NER 模型，我們需要妥善標註了醫學實體的資料集。 [BC5CDR 資料集](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) 包含從超過 1,500 篇論文中標註的疾病和化學物質實體。你可以在其網站註冊後下載資料集。

BC5CDR 資料集如下所示：

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

這個資料集的首兩行是論文標題和摘要，接着是個別實體，以及它們在標題和摘要文字區塊中的起始和結束位置。除了實體類型，你還會取得該實體在某個醫學本體中的本體 ID。

你需要編寫一些 Python 程式碼，將其轉換為 BIO 編碼。

## 網絡模型

NER 的初步嘗試可以使用 LSTM 網絡，就像你在課堂上看過的例子一樣。不過，在 NLP 任務中， [Transformer 架構](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))，尤其是 [BERT 語言模型](https://en.wikipedia.org/wiki/BERT_(language_model)) 表現出更佳的結果。預先訓練的 BERT 模型能理解語言的一般結構，而且只需相對較小的資料集和計算成本，便可針對特定任務進行微調。

由於我們計劃將 NER 用於醫學情境，因此使用以醫學文本訓練的 BERT 模型是合理的。Microsoft Research 發佈了一個名為 [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (它之前名為 *PubMedBERT*; 請參閱 [相關論文](https://arxiv.org/abs/2007.15779))。它以 [PubMed](https://pubmed.ncbi.nlm.nih.gov/) 資料庫中的摘要從零開始進行預先訓練。

而 <em>事實上的</em> Transformer 模型訓練標準是 [Hugging Face Transformers](https://huggingface.co/) 程式庫。它亦包含由社群維護的預先訓練模型庫，其中包括 BiomedBERT。要載入及使用這個模型，我們只需幾行程式碼：

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

這會為我們提供 `model` 本身，這是專為 token 分類任務而建構，並使用 `classes` 個類別數目；此外還有 `tokenizer` 物件，可以將輸入文本拆分為 tokens。你需要將資料集轉換為 BIO 格式，並考慮 BiomedBERT 的 tokenization。你可以參考 [這段 Python 程式碼](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) 作為靈感。

## 總結

如果你想從大量自然語言文本中獲取更多見解，這項任務與你很可能會遇到的實際任務十分相近。在我們的例子中，可以將訓練好的模型應用於 [與 COVID 相關的論文資料集](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) ，看看我們能夠獲得哪些見解。 [這篇網誌文章](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) 和 [這篇論文](https://www.mdpi.com/2504-2289/6/1/4) 介紹了使用 NER 對這批論文進行研究可以探索的方向。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->