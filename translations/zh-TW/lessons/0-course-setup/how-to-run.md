# 如何執行程式碼

本課程包含許多可執行的範例和實驗，您可能會想執行這些內容。若要這麼做，您需要能夠在本課程提供的 Jupyter Notebook 中執行 Python 程式碼。您有幾種執行程式碼的選擇：

## 在您的電腦上本機執行

若要在您的電腦上本機執行程式碼，需要安裝 Python。建議您安裝 **[miniconda](https://conda.io/en/latest/miniconda.html)** ——這是一種相當精簡的安裝方式，支援 `conda` 用於管理不同 Python 套件的 <strong>虛擬環境</strong>.

安裝 miniconda 後，複製存放庫並建立本課程要使用的虛擬環境：

```bash
git clone http://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

> **Windows 注意事項**: 如果建立環境時，在安裝 `gdk-pixbuf` 時失敗，並出現 `UnicodeDecodeError` 提及 `gbk` codec 的錯誤，請在終端機中啟用 Python 的 UTF-8 模式，然後重試。請使用您目前使用的終端機所適用的語法：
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
> 如果失敗的嘗試留下了 `ai4beg` 環境，請先停用該環境並將其移除，再重試。如果目前有啟用環境，請先使用 `conda deactivate` ：
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### 使用 Visual Studio Code 與 Python 擴充功能

在 [Visual Studio Code](http://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) 中開啟本課程，並搭配 [Python 擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste).

> <strong>注意</strong>: 在 VS Code 中複製並開啟目錄後，系統會自動提示您安裝 Python 擴充功能。您也需要安裝上述的 miniconda。

> <strong>注意</strong>: 如果 VS Code 提示您在容器中重新開啟存放庫，請拒絕，才能使用本機的 Python 安裝。 

### 在瀏覽器中使用 Jupyter

您也可以在自己的電腦上透過瀏覽器使用 Jupyter 環境。傳統版 Jupyter 和 JupyterHub 都能提供方便的開發環境，包含自動完成、程式碼醒目提示等功能。

若要在本機啟動 Jupyter，請前往課程目錄並執行：

```bash
jupyter notebook
```
或
```bash
jupyterhub
```
接著，您可以瀏覽任何 `.ipynb` 檔案，開啟並開始操作。

### 在容器中執行

除了安裝 Python 之外，另一種方式是在容器中執行程式碼。由於我們的存放庫提供了特殊的 `.devcontainer` 資料夾，內含如何為此存放庫建置容器的指示，因此 VS Code 提供在容器中重新開啟程式碼的選項。這需要安裝 Docker，而且操作也較複雜，因此我們建議較有經驗的使用者採用此方式。

## 在雲端執行

如果您不想在本機安裝 Python，且可以使用一些雲端資源，那麼在雲端執行程式碼是不錯的選擇。您可以透過以下幾種方式進行：

* 使用 **[GitHub Codespaces](https://github.com/features/codespaces)**, 這是 GitHub 為您建立的虛擬環境，可透過 VS Code 瀏覽器介面存取。如果您可以使用 Codespaces，只要按一下存放庫中的 **Code** 按鈕，啟動 codespace，就能立即開始使用。
* 使用 **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) 為像您這樣想測試 GitHub 上程式碼的人，提供免費的雲端運算資源。首頁上有一個按鈕，可在 Binder 中開啟存放庫；這會快速帶您前往 Binder 網站，該網站會建置底層容器，並為您無縫啟動 Jupyter 網頁介面。

> <strong>注意</strong>: 為避免遭到濫用，Binder 封鎖了部分網路資源的存取。這可能會導致部分程式碼無法運作，因為這些程式碼會從公開網際網路下載模型/或資料集。您可能需要尋找一些替代方法。此外，Binder 提供的運算資源相當基本，因此訓練速度會很慢，尤其是後續較複雜的課程。

## 在雲端使用 GPU 執行

本課程後續有些課程若能使用 GPU，將會大有助益。例如，否則模型訓練可能會慢得令人難以忍受。如果您能透過 [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)或所屬機構存取雲端，以下是幾種可採用的選擇：

* 建立 [Data Science Virtual Machine](https://docs.microsoft.com/learn/modules/intro-to-azure-data-science-virtual-machine/?WT.mc_id=academic-77998-cacaste) 並透過 Jupyter 連線至該虛擬機器。接著，您可以直接在該機器上複製存放庫，開始學習。NC 系列虛擬機器支援 GPU。

> <strong>注意</strong>: 包括 Azure for Students 在內的部分訂閱方案，預設不提供 GPU 支援。您可能需要透過技術支援請求申請額外的 GPU 核心。

* 建立 [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) 然後使用其中的 Notebook 功能。 [這部影片](https://azure-for-academics.github.io/quickstart/azureml-papers/) 示範如何將存放庫複製到 Azure ML Notebook，並開始使用。

您也可以使用 Google Colab，它提供部分免費的 GPU 支援；將 Jupyter Notebook 上傳至該處後，即可逐一執行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->