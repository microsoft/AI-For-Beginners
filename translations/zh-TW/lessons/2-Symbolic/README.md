# 知識表示與專家系統

![符號式 AI 內容摘要](../../../../translated_images/zh-TW/ai-symbolic.715a30cb610411a6.webp)

> 筆記圖由 [Tomomi Imura 繪製](https://twitter.com/girlie_mac)

人工智慧的探索，源自於尋求知識，以便像人類一樣理解這個世界。但要如何做到呢？

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/3)

在 AI 發展初期，建立智慧系統的由上而下方法 (上一堂課中討論的) 相當流行。這個方法的構想是將人們的知識擷取出來，轉換成某種機器可讀的形式，再用它自動解決問題。此方法基於兩個重要概念：

* 知識表示
* 推理

## 知識表示

符號式 AI 中一個重要的概念是 <strong>知識</strong>. 區分知識與 <em>資訊</em> 或 <em>資料</em>. 例如，我們可以說書籍包含知識，因為人們可以研讀書籍並成為專家。然而，書籍實際包含的內容稱為 <em>資料</em>, 透過閱讀書籍，並將這些資料整合到我們的世界模型中，我們就能將資料轉化為知識。

> ✅ <strong>知識</strong> 是存在於我們腦中的事物，代表我們對世界的理解。它是透過主動的 <strong>學習</strong> 過程取得的，這個過程會將我們接收到的資訊片段整合到我們對世界的動態模型中。

