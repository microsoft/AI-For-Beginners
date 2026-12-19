# 變更記錄

此檔案按由新至舊順序記錄英語課程內容的重要變更。翻譯由以下工具自動完成 [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator)，因此不會在此列出。如某項變更會令學員留意到，請在最新日期下新增一行。 [AGENTS.md](./AGENTS.md) 說明變更規則。

## 2026 年 12 月 12 日

- **PyTorch Lightning 介紹.** 「 [框架」課堂](./lessons/3-NeuralNetworks/05-Frameworks/README.md) 現已連結至一個 MNIST 實作筆記本，比較手動 PyTorch 訓練迴圈與 Lightning，包括驗證曲線、測試及檢查點還原。內容根據 @pravin-python 的貢獻編寫。
- **Deep Q-Networks.** [第 22 課](./lessons/6-Other/22-DeepRL/README.md) 新增了一個以 @pravin-python 貢獻為基礎的 PyTorch CartPole DQN 筆記本。筆記本使用 Gymnasium、重播記憶體及目標網絡，區分終止狀態與時間限制，並報告使用固定隨機種子的訓練結果及保留資料評估結果。

一次內容更新：將筆記本改用現行程式庫和模型、修正說明、修復連結，並新增工具以顯示筆記本是否確實執行過。

### 模型與 AI 服務

- **DALL·E 已退役.** [多模態網絡](./lessons/X-Extras/X1-MultiModal/README.md) 現以歷史角度介紹 DALL·E，並說明取代它的圖像模型。Pixray VQGAN+CLIP 程式庫已標示為歷史示例。
- **新增選修實驗.** [使用 MAI 圖像模型生成及編輯圖像](./lessons/4-ComputerVision/X1-MAIVision/README.md) 是一個託管實驗，需付費。該實驗於 2026-12-11 在一個模型上進行了即時測試 (生成及編輯)，而其用戶端不會跟隨重新導向。即時測試顯示，服務會要求用戶端等待，並透過 `retry-after-ms` 標頭傳送提示，因此用戶端現會讀取該標頭；受限制的請求 (HTTP 429) 亦不會再耗用圖像額度。實驗的狀態說明列出哪些項目曾及未曾進行即時測試。 [電腦視覺概覽](./lessons/4-ComputerVision/README.md)、「 [GAN 課堂](./lessons/4-ComputerVision/10-GANs/README.md) 」及多模態課堂現已連結至該實驗。
- **兩個選修 Foundry 實驗.** [Foundry Local](./lessons/X-Extras/X2-FoundryLocal/README.md) 可在你自己的電腦上執行小型語言模型，無需帳戶或金鑰，亦不會在你同意前下載任何內容。你可用 20 條有標籤的問題為模型評分，並讓它呼叫唯讀查詢工具。 [雲端 Microsoft Foundry](./lessons/X-Extras/X3-Foundry/README.md) 需要 Azure 訂閱，並可能產生費用。它使用 Microsoft Entra ID 登入，而非使用金鑰；它會呼叫託管部署並建立可棄置的提示代理。該雲端實驗於 2026-12-11 使用一個模型進行過一次即時測試。其 README 列出哪些項目曾及未曾執行，並記錄該模型未能通過課程的六個月生命週期檢查，因此實驗不會指定任何模型供你部署。
- **選修嵌入實驗.** [使用本機模型比較嵌入](./lessons/X-Extras/X4-Embeddings/README.md) 可在你自己的電腦上透過 Foundry Local 執行小型嵌入模型，無需帳戶或金鑰，亦不會在你同意前下載任何內容。它會在 20 條虛構課程問題及 8 組句子配對上，比較該模型與純詞袋方法。在一部 Windows 11 手提電腦上進行的四次測試中，使用詞袋方法時，最近鄰在 20 條問題中有 7 條的標籤正確；使用嵌入模型時則有 15 條。README 解釋這只是一次小型實驗，並非基準測試。 [第 14 課](./lessons/5-NLP/14-Embeddings/README.md) 及 [Foundry Local 實驗](./lessons/X-Extras/X2-FoundryLocal/README.md) 現已連結至該實驗。我們只在 Windows 上使用 CPU 執行真實模型；macOS、Linux、GPU 及 NPU 均未有測試。
- **託管 Foundry 實驗中的代理技能.** 「 [Microsoft Foundry 實驗](./lessons/X-Extras/X3-Foundry/README.md) 」新增了選修的第 5 部分。它會使用及不使用小型純文字代理技能提出相同問題，顯示模型是否載入技能，並計算技能額外耗用的請求及 token 數量。離線審查工具 `skill_review.py`會在發出任何請求前檢查技能資料夾。Agent Framework 會從學員自己的磁碟讀取技能，因此不會在 Foundry 專案中儲存任何內容。Foundry 自己的服務端技能仍是預覽功能，因此實驗不會使用它們。新增部分曾使用 `--limit 5` (一個模型進行一次即時測試；使用及不使用技能時均答對 5 題中的 4 題，而模型在 5 條問題中的 3 條載入了技能)；完整的 20 題測試並未執行。清理步驟現為第 9 步。
- **語言模型.** [第 20 課](./lessons/5-NLP/20-LangModels/README.md) 取代了未經核實的 GPT 說法，並將 Write With Transformer 連結標示為較舊的 GPT-2 示範。 [NLP 概覽](./lessons/5-NLP/README.md) 現已不再以 GPT-3 作為示例。
- **語言模型範例.** [GPT 筆記本](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb) 以開放的 SmolLM2-360M 模型取代 GPT-1。GPT-1 是 2018 年的模型，無法遵循少樣本提示。由於 bfloat16 檢查點在 CPU 上極慢，因此筆記本以 float32 載入模型。筆記本會說明哪些呼叫使用抽樣、哪些使用貪婪解碼；其儲存的輸出則來自一次完整執行，採用筆記本所述的較短生成長度。
- **Transformers 課堂.** [第 18 課](./lessons/5-NLP/18-Transformers/README.md) 刪除了 OpenGPT3 的說法，並改用標準 BERT 識別碼。
- **命名實體識別.** 「 [實驗](./lessons/5-NLP/19-NER/lab/README.md) 使用 BiomedBERT 模型名稱，並修正了範例程式碼。
- **歷史標籤.** 「 [物件偵測](./lessons/4-ComputerVision/11-ObjectDetection/README.md) 中的舊 YOLO 和 RetinaNet Keras 程式碼庫已標示為歷史項目。 [深度強化學習](./lessons/6-Other/22-DeepRL/README.md) 修正了 AlphaZero 的說法，並移除了已退役的 Project Bonsai 連結。 [圖像分類器示例](./examples/03-image-classifier.ipynb) 現已不再稱 MobileNetV2 為最先進模型。
- **模型生命週期檢查.** [etc/model-preflight](./etc/model-preflight/README.md) 新增兩項檢查，透過附有日期的證據記錄託管模型或 Foundry Local 別名是否可在課堂中使用。

