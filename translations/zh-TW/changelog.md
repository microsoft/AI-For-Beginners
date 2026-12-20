# 變更記錄

此檔案記錄英文課程內容的重要變更，最新的列在最前面。翻譯由 [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator)自動完成，因此不會列在此處。如果學習者會注意到某項變更，請在最新日期下方新增一行。 [AGENTS.md](./AGENTS.md) 說明變更規則。

## 2026 年 12 月 12 日

- **PyTorch Lightning 介紹.** 「 [架構」課程](./lessons/3-NeuralNetworks/05-Frameworks/README.md) 現在連結至一個 MNIST 實作筆記本，比較手動 PyTorch 訓練迴圈與 Lightning，內容包括驗證曲線、測試和檢查點還原。此內容根據 @pravin-python 的貢獻製作。
- **深度 Q 網路.** [第 22 課](./lessons/6-Other/22-DeepRL/README.md) 新增了根據 @pravin-python 貢獻製作的 PyTorch CartPole DQN 筆記本。筆記本使用 Gymnasium、重播記憶體和目標網路，區分終止狀態與時間限制，並回報使用固定種子的訓練結果和保留資料評估結果。

一次內容更新：將筆記本改用目前的程式庫和模型、修正說明、修復連結，並新增可驗證筆記本是否確實執行的工具。

### 模型與 AI 服務

- **DALL·E 已退役.** [多模態網路](./lessons/X-Extras/X1-MultiModal/README.md) 現在將 DALL·E 作為歷史介紹，並說明取代它的影像模型。Pixray VQGAN+CLIP 程式庫已標示為歷史範例。
- **新增選修實驗.** [使用 MAI 影像模型生成與編輯影像](./lessons/4-ComputerVision/X1-MAIVision/README.md) 這是一項代管實驗，需付費。2026-12-11 曾以一個模型進行即時測試 (生成與編輯)，且其用戶端不會跟隨重新導向。即時執行時發現，服務會要求用戶端等待，並透過 `retry-after-ms` 標頭傳送資訊，因此用戶端現在會讀取該標頭，而遭節流的請求 (HTTP 429) 不再耗用影像額度。實驗的狀態說明列出哪些項目曾經或未曾即時執行。 [電腦視覺概覽](./lessons/4-ComputerVision/README.md)、 [GAN 課程](./lessons/4-ComputerVision/10-GANs/README.md) 和多模態課程都連結至此。
- **兩個選修 Foundry 實驗.** [Foundry Local](./lessons/X-Extras/X2-FoundryLocal/README.md) 可在自己的電腦上執行小型語言模型，不需帳戶或金鑰，也不會在您同意前下載任何內容。您可以用 20 道已標記的題目為模型評分，並讓它呼叫唯讀查詢工具。 [雲端中的 Microsoft Foundry](./lessons/X-Extras/X3-Foundry/README.md) 需要 Azure 訂用帳戶，且可能產生費用。它使用 Microsoft Entra ID 登入，而非金鑰，呼叫代管部署，並建立可丟棄的提示代理程式。雲端實驗曾於 2026-12-11 使用一個模型進行一次即時測試。其 README 列出哪些項目曾經或未曾執行，並記錄此模型未通過課程的六個月生命週期檢查，因此實驗不會替您指定要部署的模型。
- **選修嵌入實驗.** [使用本機模型比較嵌入](./lessons/X-Extras/X4-Embeddings/README.md) 可在自己的電腦上透過 Foundry Local 執行小型嵌入模型，不需帳戶或金鑰，也不會在您同意前下載任何內容。它會以 20 個自行編寫的課程問題和 8 組句子配對，比較該模型與純詞袋方法。在一台 Windows 11 筆記型電腦上的四次執行中，詞袋方法有 20 題中的 7 題由最近鄰取得正確標籤，而嵌入模型則有 20 題中的 15 題；README 說明這只是一次小型實驗，而非基準測試。 [第 14 課](./lessons/5-NLP/14-Embeddings/README.md) 和 [Foundry Local 實驗](./lessons/X-Extras/X2-FoundryLocal/README.md) 都連結至此。我們只在 Windows 上使用 CPU 執行了實際模型；macOS、Linux、GPU 和 NPU 均未測試。
- **代管 Foundry 實驗中的代理程式技能.** 「 [Microsoft Foundry 實驗](./lessons/X-Extras/X3-Foundry/README.md) 」有選修的第 5 部分。這部分會使用和不使用小型純文字代理程式技能來詢問相同問題，顯示模型是否載入該技能，並計算技能額外耗用的請求數和權杖數。離線檢查工具 `skill_review.py`會在送出任何請求前檢查技能資料夾。Agent Framework 會從學習者自己的磁碟讀取技能，因此不會將任何內容儲存在 Foundry 專案中。Foundry 自己的服務端技能仍是預覽功能，因此實驗不會使用它們。新增的部分曾於 `--limit 5` (2026-12-11 使用技能與不使用技能各即時執行一次，兩種情況都答對 5 題中的 4 題，而模型在 5 道題中的 3 道題載入了技能)；完整的 20 題測試未執行。清理步驟現在是步驟 9。
- **語言模型.** [第 20 課](./lessons/5-NLP/20-LangModels/README.md) 取代了未經驗證的 GPT 說法，並將 Write With Transformer 連結標示為較舊的 GPT-2 示範。 [NLP 概覽](./lessons/5-NLP/README.md) 不再以 GPT-3 作為範例。
- **語言模型範例.** [GPT 筆記本](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb) 以開放權重的 SmolLM2-360M 模型取代 GPT-1；GPT-1 是 2018 年的模型，無法遵循少樣本提示。筆記本以 float32 載入模型，因為 bfloat16 檢查點在 CPU 上極慢。筆記本會說明哪些呼叫採樣、哪些採用貪婪解碼，而儲存的輸出則來自一次完整執行，並使用筆記本所述的較短生成長度。
- **Transformers 課程.** [第 18 課](./lessons/5-NLP/18-Transformers/README.md) 移除了 OpenGPT3 的說法，並改用標準的 BERT 識別碼。
- **命名實體辨識.** 「 [實驗](./lessons/5-NLP/19-NER/lab/README.md) 」使用 BiomedBERT 模型名稱，且已修正範例程式碼。
- **歷史標示.** 「 [物件偵測](./lessons/4-ComputerVision/11-ObjectDetection/README.md) 」中的舊 YOLO 和 RetinaNet Keras 儲存庫已標示為歷史資料。 [深度強化學習](./lessons/6-Other/22-DeepRL/README.md) 修正了 AlphaZero 的說法，並移除已退役的 Project Bonsai 連結。 [影像分類器範例](./examples/03-image-classifier.ipynb) 不再將 MobileNetV2 稱為最先進技術。
- **模型生命週期檢查.** [等/model-preflight](./etc/model-preflight/README.md) 新增兩項檢查，並以附有日期的證據記錄代管模型或 Foundry Local 別名是否可在課程中使用。

