# 코드 실행 방법

이 교육 과정에는 실행해 보고 싶은 실행 가능한 예제와 실습이 많이 포함되어 있습니다. 이를 실행하려면 이 교육 과정의 일부로 제공되는 Jupyter Notebook에서 Python 코드를 실행할 수 있어야 합니다. 코드를 실행하는 방법은 여러 가지입니다.

## 컴퓨터에서 로컬로 실행하기

컴퓨터에서 코드를 로컬로 실행하려면 Python을 설치해야 합니다. 한 가지 권장 방법은 **[miniconda](https://conda.io/en/latest/miniconda.html)** 를 설치하는 것입니다. 다양한 Python `conda` 가상 환경을 위한 패키지 관리자 **를 지원하는 비교적 가벼운 설치 방법입니다**.

miniconda를 설치한 후, 저장소를 복제하고 이 강좌에서 사용할 가상 환경을 만드세요:

```bash
git clone http://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

> **Windows 참고 사항**: 설치 중 환경을 만들지 못하면 `gdk-pixbuf` 와 함께 `UnicodeDecodeError` 에 codec이 언급되어 있다면, 터미널에서 Python의 UTF-8 모드를 활성화한 후 다시 시도하세요. 사용 중인 터미널에 맞는 구문을 사용하세요: `gbk` 코덱을 언급하는 경우
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **명령 프롬프트 (`cmd.exe`) 또는 Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Git Bash를 포함한 Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> 실패한 시도로 인해 `ai4beg` 환경이 남아 있다면, 다시 시도하기 전에 해당 환경을 비활성화하고 제거하세요. 환경이 활성화되어 있다면 먼저 `conda deactivate` 를 사용하세요:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Python 확장 기능과 함께 Visual Studio Code 사용하기

이 교육 과정은 다음에서 열어 사용하는 것이 가장 좋습니다: [Visual Studio Code](http://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) 및 [Python 확장 기능](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste).

> <strong>참고</strong>: 저장소를 복제하고 VS Code에서 디렉터리를 열면 Python 확장 기능을 설치하라는 제안이 자동으로 표시됩니다. 또한 위에서 설명한 대로 miniconda도 설치해야 합니다.

> <strong>참고</strong>: VS Code에서 저장소를 컨테이너에서 다시 열라는 메시지가 표시되면 로컬 Python 설치를 사용하려면 거절해야 합니다. 

### 브라우저에서 Jupyter 사용하기

컴퓨터의 브라우저에서 Jupyter 환경을 사용할 수도 있습니다. 클래식 Jupyter와 JupyterHub 모두 자동 완성, 코드 강조 표시 등을 제공하는 편리한 개발 환경입니다.

Jupyter를 로컬에서 시작하려면 강좌 디렉터리로 이동하여 다음을 실행하세요:

```bash
jupyter notebook
```
또는
```bash
jupyterhub
```
그런 다음 원하는 `.ipynb` 파일로 이동해 열고 작업을 시작할 수 있습니다.

### 컨테이너에서 실행하기

Python을 설치하는 대신 컨테이너에서 코드를 실행할 수도 있습니다. 저장소에 이 저장소용 컨테이너를 빌드하는 방법을 안내하는 특수 `.devcontainer` 폴더가 포함되어 있으므로 VS Code에서 코드를 컨테이너로 다시 열 수 있습니다. 이 방법을 사용하려면 Docker를 설치해야 하며, 과정도 더 복잡하므로 경험이 많은 사용자에게 권장합니다.

## 클라우드에서 실행하기

Python을 로컬에 설치하고 싶지 않거나 클라우드 리소스를 사용할 수 있다면, 클라우드에서 코드를 실행하는 것이 좋은 대안입니다. 다음과 같은 몇 가지 방법이 있습니다:

* 사용하기 **[GitHub Codespaces](https://github.com/features/codespaces)**, 는 GitHub에서 사용자에게 만들어 주는 가상 환경으로, 브라우저의 VS Code 인터페이스를 통해 이용할 수 있습니다. Codespaces를 사용할 수 있다면 저장소의 **Code** 버튼을 클릭하고 codespace를 시작하면 곧바로 실행할 수 있습니다.
* 사용하기 **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) 는 GitHub에서 코드를 시험해 보려는 사용자를 위해 클라우드에서 무료 컴퓨팅 리소스를 제공합니다. 첫 페이지에 저장소를 Binder에서 여는 버튼이 있습니다. 이 버튼을 클릭하면 Binder 사이트로 이동하며, 사이트에서 기본 컨테이너를 빌드하고 Jupyter 웹 인터페이스를 원활하게 시작합니다.

> <strong>참고</strong>: 악용을 방지하기 위해 Binder에서는 일부 웹 리소스에 대한 접근이 차단되어 있습니다. 따라서 공개 인터넷에서 모델을 가져오는 코드나/데이터 세트를 가져오는 코드가 작동하지 않을 수 있습니다. 몇 가지 우회 방법을 찾아야 할 수도 있습니다. 또한 Binder에서 제공하는 컴퓨팅 리소스는 기본적인 수준이므로, 특히 후반부의 더 복잡한 강의에서는 학습 속도가 느립니다.

## GPU를 사용해 클라우드에서 실행하기

이 교육 과정의 후반부 강의 중 일부는 GPU 지원을 활용하면 큰 이점을 얻을 수 있습니다. 예를 들어 GPU가 없으면 모델 학습이 매우 느릴 수 있습니다. 특히 클라우드에 접근할 수 있는 경우 고려할 수 있는 방법은 몇 가지 있습니다. 다음을 통해 클라우드를 사용할 수 있습니다: [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)또는 소속 기관을 통해:

* 만들기 [Data Science Virtual Machine](https://docs.microsoft.com/learn/modules/intro-to-azure-data-science-virtual-machine/?WT.mc_id=academic-77998-cacaste) 를 만들고 Jupyter를 통해 연결하세요. 그런 다음 저장소를 해당 머신에 바로 복제하고 학습을 시작할 수 있습니다. NC 시리즈 VM은 GPU를 지원합니다.

> <strong>참고</strong>: Azure for Students를 포함한 일부 구독은 기본적으로 GPU를 지원하지 않습니다. 기술 지원 요청을 통해 GPU 코어를 추가로 신청해야 할 수도 있습니다.

* 만들기 [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) 를 만들고 해당 환경에서 Notebook 기능을 사용하세요. [이 동영상](https://azure-for-academics.github.io/quickstart/azureml-papers/) 에서는 Azure ML notebook에 저장소를 복제하고 사용을 시작하는 방법을 보여 줍니다.

Google Colab도 사용할 수 있습니다. Colab은 일부 무료 GPU 지원을 제공하며, Jupyter Notebook을 업로드해 하나씩 실행할 수 있습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->