# 自然語言處理

![塗鴉中的自然語言處理任務概覽](../../../../translated_images/zh-MO/ai-nlp.b22dcb8ca4707cea.webp)

在本節中，我們將集中探討如何使用神經網絡處理與 **自然語言處理 (NLP)**. 相關的任務。我們希望電腦能夠解決許多 NLP 問題：

* <strong>文本分類</strong> 是與文本序列相關的典型分類問題。例子包括將電郵訊息分類為垃圾郵件或非垃圾郵件，或將文章分類為體育、商業、政治等類別。此外，在開發聊天機械人時，我們通常需要理解使用者想表達甚麼——在這種情況下，我們處理的是 <strong>意圖分類</strong>. 在意圖分類中，我們通常需要處理許多類別。
<em> <strong>情感分析</strong> 用於識別文本的情感。它可以是一項分類任務 (例如，正面或負面) 也可以是一項回歸任務 (預測連續分數)。在 <strong>基於方面的情感分析</strong> (ABSA)中，我們會為不同方面標註情感，例如： </em>這間餐廳的菜式我很喜歡，但氣氛糟透了*.
<em> <strong>命名實體識別</strong> (NER) 指從文本中提取特定實體的問題。例如，我們可能需要理解在短語 </em>我明天需要飛往巴黎<em> 中，詞語 </em>明天<em> 指的是 DATE，而 </em>巴黎* 是 LOCATION。  
* <strong>關鍵詞提取</strong> 與 NER 類似，但我們需要自動提取對句子含義重要的詞語，而無須事先針對特定實體類型進行訓練。
* <strong>文本分群</strong> 在我們想把相似句子分組時很有用，例如技術支援對話中的相似請求。
* <strong>問答</strong> 指模型回答特定問題的能力。模型會接收一段文本和一個問題作為輸入，並需要指出文本中包含問題答案的位置 (有時則需要生成答案文本).
<em> <strong>文本生成</strong> 是模型生成新文本的能力。它可以視為一項分類任務，用來預測下一個字母/或詞語，根據某段 </em>文本提示*. 稱為大型語言模型的進階文本生成模型 (GPT 系列便是一個例子，請參閱 [第 20 課](./20-LangModels/README.md))，能夠使用一種稱為 [提示編程](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) 或 [提示工程](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* <strong>文本摘要</strong> 是一種讓電腦「閱讀」長篇文本，並用幾句話概括內容的技術。
* <strong>機器翻譯</strong> 可視為結合了對一種語言的文本理解，以及以另一種語言生成文本。

最初，大多數 NLP 任務都是使用文法等傳統方法解決。例如，在機器翻譯中，會使用剖析器將原始句子轉換成語法樹，然後提取更高層次的語義結構來表示句子的含義，再根據這些含義和目標語言的文法生成譯文。現時，許多 NLP 任務使用神經網絡能更有效地解決。

> 許多傳統 NLP 方法都透過 [自然語言工具套件 (NLTK)](https://www.nltk.org) 這個 Python 程式庫實作。網上有一份非常出色的 [NLTK 手冊](https://www.nltk.org/book/) ，介紹如何使用 NLTK 解決不同的 NLP 任務。

在本課程中，我們主要會集中探討如何使用神經網絡進行 NLP，並在需要時使用 NLTK。

我們已經學過如何使用神經網絡處理表格資料和圖像。這些資料類型與文本的主要差異在於，文本是一段長度可變的序列，而圖像的輸入大小是預先已知的。卷積網絡可以從輸入資料中提取模式，但文本中的模式更複雜。例如，否定詞與主語之間可以隔着任意數量的詞語 (例如 <em>我不喜歡橙</em>, 與 *我不喜歡那些又大又色彩繽紛、味道又好的橙*)，但仍應將它們視為同一個模式。因此，為了處理語言，我們需要引入新類型的神經網絡，例如 <em>循環網絡</em> 和 *Transformer*.

## 安裝程式庫

PyTorch 的要求 (`requirements-pytorch.txt`) 和 TensorFlow 的要求 (`requirements-tf.txt`) 已針對目前的筆記本更新。具體如下：

* PyTorch 筆記本已不再使用 `torchtext`，該套件的 [開發已停止](https://docs.pytorch.org/text/stable/)。筆記本會使用各課程資料夾中的小型 `nlpdata.py` 輔助程式載入資料並建立詞彙表，而嵌入筆記本中的 GloVe 向量則來自 `gensim.downloader`.
* TensorFlow 筆記本使用 Keras 3，並固定使用 [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (中列出的版本：TensorFlow 2.21、Keras 3.15、Gensim 4)。檔案中沒有列出 Hugging Face Transformers： [Transformers v5 移除了 TensorFlow 後端](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax)，因此 TensorFlow Transformer 筆記本會自行建立 Transformer 區塊，不會微調 Hugging Face BERT 模型；如需進行微調，請使用 PyTorch 筆記本。
* `tensorflow_text` 沒有適用於 Windows 的 wheel，因此只會在 Linux 和 macOS 上安裝。TensorFlow 筆記本均不需要它。
* `tensorflow-datasets` 會匯入 `importlib_resources` ，但只會在 Python 3.9 以下版本中宣告，因此此檔案和課程要求清單都會列出它。此外，PyArrow 固定為 25.0.0，以便與課程使用的 NumPy 1.26 環境保持相容。根目錄的要求現時也使用相同的 TensorFlow 2.21 系列；較舊的 TensorFlow 2.17 環境可能會遇到 protobuf 衝突 (請參閱 [troubleshoot.md](../../troubleshoot.md)).
* TensorFlow 命名實體識別筆記本需要 `ner_dataset.csv` 來自 [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)的檔案，你必須將其下載到筆記本資料夾中。

請使用獨立的環境，並檢查所選筆記本的相依項目。兩個框架各自有不同的要求。

**完整執行:** 目前的 TensorFlow 要求已在 Linux Docker 中，使用 Python 3.11.18 和 3.12.16，並搭配 NumPy 1.26.4 和 SciPy 1.13.1，與課程及 Binder 要求一同安裝。在存放庫根目錄執行 `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` 後，全部八項離線檢查均已通過，包括資料集準備、分詞、訓練和模型儲存。

**基本測試已執行:** 較早版本的這些要求已在 Python 3.13 上安裝，六個 TensorFlow Datasets 筆記本和七個 PyTorch 筆記本均已執行至首六個程式碼儲存格。

**未執行:** 更新後的軟件堆疊尚未重新完整執行 NLP 筆記本。有些筆記本會下載資料集或預訓練模型 (嵌入筆記本會下載約 1.7 GB 的資料)，可能需要大量磁碟空間和網絡存取。

> 你可以透過 [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## PyTorch 輔助程式碼備註

PyTorch 輔助程式會在資料集詞彙表中保留索引 0 作填充用途，並保留索引 1 作未知詞用途。使用外部詞彙表時，如果沒有 `<unk>`，請提供一個 `unk` 索引給 `encode` ，並確保模型有相應的嵌入列。報告的每個 epoch 損失是各批次純量損失的樣本加權平均值；對於按總和計算的損失，則會除以樣本數。

## GPU 警告

在本節中，部分例子會訓練相當大型的模型。
* **使用配備 GPU 的電腦**: 建議在配備 GPU 的電腦上執行筆記本，以縮短處理大型模型時的等候時間。
* **GPU 記憶體限制**: 在 GPU 上執行時可能會遇到 GPU 記憶體不足的情況，尤其是在訓練大型模型時。
* **GPU 記憶體用量**: 訓練期間使用的 GPU 記憶體量取決於多種因素，包括小批次大小。
* <strong>盡量減小小批次大小</strong>: 如果遇到 GPU 記憶體問題，可以考慮在程式碼中減小小批次大小，作為其中一個解決方法。
* **釋放 TensorFlow GPU 記憶體**: 較舊版本的 TensorFlow 在同一個 Python 核心中訓練多個模型時，可能無法正確釋放 GPU 記憶體。為有效管理 GPU 記憶體用量，你可以設定 TensorFlow 僅在需要時才分配 GPU 記憶體。
* <strong>加入程式碼</strong>: 如要設定 TensorFlow 僅在需要時才增加 GPU 記憶體分配量，請在筆記本中加入以下程式碼：

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

如果你有興趣從傳統機器學習的角度學習 NLP，請瀏覽 [這系列課程](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## 本節內容
在本節中，我們將學習：

* [將文本表示為張量](13-TextRep/README.md)
* [詞嵌入](14-Embeddings/README.md)
* [語言建模](15-LanguageModeling/README.md)
* [循環神經網絡](16-RNN/README.md)
* [生成網絡](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)
* [命名實體識別](19-NER/README.md)
* [預訓練大型語言模型](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->