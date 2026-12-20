# 命名實體識別

到目前為止，我們主要集中探討一項 NLP 任務——分類。不過，神經網絡亦能完成其他 NLP 任務。其中一項任務是 **[命名實體識別](https://wikipedia.org/wiki/Named-entity_recognition)** (NER)，即識別文本中的特定實體，例如地點、人名、日期時間區間、化學式等。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## NER 的使用示例

假設你想開發一個自然語言聊天機械人，類似 Amazon Alexa 等語音助理。智能聊天機械人的運作方式是先 <em>理解</em> 使用者想要甚麼，方法是對輸入句子進行文本分類。這種分類的結果稱為 <strong>意圖</strong>, 它會決定聊天機械人應該做甚麼。

<img alt="Bot NER" src="../../../../../translated_images/zh-MO/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> 圖片由作者提供

不過，使用者可能會在句子中提供一些參數。例如，詢問天氣時，她可能會指定地點或日期。聊天機械人應能理解這些實體，並在執行操作前相應填入參數欄位。這正是 NER 的用途。

> ✅ 另一個例子是 [分析醫學科學論文](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/)。我們需要尋找的主要內容之一，是疾病和醫療物質等特定醫學術語。雖然少數疾病或許可以透過子字串搜尋提取，但化合物和藥物名稱等較複雜的實體則需要更複雜的方法。

## NER 作為 Token 分類

NER 模型本質上是 **Token 分類模型**, 因為我們需要判斷每個輸入 Token 是否屬於某個實體；如果屬於，還要判斷它屬於哪個實體類別。

考慮以下論文標題：

<strong>三尖瓣反流</strong> 及 <strong>碳酸鋰</strong> <strong>毒性</strong> 見於一名新生嬰兒。

這裏的實體包括：

* 三尖瓣反流是一種疾病 (`DIS`)
* 碳酸鋰是一種化學物質 (`CHEM`)
* 毒性也是一種疾病 (`DIS`)

請注意，一個實體可以跨越數個 Token。而且，像這個例子一樣，我們需要區分兩個相連的實體。因此，每種實體通常會使用兩個類別——一個標示實體的第一個 Token (通常會使用 `B-` 前綴，例如 <strong>b</strong>表示開始)，另一個則標示實體的延續部分 (`I-`，例如 <strong>i</strong>表示內部 Token)。我們亦會使用 `O` 作為代表所有 <strong>其</strong>他 Token 的類別。這種 Token 標註稱為 [BIO 標註](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (或 IOB)。標註後，標題會如下所示：

Token | 標籤
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### 讀取及撰寫 BIO 標籤

這個 `B-` 前綴讓我們可以區分兩個相鄰且類型相同的實體，因為每個新的 `B-` 標籤都會開始一個新實體。以下以人物 (`PER`)、組織 (`ORG`) 和地點 (`LOC`) 實體為例，看看通用情況：

Token | 標籤 | 備註
------|-----|--------
Angela | B-PER | 一個新的人物實體由此開始
Merkel | I-PER | ……並在此延續
visited | O | 不屬於任何實體
the | O |
United | B-ORG | 一個新的組織實體由此開始
Nations | I-ORG | ……並在此延續
in | O |
New | B-LOC | 一個新的地點實體由此開始
York | I-LOC | ……並在此延續
. | O |

要從標籤還原實體，只需執行一個簡單的循環：每遇到一個 `B-X`，就開始一個新實體；每遇到一個相同類型的 `I-X` ，就延伸該實體；遇到 `O` (或下一個實體時，則結束該實體)。模型可能會產生孤立的 `I-X`：前面沒有該類型實體的內部標籤。與 `seqeval`的預設評估方式一樣，我們會將它視為新實體的開始，即使實體類型有所改變：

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

對於 `["met", "Angela", "Merkel", "."]` 及這些標籤 `O I-PER I-PER O`，解碼器會傳回 `[("PER", "Angela Merkel")]`。與黃金標籤 `O B-PER I-PER O`, `seqeval` 相比，F1 = 1.0：傳回的實體與評分所用的實體相符。如果 `I-ORG` 緊接其後 `I-PER`，它會開始一個組織實體，而不是延續人物實體。

上述方案有時稱為 IOB2。你亦可能會遇到 *IOB1* (，其中 `B-` 只用來分隔兩個相鄰且類型相同的實體) ，以及 *BIOES* (，它會加入 `E-` 來標示實體 <strong>結</strong>束，以及加入 `S-` 來標示 <strong>單一</strong>Token 實體)。概念相同；只需確保訓練和評估時使用同一套方案。

由於我們需要在 Token 與類別之間建立一對一的對應關係，因此可以根據這張圖，訓練一個最右側的 <strong>多對多</strong> 神經網絡模型：

![展示常見循環神經網絡模式的圖片。](../../../../../translated_images/zh-MO/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *圖片取自 [這篇網誌文章](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) ，作者是 [Andrej Karpathy](http://karpathy.github.io/)。NER Token 分類模型對應於圖中最右側的網絡架構.*

## 訓練 NER 模型

由於 NER 模型本質上是 Token 分類模型，因此我們可以使用已熟悉的 RNN 來完成這項任務。在這種情況下，循環網絡的每個區塊都會傳回一個標籤 ID。 [TensorFlow 筆記簿](NER-TF.ipynb) 示範如何訓練 LSTM 來進行 Token 分類。

### 微調預先訓練的 Transformer

LSTM 是不錯的起點，但實際上，大多數現代 NER 系統都會微調預先訓練的 Transformer，例如 [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (（請參閱 [之前的課程](../18-Transformers/README.md))）。預先訓練的模型已經對語言有不少「認識」，因此只需相對少量的已標註資料和適量的訓練即可。步驟如下：

1. 取用一個預先訓練的模型，並在 <strong>每個</strong> Token 的輸出向量上方加上一個小型分類層 (；在 [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) 程式庫中，這就是 `AutoModelForTokenClassification`)。輸出類別數量為 `2 * (number of entity types) + 1`：一個 `B-` ，每種實體類型各有一個 `I-` 類別，此外還有 `O`.
2. 將資料集轉換成帶有 BIO 標籤的詞語，並使用預先訓練模型的 Tokenizer 將其 Token 化 (下一節會有更多介紹).
3. 使用常見的交叉熵損失進行訓練，並為每個 Token 計算損失；學習率要設得較低 (約為 `2e-5` 至 `5e-5`) ，訓練數個 epoch。
4. 使用實體層級指標評估模型 (見下文) 在保留集上進行評估，然後在自己的句子上執行模型。

### 子詞 Token 與標籤對齊

實際操作時有一個複雜之處。Transformer 模型處理的不是完整詞語，而是 **子詞 Token**: ；罕見詞會被拆分成多個部分，而 `[CLS]` 和 `[SEP]` 等特殊 Token 亦會加入句子。因此，Token 數量不再與詞語層級的標籤數量相符! 例如，通用 BERT Tokenizer 會將單詞 `Tricuspid` 拆分為 `Tri`, `##cus` 和 `##pid` (； `##` 前綴表示詞語仍在延續)，因此我們必須決定如何處理屬於該詞語的單一標籤 `B-DIS` 。

Tokenizer 可以協助我們：它能指出每個 Token 來自哪個原始詞語 (`word_ids()` 在 Hugging Face tokenizers 中)。最常見的策略是：

* 將詞語的標籤指定給 <strong>第一個</strong> 子詞 Token；
* 將特殊值 `-100` 指定給所有其他 Token (（包括特殊 Token 和延續部分）)。這是 PyTorch 交叉熵損失預設會忽略的值，因此這些位置不會計入訓練損失，評估時亦會略過。

Token | 詞語 | 訓練時使用的標籤
------|------|------------------------
[CLS] | *(特殊)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(特殊)* | -100

另一個做法是標註詞語的所有部分，將 `B-DIS` 改為 `I-DIS` 以標註延續部分。無論選擇哪種做法，預測時都要將第一個子詞的標籤視為整個詞語的標籤。 [示例筆記簿](NER-PyTorch.ipynb) 示範如何在實際操作中實作這種對齊方式。

## 評估 NER 模型

如何判斷 NER 模型的表現好不好？第一個想法是計算 **Token 準確率**: ，即標籤正確的 Token 百分比。可惜，這個數字非常容易令人誤解，因為在大多數文本中，絕大部分 Token 都是 `O` (在常用的 CoNLL-2003 資料集中，這個比例超過 80%)。一個總是輸出 `O` 的「模型」即使一個實體也找不到，準確率仍會很高!

我們真正關心的是能否找到完整的 <strong>實體</strong>. 。在 <strong>實體層級</strong> 評估中，只有當預測實體的兩個邊界 <em>及</em> 類型都與實際的 (標準) 實體完全相符，才會被視為正確。接著便可以計算：

* **真正例 (TP)**: 與標準實體完全相符的預測實體；
* **假正例 (FP)**: 與任何標準實體都不相符的預測實體；
* **假負例 (FN)**: 模型漏掉的標準實體。

根據這些數值，我們可計算 <strong>精確率</strong> = TP / (TP + FP) (即找到的實體中有多少正確), <strong>召回率</strong> = TP / (TP + FN) (即實際實體中有多少被找到)，以及 **F1**, ，它是兩者的調和平均數：2 * 精確率 * × 召回率 / (精確率 + 召回率).

讓我們看看這些指標如何應用於一個短句：

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
標準標籤 | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
預測標籤 | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

模型的 9 個 Token 中有 7 個判斷正確 (78% Token 準確率)。標準實體為 `Barack Obama` (PER), `Honolulu` (LOC) 及 `Hawaii` (LOC)。模型找到的實體為 `Obama` (PER), `Honolulu` 及 `Hawaii`。只有最後兩個完全相符，因此 TP = 2、FP = 1 (`Obama`（邊界錯誤）)、FN = 1 (`Barack Obama`)，而精確率 = 召回率 = F1 = 2/3 ≈ 0.67。邊界稍有錯誤，就會被視為完全漏掉；這就是實體層級分數通常低於 Token 準確率的原因，而且實體層級分數更能如實反映表現。

你不必自行實作： [`seqeval`](https://github.com/chakki-works/seqeval) 程式庫可以根據 BIO 標籤清單計算各實體類型及整體的實體層級精確率、召回率和 F1：

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ 如果有多種實體類型，可以用不同方式計算各類型分數的平均值 (<em>微觀</em> 平均會將所有實體合併計算； <em>宏觀</em> 平均則會讓每種類型佔相同比重)。如果某種罕見實體類型對你的應用特別重要，你會採用哪一種？

## ✍️ 示例筆記簿：NER

請繼續使用以下筆記簿學習：

* [使用 TensorFlow 進行 NER](NER-TF.ipynb)
* [使用 PyTorch 和 Transformers 進行命名實體識別](NER-PyTorch.ipynb) — 微調小型預訓練 Transformer (DistilBERT) 在 CoNLL-2003 子集上

對於 PyTorch 筆記本，請在獨立於 TensorFlow 課程的環境中使用 Python 3.11 或 3.12。在此資料夾中，建立環境後，請先 `python -m venv .venv` (檢查 `python --version` 是否正常)。使用適用於你作業系統的指令安裝課程所需套件：

| 作業系統 | 安裝指令 |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS 或 Linux | `.venv/bin/python -m pip install -r requirements.txt` |

在 VS Code 或你現有的 Jupyter 安裝中開啟筆記本，並選取此 `.venv` 環境的核心。請將筆記本的工作目錄設為此課程資料夾。筆記本的第一個儲存格亦會執行 `%pip install -r requirements.txt`；不會暗中安裝未鎖定版本的套件。首次下載套件、資料集及模型時需要連線至互聯網。預設實驗使用 2,000 句訓練資料訓練 3 個 epoch，並分別使用 500 句作驗證和測試。

本課程將 NumPy 2 和 PyArrow 一併鎖定版本，因為目前的 PyArrow wheel 需要 NumPy 2。請勿在課程的 Gensim 環境中安裝這組套件，該環境需要 NumPy 1。

**EXECUTED-FULL，2026-12-12:** 在 Linux Docker 的 CPU 環境中，使用 Python 3.12.16、PyTorch 2.15.0、Transformers 5.26.0、Datasets 5.2.0、seqeval 1.2.2、NumPy 2.2.6 和 PyArrow 26.0.1，按預設設定執行了全部 17 個程式碼儲存格。筆記本共耗時 630.29 秒 (約 10.5 分鐘)，使用兩個運算執行緒，並限制容器使用四個 CPU。驗證集實體精確率為/召回率/F1 分數分別為 0.860/0.868/和 0.864；測試集實體 F1 分數為 0.829。驗證集 token 準確率為 97.7%，而總是預測 `O`的準確率為 83.6%。這些是一次設定了隨機種子的執行結果，並非保證分數或硬件基準測試結果。自訂句子的範例仍將 `Eiffel Tower` 誤分類為一個組織。

在程式碼庫根目錄中，使用以下指令執行解碼器回歸測試 `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** 四項測試均在相同環境中通過，並同時檢查了本課程的程式碼片段和筆記本是否符合 `seqeval`。如要重新執行整本筆記本並產生已執行版本和 JSON 報告，請使用 [筆記本測試工具](../../../etc/notebook-tests/README.md)；其執行所需的依賴套件與本課程的需求套件分開。尚未在原生 Windows、macOS 或 GPU 環境中執行訓練 **NOT RUN**: 此檢查只使用了 Linux Docker CPU 環境。TensorFlow 筆記本和可選的挑戰變體均未修改或重新執行。

**開放權重模型檢查，2026-12-12.** 模型和 tokenizer 均可載入 `distilbert/distilbert-base-cased` 版本修訂 `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`，並使用 safetensors 權重。 [發佈者指定版本的模型卡](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) 和 [目前的 Transformers 文件](https://huggingface.co/docs/transformers/model_doc/distilbert) 均說明支援 token 分類。發佈者沒有提供棄用或停止支援的日期，因此生命週期日期及未來六個月的可用性均 <strong>未經驗證</strong>. 這是本機練習，並非對託管模型生命週期的認可。資料集亦已鎖定至版本修訂 `3a0c0677d3177b6122fceed3239dda7a5de6a514`；使用前請查閱其 [資料集卡和授權條款](https://huggingface.co/datasets/tomaarsen/conll2003) 。

> **資料集.** `NER-TF.ipynb` 使用 Kaggle 的 [命名實體識別標註語料庫](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)進行訓練。檔案 `ner_dataset.csv` 不在此程式碼庫中：請從 Kaggle 下載，並在執行前將其放在筆記本旁邊。

## 結論

NER 模型是一種 **token 分類模型**, ，即可以用來執行 token 分類。這是 NLP 中非常常見的任務，有助於辨識文字中的特定實體，包括地點、姓名、日期等。

## 🚀 挑戰

完成下方連結的作業，訓練一個用於識別醫學術語的命名實體識別模型，然後嘗試在另一個資料集上使用它。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## 複習與自學

閱讀這篇網誌 [循環神經網絡的驚人效用](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) 並跟隨該文章「延伸閱讀」部分的內容，深入學習。

## [作業](lab/README.md)

在本課程的作業中，你需要訓練一個醫學實體識別模型。你可以先按照本課程所述訓練 LSTM 模型，然後再嘗試使用 BERT Transformer 模型。請閱讀 [指示](lab/README.md) 以了解所有詳情。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->