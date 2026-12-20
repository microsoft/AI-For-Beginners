# 變更記錄

此檔案按由新至舊的次序記錄英語課程內容的重要變更。翻譯由 [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator)自動完成，因此不會在此列出。若變更是學員會留意到的，請在最新日期下新增一行。 [AGENTS.md](./AGENTS.md) 說明變更規則。

## 2026年12月12日

- **PyTorch Lightning 入門.** 這節 [框架課堂](./lessons/3-NeuralNetworks/05-Frameworks/README.md) 現已連結至一個實作 MNIST 筆記簿，比較手動 PyTorch 訓練迴圈與 Lightning，包括驗證曲線、測試及檢查點還原。根據 @pravin-python 的貢獻製作。
- **深度 Q 網絡.** [第 22 課](./lessons/6-Other/22-DeepRL/README.md) 新增一個 PyTorch CartPole DQN 筆記簿，根據 @pravin-python 的貢獻製作。它使用 Gymnasium、重播記憶體和目標網絡，區分終止狀態與時間限制，並匯報使用固定隨機種子的訓練結果及留出評估結果。

一次內容更新。將筆記簿移至目前的程式庫和模型、修正說明、修復連結，並加入可顯示筆記簿是否確實執行過的工具。

### 模型與 AI 服務

- **DALL·E 已退役.** [多模態網絡](./lessons/X-Extras/X1-MultiModal/README.md) 現將 DALL·E 作為歷史內容介紹，並說明取代它的圖像模型。Pixray VQGAN+CLIP 程式庫被標示為歷史範例。
- **新增可選實驗.** [使用 MAI 圖像模型生成及編輯圖像](./lessons/4-ComputerVision/X1-MAIVision/README.md) 是一項託管實驗，須付費。2026-12-11 曾以一個模型進行即時測試 (生成及編輯)，而其用戶端不會跟隨重新導向。即時執行顯示，服務會要求用戶端等待，並提供一個 `retry-after-ms` 標頭，因此用戶端現會讀取該標頭；受節流的請求 (HTTP 429) 不再會耗用圖像額度。實驗的狀態說明列出哪些內容曾及未曾即時執行。 [電腦視覺概覽](./lessons/4-ComputerVision/README.md)、 [GAN 課堂](./lessons/4-ComputerVision/10-GANs/README.md) 和多模態課堂均連結至此。
- **兩個可選的 Foundry 實驗.** [Foundry Local](./lessons/X-Extras/X2-FoundryLocal/README.md) 可在自己的電腦上執行小型語言模型，無須帳戶或金鑰，亦不會在你同意前下載任何內容。你可對 20 條已標註問題為模型評分，並讓它呼叫唯讀查詢工具。 [雲端版 Microsoft Foundry](./lessons/X-Extras/X3-Foundry/README.md) 需要 Azure 訂閱，並可能產生費用。它使用 Microsoft Entra ID 登入，而非金鑰；會呼叫託管部署，並建立一個可棄用的提示代理。雲端實驗曾於 2026-12-11 使用一個模型進行一次即時測試。其 README 列出哪些內容曾及未曾執行，並記錄該模型未能通過課程的六個月生命週期檢查，因此實驗不會指定任何模型供你部署。
- **可選的嵌入實驗.** [使用本地模型比較嵌入](./lessons/X-Extras/X4-Embeddings/README.md) 可在自己的電腦上透過 Foundry Local 執行小型嵌入模型，無須帳戶或金鑰，亦不會在你同意前下載任何內容。它會以 20 條虛構課程問題和 8 對句子，比較模型與純詞袋方法。在一部 Windows 11 手提電腦上進行的四次執行中，詞袋方法在 20 條問題中有 7 條由最近鄰得出正確標籤，嵌入模型則有 15 條；README 說明這只是一次小型實驗，並非基準測試。 [第 14 課](./lessons/5-NLP/14-Embeddings/README.md) 及 [Foundry Local 實驗](./lessons/X-Extras/X2-FoundryLocal/README.md) 均連結至此。我們只在 Windows 上以 CPU 執行了真正的模型：未有在 macOS、Linux、GPU 或 NPU 上執行。
- **託管 Foundry 實驗中的代理技能.** 這項 [Microsoft Foundry 實驗](./lessons/X-Extras/X3-Foundry/README.md) 設有可選的第 5 部分。它會在使用及不使用小型純文字代理技能的情況下提出相同問題，顯示模型是否載入該技能，並計算該技能額外產生的請求及權杖成本。離線審查工具 `skill_review.py`會在發出任何請求前檢查技能資料夾。Agent Framework 會從學員自己的磁碟讀取技能，因此不會在 Foundry 專案中儲存任何內容。Foundry 自有的服務端技能仍屬預覽功能，因此實驗不會使用它們。新增部分曾即時執行一次，使用 `--limit 5` (使用及不使用技能時，均有 5 條中答對 4 條；模型為 5 條問題中的 3 條載入了技能)；完整的 20 條問題測試並未執行。清理步驟現為第 9 步。
- **語言模型.** [第 20 課](./lessons/5-NLP/20-LangModels/README.md) 取代未經核實的 GPT 說法，並將 Write With Transformer 連結標示為較早期的 GPT-2 示範。 [NLP 概覽](./lessons/5-NLP/README.md) 不再以 GPT-3 作為範例。
- **語言模型範例.** [GPT 筆記簿](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb) 以開放的 SmolLM2-360M 模型取代 GPT-1；GPT-1 是 2018 年的模型，無法遵循少樣本提示。它以 float32 載入模型，因為 bfloat16 檢查點在 CPU 上極慢。筆記簿說明哪些呼叫會抽樣、哪些採用貪婪解碼，其儲存的輸出則來自一次完整執行，並採用筆記簿所述的較短生成長度。
- **Transformers 課堂.** [第 18 課](./lessons/5-NLP/18-Transformers/README.md) 刪除 OpenGPT3 的說法，並改用 BERT 的標準識別碼。
- **命名實體識別.** 這項 [實驗](./lessons/5-NLP/19-NER/lab/README.md) 使用 BiomedBERT 模型名稱，並已修正範例程式碼。
- **歷史標示.** 在 [物件偵測](./lessons/4-ComputerVision/11-ObjectDetection/README.md) 中的舊 YOLO 和 RetinaNet Keras 程式碼庫均已標示為歷史內容。 [深度強化學習](./lessons/6-Other/22-DeepRL/README.md) 修正 AlphaZero 的說法，並移除已退役的 Project Bonsai 連結。 [圖像分類器範例](./examples/03-image-classifier.ipynb) 不再稱 MobileNetV2 為最先進技術。
- **模型生命週期檢查.** [等等/model-preflight](./etc/model-preflight/README.md) 新增兩項檢查，並以附有日期的證據記錄託管模型或 Foundry Local 別名是否可在課堂中使用。

