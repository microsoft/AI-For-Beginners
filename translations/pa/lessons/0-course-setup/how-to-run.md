# ਕੋਡ ਕਿਵੇਂ ਚਲਾਉਣਾ ਹੈ

ਇਸ ਪਾਠਕ੍ਰਮ ਵਿੱਚ ਚੱਲਣਯੋਗ ਉਦਾਹਰਨਾਂ ਅਤੇ ਲੈਬਾਂ ਦੀ ਭਰਮਾਰ ਹੈ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਤੁਸੀਂ ਚਲਾਉਣਾ ਚਾਹੋਗੇ। ਅਜਿਹਾ ਕਰਨ ਲਈ, ਤੁਹਾਨੂੰ ਇਸ ਪਾਠਕ੍ਰਮ ਦੇ ਹਿੱਸੇ ਵਜੋਂ ਦਿੱਤੀਆਂ Jupyter Notebooks ਵਿੱਚ Python ਕੋਡ ਚਲਾਉਣ ਦੀ ਸਮਰੱਥਾ ਦੀ ਲੋੜ ਹੈ। ਕੋਡ ਚਲਾਉਣ ਲਈ ਤੁਹਾਡੇ ਕੋਲ ਕਈ ਵਿਕਲਪ ਹਨ:

## ਆਪਣੇ ਕੰਪਿਊਟਰ 'ਤੇ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਓ

ਆਪਣੇ ਕੰਪਿਊਟਰ 'ਤੇ ਕੋਡ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਉਣ ਲਈ Python ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਲੋੜ ਹੈ। ਇੱਕ ਸਿਫ਼ਾਰਸ਼ ਹੈ ਕਿ ਇੰਸਟਾਲ ਕਰੋ **[miniconda](https://conda.io/en/latest/miniconda.html)** — ਇਹ ਕਾਫ਼ੀ ਹਲਕੀ ਇੰਸਟਾਲੇਸ਼ਨ ਹੈ ਜੋ ਸਹਾਇਤਾ ਕਰਦੀ ਹੈ `conda` ਵੱਖ-ਵੱਖ Python ਪੈਕੇਜਾਂ ਲਈ ਪੈਕੇਜ ਮੈਨੇਜਰ **ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ**.

miniconda ਇੰਸਟਾਲ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਰਿਪੋਜ਼ਟਰੀ ਕਲੋਨ ਕਰੋ ਅਤੇ ਇਸ ਕੋਰਸ ਲਈ ਵਰਤਣ ਵਾਸਤੇ ਇੱਕ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਬਣਾਓ:

