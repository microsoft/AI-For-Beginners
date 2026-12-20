# 神經網絡簡介：感知器

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/5)

1957 年，康奈爾航空實驗室的 Frank Rosenblatt 首次嘗試實作類似現代神經網絡的系統。這是一個名為「Mark-1」的硬件實作，旨在識別三角形、正方形和圓形等基本幾何圖形。

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/zh-HK/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/zh-HK/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> 圖片 [來自維基百科](https://en.wikipedia.org/wiki/Perceptron)

輸入圖像由 20x20 光電池陣列表示，因此神經網絡有 400 個輸入和一個二元輸出。簡單的網絡包含一個神經元，亦稱為一個 <strong>閾值邏輯單元</strong>. 神經網絡的權重就像電位器一樣，需要在訓練階段手動調整。

> ✅ 電位器是一種讓使用者調整電路電阻的裝置。

> 《紐約時報》當時如此報道感知器： *一部電子計算機的雛形， [the Navy] 預期將能夠行走、說話、看見、書寫、自我複製，並意識到自己的存在.*

## 感知器模型

假設我們的模型有 N 個特徵，在這種情況下，輸入向量的大小為 N。感知器是一種 <strong>二元分類</strong> 模型，即它可以區分兩類輸入資料。我們假設對於每個輸入向量 x，感知器的輸出會是 +1 或 -1，視乎所屬類別而定。輸出會使用以下公式計算：

y(x) = f(w<sup>T</sup>x)

其中 f 是階躍激活函數

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/zh-HK/activation-func.b4924007c7ce7764.webp"/>

## 訓練感知器

要訓練感知器，我們需要找出一個權重向量 w，使大部分值都能正確分類，即令 <strong>誤差</strong>. 最小。誤差 E 定義如下： <strong>感知器準則</strong> 如下：

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

其中：

* 總和只包括導致錯誤分類的訓練資料點 i
* x<sub>i</sub> 是輸入資料，而 t<sub>i</sub> 對於負例和正例，分別為 -1 或 +1。

這個準則被視為權重 w 的函數，我們需要將其最小化。通常會使用一種稱為 <strong>梯度下降</strong> 的方法，先從一些初始權重 w<sup>(0)</sup>開始，然後在每一步根據以下公式更新權重：

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

其中 &eta; η <strong>學習率</strong>, 而 &nabla;E(w) 表示 <strong>梯度</strong> E。計算出梯度後，我們會得到

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Python 中的算法如下：

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## 總結

本課中，你學習了感知器這種二元分類模型，以及如何使用權重向量訓練它。

## 🚀 挑戰

如果你想嘗試建立自己的感知器，可以試試 [兩類別平均感知器元件參考資料](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) 中的 [Azure ML 設計工具](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## 複習與自學

如要了解如何使用感知器解決簡單問題和現實問題，並繼續學習，請前往 [感知器](Perceptron.ipynb) 筆記本。

另外，這篇 [有關感知器的文章](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) 也很有趣。

## [作業](lab/README.md)

本課中，我們實作了用於二元分類任務的感知器，並用它來區分兩個手寫數字。在這個實驗中，你要完整解決數字分類問題，即判斷哪個數字最有可能對應某張圖像。

* [操作說明](lab/README.md)
* [筆記本](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->