### 已無法執行的程式碼

- **PyTorch NER 貢獻.** [第 19 課](./lessons/5-NLP/19-NER/README.md) 在 TensorFlow LSTM 範例旁新增 @pravin-python 的 transformer 微調筆記簿，包含固定版本的課堂相依項目、不可變的模型及資料集修訂版本，以及實體層級評估。筆記簿和課堂會一致地解碼孤立的 `I-` 標籤； `seqeval`針對孤立標籤和實體類型變更設有專項測試。開放權重模型的生命週期日期仍明確標示為未經核實。
- **訓練自己的嵌入.** [第 15 課](./lessons/5-NLP/15-LanguageModeling/README.md#training-word2vec-and-fasttext-with-gensim) 新增 @pravin-python 的 Gensim Word2Vec 和 FastText 筆記簿，並與目前課程輔助工具保持一致。它包含獨立的 Python 3.11/／3.12 環境，並檢查空白文章或只含未知詞的文章是否會產生空的嵌入詞袋，而非無關的詞語。
- **電腦視覺.** 以下範例的筆記簿： [遷移學習](./lessons/4-ComputerVision/08-TransferLearning/README.md), [自動編碼器](./lessons/4-ComputerVision/09-Autoencoders/README.md), [風格轉換](./lessons/4-ComputerVision/10-GANs/README.md) 和 [分割](./lessons/4-ComputerVision/12-Segmentation/README.md) 均使用目前的 TorchVision 和 Keras API。
- **分割.** 第 12 課中的 PyTorch 筆記簿 [第 12 課](./lessons/4-ComputerVision/12-Segmentation/README.md) 不再產生全為前景的遮罩。
- **自然語言處理.** 第 14、16、17 和 18 課的共用 `torchnlp.py` 輔助工具，以及以下範例的筆記簿： [嵌入](./lessons/5-NLP/14-Embeddings/README.md), [RNN](./lessons/5-NLP/16-RNN/README.md), [transformer](./lessons/5-NLP/18-Transformers/README.md) 和 [命名實體識別](./lessons/5-NLP/19-NER/README.md) 修正了 BERT 輸入、未知權杖處理和 NER 評估。
- **不使用 torchtext 的第 13 課.** [文字表示](./lessons/5-NLP/13-TextRep/README.md) 使用標準程式庫輔助工具載入 AG News 並建立詞彙表 `nlpdata.py`，因為 torchtext 已不再維護。下載內容會以雜湊值核對，已下載資料會由 Git 忽略，而輔助工具設有離線測試。此為原型。
- **Gymnasium.** 第 22 課中的 CartPole 筆記簿和 MountainCar 實驗 [第 22 課](./lessons/6-Other/22-DeepRL/README.md) 由舊有 `gym` 套件遷移至 Gymnasium。PyTorch CartPole 筆記簿會設定隨機種子，以確保結果可重現。Q-learning 筆記簿會保留最佳 Q 表的真正副本： `Qbest = Q` 只為相同的表格取了第二個名稱，因此動畫重播的是最後一個表格，而非最佳表格。
- **概念圖.** 這個 [ConceptNet 筆記簿](./lessons/2-Symbolic/MSConceptGraph.ipynb) 會顯示請求失敗，而不會將其隱藏。
- **用於 NLP 的 TensorFlow 筆記簿.** 以下 TensorFlow 筆記簿： [文字表示](./lessons/5-NLP/13-TextRep/README.md), [語言建模](./lessons/5-NLP/15-LanguageModeling/README.md), [RNN](./lessons/5-NLP/16-RNN/README.md) 和 [文字生成](./lessons/5-NLP/17-GenerativeNetworks/README.md) 均使用 Keras 3 `TextVectorization`。嵌入筆記簿改用 Gensim 4 和 Keras 3，命名實體識別筆記簿會重新載入其資料集，而 transformer 筆記簿則移除了 Keras 3 無法執行的 BERT 程式碼區塊。
- **已移除的 Scratch 筆記簿.** `lessons/6-Other/22-DeepRL/tmp.ipynb` 已刪除。沒有任何內容連結至它；它匯入舊有的 `gym` 套件，並使用了 Keras 最佳化器的參數 (`lr`) 而 Keras 3 不接受此參數。

### 說明修正

- [簡介](./lessons/1-Intro/README.md)：更新了語音助理範例。
- [符號式 AI](./lessons/2-Symbolic/README.md), [自訂框架](./lessons/3-NeuralNetworks/04-OwnFramework/README.md), [PyTorch 和 Keras](./lessons/3-NeuralNetworks/05-Frameworks/README.md) 以及 [AI 倫理](./lessons/7-Ethics/README.md)：修正了說明。
- [遺傳演算法](./lessons/6-Other/21-GeneticAlgorithms/README.md)：說明不再承諾可得出最佳解。
- 倫理課堂的測驗後問題不再指出歧視只有單一成因。這項變更以及以下兩項測驗錯字修正均位於英文測驗來源檔案 `etc/quiz-src/questions-en.txt`中。測驗應用程式載入的英文測驗資料 (位於第 9、18 和 24 課的 `etc/quiz-app/src/assets/translations/en`之中；該資料夾存放英文來源，而非翻譯內容) 會由該來源重新生成，並使用 `etc/quiz-src/qzmkjson.py`；所有 25 個檔案的生成結果均與程式碼庫相符。我們沒有建置或執行測驗應用程式。
- [CNN 架構](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)：修正了 ResNet 變體名稱和區塊數量。
- [遷移學習](./lessons/4-ComputerVision/08-TransferLearning/README.md)：模型建議如實說明各模型的用途、寵物品種數目正確，並已修正 TensorFlow 筆記簿中驗證集與測試集的措辭。
- [分割](./lessons/4-ComputerVision/12-Segmentation/README.md)：已識別 PH2 資料集，並說明各項分數。
- 嵌入筆記簿：正確描述 GloVe、修正 Word2Vec 與 GloVe 的混淆，並將僅以訓練資料測得的準確率明確標示。
- 已恢復 PyTorch transformer 筆記簿中的 BERT 輸入及訓練說明，而 NER 筆記簿則為初學者解釋留出評估。
- [自動編碼器](./lessons/4-ComputerVision/09-Autoencoders/README.md)：PyTorch 筆記簿中的對抗式自動編碼器從未訓練其判別器，因為其前向傳播略過了最後一層，而更新步驟使用了解碼器的最佳化器。現已修正並可正常訓練。變分自動編碼器會以損失函數所假設的標準差 `exp(0.5 * z_log)` 進行抽樣，去噪器會為每個批次產生新的雜訊，而 `vae.png` 圖表已加入替代文字。
- [自訂框架](./lessons/3-NeuralNetworks/04-OwnFramework/README.md)：筆記簿不再反向描述 0-1 損失。此損失會計算錯誤次數，而其公式、程式碼和圖表現已一致。
- PyTorch 嵌入筆記簿確實會將 word2vec 向量複製到嵌入矩陣中 (對其中一列進行指派 `.data` 並沒有任何作用)，而 CBoW 筆記簿也不再調換訓練集和測試集。
- [風格轉換](./lessons/4-ComputerVision/10-GANs/README.md)：第一個筆記本的圖片下載功能現已可在 Windows 上正常運作，亦不會再覆寫儲存庫中的圖片；而且筆記本會在 `preprocess_input`之前將圖片轉換為 float32，因為 uint8 數值會發生溢位。第二個使用 TensorFlow 1 graph 程式碼的筆記本，已改寫為適用於 Keras 3。
- 修正了 8 個筆記本中的 15 個錯字、英文測驗原始檔中的兩個錯字、測驗應用程式 README 中的測驗數量，以及 README 表格和測驗備註中的六處小錯誤。

### 無障礙功能

- 中的圖表 [自然語言處理](./lessons/5-NLP/18-Transformers/README.md) 及 [分割](./lessons/4-ComputerVision/12-Segmentation/README.md) 課程現已附有說明，方便螢幕閱讀器使用者閱讀。
- 中的筆記本連結 [符號式 AI 課程](./lessons/2-Symbolic/README.md) 現已使用具描述性的連結文字。

### 連結

- 修正了 [多智能體課程](./lessons/6-Other/23-MultiagentSystems/README.md)中指向 PyTorch Lightning、Microsoft Concept Graph 和一篇 arXiv 論文的失效連結。修正了框架課程中的 Dropout 錨點。透過 DOI 連結至 PH2 論文。為倫理測驗連結加上結尾斜線。
- 修正了根目錄 README、心智圖及多個課程頁面中的其他失效及已移動連結。

### 設定與環境

- 將獨立的第 15 課 Gensim 環境更新至 Gensim 4.4.0、Matplotlib 3.11.2 和 scikit-learn 1.9.1。固定使用 SciPy 1.17.1；此版本支援課程在 Python 3.11 和 3.12 上使用的 NumPy 1.26.4。
- 將 TensorFlow 和 TensorBoard 2.21 與 TensorFlow Text 2.21.1 及 TensorFlow Datasets 4.9.10 配套更新。同步更新 imageio 和 scikit-image，並加入缺少的 TensorFlow Datasets 先決條件。保留 NumPy 1.26 和 SciPy 1.13：固定使用 Keras 3.15，因為 3.16 在使用 NumPy 1.26 儲存權重時會失敗；並固定使用 PyArrow 25。移除未使用的 TensorFlow Hub 相依套件，其匯入功能在目前的 setuptools 中會失敗。加入離線檢查，涵蓋資料集準備、訓練、模型儲存及載入、TensorBoard 事件、圖片調整大小和 Parquet 檔案。
- 在課程、開發容器及 Binder 的需求套件中，同步將 Gensim 更新至 4.4.0、smart-open 更新至 10.0.3。保留現有的 NumPy、SciPy 和 TensorFlow 版本。加入離線檢查，以訓練小型 Word2Vec 模型，以及讀取和寫入壓縮詞向量；完整的預訓練嵌入筆記本仍需另行驗證。
- 移除了未使用的舊版 `.devcontainer/Dockerfile`，它安裝套件時不會檢查成品雜湊值。現有的開發容器仍使用由 `.devcontainer/devcontainer.json`選定的映像和 conda 環境，其設定維持不變。MAI 圖片實驗室的離線假伺服器現在會編碼回應標頭中的控制字元，並新增了重新導向標頭的回歸測試。
- 已更新 [設定](./lessons/0-course-setup/setup.md) 及 [執行方式](./lessons/0-course-setup/how-to-run.md) 指南。現已列明支援的 Python 版本：Python 3.11 或 3.12，正如 [troubleshoot.md](./troubleshoot.md) 所述。
- `requirements.txt`, `.devcontainer/requirements.txt` 並 `binder/requirements.txt` 加入 Gymnasium 和 PyTorch Lightning，亦修正了 Binder 的 Keras 版本固定設定。
- 根目錄和開發容器的需求套件現已固定使用 `transformers` 5.26.0 和 `tokenizers` 0.23.3，而這三個檔案均不再列出舊的 `gym` 套件，因為沒有課程會匯入它 (各課程使用的是 Gymnasium)。我們在新的 Python 3.12 環境中安裝了較早版本的根目錄檔案，該版本仍列有 `gym`； (TensorFlow 2.17.0、Keras 3.16.0): `pip check` 安裝過程順利，兩個 TensorFlow 筆記本亦完整執行，另外四個筆記本則各執行了首六個儲存格。我們尚未安裝目前版本的最終檔案；相依性解析器檢查顯示，只有 `promise`需要由原始碼建置，因此在 Python 3.12 上沒有 wheel。其他 TensorFlow 筆記本沒有在此軟件堆疊上執行。六個呼叫 `tfds.load` 的 NLP 筆記本需要使用 `lessons/5-NLP/requirements-tf.txt` ：對固定使用 TensorFlow 2.17 的設定，pip 會選擇 `protobuf` 4.25.9 和 `tensorflow-metadata` 1.21.0；使用這兩個版本時， `import tensorflow_datasets` 會失敗 (；我們在未安裝 TensorFlow 的情況下重現了此問題； [troubleshoot.md](./troubleshoot.md) 載有錯誤訊息).
- 近乎空白的佔位套件 `huggingface==0.0.1` 不再於根目錄、開發容器、Binder 和 TensorFlow NLP 需求套件檔案中固定使用。它沒有宣告任何相依套件，亦沒有課程會匯入它：各課程使用的是 `transformers` 和 `tokenizers`.
- README 說明了本機模型與託管模型路徑之間的選擇，以及如何執行指南中可選用的語言模型額外套件。
- 環境檔案 (`environment.yml` 在根目錄中、 `.devcontainer` 和 `binder`) 以及開發容器映像均不再安裝 torchtext 和 torchdata。沒有課程會匯入它們，而且最後一個 torchtext 版本是為 PyTorch 2.3.0 建置的，因此保留它會限制 PyTorch 的更新。
- `environment.yml` (在根目錄及 `.devcontainer`) 現已固定使用 Python 3.12，而不再讓版本不受限制。對於 Python 3.13 或更新版本，pip 的解析器找不到固定使用的 TensorFlow、Gensim 和 pandas 版本的 wheel。Binder 維持使用 Python 3.11，因為 repo2docker 對此版本的支援最佳；而 `tensorflow-text` 在 2026 年 12 月的解析器檢查中，2.17.0 可在 3.11 上解析成功，但在 3.12 上則不行。 [如何執行](./lessons/0-course-setup/how-to-run.md) 已說明此事。這些版本固定設定只透過 pip 解析器檢查：修改檔案的電腦上沒有安裝 conda 或 Docker，因此沒有建立 conda 環境、開發容器或 Binder 映像。
- 開發容器以其 Python 3.12 conda 環境命名，而預設解譯器現在指向 `/opt/conda/envs/ai4beg/bin/python`，這是 conda 通常建立 `ai4beg` 環境的位置。由於沒有建立開發容器，因此尚未驗證此路徑。
- `binder/postBuild.sh` 已刪除。repo2docker 會執行名為 `postBuild`的檔案，因此 Binder 從未執行此指令碼，而檔案中唯一的一行 `conda update -n base -c conda-forge conda`亦沒有 `-y` 。
- `lessons/5-NLP/requirements-pytorch.txt` 以筆記本實際匯入的套件取代其歷史版本固定設定，而 `lessons/5-NLP/requirements-tf.txt` 則改用 TensorFlow 2.21 和 Keras 3。TensorFlow 檔案不再列出 `transformers`，因為 Transformers v5 已移除其 TensorFlow 後端，而且沒有 TensorFlow 筆記本會匯入它。檔案新增了 `importlib_resources`，它會 `tensorflow-datasets` 匯入該套件，但只會在 Python 低於 3.9 時宣告此相依套件；沒有它， `tfds.load` 在全新安裝時便會失敗。

### 測試與佐證

- [等/notebook-tests](./etc/notebook-tests/README.md) 新增了一個測試框架，可在全新核心中執行筆記本，並將已執行的副本和 JSON 報告儲存於檢出目錄之外。它亦附有 NLP 輔助程式和 NER 評估的回歸測試。
- [等/compat-check](./etc/compat-check/README.md) 是一個可選用的檢查工具。它會透過 pip 解析器檢查各需求套件檔案在 Python 3.11 至 3.15 上，能否於 Windows 和 Linux 從 wheel 安裝，而且不會安裝任何套件。它附有已記錄的結果，因此其測試可離線執行；另有一份草擬 CI 工作流程，保存在 `.github` 之外，並未啟用。
- MAI、Foundry Local、託管 Foundry 和嵌入實驗室均設有離線測試。託管實驗室的 README 說明了哪些部分曾連接真實服務執行，哪些部分則沒有。
- 我們在 Windows 上以多個 Python 版本執行了離線測試。compat-check 測試 (87) 及模型預先檢查測試 (172) 在 Python 3.10 至 3.15 上通過，而 Foundry Local 實驗室的測試 (62) 在 3.11 至 3.15 上通過。Foundry Local SDK 2.4.1 亦可在 3.14 上安裝及匯入。託管 Foundry 實驗室的測試 (275) 在 3.11、3.12、3.13 和 3.14 上通過；在 3.15 上，其指令碼則按設計因版本訊息而停止。嵌入實驗室的測試 (70) 在 3.11 至 3.15 上通過，而 MAI 實驗室的測試 (22) 在 3.11 至 3.14 上通過。筆記本測試框架的測試 (18) 及 NLP 輔助程式測試 (18 項，其中一項略過) 在 3.14 和 3.15 上通過。
- 我們將 `lessons/5-NLP/requirements-pytorch.txt` 和 `lessons/5-NLP/requirements-tf.txt` 安裝至新的 Python 3.13 環境 (`pip check` 安裝過程順利) ，並讓七個 PyTorch 筆記本和六個 TensorFlow Datasets 筆記本各執行首六個程式碼儲存格。這些只是冒煙測試，並非完整執行。此檢查發現 TensorFlow 檔案缺少 `importlib_resources` 一行。

### 文件

- [AGENTS.md](./AGENTS.md) 已重寫。現已訂明翻譯 (不得以手動方式編輯)、模型 (不得使用已棄用的模型，理想情況下須可用至少六個月，並須替換及重新驗證) ，以及佐證資料的相關規則。
- [CONTRIBUTING.md](./CONTRIBUTING.md) 已重寫，列出相同規則和拉取請求檢查清單。 [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md), [SUPPORT.md](./SUPPORT.md) 和本更新日誌是新增的根目錄檔案，現亦新增了 [拉取請求範本](./.github/PULL_REQUEST_TEMPLATE.md).
- 翻譯意見現會提交至 [Co-op Translator 問題追蹤](https://github.com/Azure/co-op-translator/issues/new/choose). [等/TRANSLATIONS.md](./etc/TRANSLATIONS.md) 說明了原因，而儲存庫內的翻譯表格亦已改為連結至該專案。
- [study_guide.md](./study_guide.md) 是新增的檔案，協助學習者選擇學習路徑、規劃每課所需時間，以及判斷何時適合進入下一階段；README 亦已連結至該檔案。
- [troubleshoot.md](./troubleshoot.md) 不再引導學習者使用 Microsoft 已停用的 Azure Notebooks，而是建議改用 Azure Machine Learning 中的筆記本。檔案亦新增了一項疑似卡在卷積運算的 TensorFlow 筆記本故障排解項目，列出可嘗試的一項設定及我們的測量結果。

### 致謝

- 此更新納入了兩項原以拉取請求形式提交的貢獻，並在相關提交中列出作者：@SoulmatelynchVFX 修正了 [心智圖](./etc/Mindmap.md) ([#785](https://github.com/microsoft/AI-For-Beginners/pull/785)) 中有關過度擬合的條目，而 @crispyaus 則修正了 [自動編碼器](./lessons/4-ComputerVision/09-Autoencoders/README.md) 和 [語言模型](./lessons/5-NLP/20-LangModels/README.md) 課程中的錯字 ([#783](https://github.com/microsoft/AI-For-Beginners/pull/783))。@Lanqiao-Luca 的 [#788](https://github.com/microsoft/AI-For-Beginners/pull/788)則修復了課程和倫理測驗的連結，但與此更新中已有的修正有所重疊。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->