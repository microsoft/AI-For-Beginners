# 如何运行代码

本课程包含许多可执行示例和实验，你可能会想运行它们。为此，你需要能够在本课程提供的 Jupyter Notebook 中运行 Python 代码。你有几种运行代码的选择：

## 在本地计算机上运行

若要在本地计算机上运行代码，需要安装 Python。我们建议安装 **[miniconda](https://conda.io/en/latest/miniconda.html)** ——它是一个相当轻量的安装版本，支持 `conda` 用于不同 Python <strong>虚拟环境的包管理器</strong>.

安装 miniconda 后，克隆此代码库并创建一个用于本课程的虚拟环境：

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

本课程使用 TensorFlow 2.21、NumPy 1.26、SciPy 1.13 和 pandas 2.2.2。 `environment.yml` 文件将 Python 版本固定为 3.12，而 Binder 环境使用 3.11。如果你要自行创建环境，请使用 Python 3.11 或 3.12，以便能够一次性安装所有固定版本的软件包。

有些课程是为其他版本的 TensorFlow 或 PyTorch 编写的，其中少数课程会在 README 或笔记本中说明这一点。安装额外的软件包前，请阅读此类说明。如果某个课程需要不同版本，请为它单独创建一个环境，而不要升级 `ai4beg`.

> **Windows 注意事项**: 如果创建环境时在安装 `gdk-pixbuf` 过程中失败，且错误中包含 `UnicodeDecodeError` ，并提到了 `gbk` 编解码器，请在终端中启用 Python 的 UTF-8 模式，然后重试。请使用与你所用终端相对应的语法：
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **命令提示符 (`cmd.exe`) 或 Anaconda Prompt:**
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
> 如果失败的尝试留下了 `ai4beg` 环境，请先停用并删除该环境，然后再重试。如果环境处于激活状态，请先使用 `conda deactivate` ：
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### 使用 Visual Studio Code 和 Python 扩展

在 [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) 中打开本课程，并安装 [Python 扩展](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) 和 [Jupyter 扩展](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

打开笔记本，然后使用右上角的 <strong>选择内核</strong> ，选择
你的 `ai4beg` 环境。内核是运行笔记本
单元格的 Python 进程；选择正确的内核即可使用你安装的软件包。
如果环境未显示，请参阅 [VS Code 笔记本指南](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) 。

> <strong>注意</strong>: 如果 VS Code 建议你在容器中重新打开代码库，请拒绝，这样才能使用本地 Python 安装。 

### 在浏览器中使用 Jupyter

你也可以在自己的计算机上通过浏览器使用 Jupyter Notebook 或 JupyterLab。
两者都提供了可交互的环境，用于编辑和运行笔记本单元格。

若要在本地启动 Jupyter，请先激活环境 `conda activate ai4beg`，进入课程目录，然后运行：

```bash
jupyter notebook
```
或
```bash
jupyter lab
```
然后，你可以浏览任意 `.ipynb` 文件，打开它们并开始操作。

检查示例时，请在全新的内核中从上到下运行各个单元格。旧的输出无法说明当前代码是否能够运行。运行代码前请先检查，并且不要打开来自不可信来源的笔记本或下载的模型。

> <strong>对于贡献者</strong>: 若要测试笔记本并记录结果，请参阅 [笔记本执行指南](../../etc/notebook-tests/README.md).

### 在容器中运行

除了安装 Python，你还可以选择在容器中运行代码。由于我们的代码库提供了一个特殊的 `.devcontainer` 文件夹，用于指导如何为此代码库构建容器，因此 VS Code 提供了在容器中重新打开代码的选项。这需要安装 Docker，而且操作也更加复杂，因此我们建议经验更丰富的用户使用此方法。

## 在云端运行

如果你不想在本地安装 Python，并且可以使用一些云资源，那么在云端运行代码是一个不错的选择。你可以通过以下几种方式实现：

* 使用 **[GitHub Codespaces](https://github.com/features/codespaces)**, 它是在 GitHub 上为你创建的虚拟环境，可通过 VS Code 浏览器界面访问。如果你可以使用 Codespaces，只需点击代码库中的 <strong>代码</strong> 按钮，启动一个 codespace，很快就能开始使用。
* 使用 **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) 为像你这样的用户提供免费的云计算资源，以便在 GitHub 上试运行代码。首页上有一个按钮，可以在 Binder 中打开代码库；点击后很快就会跳转到 Binder 网站，该网站会构建底层容器，并自动为你启动 Jupyter Web 界面。

> <strong>注意</strong>: Binder 会阻止访问某些 Web 资源，因此需要下载模型或数据集的笔记本可能无法在此运行。请改用兼容的本地环境或你可以使用的云服务，不要试图绕过这些限制。Binder 的计算资源也有限，因此后续课程中的训练可能会比较慢。

## 在带 GPU 的云端运行

本课程后面的一些课程会因 GPU 支持而受益匪浅。例如，如果没有 GPU，模型训练可能会慢得令人难以忍受。你可以选择几种方案，尤其是当你可以通过以下方式访问云端时： [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)，或通过你的所在机构访问：

* 创建 [数据科学虚拟机](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) 并通过 Jupyter 连接到它。然后，你可以直接在这台计算机上克隆代码库并开始学习。NC 系列虚拟机支持 GPU。

> <strong>注意</strong>: 某些订阅（包括 Azure for Students）默认不提供 GPU 支持。你可能需要通过技术支持请求申请额外的 GPU 核心。

* 创建 [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) 然后使用其中的 Notebook 功能。 [此视频](https://azure-for-academics.github.io/quickstart/azureml-papers/) 展示了如何将代码库克隆到 Azure ML Notebook 中并开始使用。

你也可以使用 Google Colab，它提供了一些免费的 GPU 支持；还可以将 Jupyter Notebook 上传到那里，逐个运行。

**使用 GPU 前须知**

* GPU 是否可用取决于你的硬件、服务配额和订阅。请查看价格，并在完成后停止云计算资源。
* TensorFlow 2.11 及更高版本无法在原生 Windows 上使用 CUDA GPU。请使用 WSL2 或 Linux，或者使用 CPU 运行。
* 请参阅 [TensorFlow 安装指南](https://www.tensorflow.org/install/pip) 或 [PyTorch 安装选择器](https://pytorch.org/get-started/locally/) 以了解适用于你平台的安装方法。不要混用不同版本的 CUDA 软件包。

## 可选：语言模型扩展内容

Jupyter 的运行位置与语言模型的运行位置是两个独立的选择。你无需 Azure 帐户、订阅或模型 API 密钥，就可以在自己的计算机上学习核心课程。如果你想在学习课程的同时尝试语言模型，还有两个可选内容： [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) 可在你的计算机上运行模型，而 [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) 则使用你自己的 Azure 订阅中的模型部署，这可能会产生费用。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->