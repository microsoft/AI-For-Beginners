# 如何執行程式碼

本課程包含大量可執行範例和實驗，你可能會想執行這些內容。要做到這一點，你需要能夠在本課程提供的 Jupyter Notebooks 中執行 Python 程式碼。你有幾種執行程式碼的方式：

## 在電腦上本機執行

要在電腦上本機執行程式碼，需要安裝 Python。其中一個建議是安裝 **[miniconda](https://conda.io/en/latest/miniconda.html)** ——這是一個相當輕量的安裝版本，支援 `conda` 套件管理員，適用於不同 Python <strong>虛擬環境</strong>.

安裝 miniconda 後，複製存放庫，並建立一個供本課程使用的虛擬環境：

```bash
git clone http://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

> **Windows 注意事項**: 如果在安裝 `gdk-pixbuf` 時建立環境失敗，並出現提及 `UnicodeDecodeError` 的 `gbk` 編碼器錯誤，請在終端機啟用 Python 的 UTF-8 模式，然後重試。請使用你所用終端機的語法：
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
> 如果失敗的嘗試留下了 `ai4beg` 環境，請在重試前停用並移除該環境。如果有環境正在使用，請先使用 `conda deactivate` ：
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### 使用 Visual Studio Code 搭配 Python 擴充功能

開啟本課程時，最好使用 [Visual Studio Code](http://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) 並搭配 [Python 擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste).

> <strong>注意</strong>: 在 VS Code 中複製並開啟目錄後，它會自動建議你安裝 Python 擴充功能。你亦需要按照上述說明安裝 miniconda。

> <strong>注意</strong>: 如果 VS Code 建議你在容器中重新開啟存放庫，請拒絕，以使用本機 Python 安裝版本。 

### 在瀏覽器中使用 Jupyter

你亦可以在自己的電腦上透過瀏覽器使用 Jupyter 環境。傳統版 Jupyter 和 JupyterHub 都提供方便的開發環境，具備自動完成、程式碼醒目顯示等功能。

要在本機啟動 Jupyter，請前往課程目錄並執行：

```bash
jupyter notebook
```
或
```bash
jupyterhub
```
然後你可以瀏覽任何 `.ipynb` 檔案，開啟並開始操作。

### 在容器中執行

除了安裝 Python，另一個選擇是在容器中執行程式碼。由於我們的存放庫提供了一個特別的 `.devcontainer` 資料夾，內有如何為此存放庫建置容器的指示，VS Code 便提供在容器中重新開啟程式碼的選項。這需要安裝 Docker，而且操作會較複雜，因此我們建議較有經驗的使用者採用此方法。

## 在雲端執行

如果你不想在本機安裝 Python，而且可以使用一些雲端資源，在雲端執行程式碼會是個不錯的選擇。你可以透過幾種方式做到：

* 使用 **[GitHub Codespaces](https://github.com/features/codespaces)**, 這是在 GitHub 上為你建立的虛擬環境，可透過 VS Code 瀏覽器介面存取。如果你可以使用 Codespaces，只需點擊存放庫中的 **Code** 按鈕，啟動 codespace，就能立即開始使用。
* 使用 **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) 為像你這樣的人提供免費的雲端運算資源，讓你在 GitHub 上測試程式碼。首頁上有一個按鈕，可在 Binder 中開啟存放庫——這會迅速帶你前往 Binder 網站；網站會建置底層容器，並無縫啟動 Jupyter 網頁介面。

> <strong>注意</strong>: 為防止濫用，Binder 封鎖了對部分網絡資源的存取。這可能會導致部分程式碼無法運作，因為這些程式碼會從公開互聯網擷取模型/或資料集。你可能需要尋找一些解決方法。此外，Binder 提供的運算資源相當基本，因此訓練速度會很慢，尤其是在較後期、較複雜的課程中。

## 在雲端使用 GPU 執行

本課程後期的一些課程內容會因 GPU 支援而大有裨益。例如，否則模型訓練可能會慢得令人難以忍受。如果你可以透過以下途徑使用雲端資源，尤其有幾個選擇可供採用： [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)，或透過你的院校：

* 建立 [Data Science Virtual Machine](https://docs.microsoft.com/learn/modules/intro-to-azure-data-science-virtual-machine/?WT.mc_id=academic-77998-cacaste) 並透過 Jupyter 連線至該虛擬機器。然後你可以直接在該機器上複製存放庫，開始學習。NC 系列虛擬機器支援 GPU。

> <strong>注意</strong>: 部分訂閱方案（包括 Azure for Students）預設不提供 GPU 支援。你可能需要透過技術支援請求申請額外的 GPU 核心。

* 建立 [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) 然後使用其中的 Notebook 功能。 [這段影片](https://azure-for-academics.github.io/quickstart/azureml-papers/) 示範如何將存放庫複製到 Azure ML Notebook，並開始使用。

你亦可以使用 Google Colab，它提供部分免費 GPU 支援；你可以將 Jupyter Notebooks 上載到該平台，逐一執行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->