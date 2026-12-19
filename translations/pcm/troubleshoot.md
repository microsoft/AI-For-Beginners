# AI-For-Beginners Gida wey go help solve wahala

Dis gida go help you solve common wahala wey you fit meet as you dey use or contribute to di [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) repository. Each wahala get background, signs, explanation, and solution wey you fit follow one step after another.

---

## Contents

- [General Wahala](#general-issues)
- [Wahala wey concern Installation](#installation-issues)
- [Wahala wey concern Configuration](#configuration-issues)
- [Wahala wey concern Running Notebooks](#running-notebooks)
- [Wahala wey concern Performance](#performance-problems)
- [Wahala wey concern Textbook Website](#textbook-website-problems)
- [Wahala wey concern Contributing](#contributing-issues)
- [FAQ](#faq)
- [How to Get Help](#getting-help)

---

## General Wahala

### 1. Repository No Clone Well

**Background:** Cloning dey allow you copy repository go your machine.

**Signs:**
- Error: `fatal: repository not found`
- Error: `Permission denied (publickey)`

**Wetin Fit Cause Am:**
- Repository URL no correct
- Permission no reach
- Dem never configure SSH keys

**Solutions:**
1. **Check repository URL.**  
   Use HTTPS URL:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Change go HTTPS if SSH no work.**  
   If you see `Permission denied (publickey)`, use HTTPS link wey dey up instead of SSH.
3. **Configure SSH keys (optional).**  
   If you wan use SSH, follow [GitHub SSH guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Wahala wey concern Installation

### 2. Wahala wey concern Python Environment

**Background:** Dis repository dey depend on Python and different libraries.

**Signs:**
- Error: `ModuleNotFoundError: No module named '<package>'`
- Import errors when you dey run scripts or notebooks

**Wetin Fit Cause Am:**
- Dem never install dependencies
- Wrong Python version

**Solutions:**
1. **Set up virtual environment.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Install dependencies.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Check Python version.**  
   Use Python 3.11 or 3.12. Keras 3.15 and Transformers 5.27 need Python 3.11 or newer. Di course NumPy 1.26, SciPy 1.13 and pandas 2.2.2 versions no get ready-made packages for Python 3.13 or newer, even though newer TensorFlow releases support am.
   ```bash
   python --version
   ```

### 3. Dem Never Install Jupyter

**Background:** Notebooks na important learning resource.

**Signs:**
- Error: `jupyter: command not found`
- Notebook no dey launch

**Wetin Fit Cause Am:**
- Dem never install Jupyter

**Solutions:**
1. **Install Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   or, if you dey use Anaconda:
   ```bash
   conda install notebook
   ```
2. **Start Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Dependency Version No Match

**Background:** Projects fit spoil if package versions no match.

**Signs:**
- Errors or warnings about versions wey no compatible

**Wetin Fit Cause Am:**
- Old Python packages or packages wey dey conflict

**Solutions:**
1. **Install am inside clean environment.**  
   Delete old venv/conda environment and create new one.
2. **Use exact versions.**  
   Always run:
   ```bash
   pip install -r requirements.txt
   ```
   If dis one no work, install missing packages by hand as README explain.
3. **`No module named 'importlib_resources'` when notebook call `tfds.load`.**
   `tensorflow-datasets` imports dis package but only list am for Python below 3.9. Di updated course and NLP TensorFlow requirements both list am. Install those requirements again or run:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` when you import `tensorflow_datasets`.**
   Old course environments use TensorFlow 2.17, wey keep protobuf below 5 and conflict with newer TensorFlow Datasets metadata. Create fresh environment with di updated `requirements.txt`, no be to upgrade protobuf by itself. TensorFlow now stay on 2.21 so e go match Binder `tensorflow-text==2.21.1`; di separate NLP requirements too keep `tf-keras` on 2.21. No update any of dem to 2.22 by itself.
5. **`ValueError: NoneType copy mode not allowed` when you dey save Keras model.**
   Keras 3.16 pass `copy=None` go NumPy when e dey save weights, but di course NumPy 1.26 no support dat argument value. Di requirements pin Keras 3.15, wey dey save and load models again with NumPy 1.26. Install di updated requirements again instead of changing NumPy inside course environment wey you don already set up.

---

## Wahala wey concern Configuration

### 5. Environment Variables Never Set

**Background:** Some modules fit need keys, tokens, or config settings.

**Signs:**
- Error: `KeyError` or warnings say configuration no dey

**Wetin Fit Cause Am:**
- Dem never set required environment variables

**Solutions:**
1. **Check for `.env.example` or files like dem.**
2. **Create `.env` file and fill in di values wey dem need.**
3. **Reload your terminal or IDE after you set environment variables.**

---

## Wahala wey concern Running Notebooks

### 6. Notebook No Go Open or Run

**Background:** Jupyter notebooks need correct setup.

**Signs:**
- Notebook no dey launch
- Browser no dey open by itself

**Wetin Fit Cause Am:**
- Dem never install Jupyter
- Wahala dey with browser configuration

**Solutions:**
1. **Install Jupyter (check Installation Issues wey dey up).**
2. **Open notebooks by yourself.**
   - Copy URL from terminal (for example, `http://localhost:8888/?token=...`) then paste am inside your browser.

### 7. Kernel Dey Crash or Hang

**Background:** Notebook kernels fit crash because resources no reach or code get errors.

**Signs:**
- Kernel dey die or restart again and again
- Out-of-memory errors

**Wetin Fit Cause Am:**
- Big datasets
- Code or packages wey no compatible

**Solutions:**
1. **Restart di kernel.**  
   Use di "Restart Kernel" button for Jupyter.
2. **Check memory usage.**  
   Close apps wey you no dey use.
3. **Run notebooks for cloud platforms.**  
   Use [Google Colab](https://colab.research.google.com/) or [notebooks for Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Wahala wey concern Performance

### 8. Notebooks Dey Run Slowly

**Background:** Some AI tasks need plenty memory and CPU.

**Signs:**
- E dey run slowly
- Laptop fan dey make loud noise

**Wetin Fit Cause Am:**
- Big datasets or models
- System resources no plenty

**Solutions:**
1. **Use cloud platform.**
   - Upload notebook go Colab, or run am for Azure Machine Learning notebooks.
2. **Reduce dataset size.**
   - Use sample data to practise.
3. **Close programs wey no necessary.**
   - Free up system RAM.

### 9. E Be Like Say TensorFlow Notebook Hang for Convolution

**Background:** TensorFlow fit use Intel oneDNN library to make some operations run faster for CPU. Dem turn am on by default, and TensorFlow print one line wey start with `oneDNN custom operations are on` when e start.

**Signs:**
- Cell wey dey run convolutional network for CPU, for example di first VGG16 prediction for di `AdversarialCat_TF` notebook for transfer learning lesson, dey run for many minutes while one or two CPU cores dey busy
- Di same cell go finish within seconds for another computer

**Wetin Fit Cause Am:**
- For di one Windows computer wey we measure, TensorFlow 2.22.0 need 281 seconds for di first VGG16 prediction with default setting, and 0.5 seconds when dem turn off oneDNN. We no know which processors and TensorFlow versions dis one affect, so try am if you like, no be rule.
- First import wey slow or model wey still dey download. Na different wahala be dat: wait make download finish first.

**Solutions:**
1. **Stop notebook and restart di kernel.**
2. **Turn off oneDNN before dem import TensorFlow.** Put these lines for di first cell, before di first `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   If dem don already import TensorFlow for dis kernel, restart di kernel first, because dem read di setting only once.
3. **Leave am as e be if your notebooks dey run at normal speed.** Di two settings dey run calculations in different order, so di numbers wey you see fit small-small differ.

---

## Wahala wey concern Textbook Website

### 10. Chapter No Dey Load

**Background:** Di online textbook dey show lessons and chapters.

**Signs:**
- One chapter (for example, Transformers/BERT) no dey or no dey open

**Known Issue:**  
- [Issue #303](https://github.com/microsoft/AI-For-Beginners/issues/303): “18 Transformers. BERT. can't be opened on the textbook website.” Na filename error cause am (`READMEtransformers.md` instead of `README.md`).

**Solutions:**
1. **Check whether dem rename file wrong.**  
   If you dey contribute, make sure dem name chapter files `README.md`.
2. **Report files wey no dey.**  
   Open GitHub issue with chapter name and details about di error.

---

## Wahala wey concern Contributing

### 11. Dem No Accept PR or Builds Dey Fail

**Background:** Contributions must pass tests and follow guidelines.

**Signs:**
- Dem reject pull request
- CI/CD pipeline errors

**Wetin Fit Cause Am:**
- Tests dey fail
- You no follow coding standards

**Solutions:**
1. **Read contribution guidelines.**
   - Follow di repository [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Run tests for your own computer before you push.**
3. **Check linting rules or formatting requirements.**

---

## FAQ

### Where I fit find help for specific modules?
- Most times, each module get im own README. Start there to see setup and how to use am.

### How I go report bug or ask for new feature?
- [Open GitHub Issue](https://github.com/microsoft/AI-For-Beginners/issues/new) with clear explanation and steps to make di problem happen again.

### I fit ask for help if my problem no dey this list?
- Yes! First search issues wey don already dey, and if you no find your problem, create new issue.

---

## How to Get Help

- **Check Issues:** [GitHub Issues](https://github.com/microsoft/AI-For-Beginners/issues)
- **Ask Questions:** Use GitHub Discussions or open issue.
- **Community:** Check repository links for chat/and forum options.

---

_Last Updated: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->