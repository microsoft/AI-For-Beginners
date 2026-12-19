# 多智能體系統

達致智能的一種可能方式是所謂的 <strong>湧現式</strong> (或 <strong>協同式</strong>) 方法，該方法基於以下事實：許多相對簡單的智能體組合起來，其整體行為可以變得更複雜 (或更具智能) 系統整體的行為。從理論上而言，這是基於以下原則 [集體智能](https://en.wikipedia.org/wiki/Collective_intelligence), [湧現論](https://en.wikipedia.org/wiki/Emergentism) 以及 [演化控制論](https://en.wikipedia.org/wiki/Global_brain)，這些原則指出，當低層系統適當地組合起來時，高層系統會獲得某種附加價值 (所謂的 <em>元系統轉移原理</em>).

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/45)

多智能體系統 <strong>多智能體系統</strong> 於 1990 年代在人工智能領域興起，以回應互聯網和分散式系統的發展。一本經典的人工智能教科書 [《人工智能：一種現代方法》](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach)從多智能體系統的角度探討經典人工智能。

多智能體方法的核心概念是 <strong>智能體</strong> ——一個存在於某個 <strong>環境</strong>, 之中的實體，它能感知環境並對環境採取行動。這是一個非常廣泛的定義，智能體可以有許多不同類型和分類方式：

* 按推理能力分類：
   - <strong>反應式</strong> 智能體通常具有簡單的請求－回應式行為
   - <strong>審議式</strong> 智能體會運用某種形式的邏輯推理/或規劃能力
* 按智能體執行程式碼的位置分類：
   - <strong>靜態</strong> 智能體在專用的網絡節點上運作
   - <strong>移動式</strong> 智能體可以在網絡節點之間移動其程式碼
* 按行為分類：
   - <strong>被動智能體</strong> 沒有特定目標。這類智能體可以對外部刺激作出反應，但不會自行發起任何行動。 
   - <strong>主動智能體</strong> 具有追求的目標
   - <strong>認知智能體</strong> 涉及複雜的規劃和推理

現今，多智能體系統應用於許多領域：

* 在遊戲中，許多非玩家角色會運用某種人工智能，因此可視為智能智能體
* 在影片製作中，涉及人群的複雜 3D 場景通常會使用多智能體模擬來渲染
* 在系統建模中，多智能體方法用於模擬複雜模型的行為。例如，多智能體方法已成功用於預測新冠病毒疾病在全球的傳播。同樣的方法可用於建立城市交通模型，並觀察交通規則改變後的反應。
* 在複雜的自動化系統中，每個裝置都可以作為獨立智能體運作，令整個系統不再那麼單一化，並且更為穩健。

我們不會深入探討多智能體系統，但會考慮一個 <strong>多智能體建模</strong>.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) 是一個多智能體建模環境，建基於經修改的 [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) 程式語言。這種語言是為向兒童教授程式設計概念而開發，並讓你控制一種稱為 **turtle**, 的智能體；它可以移動並留下軌跡。這有助建立複雜的幾何圖形，讓我們以非常直觀的方式了解智能體的行為。

在 NetLogo 中，我們可以使用 `create-turtles` 指令建立許多 turtle。然後便可指示所有 turtle 執行一些動作 (在以下例子中，每個 turtle 都向前移動 10 步):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

當然，所有 turtle 都做同一件事並不有趣，因此我們可以將 turtle `ask` 分組，例如把位於某個點附近的 turtle 分成一組。我們也可以使用 <em>品種</em> 指令建立不同 `breed [cats cat]` 的 turtle。此處 `cat` 是品種的名稱；我們需要同時指定單數和複數形式，因為不同指令會使用不同形式，以便清楚識別。

