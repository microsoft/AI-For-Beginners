# 知識表示與專家系統

![符號式 AI 內容摘要](../../../../translated_images/zh-HK/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote 由 [Tomomi Imura 繪製](https://twitter.com/girlie_mac)

人工智能的追求建基於對知識的探索，目的是像人類一樣理解世界。但要怎樣才能做到呢？

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/3)

在 AI 發展初期，建立智能系統的由上而下方法 (上一課提及的) 曾經相當流行。這個方法的構想，是把人們的知識抽取出來，轉換成某種機器可讀的形式，然後利用它自動解決問題。這個方法建基於兩個重要概念：

* 知識表示
* 推理

## 知識表示

符號式 AI 的其中一個重要概念是 <strong>知識</strong>. 我們需要把知識跟 <em>資訊</em> 或 <em>資料</em>. 區分開來。例如，我們可以說書本載有知識，因為我們可以研讀書本，成為專家。然而，書本載有的內容實際上稱為 <em>資料</em>, 而透過閱讀書本，並把這些資料融入我們的世界模型，我們便會把資料轉化為知識。

> ✅ <strong>知識</strong> 是存在於我們腦海中、代表我們對世界理解的事物。它透過主動的 <strong>學習</strong> 過程取得；這個過程會把我們接收到的資訊融入我們對世界的現有模型中。

我們通常不會嚴格定義知識，而是透過 [DIKW 金字塔](https://en.wikipedia.org/wiki/DIKW_pyramid)把它與其他相關概念聯繫起來。當中包含以下概念：

* <strong>資料</strong> 是以實體媒介呈現的內容，例如書面文字或口語。資料獨立於人類而存在，亦可以在人與人之間傳遞。
* <strong>資訊</strong> 是我們在腦海中對資料作出的詮釋。例如，當我們聽到 *computer*, 這個字時，便會對它是甚麼有所理解。
* <strong>知識</strong> 是融入我們世界模型的資訊。例如，當我們學會甚麼是電腦後，便會開始對它的運作方式、價格，以及用途有一些概念。這些互相關聯的概念組成我們的知識。
<em> <strong>智慧</strong> 是我們對世界理解的另一個層次，代表 </em>後設知識*, 例如，對何時以及如何運用知識有所認識。

<img src="../../../../translated_images/zh-HK/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*圖片 [取自 Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247)，作者 Longlivetheux 自行創作，CC BY-SA 4.0*

因此， <strong>知識表示</strong> 的問題在於，如何找出有效的方法，以資料形式把知識表示在電腦內，讓電腦可以自動運用。這可以看成一個光譜：

![知識表示光譜](../../../../translated_images/zh-HK/knowledge-spectrum.b60df631852c0217.webp)

> 圖片由 [Dmitry Soshnikov 提供](http://soshnikov.com)

* 左邊是非常簡單、可供電腦有效運用的知識表示方式。最簡單的是演算法式表示，即以電腦程式表示知識。然而，這並不是表示知識的最佳方式，因為它缺乏彈性。我們腦海中的知識往往不是演算法式的。
* 右邊則有自然語言文字等表示方式。這種方式最強大，但無法用於自動推理。

> ✅ 花一分鐘想想，你如何在腦海中表示知識，並把它轉化為筆記。是否有某種格式特別適合你，有助記憶？

## 電腦知識表示方式的分類

我們可以把不同的電腦知識表示方法分為以下幾類：

* <strong>網絡表示</strong> 建基於一個事實：我們腦海中有一個互相關聯概念組成的網絡。我們可以嘗試在電腦中以圖表重現相同的網絡，這種圖表稱為 <strong>語義網絡</strong>.

1. **物件－屬性－值三元組** 或 **屬性－值對**. 由於圖表可以在電腦中表示為節點和邊的清單，我們可以用包含物件、屬性和值的三元組清單來表示語義網絡。例如，我們可以建立以下關於程式語言的三元組：

物件 | 屬性 | 值
-------|-----------|------
Python | 是 | 動態型別語言
Python | 發明者 | Guido van Rossum
Python | 區塊語法 | 縮排
動態型別語言 | 把 | 型別與值在執行時期關聯起來

> ✅ 想想三元組可以如何用來表示其他類型的知識。

2. <strong>階層式表示</strong> 強調我們經常在腦海中建立物件階層。例如，我們知道金絲雀是鳥類，而所有鳥類都有翅膀。我們亦大概知道金絲雀通常是甚麼顏色，以及牠們的飛行速度。

   - <strong>框架表示法</strong> 透過把每個物件或物件類別表示為一個 <strong>框架</strong> 來表示知識，框架內包含 <strong>槽位</strong>. 槽位可以有預設值、值限制，或可呼叫以取得槽位值的預存程序。所有框架都會構成階層，與物件導向程式語言中的物件階層相似。
   - <strong>情境</strong> 是一種特殊的框架，用來表示會隨時間展開的複雜情況。

**Python**

槽位 | 值 | 預設值 | 範圍 |
-----|-------|---------------|----------|
名稱 | Python | | |
是一種 | 動態型別語言 | | |
變數命名方式 | | 駝峰式命名法 | |
程式長度 | | | 5-5000 行 |
區塊語法 | 縮排 | | |

3. <strong>程序式表示</strong> 透過一系列動作表示知識；當某個條件出現時，便可以執行這些動作。
   - 產生式規則是 if-then 陳述式，讓我們可以推導出結論。例如，一條簡單的規則可能是 **IF** 動物有羽毛 **THEN** 把牠分類為鳥類。現實世界的規則通常有例外，因此在系統依賴這些規則之前，專家需要先審核。
   - 演算法亦可視為另一種程序式表示方式，但幾乎從不會直接用於知識型系統。

4. <strong>邏輯</strong> 最初由 Aristotle 提出，用來表示人類普遍知識。
   - 作為數學理論的謂詞邏輯過於豐富，無法計算，因此通常只會使用其中一個子集，例如 Prolog 使用的 Horn 子句。
   - 描述邏輯是一系列邏輯系統，用來表示和推理物件階層，以及分散式知識表示，例如 <em>語義網</em>.

## 專家系統

符號式 AI 早期的成功成果之一，是所謂的 <strong>專家系統</strong> ——這些電腦系統旨在特定而有限的問題領域中扮演專家角色。它們建基於從一位或多位人類專家 <strong>抽取的知識庫</strong> ，並包含一個 <strong>推理引擎</strong> 在知識庫之上進行推理。

![人類架構](../../../../translated_images/zh-HK/arch-human.5d4d35f1bba3ab1c.webp) | ![知識型系統](../../../../translated_images/zh-HK/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
簡化的人類神經系統結構 | 知識型系統的架構

專家系統的設計模仿人類推理系統，當中包含 <strong>短期記憶</strong> 和 <strong>長期記憶</strong>. 同樣地，我們會把知識型系統分為以下組件：

<em> <strong>問題記憶</strong>: 載有目前正在解決的問題相關知識，例如病人的體溫或血壓、是否有發炎等。這些知識亦稱為 <strong>靜態知識</strong>, ，因為它記錄了我們目前對問題所知的狀況，也就是所謂的 </em>問題狀態*.
* <strong>知識庫</strong>: 代表某個問題領域的長期知識。這些知識由人手從人類專家抽取出來，不會因每次諮詢而改變。由於它讓我們可以從一個問題狀態轉移到另一個，因此亦稱為 <strong>動態知識</strong>.
* <strong>推理引擎</strong>: 統籌在問題狀態空間中搜尋的整個過程，並在需要時向使用者提問。它亦負責找出適用於每個狀態的正確規則。

舉例來說，以下是一個根據動物的身體特徵判斷其種類的專家系統：

![AND-OR 樹](../../../../translated_images/zh-HK/AND-OR-Tree.5592d2c70187f283.webp)

> 圖片由 [Dmitry Soshnikov 提供](http://soshnikov.com)

這個圖稱為 **AND-OR 樹**, ，是產生式規則集合的圖像表示法。在開始從專家抽取知識時，繪製樹狀圖很有用。要在電腦中表示知識，使用規則會更方便：

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

你會留意到，規則左側的每個條件和動作，本質上都是物件－屬性－值 (OAV) 三元組。 <strong>工作記憶</strong> 包含一組 OAV 三元組，對應目前正在解決的問題。 <strong>規則引擎</strong> 會尋找條件符合的規則並套用，然後把另一個三元組加入工作記憶。

> ✅ 試為你喜歡的主題繪製自己的 AND-OR 樹！!

### 正向與反向推理

上述過程稱為 <strong>正向推理</strong>. 這個過程會從工作記憶中已有的一些問題初始資料開始，然後執行以下推理循環：

1. 如果工作記憶中已有目標屬性，就停止並給出結果
2. 找出所有目前符合條件的規則，並取得 <strong>衝突集合</strong> 。
3. 進行 <strong>衝突解決</strong> ——選擇一條要在這一步執行的規則。衝突解決策略可以有多種：
   - 選擇知識庫中第一條適用的規則
   - 隨機選擇一條規則
   - 選擇一條 <em>更具體的</em> 規則，即符合「左側」最多條件的規則 (LHS)
4. 套用所選規則，並把新的知識加入問題狀態
5. 從步驟 1 開始重複。

不過，在某些情況下，我們可能想從對問題一無所知開始，並提出問題以協助得出結論。例如，進行醫療診斷時，我們通常不會在開始診斷病人之前先做所有醫學分析；相反，我們希望在需要作出決定時才進行分析。

這個過程可以透過 <strong>反向推理</strong>. 來建模。它由 <strong>目標</strong> 驅動，即我們想要找出的屬性值：

1. 選出所有可以提供目標值的規則 (即目標位於 RHS 的規則 (「右側」)) ——形成衝突集合
1. 如果沒有適用於這個屬性的規則，或有規則指出應向使用者詢問該值，就向使用者提問；否則：
1. 使用衝突解決策略選出一條規則，並把它當作 <em>假設</em> ——我們會嘗試證明它
1. 對規則 LHS 中的所有屬性重複這個過程，嘗試把它們作為目標加以證明
1. 如果過程在任何一步失敗，就在步驟 3 改用另一條規則。

> ✅ 在甚麼情況下正向推理會較合適？反向推理又如何？

### 實作專家系統

專家系統可以使用不同工具實作：

* 直接用某種高階程式語言編寫。這並不是最佳做法，因為知識型系統的主要優勢，是把知識與推理分開；理論上，問題領域的專家應該可以在不了解推理過程細節的情況下編寫規則
* 使用 <strong>專家系統外殼</strong>, 即專門設計用來透過某種知識表示語言填入知識的系統。

## ✍️ 練習：動物推理

請參閱 [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) 查看一個實作正向和反向推理專家系統的例子。

> <strong>注意</strong>: 這個例子相當簡單，只是讓你了解專家系統的模樣。當你開始建立這類系統時，只有在規則數量達到一定程度（約 200 條以上）後，才會開始注意到它表現出一些 <em>智能</em> 行為。到某個階段，規則會變得太複雜，難以全部記住；這時你可能會開始疑惑系統為何作出某些決定。不過，知識型系統的重要特點是，你總是可以 <em>解釋</em> 每個決定究竟是如何作出的。

## 本體與語義網

二十世紀末，曾有人倡議利用知識表示為互聯網資源加上註解，讓人可以找出符合非常具體查詢的資源。這項倡議稱為 <strong>語義網</strong>, ，並建基於幾個概念：

- 一種基於 **[描述邏輯](https://en.wikipedia.org/wiki/Description_logic)** (（DL）的特殊知識表示方式)。它與框架知識表示法相似，會建立帶有屬性的物件階層，但同時具備形式邏輯語義和推理功能。描述邏輯有一整個系列，在表達能力與推理演算法複雜度之間取得平衡。
- 分散式知識表示法：所有概念都以稱為 IRI 的全域識別碼表示，讓知識階層可以橫跨整個互聯網。
- 一系列用於知識描述的標準：RDF (資源描述框架)、RDFS (RDF Schema)和 OWL (網絡本體語言)。RDF 可以用多種文字格式編寫，例如 Turtle 和 RDF/XML，因此不限於 XML。

語義網的一個核心概念是 <strong>本體</strong>. 。它是指使用某種形式化知識表示法，對問題領域作出明確規格說明。最簡單的本體可以只是問題領域中物件的階層結構，但較複雜的本體會包括可用於推理的規則。

RDF 將每項事實儲存為一個 <strong>三元組</strong>: 主體、謂詞、客體。主體和謂詞通常以 IRI 識別，其格式看起來像網址。客體可以是 IRI 或純值，例如日期。以下示例三元組列出了建立日期和建立者：

<img src="../../../../translated_images/zh-HK/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ 此 `example.com` 建立日期識別碼僅供示例，並非標準化詞彙。建立者識別碼則是 Dublin Core 詞彙中的詞彙。

RDF 三元組與本課較早提到的物件－屬性－值三元組相似，只是名稱不同。RDF 主體對應較早提到的物件，謂詞對應屬性，而 RDF 客體則對應值。

在較複雜的情況下，如果我們想定義一份建立者清單，可以使用 RDF 中定義的一些資料結構。

<img src="../../../../translated_images/zh-HK/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> 上方圖表由 [Dmitry Soshnikov](http://soshnikov.com)

搜尋引擎和自然語言處理技術的成功，在某程度上減慢了語義網的發展；這些技術可以從文字中提取結構化資料。然而，在某些領域，維護本體和知識庫的工作仍然相當活躍。以下是一些值得留意的項目：

<em> [WikiData](https://wikidata.org/) 是與 Wikipedia 相關聯的機器可讀知識庫集合。當中大部分資料是從 Wikipedia </em>資訊框*, 頁面中的結構化內容片段中擷取的。你可以 [查詢](https://query.wikidata.org/) wikidata 使用 SPARQL（語義網專用查詢語言）。以下範例查詢會顯示人類最常見的眼睛顏色：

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

* [DBpedia](https://www.dbpedia.org/) 是另一項與 WikiData 類似的計劃。

> ✅ 如果你想嘗試建立自己的本體，或開啟現有本體，可以使用一款名為 [Protégé](https://protege.stanford.edu/)的優秀視覺化本體編輯器。你可以下載使用，或在線上使用。

<img src="../../../../translated_images/zh-HK/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web Protégé 編輯器中開啟的羅曼諾夫家族本體。截圖由 Dmitry Soshnikov 提供*

## ✍️ 練習：家族本體


請參閱 [家族本體筆記本](FamilyOntology.ipynb) ，了解如何運用語義網技術推理家族關係。我們會使用常見 GEDCOM 格式表示的家族樹，以及家族關係本體，為指定的一組人物建立涵蓋所有家族關係的圖。

## Microsoft 概念圖譜

在大多數情況下，本體都是經過仔細人工建立的。不過，也可以從非結構化資料（例如自然語言文字）中 <strong>挖掘</strong> 本體。

Microsoft Research 曾進行一項相關嘗試，並推出了 [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (Probase 研究項目).

這是一個大型集合，當中的實體以 `is-a` 繼承關係分組。它可以回答「Microsoft 是甚麼？」之類的問題，答案可能是「以 0.87 的機率屬於公司，以 0.75 的機率屬於品牌」。

原始項目亦發布了可供下載的實體配對文字檔。以下練習使用 ConceptNet，而非原始 Microsoft Concept Graph API。

## ✍️ 練習：概念圖譜

試用 [概念圖譜筆記本](MSConceptGraph.ipynb) ，探索 ConceptNet 關係如何協助將新聞文章歸納為不同類別。

## 總結

現今，人工智能常被視為 <em>機器學習</em> 或 <em>神經網絡</em>. 的同義詞。然而，人類亦會進行明確推理，而這目前並非神經網絡所能處理。在實際項目中，明確推理仍用於執行需要提供解釋，或需要以受控方式修改系統行為的任務。

## 🚀 挑戰

與本課相關的家族本體筆記本中，有機會嘗試其他家族關係。試着在家族樹中的人物之間找出新的關聯。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## 複習與自學

上網研究人類曾嘗試量化和編碼知識的領域。看看布魯姆分類法，並回顧歷史，了解人類如何嘗試理解世界。探索 Linnaeus 建立生物分類法的工作，並留意 Dmitri Mendeleev 如何建立一套描述和分類化學元素的方法。你還能找到哪些有趣的例子？

<strong>作業</strong>: [建立本體](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->