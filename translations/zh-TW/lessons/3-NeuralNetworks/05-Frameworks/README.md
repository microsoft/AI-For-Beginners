# 神經網路架構

如我們先前所學，要有效率地訓練神經網路，需要做到兩件事：

* 對張量進行運算，例如相乘、相加，以及計算 sigmoid 或 softmax 等函數
* 計算所有運算式的梯度，以便進行梯度下降最佳化

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/9)

雖然 `numpy` 函式庫可以完成第一部分，但我們需要某種機制來計算梯度。在 [我們的架構](../04-OwnFramework/OwnFramework.ipynb) 中，我們在前一節開發的架構必須在 `backward` 方法中手動編寫所有導數函數，而這個方法會執行反向傳播。理想情況下，架構應該讓我們能夠計算 <em>任何運算式</em> 的梯度，只要是我們能定義的運算式即可。

另一個重要的需求是能夠在 GPU 或其他專用運算單元上執行運算，例如 [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit)。深度神經網路的訓練需要 <em>大量</em> 運算，因此能夠在 GPU 上平行處理這些運算非常重要。

> ✅ 將 <strong>平行化</strong> 運算，就是同時執行彼此獨立的部分，例如在 GPU 內的多個處理單元上，或跨多個裝置執行。

兩種廣泛使用的神經網路架構是 [TensorFlow](https://www.tensorflow.org/) 和 [PyTorch](https://pytorch.org/)。兩者都提供張量運算和自動微分功能。 [Keras](https://keras.io/keras_3/) 提供較高階的模型建構與訓練 API；Keras 3 可使用 TensorFlow、PyTorch 或 JAX 作為其後端。 [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) 提供 PyTorch 的高階訓練工具。

低階 API | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
高階 API| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 也能在 PyTorch 或 JAX 上執行，因此此表顯示的是常見的搭配方式，而非唯一的搭配方式。

**兩種架構中的低階 API** 都能讓你建構所謂的 <strong>計算圖</strong>. 這個圖定義了如何計算輸出 (通常是損失函數) 並使用給定的輸入參數；若有 GPU，也可以將計算交由 GPU 執行。架構中也有函數可以對計算圖進行微分並計算梯度，接著便可用於最佳化模型參數。

**高階 API** 讓神經網路的建構與訓練更加容易。簡單的模型可以由一連串的層組成，較複雜的模型則可以有分支或共用層。Keras 提供 `fit` 方法；其他函式庫可能會以不同方式組織其訓練介面。

高階 API 可讓你快速建構常見的神經網路，不必煩惱許多細節。另一方面，低階 API 能讓你更充分掌控訓練流程，因此在研究新的神經網路架構時經常會使用低階 API。

同時使用兩種 API 也很重要。例如，你可以使用低階 API 開發自己的網路層架構，再將它放入以高階 API 建構並訓練的大型網路中。或者，你可以使用高階 API 將網路定義為一連串的層，再以自己的低階訓練迴圈進行最佳化。兩種 API 都使用相同的基礎概念，而且設計上能夠相輔相成。

## 學習

在本課程中，大部分內容都同時提供 PyTorch 和 TensorFlow 版本。你可以選擇偏好的架構，只學習相應的筆記本。如果不確定該選哪種架構，可以上網閱讀一些關於 **PyTorch 與 TensorFlow 的比較**. 你也可以兩種架構都試用看看，以加深了解。

在可行的情況下，我們會使用高階 API 以簡化操作。不過，我們認為了解神經網路的底層運作方式很重要，因此一開始會使用低階 API 和張量進行操作。但如果你想快速開始，不想花太多時間學習這些細節，可以略過這些內容，直接進入高階 API 的筆記本。

## ✍️ 練習：架構

請繼續學習以下筆記本：

低階 API | [TensorFlow+Keras 筆記本](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
高階 API| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

熟悉這些架構後，讓我們回顧過度擬合的概念。

# 過度擬合

過度擬合是機器學習中極為重要的概念，務必正確理解!

請思考以下問題：如何逼近 5 個點 (以 `x` 表示在下方圖表中的樣子):

![線性](../../../../../translated_images/zh-TW/overfit1.f24b71c6f652e59e.webp) | ![過度擬合](../../../../../translated_images/zh-TW/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**線性模型，2 個參數** | **非線性模型，7 個參數**
訓練誤差 = 5.3 | 訓練誤差 = 0
驗證誤差 = 5.1 | 驗證誤差 = 20

* 左側顯示的是良好的直線逼近。由於參數數量恰到好處，模型正確掌握了點的分布模式。
* 右側的模型則過於強大。因為我們只有 5 個點，而模型有 7 個參數，所以模型可以調整到穿過所有點，使訓練誤差降為 0。然而，這會使模型無法理解資料背後的正確模式，因此驗證誤差非常高。

在模型的複雜程度 (參數數量) 與訓練樣本數量之間取得適當平衡非常重要。

## 過度擬合的原因

  * 訓練資料不足
  * 模型過於強大
  * 輸入資料中的雜訊過多

## 如何偵測過度擬合

如上圖所示，訓練誤差非常低而驗證誤差很高時，就可能是過度擬合。通常在訓練期間，訓練誤差和驗證誤差一開始都會逐漸下降，但到了某個時候，驗證誤差可能會停止下降並開始上升。這就是過度擬合的徵兆，也表示我們可能應該在此時停止訓練 (或至少為模型建立一個快照).

![過度擬合](../../../../../translated_images/zh-TW/Overfitting.408ad91cd90b4371.webp)

## 如何避免過度擬合

如果發現有過度擬合的情況，可以採取以下其中一種做法：

 * 增加訓練資料量
 * 降低模型的複雜度
 * 使用某種 [正則化技術](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md)例如 [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout)我們稍後會介紹這項技術。

## 過度擬合與偏差－變異取捨

過度擬合其實是統計學中一個更一般問題的例子，稱為 [偏差－變異取捨](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff)。若考量模型可能的誤差來源，可以看到兩種誤差：

* <strong>偏差誤差</strong> 是因為演算法無法正確掌握訓練資料之間的關係所造成。可能的原因是模型不夠強大，導致 (<strong>欠擬合</strong>).
* <strong>變異誤差</strong>, 則是模型逼近輸入資料中的雜訊，而非有意義的關係所造成 (<strong>過度擬合</strong>).

以偏差－變異的角度來看，高變異的模型會擬合訓練資料中的雜訊，因此訓練誤差可能持續下降，而驗證誤差卻開始上升。 <strong>提早停止</strong> 是指在驗證誤差不再改善時結束訓練。正則化是另一種降低過度擬合的方法。但兩者都無法保證模型能良好地泛化。

## 結論

在本課程中，你學到了兩種最受歡迎的 AI 架構 TensorFlow 和 PyTorch 的各種 API 之間的差異。此外，你也學到了過度擬合這個非常重要的主題。

## 🚀 挑戰

隨附的筆記本底部有「tasks」；請完成筆記本中的各項任務。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## 複習與自學

請針對以下主題進行研究：

- TensorFlow
- PyTorch
- 過度擬合

請思考以下問題：

- TensorFlow 和 PyTorch 有什麼差異？
- 過度擬合和欠擬合有什麼差異？

## [作業](lab/README.md)

在這個實驗中，你需要使用 PyTorch 或 TensorFlow，透過單層與多層全連接網路解決兩個分類問題。

* [操作說明](lab/README.md)
* [筆記本](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->