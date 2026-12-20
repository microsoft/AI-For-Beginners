# 將文字表示為張量

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## 文字分類

在本節的第一部分，我們會集中探討 <strong>文字分類</strong> 任務。我們會使用 [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) 資料集，當中包含以下這類新聞文章：

* 類別：科學/與科技
* 標題：肯塔基州公司獲批研究胜肽的資助 (美聯社)
* 內文：美聯社－一間由路易斯維爾大學化學研究員創立的公司，獲得資助以開發……

我們的目標是根據文字，把新聞項目分類到其中一個類別。

## 文字表示方法

如果我們想使用神經網絡解決自然語言處理 (NLP) 任務，就需要某種方法將文字表示為張量。電腦已經會使用 ASCII 或 UTF-8 等編碼，將文字字元表示為數字，並映射至螢幕上的字型。

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/zh-HK/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [圖片來源](https://www.seobility.net/en/wiki/ASCII)

作為人類，我們明白每個字母 <strong>代表</strong>, 甚麼，以及所有字元如何組合成句子中的詞語。然而，電腦本身並不具備這種理解能力，神經網絡必須在訓練期間學習其含義。

因此，我們可以使用不同方法表示文字：

* <strong>字元層級表示法</strong>, 以數字表示各個字元，藉此表示文字。假設文字語料中有 *C* 種不同字元，詞語 *Hello* 便會表示為 5x*C* 的張量。每個字母都會對應到獨熱編碼中的一個張量欄。
* <strong>詞語層級表示法</strong>, 這種方法會建立包含文字中所有詞語的 <strong>詞彙表</strong> 然後使用獨熱編碼表示詞語。這種方法在某程度上較好，因為單獨的字母本身意義不大，因此使用較高層次的語義概念——詞語——可簡化神經網絡的任務。不過，由於字典規模龐大，我們需要處理高維度的稀疏張量。

無論採用哪種表示方法，我們首先都要將文字轉換成一連串 <strong>詞元</strong>, 每個詞元可以是字元、詞語，有時甚至是詞語的一部分。接着，我們會把詞元轉換成數字，通常會使用 <strong>詞彙表</strong>, 然後透過獨熱編碼將這個數字輸入神經網絡。

## N 元語法

在自然語言中，詞語的確切含義只有在語境中才能判斷。例如， <em>神經網絡</em> 和 <em>漁網</em> 的意思截然不同。考慮這一點的方法之一，是以詞語配對為基礎建立模型，並將每組詞語視為獨立的詞彙表詞元。如此一來，句子 <em>我喜歡去釣魚</em> 便會表示為以下詞元序列： *我 喜歡*, *喜歡 去*, *去 釣魚*, <em>釣魚</em>. 這種方法的問題是字典規模會大幅增加，而且像 <em>去釣魚</em> 和 <em>去購物</em> 這類組合會以不同詞元表示；儘管它們使用相同動詞，彼此卻沒有任何語義相似之處。  

在某些情況下，我們也可以考慮使用三元語法——即由三個詞語組成的組合。因此，這種方法通常稱為 **n 元語法**. 此外，將 n 元語法用於字元層級表示法也有其意義；在這種情況下，n 元語法大致會對應到不同音節。

## 詞袋與 TF/IDF

解決文字分類等任務時，我們需要能夠以一個固定大小的向量表示文字，並將其用作最終密集分類器的輸入。最簡單的方法之一，是結合所有個別詞語的表示，例如將它們相加。若把每個詞語的獨熱編碼相加，便會得到一個頻率向量，顯示每個詞語在文字中出現的次數。這種文字表示方法稱為 <strong>詞袋</strong> (BoW).

<img src="../../../../../translated_images/zh-HK/bow.3811869cff59368d.webp" width="90%"/>

> 圖片由作者提供

BoW 基本上表示文字中出現了哪些詞語，以及各詞語出現的次數，這確實可以很好地反映文字的主題。例如，政治新聞文章很可能會包含「 <em>總統</em> 和 <em>國家</em>, 」等詞語；而科學刊物則可能會出現「 <em>對撞機</em>, <em>發現</em>, 」等詞語。因此，詞頻在很多情況下都能很好地反映文字內容。

BoW 的問題是某些常見詞語，例如 <em>和</em>, <em>是</em>, 」等，會在大部分文字中出現，而且頻率最高，掩蓋了真正重要的詞語。我們可以考慮詞語在整個文件集中的出現頻率，藉此降低這些詞語的重要性。這就是 TF/IDF 方法背後的主要概念；本課附帶的筆記本會更詳細介紹這種方法。

不過，這些方法都無法充分考慮文字的 <strong>語義</strong> 。我們需要更強大的神經網絡模型才能做到這一點；本節稍後會討論這些模型。

## ✍️ 練習：文字表示

在以下筆記本中繼續學習：

* [使用 PyTorch 表示文字](TextRepresentationPyTorch.ipynb)
* [使用 TensorFlow 表示文字](TextRepresentationTF.ipynb)

## 總結

到目前為止，我們已學習如何提高不同詞語的頻率權重。然而，這些技術無法表示含義或次序。著名語言學家 J. R. Firth 在 1935 年曾說：「詞語的完整含義總是取決於語境；任何脫離語境的含義研究都不能認真看待。」課程稍後會介紹如何使用語言建模，從文字中擷取語境資訊。

## 🚀 挑戰

試試使用詞袋及不同資料模型完成其他練習。你或許可以從這項 [Kaggle 競賽](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## 複習與自學

在 [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [作業：筆記本](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->