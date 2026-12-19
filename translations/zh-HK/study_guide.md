# 學習指南

本指南可幫助你規劃 AI for Beginners 課程的學習進度，說明從哪裏開始、每堂課要做甚麼、預留多少時間，以及如何判斷自己已準備好進入下一階段。本指南不會取代課程內容；每堂課的頁面和筆記本才是最準確的資料來源。

連結檢查：本指南中的連結已於 2026 年 12 月 11 日檢查。

相關頁面： [課程 README](./README.md)、 [疑難排解指南](./troubleshoot.md)和 [設定指南](./lessons/0-course-setup/setup.md).

## 目錄

- [選擇你的學習路線](#choose-your-path)
- [開始之前](#before-you-begin)
- [學習路徑](#learning-path)
- [學習提示](#study-tips)
- [繼續學習](#keep-learning)
- [常見問題](#common-problems)

## 選擇你的學習路線

選擇最符合你情況的一列。你隨時可以更改學習路線。

| 如果你是…… | 從這裏開始 | 然後 |
| -- | -- | -- |
| AI 初學者 | [第 1 課](./lessons/1-Intro/README.md)，然後按 [學習路徑](#learning-path) 依次學習 | 一次學一課。完成測驗，並做每課的一個筆記本。 |
| 時間有限 | 以下的 [快速路線](#fast-track) ，稍後再回來學習跳過的課程。 | 之後再學習跳過的課程。 |
| 已熟悉機器學習 | [已經了解 ML？](#already-know-ml) 請參閱下文 | 略讀你已熟悉的課程。遇到新內容時，停下來完成相關筆記本。 |
| 沒有 GPU 或雲端帳戶 | [沒有 GPU，也沒有雲端帳戶](#no-gpu-no-cloud-account) 請參閱下文 | 從本機開始。你不需要帳戶也可以開始。 |
| 在 TensorFlow 和 PyTorch 之間作選擇 | [TensorFlow 還是 PyTorch？](#tensorflow-or-pytorch) 請參閱下文 | 選一個，並一直使用它。 |
| 想了解託管語言模型 | [本機或託管模型](#local-or-hosted-ai-models) 請參閱下文 | 先完成核心課程。託管模型屬於選修內容。 |

### AI 初學者

1. 閱讀本指南的 [開始之前](#before-you-begin) 一節。
2. 選修預備練習： [適合初學者的範例](./examples/README.md) 是一些簡短、獨立的程式。請查看該頁面列出的 Python 版本要求。課程筆記本需要 Python 3.11 或 3.12。
3. 從第 1 課開始，按 [學習路徑](#learning-path) 學習。課程規劃為 12 週，每週約兩課，但你可以按自己的步調學習。

### 快速路線

此學習次序以一條主線貫穿課程：神經網絡基礎、視覺、文字、語言模型和倫理。這條路線會跳過符號式課程、自建框架課程，以及後面的視覺課程。

| 次序 | 課程 | 列入快速路線的原因 |
| -- | -- | -- |
| 1 | [第 1 課：AI 簡介與歷史](./lessons/1-Intro/README.md) | 提供學習其他內容所需的詞彙。 |
| 2 | [第 3 課：感知器](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | 你的第一個可訓練模型。 |
| 3 | [第 5 課：框架簡介與過度擬合](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | 介紹你選用的框架和過度擬合。 |
| 4 | [第 7 課：卷積神經網絡](./lessons/4-ComputerVision/07-ConvNets/README.md) | 現代影像模型背後的核心概念。 |
| 5 | [第 8 課：預訓練網絡與遷移學習](./lessons/4-ComputerVision/08-TransferLearning/README.md) | 大部分專案都是從重用現有模型開始。 |
| 6 | [第 13 課：文字表示](./lessons/5-NLP/13-TextRep/README.md) | 文字如何轉化為數字。 |
| 7 | [第 14 課：嵌入](./lessons/5-NLP/14-Embeddings/README.md) | 以向量表示詞語。 |
| 8 | [第 16 課：循環神經網絡](./lessons/5-NLP/16-RNN/README.md) | 用於序列的模型。 |
| 9 | [第 18 課：Transformer](./lessons/5-NLP/18-Transformers/README.md) | 現今語言模型背後的架構。 |
| 10 | [第 20 課：預訓練大型語言模型](./lessons/5-NLP/20-LangModels/README.md) | 使用預訓練語言模型。 |
| 11 | [第 24 課：AI 倫理與負責任的 AI](./lessons/7-Ethics/README.md) | 不要跳過這課。 |

整個學習次序的時間估算：約 12 至 21 小時，不包括實驗。估算方式詳見 [開始之前](#before-you-begin).

### 已經了解 ML？

你可以從課程中途開始。各課會逐步建基於第 III 節的概念 (神經網絡)，因此請先略讀第 3 至 5 課。第 5 課會介紹框架筆記本，讓你快速熟悉課程採用的 TensorFlow 或 PyTorch 風格。

| 你的目標 | 從這裏開始 | 備註 |
| -- | -- | -- |
| 電腦視覺 | [第 7 課：卷積神經網絡](./lessons/4-ComputerVision/07-ConvNets/README.md) | 第 6 課介紹 OpenCV 影像處理。如果你未用過 OpenCV，請學習這課。 |
| 自然語言處理 | [第 13 課：文字表示](./lessons/5-NLP/13-TextRep/README.md) | 先閱讀 [NLP 部分 README](./lessons/5-NLP/README.md) ，當中列出各程式庫的注意事項。 |
| 語言模型 | [第 18 課：Transformer](./lessons/5-NLP/18-Transformers/README.md)，然後學習 [第 20 課](./lessons/5-NLP/20-LangModels/README.md) | 第 14 課和第 16 課會提供實用背景知識。 |
| 強化學習、遺傳算法或智能體 | [第 VI 節](./lessons/6-Other/21-GeneticAlgorithms/README.md) | 這些課程大致上各自獨立，不依賴其他課程。 |

### 沒有 GPU，也沒有雲端帳戶

你可以在自己的電腦上完成整個課程。 [如何執行程式碼](./lessons/0-course-setup/how-to-run.md) 頁面指出，你不需要 Azure 帳戶、訂閱或模型 API 金鑰也可以跟着學習。

- 從前面的課程開始。它們使用小型範例。
- 後面的視覺和 NLP 課程會訓練較大的模型。課程內容指出，有些工作「無法輕易在 CPU 上完成」 (第 8 課)；NLP 部分的 README 亦建議使用 GPU 執行大型模型。如果訓練速度太慢，請使用較小的選項 (參閱 [學習提示](#study-tips)) ，或閱讀筆記本中已儲存的輸出，而不要重新執行。
- 在原生 Windows 上，TensorFlow 2.11 及更新版本不支援 CUDA GPU。如何執行程式碼頁面建議使用 WSL2、Linux，或以 CPU 執行。
- Binder 會封鎖部分網絡存取，因此需要下載資料集或模型的筆記本可能無法在 Binder 上執行。
- 有免費 GPU 選項，例如 Google Colab，但開始學習並不需要使用它們。

### TensorFlow 還是 PyTorch？

大部分課程都提供兩種版本的筆記本。第 5 課指出，你可以選擇偏好的框架，只學習相應的筆記本。請至少完整閱讀一個版本，因為筆記本亦包含理論內容。

| 課程 | 提供的內容 |
| -- | -- |
| 2, 3, 4, 6, 21 | 沒有 PyTorch 和 TensorFlow 之分。這些筆記本不會匯入任何一個框架。 |
| 5 | PyTorch、使用 Keras 的 TensorFlow (低階)，以及 Keras (高階). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | 一個 PyTorch 筆記本和一個 TensorFlow 筆記本。 |
| 8 | PyTorch 和 TensorFlow 遷移學習。「Adversarial Cat」筆記本只提供 TensorFlow 版本。 |
| 11 | 兩個筆記本各有不同教學內容。TensorFlow 版本介紹天真平鋪方法和 Keras 中的邊界框回歸。PyTorch 版本則建立 IoU、非極大值抑制和 Average Precision，並執行預訓練偵測器。兩個都要閱讀。 |
| 19 | 只提供 TensorFlow。 |
| 20 | 只提供 PyTorch。 |
| 23, 24 | 不使用框架。第 23 課使用 NetLogo。第 24 課是閱讀內容。 |

安裝任何東西之前，請先查看課程頁面。例如，NLP 課程會分別為 PyTorch 和 TensorFlow 筆記本提供 requirements 檔案，而 TensorFlow 命名實體識別筆記本需要先從 Kaggle 下載資料集。

### 本機或託管 AI 模型

此處的安排與 [課程 README](./README.md).

| | 本機路線 (從這裏開始) | 託管路線 (選修) |
| -- | -- | -- |
| 模型執行位置 | 你的電腦 | 你自己的 Microsoft Foundry 專案 |
| 所需項目 | 不需要 Azure 帳戶、訂閱或 API 金鑰 | Azure 訂閱和 Microsoft Entra ID 登入 |
| 費用 | 你自己的硬件 | 使用服務可能會產生費用 |
| 模型由誰管理 | 你 | 服務供應商。模型會按已公布的時間表退役。 |

核心課程不需要使用託管路線。第 20 課的示例筆記本會在本機執行模型。託管模型課程屬於選修內容： [MAI 影像模型實驗](./lessons/4-ComputerVision/X1-MAIVision/README.md) 需要 Azure 帳戶，會按每張影像收費，而且尚未經過即時服務測試。如果你嘗試使用託管模型，請先查看 [退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ，並參閱課程以了解目前使用的模型。

## 開始之前

### 你需要具備的知識

- **Python 基礎.** 你應該能夠閱讀簡短程式：變數、迴圈、函式和列表。你不需要成為專家。
- **中學程度數學.** 平均數、簡單概率和圖表概念已足以開始。課程會逐步講解其餘內容，包括梯度下降。
- **好奇心.** 你會修改程式碼，並觀察結果。

本課程不會教授深奧數學。README 推薦了一本相關教科書。

### 設定你的電腦

1. 閱讀 [開始使用本課程](./lessons/0-course-setup/setup.md).
2. 按照 [如何執行程式碼](./lessons/0-course-setup/how-to-run.md)操作。本機路線使用 miniconda，並採用名為 `ai4beg`.
3. 的環境。使用 Python 3.11 或 3.12。 [疑難排解指南](./troubleshoot.md) 指出，較舊或較新的 Python 版本無法安裝指定版本的 Keras、TensorFlow 和 Gensim。
4. 如如何執行程式碼頁面所建議，請將不相容的課程依賴項目安裝在不同環境中。

如果你暫時不想安裝任何東西，可以在 GitHub 閱讀課程，並查看筆記本中已儲存的輸出。

### 本指南中各級別的意思

課程本身沒有標示級別。本指南使用以下三種標籤作為規劃參考：

| 標籤 | 意思 |
| -- | -- |
| 初級 | 主要是閱讀和小幅修改程式碼。在手提電腦上執行速度快。 |
| 中級 | 你會訓練模型或處理較大的資料集。預期需要等待。 |
| 進階 | 需要額外程式庫、大型下載項目，或使用 GPU 會有很大幫助。 |

### 時間估算說明

本指南中的所有時間均為規劃估算，並非保證。估算範圍根據閱讀內容和每課筆記本數量而定，並假設：

- 閱讀課程頁面並完成測驗：20 至 40 分鐘。
- 完成一個筆記本：45 至 90 分鐘。
- 實驗：額外 1 至 3 小時。

時間不包括設定、下載資料集和模型，以及長時間訓練。所需時間視乎你的硬件而定。

### 測驗

每課都有課前測驗和課後測驗。這些測驗不計高低。第一個測驗讓你預習主題，第二個則幫助你記住內容。所有測驗都在 [線上測驗應用程式](https://ff-quizzes.netlify.app/)中，每課都會連結至相應測驗。你亦可以在本機透過 `etc/quiz-app` 資料夾執行測驗應用程式， [課程 README](./README.md#quizzes) 有相關說明。

### 可能產生費用的項目

- 在自己的電腦上學習核心課程不需要付費服務。
- 託管模型路線屬於選修內容，使用時可能會向你的 Azure 訂閱收費。MAI 影像實驗會按每張影像收費。
- 雲端 GPU 虛擬機 (例如 Azure 虛擬機器，) 亦可能會產生費用。請查看價格，並在完成後停止虛擬機器。

## 學習路徑

此路徑依照課程各部分編排。每個表格中的「要做的事」列出課程資料夾中的活動。標示為 <strong>選修</strong> 或 <strong>額外</strong> 的項目可以跳過。

每一課都可以採用 [自學步驟](./lessons/0-course-setup/setup.md) 中的學習流程：

1. 完成課前測驗。
2. 閱讀課程頁面。
3. 執行筆記本，並嘗試其中的挑戰。
4. 完成課後測驗。
5. 如有實驗或作業，請完成。

### 階段 1：基礎 (第 1 和第 2 課)

**目標:** 了解甚麼是 AI、AI 的發展歷程，以及符號式 AI 如何表示知識。

**開始前準備:** 閱讀第 1 課毋須設定任何環境。第 2 課有筆記本，因此請先完成 [設定](#set-up-your-computer) 再開始。

| 次序 | 課程 | 內容 | 框架 | 預計時間 |
| -- | -- | -- | -- | -- |
| 1 | [AI 的介紹與歷史](./lessons/1-Intro/README.md) | 測驗、閱讀、挑戰。作業 (可選): [Game Jam](./lessons/1-Intro/assignment.md)，以及一篇短文。 | 無 | 20 至 40 分鐘，另加約 1 小時完成短文 |
| 2 | [知識表示與專家系統](./lessons/2-Symbolic/README.md) | 測驗、閱讀。筆記本： [動物](./lessons/2-Symbolic/Animals.ipynb) (專家系統), [家族本體](./lessons/2-Symbolic/FamilyOntology.ipynb), [概念圖](./lessons/2-Symbolic/MSConceptGraph.ipynb)。作業 (可選): [建立本體](./lessons/2-Symbolic/assignment.md). | 無 | 三個筆記本合共 2 至 4 小時 |

**檢查點.** 能夠做到以下各項後，便可以繼續：

- 解釋弱 AI 與強 AI 的分別，並描述圖靈測試。
- 分辨 AI 的自上而下方法和自下而上方法。
- 解釋專家系統中的正向推理和反向推理有何分別。
- 描述甚麼是本體，並舉出一個簡單例子。

### 階段 2：神經網絡 (第 3 至第 5 課)

**目標:** 親手建立神經網絡，然後了解框架如何令過程更簡單。學習識別過度擬合。

**開始前準備:** 電腦上已能使用 Python 和 Jupyter。現在選擇 TensorFlow 或 PyTorch。

| 次序 | 課程 | 內容 | 框架 | 預計時間 |
| -- | -- | -- | -- | -- |
| 3 | [感知器](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | 測驗、閱讀、 [感知器筆記本](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb)。實驗： [多類別分類](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | 一個筆記本 | 1 至 2 小時，實驗另加 1 至 3 小時 |
| 4 | [多層感知器與建立自己的框架](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | 測驗、閱讀、 [自製框架筆記本](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb)。實驗： [使用自己的框架處理 MNIST](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | 一個筆記本 | 1 至 2 小時，實驗另加 1 至 3 小時 |
| 5 | [框架與過度擬合簡介](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | 測驗、閱讀。以下其中一項： [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [使用 Keras 的 TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb)，或 [Keras (高階)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb)。實驗： [使用 PyTorch 或 TensorFlow 進行分類](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch、TensorFlow、Keras | 1.5 至 3 小時，實驗另加 1 至 3 小時 |

此 [章節概覽](./lessons/3-NeuralNetworks/README.md) 介紹神經元模型。如想加快進度，第 5 課表示你可以跳過低階筆記本，直接開始高階筆記本。

**檢查點.** 能夠做到以下各項後，便可以繼續：

- 把人工神經元描述為輸入、權重和啟動函數。
- 用自己的說話解釋梯度下降和反向傳播的作用。
- 使用 MNIST 數字資料訓練模型，並報告其準確度。
- 說明如何偵測過度擬合，並指出一種減少過度擬合的方法。

### 階段 3：電腦視覺 (第 6 至第 12 課，另加額外內容)

**目標:** 處理圖像：處理及分類圖像、生成圖像、找出圖像中的物件，以及為像素加上標籤。

**開始前準備:** 已熟悉階段 2 的檢查點。本階段有數個筆記本會下載資料集或預訓練模型。

| 次序 | 課程 | 內容 | 框架 | 預計時間 |
| -- | -- | -- | -- | -- |
| 6 | [電腦視覺簡介。OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV 筆記本](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb)。實驗： [使用光流偵測移動](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 至 2 小時，實驗另加 1 至 3 小時 |
| 7 | [卷積神經網絡](./lessons/4-ComputerVision/07-ConvNets/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb)。閱讀： [CNN 架構](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)。實驗： [寵物面孔](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch、TensorFlow | 1 至 2 小時，實驗另加 1 至 3 小時 |
| 8 | [預訓練網絡與遷移學習](./lessons/4-ComputerVision/08-TransferLearning/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb)。閱讀： [訓練技巧](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md)。額外內容： [對抗貓](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow)。實驗： [Oxford 寵物](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch、TensorFlow | 1.5 至 3 小時，實驗另加 1 至 3 小時 |
| 9 | [自編碼器與 VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb)。作業是 TensorFlow 筆記本最後的任務。 | PyTorch、TensorFlow | 1 至 2 小時 |
| 10 | [生成對抗網絡與風格遷移](./lessons/4-ComputerVision/10-GANs/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb)。可選： [風格遷移](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch、TensorFlow | 1.5 至 3 小時 |
| 11 | [物件偵測](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | 兩個筆記本教授不同內容： [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) 和 [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb)。實驗： [頭部偵測](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch、TensorFlow | 每個筆記本 1 至 2 小時，實驗另加 1 至 3 小時 |
| 12 | [語義分割。U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb)。實驗： [身體分割](./lessons/4-ComputerVision/12-Segmentation/lab/README.md)，需要從 Kaggle 手動下載資料集。 | PyTorch、TensorFlow | 1 至 2 小時，實驗另加 1 至 3 小時 |
| 可選 | [使用 MAI 圖像模型生成和編輯圖像](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI 筆記本](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb)。在託管環境執行，需要 Azure 帳戶，每張圖像均需付費，且未經即時驗證。請參閱課程以了解目前使用的模型。 | 託管模型 | 1 至 2 小時，另加 Azure 設定時間 |
| 額外內容 | [多模態網絡、CLIP 和 VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP 筆記本](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | 請參閱課程 | 1 至 2 小時 |

本階段備註：

- 第 15 課亦提供 [使用 Gensim 訓練 Word2Vec 和 FastText](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb)。課程會訓練你自己的向量，並在新聞分類器中比較它們。請使用其 [獨立的 requirements](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) ，並配合 Python 3.11 或 3.12。
- 第 [第 9 課 README](./lessons/4-ComputerVision/09-Autoencoders/README.md) 指出，TensorFlow 筆記本中的 VAE 部分使用 Keras 3 不支援的舊版 API，並提供 Keras 範例作為替代。
- 第 [第 11 課 README](./lessons/4-ComputerVision/11-ObjectDetection/README.md) 標明 YOLO 文章已屬歷史資料。你可以閱讀以了解相關概念。
- MAI 實驗會建立和編輯圖像，但不會分類或偵測圖像，因此不能取代第 7 至第 12 課。

**檢查點.** 能夠做到以下各項後，便可以繼續：

- 使用 OpenCV 載入圖像，並套用簡單的濾鏡或操作。
- 解釋卷積網絡的濾波器有甚麼作用，以及甚麼是金字塔架構。
- 描述遷移學習，並使用預訓練網絡作為特徵提取器。
- 解釋生成器和判別器如何互相對抗地訓練。
- 定義 IoU 和非極大值抑制，並說明分割為偵測增加了甚麼。

### 階段 4：自然語言處理 (第 13 至第 20 課)

**目標:** 把文字轉換成數字，學習詞嵌入，再從循環網絡進一步學習 Transformer 和語言模型。

**開始前準備:** 安裝任何套件前，請先閱讀 [NLP 章節 README](./lessons/5-NLP/README.md) 。當中說明了程式庫的注意事項和 GPU 記憶體使用提示。README 指出，課程的 requirements 檔案已屬舊版，不應原封不動安裝。

| 次序 | 課程 | 內容 | 框架 | 預計時間 |
| -- | -- | -- | -- | -- |
| 13 | [文字表示。BoW 和 TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb)。作業： [筆記本](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch、TensorFlow | 1 至 2 小時 |
| 14 | [嵌入。Word2Vec 和 GloVe](./lessons/5-NLP/14-Embeddings/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb)。作業： [筆記本](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch、TensorFlow | 1 至 2 小時 |
| 15 | [語言建模](./lessons/5-NLP/15-LanguageModeling/README.md) | 一個 CBoW 筆記本： [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb)。實驗： [訓練 skip-gram 模型](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch、TensorFlow | 1 至 2 小時，實驗另加 1 至 3 小時 |
| 16 | [循環神經網絡](./lessons/5-NLP/16-RNN/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb)。作業： [筆記本](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch、TensorFlow | 1 至 2 小時 |
| 17 | [生成式循環網絡](./lessons/5-NLP/17-GenerativeNetworks/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb)。實驗： [以詞語為單位生成文字](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch、TensorFlow | 1 至 2 小時，實驗另加 1 至 3 小時 |
| 18 | [Transformer 和 BERT](./lessons/5-NLP/18-Transformers/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb)。作業： [請參閱課程](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch、TensorFlow | 1 至 2 小時 |
| 19 | [命名實體識別](./lessons/5-NLP/19-NER/README.md) | [NER 筆記本](./lessons/5-NLP/19-NER/NER-TF.ipynb)。實驗： [醫療實體](./lessons/5-NLP/19-NER/lab/README.md)，需要在註冊後下載資料集。 | 僅限 TensorFlow | 1 至 2 小時，實驗另加 1 至 3 小時 |
| 20 | [預訓練大型語言模型](./lessons/5-NLP/20-LangModels/README.md) | [GPT 筆記本](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb)。此筆記本會在本機執行模型。課程中的託管執行方式屬可選內容。 | 僅限 PyTorch | 1 至 2 小時 |

本階段備註：

- 第 20 課將多個模型列為歷史資料，用以展示這個領域的發展。如要使用目前的託管模型，請參閱課程及其中連結的退役時間表。
- NLP 部分的 README 建議大型模型使用 GPU，並提供解決 GPU 記憶體問題的貼士。

**檢查點.** 能夠做到以下各項後，就可以繼續：

- 將句子轉換成詞袋或 TF-IDF 向量，並說明 TF-IDF 為何會降低常見詞語的權重。
- 解釋甚麼是詞嵌入，並使用預先訓練的嵌入。
- 描述循環單元和 LSTM 如何記住較早出現的詞語。
- 概括解釋自注意力，並說明 BERT 與循環網絡有何不同。
- 說明困惑度衡量甚麼，以及本機模型與託管模型有何分別。

### 階段 5：其他技術 (課程 21 至 23)

**目標:** 了解神經網絡主流以外的方法：演化、獎勵學習和多智能體。

**入門要求:** 課程 21 和 23 幾乎不需要之前階段的知識。課程 22 則建基於神經網絡課程。

| 次序 | 課程 | 學習內容 | 框架 | 預計時間 |
| -- | -- | -- | -- | -- |
| 21 | [遺傳算法](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [遺傳算法筆記本](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb)。練習： [丟番圖方程](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | 一個筆記本 | 1 至 2 小時 |
| 22 | [深度強化學習](./lessons/6-Other/22-DeepRL/README.md) | 一個 CartPole 筆記本： [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) 或 [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb)。實驗： [訓練 Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch、TensorFlow | 1.5 至 3 小時，實驗另加 1 至 3 小時 |
| 23 | [多智能體系統](./lessons/6-Other/23-MultiagentSystems/README.md) | 閱讀及 NetLogo 模型。練習： [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | 無 | 1 至 2 小時 |

課程 22 使用 Gymnasium。試過策略梯度或 actor-critic 筆記本後，可以將其與 [PyTorch 深度 Q 網絡](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb)比較；後者會學習每個動作的價值。訓練 400 個回合需要預留額外時間。在畫面上繪製環境需要額外的程式庫和顯示器。單次使用固定隨機種子的執行結果，不能證明模型在多次執行中都可靠。

**檢查點.** 能夠做到以下各項後，就可以繼續：

- 描述遺傳算法的步驟：族群、選擇、交叉和變異。
- 用自己的話解釋強化學習中的策略和獎勵。
- 執行 Gymnasium 環境，並描述智能體觀察到甚麼及會做甚麼。
- 描述 NetLogo 模型模擬甚麼，以及它有甚麼限制。

### 階段 6：倫理 (課程 24)

**目標:** 學習負責任 AI 的原則，以及這些原則對你所建構的內容為何重要。

**入門要求:** 課程文字表示，你到這個階段已差不多完成整個課程，因此最好將這課留到最後。你亦可以按喜好提早閱讀。

| 次序 | 課程 | 學習內容 | 框架 | 預計時間 |
| -- | -- | -- | -- | -- |
| 24 | [AI 倫理與負責任 AI](./lessons/7-Ethics/README.md) | 測驗、閱讀，以及供自學的 Microsoft Learn 連結學習路徑。 | 無 | 20 至 40 分鐘 |

**檢查點.** 能夠做到以下各項後，就可以完成課程：

- 說出課程中的六項負責任 AI 原則，並為每項舉例。
- 解釋為何只平衡數據並不能保證公平。
- 說出 Responsible AI Toolbox 中的兩項工具。

## 學習貼士

1. **重新啟動並全部執行.** 信任筆記本之前，請重新啟動核心，並從頭開始執行每個儲存格。執行指南建議這樣做，因為舊有輸出無法顯示目前的程式碼是否正常運作。
2. **一次只改動一項.** 許多筆記本都設有要求你調整程式碼的挑戰。一次只改一項設定，執行後記下有甚麼改變。
3. **記錄學習進度.** 每完成一課後，寫下三行：你學到甚麼、哪些地方不明白，以及接下來想嘗試甚麼。
4. **完成測驗.** 第一個測驗會告訴你要留意甚麼，第二個則會檢視你記住了甚麼。
5. **選用一個框架.** 課程指出，你可以選用一個框架。中途轉換會令比較變得困難。
6. **訓練速度太慢時，使用較小的選項.** 疑難排解指南建議使用樣本數據；NLP README 則建議在記憶體不足時減小 minibatch 的大小。如果等不及，可以閱讀筆記本中已儲存的輸出。
7. **執行前先閱讀.** 執行程式碼前先檢查，亦不要載入來自不可信來源的筆記本或模型檔案。
8. **分開管理環境.** 如果課程需要不同版本的程式庫，請建立新環境。不要升級課程環境中的所有項目。

## 繼續學習

### Microsoft Learn

課程 README 連結至以下模組和課程集合：

- [本課程的 Microsoft Learn 課程集合](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [使用 TensorFlow 入門電腦視覺](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [使用 TensorFlow 入門自然語言處理](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [採納負責任 AI 原則與實踐](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [開始使用 Azure 上的 AI 應用程式和智能體](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [在 Microsoft Foundry 開發生成式 AI 應用程式](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### 其他課程

課程 README 列出了同一團隊提供的相關課程，以下是值得接續學習的內容：

| 如果你想學習…… | 可以試試 |
| -- | -- |
| 傳統機器學習 | [初學者機器學習](https://aka.ms/ml-beginners) |
| 處理數據 | [初學者數據科學](https://aka.ms/datascience-beginners) |
| 生成式 AI 應用程式 | [初學者生成式 AI](https://github.com/microsoft/generative-ai-for-beginners) |
| 智能體 | [初學者 AI 智能體](https://github.com/microsoft/ai-agents-for-beginners) |
| 模型上下文協定 | [初學者 MCP](https://github.com/microsoft/mcp-for-beginners) |

如要查看完整清單，請參閱 [課程 README](./README.md) 中的「其他課程」部分。

### 社群

- 加入 [Microsoft Foundry Discord 伺服器](https://discord.gg/nTYy5BXMWG) 與其他學習者交流。
- 如有產品問題，請到 [Microsoft Foundry 開發人員論壇](https://aka.ms/foundry/forum).
- 加入 [課程討論](https://github.com/microsoft/AI-For-Beginners/discussions) 或 [提交問題](https://github.com/microsoft/AI-For-Beginners/issues) ，如發現錯誤亦可提出。

## 常見問題

以下項目列於 [疑難排解指南](./troubleshoot.md)中。請先參閱該指南了解處理步驟。

| 如果遇到…… | 請參閱 |
| -- | -- |
| `ModuleNotFoundError` 或匯入錯誤，或 Python 版本不正確 | Python 環境問題 (第 2 項) |
| `jupyter: command not found` | 未安裝 Jupyter (第 3 項) |
| 版本衝突或不相容套件警告 | 相依性版本衝突 (第 4 項) |
| 缺少設定或 `KeyError` 某項設定所需的 | 未設定環境變數 (第 5 項) |
| 無法開啟的筆記本 | 筆記本無法開啟或執行 (第 6 項) |
| 核心停止運作或重新啟動，或記憶體不足 | 核心崩潰或凍結 (第 7 項) |
| 筆記本執行緩慢 | 筆記本執行緩慢 (第 8 項) |
| 複製失敗 | 無法正常複製存放庫 (第 1 項) |

仍然無法解決？請先搜尋 [現有問題](https://github.com/microsoft/AI-For-Beginners/issues) ，然後提交新問題，並附上課程名稱及完整錯誤訊息。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->