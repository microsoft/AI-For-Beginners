# 自然語言處理

![塗鴉中的自然語言處理任務摘要](../../../../translated_images/zh-TW/ai-nlp.b22dcb8ca4707cea.webp)

在本節中，我們將著重於使用神經網路處理與 **自然語言處理 (NLP)**. 相關的任務。我們希望電腦能夠解決許多自然語言處理問題：

* <strong>文字分類</strong> 是典型的文字序列分類問題。範例包括將電子郵件分類為垃圾郵件或非垃圾郵件，或將文章歸類為運動、商業、政治等類別。此外，在開發聊天機器人時，我們通常需要理解使用者想表達什麼；在這種情況下，我們處理的是 <strong>意圖分類</strong>. 在意圖分類中，我們通常需要處理許多類別。
<em> <strong>情緒分析</strong> 是典型的迴歸問題，我們需要指定一個數值 (情緒分數) 對應於句子的意思有多正面/或負面。更進階的情緒分析版本是 <strong>面向層級情緒分析</strong> (ABSA)，這種分析不會為整個句子標註情緒，而是針對句子的不同部分 (（面向）)，例如： </em>這家餐廳的菜色我很喜歡，但氣氛糟透了*.
<em> <strong>命名實體辨識</strong> (NER) 是指從文字中擷取特定實體的問題。例如，我們可能需要理解在片語 </em>我明天要搭飛機去巴黎<em> 中，單字 </em>明天<em> 指的是 DATE，而 </em>巴黎* 是 LOCATION。  
* <strong>關鍵字擷取</strong> 與 NER 類似，但我們需要自動擷取對句子意義很重要的詞語，而不必針對特定實體類型進行預先訓練。
* <strong>文字分群</strong> 在我們想將相似句子歸為一組時很有用，例如技術支援對話中的相似請求。
* <strong>問答</strong> 是指模型回答特定問題的能力。模型會接收一段文字和一個問題作為輸入，並需要指出文字中包含答案的位置 (有時也會直接生成答案文字).
<em> <strong>文字生成</strong> 是模型生成新文字的能力。可以將其視為一種分類任務，用來預測下一個字母/詞，根據某個 </em>文字提示*. 像 GPT-3 這類進階文字生成模型，能使用一種稱為 [提示編程](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) 或 [提示工程](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* <strong>文字摘要</strong> 是一種讓電腦「閱讀」長篇文字並用幾個句子加以摘要的技術。
* <strong>機器翻譯</strong> 可以視為結合了理解一種語言的文字，以及以另一種語言生成文字。

起初，大多數自然語言處理任務都是使用文法等傳統方法來解決。例如，在機器翻譯中，會使用剖析器將原始句子轉換成語法樹，接著擷取更高層次的語意結構來表示句子的意義，再根據這些意義和目標語言的文法生成譯文。如今，許多自然語言處理任務使用神經網路能更有效地解決。

> 許多傳統的自然語言處理方法都實作於 [自然語言工具套件 (NLTK)](https://www.nltk.org) Python 程式庫中。網路上有一本很棒的 [NLTK 教材](https://www.nltk.org/book/) ，介紹如何使用 NLTK 解決不同的自然語言處理任務。

在本課程中，我們將主要著重於使用神經網路進行自然語言處理，並在需要時使用 NLTK。

我們已經學過如何使用神經網路處理表格資料和影像。這些資料類型與文字之間的主要差異在於，文字是長度不固定的序列，而影像的輸入大小則是預先確定的。卷積網路可以從輸入資料中擷取模式，但文字中的模式較為複雜。例如，否定詞和主詞之間可能相隔任意數量的詞語 (例如， <em>我不喜歡橘子</em>, 相較於 <em>我不喜歡那些又大又鮮豔又美味的橘子</em>)，仍應將兩者解讀為同一種模式。因此，為了處理語言，我們需要引入新型態的神經網路，例如 <em>循環網路</em> 和 *Transformer*.

## 安裝程式庫

如果你使用本機 Python 安裝環境來執行本課程，可能需要使用以下指令安裝自然語言處理所需的所有程式庫：

**適用於 PyTorch**
```bash
pip install -r requirements-pytorch.txt
```
**適用於 TensorFlow**
```bash
pip install -r requirements-tf.txt
```

> 你可以在 [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## GPU 警告

在本節中的某些範例裡，我們會訓練相當大型的模型。
* **使用支援 GPU 的電腦**: 建議你在支援 GPU 的電腦上執行筆記本，以縮短使用大型模型時的等待時間。
* **GPU 記憶體限制**: 使用 GPU 可能會遇到 GPU 記憶體不足的情況，尤其是在訓練大型模型時。
* **GPU 記憶體用量**: 訓練期間消耗的 GPU 記憶體量取決於多種因素，包括小批次大小。
* <strong>盡量縮小小批次大小</strong>: 如果遇到 GPU 記憶體問題，可以考慮在程式碼中縮小小批次大小，作為可能的解決方法。
* **TensorFlow GPU 記憶體釋放**: 較舊版本的 TensorFlow 在同一個 Python 核心中訓練多個模型時，可能無法正確釋放 GPU 記憶體。若要有效管理 GPU 記憶體用量，可以設定 TensorFlow 僅在需要時才配置 GPU 記憶體。
* <strong>加入程式碼</strong>: 若要設定 TensorFlow 僅在需要時才增加 GPU 記憶體配置，請在筆記本中加入以下程式碼：

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

如果你有興趣從傳統機器學習的角度學習自然語言處理，請參閱 [這套課程](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## 本節內容
在本節中，我們將學習：

* [將文字表示為張量](13-TextRep/README.md)
* [詞嵌入](14-Embeddings/README.md)
* [語言模型](15-LanguageModeling/README.md)
* [循環神經網路](16-RNN/README.md)
* [生成式網路](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->