# AGENTS.md

## 專案概覽

AI for Beginners 是一套全面的 12 週、24 課程教材，涵蓋人工智能基礎知識。這個教育資源庫包含使用 Jupyter Notebooks 的實用課程、測驗和實作實驗。課程涵蓋：

- 符號式人工智能、知識表示和專家系統
- 使用 TensorFlow 和 PyTorch 的神經網絡與深度學習
- 電腦視覺技術和架構
- 自然語言處理 (NLP) 包括 transformers 和 BERT
- 專題：遺傳演算法、強化學習、多智能體系統
- 人工智能倫理及負責任人工智能原則

**主要技術:** Python 3、Jupyter Notebooks、TensorFlow、PyTorch、Keras、OpenCV、Vue.js (適用於測驗應用程式)

**架構:** 教育內容資源庫，內含按主題分類的 Jupyter Notebooks，並附設以 Vue.js 建置的測驗應用程式及廣泛的多語言支援。

## 設定指令

### 主要開發環境 (Python/Jupyter)

課程旨在使用 Python 和 Jupyter Notebooks 執行。建議使用 miniconda：

```bash
# Clone the repository
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners

# Create and activate conda environment
conda env create --name ai4beg --file environment.yml
conda activate ai4beg

# Start Jupyter Notebook
jupyter notebook
# OR
jupyter lab
```

### 替代方案：使用 devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### 測驗應用程式設定

測驗應用程式是獨立的 Vue.js 應用程式，位於 `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## 開發工作流程

### 使用 Jupyter Notebooks

1. **本機開發:**
   - 啟用 conda 環境： `conda activate ai4beg`
   - 啟動 Jupyter： `jupyter notebook` 或 `jupyter lab`
   - 前往課程資料夾並開啟 `.ipynb` 檔案
   - 逐個執行儲存格，跟着課程學習

2. **搭配 Python 擴充功能使用 VS Code:**
   - 在 VS Code 中開啟資源庫
   - 安裝 Python 擴充功能
   - VS Code 會自動偵測並使用 conda 環境
   - 直接在 VS Code 中開啟 `.ipynb` 檔案

3. **雲端開發:**
   - **GitHub Codespaces:** 按一下「Code」→「Codespaces」→「Create codespace on main」
   - **Binder:** 使用 README 上的 Binder 徽章，在瀏覽器中啟動
   - 注意：Binder 資源有限，而且部分網絡存取會受到限制

### 進階課程的 GPU 支援

較後面的課程使用 GPU 加速會有顯著效益：

- **Azure Data Science VM:** 使用支援 GPU 的 NC 系列 VM
- **Azure Machine Learning:** 使用具備 GPU 運算能力的 Notebook 功能
- **Google Colab:** 逐一上載 Notebooks (提供免費 GPU 支援)

### 測驗應用程式開發

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## 測試指引

這是一個以學習內容為主的教育資源庫，而非軟件測試專案，因此沒有傳統的測試套件。

### 驗證方法：

1. **Jupyter Notebooks:** 依次執行儲存格，確認程式碼範例可正常運作
2. **測驗應用程式測試:** 透過開發伺服器進行手動測試
3. **翻譯驗證:** 檢查以下位置的翻譯內容： `translations/` 資料夾
4. **測驗應用程式程式碼檢查:** `npm run lint` 位於 `etc/quiz-app/`

### 執行程式碼範例：

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## 程式碼風格

### Python 程式碼風格

- 教育程式碼遵循標準 Python 慣例
- 程式碼清晰易讀，以學習為先，而非着重最佳化
- 加入註解解釋重要概念
- 適合 Jupyter Notebook：儘可能讓每個儲存格都能獨立執行
- 課程內容沒有嚴格的程式碼檢查要求

### JavaScript/Vue.js (測驗應用程式)

- ESLint 設定位於 `etc/quiz-app/eslint.config.js`
- 執行 `npm run lint` 檢查問題，或 `npm run lint -- --fix` 套用修正
- Vue 3 Options API 慣例，搭配 Vite 和 Node.js 24 LTS
- 以元件為基礎的架構

### 檔案組織

```
lessons/
  ├── 0-course-setup/          # Setup instructions
  ├── 1-Intro/                 # Introduction to AI
  ├── 2-Symbolic/              # Symbolic AI
  ├── 3-NeuralNetworks/        # Neural Networks basics
  ├── 4-ComputerVision/        # Computer Vision
  ├── 5-NLP/                   # Natural Language Processing
  ├── 6-Other/                 # Other AI techniques
  ├── 7-Ethics/                # AI Ethics
  └── X-Extras/                # Additional content

etc/
  ├── quiz-app/                # Vue.js quiz application
  └── quiz-src/                # Quiz source files