> ✅ 我們不會深入學習 NetLogo 語言本身——如果你有興趣了解更多，可以參閱這個出色的 [NetLogo 初學者互動詞典](https://ccl.northwestern.edu/netlogo/bind/) 資源。

你可以 [下載](https://ccl.northwestern.edu/netlogo/download.shtml) 並安裝 NetLogo，親自試用。

### 模型庫

NetLogo 的一大優點是內置了模型庫，當中有許多可供試用的模型。前往 **檔案 &rightarrow; 模型庫**, 便可從多個模型類別中選擇。

<img alt="NetLogo Models Library" src="../../../../../translated_images/zh-MO/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Dmitry Soshnikov 的模型庫截圖

你可以開啟其中一個模型，例如 **生物學 &rightarrow; 群聚飛行**.

### 主要原理

開啟模型後，你會進入 NetLogo 的主畫面。以下是一個樣本模型，描述在草地資源有限的情況下狼和羊的族群變化 (草地).

![NetLogo 主畫面](../../../../../translated_images/zh-MO/NetLogo-Main.32653711ec1a01b3.webp)

> Dmitry Soshnikov 截圖

在這個畫面中，你可以看到：

* 「 <strong>介面</strong> 」部分，當中包含：
  - 所有智能體活動的主區域
  - 不同的控制項：按鈕、滑桿等
  - 可用於顯示模擬參數的圖表
* 「 <strong>程式碼</strong> 」分頁，當中有一個編輯器，可用來輸入 NetLogo 程式

在大多數情況下，介面會有一個 <strong>設定</strong> 按鈕，用來初始化模擬狀態，以及一個 <strong>開始</strong> 按鈕，用來啟動執行。這些按鈕由程式碼中相應的處理程序負責，其形式如下：

```netlogo
to go
...
end
```

NetLogo 的世界由以下物件組成：

* <strong>智能體</strong> (turtle) 可以在區域內移動並執行動作。你可以使用 `ask turtles [...]` 語法指示智能體，而括號內的程式碼會由所有處於 *turtle 模式*.
* **Patch** 是智能體所在的正方形區域。你可以參照同一個 patch 上的所有智能體，也可以更改 patch 的顏色和其他屬性。你亦可以使用 `ask patches` 讓它們執行動作。
<em> <strong>觀察者</strong> 是一個控制整個世界的獨特智能體。所有按鈕處理程序都會在 </em>觀察者模式*.

> **注意：:** 在 NetLogo 中， `ask` 會向群組中的每個智能體發出指令， (例如所有 turtle，) 每次處理一個，次序隨機，而非同時處理所有智能體。執行次序可能會影響結果 (參閱 [NetLogo 程式設計指南](https://docs.netlogo.org/programming.html#ask))。即使如此，只要為個別智能體編寫少量程式碼，已足以在整個模擬中創造複雜行為。

### 群聚飛行

作為多智能體行為的一個例子，讓我們來看看 **[群聚飛行](https://en.wikipedia.org/wiki/Flocking_(behavior))**. 群聚飛行是一種複雜模式，與鳥群飛行的方式非常相似。觀察鳥群飛行時，你可能會認為牠們遵循某種集體演算法，或具有某種形式的 <em>集體智能</em>. 然而，這種複雜行為是由每個個別智能體—— (在這個例子中，即一隻 <em>鳥</em>) ——只觀察附近一小段距離內的其他智能體，並遵循三條簡單規則而產生：

* <strong>對齊</strong> －朝鄰近智能體的平均前進方向轉向
<em> <strong>凝聚</strong> －嘗試朝鄰近智能體的平均位置轉向 (</em>遠距吸引*)
<em> <strong>分離</strong> －與其他鳥過於接近時，嘗試移離牠們 (</em>近距排斥*)

你可以執行群聚飛行範例並觀察其行為。你也可以調整參數，例如 <em>分離程度</em>, 或 <em>視野範圍</em>, 該參數定義每隻鳥可以看多遠。請注意，如果把視野範圍減至 0，所有鳥都會變盲，群聚飛行也會停止。如果把分離程度減至 0，所有鳥便會聚成一條直線。

> ✅ 切換至 <strong>程式碼</strong> 分頁，看看群聚飛行的三條規則—— (對齊、凝聚和分離) ——如何在程式碼中實現。留意程式只會參照視野範圍內的智能體。

### 其他值得一看的模型

還有一些有趣的模型可供你試用：

* **藝術 &rightarrow; 煙花** 展示煙花如何被視為個別火花流的集體行為
* **社會科學 &rightarrow; 基本交通** 以及 **社會科學 &rightarrow; 交通網格** 展示城市交通在一維和二維網格中的模型，並可選擇有或沒有交通燈。模擬中的每輛車都遵循以下規則：
   - 如果前方道路暢通，就加速 (直至達到某個最高速度)
   - 如果看到前方有障礙物，就減速 (而你可以調整駕駛者的視野範圍)
* **社會科學 &rightarrow; 派對** 展示人們在雞尾酒會上如何聚在一起。你可以找出一組參數，令群體的幸福感提升得最快。

從這些例子可見，多智能體模擬是了解複雜系統行為的一種實用方法；這類系統由遵循相同或相似邏輯的個體組成。它亦可用於控制虛擬智能體，例如 [非玩家角色](https://en.wikipedia.org/wiki/NPC) 電腦遊戲中的角色，或 3D 動畫世界中的智能體。

## 審議式智能體

上述智能體非常簡單，會運用某種演算法對環境變化作出反應。因此，它們屬於 <strong>反應式智能體</strong>. 然而，有時智能體可以推理並規劃行動；這種情況下，它們稱為 <strong>審議式智能體</strong>.

一個假設例子是受託規劃旅程的個人智能體。它可以聯絡獲准使用的其他智能體，例如航空公司和酒店智能體，尋找可供選擇的航班和酒店價格，並嘗試議價。在預訂或付款之前，它應先向使用者展示計劃，並等待明確批准。它的存取權限和行動應限於完成任務所需的範圍。

為此，智能體需要 <strong>互相溝通</strong>. 要成功溝通，它們需要：

* 一些 <strong>用於交換知識的標準語言</strong>, 例如 [知識交換格式](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) 和 [知識查詢與操作語言](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML)。這些語言是基於 [言語行為理論](https://en.wikipedia.org/wiki/Speech_act).
* 這些語言亦應包含一些 <strong>協商協定</strong>, 並以不同的 <strong>拍賣類型</strong>.
* 為基礎 <strong>共同本體</strong> 以供使用，讓各智能體參照相同概念並了解其語義
* 一種 <strong>探索</strong> 不同智能體能做甚麼的方法，亦可基於某種本體

審議式智能體比反應式智能體複雜得多，因為它們不只會對環境變化作出反應，還應能夠 <em>主動發起</em> 行動。所提議的審議式智能體架構之一，是所謂的信念－願望－意圖 (BDI) 智能體：

* <strong>信念</strong> 構成智能體對其環境的一組知識。這些知識可以整理成知識庫或規則集合，供智能體應用於環境中的特定情況。
* <strong>願望</strong> 界定智能體想做甚麼，即其目標。例如，上述個人助理智能體的目標是規劃一趟獲使用者批准的旅程，而酒店智能體的目標是盡量提高利潤。
* <strong>意圖</strong> 是智能體為達成目標而計劃採取的具體行動。行動通常會改變環境，並引發與其他智能體的溝通。

有一些可用於建立多智能體系統的平台，例如 [JADE](https://jade.tilab.com/). [這篇論文](https://arxiv.org/pdf/2007.08961) 回顧了多智能體平台，並簡述多智能體系統的歷史及其不同應用場景。

## 總結

多智能體系統可以有非常不同的形式，並應用於許多不同領域。 
這些系統通常專注於個別智能體較簡單的行為，並透過 <strong>協同效應</strong>.

## 🚀 挑戰

把這堂課的內容帶到現實世界，試着構思一個能解決問題的多智能體系統。例如，多智能體系統需要做甚麼才能優化校巴路線？它可以如何應用於麵包店？

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## 複習與自學

複習這類系統在業界的應用。選擇一個領域，例如製造業或電子遊戲業，並了解多智能體系統如何用來解決獨特的問題。

## [NetLogo 作業](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->