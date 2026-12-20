# 如何執行程式碼

本課程包含大量可執行的範例和實驗課，您可能會想執行這些內容。要做到這一點，您需要能夠在本課程提供的 Jupyter Notebooks 中執行 Python 程式碼。您有幾種執行程式碼的方法：

## 在您的電腦上本機執行

要在您的電腦上本機執行程式碼，您需要安裝 Python。建議您安裝 **[miniconda](https://conda.io/en/latest/miniconda.html)** ——這是一個相當輕巧的安裝版本，支援 `conda` 用於管理不同 Python <strong>虛擬環境</strong>.

安裝 miniconda 後，複製此程式碼儲存庫，並建立一個供本課程使用的虛擬環境：

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

本課程使用 TensorFlow 2.21、NumPy 1.26、SciPy 1.13 和 pandas 2.2.2。 `environment.yml` 檔案指定使用 Python 3.12，而 Binder 環境則使用 3.11。如果您要自行建立環境，請使用 Python 3.11 或 3.12，以便一次安裝所有指定版本的套件。

部分課程是為其他版本的 TensorFlow 或 PyTorch 編寫，當中有幾個課程會在其 README 或 Notebook 中註明。安裝額外套件前，請先閱讀相關說明。如果課程需要不同版本，請為該課程建立獨立環境，而不要升級套件。 `ai4beg`.

> **Windows 注意事項**: 如果建立環境時，在安裝 `gdk-pixbuf` 期間失敗，並顯示一個 `UnicodeDecodeError` 提及 `gbk` 編碼格式的錯誤，請在終端機啟用 Python 的 UTF-8 模式，然後重試。請使用您所用終端機對應的語法：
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
> 如果失敗的嘗試留下了 `ai4beg` 環境，請先停用並移除該環境，然後再試一次。如果環境目前已啟用，請先使用 `conda deactivate` ：
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### 使用 Visual Studio Code 和 Python Extension

在 [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) 中開啟本課程，並使用 [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) 和 [Jupyter extension](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

開啟 Notebook，然後使用 <strong>選取核心</strong> 在右上角選擇
您的 `ai4beg` 環境。核心是執行 Notebook
儲存格的 Python 程序；選取正確的核心即可使用您已安裝的套件。
如果環境沒有顯示，請參閱 [VS Code Notebook 指南](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) 。

> <strong>注意</strong>: 如果 VS Code 建議您在容器中重新開啟程式碼儲存庫，請拒絕，以便使用本機 Python 安裝。 

### 在瀏覽器中使用 Jupyter

您也可以在自己電腦的瀏覽器中使用 Jupyter Notebook 或 JupyterLab。
兩者都提供互動式環境，讓您編輯和執行 Notebook 儲存格。

要在本機啟動 Jupyter，請先啟用環境，然後 `conda activate ai4beg`前往課程目錄並執行：

```bash
jupyter notebook
```
或
```bash
jupyter lab
```
然後您可以瀏覽任何 `.ipynb` 檔案，開啟並開始操作。

檢查範例時，請在全新核心中由上而下執行儲存格。舊有輸出無法顯示目前的程式碼是否能正常執行。執行程式碼前請先檢查，亦不要開啟來歷不明的 Notebook 或下載的模型。

> <strong>貢獻者</strong>: 如需測試 Notebook 並記錄結果，請參閱 [Notebook 執行指南](../../etc/notebook-tests/README.md).

### 在容器中執行

另一種替代安裝 Python 的方法，是在容器中執行程式碼。由於我們的程式碼儲存庫提供了一個特別的 `.devcontainer` 資料夾，當中包含如何為此儲存庫建置容器的指示，因此 VS Code 會提供在容器中重新開啟程式碼的選項。這需要安裝 Docker，而且操作會較複雜，所以我們建議較有經驗的使用者採用此方法。

## 在雲端執行

如果您不想在本機安裝 Python，並且可以使用一些雲端資源，在雲端執行程式碼會是不錯的選擇。您可以透過以下幾種方法做到：

* 使用 **[GitHub Codespaces](https://github.com/features/codespaces)**, 這是在 GitHub 上為您建立的虛擬環境，可透過 VS Code 瀏覽器介面使用。如果您可以使用 Codespaces，只需按一下儲存庫中的 **Code** 按鈕，啟動 codespace，即可立即開始使用。
* 使用 **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) 為像您這樣的使用者提供免費雲端運算資源，以便測試 GitHub 上的程式碼。首頁上有一個按鈕可在 Binder 中開啟此儲存庫；按下後應會快速帶您前往 Binder 網站，網站會自動建置底層容器並啟動 Jupyter 網頁介面。

> <strong>注意</strong>: Binder 會封鎖部分網絡資源，因此在其中下載模型或資料集的 Notebook 可能無法運作。請改用相容的本機環境，或您可以使用的雲端服務，不要嘗試繞過限制。Binder 的運算資源亦有限，因此後續課程的訓練可能會較慢。

## 在具備 GPU 的雲端環境中執行

本課程後期的部分課程會因 GPU 支援而大有裨益。例如，沒有 GPU 的話，模型訓練可能會非常慢。您可以選擇以下幾種方法，尤其是當您可透過 [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)或您的院校使用雲端服務時：

* 建立 [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) 並透過 Jupyter 連線。接着您可以直接在該電腦上複製程式碼儲存庫，然後開始學習。NC 系列 VM 支援 GPU。

> <strong>注意</strong>: 部分訂閱（包括 Azure for Students）預設不提供 GPU 支援。您可能需要透過技術支援申請額外的 GPU 核心。

* 建立 [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) 然後使用其中的 Notebook 功能。 [這段影片](https://azure-for-academics.github.io/quickstart/azureml-papers/) 示範如何將程式碼儲存庫複製到 Azure ML Notebook，並開始使用。

您亦可以使用 Google Colab，它提供部分免費 GPU 支援；您可以將 Jupyter Notebooks 上載到該平台，逐一執行。

**使用 GPU 前須知**

* GPU 是否可用取決於您的硬件、服務配額和訂閱。請查看價格，並在完成後停止雲端運算。
* TensorFlow 2.11 及更新版本無法在原生 Windows 上使用 CUDA GPU。請使用 WSL2 或 Linux，或改用 CPU。
* 請參閱 [TensorFlow 安裝指南](https://www.tensorflow.org/install/pip) 或 [PyTorch 安裝選擇器](https://pytorch.org/get-started/locally/) 以查看適用於您平台的資訊。請勿混用不同版本的 CUDA 套件。

## 選用：語言模型額外內容

Jupyter 的執行位置與語言模型的執行位置是兩個獨立的選擇。您可以在自己的電腦上完成核心課程，無需 Azure 帳戶、訂閱或模型 API 金鑰。如果您想在課程中試用語言模型，以下提供兩種選用的額外方案： [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) 會在您的電腦上執行模型，而 [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) 則會在您自己的 Azure 訂閱中使用模型部署，這可能會產生費用。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->