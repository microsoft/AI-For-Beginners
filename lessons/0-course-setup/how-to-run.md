# How to Run the Code

This curriculum contains a lot of executable examples and labs that you would want to run. In order to do this, you need the ability to execute Python code in Jupyter Notebooks provided as part of this curriculum. You have several options for running the code:

## Run locally on your computer

To run the code locally on your computer, a Python installation is needed. One recommendation is to install **[miniconda](https://conda.io/en/latest/miniconda.html)** - it is a rather lightweight installation that supports the `conda` package manager for different Python **virtual environments**.

After you install miniconda, clone the repository and create a virtual environment to be used for this course:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

The course uses TensorFlow 2.21 with NumPy 1.26, SciPy 1.13 and pandas 2.2.2. The `environment.yml` file pins Python 3.12, and the Binder environment uses 3.11. If you create your own environment instead, use Python 3.11 or 3.12 so the whole set of pinned packages can be installed together.

Some lessons were written for other versions of TensorFlow or PyTorch, and a few of them say so in their README or notebook. Read any such note before you install extra packages. If a lesson needs different versions, create a separate environment for it instead of upgrading packages in `ai4beg`.

> **Windows note**: If environment creation fails while installing `gdk-pixbuf` with a `UnicodeDecodeError` that mentions the `gbk` codec, enable Python's UTF-8 mode in your terminal and retry. Use the syntax for the terminal you are using:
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
> If a failed attempt left the `ai4beg` environment behind, deactivate it and remove that environment before retrying. Use `conda deactivate` first when an environment is active:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Using Visual Studio Code with Python Extension

Open the curriculum in [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) with the [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) and [Jupyter extension](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Open a notebook and use **Select Kernel** in its upper-right corner to choose
your `ai4beg` environment. A kernel is the Python process that runs notebook
cells; selecting the correct one makes your installed packages available.
See the [VS Code notebook guide](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) if the environment does not appear.

> **Note**: If VS Code suggests to you to re-open the repository in a container, you should decline this to use the local Python installation. 

### Using Jupyter in the Browser

You can also use Jupyter Notebook or JupyterLab in a browser on your own computer.
Both provide an interactive environment for editing and running notebook cells.

To start Jupyter locally, activate your environment with `conda activate ai4beg`, go to the directory of the course, and run:

```bash
jupyter notebook
```
or
```bash
jupyter lab
```
You then can navigate to any of the `.ipynb` files, open them and start working.

Run cells from top to bottom in a fresh kernel when checking an example. Old outputs do not show whether the current code runs. Review code before running it, and do not open notebooks or downloaded models from sources you do not trust.

> **For contributors**: to test notebooks and record the results, see the [notebook execution guide](../../etc/notebook-tests/README.md).

### Running in container

One alternative to Python installation would be to run the code in a container. Since our repository supplies a special `.devcontainer` folder that instructs how to build a container for this repo, VS Code offers the opportunity to re-open the code in a container. This will require Docker installation, and also would be more complex, so we recommend this to more experienced users.

## Running in the Cloud

If you do not want to install Python locally, and have access to some cloud resources - a good alternative would be to run the code in the cloud. There are several ways you can do this:

* Using **[GitHub Codespaces](https://github.com/features/codespaces)**, which is a virtual environment created for you on GitHub, accessible through a VS Code browser interface. If you have access to Codespaces, you can just click the **Code** button in the repo, start a codespace, and get running in no time.
* Using **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) offers free computing resources provided in the cloud for people like you to test out some code on GitHub. There is a button at the front page to open the repository in Binder - this should quickly take you to the binder site, which will build an underlying container and start a Jupyter web interface for you seamlessly.

> **Note**: Binder blocks access to some web resources, so notebooks that download models or datasets may not work there. Use a compatible local environment or a cloud service you have access to instead of trying to get around the restrictions. Binder also has limited compute resources, so training may be slow in later lessons.

## Running in the Cloud with GPU

Some of the later lessons in this curriculum would greatly benefit from GPU support. Model training, for instance, can be painfully slow otherwise. There are a few options you can follow, especially if you have access to the cloud either through [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), or through your institution:

* Create [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) and connect to it through Jupyter. You can then clone the repo right onto the machine, and start learning. NC-series VMs have GPU support.

> **Note**: Some subscriptions, including Azure for Students, do not provide GPU support out of the box. You may need to request additional GPU cores with a technical support request.

* Create [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) and then use the Notebook feature there. [This video](https://azure-for-academics.github.io/quickstart/azureml-papers/) shows how to clone a repository into Azure ML notebook and start using it.

You can also use Google Colab, which comes with some free GPU support, and upload Jupyter Notebooks there to execute them one-by-one.

**Before you rely on a GPU**

* GPU availability depends on your hardware, service quotas, and subscription. Check pricing, and stop cloud compute when you finish.
* TensorFlow 2.11 and later cannot use a CUDA GPU on native Windows. Use WSL2 or Linux, or run on CPU.
* Follow the [TensorFlow installation guide](https://www.tensorflow.org/install/pip) or the [PyTorch installation selector](https://pytorch.org/get-started/locally/) for your platform. Do not mix CUDA package versions.

## Optional: language-model extras

Where Jupyter runs and where a language model runs are separate choices. You can follow the core course on your own computer without an Azure account, subscription or model API key. If you want to try a language model next to the lessons, two optional extras are available: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) runs a model on your computer, and [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) uses a model deployment in your own Azure subscription, which may cost money.
