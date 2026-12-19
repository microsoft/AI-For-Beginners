# 命名實體識別

到目前為止，我們主要集中探討一項 NLP 任務——分類。不過，神經網絡亦可完成其他 NLP 任務。其中一項任務是 **[命名實體識別](https://wikipedia.org/wiki/Named-entity_recognition)** (NER)，用來識別文字中的特定實體，例如地點、人名、日期時間區間、化學式等等。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## NER 的使用例子

假設你想開發一個自然語言聊天機械人，類似 Amazon Alexa 等語音助理。智能聊天機械人的運作方式是 <em>理解</em> 使用者想要甚麼，方法是對輸入句子進行文字分類。這種分類的結果稱為 <strong>意圖</strong>, 它決定聊天機械人應該做甚麼。

<img alt="Bot NER" src="../../../../../translated_images/zh-HK/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> 圖片由作者提供

不過，使用者可能會在句子中提供一些參數。例如，查詢天氣時，她可能會指定地點或日期。機械人應該能夠理解這些實體，並在執行操作前填入相應的參數欄位。這正是 NER 的用武之地。

> ✅ 另一個例子是 [分析醫學科學論文](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/)。我們需要尋找的主要內容之一，是特定的醫學術語，例如疾病和醫療物質。雖然或許可以透過子字串搜尋提取少數疾病名稱，但化合物和藥物名稱等較複雜的實體，則需要更複雜的方法。

## 以 Token 分類進行 NER

NER 模型本質上是 **Token 分類模型**, 因為我們需要判斷每個輸入 Token 是否屬於某個實體；如果屬於，則要判斷它屬於哪個實體類別。

考慮以下論文標題：

<strong>三尖瓣反流</strong> 及 <strong>碳酸鋰</strong> <strong>毒性</strong> （發生於）新生嬰兒。

這裏的實體包括：

* 三尖瓣反流是一種疾病 (`DIS`)
* 碳酸鋰是一種化學物質 (`CHEM`)
* 毒性亦是一種疾病 (`DIS`)

請注意，一個實體可以橫跨多個 Token。而且，正如這個例子所示，我們需要區分兩個連續的實體。因此，每種實體通常會使用兩個類別——一個用來標示實體的第一個 Token，通常會使用 (前綴 `B-` 表示開頭，例如 **B**（Beginning，開頭）)；另一個則表示實體的延續，使用 (`I-`作為 **I**（Inside，內部 Token）)。我們亦使用 `O` 作為代表所有 <strong>O</strong>其他 Token 的類別。這種 Token 標註方式稱為 [BIO 標註](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (或 IOB)。標註後，我們的標題會如下所示：

Token | 標籤
------|-----
三尖瓣 | B-DIS
瓣 | I-DIS
反流 | I-DIS
及 | O
鋰 | B-CHEM
碳酸鹽 | I-CHEM
毒性 | B-DIS
於 | O
一名 | O
新生 | O
嬰兒 | O
. | O

### 讀取及編寫 BIO 標籤

這個 `B-` 前綴讓我們可以分辨相鄰的同類型實體，因為每個新的 `B-` 標籤都會開始一個新實體。以下看看一個通用例子，涉及人物 (`PER`)、組織 (`ORG`) 及地點 (`LOC`) 實體：

Token | 標籤 | 註解
------|-----|--------
Angela | B-PER | 由此開始一個新的人物實體
Merkel | I-PER | ……並繼續
到訪 | O | 不屬於任何實體
聯合 | O |
國 | B-ORG | 由此開始一個新的組織實體
組織 | I-ORG | ……並繼續
於 | O |
紐約 | B-LOC | 由此開始一個新的地點實體
市 | I-LOC | ……並繼續
. | O |

由標籤還原實體只需簡單地循環處理：每遇到一個 `B-X`就開始一個新實體，每遇到一個 `I-X` 同類型的標籤就延伸實體，遇到 `O` (或下一個實體時就結束實體。模型可能會產生孤立的)：即前面沒有同類型實體的內部標籤。與 `I-X`的預設評估方式一樣，我們會將它視為新實體的開頭，即使實體類型有所改變亦然： `seqeval`的預設評估方式一樣，我們會將它視為新實體的開頭，即使實體類型有所改變亦然：

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

在上表呼叫它會傳回 `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

對於 `["met", "Angela", "Merkel", "."]` 及標籤 `O I-PER I-PER O`，解碼器會傳回 `[("PER", "Angela Merkel")]`。與黃金標籤比較時， `O B-PER I-PER O`, `seqeval` 得出 F1 = 1.0：傳回的實體與評分所用的實體一致。如果 `I-ORG` 接着 `I-PER`，它會開始一個組織，而不是延伸人物實體。

上述方案有時稱為 IOB2。你亦可能會遇到 *IOB1* (在這種方案中， `B-` 只會用來分隔兩個相鄰且類型相同的實體) ，以及 *BIOES* (它會加入 `E-` 表示實體 <strong>結</strong>尾的標籤，以及 `S-` 表示 <strong>單</strong>Token 實體的標籤)。基本概念相同；只要確保訓練和評估時使用同一種方案即可。

由於我們需要在 Token 與類別之間建立一對一對應，因此可以使用這張圖中最右邊的 <strong>多對多</strong> 神經網絡模型進行訓練：

![顯示常見循環神經網絡模式的圖片。](../../../../../translated_images/zh-HK/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *圖片來自 [這篇網誌文章](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) 作者是 [Andrej Karpathy](http://karpathy.github.io/)。NER Token 分類模型對應圖中最右邊的網絡架構.*

## 訓練 NER 模型

由於 NER 模型本質上是 Token 分類模型，因此可以使用我們已熟悉的 RNN 來完成這項任務。在這個例子中，循環網絡的每個區塊都會傳回一個標籤 ID。這個 [TensorFlow 筆記本](NER-TF.ipynb) 展示如何訓練用於 Token 分類的 LSTM。

### 微調預先訓練的 Transformer

LSTM 是不錯的起點，但實際上，大部分現代 NER 系統都會微調預先訓練的 Transformer，例如 [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (（請參閱） [之前的課堂](../18-Transformers/README.md))。預先訓練的模型已經對語言有不少「認識」，因此只需相對較小的已標註資料集和適量訓練即可。做法如下：

1. 取一個預先訓練的模型，並在 <strong>每個</strong> Token 的輸出向量上方加上一個小型分類層 (。在 [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) 程式庫中，這就是 `AutoModelForTokenClassification`)。輸出類別數量為 `2 * (number of entity types) + 1`：一個 `B-` ，以及每種實體類型各一個 `I-` 類別，另外還有 `O`.
2. 將資料集轉換成帶有 BIO 標籤的詞語，並使用預先訓練模型的 Tokenizer 進行 Token 化 (下一節會再詳述).
3. 使用常見的交叉熵損失進行訓練，並為每個 Token 計算損失，學習率則設得較低 (大約 `2e-5` 至 `5e-5`) ，訓練數個 Epoch。
4. 使用實體層級指標評估模型 (見下文) 在保留的資料集上評估，並在自己的句子上運行模型。

### 子詞 Token 與標籤對齊

實際操作時有一個複雜之處。Transformer 模型處理的並非完整詞語，而是 **子詞 Token**: 罕見詞語會被拆分成多個部分，而且句子中亦會加入 `[CLS]` 等特殊 Token `[SEP]` 。因此，Token 數量不再與詞語層級的標籤數量相符! 例如，一般用途的 BERT Tokenizer 會將詞語 `Tricuspid` 拆成 `Tri`, `##cus` 及 `##pid` (， `##` 前綴表示詞語的延續)，因此我們必須決定如何處理屬於該詞語的單一標籤 `B-DIS` 。

Tokenizer 可協助我們處理這個問題：它可以指出每個 Token 對應哪個原始詞語 (`word_ids()` 在 Hugging Face tokenizers 中)。最常見的做法是：

* 將詞語的標籤指派給 <strong>第一個</strong> 子詞 Token；
* 將特殊值 `-100` 指派給所有其他 Token (（特殊 Token 和延續部分）)。這個值是 PyTorch 交叉熵損失預設會忽略的值，因此這些位置不會計入訓練損失，並會在評估時略過。

Token | 詞語 | 訓練時使用的標籤
------|------|------------------------
[CLS] | *(特殊)* | -100
三尖 | 三尖瓣 | B-DIS
##瓣 | 三尖瓣 | -100
##反流 | 三尖瓣 | -100
瓣 | 瓣 | I-DIS
[SEP] | *(特殊)* | -100

另一個做法是為詞語的所有部分加上標籤，將 `B-DIS` 改為 `I-DIS` 並用於延續部分。無論選擇哪種方式，預測時都應將第一個子詞的標籤視為整個詞語的標籤。這個 [範例筆記本](NER-PyTorch.ipynb) 展示如何在實際操作中實現這種對齊方式。

## 評估 NER 模型

我們如何知道 NER 模型的表現是否良好？第一個想法是計算 **Token 準確率**: ，即標籤正確的 Token 百分比。可惜這個數字非常容易令人誤解，因為在大部分文本中，絕大多數 Token 都是 `O` (在常用的 CoNLL-2003 資料集中，這個比例超過 80%)。一個總是輸出 `O` 的「模型」即使完全找不到任何實體，也能取得很高的準確率!

我們真正關心的是能否找出完整的 <strong>實體</strong>. 。在 <strong>實體層級</strong> 評估中，只有當預測實體的邊界 <em>及</em> 類型與真實的 (黃金標註) 實體完全相符時，才會算作正確。然後我們可以計算：

* **真正例 (TP)**: 與黃金標註實體完全相符的預測實體；
* **假正例 (FP)**: 與任何黃金標註實體都不相符的預測實體；
* **假負例 (FN)**: 模型漏掉的黃金標註實體。

利用這些數值，我們可以計算 <strong>精確率</strong> = TP / (TP + FP) (找到的實體中有多少是正確的), <strong>召回率</strong> = TP / (TP + FN) (實際存在的實體中有多少被找出)，以及 **F1**, ，即兩者的調和平均數：2 * 精確率 * × 召回率 / (精確率 + 召回率).

看看這些指標如何應用於一個短句：

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
黃金標註 | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
預測 | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

模型有 9 個 Token 中的 7 個預測正確 (78% Token 準確率)。黃金標註的實體是 `Barack Obama` (人物), `Honolulu` (地點) 及 `Hawaii` (地點)。模型找出的實體是 `Obama` (人物), `Honolulu` 及 `Hawaii`。只有最後兩個完全相符，因此 TP = 2、FP = 1 (`Obama`（邊界錯誤）)、FN = 1 (`Barack Obama`)，而精確率 = 召回率 = F1 = 2/3 ≈ 0.67。邊界只要稍有偏差就會被視為完全漏掉，這就是實體層級分數通常低於 Token 準確率的原因——但它也誠實得多。

你不必自行實作： [`seqeval`](https://github.com/chakki-works/seqeval) 程式庫會根據 BIO 標籤清單計算每種實體類型及整體的實體層級精確率、召回率和 F1：

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ 如果有多種實體類型，可以用不同方式計算各類型分數的平均值 (<em>微觀</em> 平均會將所有實體合併計算； <em>宏觀</em> 平均則給予每種類型相同權重)。如果某種罕見實體類型對你的應用程式特別重要，你會選擇參考哪一種？

## ✍️ 範例筆記本：NER

可在以下筆記本繼續學習：

* [使用 TensorFlow 進行 NER](NER-TF.ipynb)
* [使用 PyTorch 和 Transformers 進行 NER](NER-PyTorch.ipynb) - 微調小型預訓練 transformer (DistilBERT) 在 CoNLL-2003 的子集中

對於 PyTorch 筆記本，請在與 TensorFlow 課程分開的環境中使用 Python 3.11 或 3.12。在此資料夾中，使用以下指令建立環境 `python -m venv .venv` (檢查 `python --version` 先)。請使用適用於你作業系統的指令安裝課程套件：

| 作業系統 | 安裝指令 |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS 或 Linux | `.venv/bin/python -m pip install -r requirements.txt` |

在 VS Code 或你現有的 Jupyter 安裝中開啟筆記本，並選取此 `.venv` 環境的核心。請將筆記本的工作目錄設為此課程資料夾。第一個筆記本儲存格亦會執行 `%pip install -r requirements.txt`；不會暗中安裝未指定版本的套件。首次下載套件、資料集和模型時需要連接互聯網。預設實驗會使用 2,000 個訓練句子進行 3 個 epoch 的訓練，並各使用 500 個句子作驗證和測試。

本課程將 NumPy 2 和 PyArrow 一併固定版本，因為目前的 PyArrow wheel 需要 NumPy 2。請勿在課程的 Gensim 環境中安裝這組套件，因為該環境需要 NumPy 1。

**完整執行，2026-12-12:** 在 Linux Docker 的 CPU 上，使用 Python 3.12.16、PyTorch 2.15.0、Transformers 5.26.0、Datasets 5.2.0、seqeval 1.2.2、NumPy 2.2.6 和 PyArrow 26.0.1，以預設設定執行了全部 17 個程式碼儲存格。筆記本耗時 630.29 秒 (約 10.5 分鐘)，使用兩個運算執行緒，容器限制為四個 CPU。驗證集實體精確率/召回率/F1 為 0.860/0.868/0.864；測試集實體 F1 為 0.829。驗證集 token 準確率為 97.7%，相比之下，永遠預測 `O`。這些是單次使用固定隨機種子執行的結果，並非保證分數或硬件基準測試。自訂句子範例仍將 `Eiffel Tower` 錯誤分類為組織。

在儲存庫根目錄執行以下指令，以執行解碼器回歸測試 `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **完整執行:** 同一環境中的四項測試全部通過，檢查了本課程的程式碼片段及筆記本是否符合 `seqeval`。如要完整重複執行筆記本，並產生已執行的副本及 JSON 報告，請使用 [筆記本測試工具](../../../etc/notebook-tests/README.md)；其執行相依項目與本課程的需求分開。原生 Windows、macOS 和 GPU 訓練 <strong>未執行</strong>: 此檢查僅使用 Linux Docker CPU。TensorFlow 筆記本和選做挑戰題的不同版本均未更改或重新執行。

**開放權重模型檢查，2026-12-12.** 模型和 tokenizer 均已載入 `distilbert/distilbert-base-cased` 版本 `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`，使用 safetensors 權重。 [發布者指定版本的模型卡](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) 和 [目前的 Transformers 文件](https://huggingface.co/docs/transformers/model_doc/distilbert) 均說明了 token 分類支援情況。發布者沒有提供棄用或停止支援日期，因此生命週期日期及未來六個月的可用性 <strong>未經驗證</strong>. 這是本機練習，並非對託管模型生命週期的認可。資料集亦固定在指定版本 `3a0c0677d3177b6122fceed3239dda7a5de6a514`；請先查看其 [資料集卡和授權條款](https://huggingface.co/datasets/tomaarsen/conll2003) 再作其他用途。

> **資料集.** `NER-TF.ipynb` 使用 Kaggle 上的 [用於命名實體識別的標註語料庫](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)進行訓練。該檔案 `ner_dataset.csv` 不在此儲存庫中：請從 Kaggle 下載，並在執行筆記本前將它放在筆記本旁邊。

## 總結

NER 模型是一種 **token 分類模型**, ，亦即它可用於執行 token 分類。這是 NLP 中非常常見的任務，有助於識別文字中的特定實體，包括地點、人名、日期等。

## 🚀 挑戰

完成下方連結的作業，訓練一個用於識別醫療術語的命名實體識別模型，然後嘗試在另一個資料集上使用它。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## 複習及自學

閱讀網誌文章 [遞歸神經網絡令人難以置信的有效性](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) 並跟隨該文章的延伸閱讀部分深入學習。

## [作業](lab/README.md)

在本課程的作業中，你需要訓練一個醫療實體識別模型。你可以先按照本課程所述訓練 LSTM 模型，然後再使用 BERT transformer 模型。請閱讀 [說明](lab/README.md) 以了解所有詳情。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->