translations/                  # Multi-language translations
```

## 建置和部署

### Jupyter 內容

無需建置流程——Jupyter Notebooks 會直接執行。

### 測驗應用程式

```bash
cd etc/quiz-app

# Development
npm run serve

# Production build
npm run build  # Outputs to etc/quiz-app/dist/

# Deploy to Azure Static Web Apps
# Azure automatically creates GitHub Actions workflow
# See etc/quiz-app/README.md for detailed deployment instructions
```

### 文件網站

此資源庫使用 Docsify 建置文件：
- `index.html` 作為進入點
- 無需建置——直接透過 GitHub Pages 提供
- 存取網址： https://microsoft.github.io/AI-For-Beginners/

## 貢獻指引

### Pull Request 流程

1. **標題格式:** 標題清晰明確，並能描述變更內容
2. **CLA 要求:** 必須簽署 Microsoft CLA (自動檢查)
3. **內容指引:**
   - 以教育為重點，並採用適合初學者的方式
   - 測試 Notebook 中的所有程式碼範例
   - 確保 Notebook 能從頭到尾執行
   - 修改英文內容時，請更新翻譯
4. **測驗應用程式變更:** 執行 `npm run lint` 然後再提交

### 翻譯貢獻

- 翻譯透過 GitHub Actions 使用 co-op-translator 自動進行
- 手動翻譯請放在 `translations/<language-code>/`
- 測驗翻譯請放在 `etc/quiz-app/src/assets/translations/`
- 支援 40 多種語言 (完整清單請參閱 README)

### 目前的貢獻範疇

請參閱 `etc/CONTRIBUTING.md` 以了解目前所需：
- 深度強化學習章節
- 物件偵測改進
- 命名實體識別範例
- 自訂嵌入訓練範例

## 環境設定

### 必要依賴項

```bash
# Core Python packages (from requirements.txt)
tensorflow==2.17.0
torch (via conda)
torchvision (via conda)
keras==3.5.0
opencv (via conda)
scikit-learn
numpy==1.26
pandas==2.2.2
matplotlib==3.9
jupyter
```

### 環境變數

基本使用無需特別設定環境變數。

如要部署至 Azure (測驗應用程式):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (由 Azure 自動設定)

## 除錯和疑難排解

### 常見問題

**問題:** 無法建立 Conda 環境
- **解決方法:** 先更新 conda： `conda update conda -y`
- 確保有足夠的磁碟空間 (建議 50GB)

**問題:** 找不到 Jupyter 核心
- **解決方法:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**問題:** Notebook 偵測不到 GPU
- **解決方法:** 
  - 確認 CUDA 已安裝： `nvidia-smi`
  - 檢查 PyTorch GPU： `python -c "import torch; print(torch.cuda.is_available())"`
  - 檢查 TensorFlow GPU： `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**問題:** 測驗應用程式無法啟動
- **解決方法:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**問題:** Binder 逾時或封鎖下載
- **解決方法:** 使用 GitHub Codespaces 或本機設定，以獲得更佳的資源存取能力

### 記憶體問題

部分課程需要大量 RAM (建議 8GB 以上):
- 資源密集型課程請使用雲端 VM
- 訓練模型時請關閉其他應用程式
- 如果記憶體不足，請減小 Notebook 中的批次大小

## 補充說明

### 課程導師須知

- 請參閱 `lessons/0-course-setup/for-teachers.md` 以了解教學指引
- 課程內容各自完整，可按順序教授，亦可單獨選用
- 預計時間：每週 2 堂，共 12 週

### 雲端資源

- **Azure for Students:** 學生可獲免費額度
- **Microsoft Learn:** 提供多條補充學習路徑連結
- **Binder:** 免費，但資源有限且有部分網絡限制

### 程式碼執行選項

1. **本機 (建議):** 完全掌控、效能最佳，並支援 GPU
2. **GitHub Codespaces:** 以雲端為基礎的 VS Code，方便快速存取
3. **Binder:** 以瀏覽器執行 Jupyter，免費但資源有限
4. **Azure ML Notebooks:** 支援 GPU 的企業級選項
5. **Google Colab:** 逐一上載 Notebooks，並提供免費 GPU 方案

### 使用 Notebooks

- Notebook 設計為逐個儲存格執行，方便學習
- 許多 Notebook 會在首次執行時下載資料集 (可能需要一些時間)
- 部分模型需要 GPU 才能在合理時間內完成訓練
- 盡可能使用預先訓練的模型，以減少運算需求

### 效能注意事項

- 較後面的電腦視覺課程 (CNN、GAN) 使用 GPU 會有助益
- NLP transformer 課程可能需要大量 RAM
- 從頭開始訓練有助學習，但會耗費不少時間
- 遷移學習範例可縮短訓練時間

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->