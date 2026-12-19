# 神經網絡簡介

![神經網絡簡介內容的塗鴉摘要](../../../../translated_images/zh-HK/ai-neuralnetworks.1c687ae40bc86e83.webp)

正如我們在引言中討論過，實現智能的方法之一是訓練一個 <strong>電腦模型</strong> 或一個 <strong>人工大腦</strong>. 自20世紀中葉起，研究人員嘗試了不同的數學模型，直至近年，這個方向才證實極為成功。這些大腦的數學模型稱為 <strong>神經網絡</strong>.

> 有時神經網絡亦稱為 <em>人工神經網絡</em>, 即 ANNs，以表示我們談論的是模型，而非真正的神經元網絡。

## 機器學習

神經網絡是更大範疇的一部分，這個範疇稱為 <strong>機器學習</strong>, 其目標是利用數據訓練能夠解決問題的電腦模型。機器學習是人工智能的重要一環，但本課程不會涵蓋傳統機器學習。

> 請瀏覽我們獨立的 **[初學者機器學習](http://github.com/microsoft/ml-for-beginners)** 課程，進一步了解傳統機器學習。

在機器學習中，我們假設有一些樣本數據集 **X**, 以及相應的輸出值 **Y**. 樣本通常是由以下項目組成的 N 維向量： <strong>特徵</strong>, 而輸出則稱為 <strong>標籤</strong>.

我們會探討兩種最常見的機器學習問題：

* <strong>分類</strong>, 我們需要將輸入物件分類到兩個或以上的類別。
* <strong>回歸</strong>, 我們需要為每個輸入樣本預測一個數值。

> 若將輸入和輸出表示為張量，輸入數據集就是一個大小為 M&times;×N 的矩陣，其中 M 是樣本數目，而 N 是特徵數目。輸出標籤 Y 是一個大小為 M 的向量。

在本課程中，我們只會專注於神經網絡模型。

## 神經元模型

從生物學可知，我們的大腦由神經細胞組成，這些細胞稱為 (神經元)，每個神經元都有多個「輸入」，即 (樹突) ，以及一個「輸出」，即 (軸突)樹突和軸突都可以傳導電訊號，而兩者之間稱為突觸的連接，其導電能力各有不同，並受神經傳遞物質調節。

![神經元模型](../../../../translated_images/zh-HK/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![神經元模型](../../../../translated_images/zh-HK/artneuron.1a5daa88d20ebe6f.webp)
----|----
真實神經元 *([圖片](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) 取自維基百科)* | 人工神經元 *(圖片由作者提供)*

因此，最簡單的神經元數學模型包含若干輸入 X<sub>1</sub>、……、X<sub>N</sub> 以及一個輸出 Y，還有一系列權重 W<sub>1</sub>、……、W<sub>N</sub>。輸出的計算方式如下：

<img src="../../../../translated_images/zh-HK/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

其中 f 是某個非線性的 <strong>激活函數</strong>.

> 早期的神經元模型載於經典論文 [《神經活動中內在觀念的邏輯演算》](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) 由 Warren McCullock 和 Walter Pitts 於 1943 年撰寫。Donald Hebb 在其著作《[《行為的組織：神經心理學理論》](https://books.google.com/books?id=VNetYrB8EBoC)》中提出了訓練這些網絡的方法。

## 本節內容

本節將會介紹：
* [感知器](03-Perceptron/README.md)，最早期用於二元分類的神經網絡模型之一
* [多層網絡](04-OwnFramework/README.md) ，並附有配套筆記本 [如何建立自己的框架](04-OwnFramework/OwnFramework.ipynb)
* [神經網絡框架](05-Frameworks/README.md)，並附有以下筆記本： [PyTorch](05-Frameworks/IntroPyTorch.ipynb) 和 [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [過度擬合](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->