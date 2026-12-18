# 如何執行程式碼

本課程包含大量可執行的範例和實驗，您可能會想親自執行。要做到這一點，您需要能夠在本課程提供的 Jupyter Notebook 中執行 Python 程式碼。您有幾種執行程式碼的選擇：

## 在您的電腦上本機執行

要在您的電腦上本機執行程式碼，需要安裝 Python。建議安裝 **[miniconda](https://conda.io/en/latest/miniconda.html)** ——這是一種相當輕巧的安裝方式，支援 `conda` 不同 Python 的套件管理器 <strong>虛擬環境</strong>.

安裝 miniconda 後，複製此儲存庫，並建立一個用於本課程的虛擬環境：

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

本課程使用 TensorFlow 2.21、NumPy 1.26、SciPy 1.13 和 pandas 2.2.2。 `environment.yml` 檔案指定使用 Python 3.12，而 Binder 環境使用 3.11。如果您改為自行建立環境，請使用 Python 3.11 或 3.12，這樣才能一併安裝所有指定版本的套件。

部分課程是為其他版本的 TensorFlow 或 PyTorch 編寫，當中有幾課會在 README 或筆記本中註明。安裝額外套件前，請先閱讀相關說明。如果某課需要不同版本，請為該課建立獨立環境，而不要在 `ai4beg`.

> **Windows 注意事項**: 如果建立環境時，在安裝 `gdk-pixbuf` 期間失敗，並出現 `UnicodeDecodeError` 提及 `gbk` codec 的訊息，請在終端機中啟用 Python 的 UTF-8 模式，然後重試。請使用您所用終端機的語法：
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
> 如果失敗的嘗試留下了 `ai4beg` 環境，請先停用並移除該環境，然後再重試。若環境仍處於啟用狀態，請先使用 `conda deactivate` ：
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### 使用 Visual Studio Code 和 Python 擴充功能

在 [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) 中開啟本課程，並安裝 [Python 擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) 和 [Jupyter 擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

開啟筆記本，然後使用 <strong>選擇核心</strong> 在右上角選擇
您的 `ai4beg` 環境。核心是執行筆記本
儲存格的 Python 程序；選擇正確的核心即可使用已安裝的套件。
如環境沒有顯示，請參閱 [VS Code 筆記本指南](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) 。

> <strong>注意</strong>: 如果 VS Code 建議您在容器中重新開啟儲存庫，請拒絕，以使用本機 Python 安裝。 

### 在瀏覽器中使用 Jupyter

您亦可在自己的電腦上透過瀏覽器使用 Jupyter Notebook 或 JupyterLab。
兩者均提供互動式環境，讓您編輯及執行筆記本儲存格。

要在本機啟動 Jupyter，請啟用您的環境，然後 `conda activate ai4beg`，前往課程目錄並執行：

```bash
jupyter notebook
```
或
```bash
jupyter lab
```
接着，您可以瀏覽任何 `.ipynb` 檔案，開啟後便可開始操作。

檢查範例時，請在全新的核心中由上而下執行儲存格。舊的輸出無法反映目前的程式碼能否執行。執行前請先檢查程式碼，也不要開啟來歷不明的筆記本或下載的模型。

> <strong>給貢獻者</strong>: 如要測試筆記本並記錄結果，請參閱 [筆記本執行指南](../../etc/notebook-tests/README.md).

### 在容器中執行

另一種替代安裝 Python 的方法，是在容器中執行程式碼。由於我們的儲存庫提供了一個特別的 `.devcontainer` 資料夾，內含如何為此儲存庫建置容器的指示，因此 VS Code 提供在容器中重新開啟程式碼的選項。這需要安裝 Docker，而且操作會較複雜，因此我們建議較有經驗的使用者採用此方法。

## 在雲端執行

如果您不想在本機安裝 Python，但可以使用一些雲端資源，在雲端執行程式碼會是很好的替代方案。您可以透過以下幾種方式執行：

* 使用 **[GitHub Codespaces](https://github.com/features/codespaces)**, 這是 GitHub 為您建立的虛擬環境，可透過 VS Code 瀏覽器介面存取。如果您可以使用 Codespaces，只需按一下儲存庫中的 **Code** 按鈕，啟動 codespace，便可立即開始使用。
* 使用 **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) 為像您這樣想在 GitHub 上測試程式碼的人提供免費雲端運算資源。首頁上有一個按鈕，可在 Binder 中開啟儲存庫；按下後會快速帶您前往 Binder 網站，該網站會建置底層容器，並為您無縫啟動 Jupyter 網頁介面。

> <strong>注意</strong>: Binder 會封鎖對部分網頁資源的存取，因此下載模型或資料集的筆記本可能無法在該處運作。請改用相容的本機環境，或您有權使用的雲端服務，不要嘗試繞過限制。Binder 的運算資源亦有限，因此後期課程的訓練可能會很慢。

## 使用 GPU 在雲端執行

本課程後期的部分課程會因 GPU 支援而大有裨益。例如，否則模型訓練可能會慢得令人難以忍受。您可以選擇以下幾種方式，尤其是在您能透過 [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)或您的院校使用雲端服務時：

* 建立 [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) 並透過 Jupyter 連線至該虛擬機器。然後，您可以直接在該機器上複製儲存庫，開始學習。NC 系列 VM 支援 GPU。

> <strong>注意</strong>: 部分訂閱（包括 Azure for Students）預設不提供 GPU 支援。您可能需要透過技術支援申請，要求增加 GPU 核心。

* 建立 [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) 然後使用其中的筆記本功能。 [此影片](https://azure-for-academics.github.io/quickstart/azureml-papers/) 示範如何將儲存庫複製到 Azure ML 筆記本，並開始使用。

您亦可使用 Google Colab，它提供部分免費 GPU 支援；將 Jupyter Notebook 上載到該平台後，即可逐一執行。

**使用 GPU 前須知**

* GPU 是否可用取決於您的硬件、服務配額及訂閱。請查看價格，並在完成後停止雲端運算。
* TensorFlow 2.11 及更新版本無法在原生 Windows 上使用 CUDA GPU。請使用 WSL2 或 Linux，或改用 CPU。
* 請參閱 [TensorFlow 安裝指南](https://www.tensorflow.org/install/pip) 或 [PyTorch 安裝選擇器](https://pytorch.org/get-started/locally/) ，並選擇適用於您平台的選項。請勿混用不同版本的 CUDA 套件。

## 選用：語言模型的額外選項

Jupyter 的執行位置與語言模型的執行位置是兩個獨立的選擇。您無需 Azure 帳戶、訂閱或模型 API 金鑰，也可以在自己的電腦上完成核心課程。如果您想在學習課程時試用語言模型，另有兩個選用項目： [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) 會在您的電腦上執行模型，而 [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) 則會使用您自己的 Azure 訂閱中的模型部署，可能會產生費用。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->