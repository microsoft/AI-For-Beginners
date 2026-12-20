# 知識表示與專家系統

![符號式人工智能內容摘要](../../../../translated_images/zh-MO/ai-symbolic.715a30cb610411a6.webp)

> 繪圖筆記由 [Tomomi Imura 繪製](https://twitter.com/girlie_mac)

人工智能的探索，源於尋找知識，以便像人類一樣理解世界。但要如何做到這一點？

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/3)

在人工智能發展初期，上一課提到的自上而下方法 (上一課提到的) 在建立智能系統方面相當流行。這個構想是從人們身上提取知識，轉換成機器可讀的形式，再用它自動解決問題。這種方法建基於兩個重要概念：

* 知識表示
* 推理

## 知識表示

符號式人工智能其中一個重要概念是 <strong>知識</strong>. 區分知識與 <em>資訊</em> 或 <em>數據</em>. 例如，我們可以說書本包含知識，因為人們可以研讀書本並成為專家。然而，書本實際上包含的稱為 <em>數據</em>, 而透過閱讀書本，並將這些數據整合到我們的世界模型中，我們便能把數據轉化為知識。

> ✅ <strong>知識</strong> 是存在於我們腦海中的事物，代表我們對世界的理解。它是透過一個主動的 <strong>學習</strong> 過程獲得的；這個過程會將我們接收到的資訊片段整合到對世界的主動模型中。

