# AGENTS.md

## 專案概覽

AI for Beginners 是一套完整的 12 週、24 堂課程，涵蓋人工智慧基礎。這個教育資源庫包含使用 Jupyter Notebooks 的實作課程、測驗和動手實驗。課程涵蓋：

- 符號式 AI：知識表示與專家系統
- 使用 TensorFlow 和 PyTorch 的類神經網路與深度學習
- 電腦視覺技術與架構
- 自然語言處理 (NLP) 包括 transformers 和 BERT
- 專門主題：基因演算法、強化學習、多代理系統
- AI 倫理與負責任 AI 原則

**主要技術:** Python 3、Jupyter Notebooks、TensorFlow、PyTorch、Keras、OpenCV、Vue.js (供測驗應用程式使用)

**架構:** 教育內容資源庫，依主題領域整理 Jupyter Notebooks，並搭配以 Vue.js 建置的測驗應用程式及多語言支援。

## 設定指令

### 主要開發環境 (Python/Jupyter)

本課程設計為使用 Python 和 Jupyter Notebooks 執行。建議使用 miniconda：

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
   - 依照課程內容互動式執行儲存格

2. **搭配 Python 擴充功能使用 VS Code:**
   - 在 VS Code 中開啟資源庫
   - 安裝 Python 擴充功能
   - VS Code 會自動偵測並使用 conda 環境
   - 在 VS Code 中直接開啟 `.ipynb` 檔案

3. **雲端開發:**
   - **GitHub Codespaces:** 按一下「Code」→「Codespaces」→「Create codespace on main」
   - **Binder:** 使用 README 上的 Binder 徽章，在瀏覽器中啟動
   - 注意：Binder 資源有限，且有部分網路存取限制

### 進階課程的 GPU 支援

後續課程可大幅受益於 GPU 加速：

- **Azure Data Science VM:** 使用支援 GPU 的 NC 系列 VM
- **Azure Machine Learning:** 使用筆記本功能搭配 GPU 運算
- **Google Colab:** 個別上傳筆記本 (提供免費 GPU 支援)

### 測驗應用程式開發

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## 測試說明

這是以學習內容為主的教育資源庫，而非軟體測試專案，因此沒有傳統的測試套件。

### 驗證方式：

1. **Jupyter Notebooks:** 依序執行儲存格，確認程式碼範例可正常運作
2. **測驗應用程式測試:** 透過開發伺服器進行手動測試
3. **翻譯驗證:** 在 `translations/` 資料夾中檢查翻譯內容
4. **測驗應用程式 Lint:** `npm run lint` 於 `etc/quiz-app/`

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

- 教育程式碼遵循 Python 標準慣例
- 程式碼清晰易讀，以利學習為優先，而非最佳化
- 加入註解說明重要概念
- 適合 Jupyter Notebook：儲存格應盡可能各自獨立
- 課程內容沒有嚴格的 lint 規定

### JavaScript/Vue.js (測驗應用程式)

- ESLint 設定位於 `etc/quiz-app/eslint.config.js`
- 執行 `npm run lint` 檢查問題，或 `npm run lint -- --fix` 套用修正
- 遵循 Vue 3 Options API 慣例，並使用 Vite 和 Node.js 24 LTS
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

## 建置與部署

### Jupyter 內容

不需要建置流程，Jupyter Notebooks 可直接執行。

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
- `index.html` 做為進入點
- 不需要建置，直接透過 GitHub Pages 提供
- 存取位置： https://microsoft.github.io/AI-For-Beginners/

## 貢獻指南

### Pull Request 流程

1. **標題格式:** 標題應清楚明確地描述變更內容
2. **CLA 要求:** 必須簽署 Microsoft CLA (自動化檢查)
3. **內容指南:**
   - 維持教育導向，並適合初學者
   - 在筆記本中測試所有程式碼範例
   - 確認筆記本可從頭到尾順利執行
   - 修改英文內容時，請同步更新翻譯
4. **測驗應用程式變更:** 執行 `npm run lint` 再提交變更

### 翻譯貢獻

- 翻譯透過 GitHub Actions 和 co-op-translator 自動完成
- 手動翻譯請放在 `translations/<language-code>/`
- 測驗翻譯請放在 `etc/quiz-app/src/assets/translations/`
- 支援 40 多種語言 (完整清單請參閱 README)

### 目前的貢獻領域

請參閱 `etc/CONTRIBUTING.md` 了解目前需求：
- 深度強化學習章節
- 物件偵測改進
- 命名實體辨識範例
- 自訂嵌入訓練範例

## 環境設定

### 必要相依項目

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

基本使用不需要特殊的環境變數。

若要部署至 Azure (測驗應用程式):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (由 Azure 自動設定)

## 偵錯與疑難排解

### 常見問題

**問題:** 建立 Conda 環境失敗
- **解決方法:** 先更新 conda： `conda update conda -y`
- 確認磁碟空間充足 (建議至少 50GB)

**問題:** 找不到 Jupyter 核心
- **解決方法:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**問題:** 筆記本未偵測到 GPU
- **解決方法:** 
  - 確認 CUDA 安裝狀態： `nvidia-smi`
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
- **解決方法:** 使用 GitHub Codespaces 或本機設定，以取得較佳的資源存取能力

### 記憶體問題

部分課程需要大量 RAM (建議至少 8GB):
- 資源密集型課程請使用雲端 VM
- 訓練模型時請關閉其他應用程式
- 若記憶體不足，請減少筆記本中的批次大小

## 其他注意事項

### 課程講師須知

- 請參閱 `lessons/0-course-setup/for-teachers.md` 了解教學指引
- 各課程內容皆可獨立使用，可依序教學，也可個別選用
- 預估時間：12 週，每週 2 堂課

### 雲端資源

- **Azure for Students:** 學生可取得免費點數
- **Microsoft Learn:** 各處均提供補充學習路徑連結
- **Binder:** 免費，但資源有限且有部分網路限制

### 程式碼執行選項

1. **本機 (建議):** 完整掌控、效能最佳，並支援 GPU
2. **GitHub Codespaces:** 雲端版 VS Code，適合快速存取
3. **Binder:** 以瀏覽器執行 Jupyter，免費但資源有限
4. **Azure ML Notebooks:** 支援 GPU 的企業級選項
5. **Google Colab:** 個別上傳筆記本，可使用免費 GPU 方案

### 使用筆記本

- 筆記本設計為逐個儲存格執行，以利學習
- 許多筆記本會在首次執行時下載資料集 (可能需要一些時間)
- 部分模型需要 GPU，才能在合理時間內完成訓練
- 可行時會使用預先訓練的模型，以減少運算需求

### 效能注意事項

- 後續的電腦視覺課程 (CNN、GAN) 可受益於 GPU
- NLP transformer 課程可能需要大量 RAM
- 從頭開始訓練有助於學習，但會耗費較多時間
- 遷移學習範例可縮短訓練時間

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->