### 不再能執行的程式碼

- **PyTorch NER 貢獻.** [第 19 課](./lessons/5-NLP/19-NER/README.md) 新增了 @pravin-python 的 transformer 微調筆記本，與 TensorFlow LSTM 示例並列。筆記本使用固定版本的課堂相依項目、不可變的模型及資料集修訂版本，並進行實體層級評估。筆記本及課堂會一致地解碼孤立 `I-` 標籤，並使用 `seqeval`；針對孤立標籤及實體類型變更的測試亦涵蓋其中。開放權重模型的生命週期日期仍明確標示為未經核實。
- **訓練自己的嵌入.** [第 15 課](./lessons/5-NLP/15-LanguageModeling/README.md#training-word2vec-and-fasttext-with-gensim) 新增了 @pravin-python 的 Word2Vec 和 FastText Gensim 筆記本，並已配合現行課程輔助工具調整。它包含獨立的 Python 3.11/／3.12 環境，並會檢查空白或只包含未知詞的文章是否會產生空的嵌入詞袋，而非不相關的詞語。
- **電腦視覺.** 以下主題的筆記本： [遷移學習](./lessons/4-ComputerVision/08-TransferLearning/README.md), [自動編碼器](./lessons/4-ComputerVision/09-Autoencoders/README.md), [風格遷移](./lessons/4-ComputerVision/10-GANs/README.md) 及 [分割](./lessons/4-ComputerVision/12-Segmentation/README.md) 現已使用現行 TorchVision 和 Keras API。
- **分割.** 「 [第 12 課](./lessons/4-ComputerVision/12-Segmentation/README.md) 中的 PyTorch 筆記本不再產生全部都是前景的遮罩。
- **自然語言處理.** 課堂 14、16、17 及 18 共用的 `torchnlp.py` 輔助工具，以及以下主題的筆記本： [嵌入](./lessons/5-NLP/14-Embeddings/README.md), [RNN](./lessons/5-NLP/16-RNN/README.md), [transformer](./lessons/5-NLP/18-Transformers/README.md) 及 [命名實體識別](./lessons/5-NLP/19-NER/README.md) 均已修正 BERT 輸入、未知 token 處理及 NER 評估。
- **不使用 torchtext 的第 13 課.** [文字表示](./lessons/5-NLP/13-TextRep/README.md) 使用標準程式庫輔助工具載入 AG News 並建立其詞彙表， `nlpdata.py`，因為 torchtext 已不再維護。下載內容會以雜湊值核對，下載的資料會被 Git 忽略，而該輔助工具亦有離線測試。這是原型。
- **Gymnasium.** 第 22 課中的 CartPole 筆記本及 MountainCar 實驗 [現已](./lessons/6-Other/22-DeepRL/README.md) 由舊有的 `gym` 套件改用 Gymnasium。PyTorch CartPole 筆記本會設定隨機種子，令結果可以重現。Q-learning 筆記本會保留最佳 Q-table 的實際副本： `Qbest = Q` 只為相同的表格設定第二個名稱，因此動畫重播的是最後一個表格，而非最佳表格。
- **概念圖.** 「 [ConceptNet 筆記本](./lessons/2-Symbolic/MSConceptGraph.ipynb) 會顯示請求失敗，而非將其隱藏。
- **NLP 的 TensorFlow 筆記本.** 以下主題的 TensorFlow 筆記本： [文字表示](./lessons/5-NLP/13-TextRep/README.md), [語言建模](./lessons/5-NLP/15-LanguageModeling/README.md), [RNN](./lessons/5-NLP/16-RNN/README.md) 及 [文字生成](./lessons/5-NLP/17-GenerativeNetworks/README.md) 均已改用 Keras 3 `TextVectorization`。嵌入筆記本改用 Gensim 4 和 Keras 3；命名實體識別筆記本會重新載入其資料集；而 transformer 筆記本則移除了 Keras 3 無法執行的 BERT 程式碼單元。
- **移除 Scratch 筆記本.** `lessons/6-Other/22-DeepRL/tmp.ipynb` 已刪除。沒有任何內容連結至它；它匯入了舊版 `gym` 套件，並使用了 Keras 3 不接受的 Keras 最佳化器引數 (`lr`) 。

### 說明修正

- [簡介](./lessons/1-Intro/README.md)：更新了語音助理示例。
- [符號式 AI](./lessons/2-Symbolic/README.md), [你自己的框架](./lessons/3-NeuralNetworks/04-OwnFramework/README.md), [PyTorch 和 Keras](./lessons/3-NeuralNetworks/05-Frameworks/README.md) 及 [AI 倫理](./lessons/7-Ethics/README.md)：修正了說明。
- [遺傳演算法](./lessons/6-Other/21-GeneticAlgorithms/README.md)：描述不再承諾可得出最佳解。
- 倫理課堂的測驗後問題不再指出歧視只有單一成因。這項修正及以下兩項測驗錯字修正均已套用至英語測驗來源， `etc/quiz-src/questions-en.txt`。測驗應用程式載入的英語測驗資料 (位於第 9、18 及 24 課的 `etc/quiz-app/src/assets/translations/en`中；該資料夾存放英語來源，並非翻譯) ，現已由該來源重新產生；25 個檔案的產生器輸出均與儲存庫相符。我們沒有建置或執行測驗應用程式。 `etc/quiz-src/qzmkjson.py`使用
- [CNN 架構](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)：修正了 ResNet 變體名稱及區塊數目。
- [遷移學習](./lessons/4-ComputerVision/08-TransferLearning/README.md)：對各模型適用範圍的建議更準確，寵物品種數目正確，並修正了 TensorFlow 筆記本中有關驗證集與測試集的措辭。
- [分割](./lessons/4-ComputerVision/12-Segmentation/README.md)：已識別 PH2 資料集，並說明各項分數。
- 嵌入筆記本：正確描述 GloVe，修正了 Word2Vec 和 GloVe 的混淆，並標明只在訓練資料上量度的準確率。
- 已恢復 PyTorch transformer 筆記本中的 BERT 輸入及訓練說明，NER 筆記本亦為初學者解釋了保留資料評估。
- [自動編碼器](./lessons/4-ComputerVision/09-Autoencoders/README.md)：PyTorch 筆記本中的對抗式自動編碼器從未訓練其判別器，因為其前向傳遞略過了最後一層，而更新步驟使用了解碼器的最佳化器。現在已修正並能訓練。變分自動編碼器會以其損失函數所假設的標準差 `exp(0.5 * z_log)` 進行抽樣；去噪器會為每個批次產生新的雜訊，而 `vae.png` 圖表亦已加入替代文字。
- [你自己的框架](./lessons/3-NeuralNetworks/04-OwnFramework/README.md)：筆記本不再反向描述 0-1 損失。該損失會計算錯誤次數，而公式、程式碼及圖表現已一致。
- PyTorch 嵌入筆記本確實會將 word2vec 向量複製到嵌入矩陣中 (將其中一列的 `.data` 設為某值並沒有任何作用)，而 CBoW 筆記本亦不再互換訓練集和測試集。
- [風格轉換](./lessons/4-ComputerVision/10-GANs/README.md)：第一個筆記本的圖片下載功能可在 Windows 上運作，而且不再覆寫儲存庫中的圖片；筆記本亦會先將圖片轉換為 float32 `preprocess_input`，因為 uint8 數值會溢位回繞。第二個使用 TensorFlow 1 圖模式程式碼的筆記本，已改寫為 Keras 3。
- 修正了 8 個筆記本中的 15 個錯字、英文測驗原始碼中的兩個錯字、測驗應用程式 README 中的測驗數目，以及 README 表格和測驗備註中的六個小錯誤。

### 無障礙功能

- 圖表 [NLP](./lessons/5-NLP/18-Transformers/README.md) 和 [分割](./lessons/4-ComputerVision/12-Segmentation/README.md) 課程現已加入供螢幕閱讀器使用者閱讀的描述。
- 符號式 AI 課程中的筆記本連結 [符號式 AI 課程](./lessons/2-Symbolic/README.md) 使用具描述性的連結文字。

### 連結

- 已修正多代理程式課程中指向 PyTorch Lightning、Microsoft Concept Graph 和一篇 arXiv 論文的失效連結 [多代理程式課程](./lessons/6-Other/23-MultiagentSystems/README.md)。修正了框架課程中的 Dropout 錨點。透過 DOI 連結 PH2 論文。為倫理測驗連結加上結尾斜線。
- 修正了根目錄 README、心智圖和多個課程頁面中的其他失效及已移動連結。

### 設定與環境

- 將獨立的第 15 課 Gensim 環境更新至 Gensim 4.4.0、Matplotlib 3.11.2 和 scikit-learn 1.9.1。鎖定 SciPy 1.17.1，這個版本支援課程在 Python 3.11 和 3.12 上使用的 NumPy 1.26.4。
- 將 TensorFlow 和 TensorBoard 2.21 與 TensorFlow Text 2.21.1 及 TensorFlow Datasets 4.9.10 配合更新。同步更新 imageio 和 scikit-image，並加入缺少的 TensorFlow Datasets 先決條件。保留 NumPy 1.26 和 SciPy 1.13：鎖定 Keras 3.15，因為 Keras 3.16 使用 NumPy 1.26 儲存權重時會失敗；並鎖定 PyArrow 25。移除未使用的 TensorFlow Hub 相依項目，因為它在目前的 setuptools 下無法匯入。加入資料集準備、訓練、模型儲存和載入、TensorBoard 事件、圖片調整大小及 Parquet 檔案的離線檢查。
- 在課程、dev container 和 Binder 需求檔中一併將 Gensim 更新至 4.4.0、smart-open 更新至 10.0.3。保留現有的 NumPy、SciPy 和 TensorFlow 版本。加入離線檢查，以訓練小型 Word2Vec 模型，以及讀取和寫入壓縮詞向量；完整的預訓練嵌入筆記本仍需另外驗證。
- 已移除未使用的舊版 `.devcontainer/Dockerfile`，它安裝套件時不會檢查成品雜湊值。現時使用的 dev container 仍採用由 `.devcontainer/devcontainer.json`選取的映像和 conda 環境；其設定沒有變更。MAI image lab 的離線假伺服器現會編碼回應標頭中的控制字元，並加入了重新導向標頭的回歸測試。
- 已更新 [設定](./lessons/0-course-setup/setup.md) 和 [執行方法](./lessons/0-course-setup/how-to-run.md) 指南。現已說明支援的 Python 版本：Python 3.11 或 3.12，正如 [troubleshoot.md](./troubleshoot.md) 所述。
- `requirements.txt`, `.devcontainer/requirements.txt` 和 `binder/requirements.txt` 加入 Gymnasium 和 PyTorch Lightning，並修正 Binder 的 Keras 版本鎖定。
- 根目錄和 dev container 的需求檔現已鎖定 `transformers` 5.26.0 和 `tokenizers` 0.23.3，而且這三個檔案都不再列出舊有的 `gym` 套件，因為沒有課程會匯入它 (課程使用 Gymnasium)。我們在新的 Python 3.12 環境中安裝了較早版本的根目錄檔案，該版本仍列有 `gym`， (TensorFlow 2.17.0、Keras 3.16.0): `pip check` 環境乾淨，兩個 TensorFlow 筆記本完整執行，另外四個筆記本各自的首六個儲存格亦成功執行。我們尚未安裝目前版本的最終檔案；解析器檢查顯示，只有 `promise`需要由原始碼建置，因此在 Python 3.12 上沒有 wheel。其他 TensorFlow 筆記本未在此堆疊上執行。六個會呼叫 `tfds.load` 的 NLP 筆記本需要改用 `lessons/5-NLP/requirements-tf.txt` ：對於已鎖定的 TensorFlow 2.17，pip 會選擇 `protobuf` 4.25.9 和 `tensorflow-metadata` 1.21.0，而使用這兩個版本時， `import tensorflow_datasets` 會失敗 (我們在未安裝 TensorFlow 的情況下重現了這個問題； [troubleshoot.md](./troubleshoot.md) 列出了錯誤訊息).
- 近乎空白的佔位套件 `huggingface==0.0.1` 不再於根目錄、dev container、Binder 和 TensorFlow NLP 需求檔中鎖定。它沒有宣告任何相依項目，也沒有課程會匯入它：課程使用 `transformers` 。 `tokenizers`.
- README 說明如何選擇本機或託管模型路徑，而執行方法則指向可選的語言模型額外套件。
- 根目錄中的環境檔 (`environment.yml` 、 `.devcontainer` 和 `binder`) dev container 映像不再安裝 torchtext 和 torchdata。沒有課程會匯入它們，而且最後一個 torchtext 版本是為 PyTorch 2.3.0 建置，因此保留它會拖慢 PyTorch 的更新。
- `environment.yml` (根目錄和 `.devcontainer`) 現已鎖定 Python 3.12，不再讓版本保持未指定。對於 Python 3.13 或更新版本，pip 解析器找不到已鎖定的 TensorFlow、Gensim 和 pandas 的 wheel。Binder 保留 Python 3.11，因為 repo2docker 對該版本的支援最佳；而 `tensorflow-text` 在 2026 年 12 月的解析器檢查中，2.17.0 可在 3.11 上解析成功，但在 3.12 上則不行。 [執行方法](./lessons/0-course-setup/how-to-run.md) 說明了這點。這些版本鎖定只透過 pip 解析器檢查：進行變更的電腦沒有安裝 conda 或 Docker，因此沒有建立 conda 環境、dev container 或 Binder 映像。
- dev container 以其 Python 3.12 conda 環境命名，而預設直譯器現指向 `/opt/conda/envs/ai4beg/bin/python`，conda 通常會在此建立 `ai4beg` 環境。由於沒有建立 dev container，這個路徑尚未驗證。
- `binder/postBuild.sh` 已刪除。repo2docker 會執行名為 `postBuild`的檔案，因此 Binder 從未執行這個指令碼，而它唯一的一行 `conda update -n base -c conda-forge conda`也沒有 `-y` 。
- `lessons/5-NLP/requirements-pytorch.txt` 以筆記本實際匯入的套件取代過往的版本鎖定，而 `lessons/5-NLP/requirements-tf.txt` 則更新至 TensorFlow 2.21 和 Keras 3。TensorFlow 檔案不再列出 `transformers`，因為 Transformers v5 已移除其 TensorFlow 後端，而且沒有 TensorFlow 筆記本會匯入它。檔案亦加入了 `importlib_resources`，它 `tensorflow-datasets` 會匯入該套件，但只會在 Python 低於 3.9 時宣告該相依項目；若不加入它， `tfds.load` 在全新安裝時便會失敗。

### 測試與證據

- [etc/notebook-tests](./etc/notebook-tests/README.md) 加入一個測試框架，可在全新核心中執行筆記本，並在工作目錄以外儲存已執行的副本和 JSON 報告。另附有 NLP 輔助程式及 NER 評估的回歸測試。
- [etc/compat-check](./etc/compat-check/README.md) 是一個可選的檢查工具。它會詢問 pip 解析器，檢查每個需求檔能否在 Python 3.11 至 3.15、Windows 和 Linux 上透過 wheel 安裝，而且不會安裝任何套件。它附有已記錄的結果，因此測試可離線執行；亦附有一份草擬 CI 工作流程，並放在 `.github` 之外，不會啟用。
- MAI、Foundry Local、託管 Foundry 和 embeddings labs 均設有離線測試。託管 lab 的 README 說明哪些部分曾對照實際服務執行，哪些則沒有。
- 我們在 Windows 上使用多個 Python 版本執行離線測試。compat-check 測試 (87) 和模型預檢測試 (172) 在 Python 3.10 至 3.15 上通過，而 Foundry Local lab 的測試 (62) 在 3.11 至 3.15 上通過。Foundry Local SDK 2.4.1 亦能在 3.14 上安裝和匯入。託管 Foundry lab 的測試 (275) 在 3.11、3.12、3.13 和 3.14 上通過；在 3.15 上，其指令碼則如預期般顯示版本訊息後停止。embeddings lab 的測試 (70) 在 3.11 至 3.15 上通過，而 MAI lab 的測試 (22) 在 3.11 至 3.14 上通過。筆記本測試框架的測試 (18) 以及 NLP 輔助程式測試 (18 項，其中一項略過) 在 3.14 和 3.15 上通過。
- 我們在新的 Python 3.13 環境中安裝了 `lessons/5-NLP/requirements-pytorch.txt` 和 `lessons/5-NLP/requirements-tf.txt` ， (`pip check` 安裝過程順利) ，並讓七個 PyTorch 筆記本和六個 TensorFlow Datasets 筆記本各自執行首六個程式碼儲存格。這些只是冒煙測試，並非完整執行。這項檢查發現 TensorFlow 檔案缺少 `importlib_resources` 一行。

### 文件

- [AGENTS.md](./AGENTS.md) 已改寫，現列明翻譯 (不得手動編輯)、模型 (不得使用已棄用的模型；最好確保模型可用至少六個月，並在替換後重新驗證) 以及證據方面的規則。
- [CONTRIBUTING.md](./CONTRIBUTING.md) 已改寫，列出相同規則和拉取要求清單。 [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md), [SUPPORT.md](./SUPPORT.md) 和此變更紀錄是新增至根目錄的檔案，現在亦有一份 [拉取要求範本](./.github/PULL_REQUEST_TEMPLATE.md).
- 翻譯意見現會提交至 [Co-op Translator 問題頁面](https://github.com/Azure/co-op-translator/issues/new/choose). [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md) 說明原因，而儲存庫內的翻譯表格則改為連結至該專案。
- [study_guide.md](./study_guide.md) 是新增的檔案，可協助學習者選擇學習路徑、規劃每課所需時間，並判斷何時適合進入下一階段；README 亦已連結至此檔案。
- [troubleshoot.md](./troubleshoot.md) 不再引導學習者使用 Microsoft 已停用的 Azure Notebooks，改為建議使用 Azure Machine Learning 中的筆記本。檔案亦新增一項說明，處理某個 TensorFlow 筆記本似乎卡在卷積運算上的情況，列出可嘗試的一項設定和我們的測量結果。

### 鳴謝

- 這次更新納入了兩項原本以拉取要求形式提出的貢獻，並在提交紀錄中列出作者：@SoulmatelynchVFX 修正了心智圖中關於過度擬合的項目 [心智圖](./etc/Mindmap.md) ([#785](https://github.com/microsoft/AI-For-Beginners/pull/785)) ，以及 @crispyaus 修正了 [自動編碼器](./lessons/4-ComputerVision/09-Autoencoders/README.md) 和 [語言模型](./lessons/5-NLP/20-LangModels/README.md) 課程中的錯字 ([#783](https://github.com/microsoft/AI-For-Beginners/pull/783))。@Lanqiao-Luca 的 [#788](https://github.com/microsoft/AI-For-Beginners/pull/788)則恢復了課程和倫理測驗的連結，與本次更新中已有的修正有所重疊。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->