# 學習指南

本指南助你規劃 AI for Beginners 課程的學習進度，說明從哪裏開始、每節課要做甚麼、預留多少時間，以及如何判斷自己已準備好進入下一階段。本指南不能取代課程內容；每節課的頁面和筆記本才是準確資訊的來源。

連結檢查：本指南中的連結已於 2026 年 12 月 11 日檢查。

相關頁面： [課程 README](./README.md)、 [疑難排解指南](./troubleshoot.md)及 [設定指南](./lessons/0-course-setup/setup.md).

## 目錄

- [選擇學習路徑](#choose-your-path)
- [開始之前](#before-you-begin)
- [學習路徑](#learning-path)
- [學習貼士](#study-tips)
- [繼續學習](#keep-learning)
- [常見問題](#common-problems)

## 選擇學習路徑

選擇最符合你情況的一列。你可以隨時更改學習路徑。

| 如果你是…… | 從這裏開始 | 然後 |
| -- | -- | -- |
| AI 初學者 | [第 1 課](./lessons/1-Intro/README.md)，然後按順序完成 [學習路徑](#learning-path) 。 | 每次完成一節課，做測驗，並完成該課的一個筆記本。 |
| 時間有限 | 以下的 [快速學習路徑](#fast-track) ，稍後 | 再回來完成跳過的課程。 |
| 已熟悉機器學習 | [已懂 ML？](#already-know-ml) 以下 | 略讀已熟悉的課程，遇到新內容時就停下來完成相關筆記本。 |
| 沒有 GPU 或雲端帳戶 | [沒有 GPU，也沒有雲端帳戶](#no-gpu-no-cloud-account) 以下 | 先在本機開始。開始學習不需要帳戶。 |
| 在 TensorFlow 和 PyTorch 之間作選擇 | [TensorFlow 還是 PyTorch？](#tensorflow-or-pytorch) 以下 | 選一個，並一直使用它。 |
| 對託管語言模型感興趣 | [本機或託管模型](#local-or-hosted-ai-models) 以下 | 先完成核心課程。託管模型屬於選修內容。 |

### AI 初學者

1. 閱讀本指南的 [開始之前](#before-you-begin) 一節。
2. 可選的預備練習： [適合初學者的範例](./examples/README.md) 是簡短、獨立的程式。請在該頁查看所需的 Python 版本。課程筆記本需要 Python 3.11 或 3.12。
3. 從第 1 課開始，按 [學習路徑](#learning-path) 完成課程。課程安排為 12 週，每週約兩節課，但你也可以放慢進度。

### 快速學習路徑

此順序讓課程內容環環相扣：神經網絡基礎、電腦視覺、文字、語言模型及倫理。此路徑會跳過符號式課程、自建框架課程，以及後面的電腦視覺課程。

| 順序 | 課程 | 列入快速學習路徑的原因 |
| -- | -- | -- |
| 1 | [第 1 課：人工智能簡介與歷史](./lessons/1-Intro/README.md) | 提供理解其餘內容所需的詞彙。 |
| 2 | [第 3 課：感知器](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | 你的第一個可訓練模型。 |
| 3 | [第 5 課：框架簡介與過度擬合](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | 介紹你選用的框架和過度擬合。 |
| 4 | [第 7 課：卷積神經網絡](./lessons/4-ComputerVision/07-ConvNets/README.md) | 現代影像模型背後的核心概念。 |
| 5 | [第 8 課：預訓練網絡與遷移學習](./lessons/4-ComputerVision/08-TransferLearning/README.md) | 重用現有模型是大多數專案的起點。 |
| 6 | [第 13 課：文字表示](./lessons/5-NLP/13-TextRep/README.md) | 文字如何轉化為數字。 |
| 7 | [第 14 課：嵌入](./lessons/5-NLP/14-Embeddings/README.md) | 以向量表示詞語。 |
| 8 | [第 16 課：循環神經網絡](./lessons/5-NLP/16-RNN/README.md) | 用於序列的模型。 |
| 9 | [第 18 課：Transformer](./lessons/5-NLP/18-Transformers/README.md) | 現今語言模型背後的架構。 |
| 10 | [第 20 課：預訓練大型語言模型](./lessons/5-NLP/20-LangModels/README.md) | 使用預訓練語言模型。 |
| 11 | [第 24 課：AI 倫理與負責任的 AI](./lessons/7-Ethics/README.md) | 不要跳過這一課。 |

整個學習序列的預計時間：約 12 至 21 小時，不包括實驗。時間估算的說明載於 [開始之前](#before-you-begin).

### 已懂 ML？

你可以從課程中段開始。課程內容建基於第 III 部分的概念 (神經網絡)，因此先略讀第 3 至 5 課。第 5 課會介紹框架筆記本，助你快速熟悉課程採用的 TensorFlow 或 PyTorch 用法。

| 你的目標 | 從這裏開始 | 備註 |
| -- | -- | -- |
| 電腦視覺 | [第 7 課：卷積神經網絡](./lessons/4-ComputerVision/07-ConvNets/README.md) | 第 6 課介紹 OpenCV 影像處理。如果你未用過 OpenCV，請完成這一課。 |
| 自然語言處理 | [第 13 課：文字表示](./lessons/5-NLP/13-TextRep/README.md) | 先閱讀 [NLP 部分的 README](./lessons/5-NLP/README.md) ，其中列出程式庫的注意事項。 |
| 語言模型 | [第 18 課：Transformer](./lessons/5-NLP/18-Transformers/README.md)，然後是 [第 20 課](./lessons/5-NLP/20-LangModels/README.md) | 第 14 課和第 16 課可提供有用的背景知識。 |
| 強化學習、遺傳算法或智能代理 | [第 VI 部分](./lessons/6-Other/21-GeneticAlgorithms/README.md) | 這些課程大致上獨立於其他課程。 |

### 沒有 GPU，也沒有雲端帳戶

你可以在自己的電腦上完成整個課程。 [如何執行程式碼](./lessons/0-course-setup/how-to-run.md) 頁面說明，即使沒有 Azure 帳戶、訂閱或模型 API 金鑰，你也可以跟着學習。

- 從前面的課程開始。這些課程使用小型範例。
- 後面的電腦視覺和 NLP 課程會訓練較大型的模型。課程內容指出，有些任務「無法輕易在 CPU 上解決」 (第 8 課)；NLP 部分的 README 亦建議使用 GPU 處理大型模型。如果訓練速度太慢，可選用較小的選項 (請參閱 [學習貼士](#study-tips)) ，或查看筆記本已儲存的輸出結果，而不要重新執行。
- 在原生 Windows 上，TensorFlow 2.11 及之後版本不支援 CUDA GPU。如何執行頁面建議使用 WSL2、Linux，或以 CPU 執行。
- Binder 會阻擋部分網絡存取，因此需要下載資料集或模型的筆記本可能無法在該處執行。
- 有免費的 GPU 選項，例如 Google Colab，但開始學習並不需要使用這些選項。

### TensorFlow 還是 PyTorch？

大多數課程都提供兩種版本的筆記本。第 5 課指出，你可以選擇偏好的框架，只完成相應的筆記本。請至少完整閱讀其中一個版本，因為筆記本亦包含理論內容。

| 課程 | 提供的內容 |
| -- | -- |
| 2, 3, 4, 6, 21 | 沒有 PyTorch 和 TensorFlow 之分。這些筆記本不會匯入任何一個框架。 |
| 5 | PyTorch、採用 Keras 的 TensorFlow (低階)，以及 Keras (高階). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | 一個 PyTorch 筆記本和一個 TensorFlow 筆記本。 |
| 8 | PyTorch 和 TensorFlow 遷移學習。「對抗貓」筆記本只提供 TensorFlow 版本。 |
| 11 | 兩個教授不同內容的筆記本。TensorFlow 版本會介紹簡單的圖塊方法，以及 Keras 中的邊界框迴歸。PyTorch 版本會實作 IoU、非極大值抑制和平均精度，並執行預訓練檢測器。兩個都要閱讀。 |
| 19 | 只提供 TensorFlow。 |
| 20 | 只提供 PyTorch。 |
| 23, 24 | 不使用框架。第 23 課使用 NetLogo。第 24 課是閱讀材料。 |

安裝任何內容之前，先查看課程頁面。例如，NLP 課程為 PyTorch 筆記本和 TensorFlow 筆記本各提供一個 requirements 檔案；而 TensorFlow 命名實體識別筆記本需要先從 Kaggle 下載資料集。

### 本機或託管 AI 模型

本節與 [課程 README](./README.md).

| | 本機路徑 (從這裏開始) | 託管路徑 (可選) |
| -- | -- | -- |
| 模型的執行位置 | 你的電腦 | 你自己的 Microsoft Foundry 專案 |
| 所需項目 | 不需要 Azure 帳戶、訂閱或 API 金鑰 | Azure 訂閱及 Microsoft Entra ID 登入 |
| 費用 | 你自己的硬件 | 使用可能會產生費用 |
| 模型由誰管理 | 你 | 服務供應商。模型會按已公布的時間表退役。 |

核心課程不需要使用託管路徑。第 20 課的範例筆記本會在本機執行模型。託管模型課程屬於選修內容： [MAI 影像模型實驗](./lessons/4-ComputerVision/X1-MAIVision/README.md) 需要 Azure 帳戶，每張影像都會產生費用，而且尚未經過實際服務測試。如果你要試用託管模型，請先查看 [退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ，並查看課程以了解目前使用的模型。

## 開始之前

### 你需要具備的知識

- **Python 基礎.** 你應能閱讀簡短程式：變數、迴圈、函數和列表。你不必是專家。
- **中學程度的數學.** 平均數、簡單概率和圖表的概念已足以開始。課程會逐步講解其餘內容，包括梯度下降。
- **好奇心.** 你會修改程式碼，並觀察結果。

本課程不會教授深奧的數學。README 推薦了一本教科書作進一步學習。

### 設定你的電腦

1. 閱讀 [開始使用本課程](./lessons/0-course-setup/setup.md).
2. 按照 [如何執行程式碼](./lessons/0-course-setup/how-to-run.md)操作。本機路徑會使用 miniconda 和名為 `ai4beg`.
3. 的環境。使用 Python 3.11 或 3.12。 [疑難排解指南](./troubleshoot.md) 指出，指定版本的 Keras、TensorFlow 和 Gensim 無法安裝於較舊或較新的 Python 版本。
4. 如如何執行頁面所建議，請將不相容的課程相依套件安裝在不同環境中。

如果你暫時不想安裝任何東西，可以在 GitHub 閱讀課程內容，並查看筆記本中已儲存的輸出結果。

### 本指南中各程度的意思

課程本身沒有標示程度。本指南以三個標籤作為規劃參考：

| 標籤 | 意思 |
| -- | -- |
| 初級 | 主要是閱讀和小幅修改程式碼。在手提電腦上執行很快。 |
| 中級 | 你會訓練模型或處理較大型的資料集。需要預留等待時間。 |
| 高級 | 需要額外程式庫或下載大型檔案；使用 GPU 會有很大幫助。 |

### 時間估算說明

本指南所列時間均為規劃估算，並非保證。估算範圍根據閱讀量和每節課的筆記本數目而定，並假設：

- 閱讀課程頁面並完成測驗：20 至 40 分鐘。
- 完成一個筆記本：45 至 90 分鐘。
- 實驗：另加 1 至 3 小時。

估算不包括設定、下載資料集和模型，以及長時間訓練。所需時間視乎你的硬件而定。

### 測驗

每節課都設有課前測驗和課後測驗。這些測驗的成績不會帶來太大壓力。第一次測驗讓你預習主題，第二次則助你記住內容。所有測驗均設於 [網上測驗應用程式](https://ff-quizzes.netlify.app/)，每節課亦有其專屬連結。你也可以從 `etc/quiz-app` 資料夾在本機執行測驗應用程式，正如 [課程 README](./README.md#quizzes) 所述。

### 哪些項目可能會產生費用

- 在自己的電腦上完成核心課程，不需要使用付費服務。
- 託管模型路徑屬於選修內容，可能會向你的 Azure 訂閱收費。MAI 影像實驗按每張影像收費。
- 雲端 GPU 電腦 (例如 Azure 虛擬機器) 亦可能會產生費用。請查看價格，並在完成後停止電腦。

## 學習路徑

此路徑按課程各部分編排。每個表格中的「完成項目」列出課程資料夾內的活動。標示為 <strong>可選</strong> 或 <strong>進階補充</strong> 的項目可以跳過。

每節課都可以採用 [自學步驟](./lessons/0-course-setup/setup.md) 中的學習流程：

1. 完成課前測驗。
2. 閱讀課程頁面。
3. 執行筆記本，並嘗試其中的挑戰。
4. 完成課後測驗。
5. 如有實驗或作業，請完成。

### 階段 1：基礎知識 (課程 1 和 2)

**目標:** 了解甚麼是 AI、AI 的發展歷程，以及符號式 AI 如何表示知識。

**開始前準備:** 閱讀課程 1 不需要任何設定。課程 2 包含筆記本，因此請先完成 [設定](#set-up-your-computer) 再開始。

| 次序 | 課程 | 學習內容 | 框架 | 預計時間 |
| -- | -- | -- | -- | -- |
| 1 | [AI 簡介與歷史](./lessons/1-Intro/README.md) | 測驗、閱讀、挑戰。作業 (可選): [遊戲創作活動](./lessons/1-Intro/assignment.md)，以及一篇短文。 | 無 | 20 至 40 分鐘，另加約 1 小時撰寫短文 |
| 2 | [知識表示與專家系統](./lessons/2-Symbolic/README.md) | 測驗、閱讀。筆記本： [動物](./lessons/2-Symbolic/Animals.ipynb) (專家系統), [家族本體](./lessons/2-Symbolic/FamilyOntology.ipynb), [概念圖](./lessons/2-Symbolic/MSConceptGraph.ipynb)。作業 (可選): [建立本體](./lessons/2-Symbolic/assignment.md). | 無 | 三個筆記本合共 2 至 4 小時 |

**檢查點.** 符合以下條件後即可繼續：

- 解釋弱 AI 與強 AI 的分別，並描述圖靈測試。
- 說明 AI 的自上而下方法與自下而上方法有何分別。
- 解釋專家系統中的正向推理與反向推理有何分別。
- 描述甚麼是本體，並舉一個簡單例子。

### 階段 2：神經網絡 (課程 3 至 5)

**目標:** 親手建立神經網絡，再了解框架如何簡化流程。學習辨識過度擬合。

**開始前準備:** 電腦上已可使用 Python 和 Jupyter。現在請選擇 TensorFlow 或 PyTorch。

| 次序 | 課程 | 學習內容 | 框架 | 預計時間 |
| -- | -- | -- | -- | -- |
| 3 | [感知器](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | 測驗、閱讀、 [感知器筆記本](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb)。實驗： [多類別分類](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | 一個筆記本 | 1 至 2 小時；實驗另加 1 至 3 小時 |
| 4 | [多層感知器及建立自己的框架](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | 測驗、閱讀、 [自建框架筆記本](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb)。實驗： [使用自建框架處理 MNIST](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | 一個筆記本 | 1 至 2 小時；實驗另加 1 至 3 小時 |
| 5 | [框架簡介與過度擬合](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | 測驗、閱讀。以下擇一： [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [使用 Keras 的 TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb)，或 [Keras (高階)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb)。實驗： [使用 PyTorch 或 TensorFlow 進行分類](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch、TensorFlow、Keras | 1.5 至 3 小時；實驗另加 1 至 3 小時 |

此 [章節概覽](./lessons/3-NeuralNetworks/README.md) 介紹神經元模型。若想加快進度，課程 5 指出可略過低階筆記本，直接使用高階筆記本。

**檢查點.** 符合以下條件後即可繼續：

- 描述人工神經元由輸入、權重和啟動函數組成。
- 用自己的說話解釋梯度下降和反向傳播的作用。
- 使用 MNIST 數字資料訓練模型，並報告其準確率。
- 說明如何偵測過度擬合，並指出一種減少過度擬合的方法。

### 階段 3：電腦視覺 (課程 6 至 12，以及額外內容)

**目標:** 處理圖像：加工、分類、生成圖像、在圖像中尋找物件，以及標記像素。

**開始前準備:** 已熟悉階段 2 的檢查點內容。此處有數個筆記本會下載資料集或預訓練模型。

| 次序 | 課程 | 學習內容 | 框架 | 預計時間 |
| -- | -- | -- | -- | -- |
| 6 | [電腦視覺簡介。OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV 筆記本](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb)。實驗： [使用光流偵測移動](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 至 2 小時；實驗另加 1 至 3 小時 |
| 7 | [卷積神經網絡](./lessons/4-ComputerVision/07-ConvNets/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb)。閱讀： [CNN 架構](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)。實驗： [寵物臉部](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch、TensorFlow | 1 至 2 小時；實驗另加 1 至 3 小時 |
| 8 | [預訓練網絡與遷移學習](./lessons/4-ComputerVision/08-TransferLearning/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb)。閱讀： [訓練技巧](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md)。額外內容： [對抗貓](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow)。實驗： [Oxford 寵物](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch、TensorFlow | 1.5 至 3 小時；實驗另加 1 至 3 小時 |
| 9 | [自動編碼器與 VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb)。作業是 TensorFlow 筆記本最後的任務。 | PyTorch、TensorFlow | 1 至 2 小時 |
| 10 | [生成對抗網絡與風格遷移](./lessons/4-ComputerVision/10-GANs/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb)。可選： [風格遷移](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch、TensorFlow | 1.5 至 3 小時 |
| 11 | [物件偵測](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | 兩個筆記本教授不同內容： [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) 和 [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb)。實驗： [頭部偵測](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch、TensorFlow | 每個筆記本 1 至 2 小時；實驗另加 1 至 3 小時 |
| 12 | [語義分割。U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | 一個筆記本： [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb)。實驗： [身體分割](./lessons/4-ComputerVision/12-Segmentation/lab/README.md)，需要從 Kaggle 手動下載資料集。 | PyTorch、TensorFlow | 1 至 2 小時；實驗另加 1 至 3 小時 |
| 可選 | [使用 MAI 圖像模型生成及編輯圖像](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI 筆記本](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb)託管服務，需要 Azure 帳戶，每張圖像均需付費，且未經即時驗證。請參閱課程以了解目前使用的模型。 | 託管模型 | 1 至 2 小時，另加 Azure 設定時間 |
| 額外內容 | [多模態網絡、CLIP 和 VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP 筆記本](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | 請參閱課程 | 1 至 2 小時 |

本階段備註：

- 課程 15 亦提供 [使用 Gensim 訓練 Word2Vec 和 FastText](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb)。課程會訓練你自己的向量，並在新聞分類器中比較它們。請使用其 [獨立的需求套件](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) ，並搭配 Python 3.11 或 3.12。
- 課程 [課程 9 的 README](./lessons/4-ComputerVision/09-Autoencoders/README.md) 指出，TensorFlow 筆記本中的 VAE 部分使用 Keras 3 不支援的舊版 API，並改為提供 Keras 範例。
- 課程 [課程 11 的 README](./lessons/4-ComputerVision/11-ObjectDetection/README.md) 將 YOLO 文章標示為歷史資料。閱讀它們以了解相關概念。
- MAI 實驗會建立及編輯圖像，不會進行分類或偵測，因此不能取代課程 7 至 12。

**檢查點.** 符合以下條件後即可繼續：

- 使用 OpenCV 載入圖像，並套用簡單的濾鏡或操作。
- 解釋卷積網絡的濾波器有甚麼作用，以及甚麼是金字塔架構。
- 描述遷移學習，並使用預訓練網絡作為特徵提取器。
- 解釋生成器和判別器如何互相對抗地進行訓練。
- 定義 IoU 和非極大值抑制，並說明分割比偵測多了甚麼。

### 階段 4：自然語言處理 (課程 13 至 20)

**目標:** 將文字轉換為數字，學習詞嵌入，然後從循環網絡進階至 Transformer 和語言模型。

**開始前準備:** 安裝任何內容之前，請先閱讀 [NLP 章節 README](./lessons/5-NLP/README.md) 。文件說明了程式庫的注意事項及 GPU 記憶體使用提示，並指出課程的需求檔案已過時，不應未經修改便直接安裝。

| 次序 | 課程 | 學習內容 | 框架 | 預計時間 |
| -- | -- | -- | -- | -- |
| 13 | [文字表示。BoW 和 TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb)。作業： [筆記本](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch、TensorFlow | 1 至 2 小時 |
| 14 | [嵌入。Word2Vec 和 GloVe](./lessons/5-NLP/14-Embeddings/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb)。作業： [筆記本](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch、TensorFlow | 1 至 2 小時 |
| 15 | [語言建模](./lessons/5-NLP/15-LanguageModeling/README.md) | 一個 CBoW 筆記本： [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb)。實驗： [訓練 skip-gram 模型](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch、TensorFlow | 1 至 2 小時；實驗另加 1 至 3 小時 |
| 16 | [循環神經網絡](./lessons/5-NLP/16-RNN/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb)。作業： [筆記本](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch、TensorFlow | 1 至 2 小時 |
| 17 | [生成式循環網絡](./lessons/5-NLP/17-GenerativeNetworks/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb)。實驗： [以詞為單位生成文字](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch、TensorFlow | 1 至 2 小時；實驗另加 1 至 3 小時 |
| 18 | [Transformer 和 BERT](./lessons/5-NLP/18-Transformers/README.md) | 一個筆記本： [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb)。作業： [請參閱課程](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch、TensorFlow | 1 至 2 小時 |
| 19 | [命名實體識別](./lessons/5-NLP/19-NER/README.md) | [NER 筆記本](./lessons/5-NLP/19-NER/NER-TF.ipynb)。實驗： [醫療實體](./lessons/5-NLP/19-NER/lab/README.md)，需要在註冊後下載資料集。 | 僅限 TensorFlow | 1 至 2 小時；實驗另加 1 至 3 小時 |
| 20 | [預訓練大型語言模型](./lessons/5-NLP/20-LangModels/README.md) | [GPT 筆記本](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb)。此筆記本會在本機執行模型。課程中的託管方案為可選。 | 僅限 PyTorch | 1 至 2 小時 |

本階段備註：

- 課程 20 將數個模型列為歷史內容，用以展示此領域的發展。如需使用目前的託管模型，請參閱課程及其連結的退役時間表。
- NLP 部分的 README 建議大型模型使用 GPU，並提供處理 GPU 記憶體問題的提示。

**檢查點.** 能夠做到以下各項，就可以繼續：

- 將句子轉換成詞袋或 TF-IDF 向量，並說明為甚麼 TF-IDF 會降低常見詞語的權重。
- 解釋甚麼是詞嵌入，並使用預先訓練的嵌入。
- 描述循環單元和 LSTM 如何記住較早出現的詞語。
- 概括說明甚麼是自注意力，並指出 BERT 與循環網絡有何不同。
- 說明困惑度衡量甚麼，以及本機模型與託管模型有何不同。

### 階段 5：其他技術 (第 21 至 23 課)

**目標:** 了解神經網絡主流領域以外的方法：演化、獎勵學習和智能體群組。

**入門要求:** 第 21 和 23 課幾乎不需要前面階段的知識。第 22 課則以神經網絡課程為基礎。

| 順序 | 課程 | 學習內容 | 框架 | 預計時間 |
| -- | -- | -- | -- | -- |
| 21 | [遺傳算法](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [遺傳算法筆記本](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb)。作業： [丟番圖方程](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | 一個筆記本 | 1 至 2 小時 |
| 22 | [深度強化學習](./lessons/6-Other/22-DeepRL/README.md) | 一個 CartPole 筆記本： [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) 或 [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb)。實驗： [訓練 Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch、TensorFlow | 1.5 至 3 小時；實驗另需 1 至 3 小時 |
| 23 | [多智能體系統](./lessons/6-Other/23-MultiagentSystems/README.md) | 閱讀及 NetLogo 模型。作業： [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | 無 | 1 至 2 小時 |

第 22 課使用 Gymnasium。試用策略梯度或 actor-critic 筆記本後，可將其與 [PyTorch 中的深度 Q 網絡](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb)比較；它會學習每個動作的價值。請為其 400 個訓練回合預留額外時間。在螢幕上繪製環境需要額外的程式庫和顯示器。單次設定隨機種子的執行結果，並不能證明多次執行都可靠。

**檢查點.** 能夠做到以下各項，就可以繼續：

- 描述遺傳算法的步驟：種群、選擇、交叉和變異。
- 用自己的話解釋強化學習中的策略和獎勵。
- 執行 Gymnasium 環境，並描述智能體觀察到甚麼及會做甚麼。
- 描述 NetLogo 模型模擬甚麼，以及它的限制。

### 階段 6：倫理 (第 24 課)

**目標:** 了解負責任 AI 的原則，以及這些原則對你所構建的內容為何重要。

**入門要求:** 課程文字指出，你到這個階段已幾乎完成整個課程，因此最好將這課安排為最後一課。如有需要，也可以提早閱讀。

| 順序 | 課程 | 學習內容 | 框架 | 預計時間 |
| -- | -- | -- | -- | -- |
| 24 | [AI 倫理與負責任 AI](./lessons/7-Ethics/README.md) | 測驗、閱讀材料，以及供自學使用的 Microsoft Learn 相關學習路徑。 | 無 | 20 至 40 分鐘 |

**檢查點.** 能夠做到以下各項，就可以完成課程：

- 說出課程中的六項負責任 AI 原則，並為每項舉出一個例子。
- 解釋為甚麼僅平衡數據並不能保證公平。
- 說出 Responsible AI Toolbox 中的兩個工具。

## 學習提示

1. **重新啟動並全部執行.** 在信任筆記本內容之前，請重新啟動核心，並從頭開始執行每個儲存格。如何執行頁面也建議這樣做，因為舊的輸出結果無法顯示目前的程式碼是否有效。
2. **一次只改一項.** 許多筆記本都設有要求你調整程式碼的挑戰。一次只改一項設定，執行後記下變更了甚麼。
3. **記錄學習過程.** 每完成一課，就寫下三行：你學到了甚麼、哪些地方令你困惑，以及接下來想嘗試甚麼。
4. **完成測驗.** 第一個測驗會告訴你要留意甚麼，第二個則會顯示你記住了甚麼。
5. **選擇一個框架.** 課程指出，你可以選擇一個框架完成學習。中途轉換會令比較變得困難。
6. **訓練太慢時使用較小的選項.** 疑難排解指南建議使用範例數據，而 NLP README 則建議在記憶體耗盡時縮小小批次大小。如果不能等待，請閱讀筆記本中已儲存的輸出結果。
7. **執行前先閱讀.** 執行程式碼前先檢查，不要載入來自不可信來源的筆記本或模型檔案。
8. **分開管理環境.** 如果某一課需要不同版本的程式庫，請建立新環境。不要升級課程環境中的所有項目。

## 繼續學習

### Microsoft Learn

課程 README 提供了以下模組和集合的連結：

- [本課程的 Microsoft Learn 集合](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [使用 TensorFlow 入門電腦視覺](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [使用 TensorFlow 入門自然語言處理](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [實踐負責任 AI 原則和做法](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [開始使用 Azure 上的 AI 應用程式和智能體](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [在 Microsoft Foundry 開發生成式 AI 應用程式](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### 其他課程

課程 README 列出了同一團隊提供的相關課程。以下是很好的下一步：

| 如果你想學習…… | 可試試 |
| -- | -- |
| 傳統機器學習 | [初學者機器學習](https://aka.ms/ml-beginners) |
| 處理數據 | [初學者數據科學](https://aka.ms/datascience-beginners) |
| 生成式 AI 應用程式 | [初學者生成式 AI](https://github.com/microsoft/generative-ai-for-beginners) |
| 智能體 | [初學者 AI 智能體](https://github.com/microsoft/ai-agents-for-beginners) |
| 模型上下文協定 | [初學者 MCP](https://github.com/microsoft/mcp-for-beginners) |

如需完整清單，請參閱 [課程 README](./README.md) 中的「其他課程」部分。

### 社群

- 加入 [Microsoft Foundry Discord 伺服器](https://discord.gg/nTYy5BXMWG) 認識其他學員。
- 如有產品相關問題，請到 [Microsoft Foundry 開發者論壇](https://aka.ms/foundry/forum).
- 加入 [課程討論](https://github.com/microsoft/AI-For-Beginners/discussions) 或 [提交問題](https://github.com/microsoft/AI-For-Beginners/issues) ，以回報你發現的錯誤。

## 常見問題

以下項目收錄於 [疑難排解指南](./troubleshoot.md)。請先從該指南開始，按照步驟操作。

| 如果你遇到…… | 請參閱 |
| -- | -- |
| `ModuleNotFoundError` 或匯入錯誤，或 Python 版本不正確 | Python 環境問題 (項目 2) |
| `jupyter: command not found` | 未安裝 Jupyter (項目 3) |
| 版本衝突或套件不相容警告 | 相依性版本衝突 (項目 4) |
| 缺少設定，或 `KeyError` 設定值 | 未設定環境變數 (項目 5) |
| 無法開啟的筆記本 | 無法開啟或執行筆記本 (項目 6) |
| 核心停止運作或重新啟動，或記憶體耗盡 | 核心崩潰或凍結 (項目 7) |
| 筆記本執行緩慢 | 筆記本執行緩慢 (項目 8) |
| 複製失敗 | 無法正常複製儲存庫 (項目 1) |

仍然無法解決？請先搜尋 [現有問題](https://github.com/microsoft/AI-For-Beginners/issues) ，然後提交新問題，並附上課程名稱和完整錯誤訊息。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->