我們通常不會嚴格界定知識，而是透過以下相關概念來理解它： [DIKW 金字塔](https://en.wikipedia.org/wiki/DIKW_pyramid)。它包含以下概念：

* <strong>數據</strong> 是以實體媒介呈現的內容，例如書面文字或口語。數據獨立於人類而存在，並可在人與人之間傳遞。
* <strong>資訊</strong> 是我們在腦海中對數據的詮釋。例如，當我們聽到 *computer*, 這個詞時，便會對它有一定的認識。
* <strong>知識</strong> 是整合到我們世界模型中的資訊。例如，當我們了解電腦是甚麼之後，便會開始對它的運作方式、價格，以及用途有一些概念。這個互相關聯的概念網絡便構成我們的知識。
<em> <strong>智慧</strong> 是我們對世界理解的更高層次，代表 </em>元知識*, 例如，對應如何以及何時運用知識的一些認識。

<img src="../../../../translated_images/zh-MO/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*圖片 [取自 Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247)，作者 Longlivetheux，自行創作，CC BY-SA 4.0*

因此， <strong>知識表示</strong> 的問題，在於找出有效的方法，將知識以數據形式表示在電腦中，讓電腦可以自動運用。這可以視為一個光譜：

![知識表示光譜](../../../../translated_images/zh-MO/knowledge-spectrum.b60df631852c0217.webp)

> 圖片由 [Dmitry Soshnikov 提供](http://soshnikov.com)

* 左端是非常簡單、可由電腦有效運用的知識表示類型。最簡單的是演算法式表示，即以電腦程式表示知識。然而，這並非表示知識的最佳方法，因為它缺乏靈活性。我們腦海中的知識往往並非演算法式的。
* 右端則是自然文字等表示方式。它最具表達力，但無法用於自動推理。

> ✅ 花一分鐘想想你如何在腦海中表示知識，並將它轉換成筆記。是否有某種格式能有效協助你記憶？

## 電腦知識表示方式的分類

我們可以將不同的電腦知識表示方法分類如下：

* <strong>網絡表示</strong> 建基於一個事實：我們腦海中有一個互相關聯的概念網絡。我們可以嘗試在電腦中以圖形重現相同的網絡，也就是所謂的 <strong>語義網絡</strong>.

1. **物件－屬性－值三元組** 或 **屬性－值對**. 由於圖形可以在電腦中表示為節點和邊的清單，因此我們可以用三元組清單表示語義網絡，當中包含物件、屬性和值。例如，我們可以建立以下有關程式語言的三元組：

物件 | 屬性 | 值
-------|-----------|------
Python | 是 | Dynamically-Typed-Language
Python | 發明者 | Guido van Rossum
Python | 區塊語法 | 縮排
Dynamically-Typed-Language | 關聯 | 執行時期的類型和值

> ✅ 想想如何利用三元組表示其他類型的知識。

2. <strong>階層式表示</strong> 強調我們常常會在腦海中建立物件階層。例如，我們知道金絲雀是一種鳥，而所有鳥都有翅膀。我們也大概知道金絲雀通常是甚麼顏色，以及牠們的飛行速度。

   - <strong>框架表示</strong> 以將每個物件或物件類別表示為一個 <strong>框架</strong> 為基礎，框架內包含 <strong>槽位</strong>. 槽位可以有可能的預設值、值限制，或可呼叫以取得槽位值的儲存程序。所有框架會組成一個階層，類似物件導向程式語言中的物件階層。
   - <strong>情境</strong> 是特殊類型的框架，用來表示會隨時間展開的複雜情況。

**Python**

槽位 | 值 | 預設值 | 範圍 |
-----|-------|---------------|----------|
名稱 | Python | | |
是－一種 | Dynamically-Typed-Language | | |
變數大小寫格式 | | CamelCase | |
程式長度 | | | 5–5000 行 |
區塊語法 | 縮排 | | |

3. <strong>程序式表示</strong> 以一連串動作表示知識，當特定條件出現時便可執行這些動作。
   - 產生式規則是讓我們得以推導結論的 if-then 陳述式。例如，一條玩具規則可能會寫成 <strong>若</strong> 某種動物有羽毛 <strong>則</strong> 將牠分類為鳥類。現實中的規則通常有例外，因此系統依賴這些規則之前，專家需要先審核規則。
   - 演算法也可視為另一種程序式表示方式，不過它們幾乎從不直接用於知識型系統。

4. <strong>邏輯</strong> 最初由 Aristotle 提出，作為表示人類普遍知識的方法。
   - 謂詞邏輯作為數學理論，內容豐富到無法計算，因此通常只會使用其中一個子集，例如 Prolog 使用的 Horn 子句。
   - 描述邏輯是一系列邏輯系統，用於表示及推理物件階層和分散式知識表示，例如 <em>語義網</em>.

## 專家系統

符號式人工智能早期的其中一項成功成果，是所謂的 <strong>專家系統</strong> ——這些電腦系統旨在特定的有限問題領域中扮演專家。它們以 <strong>知識庫</strong> 為基礎，知識庫從一位或多位人類專家提取而來，並包含一個 <strong>推理引擎</strong> 在此基礎上進行推理。

![人類架構](../../../../translated_images/zh-MO/arch-human.5d4d35f1bba3ab1c.webp) | ![知識型系統](../../../../translated_images/zh-MO/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
人類神經系統的簡化結構 | 知識型系統的架構

專家系統的設計仿照人類推理系統，當中包含 <strong>短期記憶</strong> 和 <strong>長期記憶</strong>. 同樣地，在知識型系統中，我們會區分以下組成部分：

<em> <strong>問題記憶</strong>: 包含目前正在解決的問題相關知識，例如病人的體溫或血壓、是否有炎症等。這類知識也稱為 <strong>靜態知識</strong>, 因為它記錄了我們目前對問題所知的狀況快照，也就是所謂的 </em>問題狀態*.
* <strong>知識庫</strong>: 表示有關某個問題領域的長期知識。這些知識由人類專家手動提取，並且不會因諮詢而改變。由於它讓我們可以在不同問題狀態之間移動，因此也稱為 <strong>動態知識</strong>.
* <strong>推理引擎</strong>: 負責協調在問題狀態空間中搜尋的整個過程，並在有需要時向使用者提問。它亦負責找出適用於每個狀態的正確規則。

例如，以下是一個根據動物的身體特徵來判斷動物種類的專家系統：

![AND-OR 樹](../../../../translated_images/zh-MO/AND-OR-Tree.5592d2c70187f283.webp)

> 圖片由 [Dmitry Soshnikov 提供](http://soshnikov.com)

這個圖稱為 **AND-OR 樹**, 它以圖形方式表示一組產生式規則。從專家提取知識的初期，繪製樹狀圖很有用。若要在電腦中表示知識，使用規則會更方便：

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

你會注意到，每條規則左側的條件和動作，本質上都是物件－屬性－值 (OAV) 三元組。 <strong>工作記憶</strong> 包含一組與目前正在解決的問題相對應的 OAV 三元組。 <strong>規則引擎</strong> 會尋找條件已符合的規則並套用規則，然後在工作記憶中新增另一個三元組。

> ✅ 選擇你喜歡的主題，繪製自己的 AND-OR 樹!

### 正向與反向推理

上述過程稱為 <strong>正向推理</strong>. 它從工作記憶中已有的問題初始數據開始，然後執行以下推理循環：

1. 如果工作記憶中已有目標屬性，便停止並給出結果
2. 找出目前條件已符合的所有規則，並取得 <strong>衝突集</strong> 規則。
3. 執行 <strong>衝突解決</strong> ——選擇一條在此步驟執行的規則。衝突解決策略有多種：
   - 選擇知識庫中第一條符合條件的規則
   - 隨機選擇一條規則
   - 選擇一條 <em>更具體的</em> 規則，即「左側」符合最多條件的規則 (LHS)
4. 套用所選規則，並在問題狀態中加入新的知識
5. 從步驟 1 重複。

然而，在某些情況下，我們可能希望從對問題一無所知的狀態開始，並提出問題以協助我們得出結論。例如，進行醫療診斷時，我們通常不會在開始診斷病人之前預先完成所有醫學檢查。相反，我們希望在需要作出判斷時才進行檢查。

這個過程可以透過 <strong>反向推理</strong>. 來建模。它由 <strong>目標</strong> 驅動——也就是我們希望找出的屬性值：

1. 選出所有能得出目標值的規則 (即目標位於 RHS 的規則 (「右側」)) ——構成衝突集
1. 如果這個屬性沒有任何規則，或有規則指出應向使用者詢問該值，便向使用者提問；否則：
1. 使用衝突解決策略選擇一條規則，並將它作為 <em>假設</em> ——我們會嘗試證明它
1. 對規則 LHS 中的所有屬性重複這個過程，嘗試將它們作為目標加以證明
1. 如果過程在任何時候失敗，便在步驟 3 使用另一條規則。

> ✅ 在甚麼情況下正向推理較合適？反向推理又如何？

### 實作專家系統

專家系統可以使用不同工具實作：

* 直接使用某種高階程式語言編寫。這並非最佳做法，因為知識型系統的主要優點在於知識與推理分開；理論上，問題領域專家應能在不理解推理過程細節的情況下編寫規則
* 使用 <strong>專家系統外殼</strong>, 也就是專為填入知識而設計的系統，當中會使用某種知識表示語言。

## ✍️ 練習：動物推理

請參閱 [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) 以了解實作正向及反向推理專家系統的例子。

> <strong>注意</strong>: 這個例子相當簡單，只是讓你了解專家系統的大致樣貌。當你開始建立這類系統時，只有在規則數量達到一定程度（約 200 條或以上）後，才會發現系統表現出一些 <em>智能</em> 行為。到了某個階段，規則會變得太複雜，難以全部記在腦中；這時你可能會開始疑惑系統為何作出某些決定。不過，知識型系統的重要特點是，你總是可以 <em>解釋</em> 每個決定究竟是如何作出的。

## 本體與語義網

20 世紀末曾有一項倡議，嘗試運用知識表示為互聯網資源加上註釋，從而可以找到符合非常具體查詢的資源。這項倡議稱為 <strong>語義網</strong>, 並以幾個概念為基礎：

- 一種以 **[描述邏輯](https://en.wikipedia.org/wiki/Description_logic)** (DL)為基礎的特殊知識表示方式。它與框架知識表示相似，因為它會建立帶有屬性的物件階層，但它具有形式化的邏輯語義和推理能力。描述邏輯有一整個系列，在表達能力與推理的演算法複雜度之間取得平衡。
- 分散式知識表示，當中所有概念均以稱為 IRI 的全域識別碼表示，因此可以建立橫跨互聯網的知識階層。
- 一系列用於知識描述的標準：RDF (資源描述框架)、RDFS (RDF 架構)，以及 OWL (網頁本體語言)。RDF 可以用多種文字格式編寫，例如 Turtle 和 RDF/XML，因此並不限於 XML。

語義網的一個核心概念是 <strong>本體</strong>. 它是使用某種正式知識表示法，對問題領域作出的明確規格說明。最簡單的本體可以只是問題領域中各物件的層級結構；較複雜的本體則會包含可用於推理的規則。

RDF 將每項事實儲存為一個 <strong>三元組</strong>: 主體、謂詞、客體。主體和謂詞通常以 IRI 識別，其形式看起來像網頁地址。客體可以是 IRI，也可以是日期等一般值。例如，以下示例三元組提供了建立日期和建立者：

<img src="../../../../translated_images/zh-MO/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ `example.com` 是示例性的建立日期識別碼，並非標準化術語。建立者識別碼則是取自 Dublin Core 詞彙表的術語。

RDF 三元組與本課較早提到的物件－屬性－值三元組相似，只是名稱不同。RDF 主體對應較早提到的物件，謂詞對應屬性，而 RDF 客體則對應值。

在較複雜的情況下，如果我們想要定義建立者清單，便可以使用 RDF 中定義的一些資料結構。

<img src="../../../../translated_images/zh-MO/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> 以上圖表由 [Dmitry Soshnikov](http://soshnikov.com)

搜尋引擎和自然語言處理技術的成功，在某程度上減慢了語義網的發展步伐，因為這些技術能從文字中擷取結構化資料。不過，在某些領域，維護本體和知識庫仍然有不少重要工作。以下是一些值得留意的項目：

<em> [WikiData](https://wikidata.org/) 是一個與 Wikipedia 相關的機器可讀知識庫集合。大部分資料是從 Wikipedia </em>資訊框*, 中擷取的；資訊框是 Wikipedia 頁面中的結構化內容。你可以 [查詢](https://query.wikidata.org/) Wikidata，使用語義網的專用查詢語言 SPARQL。以下是一個示範查詢，顯示人類最常見的眼睛顏色：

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

* [DBpedia](https://www.dbpedia.org/) 是另一個與 WikiData 類似的項目。

> ✅ 如果你想嘗試建立自己的本體，或開啟現有本體，有一款很出色的本體視覺化編輯器，名為 [Protégé](https://protege.stanford.edu/)。你可以下載使用，或在網上使用。

<img src="../../../../translated_images/zh-MO/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web Protégé 編輯器中開啟的 Romanov 家族本體。截圖由 Dmitry Soshnikov 提供*

## ✍️ 練習：家族本體


請參閱 [家族本體筆記本](FamilyOntology.ipynb) ，了解如何運用語義網技術推理家族關係。我們會採用以通用 GEDCOM 格式表示的家族樹，以及一個家族關係本體，為指定的一組人物建立包含所有家族關係的圖。

## Microsoft 概念圖譜

在大多數情況下，本體都是由人仔細建立的。不過，也可以從非結構化資料中 <strong>挖掘</strong> 本體，例如從自然語言文本中挖掘。

Microsoft Research 曾進行這類嘗試，並推出了 [Microsoft 概念圖譜](https://www.microsoft.com/en-us/research/project/probase/) (（Probase 研究項目）。).

它是一個大型實體集合，透過 `is-a` 繼承關係將實體分組。它可用來回答「Microsoft 是甚麼？」這類問題；答案可能是「一間公司的可能性為 0.87，而一個品牌的可能性為 0.75」。

原始項目亦提供了可下載的實體配對文字檔。以下練習使用 ConceptNet，而非原始的 Microsoft Concept Graph API。

## ✍️ 練習：概念圖譜

試試 [概念圖譜筆記本](MSConceptGraph.ipynb) ，探索 ConceptNet 關係如何協助將新聞文章分類為數個類別。

## 總結

如今，人工智能往往被視為 <em>機器學習</em> 或 <em>神經網絡</em>. 的同義詞。然而，人類亦會進行明確推理，而神經網絡目前尚未能處理這類推理。在實際項目中，明確推理仍用於執行需要解釋，或需要以受控方式修改系統行為的任務。

## 🚀 挑戰

本課相關的「家族本體」筆記本提供了嘗試其他家族關係的機會。試着找出家族樹中人物之間的新關聯。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## 複習與自學

上網研究人類曾在哪些領域嘗試量化和編碼知識。了解 Bloom 分類法，並回顧歷史，看看人類如何嘗試理解世界。探索 Linnaeus 建立生物分類法的工作，並留意 Dmitri Mendeleev 如何制定方法，描述和分類化學元素。你還能找到哪些有趣的例子？

<strong>作業</strong>: [建立本體](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->