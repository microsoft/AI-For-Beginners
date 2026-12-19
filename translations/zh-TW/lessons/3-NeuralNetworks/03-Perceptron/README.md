# 神經網路簡介：感知器

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/5)

1957 年，康乃爾航空實驗室的 Frank Rosenblatt 首次嘗試實作類似現代神經網路的系統之一。這是一種名為「Mark-1」的硬體實作，旨在辨識三角形、正方形和圓形等基本幾何圖形。

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/zh-TW/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/zh-TW/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> 圖片 [摘自維基百科](https://en.wikipedia.org/wiki/Perceptron)

輸入影像以 20x20 的光電池陣列表示，因此神經網路有 400 個輸入和一個二元輸出。簡單的網路包含一個神經元，也稱為 <strong>閾值邏輯單元</strong>. 神經網路的權重就像電位器，必須在訓練階段手動調整。

> ✅ 電位器是一種讓使用者能夠調整電路電阻的裝置。

> 《紐約時報》當時如此描述感知器： *一台電子電腦的雛形， [the Navy] 人們預期它將能行走、說話、看見、書寫、自我複製，並且意識到自身的存在.*

## 感知器模型

假設我們的模型中有 N 個特徵，此時輸入向量的大小為 N。感知器是一種 <strong>二元分類</strong> 模型，也就是說，它能區分兩類輸入資料。我們假設對於每個輸入向量 x，感知器的輸出會是 +1 或 -1，取決於所屬的類別。輸出會使用以下公式計算：

y(x) = f(w<sup>T</sup>x)

其中 f 是階躍活化函數

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/zh-TW/activation-func.b4924007c7ce7764.webp"/>

## 訓練感知器

若要訓練感知器，我們需要找出一個權重向量 w，讓大多數值都能正確分類，也就是使 <strong>誤差</strong>. 達到最小。此誤差 E 定義如下，稱為 <strong>感知器準則</strong> 其方式如下：

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

其中：

* 總和僅包含導致分類錯誤的訓練資料點 i
* x<sub>i</sub> 是輸入資料，而 t<sub>i</sub> 則依負例或正例分別為 -1 或 +1。

此準則視為權重 w 的函數，我們需要將其最小化。通常會使用一種稱為 <strong>梯度下降</strong> 的方法，從某些初始權重 w<sup>(0)</sup>開始，然後在每個步驟中依照以下公式更新權重：

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

此處 &eta; 是所謂的 <strong>學習率</strong>, 而 &nabla;E(w) 表示 <strong>梯度</strong> E 的梯度。計算出梯度後，我們會得到

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

以下是以 Python 撰寫的演算法：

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

## 結論

在本課程中，你學習了感知器這種二元分類模型，以及如何使用權重向量訓練它。

## 🚀 挑戰

如果你想嘗試自行建構感知器，請試試 [雙類別平均感知器元件參考](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) 中的 [Azure ML 設計工具](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## 複習與自學

若要了解如何使用感知器解決簡單問題及現實生活中的問題，並繼續學習，請前往 [感知器](Perceptron.ipynb) 筆記本。

這裡還有一篇有趣的 [感知器相關文章](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) 也值得一讀。

## [作業](lab/README.md)

在本課程中，我們實作了用於二元分類任務的感知器，並用它來區分兩個手寫數字。在這個實驗中，你需要完整解決數字分類問題，也就是判斷給定影像最可能對應哪個數字。

* [操作說明](lab/README.md)
* [筆記本](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->