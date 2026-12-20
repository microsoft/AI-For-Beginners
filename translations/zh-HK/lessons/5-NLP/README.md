# 自然語言處理

![塗鴉中的 NLP 任務摘要](../../../../translated_images/zh-HK/ai-nlp.b22dcb8ca4707cea.webp)

在本節中，我們會集中探討如何使用神經網絡處理與 **自然語言處理 (NLP)**. 相關的任務。我們希望電腦能夠解決許多 NLP 問題：

* <strong>文字分類</strong> 是典型的文字序列分類問題。例子包括將電郵訊息分類為垃圾郵件或非垃圾郵件，或將文章分類為體育、商業、政治等類別。此外，在開發聊天機械人時，我們通常需要理解使用者想表達甚麼——這種情況下，我們處理的是 <strong>意圖分類</strong>. 在意圖分類中，我們通常需要處理很多類別。
<em> <strong>情感分析</strong> 用來識別文字的情感。它可以是一項分類任務 (例如，正面或負面) 亦可以是一項回歸任務 (預測連續分數)。在 <strong>基於方面的情感分析</strong> (ABSA)中，我們會將情感歸因於不同方面，例如： </em>在這間餐廳，我喜歡這裏的菜式，但氣氛很差*.
<em> <strong>命名實體識別</strong> (NER) 是從文字中抽取特定實體的問題。例如，我們可能需要理解在句子 </em>我明天要飛去巴黎<em> 中，詞語 </em>明天<em> 指的是日期，而 </em>巴黎* 則是地點。  
* <strong>關鍵詞抽取</strong> 與 NER 類似，但我們需要自動抽取對句子意思重要的詞語，而無需預先針對特定實體類型進行訓練。
* <strong>文字分群</strong> 當我們想把相似的句子歸在一起時，這項技術會很有用，例如將技術支援對話中相似的要求歸類。
* <strong>問答</strong> 指模型回答特定問題的能力。模型會接收一段文字和一條問題作為輸入，並需要指出文字中包含答案的位置 (有時亦會直接生成答案文字).
<em> <strong>文字生成</strong> 是模型生成新文字的能力。這可以視為一項分類任務，用來預測下一個字母/或詞語，並以某些 </em>文字提示*. 作為依據。稱為大型語言模型的進階文字生成模型 (GPT 系列便是一個例子，請參閱 [第 20 課](./20-LangModels/README.md))，能夠使用一種稱為 [提示編程](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) 或 [提示工程](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **的技術，解決分類等其他 NLP 任務。** 文字摘要
* **是一種讓電腦「閱讀」長篇文字，並用幾句話概括內容的技術。** 機器翻譯

最初，大部分 NLP 任務都使用文法等傳統方法解決。例如在機器翻譯中，會使用剖析器將原始句子轉換成語法樹，然後抽取較高層次的語義結構來表示句子的意思，再根據這個意思和目標語言的文法生成結果。現今，許多 NLP 任務使用神經網絡能更有效地解決。

> 許多經典 NLP 方法都透過 [自然語言工具包 (NLTK)](https://www.nltk.org) 這個 Python 程式庫實作。網上有一本很好的 [NLTK Book](https://www.nltk.org/book/) ，介紹如何使用 NLTK 解決不同的 NLP 任務。

在本課程中，我們主要會集中探討如何使用神經網絡處理 NLP，並會在需要時使用 NLTK。

我們已經學習過如何使用神經網絡處理表格資料和圖像。這些資料類型與文字的主要差異，在於文字是長度可變的序列，而圖像的輸入大小則是預先已知的。卷積網絡可以從輸入資料中抽取模式，但文字中的模式較為複雜。例如，否定詞和主語之間可以相隔任意多個詞 (例如， <em>我不喜歡橙</em>, 相對於 *我不喜歡那些又大又色彩繽紛、又美味的橙*)，但兩者仍應被視為同一個模式。因此，要處理語言，我們需要引入新的神經網絡類型，例如 <em>循環網絡</em> 和 *Transformer*.

## 安裝程式庫

PyTorch 的需求項目 (`requirements-pytorch.txt`) 以及 TensorFlow 的需求項目 (`requirements-tf.txt`) 已針對目前的筆記本更新。具體而言：

* PyTorch 筆記本已不再使用 `torchtext`，其 [開發工作已停止](https://docs.pytorch.org/text/stable/)。它們會使用各課程資料夾中的小型 `nlpdata.py` 輔助工具載入資料及建立詞彙表，而嵌入筆記本中的 GloVe 向量則來自 `gensim.downloader`.
* TensorFlow 筆記本使用 Keras 3，並在 [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (中固定了 TensorFlow 2.21、Keras 3.15、Gensim 4 等版本)。此檔案沒有列出 Hugging Face Transformers： [Transformers v5 移除了 TensorFlow 後端](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax)，因此 TensorFlow Transformer 筆記本會自行建構 Transformer 區塊，不會微調 Hugging Face BERT 模型；如要進行微調，請使用 PyTorch 筆記本。
* `tensorflow_text` 沒有適用於 Windows 的 wheel，因此只會在 Linux 和 macOS 上安裝。TensorFlow 筆記本都不需要它。
* `tensorflow-datasets` 會匯入 `importlib_resources` ，但只會在 Python 低於 3.9 時宣告為依賴項，因此這個檔案和課程需求清單都會列出它。兩者亦會固定使用 PyArrow 25.0.0，以維持與課程的 NumPy 1.26 環境相容。根目錄的需求項目現時亦使用相同的 TensorFlow 2.21 系列；較舊的 TensorFlow 2.17 環境可能會出現 protobuf 衝突 (請參閱 [troubleshoot.md](../../troubleshoot.md)).
* TensorFlow 命名實體識別筆記本需要 `ner_dataset.csv` 來自 [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)的檔案，你必須將其下載到筆記本資料夾。

請使用獨立環境，並檢查所選筆記本的依賴項。兩個框架各自有不同的需求項目。

**已執行完整測試:** 目前的 TensorFlow 需求項目已在 Linux Docker 中，與課程及 Binder 的需求項目一併安裝；使用的 Python 版本為 3.11.18 和 3.12.16，NumPy 為 1.26.4，SciPy 為 1.13.1。在程式碼庫根目錄執行 `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` 後，全部八項離線檢查均通過，包括資料集準備、分詞、訓練及模型儲存。

**已執行基本測試:** 較早版本的這些需求項目曾在 Python 3.13 上安裝；六個 TensorFlow Datasets 筆記本和七個 PyTorch 筆記本均執行至頭六個程式碼儲存格。

**未執行:** 更新後的技術堆疊尚未完整重新執行 NLP 筆記本。部分筆記本會下載資料集或預訓練模型 (嵌入筆記本會下載約 1.7 GB 的資料)，可能需要大量磁碟空間和網絡連線。

> 你可以在以下網站嘗試使用 TensorFlow 學習 NLP： [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## PyTorch 輔助程式碼備註

PyTorch 輔助程式會在資料集詞彙表中將索引 0 保留作填充，索引 1 保留作未知詞。使用外部詞彙表而沒有 `<unk>`時，請提供一個 `unk` 索引給 `encode` ，並確保模型有對應的嵌入列。報告的每個 epoch 損失值，是按樣本數加權的純量批次損失平均值；使用 sum reduction 的損失值則會除以樣本數。

## GPU 警告

在本節中，部分例子會訓練相當大型的模型。
* **使用配備 GPU 的電腦**: 建議你在配備 GPU 的電腦上執行筆記本，以減少使用大型模型時的等候時間。
* **GPU 記憶體限制**: 使用 GPU 執行時，你可能會遇到 GPU 記憶體不足的情況，尤其是在訓練大型模型時。
* **GPU 記憶體用量**: 訓練期間的 GPU 記憶體用量取決於多種因素，包括小批次大小。
* <strong>盡量減少小批次大小</strong>: 如果遇到 GPU 記憶體問題，可以考慮減小程式碼中的小批次大小，作為其中一種解決方法。
* **TensorFlow GPU 記憶體釋放**: 較舊版本的 TensorFlow 在同一個 Python 核心中訓練多個模型時，可能無法正確釋放 GPU 記憶體。為有效管理 GPU 記憶體用量，你可以設定 TensorFlow 只在有需要時才分配 GPU 記憶體。
* <strong>加入程式碼</strong>: 如要設定 TensorFlow 只在需要時才逐步增加 GPU 記憶體分配，請在筆記本中加入以下程式碼：

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

如果你有興趣從傳統機器學習的角度學習 NLP，請瀏覽 [這一系列課程](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## 本節內容
本節將會學習：

* [將文字表示為張量](13-TextRep/README.md)
* [詞嵌入](14-Embeddings/README.md)
* [語言模型](15-LanguageModeling/README.md)
* [循環神經網絡](16-RNN/README.md)
* [生成式網絡](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)
* [命名實體識別](19-NER/README.md)
* [預訓練大型語言模型](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->