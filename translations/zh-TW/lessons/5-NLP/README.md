# 自然語言處理

![塗鴉中的 NLP 任務摘要](../../../../translated_images/zh-TW/ai-nlp.b22dcb8ca4707cea.webp)

在本節中，我們將著重於使用神經網路處理與 **自然語言處理 (NLP)**. 相關的任務。我們希望電腦能夠解決許多 NLP 問題：

* <strong>文字分類</strong> 是常見的文字序列分類問題。例如，將電子郵件分類為垃圾郵件或非垃圾郵件，或將文章分類為運動、商業、政治等類別。此外，在開發聊天機器人時，我們通常需要了解使用者想表達什麼——在這種情況下，我們處理的是 <strong>意圖分類</strong>. 意圖分類通常需要處理許多類別。
<em> <strong>情緒分析</strong> 用來識別文字的情緒。這可以是分類任務， (例如，判斷正面或負面) 也可以是迴歸任務， (預測連續分數)。在 <strong>面向層級情緒分析</strong> (ABSA)中，我們會將情緒歸因於不同面向，例如： </em>在這間餐廳，我喜歡料理，但氣氛糟透了*.
<em> <strong>命名實體辨識</strong> (NER) 指的是從文字中擷取特定實體的問題。例如，我們可能需要理解在片語 </em>我明天要飛去巴黎<em> 中，單字 </em>明天<em> 指的是 DATE，而 </em>巴黎* 則是 LOCATION。  
* <strong>關鍵字擷取</strong> 與 NER 類似，但我們需要自動擷取對句意重要的詞語，而不必針對特定實體類型進行預先訓練。
* <strong>文字分群</strong> 在我們想將相似句子歸為一組時很有用，例如技術支援對話中的相似請求。
* <strong>問答</strong> 指的是模型回答特定問題的能力。模型會接收一段文字和一個問題作為輸入，並需要指出文字中包含答案的位置 (有時也會直接生成答案文字).
<em> <strong>文字生成</strong> 是模型生成新文字的能力。它可以視為一種分類任務，用來預測下一個字母/或單字，依據某個 </em>文字提示*. 稱為大型語言模型的進階文字生成模型 (GPT 系列就是一個例子，請參閱 [第 20 課](./20-LangModels/README.md))，能夠使用稱為 [提示程式設計](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) 或 [提示工程](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **的技術，解決分類等其他 NLP 任務。** 文字摘要是一種讓電腦「閱讀」長篇文字，並將其濃縮成幾句話的技術。
* <strong>機器翻譯</strong> 可視為結合以一種語言理解文字，以及以另一種語言生成文字的技術。

起初，大多數 NLP 任務都是使用文法等傳統方法來解決。例如，在機器翻譯中，會使用剖析器將原始句子轉換為語法樹，接著擷取更高層次的語意結構來表示句意，再根據這些語意和目標語言的文法產生譯文。如今，許多 NLP 任務使用神經網路能更有效地解決。

> 許多傳統的 NLP 方法都實作於 [自然語言工具包 (NLTK)](https://www.nltk.org) 這個 Python 程式庫中。網路上有很棒的 [NLTK 書籍](https://www.nltk.org/book/) ，介紹如何使用 NLTK 解決不同的 NLP 任務。

在本課程中，我們將主要著重於使用神經網路處理 NLP，並在需要時使用 NLTK。

我們已經學過如何使用神經網路處理表格資料和影像。這些資料類型與文字的主要差異在於，文字是長度不固定的序列，而影像的輸入大小則是預先確定的。卷積網路可以從輸入資料中擷取模式，但文字中的模式更為複雜。例如，否定詞與主詞之間可能隔著任意數量的詞語 (例如 <em>我不喜歡柳橙</em>, 相較於 *我不喜歡那些又大又鮮豔、又美味的柳橙*)，但仍應將兩者解讀為同一個模式。因此，為了處理語言，我們需要引入新的神經網路類型，例如 <em>循環網路</em> 和 *Transformer*.

## 安裝程式庫

PyTorch 的需求套件 (`requirements-pytorch.txt`) 和 TensorFlow 的需求套件 (`requirements-tf.txt`) 已針對目前的筆記本更新。具體來說：

* PyTorch 筆記本不再使用 `torchtext`，其 [開發已停止](https://docs.pytorch.org/text/stable/)。這些筆記本會使用各課程資料夾中的小型 `nlpdata.py` 輔助程式載入資料並建立詞彙表，而 embeddings 筆記本中的 GloVe 向量則來自 `gensim.downloader`.
* TensorFlow 筆記本使用 Keras 3，並在 [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (中固定版本：TensorFlow 2.21、Keras 3.15、Gensim 4)。此檔案未列出 Hugging Face Transformers： [Transformers v5 已移除 TensorFlow 後端](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax)，因此 TensorFlow 的 Transformer 筆記本會自行建構 Transformer 區塊，不會微調 Hugging Face BERT 模型；若要進行微調，請使用 PyTorch 筆記本。
* `tensorflow_text` 沒有適用於 Windows 的 wheel，因此只會在 Linux 和 macOS 上安裝。TensorFlow 筆記本都不需要它。
* `tensorflow-datasets` 會匯入 `importlib_resources` ，但僅在 Python 版本低於 3.9 時才宣告為相依套件，因此此檔案和課程需求套件清單都會列出它。此外，兩者也固定使用 PyArrow 25.0.0，以維持與課程 NumPy 1.26 環境的相容性。根目錄的需求套件現在也使用相同的 TensorFlow 2.21 系列；較舊的 TensorFlow 2.17 環境可能會有 protobuf 相依性衝突 (請參閱 [troubleshoot.md](../../troubleshoot.md)).
* TensorFlow 的命名實體辨識筆記本需要 `ner_dataset.csv` 這個檔案，請從 [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)下載，並放入筆記本資料夾中。

請使用隔離環境，並檢查所選筆記本的相依套件。兩種框架各自有不同的需求套件。

**已完整執行:** 目前的 TensorFlow 需求套件已與課程和 Binder 需求套件一同安裝於 Linux Docker，使用 Python 3.11.18 和 3.12.16、NumPy 1.26.4 及 SciPy 1.13.1。在儲存庫根目錄執行 `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` 通過了全部八項離線檢查，包括資料集準備、分詞、訓練和模型儲存。

**已執行冒煙測試:** 較早版本的這些需求套件曾安裝在 Python 3.13 上，六個 TensorFlow Datasets 筆記本和七個 PyTorch 筆記本都執行到前六個程式碼儲存格。

**未執行:** 更新後的套件組合尚未重新完整執行 NLP 筆記本。有些筆記本會下載資料集或預訓練模型 (embeddings 筆記本會下載約 1.7 GB 的資料)，可能需要大量磁碟空間和網路存取。

> 你可以透過 [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## PyTorch 輔助程式碼備註

PyTorch 輔助程式會在資料集詞彙表中保留索引 0 作為填補用，索引 1 作為未知詞。使用外部詞彙表時，若未提供 `<unk>`，請提供 `unk` 索引給 `encode` ，並確保模型有對應的嵌入列。回報的每輪損失是各批次純量損失的樣本加權平均；若損失採用 sum reduction，則會除以樣本數。

## GPU 警告

在本節的某些範例中，我們會訓練相當大型的模型。
* **使用具備 GPU 的電腦**: 建議在具備 GPU 的電腦上執行筆記本，以縮短使用大型模型時的等待時間。
* **GPU 記憶體限制**: 使用 GPU 時可能會遇到 GPU 記憶體不足的情況，尤其是在訓練大型模型時。
* **GPU 記憶體使用量**: 訓練期間的 GPU 記憶體使用量取決於多種因素，包括小批次大小。
* <strong>縮小小批次大小</strong>: 如果遇到 GPU 記憶體問題，可以考慮在程式碼中縮小小批次大小，做為可能的解決方法。
* **TensorFlow GPU 記憶體釋放**: 較舊版本的 TensorFlow 在同一個 Python 核心中訓練多個模型時，可能無法正確釋放 GPU 記憶體。若要有效管理 GPU 記憶體使用量，可以設定 TensorFlow 僅在需要時才配置 GPU 記憶體。
* <strong>加入程式碼</strong>: 若要設定 TensorFlow 僅在需要時才增加 GPU 記憶體配置，請在筆記本中加入以下程式碼：

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

如果你想從傳統機器學習的角度學習 NLP，請參閱 [這一系列課程](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## 本節內容
在本節中，我們將學習：

* [將文字表示為張量](13-TextRep/README.md)
* [詞嵌入](14-Embeddings/README.md)
* [語言模型](15-LanguageModeling/README.md)
* [循環神經網路](16-RNN/README.md)
* [生成式網路](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)
* [命名實體辨識](19-NER/README.md)
* [預訓練大型語言模型](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->