大多數時候，我們不會嚴格定義知識，而是透過 [DIKW 金字塔](https://en.wikipedia.org/wiki/DIKW_pyramid)將它與其他相關概念連結起來。它包含以下概念：

* <strong>資料</strong> 是以實體媒介呈現的內容，例如書寫的文字或說出的話語。資料獨立於人類而存在，也可以在人與人之間傳遞。
* <strong>資訊</strong> 是我們在腦中對資料的詮釋。例如，當我們聽到「 *computer*, 」這個詞時，會對它是什麼有一些理解。
* <strong>知識</strong> 是整合到我們世界模型中的資訊。例如，一旦我們學會電腦是什麼，就會開始對它的運作方式、價格，以及用途有一些概念。這些相互關聯的概念所形成的網絡，就是我們的知識。
<em> <strong>智慧</strong> 是我們對世界理解的更高層次，代表 </em>後設知識*, ，例如對知識應如何、何時使用的一些概念。

<img src="../../../../translated_images/zh-TW/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*圖片 [取自 Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247)，作者 Longlivetheux 自行創作，CC BY-SA 4.0*

因此， <strong>知識表示</strong> 的問題在於，如何在電腦中以資料形式有效表示知識，讓電腦能自動使用這些知識。這可以看成一個光譜：

![知識表示光譜](../../../../translated_images/zh-TW/knowledge-spectrum.b60df631852c0217.webp)

> 圖片由 [Dmitry Soshnikov 提供](http://soshnikov.com)

* 左側是非常簡單、電腦能有效使用的知識表示類型。最簡單的是演算法式表示法，也就是用電腦程式表示知識。然而，這並不是表示知識的最佳方式，因為它缺乏彈性。我們腦中的知識往往不是演算法式的。
* 右側則是自然語言文字等表示法。它的表達能力最強，但無法用於自動推理。

> ✅ 花一分鐘想想，你在腦中如何表示知識，又如何將它轉換成筆記。是否有某種特定格式能幫助你記憶？

## 電腦知識表示法的分類

我們可以將不同的電腦知識表示方法分成以下幾類：

* <strong>網絡表示法</strong> 以我們腦中存在相互關聯的概念網絡為基礎。我們可以試著在電腦中以圖形重現相同的網絡，也就是所謂的 <strong>語意網絡</strong>.

1. **物件－屬性－值三元組** 或 **屬性－值配對**. 由於圖形可以在電腦中表示為節點與邊的清單，因此我們可以用三元組清單表示語意網絡，其中包含物件、屬性和值。例如，我們可以建立以下關於程式語言的三元組：

物件 | 屬性 | 值
-------|-----------|------
Python | 是 | 動態型別語言
Python | 發明者 | Guido van Rossum
Python | 區塊語法 | 縮排
動態型別語言 | 關聯 | 執行階段的型別和值

> ✅ 想想三元組如何用來表示其他類型的知識。

2. <strong>階層式表示法</strong> 強調我們經常在腦中建立物件階層。例如，我們知道金絲雀是一種鳥，而所有鳥都有翅膀。我們也大致知道金絲雀通常是什麼顏色，以及牠們的飛行速度。

   - <strong>框架表示法</strong> 是將每個物件或物件類別表示為一個 <strong>框架</strong> 其中包含 <strong>槽位</strong>. 槽位可以有可能的預設值、值限制，或是可呼叫以取得槽位值的儲存程序。所有框架會形成一個階層，類似於物件導向程式語言中的物件階層。
   - <strong>情境</strong> 是一種特殊的框架，用來表示可能隨時間展開的複雜情況。

**Python**

槽位 | 值 | 預設值 | 範圍 |
-----|-------|---------------|----------|
名稱 | Python | | |
是……的一種 | 動態型別語言 | | |
變數命名方式 | | 駝峰式命名法 | |
程式長度 | | | 5-5000 行 |
區塊語法 | 縮排 | | |

3. <strong>程序式表示法</strong> 以可在特定條件發生時執行的一系列動作來表示知識。
   - 產生式規則是可讓我們推導結論的 if-then 陳述式。例如，一條玩具規則可能會說： <strong>如果</strong> 某種動物有羽毛 <strong>那麼</strong> 就將牠分類為鳥類。真實世界的規則通常有例外，因此系統採用這些規則前，專家必須先檢視。
   - 演算法也可視為另一種程序式表示法，不過幾乎不會直接用於知識型系統。

4. <strong>邏輯</strong> 最初由 Aristotle 提出，作為表示人類普遍知識的方法。
   - 謂詞邏輯作為數學理論過於豐富，無法計算，因此通常會使用其中的某個子集，例如 Prolog 使用的 Horn 子句。
   - 描述邏輯是一系列邏輯系統，用來表示並推理物件階層，以及像是 <em>語意網</em>.

## 專家系統

符號式 AI 早期的成功案例之一，是所謂的 <strong>專家系統</strong> ——這類電腦系統的設計目標，是在某個範圍有限的問題領域中扮演專家。它們以 <strong>知識庫</strong> 為基礎，知識從一位或多位人類專家身上擷取而來，並且包含一個 <strong>推論引擎</strong> 用來在知識庫之上進行推理。

![人類架構](../../../../translated_images/zh-TW/arch-human.5d4d35f1bba3ab1c.webp) | ![知識型系統](../../../../translated_images/zh-TW/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
人類神經系統的簡化結構 | 知識型系統的架構

專家系統的建構方式類似人類的推理系統，其中包含 <strong>短期記憶</strong> 和 <strong>長期記憶</strong>. 同樣地，在知識型系統中，我們會區分以下元件：

<em> <strong>問題記憶</strong>: 包含目前正在解決之問題的相關知識，例如病患的體溫或血壓、是否發炎等。這類知識也稱為 <strong>靜態知識</strong>, 因為它呈現我們目前對問題所知內容的快照，也就是所謂的 </em>問題狀態*.
* <strong>知識庫</strong>: 表示問題領域的長期知識。這些知識由人類專家手動擷取，不會因諮詢次數而改變。由於它能讓我們從一個問題狀態前往另一個問題狀態，因此也稱為 <strong>動態知識</strong>.
* <strong>推論引擎</strong>: 負責協調整個問題狀態空間的搜尋流程，並在必要時向使用者提問。它也負責找出適用於各個狀態的正確規則。

舉例來說，以下是根據動物的身體特徵判斷其種類的專家系統：

![AND-OR 樹](../../../../translated_images/zh-TW/AND-OR-Tree.5592d2c70187f283.webp)

> 圖片由 [Dmitry Soshnikov 提供](http://soshnikov.com)

這張圖稱為 **AND-OR 樹**, 它是產生式規則集合的圖形表示法。在開始向專家擷取知識時，繪製樹狀圖很有用。若要在電腦中表示知識，使用規則會更方便：

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

你會注意到，每條規則左側的條件和動作，本質上都是物件－屬性－值 (OAV) 三元組。 <strong>工作記憶</strong> 包含一組 OAV 三元組，對應於目前正在解決的問題。 <strong>規則引擎</strong> 會尋找條件已成立的規則並加以套用，將另一個三元組加入工作記憶中。

> ✅ 試著針對你喜歡的主題，繪製自己的 AND-OR 樹!

### 正向與反向推論

上述流程稱為 <strong>正向推論</strong>. 它從工作記憶中可用的一些問題初始資料開始，接著執行以下推理迴圈：

1. 如果工作記憶中已有目標屬性，就停止並提供結果
2. 找出目前所有條件都成立的規則，取得 <strong>衝突集合</strong> 。
3. 執行 <strong>衝突解決</strong> ——選出一條要在此步驟執行的規則。衝突解決策略有多種：
   - 選擇知識庫中第一條適用的規則
   - 隨機選擇一條規則
   - 選擇一條 <em>較具體的</em> 規則，也就是符合「左側」最多條件的規則 (LHS)
4. 套用所選規則，並將新知識加入問題狀態
5. 從步驟 1 重複執行。

然而，在某些情況下，我們可能想從對問題一無所知的狀態開始，並提出有助於得出結論的問題。例如，進行醫療診斷時，我們通常不會在開始診斷病患前就先做完所有醫學檢查，而是希望在需要做出判斷時才進行檢查。

這個流程可以用 <strong>反向推論</strong>. 來建模。它由 <strong>目標</strong> 驅動，也就是我們想要找出的屬性值：

1. 選出所有能得出目標值的規則 (也就是目標位於 RHS 的規則 (「右側」)) ——形成一個衝突集合
1. 如果此屬性沒有任何規則，或有規則指出應向使用者詢問此值，就向使用者詢問；否則：
1. 使用衝突解決策略選出一條規則，並將其作為 <em>假設</em> ——我們會嘗試證明它
1. 針對規則 LHS 中的所有屬性，遞迴地重複此流程，並嘗試將它們證明為目標
1. 如果流程在任何時點失敗，就在步驟 3 使用另一條規則。

> ✅ 在哪些情況下，正向推論較合適？反向推論又適用於哪些情況？

### 實作專家系統

專家系統可以使用不同工具實作：

* 直接用某種高階程式語言進行程式設計。這不是最理想的做法，因為知識型系統的主要優勢在於知識與推論彼此分離，而且理論上問題領域的專家應該能在不了解推論流程細節的情況下撰寫規則
* 使用 <strong>專家系統外殼</strong>, 也就是專門設計來使用某種知識表示語言填入知識的系統。

## ✍️ 練習：動物推論

請參閱 [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) 其中有實作正向與反向推論專家系統的範例。

> <strong>注意</strong>: 這個範例相當簡單，只是讓你了解專家系統的樣貌。開始建立這類系統後，你會發現只有在規則數量達到一定程度（約 200 條以上）時，系統才會展現某種 <em>智慧</em> 行為。到了某個階段，規則會變得太複雜，難以全部記在腦中，這時你可能會開始好奇系統為何會做出某些決定。然而，知識型系統的重要特性是，你永遠都能 <em>解釋</em> 任何決策的確切產生過程。

## 本體與語意網

20 世紀末曾有一項倡議，主張使用知識表示法為網際網路資源加上註解，以便找到符合非常具體查詢條件的資源。這項倡議稱為 <strong>語意網</strong>, 並以幾個概念為基礎：

- 一種特殊的知識表示法，以 **[描述邏輯](https://en.wikipedia.org/wiki/Description_logic)** (（DL）)為基礎。它類似框架知識表示法，會建立具有屬性的物件階層，但也具備形式化的邏輯語意與推論。描述邏輯有一整個系統家族，在表達能力與推論的演算法複雜度之間取得平衡。
- 分散式知識表示法，其中所有概念都以稱為 IRI 的全域識別碼表示，因此能建立橫跨網際網路的知識階層。
- 一組用於知識描述的標準：RDF (資源描述架構)、RDFS (RDF Schema)和 OWL (網路本體語言)。RDF 可用數種文字格式撰寫，例如 Turtle 和 RDF/XML，因此它不限於 XML。

語意網的核心概念之一是 <strong>本體</strong>. 它是使用某種形式化知識表示法，對問題領域所做的明確規格描述。最簡單的本體可以只是問題領域中物件的階層架構，但更複雜的本體會包含可用於推論的規則。

RDF 將每項事實儲存為一個 <strong>三元組</strong>: 主詞、述詞、物件。主詞和述詞通常以 IRI 識別，其外觀類似網址。物件可以是 IRI，也可以是純值，例如日期。例如，以下示意三元組提供了建立日期和建立者：

<img src="../../../../translated_images/zh-TW/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ 此 `example.com` 建立日期識別碼僅供示意，並非標準化詞彙。建立者識別碼則是取自 Dublin Core 詞彙的詞彙。

RDF 三元組與本課稍早提到的物件－屬性－值三元組相似，只是名稱不同。RDF 主詞扮演稍早所述物件的角色，述詞扮演屬性的角色，而 RDF 物件則扮演值的角色。

在較複雜的情況下，如果我們想要定義建立者清單，可以使用 RDF 中定義的一些資料結構。

<img src="../../../../translated_images/zh-TW/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> 上方圖表由 [Dmitry Soshnikov](http://soshnikov.com)

語意網的發展在某種程度上因搜尋引擎和自然語言處理技術的成功而減緩，這些技術能從文字中擷取結構化資料。然而，在某些領域，維護本體和知識庫的工作仍相當重要。以下是一些值得一提的專案：

<em> [WikiData](https://wikidata.org/) 是與 Wikipedia 相關聯、可供機器讀取的知識庫集合。大多數資料是從 Wikipedia 擷取而來的 </em>資訊框*, 是 Wikipedia 頁面中的結構化內容片段。你可以 [查詢](https://query.wikidata.org/) wikidata，使用語意網專用的查詢語言 SPARQL。以下範例查詢會顯示人類最常見的眼睛顏色：

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) 是另一項與 WikiData 類似的計畫。

> ✅ 如果你想嘗試建立自己的本體，或開啟既有本體，有一款很棒的視覺化本體編輯器，名為 [Protégé](https://protege.stanford.edu/)。下載使用，或在線上使用。

<img src="../../../../translated_images/zh-TW/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web Protégé 編輯器中開啟了 Romanov Family 本體。螢幕截圖由 Dmitry Soshnikov 提供*

## ✍️ 練習：家族本體


請參閱 [家族本體筆記本](FamilyOntology.ipynb) 以了解如何運用語意網技術推理家族關係。我們將採用以常見 GEDCOM 格式表示的家族樹，以及家族關係本體，為一組指定的人建立所有家族關係的圖。

## Microsoft Concept Graph

大多數情況下，本體都是經過仔細人工建立的。不過，也可以從非結構化資料中 <strong>挖掘</strong> 本體，例如從自然語言文字中挖掘。

Microsoft Research 曾進行一項這類嘗試，並推出了 [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (Probase 研究專案).

這是一個大型集合，其中的實體依照 `is-a` 繼承關係分組。它能回答「Microsoft 是什麼？」這類問題；答案可能是「以 0.87 的機率為一家公司，以 0.75 的機率為一個品牌」。

原始專案也發布了可供下載的實體配對文字檔。以下練習使用 ConceptNet，而非原始的 Microsoft Concept Graph API。

## ✍️ 練習：概念圖

試試 [概念圖筆記本](MSConceptGraph.ipynb) 探索 ConceptNet 關係如何協助將新聞文章分成幾個類別。

## 結論

如今，AI 常被視為 <em>機器學習</em> 或 <em>神經網路</em>. 的同義詞。然而，人類也會進行明確推理，而這是目前神經網路尚未處理的能力。在實際專案中，明確推理仍用於執行需要提供解釋，或能以受控方式修改系統行為的任務。

## 🚀 挑戰

本課相關的家族本體筆記本提供了嘗試其他家族關係的機會。試著找出家族樹中人物之間的新關聯。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## 複習與自學

上網研究人類曾嘗試量化和編碼知識的領域。看看布魯姆分類法，並回顧歷史，了解人類如何試圖理解世界。探索 Linnaeus 建立生物分類法的工作，並觀察 Dmitri Mendeleev 如何建立描述和分類化學元素的方法。你還能找到哪些有趣的例子？

<strong>作業</strong>: [建立本體](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->