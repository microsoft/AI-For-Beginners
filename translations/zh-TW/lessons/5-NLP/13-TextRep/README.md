# 將文字表示為張量

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## 文字分類

在本節的前半部分，我們將聚焦於 <strong>文字分類</strong> 任務。我們將使用 [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) 資料集，其中包含如下的新聞文章：

* 類別：科學/科技
* 標題：肯塔基州公司獲補助研究胜肽 (美聯社)
* 內文：美聯社－一家由路易斯維爾大學化學研究人員創立的公司，獲得一筆補助，用於開發……

我們的目標是根據文字，將這則新聞分類至其中一個類別。

## 文字表示方式

如果我們想使用神經網路解決自然語言處理 (NLP) 任務，就需要某種方法將文字表示為張量。電腦早已使用 ASCII 或 UTF-8 等編碼，將文字字元表示為數字，再對應到螢幕上的字型。

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/zh-TW/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [圖片來源](https://www.seobility.net/en/wiki/ASCII)

身為人類，我們理解每個字母 <strong>代表的意思</strong>, 以及所有字元如何組合成句子中的詞語。然而，電腦本身並不具備這種理解能力，神經網路必須在訓練過程中學習其意義。

因此，在表示文字時，我們可以採用不同的方法：

* <strong>字元層級表示法</strong>, 將文字中的每個字元視為一個數字來表示。假設文字語料庫中有 *C* 種不同字元，則單字 *Hello* 會表示為 5x*C* 張量。每個字母都會以獨熱編碼對應到張量中的一欄。
* <strong>詞彙層級表示法</strong>, 我們會建立一個包含文字中所有單字的 <strong>詞彙表</strong> 再使用獨熱編碼表示單字。這種方法在某種程度上更好，因為單一字母本身意義不大，因此使用較高層次的語意概念——詞語——可以簡化神經網路的任務。然而，由於字典規模龐大，我們必須處理高維度的稀疏張量。

無論採用哪種表示法，我們首先都需要將文字轉換為一連串的 <strong>詞元</strong>, 每個詞元可以是字元、單字，有時甚至是單字的一部分。接著，我們通常會使用 <strong>詞彙表</strong>, 將詞元轉換為數字，再透過獨熱編碼將這個數字輸入神經網路。

## N 元語法

在自然語言中，單字的確切意義只能根據上下文判斷。例如， <em>神經網路</em> 和 <em>捕魚網</em> 的意思完全不同。考量這點的一種方法，是以詞語配對為基礎建立模型，並將詞語配對視為獨立的詞彙詞元。如此一來，句子 <em>我喜歡去釣魚</em> 就會表示為以下詞元序列： *我 喜歡*, *喜歡 去*, *去 釣魚*, <em>釣魚</em>. 這種方法的問題在於，字典規模會大幅增加，而且像 <em>去釣魚</em> 和 <em>去購物</em> 這樣的組合會以不同詞元表示；儘管動詞相同，它們並沒有任何語意上的相似性。  

在某些情況下，我們也可以考慮使用三元語法——由三個詞語組成的組合。因此，這種方法通常稱為 **N 元語法**. 此外，將 N 元語法用於字元層級表示法也很合理；在這種情況下，N 元語法大致會對應到不同的音節。

## 詞袋與 TF/IDF

在解決文字分類等任務時，我們需要能以一個固定大小的向量表示文字，並將其作為最終密集分類器的輸入。最簡單的方法之一，就是合併所有個別的單字表示法，例如將它們相加。如果我們將每個單字的獨熱編碼相加，最後會得到一個頻率向量，顯示每個單字在文字中出現的次數。這種文字表示法稱為 <strong>詞袋</strong> (BoW).

<img src="../../../../../translated_images/zh-TW/bow.3811869cff59368d.webp" width="90%"/>

> 圖片由作者提供

詞袋基本上會表示文字中出現了哪些單字，以及各自出現的次數；這確實能很好地指出文字的主題。例如，政治新聞文章可能會包含「 <em>總統</em> 和 <em>國家</em>, 」等詞語，而科學出版物則可能會出現「 <em>對撞機</em>, <em>發現</em>, 」等詞語。因此，在許多情況下，詞頻可以很好地反映文字內容。

詞袋的問題在於，某些常見詞語，例如 <em>和</em>, <em>是</em>, 」等，會出現在大多數文本中，而且頻率最高，掩蓋了真正重要的詞語。我們可以考量詞語在整個文件集合中的出現頻率，降低這些詞語的重要性。這就是 TF/IDF 方法背後的主要概念，相關內容會在本課附帶的筆記本中詳細介紹。

然而，這些方法都無法充分考量文字的 <strong>語意</strong> 。要做到這點，我們需要更強大的神經網路模型，稍後會在本節中討論。

## ✍️ 練習：文字表示

請繼續透過以下筆記本學習：

* [使用 PyTorch 進行文字表示](TextRepresentationPyTorch.ipynb)
* [使用 TensorFlow 進行文字表示](TextRepresentationTF.ipynb)

## 結論

到目前為止，我們已學習如何提高不同詞語頻率權重的技術。然而，這些技術無法表示意義或順序。正如著名語言學家 J. R. Firth 在 1935 年所說：「一個詞語的完整意義總是取決於上下文；任何脫離上下文的意義研究都不能被認真看待。」稍後在課程中，我們會學習如何使用語言建模擷取文字中的上下文資訊。

## 🚀 挑戰

試著使用詞袋和不同的資料模型完成其他練習。你可以參考這個 [Kaggle 競賽](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## 複習與自學

在 [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [作業：筆記本](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->