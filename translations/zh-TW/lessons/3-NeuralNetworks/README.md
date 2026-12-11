# 神經網路簡介

![神經網路簡介內容摘要塗鴉](../../../../translated_images/zh-TW/ai-neuralnetworks.1c687ae40bc86e83.webp)

如同我們在引言中所討論的，實現智慧的方法之一是訓練一個 <strong>電腦模型</strong> 或是 <strong>人工大腦</strong>. 自 20 世紀中葉以來，研究人員嘗試了各種數學模型，直到近年來，這個方向才證明極為成功。這類大腦的數學模型稱為 <strong>神經網路</strong>.

> 有時神經網路也稱為 <em>人工神經網路</em>, （ANN），以表示我們談論的是模型，而非真實的神經元網路。

## 機器學習

神經網路是更廣泛領域的一部分，該領域稱為 <strong>機器學習</strong>, 其目標是利用資料訓練能夠解決問題的電腦模型。機器學習是人工智慧的重要部分，不過本課程不會涵蓋傳統機器學習。

> 請參閱我們另外開設的 **[初學者的機器學習](http://github.com/microsoft/ml-for-beginners)** 課程，以深入了解傳統機器學習。

在機器學習中，我們假設手上有一些範例資料集 **X**, 以及對應的輸出值 **Y**. 範例通常是由以下項目組成的 N 維向量： <strong>特徵</strong>, 而輸出則稱為 <strong>標籤</strong>.

我們將探討兩種最常見的機器學習問題：

* <strong>分類</strong>, 我們需要將輸入物件分類為兩個或多個類別。
* <strong>迴歸</strong>, 我們需要為每個輸入樣本預測一個數值。

> 將輸入與輸出表示為張量時，輸入資料集是一個大小為 M&times;×N 的矩陣，其中 M 是樣本數，N 是特徵數。輸出標籤 Y 是大小為 M 的向量。

本課程將只著重於神經網路模型。

## 神經元模型

從生物學中我們知道，大腦由神經細胞組成，這些細胞稱為 (神經元)，每個神經元都有多個「輸入」 (樹突) 以及單一的「輸出」 (軸突)。樹突和軸突都能傳導電訊號，而兩者之間的連結——稱為突觸——可呈現不同程度的導電性，並由神經傳導物質調節。

![神經元模型](../../../../translated_images/zh-TW/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![神經元模型](../../../../translated_images/zh-TW/artneuron.1a5daa88d20ebe6f.webp)
----|----
真實神經元 *([圖片](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) 取自維基百科)* | 人工神經元 *(作者提供的圖片)*

因此，最簡單的神經元數學模型包含數個輸入 X<sub>1</sub>、……、X<sub>N</sub> 以及輸出 Y，還有一系列權重 W<sub>1</sub>、……、W<sub>N</sub>。輸出的計算方式如下：

<img src="../../../../translated_images/zh-TW/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

其中 f 是某種非線性的 <strong>活化函數</strong>.

> 早期的神經元模型記載於經典論文 [《神經活動中內在觀念的邏輯演算》](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) ，由 Warren McCullock 和 Walter Pitts 於 1943 年提出。Donald Hebb 在其著作《[《行為的組織：一種神經心理學理論》](https://books.google.com/books?id=VNetYrB8EBoC)》中提出了這些網路的訓練方法。

## 本節內容

本節將介紹：
* [感知器](03-Perceptron/README.md)，最早用於雙類別分類的神經網路模型之一
* [多層網路](04-OwnFramework/README.md) ，並附有配套的筆記本 [如何建立自己的框架](04-OwnFramework/OwnFramework.ipynb)
* [神經網路框架](05-Frameworks/README.md)，並搭配以下筆記本： [PyTorch](05-Frameworks/IntroPyTorch.ipynb) 和 [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [過度擬合](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->