### 已無法執行的程式碼

- **PyTorch NER 貢獻.** [第 19 課](./lessons/5-NLP/19-NER/README.md) 在 TensorFlow LSTM 範例旁新增了 @pravin-python 的 transformer 微調筆記本，並固定課程相依項目、不可變的模型與資料集版本，以及實體層級評估。筆記本和課程會一致地解碼沒有對應實體的 `I-` 標籤；針對沒有對應實體的標籤和實體類型變更也加入了專項測試。開放權重模型的生命週期日期仍明確標示為未經驗證。 `seqeval`。開放權重模型的生命週期日期仍明確標示為未經驗證。
- **訓練自己的嵌入.** [第 15 課](./lessons/5-NLP/15-LanguageModeling/README.md#training-word2vec-and-fasttext-with-gensim) 新增了 @pravin-python 使用 Gensim 製作的 Word2Vec 和 FastText 筆記本，並與目前的課程輔助工具保持一致。筆記本包含獨立的 Python 3.11/3.12 環境，並檢查空白文章或只含未知詞的文章是否會產生空的嵌入詞袋，而不是無關的詞。
- **電腦視覺.** 以下筆記本： [遷移學習](./lessons/4-ComputerVision/08-TransferLearning/README.md), [自動編碼器](./lessons/4-ComputerVision/09-Autoencoders/README.md), [風格遷移](./lessons/4-ComputerVision/10-GANs/README.md) 和 [分割](./lessons/4-ComputerVision/12-Segmentation/README.md) 都改用目前的 TorchVision 和 Keras API。
- **分割.** 第 12 課中的 PyTorch 筆記本 [第 12 課](./lessons/4-ComputerVision/12-Segmentation/README.md) 不再產生全是前景的遮罩。
- **自然語言處理.** 第 14、16、17 和 18 課共用的 `torchnlp.py` 輔助工具，以及以下筆記本： [嵌入](./lessons/5-NLP/14-Embeddings/README.md), [RNN](./lessons/5-NLP/16-RNN/README.md), [transformer](./lessons/5-NLP/18-Transformers/README.md) 和 [命名實體辨識](./lessons/5-NLP/19-NER/README.md) 都修正了 BERT 輸入、未知權杖處理和 NER 評估。
- **不使用 torchtext 的第 13 課.** [文字表示](./lessons/5-NLP/13-TextRep/README.md) 使用標準程式庫的輔助工具載入 AG News 並建立詞彙表 `nlpdata.py`，因為 torchtext 已不再維護。下載內容會以雜湊值檢查，已下載的資料會由 Git 忽略，而輔助工具也有離線測試。這是原型。
- **Gymnasium.** 第 22 課中的 CartPole 筆記本和 MountainCar 實驗 [第 22 課](./lessons/6-Other/22-DeepRL/README.md) 從舊的 `gym` 套件移至 Gymnasium。PyTorch CartPole 筆記本會設定種子，讓結果可重現。Q-learning 筆記本會保留最佳 Q 表的實際副本： `Qbest = Q` 先前只是為同一張表另取名稱，因此動畫重播的是最後一張表，而非最佳表。
- **概念圖.** 「 [ConceptNet 筆記本](./lessons/2-Symbolic/MSConceptGraph.ipynb) 」會顯示請求失敗，而非將其隱藏。
- **NLP 的 TensorFlow 筆記本.** 以下 TensorFlow 筆記本： [文字表示](./lessons/5-NLP/13-TextRep/README.md), [語言建模](./lessons/5-NLP/15-LanguageModeling/README.md), [RNN](./lessons/5-NLP/16-RNN/README.md) 和 [文字生成](./lessons/5-NLP/17-GenerativeNetworks/README.md) 都使用 Keras 3 `TextVectorization`。嵌入筆記本改用 Gensim 4 和 Keras 3，命名實體辨識筆記本會重新載入資料集，而 transformer 筆記本則移除了 Keras 3 無法執行的 BERT 程式碼儲存格。
- **移除從頭實作的筆記本.** `lessons/6-Other/22-DeepRL/tmp.ipynb` 已刪除。沒有任何內容連結至此筆記本，它匯入了舊的 `gym` 套件，並使用了 Keras 3 不接受的 Keras 最佳化器引數 (`lr`) 。

### 說明修正

- [簡介](./lessons/1-Intro/README.md)：更新了語音助理範例。
- [符號式 AI](./lessons/2-Symbolic/README.md), [你自己的架構](./lessons/3-NeuralNetworks/04-OwnFramework/README.md), [PyTorch 和 Keras](./lessons/3-NeuralNetworks/05-Frameworks/README.md) 以及 [AI 倫理](./lessons/7-Ethics/README.md)：修正了說明。
- [基因演算法](./lessons/6-Other/21-GeneticAlgorithms/README.md)：說明不再承諾能找到最佳解。
- 倫理課程中的測驗後問題不再指出歧視的單一成因。此項修正和下方兩項測驗中的錯字修正，都在英文測驗原始檔 `etc/quiz-src/questions-en.txt`中。測驗應用程式載入的英文測驗資料 (第 9、18 和 24 課位於 `etc/quiz-app/src/assets/translations/en`，這是存放英文原始內容而非翻譯的資料夾) ，並使用 `etc/quiz-src/qzmkjson.py`重新產生；所有 25 個檔案的產生結果都與儲存庫相符。我們沒有建置或執行測驗應用程式。
- [CNN 架構](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)：修正了 ResNet 變體名稱和區塊數量。
- [遷移學習](./lessons/4-ComputerVision/08-TransferLearning/README.md)：模型建議如實說明各模型的適用情況、寵物品種數量正確，並修正了 TensorFlow 筆記本中驗證集與測試集的用詞。
- [分割](./lessons/4-ComputerVision/12-Segmentation/README.md)：確認了 PH2 資料集，並說明了評分結果。
- 嵌入筆記本：正確說明 GloVe，修正 Word2Vec 和 GloVe 混淆之處，並將只在訓練資料上測得的準確度標示清楚。
- 已還原 PyTorch transformer 筆記本中的 BERT 輸入與訓練說明，並在 NER 筆記本中為初學者說明保留資料評估。
- [自動編碼器](./lessons/4-ComputerVision/09-Autoencoders/README.md)：PyTorch 筆記本中的對抗式自動編碼器從未訓練判別器，因為其前向傳播略過最後一層，而且更新步驟使用了解碼器的最佳化器。現在已能正常訓練。變分自動編碼器會使用損失函數所假設的標準差進行取樣 `exp(0.5 * z_log)` ，去雜訊器會為每個批次產生新的雜訊，而且 `vae.png` 圖表已新增替代文字。
- [你自己的架構](./lessons/3-NeuralNetworks/04-OwnFramework/README.md)：筆記本不再反向描述 0-1 損失。損失值會計算錯誤數量，現在公式、程式碼和圖表彼此一致。
- PyTorch 嵌入筆記本確實會將 word2vec 向量複製到嵌入矩陣中 (對其中一列的 `.data` 進行指派並沒有任何作用)，而且 CBoW 筆記本不再對調訓練集和測試集。
- [風格轉換](./lessons/4-ComputerVision/10-GANs/README.md)：第一個筆記本的圖片下載功能可在 Windows 上正常運作，且不再覆寫儲存庫中的圖片；此外，筆記本會先將圖片轉換為 float32，再 `preprocess_input`，因為 uint8 值會溢位回繞。第二個使用 TensorFlow 1 圖形程式碼的筆記本，已改寫為適用於 Keras 3。
- 修正了 8 個筆記本中的 15 個錯字、英文測驗原始檔中的 2 個錯字、測驗應用程式 README 中的測驗題數，以及 README 表格和測驗說明中的 6 個小錯誤。

### 無障礙

- 以下課程中的圖表： [NLP](./lessons/5-NLP/18-Transformers/README.md) 和 [分割](./lessons/4-ComputerVision/12-Segmentation/README.md) 現在都附有說明，方便螢幕閱讀器使用者閱讀。
- 以下課程中的筆記本連結： [符號式 AI 課程](./lessons/2-Symbolic/README.md) 現在使用具描述性的連結文字。

### 連結

- 已修正以下課程中指向 PyTorch Lightning、Microsoft Concept Graph 和一篇 arXiv 論文的失效連結： [多代理程式課程](./lessons/6-Other/23-MultiagentSystems/README.md)。修正了框架課程中的 Dropout 錨點。透過 DOI 連結 PH2 論文。為倫理測驗連結加上結尾斜線。
- 修正根目錄 README、心智圖和數個課程頁面中的其他失效及已移動連結。

### 設定與環境

- 將隔離的第 15 課 Gensim 環境更新至 Gensim 4.4.0、Matplotlib 3.11.2 和 scikit-learn 1.9.1。固定使用 SciPy 1.17.1，該版本在 Python 3.11 和 3.12 上支援本課程使用的 NumPy 1.26.4。
- 讓 TensorFlow 和 TensorBoard 2.21 與 TensorFlow Text 2.21.1 及 TensorFlow Datasets 4.9.10 相容。將 imageio 和 scikit-image 一併更新，並加入缺少的 TensorFlow Datasets 先決套件。保留 NumPy 1.26 和 SciPy 1.13：固定使用 Keras 3.15，因為 Keras 3.16 搭配 NumPy 1.26 儲存權重時會失敗；並固定使用 PyArrow 25。移除未使用的 TensorFlow Hub 相依套件，因為它在目前的 setuptools 版本中無法匯入。新增離線檢查，涵蓋資料集準備、訓練、模型儲存與載入、TensorBoard 事件、圖片調整大小和 Parquet 檔案。
- 在課程、開發容器和 Binder 的需求檔中，一併將 Gensim 更新至 4.4.0，並將 smart-open 更新至 10.0.3。保留現有的 NumPy、SciPy 和 TensorFlow 版本。新增離線檢查，以訓練小型 Word2Vec 模型，以及讀取和寫入壓縮詞向量；完整的預訓練嵌入筆記本仍需另行驗證。
- 移除了未使用的舊版 `.devcontainer/Dockerfile`，它會在未檢查成品雜湊值的情況下安裝套件。作用中的開發容器仍使用由 `.devcontainer/devcontainer.json`選定的映像和 conda 環境；其設定未變。MAI 影像實驗室的離線模擬伺服器現在會編碼回應標頭中的控制字元，並新增了重新導向標頭的迴歸測試。
- 已更新 [設定](./lessons/0-course-setup/setup.md) 和 [執行方式](./lessons/0-course-setup/how-to-run.md) 指南。現在已明確說明支援的 Python 版本：Python 3.11 或 3.12，正如 [troubleshoot.md](./troubleshoot.md) 所述。
- `requirements.txt`, `.devcontainer/requirements.txt` 以及 `binder/requirements.txt` 新增 Gymnasium 和 PyTorch Lightning，並修正 Binder 的 Keras 版本固定設定。
- 根目錄和開發容器的需求檔現在固定使用 `transformers` 5.26.0 與 `tokenizers` 0.23.3，且這三個檔案都不再列出舊的 `gym` 套件，因為沒有課程會匯入它（ (課程使用 Gymnasium)）。我們在新的 Python 3.12 環境中安裝了根目錄需求檔的較早版本，該版本仍列有 `gym`。 (TensorFlow 2.17.0、Keras 3.16.0): `pip check` 安裝過程順利，兩個 TensorFlow 筆記本完整執行，另外四個筆記本則各執行了前六個儲存格。我們尚未安裝目前版本的最終需求檔；解析器檢查顯示，只有 `promise`是由 pip 從原始碼建置，在 Python 3.12 上沒有 wheel。其他 TensorFlow 筆記本未使用此套件組合執行。六個呼叫 `tfds.load` 的 NLP 筆記本需要改用 `lessons/5-NLP/requirements-tf.txt` ：針對固定使用的 TensorFlow 2.17，pip 會選擇 `protobuf` 4.25.9 和 `tensorflow-metadata` 1.21.0，而搭配這兩個版本時 `import tensorflow_datasets` 會失敗 (；我們在未安裝 TensorFlow 的情況下重現了此問題； [troubleshoot.md](./troubleshoot.md) 列有錯誤訊息).
- 幾乎空白的佔位套件 `huggingface==0.0.1` 不再於根目錄、開發容器、Binder 和 TensorFlow NLP 需求檔中固定版本。它沒有宣告任何相依套件，也沒有課程會匯入它：課程使用 `transformers` 。 `tokenizers`.
- README 說明了如何選擇本機或代管模型路徑，而執行方式指南則列出選用的語言模型額外套件。
- 根目錄中的環境檔 (`environment.yml` 、 `.devcontainer` 和 `binder`) 以及開發容器映像現在都不會安裝 torchtext 和 torchdata。沒有課程會匯入它們，而且最新的 torchtext 版本是為 PyTorch 2.3.0 建置，因此保留它會限制 PyTorch 的更新。
- `environment.yml` (根目錄中的 `.devcontainer`) 現在固定使用 Python 3.12，而非不限定版本。對於 Python 3.13 或更新版本，pip 解析器找不到固定版本的 TensorFlow、Gensim 和 pandas 所需的 wheel。Binder 保留 Python 3.11，因為 repo2docker 對此版本的支援最佳；而 `tensorflow-text` 在 2026 年 12 月的解析器檢查中，2.17.0 可在 3.11 上解析成功，但在 3.12 上不行。 [執行方式](./lessons/0-course-setup/how-to-run.md) 中已說明這一點。這些版本固定設定只透過 pip 解析器檢查：進行變更的機器上沒有安裝 conda 或 Docker，因此未建置 conda 環境、開發容器或 Binder 映像。
- 開發容器以其 Python 3.12 conda 環境命名，預設直譯器現在指向 `/opt/conda/envs/ai4beg/bin/python`，conda 通常會在此處建立 `ai4beg` 環境。由於未建置開發容器，此路徑尚未驗證。
- `binder/postBuild.sh` 已刪除。repo2docker 會執行名為 `postBuild`的檔案，因此 Binder 從未執行此指令碼，而它唯一的一行 `conda update -n base -c conda-forge conda`也沒有 `-y` 。
- `lessons/5-NLP/requirements-pytorch.txt` 以筆記本實際匯入的套件取代歷史版本固定設定，而 `lessons/5-NLP/requirements-tf.txt` 則改用 TensorFlow 2.21 和 Keras 3。TensorFlow 需求檔不再列出 `transformers`，因為 Transformers v5 已移除 TensorFlow 後端，而且沒有 TensorFlow 筆記本會匯入它。檔案新增了 `importlib_resources`，其 `tensorflow-datasets` 有匯入，但只為 Python 3.9 以下版本宣告相依性；若未安裝它， `tfds.load` 在全新安裝時會失敗。

### 測試與佐證

- [等/notebook-tests](./etc/notebook-tests/README.md) 新增了一個測試架構，可在全新的核心中執行筆記本，並將已執行的副本和 JSON 報告儲存在檢出目錄之外。它也包含 NLP 輔助工具和 NER 評估的迴歸測試。
- [等/compat-check](./etc/compat-check/README.md) 是一個選用的檢查工具。它會詢問 pip 解析器，確認每個需求檔能否在 Python 3.11 至 3.15 的 Windows 和 Linux 上透過 wheel 安裝，且絕不會安裝任何內容。它附有記錄的結果，因此其測試可離線執行；另有一份草擬 CI 工作流程，放在 `.github` 之外，且未啟用。
- MAI、Foundry Local、代管 Foundry 和嵌入實驗室各自都有離線測試。代管實驗室的 README 說明了哪些部分曾連線至實際服務執行，哪些部分則沒有。
- 我們在 Windows 上使用多個 Python 版本執行離線測試。compat-check 測試 (87) 和模型預檢測試 (172) 在 Python 3.10 至 3.15 上通過，而 Foundry Local 實驗室的測試 (62) 在 3.11 至 3.15 上通過。Foundry Local SDK 2.4.1 也能在 3.14 上安裝並匯入。代管 Foundry 實驗室的測試 (275) 在 3.11、3.12、3.13 和 3.14 上通過；在 3.15 上，其指令碼會依設計顯示版本訊息並停止。嵌入實驗室的測試 (70) 在 3.11 至 3.15 上通過，而 MAI 實驗室的測試 (22) 在 3.11 至 3.14 上通過。筆記本測試架構的測試 (18) 以及 NLP 輔助工具測試 (18 項，其中 1 項略過) 在 3.14 和 3.15 上通過。
- 我們將 `lessons/5-NLP/requirements-pytorch.txt` 和 `lessons/5-NLP/requirements-tf.txt` 安裝到新的 Python 3.13 環境中 (`pip check` 安裝過程順利) ，並讓七個 PyTorch 筆記本和六個 TensorFlow Datasets 筆記本各執行前六個程式碼儲存格。這些是冒煙測試，並非完整執行。這項檢查發現 TensorFlow 檔案中缺少 `importlib_resources` 這一行。

### 文件

- [AGENTS.md](./AGENTS.md) 已改寫，現在訂定了翻譯規範 (不得手動編輯)、模型規範 (不得使用已棄用的模型，最好至少可用六個月；替換並重新驗證) 以及佐證資料規範。
- [CONTRIBUTING.md](./CONTRIBUTING.md) 已改寫，納入相同規範和 Pull Request 檢查清單。 [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md), [SUPPORT.md](./SUPPORT.md) 和本變更記錄都是新增於根目錄的檔案，現在也有一份 [Pull Request 範本](./.github/PULL_REQUEST_TEMPLATE.md).
- 翻譯回饋現在會提交至 [Co-op Translator 問題回報](https://github.com/Azure/co-op-translator/issues/new/choose). [等/TRANSLATIONS.md](./etc/TRANSLATIONS.md) 說明了原因，而儲存庫內的翻譯表單已改為連結至該專案。
- [study_guide.md](./study_guide.md) 是新增的檔案。它協助學習者選擇學習路徑、安排每堂課的時間，並判斷何時適合進入下一個階段；README 也已加入其連結。
- [troubleshoot.md](./troubleshoot.md) 不再引導學習者使用 Microsoft 已停用的 Azure Notebooks，改為建議使用 Azure Machine Learning 中的筆記本。此外，也新增了一則說明，介紹某個 TensorFlow 筆記本似乎卡在卷積運算時，可嘗試的單一設定，以及我們的測量結果。

### 致謝

- 本次更新納入了兩項原先以 Pull Request 提出的貢獻，並在提交記錄中標註作者：@SoulmatelynchVFX 修正了 [心智圖](./etc/Mindmap.md) ([#785](https://github.com/microsoft/AI-For-Beginners/pull/785)) 中 Overfitting 項目的錯誤，以及 @crispyaus 修正了 [自動編碼器](./lessons/4-ComputerVision/09-Autoencoders/README.md) 和 [語言模型](./lessons/5-NLP/20-LangModels/README.md) 課程中的錯字 ([#783](https://github.com/microsoft/AI-For-Beginners/pull/783))。@Lanqiao-Luca 的 [#788](https://github.com/microsoft/AI-For-Beginners/pull/788)修復了課程和倫理測驗連結；這項貢獻與本次更新中已包含的修正有所重疊。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->