# 神經網絡框架

正如我們之前所學，要有效率地訓練神經網絡，我們需要做好兩件事：

* 對張量進行運算，例如相乘、相加，以及計算 sigmoid 或 softmax 等函數
* 計算所有表示式的梯度，以進行梯度下降最佳化

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/9)

雖然 `numpy` 程式庫可以處理第一部分，但我們需要某種機制來計算梯度。在 [我們的框架](../04-OwnFramework/OwnFramework.ipynb) 中，我們在上一節開發的框架，需要在 `backward` 方法中手動編寫所有導數函數。這個方法會進行反向傳播。理想情況下，框架應讓我們可以計算 <em>任何表示式</em> 的梯度，只要該表示式是我們可以定義的。

另一件重要的事，是能夠在 GPU 或其他專用運算單元上進行運算，例如 [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit)。深度神經網絡訓練需要進行 <em>大量</em> 運算，因此能夠在 GPU 上平行處理這些運算非常重要。

> ✅ 將運算 <strong>平行化</strong> 即是同時執行互相獨立的部分，例如使用 GPU 內的多個處理單元，或跨多部裝置執行。

兩個廣泛使用的神經網絡框架是 [TensorFlow](https://www.tensorflow.org/) 和 [PyTorch](https://pytorch.org/)。兩者都提供張量運算和自動微分功能。 [Keras](https://keras.io/keras_3/) 提供較高層次的模型建構和訓練 API；Keras 3 可以使用 TensorFlow、PyTorch 或 JAX 作為其後端。 [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) 為 PyTorch 提供較高層次的訓練工具。

低階 API | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
高階 API| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 也可以在 PyTorch 或 JAX 上執行，因此此表顯示的是通常的配搭，而不是唯一的配搭。

**兩個框架的低階 API** 都讓你可以建構所謂的 <strong>計算圖</strong>. 這個圖定義如何計算輸出 (通常是損失函數) 以及如何使用給定的輸入參數計算輸出，並可在有 GPU 的情況下交由 GPU 運算。你可以使用相關函數對計算圖進行微分並計算梯度，然後用來最佳化模型參數。

**高階 API** 令建構和訓練神經網絡更容易。簡單的模型可以由一連串層組成，較複雜的模型則可以包含分支或共用層。Keras 提供一個 `fit` 方法；其他程式庫的訓練介面可能採用不同的組織方式。

高階 API 讓你毋須處理大量細節，便能迅速建構典型的神經網絡。同時，低階 API 對訓練過程提供更多控制，因此在研究中廣泛使用，尤其是處理新的神經網絡架構時。

同樣重要的是，要明白你可以同時使用兩種 API。例如，你可以使用低階 API 開發自己的網絡層架構，然後在以高階 API 建構和訓練的大型網絡中使用它。你也可以使用高階 API，以一連串層來定義網絡，然後使用自己的低階訓練迴圈進行最佳化。兩種 API 都使用相同的基本概念，而且設計上可以互相配合。

## 學習

在本課程中，大部分內容都同時提供 PyTorch 和 TensorFlow 版本。你可以選擇慣用的框架，只學習相應的筆記簿。如果不確定應該選擇哪個框架，可以在網上閱讀一些關於 **PyTorch 與 TensorFlow 的比較**. 你也可以了解兩個框架，以加深認識。

在可行情況下，為求簡單，我們會使用高階 API。不過，我們認為由淺入深了解神經網絡的運作方式很重要，因此一開始會使用低階 API 和張量。不過，如果你想快速上手，不想花太多時間學習這些細節，可以跳過相關內容，直接學習高階 API 的筆記簿。

## ✍️ 練習：框架

請繼續使用以下筆記簿學習：

低階 API | [TensorFlow+Keras 筆記簿](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
高階 API| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

掌握這些框架後，讓我們重溫過度擬合的概念。

# 過度擬合

過度擬合是機器學習中極為重要的概念，正確理解它非常重要!

考慮以下問題：如何近似下圖中由 (表示的 `x` 五個點):

![線性](../../../../../translated_images/zh-HK/overfit1.f24b71c6f652e59e.webp) | ![過度擬合](../../../../../translated_images/zh-HK/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**線性模型，2 個參數** | **非線性模型，7 個參數**
訓練誤差 = 5.3 | 訓練誤差 = 0
驗證誤差 = 5.1 | 驗證誤差 = 20

* 左圖中，我們看到一條理想的直線近似。由於參數數量恰當，模型能正確掌握各點的分佈模式。
* 右圖中的模型能力過強。由於我們只有 5 個點，而模型有 7 個參數，它可以調整至穿過所有點，令訓練誤差變為 0。然而，這會令模型無法理解資料背後的正確模式，因此驗證誤差非常高。

在模型的豐富程度 (參數數量) 和訓練樣本數量之間取得適當平衡非常重要。

## 過度擬合的成因

  * 訓練資料不足
  * 模型能力過強
  * 輸入資料中的雜訊太多

## 如何偵測過度擬合

正如上圖所示，訓練誤差非常低而驗證誤差偏高，即表示可能出現過度擬合。一般來說，在訓練期間，我們會看到訓練誤差和驗證誤差都開始下降，然後在某個時候，驗證誤差可能會停止下降並開始上升。這就是過度擬合的徵兆，也表示我們可能應該在此時停止訓練 (或至少儲存模型的快照).

![過度擬合](../../../../../translated_images/zh-HK/Overfitting.408ad91cd90b4371.webp)

## 如何防止過度擬合

如果你發現出現過度擬合，可以採取以下其中一種做法：

 * 增加訓練資料量
 * 降低模型的複雜程度
 * 使用某種 [正則化技術](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md)，例如 [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout)，我們稍後會探討這種技術。

## 過度擬合與偏差－方差權衡

過度擬合其實是統計學中一個更普遍問題的例子，稱為 [偏差－方差權衡](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff)。如果考慮模型中可能的誤差來源，我們可以看到兩種誤差：

* <strong>偏差誤差</strong> 是由於演算法未能正確掌握訓練資料之間的關係所造成。這可能是因為模型能力不足 (<strong>欠擬合</strong>).
* <strong>方差誤差</strong>, 是由於模型擬合了輸入資料中的雜訊，而非有意義的關係所造成 (<strong>過度擬合</strong>).

以偏差－方差的角度來看，高方差模型會擬合訓練資料中的雜訊，因此訓練誤差可能持續下降，而驗證誤差則開始上升。 <strong>提早停止</strong> 是指在驗證誤差不再改善時結束訓練。正則化是另一種減少過度擬合的方法。兩者都不能保證模型一定能良好地泛化。

## 總結

在本課中，你了解了兩個最受歡迎的 AI 框架 TensorFlow 和 PyTorch 各種 API 之間的差異。此外，你也學習了一個非常重要的主題：過度擬合。

## 🚀 挑戰

在隨附的筆記簿底部，你會找到「tasks」；請完成筆記簿中的任務。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## 複習及自學

請研究以下主題：

- TensorFlow
- PyTorch
- 過度擬合

請思考以下問題：

- TensorFlow 和 PyTorch 有甚麼分別？
- 過度擬合和欠擬合有甚麼分別？

## [作業](lab/README.md)

在這個實驗中，你需要使用 PyTorch 或 TensorFlow，以單層和多層全連接網絡解決兩個分類問題。

* [說明](lab/README.md)
* [筆記簿](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->