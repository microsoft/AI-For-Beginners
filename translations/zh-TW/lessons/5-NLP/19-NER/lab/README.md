# 命名實體辨識（NER）

實驗作業，取自 [AI for Beginners 課程](https://github.com/microsoft/ai-for-beginners).

## 任務

在這個實驗中，你需要訓練一個用於辨識醫療術語的命名實體辨識模型。

## 資料集

要訓練 NER 模型，我們需要一個正確標註醫療實體的資料集。 [BC5CDR 資料集](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) 包含來自 1500 多篇論文、已標註的疾病與化學物質實體。你可以在其網站註冊後下載資料集。

BC5CDR 資料集的格式如下：

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

這個資料集的前兩行是論文標題和摘要，接著是個別實體，以及它們在標題加摘要區塊中的起始與結束位置。除了實體類型之外，你還會取得該實體在某個醫學本體中的本體 ID。

你需要撰寫一些 Python 程式碼，將資料轉換為 BIO 編碼。

## 網路架構

NER 的初步嘗試可以使用 LSTM 網路，就像你在課程中看到的範例一樣。不過，在 NLP 任務中， [Transformer 架構](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))，尤其是 [BERT 語言模型](https://en.wikipedia.org/wiki/BERT_(language_model)) 能帶來更好的成果。預先訓練的 BERT 模型理解語言的一般結構，而且只需相對少量的資料與運算成本，就能針對特定任務進行微調。

由於我們打算將 NER 用於醫療領域，因此使用以醫療文本訓練的 BERT 模型是合理的。Microsoft Research 已發布一個名為 [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (先前名為 *PubMedBERT*; 請參閱 [論文](https://arxiv.org/abs/2007.15779))。它從頭開始，使用 [PubMed](https://pubmed.ncbi.nlm.nih.gov/) 資料庫中的摘要進行預先訓練。

訓練 Transformer 模型的 <em>事實上</em> 標準做法是使用 [Hugging Face Transformers](https://huggingface.co/) 程式庫。它也提供由社群維護的預先訓練模型，其中包括 BiomedBERT。若要載入並使用這個模型，只需要幾行程式碼：

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

這會取得 `model` 本身，這是使用以下項目為 token 分類任務建置的： `classes` 個類別，以及 `tokenizer` 物件，它可以將輸入文字切分為 tokens。你需要將資料集轉換為 BIO 格式，並將 BiomedBERT 的斷詞方式納入考量。你可以參考 [這段 Python 程式碼](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) 作為靈感。

## 重點摘要

這項任務與實際情況非常接近：如果你想從大量自然語言文本中獲得更多洞見，很可能就會遇到這類任務。在我們的案例中，可以將訓練好的模型套用到 [COVID 相關論文的資料集](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) ，看看能從中獲得哪些洞見。 [這篇部落格文章](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) 以及 [這篇論文](https://www.mdpi.com/2504-2289/6/1/4) 說明了如何使用 NER，對這批論文進行研究。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->