# 如何執行程式碼

本課程包含許多可執行的範例和實驗，您可能會想要執行這些內容。若要這麼做，您需要能夠在本課程提供的 Jupyter Notebook 中執行 Python 程式碼。您可以透過幾種方式執行程式碼：

## 在自己的電腦上本機執行

若要在自己的電腦上本機執行程式碼，您需要安裝 Python。建議安裝 **[miniconda](https://conda.io/en/latest/miniconda.html)** ——這是一種相當輕量的安裝方式，支援用來管理不同 Python `conda` 套件的套件管理工具，以及 <strong>虛擬環境</strong>.

安裝 miniconda 後，請複製存放庫，並建立本課程要使用的虛擬環境：

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

本課程使用 TensorFlow 2.21、NumPy 1.26、SciPy 1.13 和 pandas 2.2.2。 `environment.yml` 檔案指定 Python 3.12，而 Binder 環境使用 3.11。如果您要自行建立環境，請使用 Python 3.11 或 3.12，這樣才能一併安裝所有指定版本的套件。

部分課程是以其他版本的 TensorFlow 或 PyTorch 撰寫，並會在 README 或筆記本中註明。安裝額外套件前，請先閱讀相關說明。如果課程需要不同版本，請為該課程建立獨立環境，而不要在 `ai4beg`.

> **Windows 注意事項**: 如果建立環境時，在安裝 `gdk-pixbuf` 時失敗，且錯誤訊息 `UnicodeDecodeError` 提到 `gbk` 編碼，請在終端機中啟用 Python 的 UTF-8 模式，然後重試。請使用您所用終端機適用的語法：
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **命令提示字元 (`cmd.exe`) 或 Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash，包括 Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> 如果先前失敗的嘗試留下了 `ai4beg` 環境，請先停用並移除該環境，再重試。若目前有啟用環境，請先使用 `conda deactivate` ：
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### 使用 Visual Studio Code 搭配 Python 擴充功能

在 [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) 中開啟本課程，並安裝 [Python 擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) 和 [Jupyter 擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

開啟筆記本，然後使用右上角的 <strong>選取核心</strong> 選項，選擇
您的 `ai4beg` 環境。核心是用來執行筆記本
儲存格的 Python 程序；選取正確的核心，才能使用您已安裝的套件。
如果環境沒有顯示，請參閱 [VS Code 筆記本指南](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) 。

> <strong>注意</strong>: 如果 VS Code 建議您在容器中重新開啟存放庫，請拒絕，以便使用本機 Python 安裝。 

### 在瀏覽器中使用 Jupyter

您也可以在自己的電腦上，透過瀏覽器使用 Jupyter Notebook 或 JupyterLab。
兩者都提供互動式環境，可供編輯及執行筆記本儲存格。

若要在本機啟動 Jupyter，請先使用 `conda activate ai4beg`啟用環境，前往課程目錄，然後執行：

```bash
jupyter notebook
```
或
```bash
jupyter lab
```
接著，您可以瀏覽任何 `.ipynb` 檔案、開啟檔案並開始操作。

檢查範例時，請在全新的核心中由上而下執行儲存格。舊有的輸出無法顯示目前的程式碼是否能正常執行。執行前請先檢查程式碼，也不要開啟來源不可信的筆記本或下載的模型。

> <strong>給貢獻者</strong>: 若要測試筆記本並記錄結果，請參閱 [筆記本執行指南](../../etc/notebook-tests/README.md).

### 在容器中執行

除了安裝 Python 之外，您也可以在容器中執行程式碼。由於我們的存放庫提供了特別的 `.devcontainer` 資料夾，說明如何為此存放庫建置容器，因此 VS Code 提供在容器中重新開啟程式碼的選項。這需要安裝 Docker，且操作也較為複雜，因此建議較有經驗的使用者採用。

## 在雲端執行

如果您不想在本機安裝 Python，且能使用一些雲端資源，在雲端執行程式碼會是不錯的替代方案。您可以透過幾種方式進行：

* 使用 **[GitHub Codespaces](https://github.com/features/codespaces)**, 這是 GitHub 為您建立的虛擬環境，可透過 VS Code 瀏覽器介面存取。如果您可以使用 Codespaces，只要按一下存放庫中的 **Code** 按鈕，啟動 codespace，就能立刻開始使用。
* 使用 **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) 為像您這樣想在 GitHub 上測試程式碼的人提供免費的雲端運算資源。首頁上有一個按鈕，可在 Binder 中開啟存放庫；按下後應該會迅速帶您前往 Binder 網站，該網站會建置底層容器，並為您順暢地啟動 Jupyter 網頁介面。

> <strong>注意</strong>: Binder 會封鎖部分網路資源的存取，因此需要下載模型或資料集的筆記本可能無法在此執行。請改用相容的本機環境，或您可存取的雲端服務，不要試圖規避限制。Binder 的運算資源也有限，因此後續課程的訓練可能會很慢。

## 在雲端使用 GPU 執行

本課程後續的一些課程若能使用 GPU 支援，會有很大的幫助。例如，沒有 GPU 時，模型訓練可能會慢得令人難以忍受。您可以採用幾種方式，尤其是當您能透過下列管道使用雲端時： [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)，或透過您的機構使用：

* 建立 [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) 並透過 Jupyter 連線。接著，您可以直接在該機器上複製存放庫，開始學習。NC 系列 VM 支援 GPU。

> <strong>注意</strong>: 部分訂閱方案（包括 Azure for Students）預設不提供 GPU 支援。您可能需要透過技術支援請求申請額外的 GPU 核心。

* 建立 [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) ，然後使用其中的筆記本功能。 [這部影片](https://azure-for-academics.github.io/quickstart/azureml-papers/) 示範如何將存放庫複製到 Azure ML 筆記本，並開始使用。

您也可以使用 Google Colab，它提供部分免費的 GPU 支援；將 Jupyter Notebook 上傳至 Colab，即可逐一執行。

**使用 GPU 前須知**

* GPU 是否可用取決於您的硬體、服務配額和訂閱方案。請確認費用，並在使用完畢後停止雲端運算資源。
* TensorFlow 2.11 及更新版本無法在原生 Windows 上使用 CUDA GPU。請使用 WSL2 或 Linux，或改用 CPU。
* 請參閱 [TensorFlow 安裝指南](https://www.tensorflow.org/install/pip) 或 [PyTorch 安裝選擇器](https://pytorch.org/get-started/locally/) ，選擇適用於您平台的方式。請勿混用不同版本的 CUDA 套件。

## 選用：語言模型相關額外功能

Jupyter 的執行位置和語言模型的執行位置是兩個不同的選擇。您不需要 Azure 帳戶、訂閱方案或模型 API 金鑰，就能在自己的電腦上完成核心課程。如果您想搭配課程試用語言模型，還有兩種選用功能可供使用： [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) 會在您的電腦上執行模型，而 [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) 則會使用您自己的 Azure 訂閱方案中的模型部署，可能會產生費用。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->