```bash
git clone http://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

> **Windows ਲਈ ਨੋਟ**: ਜੇ ਇੰਸਟਾਲ ਕਰਦੇ ਸਮੇਂ ਵਾਤਾਵਰਣ ਬਣਾਉਣਾ ਅਸਫਲ ਹੋ ਜਾਵੇ `gdk-pixbuf` ਨਾਲ `UnicodeDecodeError` ਜਿਸ ਵਿੱਚ `gbk` codec ਦਾ ਜ਼ਿਕਰ ਹੋਵੇ, ਤਾਂ ਆਪਣੇ ਟਰਮੀਨਲ ਵਿੱਚ Python ਦਾ UTF-8 ਮੋਡ ਚਾਲੂ ਕਰੋ ਅਤੇ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ। ਤੁਸੀਂ ਜੋ ਟਰਮੀਨਲ ਵਰਤ ਰਹੇ ਹੋ, ਉਸ ਲਈ ਸਿੰਟੈਕਸ ਵਰਤੋ:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Command Prompt (`cmd.exe`) ਜਾਂ Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, ਜਿਸ ਵਿੱਚ Git Bash ਵੀ ਸ਼ਾਮਲ ਹੈ:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> ਜੇ ਅਸਫਲ ਕੋਸ਼ਿਸ਼ ਤੋਂ ਬਾਅਦ `ai4beg` ਵਾਤਾਵਰਣ ਪਿੱਛੇ ਰਹਿ ਗਿਆ ਹੋਵੇ, ਤਾਂ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇਸਨੂੰ ਬੰਦ ਕਰੋ ਅਤੇ ਹਟਾ ਦਿਓ। ਵਰਤੋ `conda deactivate` ਸਭ ਤੋਂ ਪਹਿਲਾਂ, ਜਦੋਂ ਕੋਈ ਵਾਤਾਵਰਣ ਸਰਗਰਮ ਹੋਵੇ:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Python Extension ਨਾਲ Visual Studio Code ਦੀ ਵਰਤੋਂ

ਇਸ ਪਾਠਕ੍ਰਮ ਨੂੰ ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕੇ ਨਾਲ ਵਰਤਣ ਲਈ ਇਸਨੂੰ ਖੋਲ੍ਹੋ [Visual Studio Code](http://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) ਵਿੱਚ [Python Extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste).

> **ਨੋਟ**: ਜਦੋਂ ਤੁਸੀਂ ਰਿਪੋਜ਼ਟਰੀ ਕਲੋਨ ਕਰਕੇ VS Code ਵਿੱਚ ਡਾਇਰੈਕਟਰੀ ਖੋਲ੍ਹੋਗੇ, ਤਾਂ ਇਹ ਆਪਣੇ ਆਪ ਤੁਹਾਨੂੰ Python ਐਕਸਟੈਂਸ਼ਨਾਂ ਇੰਸਟਾਲ ਕਰਨ ਦਾ ਸੁਝਾਅ ਦੇਵੇਗਾ। ਤੁਹਾਨੂੰ ਉੱਪਰ ਦੱਸੇ ਅਨੁਸਾਰ miniconda ਵੀ ਇੰਸਟਾਲ ਕਰਨਾ ਪਵੇਗਾ।

> **ਨੋਟ**: ਜੇ VS Code ਤੁਹਾਨੂੰ ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ ਕੰਟੇਨਰ ਵਿੱਚ ਮੁੜ ਖੋਲ੍ਹਣ ਦਾ ਸੁਝਾਅ ਦੇਵੇ, ਤਾਂ ਸਥਾਨਕ Python ਇੰਸਟਾਲੇਸ਼ਨ ਵਰਤਣ ਲਈ ਇਸ ਸੁਝਾਅ ਨੂੰ ਅਸਵੀਕਾਰ ਕਰੋ। 

### ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ Jupyter ਦੀ ਵਰਤੋਂ

ਤੁਸੀਂ ਆਪਣੇ ਕੰਪਿਊਟਰ 'ਤੇ ਬ੍ਰਾਊਜ਼ਰ ਰਾਹੀਂ Jupyter ਵਾਤਾਵਰਣ ਵੀ ਵਰਤ ਸਕਦੇ ਹੋ। ਕਲਾਸਿਕ Jupyter ਅਤੇ JupyterHub ਦੋਵੇਂ ਹੀ ਆਟੋ-ਕੰਪਲੀਸ਼ਨ, ਕੋਡ ਹਾਈਲਾਈਟਿੰਗ ਆਦਿ ਵਾਲਾ ਸੁਵਿਧਾਜਨਕ ਵਿਕਾਸ ਵਾਤਾਵਰਣ ਦਿੰਦੇ ਹਨ।

Jupyter ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਸ਼ੁਰੂ ਕਰਨ ਲਈ, ਕੋਰਸ ਦੀ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਜਾਓ ਅਤੇ ਇਹ ਚਲਾਓ:

```bash
jupyter notebook
```
ਜਾਂ
```bash
jupyterhub
```
ਫਿਰ ਤੁਸੀਂ ਕਿਸੇ ਵੀ `.ipynb` ਫ਼ਾਈਲ ਨੂੰ ਖੋਲ੍ਹ ਕੇ ਕੰਮ ਸ਼ੁਰੂ ਕਰ ਸਕਦੇ ਹੋ।

### ਕੰਟੇਨਰ ਵਿੱਚ ਚਲਾਉਣਾ

Python ਇੰਸਟਾਲ ਕਰਨ ਦਾ ਇੱਕ ਹੋਰ ਵਿਕਲਪ ਕੋਡ ਨੂੰ ਕੰਟੇਨਰ ਵਿੱਚ ਚਲਾਉਣਾ ਹੈ। ਕਿਉਂਕਿ ਸਾਡੀ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਇੱਕ ਖ਼ਾਸ `.devcontainer` ਫੋਲਡਰ ਹੈ ਜੋ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਲਈ ਕੰਟੇਨਰ ਬਣਾਉਣ ਬਾਰੇ ਹਦਾਇਤਾਂ ਦਿੰਦਾ ਹੈ, ਇਸ ਲਈ VS Code ਕੋਡ ਨੂੰ ਕੰਟੇਨਰ ਵਿੱਚ ਮੁੜ ਖੋਲ੍ਹਣ ਦਾ ਵਿਕਲਪ ਦਿੰਦਾ ਹੈ। ਇਸ ਲਈ Docker ਇੰਸਟਾਲ ਕਰਨਾ ਪਵੇਗਾ ਅਤੇ ਇਹ ਤਰੀਕਾ ਹੋਰ ਜਟਿਲ ਵੀ ਹੈ, ਇਸ ਲਈ ਅਸੀਂ ਇਸਦੀ ਸਿਫ਼ਾਰਸ਼ ਵਧੇਰੇ ਤਜਰਬੇਕਾਰ ਵਰਤੋਂਕਾਰਾਂ ਲਈ ਕਰਦੇ ਹਾਂ।

## ਕਲਾਉਡ ਵਿੱਚ ਚਲਾਉਣਾ

ਜੇ ਤੁਸੀਂ Python ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਇੰਸਟਾਲ ਨਹੀਂ ਕਰਨਾ ਚਾਹੁੰਦੇ ਅਤੇ ਤੁਹਾਡੇ ਕੋਲ ਕੁਝ ਕਲਾਉਡ ਸਰੋਤਾਂ ਤੱਕ ਪਹੁੰਚ ਹੈ, ਤਾਂ ਕੋਡ ਨੂੰ ਕਲਾਉਡ ਵਿੱਚ ਚਲਾਉਣਾ ਇੱਕ ਵਧੀਆ ਵਿਕਲਪ ਹੋਵੇਗਾ। ਤੁਸੀਂ ਇਹ ਕਈ ਤਰੀਕਿਆਂ ਨਾਲ ਕਰ ਸਕਦੇ ਹੋ:

* ਵਰਤੋ **[GitHub Codespaces](https://github.com/features/codespaces)**, ਜੋ GitHub 'ਤੇ ਤੁਹਾਡੇ ਲਈ ਬਣਾਇਆ ਗਿਆ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਹੈ ਅਤੇ VS Code ਦੇ ਬ੍ਰਾਊਜ਼ਰ ਇੰਟਰਫੇਸ ਰਾਹੀਂ ਪਹੁੰਚਯੋਗ ਹੈ। ਜੇ ਤੁਹਾਡੇ ਕੋਲ Codespaces ਤੱਕ ਪਹੁੰਚ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਸਿਰਫ਼ ਰਿਪੋ ਵਿੱਚ **Code** ਬਟਨ 'ਤੇ ਕਲਿੱਕ ਕਰਕੇ codespace ਸ਼ੁਰੂ ਕਰ ਸਕਦੇ ਹੋ ਅਤੇ ਬਿਨਾਂ ਦੇਰੀ ਕੰਮ ਸ਼ੁਰੂ ਕਰ ਸਕਦੇ ਹੋ।
* ਵਰਤੋ **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) ਤੁਹਾਡੇ ਵਰਗੇ ਲੋਕਾਂ ਨੂੰ GitHub 'ਤੇ ਕੁਝ ਕੋਡ ਅਜ਼ਮਾਉਣ ਲਈ ਕਲਾਉਡ ਵਿੱਚ ਮੁਫ਼ਤ ਕੰਪਿਊਟਿੰਗ ਸਰੋਤ ਦਿੰਦਾ ਹੈ। ਮੁੱਖ ਪੰਨੇ 'ਤੇ ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ Binder ਵਿੱਚ ਖੋਲ੍ਹਣ ਲਈ ਇੱਕ ਬਟਨ ਹੈ—ਇਸ ਨਾਲ ਤੁਸੀਂ ਛੇਤੀ ਹੀ Binder ਸਾਈਟ 'ਤੇ ਪਹੁੰਚੋਗੇ, ਜੋ ਪਿੱਛੇ ਇੱਕ ਕੰਟੇਨਰ ਬਣਾਏਗੀ ਅਤੇ ਤੁਹਾਡੇ ਲਈ ਸੁਗਮ ਤਰੀਕੇ ਨਾਲ Jupyter ਵੈੱਬ ਇੰਟਰਫੇਸ ਸ਼ੁਰੂ ਕਰੇਗੀ।

> **ਨੋਟ**: ਗਲਤ ਵਰਤੋਂ ਰੋਕਣ ਲਈ, Binder ਨੇ ਕੁਝ ਵੈੱਬ ਸਰੋਤਾਂ ਤੱਕ ਪਹੁੰਚ ਰੋਕੀ ਹੋਈ ਹੈ। ਇਸ ਕਰਕੇ ਕੁਝ ਕੋਡ ਨਹੀਂ ਚੱਲ ਸਕਦਾ, ਜੋ ਮਾਡਲ ਅਤੇ/ਜਾਂ ਜਨਤਕ ਇੰਟਰਨੈੱਟ ਤੋਂ ਡਾਟਾਸੈੱਟ ਲੈਂਦਾ ਹੈ। ਤੁਹਾਨੂੰ ਕੁਝ ਵਿਕਲਪਕ ਹੱਲ ਲੱਭਣੇ ਪੈ ਸਕਦੇ ਹਨ। ਨਾਲ ਹੀ, Binder ਵੱਲੋਂ ਦਿੱਤੇ ਕੰਪਿਊਟ ਸਰੋਤ ਕਾਫ਼ੀ ਬੁਨਿਆਦੀ ਹਨ, ਇਸ ਲਈ ਟ੍ਰੇਨਿੰਗ ਹੌਲੀ ਹੋਵੇਗੀ, ਖ਼ਾਸ ਕਰਕੇ ਬਾਅਦ ਦੇ ਹੋਰ ਜਟਿਲ ਪਾਠਾਂ ਵਿੱਚ।

## GPU ਨਾਲ ਕਲਾਉਡ ਵਿੱਚ ਚਲਾਉਣਾ

ਇਸ ਪਾਠਕ੍ਰਮ ਦੇ ਬਾਅਦਲੇ ਕੁਝ ਪਾਠ GPU ਸਹਾਇਤਾ ਤੋਂ ਕਾਫ਼ੀ ਲਾਭ ਲੈਣਗੇ। ਉਦਾਹਰਨ ਲਈ, ਮਾਡਲ ਟ੍ਰੇਨਿੰਗ ਇਸ ਤੋਂ ਬਿਨਾਂ ਬਹੁਤ ਹੌਲੀ ਹੋ ਸਕਦੀ ਹੈ। ਤੁਸੀਂ ਕੁਝ ਵਿਕਲਪ ਅਪਣਾ ਸਕਦੇ ਹੋ, ਖ਼ਾਸ ਕਰਕੇ ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਕਲਾਉਡ ਤੱਕ ਪਹੁੰਚ ਹੋਵੇ, ਚਾਹੇ ਉਹ [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)ਰਾਹੀਂ ਹੋਵੇ ਜਾਂ ਤੁਹਾਡੀ ਸੰਸਥਾ ਰਾਹੀਂ:

* ਬਣਾਓ [Data Science Virtual Machine](https://docs.microsoft.com/learn/modules/intro-to-azure-data-science-virtual-machine/?WT.mc_id=academic-77998-cacaste) ਅਤੇ Jupyter ਰਾਹੀਂ ਇਸ ਨਾਲ ਜੁੜੋ। ਫਿਰ ਤੁਸੀਂ ਰਿਪੋ ਨੂੰ ਸਿੱਧਾ ਮਸ਼ੀਨ 'ਤੇ ਕਲੋਨ ਕਰਕੇ ਸਿੱਖਣਾ ਸ਼ੁਰੂ ਕਰ ਸਕਦੇ ਹੋ। NC-series VMs ਵਿੱਚ GPU ਸਹਾਇਤਾ ਹੁੰਦੀ ਹੈ।

> **ਨੋਟ**: ਕੁਝ ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ Azure for Students ਵੀ ਸ਼ਾਮਲ ਹੈ, ਮੂਲ ਰੂਪ ਵਿੱਚ GPU ਸਹਾਇਤਾ ਨਹੀਂ ਦਿੰਦੀਆਂ। ਤੁਹਾਨੂੰ ਤਕਨੀਕੀ ਸਹਾਇਤਾ ਦੀ ਬੇਨਤੀ ਰਾਹੀਂ ਵਾਧੂ GPU ਕੋਰਾਂ ਦੀ ਮੰਗ ਕਰਨੀ ਪੈ ਸਕਦੀ ਹੈ।

* ਬਣਾਓ [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) ਅਤੇ ਫਿਰ ਉੱਥੇ Notebook ਵਿਸ਼ੇਸ਼ਤਾ ਵਰਤੋ। [ਇਹ ਵੀਡੀਓ](https://azure-for-academics.github.io/quickstart/azureml-papers/) ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ ਰਿਪੋਜ਼ਟਰੀ ਨੂੰ Azure ML notebook ਵਿੱਚ ਕਿਵੇਂ ਕਲੋਨ ਕਰਨਾ ਹੈ ਅਤੇ ਇਸਦੀ ਵਰਤੋਂ ਸ਼ੁਰੂ ਕਰਨੀ ਹੈ।

ਤੁਸੀਂ Google Colab ਵੀ ਵਰਤ ਸਕਦੇ ਹੋ, ਜਿਸ ਵਿੱਚ ਕੁਝ ਮੁਫ਼ਤ GPU ਸਹਾਇਤਾ ਮਿਲਦੀ ਹੈ, ਅਤੇ Jupyter Notebooks ਨੂੰ ਉੱਥੇ ਅੱਪਲੋਡ ਕਰਕੇ ਇੱਕ-ਇੱਕ ਕਰਕੇ ਚਲਾ ਸਕਦੇ ਹੋ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->