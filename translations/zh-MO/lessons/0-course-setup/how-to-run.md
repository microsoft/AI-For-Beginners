# 如何執行程式碼

本課程包含大量可執行範例和實驗，你可能會想要執行它們。要做到這一點，你需要能夠在本課程提供的 Jupyter Notebooks 中執行 Python 程式碼。你有幾種執行程式碼的選擇：

## 在本機電腦上執行

要在本機電腦上執行程式碼，需要安裝 Python。建議安裝 **[miniconda](https://conda.io/en/latest/miniconda.html)** ——這是一個相當輕量的安裝版本，並支援 `conda` 不同 Python <strong>虛擬環境的套件管理程式</strong>.

安裝 miniconda 後，複製儲存庫並建立一個用於本課程的虛擬環境：

```bash
git clone http://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

> **Windows 注意事項**: 如果在安裝 `gdk-pixbuf` 時建立環境失敗，並出現一則 `UnicodeDecodeError` 提及 `gbk` 編碼器的訊息，請在終端機中啟用 Python 的 UTF-8 模式，然後重試。請使用你所用終端機的語法：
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
> 如果先前失敗的嘗試留下了 `ai4beg` 環境，請先停用並移除該環境，再重試。如果環境仍處於啟用狀態，請先使用 `conda deactivate` ：
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### 使用 Visual Studio Code 和 Python 擴充功能

在 [Visual Studio Code](http://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) 中開啟本課程，並搭配 [Python 擴充功能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste).

> <strong>注意</strong>: 在 VS Code 中複製並開啟目錄後，系統會自動建議你安裝 Python 擴充功能。你亦需要按照上文所述安裝 miniconda。

> <strong>注意</strong>: 如果 VS Code 建議你在容器中重新開啟儲存庫，請拒絕，以便使用本機 Python 安裝。 

### 在瀏覽器中使用 Jupyter

你亦可以在自己的電腦上透過瀏覽器使用 Jupyter 環境。傳統版 Jupyter 和 JupyterHub 都提供方便的開發環境，具備自動完成、程式碼語法突顯等功能。

要在本機啟動 Jupyter，請前往課程目錄並執行：

```bash
jupyter notebook
```
或
```bash
jupyterhub
```
然後你可以瀏覽任何 `.ipynb` 檔案，開啟它們並開始操作。

### 在容器中執行

另一個替代 Python 安裝的方法，是在容器中執行程式碼。由於我們的儲存庫提供了一個專用的 `.devcontainer` 資料夾，用來指示如何為此儲存庫建立容器，因此 VS Code 提供在容器中重新開啟程式碼的選項。這需要安裝 Docker，而且操作會較複雜，因此我們建議較有經驗的使用者採用此方法。

## 在雲端執行

如果你不想在本機安裝 Python，而且可以使用一些雲端資源，在雲端執行程式碼會是個不錯的替代方案。你可以透過幾種方式做到這一點：

* 使用 **[GitHub Codespaces](https://github.com/features/codespaces)**, 這是在 GitHub 上為你建立的虛擬環境，可透過 VS Code 瀏覽器介面使用。如果你可以使用 Codespaces，只需按一下儲存庫中的 **Code** 按鈕，啟動 codespace，即可迅速開始使用。
* 使用 **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) 為像你這樣的使用者提供免費雲端運算資源，以便測試 GitHub 上的程式碼。首頁上有一個按鈕，可在 Binder 中開啟儲存庫；按下後便會迅速帶你前往 Binder 網站，該網站會建立底層容器，並無縫啟動 Jupyter 網頁介面。

> <strong>注意</strong>: 為防止濫用，Binder 封鎖了部分網絡資源的存取。這可能會令部分程式碼無法執行，因為它們會從公用互聯網下載模型，/或資料集。你可能需要尋找一些替代方法。此外，Binder 提供的運算資源相當有限，因此訓練速度會較慢，尤其是在較後期、較複雜的課程中。

## 在雲端使用 GPU 執行

本課程較後期的一些課程會因 GPU 支援而大有裨益。例如，否則模型訓練可能會慢得令人難以忍受。你可以採用幾種方案，尤其是當你能透過以下途徑使用雲端時： [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)，或透過你的院校使用雲端：

* 建立 [Data Science Virtual Machine](https://docs.microsoft.com/learn/modules/intro-to-azure-data-science-virtual-machine/?WT.mc_id=academic-77998-cacaste) 並透過 Jupyter 連線至該虛擬機。然後你可以直接在該機器上複製儲存庫，並開始學習。NC 系列虛擬機支援 GPU。

> <strong>注意</strong>: 部分訂用帳戶（包括 Azure for Students）預設不提供 GPU 支援。你可能需要透過技術支援申請，要求增加 GPU 核心。

* 建立 [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) 然後使用其中的 Notebook 功能。 [這段影片](https://azure-for-academics.github.io/quickstart/azureml-papers/) 示範如何將儲存庫複製到 Azure ML notebook，並開始使用。

你亦可以使用 Google Colab；它提供一些免費的 GPU 支援，你可以上載 Jupyter Notebooks 並逐一執行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->