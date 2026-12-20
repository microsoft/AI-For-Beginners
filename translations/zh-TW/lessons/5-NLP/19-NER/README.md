# 命名實體辨識

到目前為止，我們大多著重在一項 NLP 任務——分類。不過，神經網路也能完成其他 NLP 任務。其中一項任務是 **[命名實體辨識](https://wikipedia.org/wiki/Named-entity_recognition)** (NER)，也就是辨識文字中的特定實體，例如地點、人名、日期時間區間、化學式等等。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## NER 使用範例

假設你想開發一個自然語言聊天機器人，類似 Amazon Alexa 這類語音助理。智慧聊天機器人的運作方式是 <em>理解</em> 使用者想要什麼，也就是對輸入句子進行文字分類。這項分類的結果稱為 <strong>意圖</strong>, 它會決定聊天機器人應該做什麼。

<img alt="Bot NER" src="../../../../../translated_images/zh-TW/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> 圖片由作者提供

不過，使用者可能會在句子中提供一些參數。例如詢問天氣時，她可能會指定地點或日期。機器人應該能理解這些實體，並在執行動作前相應地填入參數欄位。這正是 NER 發揮作用之處。

> ✅ 另一個例子是 [分析醫學科學論文](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/)。我們要尋找的主要內容之一，是特定的醫學詞彙，例如疾病和醫療物質。少數疾病或許可以透過子字串搜尋擷取出來，但化合物和藥物名稱等較複雜的實體，則需要更複雜的方法。

## NER 作為詞元分類

NER 模型本質上是 <strong>詞元分類模型</strong>, 因為我們需要為每個輸入詞元判斷它是否屬於某個實體；如果是，還要判斷它屬於哪個實體類別。

請看以下論文標題：

<strong>三尖瓣逆流</strong> 和 <strong>碳酸鋰</strong> <strong>毒性</strong> 發生於新生兒。

其中的實體有：

* 三尖瓣逆流是一種疾病 (`DIS`)
* 碳酸鋰是一種化學物質 (`CHEM`)
* 毒性也是一種疾病 (`DIS`)

請注意，一個實體可能橫跨數個詞元。而且，如同這個例子，我們需要區分兩個連續的實體。因此，每種實體通常會使用兩個類別：一個用來標示實體的第一個詞元 (通常使用 `B-` 前綴表示，例如 <strong>b</strong>代表開頭)；另一個則用來標示實體的延續部分 (`I-`通常使用 <strong>i</strong>代表內部詞元)。我們也使用 `O` 作為類別，代表所有 <strong>其</strong>他詞元。這種詞元標記方式稱為 [BIO 標記](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (或 IOB 標記)。標記後，標題會如下所示：

詞元 | 標籤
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

### 讀取與寫入 BIO 標籤

這個 `B-` 前綴讓我們能區分相鄰、類型相同的兩個實體，因為新的 `B-` 標籤一律會開始一個新實體。來看一個通用範例，其中包含人物 (`PER`)、組織 (`ORG`) 和地點 (`LOC`) 實體：

詞元 | 標籤 | 說明
------|-----|--------
Angela | B-PER | 從這裡開始一個新的人物實體
Merkel | I-PER | ……並延續
visited | O | 不屬於任何實體
the | O |
United | B-ORG | 從這裡開始一個新的組織實體
Nations | I-ORG | ……並延續
in | O |
New | B-LOC | 從這裡開始一個新的地點實體
York | I-LOC | ……並延續
. | O |

將標籤還原成實體只需要一個簡單的迴圈：每遇到一個 `B-X`就開始一個新實體；每遇到一個相同類型的 `I-X` 就延伸該實體；遇到 `O` (或下一個實體時則結束該實體)。模型可能會產生孤立的 `I-X`：前面沒有該類型實體的內部標籤。和 `seqeval`預設的評估方式一樣，我們會將它視為新實體的開頭，即使實體類型有所變化也一樣：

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

對上表呼叫它會傳回 `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

對於 `["met", "Angela", "Merkel", "."]` 標籤 `O I-PER I-PER O`，解碼器會傳回 `[("PER", "Angela Merkel")]`。與黃金標籤 `O B-PER I-PER O`, `seqeval` 比較後，F1 = 1.0：傳回的實體與評分所用的實體相符。如果 `I-ORG` 接在後面 `I-PER`，它會開始一個組織實體，而非延續人物實體。

上述方案有時稱為 IOB2。你也可能會遇到 *IOB1* (其中 `B-` 只用來區分兩個相鄰且類型相同的實體) 以及 *BIOES* (它增加了 `E-` 來標示實體 <strong>結</strong>尾的詞元，以及 `S-` 來標示 <strong>單</strong>詞元實體)。概念都相同；只要確保訓練和評估時使用同一種方案即可。

由於我們需要建立詞元與類別的一對一對應關係，因此可以使用這張圖中的最右側 <strong>多對多</strong> 神經網路模型進行訓練：

![顯示常見循環神經網路模式的圖片。](../../../../../translated_images/zh-TW/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *圖片取自 [這篇部落格文章](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) ，作者是 [Andrej Karpathy](http://karpathy.github.io/)。NER 詞元分類模型對應到這張圖中最右側的網路架構.*

## 訓練 NER 模型

由於 NER 模型本質上是詞元分類模型，因此我們可以使用已熟悉的 RNN 來完成這項任務。在這個例子中，循環網路的每個區塊都會傳回一個標籤 ID。 [TensorFlow 筆記本](NER-TF.ipynb) 示範如何訓練 LSTM 來進行詞元分類。

### 微調預訓練 Transformer

LSTM 是不錯的起點，但實務上，多數現代 NER 系統會微調預訓練的 Transformer，例如 [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (請參閱 [前幾堂課](../18-Transformers/README.md))。預訓練模型已經對語言有相當程度的「認識」，因此只需相對少量的標記資料和適量訓練即可。做法如下：

1. 取一個預訓練模型，並在 <strong>每個</strong> 詞元的輸出向量上方 (使用 [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) 函式庫中的 `AutoModelForTokenClassification`)。輸出類別的數量為 `2 * (number of entity types) + 1`：一個 `B-` 以及每種實體類型各一個 `I-` 類別，另外再加上 `O`.
2. 將資料集轉換成帶有 BIO 標籤的詞語，並使用預訓練模型的分詞器進行分詞 (下一節會進一步介紹).
3. 使用一般的交叉熵損失進行訓練，並為每個詞元計算損失，學習率則設得較小 (約 `2e-5` 至 `5e-5`) ，訓練幾個 epoch。
4. 使用實體層級的指標評估模型 (如下所述) 在保留資料集上進行評估，並將模型用於自己的句子。

### 子詞詞元與標籤對齊

實務上有一個複雜之處：Transformer 模型處理的不是完整詞語，而是 <strong>子詞詞元</strong>: 罕見詞會被拆成數個部分，句子中也會加入 `[CLS]` 和 `[SEP]` 等特殊詞元。因此，詞元數量不再與詞語層級的標籤數量相符! 例如，通用的 BERT 分詞器會將單字 `Tricuspid` 拆成 `Tri`, `##cus` 和 `##pid` (，其中 `##` 前綴表示這是某個詞語的延續部分)，因此我們必須決定如何處理屬於該詞語的單一標籤 `B-DIS` 。

分詞器可以協助我們：它能指出每個詞元來自哪個原始詞語 (`word_ids()` 在 Hugging Face tokenizers)中。最常見的做法是：

* 將該詞語的標籤指定給 <strong>第一個</strong> 子詞詞元；
* 將特殊值 `-100` 指定給所有其他詞元 (（特殊詞元和延續部分）)。這是 PyTorch 交叉熵損失預設會忽略的值，因此這些位置不會納入訓練損失，評估時也會略過。

詞元 | 詞語 | 訓練時使用的標籤
------|------|------------------------
[CLS] | *(特殊)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(特殊)* | -100

另一種做法是為詞語的所有部分加上標籤，將 `B-DIS` 改為 `I-DIS` ，用於標記延續部分。無論選擇哪種方式，在預測時都要將第一個子詞的標籤視為整個詞語的標籤。 [範例筆記本](NER-PyTorch.ipynb) 示範如何在實務上實作這種對齊方式。

## 評估 NER 模型

我們要如何判斷 NER 模型的表現好不好？第一個想法是計算 <strong>詞元準確率</strong>: 也就是標籤正確的詞元百分比。可惜這個數字很容易造成誤導，因為在大多數文本中，絕大多數詞元都是 `O` (在常見的 CoNLL-2003 資料集中，這個比例超過 80%)。一個永遠輸出 `O` 的「模型」，即使一個實體都找不到，也能得到很高的準確率!

我們真正關心的是能否找出完整的 <strong>實體</strong>. 在 <strong>實體層級</strong> 的評估中，只有當預測實體的邊界 <em>和</em> 類型都與實際的 (黃金標註) 實體完全相符時，才算正確。接著我們可以計算：

* **真正例 (TP)**: 與黃金標註實體完全相符的預測實體；
* **偽陽性 (FP)**: 與任何黃金標註實體都不相符的預測實體；
* **偽陰性 (FN)**: 模型漏掉的黃金標註實體。

根據這些數值，我們可以計算 <strong>精確率</strong> = TP / (TP + FP) (找出的實體中有多少是正確的), <strong>召回率</strong> = TP / (TP + FN) (實際的實體中有多少被找出來)，以及 **F1**, ，也就是兩者的調和平均數：2 * 精確率 * 召回率 / (精確率 + 召回率).

來看看這些指標如何套用在一個短句上：

詞元 | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
黃金標註 | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
預測結果 | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

模型的 9 個詞元中有 7 個判斷正確 (78% 的詞元準確率)。黃金標註中的實體是 `Barack Obama` (PER), `Honolulu` (LOC) 和 `Hawaii` (LOC)。模型找出了 `Obama` (PER), `Honolulu` 和 `Hawaii`。只有最後兩個完全相符，因此 TP = 2、FP = 1 (`Obama`（邊界錯誤）)、FN = 1 (`Barack Obama`)，而精確率 = 召回率 = F1 = 2/3 ≈ 0.67。邊界只要稍有偏差就會被視為完全漏掉，因此實體層級的分數通常低於詞元準確率，也更能真實反映表現。

你不需要自行實作： [`seqeval`](https://github.com/chakki-works/seqeval) 函式庫會根據 BIO 標籤清單計算每種實體類型及整體的實體層級精確率、召回率和 F1：

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ 如果有多種實體類型，可以用不同方式計算各類型分數的平均值 (<em>微平均</em> 會將所有實體合併計算； <em>巨集平均</em> 則讓每種類型的權重相同)。如果某個罕見實體類型對你的應用程式特別重要，你會選擇哪一種？

## ✍️ 範例筆記本：NER

請透過以下筆記本繼續學習：

* [使用 TensorFlow 進行 NER](NER-TF.ipynb)
* [使用 PyTorch 和 Transformers 進行 NER](NER-PyTorch.ipynb) －微調小型預訓練 Transformer (DistilBERT) 於 CoNLL-2003 的子集上

PyTorch 筆記本請使用 Python 3.11 或 3.12，並與 TensorFlow 課程使用不同的環境。在此資料夾中，建立環境時 `python -m venv .venv` (請先檢查 `python --version` 先)。請使用適用於您作業系統的指令安裝課程套件：

| 作業系統 | 安裝指令 |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS 或 Linux | `.venv/bin/python -m pip install -r requirements.txt` |

在 VS Code 或您現有的 Jupyter 安裝中開啟筆記本，並選取此 `.venv` 環境的核心。請將筆記本的工作目錄設在此課程資料夾中。第一個筆記本儲存格也會執行 `%pip install -r requirements.txt`；不會安裝任何未明確指定版本的套件。首次下載套件、資料集和模型時需要網際網路連線。預設實驗會使用 2,000 個訓練句子訓練 3 個 epoch，並分別使用 500 個句子進行驗證和測試。

本課程將 NumPy 2 和 PyArrow 一起固定版本，因為目前的 PyArrow wheel 需要 NumPy 2。請勿將此套件組合安裝到課程的 Gensim 環境中，該環境需要 NumPy 1。

**EXECUTED-FULL，2026-12-12:** 在 Linux Docker 的 CPU 環境中，使用 Python 3.12.16、PyTorch 2.15.0、Transformers 5.26.0、Datasets 5.2.0、seqeval 1.2.2、NumPy 2.2.6 和 PyArrow 26.0.1，並採用預設設定執行了全部 17 個程式碼儲存格。筆記本執行時間為 630.29 秒 (約 10.5 分鐘)，使用兩個計算執行緒，且容器限制為四個 CPU。驗證集的實體精確率/召回率/F1 分數分別為 0.860/0.868/0.864；測試集的實體 F1 分數為 0.829。驗證集的 token 準確率為 97.7%，而總是預測 `O`。這些是使用固定亂數種子執行一次的結果，不保證能達到相同分數，也不是硬體效能基準。自訂句子的範例仍將 `Eiffel Tower` 誤判為組織。

在儲存庫根目錄中，執行下列解碼器回歸測試 `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** 在相同環境中，四項測試全數通過，並檢查了本課程的程式碼片段和筆記本是否符合 `seqeval`。若要使用已執行的副本和 JSON 報告重新執行整份筆記本，請使用 [筆記本測試工具](../../../etc/notebook-tests/README.md)；其執行相依套件與本課程的需求套件分開。尚未在原生 Windows、macOS 或 GPU 上進行訓練 **NOT RUN**: 這項檢查僅使用 Linux Docker CPU 執行。TensorFlow 筆記本和選用的挑戰變體皆未修改或重新執行。

**開放權重模型檢查，2026-12-12.** 模型和 tokenizer 均已載入 `distilbert/distilbert-base-cased` ，使用的修訂版本為 `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`，權重採用 safetensors 格式。 [發布者固定版本的模型卡](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) 和 [目前的 Transformers 文件](https://huggingface.co/docs/transformers/model_doc/distilbert) 說明了 token 分類的支援情形。發布者沒有提供棄用或停止維護的日期，因此生命週期日期及未來六個月的可用性 <strong>尚未驗證</strong>. 這是本機練習，並非對託管模型生命週期的核准。資料集也固定在修訂版本 `3a0c0677d3177b6122fceed3239dda7a5de6a514`；使用前請檢閱其 [資料集卡和授權條款](https://huggingface.co/datasets/tomaarsen/conll2003) 。

> **資料集.** `NER-TF.ipynb` 使用 Kaggle 上的 [命名實體辨識標註語料庫](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)進行訓練。該檔案 `ner_dataset.csv` 不在此儲存庫中：請從 Kaggle 下載，並在執行筆記本前將它放在筆記本旁邊。

## 結論

NER 模型是一種 **token 分類模型**, ，也就是說，它可用於執行 token 分類。這是 NLP 中非常常見的任務，有助於辨識文字中的特定實體，例如地點、姓名、日期等。

## 🚀 挑戰

完成下方連結的作業，訓練醫療術語命名實體辨識模型，接著試著在不同的資料集上使用它。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## 複習與自學

閱讀這篇部落格文章 [循環神經網路令人難以置信的成效](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) 並參閱該文章的延伸閱讀部分，進一步加深您的知識。

## [作業](lab/README.md)

在本課程的作業中，您需要訓練一個醫療實體辨識模型。您可以先按照本課程的說明訓練 LSTM 模型，再接著使用 BERT Transformer 模型。請閱讀 [操作說明](lab/README.md) 以取得所有詳細資訊。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->