# How to Run Code

Dis curriculum get plenty executable examples and labs wey you go want run. To do am, you need fit run Python code for Jupyter Notebooks wey dey inside dis curriculum. You get some options to run the code:

## Run am for your computer

To run the code for your computer, you need install Python. One thing we recommend na to install **[miniconda](https://conda.io/en/latest/miniconda.html)** — e no too heavy to install and e support `conda` package manager for different Python **virtual environments**.

After you install miniconda, clone the repository and create one virtual environment wey you go use for dis course:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Dis course dey use TensorFlow 2.21 with NumPy 1.26, SciPy 1.13 and pandas 2.2.2. The `environment.yml` file dey set Python 3.12, and Binder environment dey use 3.11. If you create your own environment instead, use Python 3.11 or 3.12 so you fit install all the pinned packages together.

Dem write some lessons for other TensorFlow or PyTorch versions, and a few of dem talk about am for their README or notebook. Read any such note before you install extra packages. If one lesson need different versions, create another environment for am instead of upgrading packages inside `ai4beg`.

> **Note about Windows**: If creating the environment fail while e dey install `gdk-pixbuf` with one `UnicodeDecodeError` wey mention the `gbk` codec, turn on Python UTF-8 mode for your terminal and try again. Use the syntax for the terminal wey you dey use:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Command Prompt (`cmd.exe`) or Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, including Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> If one failed attempt leave the `ai4beg` environment behind, deactivate am and remove that environment before you try again. Use `conda deactivate` first if one environment dey active:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Use Visual Studio Code with Python Extension

Open the curriculum for [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) with the [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) and [Jupyter extension](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Open one notebook and use **Select Kernel** for the top-right corner to choose
your `ai4beg` environment. Kernel na the Python process wey dey run notebook
cells; if you select the correct one, you go fit use the packages wey you don install.
See the [VS Code notebook guide](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) if the environment no show.

> **Note**: If VS Code suggest make you open the repository again inside one container, you suppose decline am to use the local Python installation. 

### Use Jupyter for Browser

You fit also use Jupyter Notebook or JupyterLab for browser on your own computer.
Both give you interactive environment to edit and run notebook cells.

To start Jupyter for your computer, activate your environment with `conda activate ai4beg`, go to the course directory, then run:

```bash
jupyter notebook
```
or
```bash
jupyter lab
```
After that, you fit go to any of the `.ipynb` files, open dem and start work.

Run the cells from top to bottom inside fresh kernel when you dey check one example. Old outputs no show whether the current code dey work. Check code before you run am, and no open notebooks or downloaded models from sources wey you no trust.

> **For contributors**: wey wan test notebooks and record the results, see the [notebook execution guide](../../etc/notebook-tests/README.md).

### Run am inside container

Another option wey you fit use instead of installing Python na to run the code inside container. Since our repository get special `.devcontainer` folder wey tell how to build container for dis repo, VS Code dey give you option to open the code again inside container. You go need install Docker, and e go also more complex, so we recommend am for users wey sabi pass.

## Run am for Cloud

If you no want install Python for your computer, and you get access to some cloud resources, one good alternative na to run the code for cloud. You fit do am in some ways:

* Use **[GitHub Codespaces](https://github.com/features/codespaces)**, wey be virtual environment wey GitHub create for you, and you fit access am through VS Code browser interface. If you fit use Codespaces, just click the **Code** button for the repo, start one codespace, and you go fit start quick-quick.
* Use **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) dey offer free computing resources for cloud wey people like you fit use to test some code for GitHub. One button dey for the front page to open the repository for Binder—dis one suppose carry you go Binder site quick, where e go build the container wey dey underneath and start Jupyter web interface for you without stress.

> **Note**: Binder dey block access to some web resources, so notebooks wey download models or datasets fit no work there. Use compatible local environment or cloud service wey you fit access instead of trying to bypass the restrictions. Binder get limited compute resources too, so training fit slow down for later lessons.

## Run am for Cloud with GPU

Some later lessons for dis curriculum go gain plenty from GPU support. For example, model training fit slow well-well without am. You get some options to try, especially if you fit access cloud through [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), or through your institution:

* Create [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) and connect to am through Jupyter. You fit then clone the repo straight to the machine and start learning. NC-series VMs get GPU support.

> **Note**: Some subscriptions, including Azure for Students, no get GPU support from the start. You fit need send technical support request to ask for extra GPU cores.

* Create [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) then use the Notebook feature wey dey there. [Dis video](https://azure-for-academics.github.io/quickstart/azureml-papers/) show how to clone repository enter Azure ML notebook and start to use am.

You fit also use Google Colab, wey get some free GPU support, and upload Jupyter Notebooks there to run dem one by one.

**Before you depend on GPU**

* GPU availability depend on your hardware, service quotas, and subscription. Check the price, and stop cloud compute when you finish.
* TensorFlow 2.11 and later no fit use CUDA GPU for native Windows. Use WSL2 or Linux, or run am for CPU.
* Follow the [TensorFlow installation guide](https://www.tensorflow.org/install/pip) or the [PyTorch installation selector](https://pytorch.org/get-started/locally/) for your platform. No mix CUDA package versions.

## Optional: extra language-model tools

Where Jupyter dey run and where language model dey run na two separate choices. You fit follow the main course for your own computer without Azure account, subscription or model API key. If you wan try language model alongside the lessons, two optional extras dey available: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) dey run model for your computer, and [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) dey use model deployment inside your own Azure subscription, wey fit cost money.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->