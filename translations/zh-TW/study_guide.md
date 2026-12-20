# 學習指南

本指南可協助你規劃 AI for Beginners 課程的學習進度。內容說明從哪裡開始、每堂課要做什麼、預計花多少時間，以及如何判斷自己已準備好進入下一個階段。本指南不能取代課程內容；每堂課的頁面和筆記本才是最準確的資訊來源。

連結檢查：本指南中的連結已於 2026 年 12 月 11 日檢查。

相關頁面： [課程 README](./README.md)、 [疑難排解指南](./troubleshoot.md)以及 [設定指南](./lessons/0-course-setup/setup.md).

## 目錄

- [選擇你的學習路徑](#choose-your-path)
- [開始之前](#before-you-begin)
- [學習路徑](#learning-path)
- [學習建議](#study-tips)
- [持續學習](#keep-learning)
- [常見問題](#common-problems)

## 選擇你的學習路徑

選擇最符合你情況的那一列。你隨時可以更換學習路徑。

| 如果你是…… | 從這裡開始 | 接著 |
| -- | -- | -- |
| AI 初學者 | [第 1 課](./lessons/1-Intro/README.md)，接著依序按照 [學習路徑](#learning-path) 進行 | 一次學一堂課。完成測驗，並做每堂課的一個筆記本。 |
| 時間有限 | 以下的 [快速學習路徑](#fast-track) 。 | 稍後再回來完成跳過的課程。 |
| 已熟悉機器學習 | [已經了解 ML？](#already-know-ml) 。 | 快速瀏覽已熟悉的課程。遇到新的筆記本時再停下來完成。 |
| 沒有 GPU 或雲端帳戶 | [沒有 GPU，也沒有雲端帳戶？](#no-gpu-no-cloud-account) 。 | 從本機開始。開始學習不需要帳戶。 |
| 在 TensorFlow 和 PyTorch 之間做選擇 | [TensorFlow 還是 PyTorch？](#tensorflow-or-pytorch) 。 | 選一個，並持續使用。 |
| 對代管語言模型感興趣 | [本機或代管模型](#local-or-hosted-ai-models) 。 | 先完成核心課程。代管模型是選修內容。 |

### AI 初學者

1. 閱讀本指南的 [開始之前](#before-you-begin) 一節。
2. 可選的暖身練習： [適合初學者的範例](./examples/README.md) 是簡短、可獨立執行的程式。請在該頁確認所需的 Python 版本。課程筆記本需要 Python 3.11 或 3.12。
3. 從第 1 課開始，依照 [學習路徑](#learning-path) 進行。課程規劃為 12 週，每週約兩堂課，但你也可以放慢進度。

### 快速學習路徑

這個順序以同一條主軸貫穿課程：神經網路基礎、視覺、文字、語言模型和倫理。它會略過符號式課程、自建框架課程，以及後續的視覺課程。

| 順序 | 課程 | 列入快速學習路徑的原因 |
| -- | -- | -- |
| 1 | [第 1 課：AI 簡介與歷史](./lessons/1-Intro/README.md) | 提供理解其他內容所需的詞彙。 |
| 2 | [第 3 課：感知器](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | 你的第一個可訓練模型。 |
| 3 | [第 5 課：框架簡介與過度擬合](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | 介紹你選擇的框架和過度擬合。 |
| 4 | [第 7 課：卷積神經網路](./lessons/4-ComputerVision/07-ConvNets/README.md) | 現代影像模型背後的核心概念。 |
| 5 | [第 8 課：預訓練網路與遷移學習](./lessons/4-ComputerVision/08-TransferLearning/README.md) | 重用現有模型是大多數專案的起點。 |
| 6 | [第 13 課：文字表示法](./lessons/5-NLP/13-TextRep/README.md) | 文字如何轉換成數字。 |
| 7 | [第 14 課：嵌入](./lessons/5-NLP/14-Embeddings/README.md) | 將詞語表示為向量。 |
| 8 | [第 16 課：循環神經網路](./lessons/5-NLP/16-RNN/README.md) | 用於序列的模型。 |
| 9 | [第 18 課：Transformer](./lessons/5-NLP/18-Transformers/README.md) | 目前語言模型背後的架構。 |
| 10 | [第 20 課：預訓練大型語言模型](./lessons/5-NLP/20-LangModels/README.md) | 使用預訓練語言模型。 |
| 11 | [第 24 課：AI 倫理與負責任的 AI](./lessons/7-Ethics/README.md) | 不要跳過這一課。 |

整個課程的預估時間：約 12 到 21 小時，不包含實驗。估算方式詳見 [開始之前](#before-you-begin).

### 已經了解 ML？

你可以從課程中途開始。課程會建立在第 III 節的概念之上 (神經網路)，因此請先快速瀏覽第 3 到第 5 課。第 5 課會介紹框架筆記本，讓你迅速熟悉課程使用 TensorFlow 或 PyTorch 的方式。

| 你的目標 | 從這裡開始 | 備註 |
| -- | -- | -- |
| 電腦視覺 | [第 7 課：卷積神經網路](./lessons/4-ComputerVision/07-ConvNets/README.md) | 第 6 課介紹 OpenCV 影像處理。如果你還沒使用過 OpenCV，請完成這一課。 |
| 自然語言處理 | [第 13 課：文字表示法](./lessons/5-NLP/13-TextRep/README.md) | 請先閱讀 [NLP 區段 README](./lessons/5-NLP/README.md) 。其中列出程式庫使用上的注意事項。 |
| 語言模型 | [第 18 課：Transformer](./lessons/5-NLP/18-Transformers/README.md)，接著是 [第 20 課](./lessons/5-NLP/20-LangModels/README.md) | 第 14 課和第 16 課可提供實用的背景知識。 |
| 強化學習、基因演算法或代理程式 | [第 VI 節](./lessons/6-Other/21-GeneticAlgorithms/README.md) | 這些課程大多不依賴其他課程內容。 |

### 沒有 GPU，也沒有雲端帳戶

你可以在自己的電腦上完成整個課程。 [如何執行程式碼](./lessons/0-course-setup/how-to-run.md) 頁面說明，不需要 Azure 帳戶、訂閱或模型 API 金鑰也能跟著學習。

- 從前面的課程開始。這些課程使用小型範例。
- 後續的視覺和 NLP 課程會訓練較大型的模型。課程文字指出，有些工作「無法輕易在 CPU 上完成」 (第 8 課)；NLP 區段 README 也建議使用 GPU 來處理大型模型。訓練速度很慢時，可以使用較小的選項 (請參閱 [學習建議](#study-tips)) ，或閱讀筆記本中儲存的輸出結果，不必重新執行。
- 在原生 Windows 上，TensorFlow 2.11 及更新版本不支援 CUDA GPU。如何執行頁面建議使用 WSL2、Linux，或以 CPU 執行。
- Binder 會封鎖部分網路存取，因此需要下載資料集或模型的筆記本可能無法在 Binder 上執行。
- 有免費的 GPU 選項，例如 Google Colab，但開始學習並不需要 GPU。

### TensorFlow 還是 PyTorch？

大多數課程都提供兩種版本的筆記本。第 5 課說明，你可以選擇偏好的框架，只完成相應的筆記本。至少要完整閱讀一個版本，因為筆記本也包含理論內容。

| 課程 | 提供內容 |
| -- | -- |
| 2, 3, 4, 6, 21 | 沒有 PyTorch 和 TensorFlow 版本之分。這些筆記本不會匯入這兩種框架。 |
| 5 | PyTorch、搭配 Keras 的 TensorFlow (低階)，以及 Keras (高階). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | 一個 PyTorch 筆記本和一個 TensorFlow 筆記本。 |
| 8 | PyTorch 和 TensorFlow 遷移學習。「對抗貓」筆記本僅提供 TensorFlow 版本。 |
| 11 | 兩個教授不同內容的筆記本。TensorFlow 版本介紹簡易的方塊方法，以及 Keras 中的邊界框迴歸。PyTorch 版本會建立 IoU、非極大值抑制和平均精確率，並執行預訓練偵測器。兩個都要讀。 |
| 19 | 僅提供 TensorFlow 版本。 |
| 20 | 僅提供 PyTorch 版本。 |
| 23, 24 | 不使用框架。第 23 課使用 NetLogo。第 24 課是閱讀課程。 |

安裝任何內容之前，請先查看課程頁面。例如，NLP 課程使用不同的需求檔，分別供 PyTorch 和 TensorFlow 筆記本使用；而 TensorFlow 命名實體辨識筆記本需要先從 Kaggle 下載資料集。

### 本機或代管 AI 模型

這與 [課程 README](./README.md).

| | 本機路徑 (從這裡開始) | 代管路徑 (選修) |
| -- | -- | -- |
| 模型執行位置 | 在你的電腦上 | 在你自己的 Microsoft Foundry 專案中 |
| 所需項目 | 不需要 Azure 帳戶、訂閱或 API 金鑰 | Azure 訂閱和 Microsoft Entra ID 登入 |
| 費用 | 使用你自己的硬體 | 使用可能會產生費用 |
| 模型管理者 | 你 | 服務提供者。服務會依照公布的時程淘汰模型。 |

核心課程不需要使用代管路徑。第 20 課的範例筆記本會在本機執行模型。代管模型課程是選修內容： [MAI 影像模型實驗](./lessons/4-ComputerVision/X1-MAIVision/README.md) 需要 Azure 帳戶，每張影像都會產生費用，而且尚未經過即時服務測試。如果你要嘗試代管模型，請先查看 [淘汰時程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ，並參閱課程以了解目前使用的模型。

## 開始之前

### 需要具備的知識

- **Python 基礎.** 你應該能閱讀簡短的指令碼，並了解變數、迴圈、函式和清單。不需要是專家。
- **中學程度的數學.** 平均值、簡單機率和圖表概念就足以開始。課程會逐步說明其餘內容，包括梯度下降。
- **好奇心.** 你會修改程式碼並觀察結果。

本課程不會教授深奧的數學。README 提供了一本教科書作為延伸參考。

### 設定你的電腦

1. 閱讀 [開始使用本課程教材](./lessons/0-course-setup/setup.md).
2. 依照 [如何執行程式碼](./lessons/0-course-setup/how-to-run.md)進行。本機路徑會使用 miniconda 和名為 `ai4beg`.
3. 的環境。請使用 Python 3.11 或 3.12。 [疑難排解指南](./troubleshoot.md) 指出，固定版本的 Keras、TensorFlow 和 Gensim 無法安裝在較舊或較新的 Python 版本上。
4. 如「如何執行」頁面所建議，請將相依性不相容的課程分別放在不同環境中。

如果你暫時不想安裝任何軟體，可以在 GitHub 上閱讀課程，並查看筆記本中儲存的輸出結果。

### 本指南中程度標籤的意義

課程本身沒有標示程度。本指南使用三種標籤作為規劃參考：

| 標籤 | 意義 |
| -- | -- |
| 初學者 | 主要是閱讀和修改少量程式碼。在筆記型電腦上執行速度很快。 |
| 中階 | 你會訓練模型或處理較大型的資料集。請預留等待時間。 |
| 進階 | 需要額外程式庫或大型下載檔案；使用 GPU 會有很大幫助。 |

### 時間估算說明

本指南中的所有時間都是規劃用的估算值，並非保證。這些範圍是根據課程的閱讀量和筆記本數量估算而來，假設你會：

- 閱讀課程頁面並完成測驗：20 到 40 分鐘。
- 完成一個筆記本：45 到 90 分鐘。
- 實驗：另加 1 到 3 小時。

上述時間不包含設定、下載資料集和模型，以及耗時較長的訓練程序。實際所需時間取決於你的硬體。

### 測驗

每堂課都有課前測驗和課後測驗。這些測驗不會造成太大壓力。課前測驗可幫助你準備課程主題，課後測驗則有助於複習。所有測驗都位於 [線上測驗應用程式](https://ff-quizzes.netlify.app/)中，每堂課也都附有專屬連結。你也可以從 `etc/quiz-app` 資料夾 [課程 README](./README.md#quizzes) 所述，在本機執行測驗應用程式。

### 可能產生費用的項目

- 在自己的電腦上完成核心課程不需要付費服務。
- 代管模型路徑是選修內容，可能會向你的 Azure 訂閱收費。MAI 影像實驗會按每張影像收費。
- 雲端 GPU 電腦 (例如 Azure 虛擬機器) 也可能會向你收費。請先確認價格，並在完成後關閉機器。

## 學習路徑

此路徑依照課程各區段編排。每個表格中的「請完成」列出該課程資料夾中的活動。標示為 <strong>選修</strong> 或 <strong>額外</strong> 的項目可以跳過。

每堂課都適用 [自學步驟](./lessons/0-course-setup/setup.md) 中的學習流程：

1. 進行課前測驗。
2. 閱讀課程頁面。
3. 執行筆記本，並嘗試其中的挑戰。
4. 進行課後測驗。
5. 如果有實驗或作業，請完成它。

### 階段 1：基礎 (第 1 和第 2 課)

**目標:** 了解 AI 是什麼、如何發展，以及符號式 AI 如何表示知識。

**準備事項:** 閱讀第 1 課不需要任何設定。第 2 課有筆記本，請先完成 [設定](#set-up-your-computer) 再開始。

| 順序 | 課程 | 要做的事 | 框架 | 預估時間 |
| -- | -- | -- | -- | -- |
| 1 | [AI 的介紹與歷史](./lessons/1-Intro/README.md) | 測驗、閱讀、挑戰。作業 (選做): [遊戲創作馬拉松](./lessons/1-Intro/assignment.md)，以及一篇短文。 | 無 | 20 到 40 分鐘，短文另需約 1 小時 |
| 2 | [知識表示與專家系統](./lessons/2-Symbolic/README.md) | 測驗、閱讀。筆記本： [動物](./lessons/2-Symbolic/Animals.ipynb) (專家系統), [家族本體](./lessons/2-Symbolic/FamilyOntology.ipynb), [概念圖](./lessons/2-Symbolic/MSConceptGraph.ipynb)。作業 (選做): [建立本體](./lessons/2-Symbolic/assignment.md). | 無 | 三個筆記本共需 2 到 4 小時 |

**檢核點.** 符合以下條件即可繼續：

- 說明弱 AI 與強 AI 的差異，並描述圖靈測試。
- 分辨 AI 的由上而下方法與由下而上方法。
- 說明專家系統中正向推論與反向推論的差異。
- 描述什麼是本體，並舉一個簡單的例子。

### 階段 2：神經網路 (第 3 到第 5 課)

**目標:** 親手建立神經網路，再了解框架如何讓這件事更簡單。學習辨識過度擬合。

**準備事項:** 電腦上已能使用 Python 和 Jupyter。現在選擇 TensorFlow 或 PyTorch。

| 順序 | 課程 | 要做的事 | 框架 | 預估時間 |
| -- | -- | -- | -- | -- |
| 3 | [感知器](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | 測驗、閱讀、 [感知器筆記本](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb)。實驗： [多類別分類](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | 一個筆記本 | 1 到 2 小時，實驗另需 1 到 3 小時 |
| 4 | [多層感知器與建立自己的框架](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | 測驗、閱讀、 [自製框架筆記本](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb)。實驗： [使用自己的框架處理 MNIST](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | 一個筆記本 | 1 到 2 小時，實驗另需 1 到 3 小時 |
| 5 | [框架入門與過度擬合](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | 測驗、閱讀。以下擇一： [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [使用 Keras 的 TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb)，或 [Keras (高階)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb)。實驗： [使用 PyTorch 或 TensorFlow 進行分類](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch、TensorFlow、Keras | 1.5 到 3 小時，實驗另需 1 到 3 小時 |

此 [章節概覽](./lessons/3-NeuralNetworks/README.md) 介紹神經元模型。如果想加快進度，第 5 課指出可以略過低階筆記本，直接進入高階筆記本。

**檢核點.** 符合以下條件即可繼續：

- 將人工神經元描述為輸入、權重與啟動函數。
- 用自己的話說明梯度下降和反向傳播的作用。
- 使用 MNIST 數字資料集訓練模型，並回報其準確率。
- 說明如何偵測過度擬合，並說出一種降低過度擬合的方法。

### 階段 3：電腦視覺 (第 6 到第 12 課，以及額外內容)

**目標:** 處理影像：對影像進行處理、分類、生成、物件偵測及像素標記。

**準備事項:** 熟悉階段 2 的檢核點。本階段有數個筆記本會下載資料集或預訓練模型。

| 順序 | 課程 | 要做的事 | 框架 | 預估時間 |
| -- | -- | -- | -- | -- |
| 6 | [電腦視覺入門。OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV 筆記本](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb)。實驗： [使用光流偵測移動](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 到 2 小時，實驗另需 1 到 3 小時 |
| 7 | [卷積神經網路](./lessons/4-ComputerVision/07-ConvNets/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb)。閱讀： [CNN 架構](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)。實驗： [寵物臉部](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch、TensorFlow | 1 到 2 小時，實驗另需 1 到 3 小時 |
| 8 | [預訓練網路與遷移學習](./lessons/4-ComputerVision/08-TransferLearning/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb)。閱讀： [訓練技巧](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md)。額外內容： [對抗貓](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow)。實驗： [Oxford 寵物](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch、TensorFlow | 1.5 到 3 小時，實驗另需 1 到 3 小時 |
| 9 | [自動編碼器與 VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb)。作業是 TensorFlow 筆記本結尾的任務。 | PyTorch、TensorFlow | 1 到 2 小時 |
| 10 | [生成對抗網路與風格轉換](./lessons/4-ComputerVision/10-GANs/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb)。選做： [風格轉換](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch、TensorFlow | 1.5 到 3 小時 |
| 11 | [物件偵測](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | 兩個筆記本各有不同的教學內容： [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) 和 [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb)。實驗： [頭部偵測](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch、TensorFlow | 每個筆記本需 1 到 2 小時，實驗另需 1 到 3 小時 |
| 12 | [語意分割。U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb)。實驗： [人體分割](./lessons/4-ComputerVision/12-Segmentation/lab/README.md)，需要從 Kaggle 手動下載資料集。 | PyTorch、TensorFlow | 1 到 2 小時，實驗另需 1 到 3 小時 |
| 選做 | [使用 MAI 影像模型生成及編輯影像](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI 筆記本](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb)。在託管環境中執行，需要 Azure 帳戶，每張影像都會產生費用，且未經即時驗證。請參閱課程以了解目前使用的模型。 | 託管模型 | 1 到 2 小時，另需設定 Azure |
| 額外內容 | [多模態網路、CLIP 與 VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP 筆記本](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | 請參閱課程 | 1 到 2 小時 |

本階段備註：

- 第 15 課也提供 [使用 Gensim 訓練 Word2Vec 和 FastText](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb)。此課程會訓練你自己的向量，並在新聞分類器中比較它們。請使用其 [獨立的需求套件](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) 搭配 Python 3.11 或 3.12。
- 《 [第 9 課 README](./lessons/4-ComputerVision/09-Autoencoders/README.md) 》指出，TensorFlow 筆記本中的 VAE 區段使用 Keras 3 不支援的舊版 API，並改為提供 Keras 範例。
- 《 [第 11 課 README](./lessons/4-ComputerVision/11-ObjectDetection/README.md) 》將 YOLO 文章標示為歷史資料。閱讀文章以了解相關概念。
- MAI 實驗會建立及編輯影像。它不會分類或偵測影像，因此不能取代第 7 到第 12 課。

**檢核點.** 符合以下條件即可繼續：

- 使用 OpenCV 載入影像，並套用簡單的濾鏡或操作。
- 說明卷積網路的濾波器有何作用，以及什麼是金字塔架構。
- 描述遷移學習，並使用預訓練網路作為特徵擷取器。
- 說明生成器與判別器如何相互對抗地進行訓練。
- 定義 IoU 和非極大值抑制，並說明分割比偵測多了什麼。

### 階段 4：自然語言處理 (第 13 到第 20 課)

**目標:** 將文字轉換為數值、學習詞嵌入，接著從循環網路進階到 Transformer 和語言模型。

**準備事項:** 安裝任何內容之前，請先閱讀 [NLP 章節 README](./lessons/5-NLP/README.md) 。其中說明了程式庫的注意事項和 GPU 記憶體使用技巧。文件指出，課程的需求套件檔案已過時，不應未經修改就直接安裝。

| 順序 | 課程 | 要做的事 | 框架 | 預估時間 |
| -- | -- | -- | -- | -- |
| 13 | [文字表示法。BoW 與 TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb)。作業： [筆記本](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch、TensorFlow | 1 到 2 小時 |
| 14 | [嵌入。Word2Vec 與 GloVe](./lessons/5-NLP/14-Embeddings/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb)。作業： [筆記本](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch、TensorFlow | 1 到 2 小時 |
| 15 | [語言建模](./lessons/5-NLP/15-LanguageModeling/README.md) | 一個 CBoW 筆記本： [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb)。實驗： [訓練 skip-gram 模型](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch、TensorFlow | 1 到 2 小時，實驗另需 1 到 3 小時 |
| 16 | [循環神經網路](./lessons/5-NLP/16-RNN/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb)。作業： [筆記本](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch、TensorFlow | 1 到 2 小時 |
| 17 | [生成式循環網路](./lessons/5-NLP/17-GenerativeNetworks/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb)。實驗： [以單字為單位生成文字](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch、TensorFlow | 1 到 2 小時，實驗另需 1 到 3 小時 |
| 18 | [Transformer 與 BERT](./lessons/5-NLP/18-Transformers/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb)。作業： [請參閱課程](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch、TensorFlow | 1 到 2 小時 |
| 19 | [命名實體辨識](./lessons/5-NLP/19-NER/README.md) | [NER 筆記本](./lessons/5-NLP/19-NER/NER-TF.ipynb)。實驗： [醫療實體](./lessons/5-NLP/19-NER/lab/README.md)，需要在註冊後下載資料集。 | 僅限 TensorFlow | 1 到 2 小時，實驗另需 1 到 3 小時 |
| 20 | [預訓練大型語言模型](./lessons/5-NLP/20-LangModels/README.md) | [GPT 筆記本](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb)。此筆記本會在本機執行模型。課程中介紹的託管方式為選擇性內容。 | 僅限 PyTorch | 1 到 2 小時 |

本階段備註：

- 第 20 課將數個模型列為歷史內容。這些模型展示了該領域的發展歷程。若要使用目前的託管模型，請參閱課程及其連結的退役時程。
- NLP 區段的 README 建議大型模型使用 GPU，並提供 GPU 記憶體問題的處理建議。

**檢核.** 如果你能做到以下各項，就可以繼續：

- 將句子轉換成詞袋或 TF-IDF 向量，並說明 TF-IDF 為何會降低常見詞彙的權重。
- 說明詞嵌入是什麼，並使用預先訓練的詞嵌入。
- 描述循環單元和 LSTM 如何記住先前的詞。
- 概略說明自我注意力，並說明 BERT 與循環網路有何不同。
- 說明困惑度衡量什麼，以及本機模型和託管模型有何不同。

### 階段 5：其他技術 (第 21 至 23 課)

**目標:** 了解神經網路主流以外的方法：演化、獎勵學習和多代理程式。

**先備知識:** 第 21 和 23 課不太需要先前階段的知識。第 22 課則以神經網路課程為基礎。

| 順序 | 課程 | 學習內容 | 框架 | 預估時間 |
| -- | -- | -- | -- | -- |
| 21 | [遺傳演算法](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [遺傳演算法筆記本](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb)。作業： [丟番圖方程式](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | 一個筆記本 | 1 至 2 小時 |
| 22 | [深度強化學習](./lessons/6-Other/22-DeepRL/README.md) | 一個 CartPole 筆記本： [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) 或 [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb)。實驗： [訓練 Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch、TensorFlow | 1.5 至 3 小時，實驗另加 1 至 3 小時 |
| 23 | [多代理程式系統](./lessons/6-Other/23-MultiagentSystems/README.md) | 閱讀與 NetLogo 模型。作業： [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | 無 | 1 至 2 小時 |

第 22 課會使用 Gymnasium。試過政策梯度或演員－評論家筆記本後，請將其與 [PyTorch 中的深度 Q 網路](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb)比較；後者會學習每個動作的價值。請預留額外時間執行 400 個訓練回合。在螢幕上繪製環境需要額外的程式庫和顯示器。單次使用固定種子的執行結果，無法證明多次執行時的可靠性。

**檢核.** 如果你能做到以下各項，就可以繼續：

- 描述遺傳演算法的步驟：族群、選擇、交配和突變。
- 用自己的話說明強化學習中的政策和獎勵是什麼。
- 執行 Gymnasium 環境，並描述代理程式觀察到什麼、執行什麼動作。
- 描述 NetLogo 模型模擬的內容及其限制。

### 階段 6：倫理 (第 24 課)

**目標:** 了解負責任 AI 的原則，以及這些原則為何對你建構的內容很重要。

**先備知識:** 課程文字提到，此時你幾乎已完成課程，因此最好將這一課排在最後。你也可以依個人喜好提早閱讀。

| 順序 | 課程 | 學習內容 | 框架 | 預估時間 |
| -- | -- | -- | -- | -- |
| 24 | [AI 倫理與負責任 AI](./lessons/7-Ethics/README.md) | 測驗、閱讀，以及供自學使用的 Microsoft Learn 連結學習路徑。 | 無 | 20 至 40 分鐘 |

**檢核.** 如果你能做到以下各項，就可以完成課程：

- 列出課程中的六項負責任 AI 原則，並為每項舉例。
- 說明為何僅平衡資料並不能確保公平性。
- 說出 Responsible AI Toolbox 中的兩項工具。

## 學習建議

1. **重新啟動並全部執行.** 信任筆記本的內容之前，請重新啟動核心，並從頭執行每個儲存格。如何執行頁面建議這麼做，因為舊的輸出結果無法顯示目前的程式碼是否能正常運作。
2. **一次只改一項.** 許多筆記本都包含要求你調整程式碼的挑戰。一次只變更一項設定，執行程式，並記下變更之處。
3. **記錄學習歷程.** 每堂課後寫下三行：你學到什麼、哪些地方不懂，以及接下來想嘗試什麼。
4. **完成測驗.** 第一個測驗會告訴你需要留意什麼。第二個測驗則會檢視你記住了哪些內容。
5. **選擇一個框架.** 課程提到你可以選擇一個框架來學習。中途切換會讓比較變得困難。
6. **訓練速度慢時，改用較小的選項.** 疑難排解指南建議使用範例資料；NLP README 則建議在記憶體不足時縮小小批次大小。如果等不及，可以閱讀筆記本中已儲存的輸出結果。
7. **執行前先閱讀.** 執行程式碼前先檢查，不要載入來自不可信來源的筆記本或模型檔案。
8. **分開管理環境.** 如果課程需要不同版本的程式庫，請建立新的環境。不要升級課程環境中的所有套件。

## 持續學習

### Microsoft Learn

課程 README 連結到以下模組和集合：

- [本課程的 Microsoft Learn 集合](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [TensorFlow 電腦視覺入門](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [TensorFlow 自然語言處理入門](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [落實負責任 AI 原則與實務](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [開始使用 Azure 上的 AI 應用程式和代理程式](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [在 Microsoft Foundry 中開發生成式 AI 應用程式](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### 其他課程計畫

課程 README 列出同一團隊提供的相關課程。以下是很好的後續學習選擇：

| 如果你想學習…… | 請試試 |
| -- | -- |
| 傳統機器學習 | [初學者機器學習](https://aka.ms/ml-beginners) |
| 資料處理 | [初學者資料科學](https://aka.ms/datascience-beginners) |
| 生成式 AI 應用程式 | [生成式 AI 初學者指南](https://github.com/microsoft/generative-ai-for-beginners) |
| 代理程式 | [初學者 AI 代理程式](https://github.com/microsoft/ai-agents-for-beginners) |
| 模型內容通訊協定 | [初學者 MCP](https://github.com/microsoft/mcp-for-beginners) |

完整清單請參閱 [課程 README](./README.md) 中的「其他課程計畫」一節。

### 社群

- 加入 [Microsoft Foundry Discord 伺服器](https://discord.gg/nTYy5BXMWG) 認識其他學習者。
- 在 [Microsoft Foundry 開發人員論壇](https://aka.ms/foundry/forum).
- 加入 [課程討論](https://github.com/microsoft/AI-For-Beginners/discussions) 或 [回報問題](https://github.com/microsoft/AI-For-Beginners/issues) ，如果你發現錯誤的話。

## 常見問題

以下條目收錄於 [疑難排解指南](./troubleshoot.md)。請先從該指南開始，依照步驟處理。

| 如果你遇到…… | 請參閱 |
| -- | -- |
| `ModuleNotFoundError` 或匯入錯誤，或 Python 版本不正確 | Python 環境問題 (第 2 項) |
| `jupyter: command not found` | 未安裝 Jupyter (第 3 項) |
| 版本衝突或套件不相容警告 | 相依性版本衝突 (第 4 項) |
| 缺少設定，或設定值 `KeyError` 未設定 | 未設定環境變數 (第 5 項) |
| 無法開啟的筆記本 | 筆記本無法開啟或執行 (第 6 項) |
| 核心終止或重新啟動，或記憶體不足 | 核心當機或凍結 (第 7 項) |
| 筆記本執行緩慢 | 筆記本執行緩慢 (第 8 項) |
| 複製失敗 | 無法正確複製存放庫 (第 1 項) |

還是無法解決？請先搜尋 [現有問題](https://github.com/microsoft/AI-For-Beginners/issues) ，再提出新問題，並附上課程名稱和完整錯誤訊息。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->