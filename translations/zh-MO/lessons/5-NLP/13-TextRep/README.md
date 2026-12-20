# 將文本表示為張量

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## 文本分類

在本節的第一部分中，我們將專注於 <strong>文本分類</strong> 任務。我們會使用 [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) 資料集，其中包含以下這類新聞文章：

* 類別：科學/科技
* 標題：肯塔基州一家公司獲撥款研究胜肽 (美聯社)
* 內文：美聯社——一間由路易維爾大學化學研究人員創立的公司，獲得一筆撥款，用以開發……

我們的目標是根據文本，將這則新聞分類至其中一個類別。

## 文本表示法

如果我們想用神經網絡解決自然語言處理 (NLP) 任務，就需要一些方法將文本表示為張量。電腦早已會使用 ASCII 或 UTF-8 等編碼，將文本字元表示為數字，再將數字對應至螢幕上的字型。

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/zh-MO/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [圖片來源](https://www.seobility.net/en/wiki/ASCII)

作為人類，我們明白每個字母 <strong>所代表的意思</strong>, ，也明白所有字元如何組合成句子中的詞語。然而，電腦本身並沒有這種理解能力，神經網絡必須在訓練期間學習其含義。

因此，表示文本時可以採用不同方法：

* <strong>字元級表示法</strong>, 將文本中的每個字元視為一個數字來表示。假設文本語料庫中有 *C* 個不同字元，詞語 *Hello* 會以 5x*C* 張量表示。每個字母會在 one-hot 編碼中對應至張量的一欄。
* <strong>詞語級表示法</strong>, 在這種表示法中，我們會建立一個 <strong>詞彙表</strong> 列出文本中的所有詞語，然後使用 one-hot 編碼表示詞語。這種方法某程度上較好，因為單個字母本身沒有太多意義，因此使用較高層次的語義概念——詞語——可簡化神經網絡的任務。然而，由於字典規模龐大，我們需要處理高維度的稀疏張量。

無論採用哪種表示法，我們首先都需要將文本轉換成一連串 <strong>詞元</strong>, 每個詞元可以是字元、詞語，有時甚至是詞語的一部分。然後，我們會將詞元轉換成數字，通常會使用 <strong>詞彙表</strong>, 而這個數字可透過 one-hot 編碼輸入神經網絡。

## N-Grams

在自然語言中，詞語的確切含義只能在語境中確定。例如， <em>神經網絡</em> 和 <em>釣魚網絡</em> 的意思截然不同。考慮這一點的方法之一，是以詞語對為基礎建立模型，並將詞語對視為獨立的詞彙表詞元。這樣一來，句子 <em>我喜歡去釣魚</em> 會表示為以下詞元序列： *我 喜歡*, *喜歡 去*, *去 釣魚*, <em>釣魚</em>. 這種方法的問題在於，詞典規模會大幅增加，而像 <em>去釣魚</em> 和 <em>去購物</em> 會被表示為不同詞元；儘管動詞相同，它們彼此並沒有任何語義相似性。  

在某些情況下，我們也可以考慮使用三元組——由三個詞語組成的組合。因此，這種方法通常稱為 **n-grams**. 此外，將 n-grams 用於字元級表示法亦有意義；在這種情況下，n-grams 大致會對應不同音節。

## 詞袋與 TF/IDF

解決文本分類等任務時，我們需要能夠以一個固定大小的向量表示文本，並將其用作最終稠密分類器的輸入。最簡單的方法之一，是將所有個別詞語表示組合起來，例如把它們相加。如果我們將每個詞語的 one-hot 編碼相加，便會得到一個頻率向量，顯示每個詞語在文本中出現的次數。這種文本表示法稱為 <strong>詞袋</strong> (BoW).

<img src="../../../../../translated_images/zh-MO/bow.3811869cff59368d.webp" width="90%"/>

> 圖片由作者提供

詞袋基本上會表示文本中出現了哪些詞語，以及各自出現的次數，這確實可以很好地反映文本內容。例如，政治新聞文章很可能包含 <em>總統</em> 和 <em>國家</em>, 而科學刊物則可能包含 <em>對撞機</em>, <em>發現</em>, 等詞語。因此，詞頻在很多情況下都能很好地反映文本內容。

詞袋的問題在於，某些常見詞語，例如 <em>和</em>, <em>是</em>, 等詞語會在大多數文本中出現，而且頻率最高，因而掩蓋了真正重要的詞語。我們可以考慮詞語在整個文件集合中出現的頻率，降低這些詞語的重要性。這就是 TF/IDF 方法背後的主要概念，詳情可參閱本課附帶的筆記本。

然而，以上方法都無法充分掌握文本的 <strong>語義</strong> 。我們需要更強大的神經網絡模型才能做到這一點，稍後會在本節討論。

## ✍️ 練習：文本表示法

請在以下筆記本繼續學習：

* [使用 PyTorch 進行文本表示](TextRepresentationPyTorch.ipynb)
* [使用 TensorFlow 進行文本表示](TextRepresentationTF.ipynb)

## 結論

到目前為止，我們已學習能為不同詞語加上頻率權重的技術。不過，這些技術無法表示含義或詞序。著名語言學家 J. R. Firth 曾於 1935 年指出：「詞語的完整含義總是取決於語境；任何脫離語境的含義研究都不能被認真看待。」本課程稍後會介紹如何透過語言建模，從文本中擷取語境資訊。

## 🚀 挑戰

嘗試使用詞袋和不同資料模型完成其他練習。你或許可以從這項 [Kaggle 上的競賽](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## 複習與自學

在 [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [作業：筆記本](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->