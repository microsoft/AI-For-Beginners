# 自然語言處理

![以塗鴉展示的 NLP 任務摘要](../../../../translated_images/zh-HK/ai-nlp.b22dcb8ca4707cea.webp)

在本節中，我們會集中探討如何使用神經網絡處理與 **自然語言處理 (NLP)**. 相關的任務。我們希望電腦能夠解決許多 NLP 問題：

* <strong>文本分類</strong> 是一種典型的文本序列分類問題。例子包括將電郵訊息分類為垃圾郵件或非垃圾郵件，或將文章分類為體育、商業、政治等類別。此外，在開發聊天機械人時，我們通常需要理解使用者想表達甚麼——在這種情況下，我們處理的是 <strong>意圖分類</strong>. 在意圖分類中，我們通常需要處理許多類別。
<em> <strong>情感分析</strong> 是一種典型的回歸問題，我們需要為文本賦予一個數值 (情感分數) 以反映句子的意思有多正面/或負面。情感分析較進階的版本是 <strong>基於方面的情感分析</strong> (ABSA)，我們評定的情感並非針對整個句子，而是針對句子的不同部分 (方面)，例如： </em>這間餐廳的菜式合我口味，但氣氛很差*.
<em> <strong>命名實體識別</strong> (NER) 是指從文本中抽取特定實體的問題。例如，我們可能需要理解在短語 </em>我明天要飛去巴黎<em> 中，詞語 </em>明天<em> 指的是日期，而 </em>巴黎* 是地點。  
* <strong>關鍵詞抽取</strong> 與 NER 類似，但我們需要自動抽取對句子意思重要的詞語，而無須預先針對特定實體類型進行訓練。
* <strong>文本聚類</strong> 可用於將相似的句子分組，例如技術支援對話中相似的求助內容。
* <strong>問答</strong> 是指模型回答特定問題的能力。模型會接收一段文本和一條問題作為輸入，並需要指出文本中包含答案的位置 (有時亦會直接生成答案文本).
<em> <strong>文本生成</strong> 是指模型生成新文本的能力。這可以視為一種分類任務，用來預測下一個字母/或詞語，並根據某些 </em>文本提示*. 來生成。GPT-3 等進階文本生成模型，能夠使用一種稱為 [提示編程](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) 或 [提示工程](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **的技術，解決分類等其他 NLP 任務。** 文本摘要
* **是一種讓電腦「閱讀」長篇文本，並將內容概括成幾句話的技術。** 機器翻譯

可以視為結合了對一種語言的文本理解，以及以另一種語言生成文本。最初，大部分 NLP 任務都是使用文法等傳統方法解決。例如，在機器翻譯中，會使用剖析器將原始句子轉換成語法樹，再抽取較高層次的語義結構來表示句子的意思，然後根據這些意思和目標語言的文法生成譯文。如今，許多 NLP 任務都能更有效地透過神經網絡解決。

> 許多傳統 NLP 方法都已在 [自然語言工具包 (NLTK)](https://www.nltk.org) 這個 Python 程式庫中實作。網上有一本很好的 [NLTK 指南](https://www.nltk.org/book/) ，介紹如何使用 NLTK 解決不同的 NLP 任務。

在本課程中，我們主要會探討如何使用神經網絡處理 NLP，並會在需要時使用 NLTK。

我們已經學習過如何使用神經網絡處理表格數據和圖像。這些數據類型與文本的主要分別在於，文本是長度不固定的序列，而圖像的輸入大小則是預先已知的。卷積網絡可以從輸入數據中抽取模式，但文本中的模式更複雜。例如，否定詞與主語之間可以相隔任意數量的詞語 (例如 <em>我不喜歡橙</em>, 對比 *我不喜歡那些又大又色彩繽紛、味道又好的橙*)，但這仍應被理解為同一個模式。因此，為了處理語言，我們需要引入新的神經網絡類型，例如 <em>循環網絡</em> 和 *Transformer*.

## 安裝程式庫

如果你使用本機 Python 安裝環境來執行本課程，可能需要使用以下指令安裝 NLP 所需的所有程式庫：

**PyTorch**
```bash
pip install -r requirements-pytorch.txt
```
**TensorFlow**
```bash
pip install -r requirements-tf.txt
```

> 你可以在 [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## GPU 警告

在本節的部分範例中，我們會訓練相當大型的模型。
* **使用配備 GPU 的電腦**: 建議你在配備 GPU 的電腦上執行筆記本，以縮短使用大型模型時的等候時間。
* **GPU 記憶體限制**: 使用 GPU 可能會導致 GPU 記憶體耗盡，尤其是在訓練大型模型時。
* **GPU 記憶體用量**: 訓練期間所使用的 GPU 記憶體容量取決於多種因素，包括小批次大小。
* <strong>盡量減少小批次大小</strong>: 如果遇到 GPU 記憶體問題，可以考慮在程式碼中減少小批次大小，作為可能的解決方法。
* **釋放 TensorFlow GPU 記憶體**: 較舊版本的 TensorFlow 在同一個 Python 核心中訓練多個模型時，可能無法正確釋放 GPU 記憶體。為有效管理 GPU 記憶體用量，你可以設定 TensorFlow 只在有需要時才配置 GPU 記憶體。
* <strong>加入程式碼</strong>: 若要設定 TensorFlow 只在需要時才增加 GPU 記憶體配置，請在筆記本中加入以下程式碼：

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

如果你想從傳統機器學習的角度學習 NLP，請瀏覽 [這套課程](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## 本節內容
在本節中，我們會學習：

* [將文本表示為張量](13-TextRep/README.md)
* [詞嵌入](14-Embeddings/README.md)
* [語言建模](15-LanguageModeling/README.md)
* [循環神經網絡](16-RNN/README.md)
* [生成式網絡](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->