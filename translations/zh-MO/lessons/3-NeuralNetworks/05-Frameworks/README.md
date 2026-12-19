# 神經網絡框架

正如我們已經學過的，要有效率地訓練神經網絡，我們需要做好兩件事：

* 對張量進行運算，例如相乘、相加，以及計算 sigmoid 或 softmax 等函數
* 計算所有表達式的梯度，以進行梯度下降最佳化

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/9)

雖然 `numpy` 程式庫可以完成第一部分，但我們需要某種機制來計算梯度。在 [我們的框架](../04-OwnFramework/OwnFramework.ipynb) 中，我們必須在上一節開發的框架裡，於 `backward` 方法中手動編寫所有導數函數；該方法會執行反向傳播。理想情況下，框架應讓我們可以計算 <em>任何表達式</em> 只要是我們能夠定義的。

另一個重要之處是能夠在 GPU 或其他專用運算單元上執行計算，例如 [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit)。深度神經網絡的訓練需要進行 <em>大量</em> 計算，而能夠在 GPU 上將這些計算平行化非常重要。

> ✅ 將 <strong>平行化</strong> 一項計算，就是同時執行其中互相獨立的部分，例如在 GPU 內的多個處理單元上，或在多部裝置上執行。

兩個廣泛使用的神經網絡框架是 [TensorFlow](https://www.tensorflow.org/) 和 [PyTorch](https://pytorch.org/)。兩者都提供張量運算和自動微分功能。 [Keras](https://keras.io/keras_3/) 提供更高階的模型建構和訓練 API；Keras 3 可使用 TensorFlow、PyTorch 或 JAX 作為後端。 [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) 提供適用於 PyTorch 的高階訓練工具。

低階 API | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
高階 API| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 亦可在 PyTorch 或 JAX 上執行，因此此表列出的是通常的配搭，並非唯一選擇。

**兩個框架的低階 API** 讓你可以建構所謂的 <strong>計算圖</strong>. 此圖定義了如何根據給定的輸入參數計算輸出 (通常是損失函數) ，並可在有 GPU 可用時，將計算交由 GPU 執行。框架亦提供函數來對此計算圖進行微分並計算梯度，之後可用於最佳化模型參數。

**高階 API** 讓神經網絡的建構和訓練更容易。簡單的模型可以由一系列層組成，而較複雜的模型則可以有分支或共用層。Keras 提供一個 `fit` 方法；其他程式庫可能會以不同方式安排其訓練介面。

高階 API 讓你可以非常快速地建構常見的神經網絡，而無須費心處理大量細節。同時，低階 API 對訓練過程提供更大的控制權，因此在研究中，尤其是處理新的神經網絡架構時，經常會用到低階 API。

亦要明白，你可以同時使用這兩種 API。例如，你可以使用低階 API 開發自己的網絡層架構，然後在以高階 API 建構和訓練的較大型網絡中使用它。又或者，你可以使用高階 API 將網絡定義為一系列層，然後使用自己的低階訓練迴圈進行最佳化。兩種 API 都使用相同的基礎概念，而且設計上可以很好地配合使用。

## 學習

在本課程中，大部分內容都會同時提供 PyTorch 和 TensorFlow 版本。你可以選擇自己偏好的框架，只學習相應的筆記本。如果你不確定應該選擇哪個框架，可以閱讀網上有關 **PyTorch 與 TensorFlow 的比較**. 的討論。你亦可以看看兩個框架，以加深了解。

在可行情況下，我們會為了簡單起見使用高階 API。不過，我們認為從根本了解神經網絡的運作方式非常重要，因此一開始會使用低階 API 和張量。若你想快速開始，不想花太多時間學習這些細節，則可以略過相關內容，直接學習高階 API 的筆記本。

## ✍️ 練習：框架

請繼續使用以下筆記本學習：

低階 API | [TensorFlow+Keras 筆記本](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
高階 API| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

掌握這些框架後，讓我們重溫過度擬合的概念。

# 過度擬合

過度擬合是機器學習中極為重要的概念，正確理解它非常重要!

請考慮以下問題：如何近似以下圖表中的 5 個點 (以 `x` 表示):

![線性](../../../../../translated_images/zh-MO/overfit1.f24b71c6f652e59e.webp) | ![過度擬合](../../../../../translated_images/zh-MO/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**線性模型，2 個參數** | **非線性模型，7 個參數**
訓練誤差 = 5.3 | 訓練誤差 = 0
驗證誤差 = 5.1 | 驗證誤差 = 20

* 左圖顯示了一條不錯的直線近似。由於參數數量恰當，模型正確掌握了點的分佈規律。
* 右圖中的模型能力過強。由於我們只有 5 個點，而模型有 7 個參數，因此模型可以調整至穿過所有點，使訓練誤差變為 0。然而，這會妨礙模型理解資料背後的正確模式，因此驗證誤差非常高。

在模型的複雜程度 (參數數量) 與訓練樣本數量之間取得適當平衡非常重要。

## 過度擬合的成因

  * 訓練資料不足
  * 模型能力過強
  * 輸入資料中的雜訊過多

## 如何偵測過度擬合

如上圖所示，訓練誤差非常低而驗證誤差很高，便可判斷有過度擬合。一般而言，在訓練期間，訓練誤差和驗證誤差都會開始下降；但到了某個時候，驗證誤差可能會停止下降並開始上升。這表示出現過度擬合，亦說明我們大概應在此時停止訓練 (或至少為模型儲存一個快照).

![過度擬合](../../../../../translated_images/zh-MO/Overfitting.408ad91cd90b4371.webp)

## 如何防止過度擬合

如果你發現出現過度擬合，可以採取以下其中一種做法：

 * 增加訓練資料量
 * 降低模型的複雜程度
 * 使用某種 [正則化技術](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md)，例如 [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout)，我們稍後會探討這項技術。

## 過度擬合與偏差－方差權衡

過度擬合其實是統計學中一個更普遍問題的例子，稱為 [偏差－方差權衡](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff)。如果我們考慮模型中可能的誤差來源，可以看到兩種誤差：

* <strong>偏差誤差</strong> 是由於演算法未能正確掌握訓練資料之間的關係所造成。這可能是因為模型的能力不足 (<strong>欠擬合</strong>).
* <strong>方差誤差</strong>, 則是模型擬合了輸入資料中的雜訊，而非有意義的關係所造成 (<strong>過度擬合</strong>).

從偏差－方差的角度來看，高方差模型會擬合訓練資料中的雜訊，因此訓練誤差可能會持續下降，而驗證誤差則開始上升。 <strong>提早停止</strong> 是指在驗證誤差不再改善時結束訓練。正則化是另一種減少過度擬合的方法。兩者都不能保證模型一定能很好地泛化。

## 總結

本課堂中，你學習了兩個最受歡迎的 AI 框架 TensorFlow 和 PyTorch 的不同 API 之間的差異。此外，你亦學習了一個非常重要的主題：過度擬合。

## 🚀 挑戰

在隨附的筆記本底部，你會找到一些「任務」；請完成筆記本中的任務。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## 複習與自學

請就以下主題作一些研究：

- TensorFlow
- PyTorch
- 過度擬合

請思考以下問題：

- TensorFlow 和 PyTorch 有甚麼分別？
- 過度擬合和欠擬合有甚麼分別？

## [作業](lab/README.md)

在此實驗中，你需要使用 PyTorch 或 TensorFlow，以單層及多層全連接網絡解決兩個分類問題。

* [說明](lab/README.md)
* [筆記本](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->