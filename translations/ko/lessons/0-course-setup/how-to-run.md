# 코드 실행 방법

이 교육 과정에는 실행해 보고 싶은 실행 가능한 예제와 실습이 많이 포함되어 있습니다. 이를 실행하려면 교육 과정의 일부로 제공되는 Jupyter Notebook에서 Python 코드를 실행할 수 있어야 합니다. 코드를 실행하는 방법은 다음과 같이 여러 가지가 있습니다:

## 컴퓨터에서 로컬로 실행하기

컴퓨터에서 코드를 로컬로 실행하려면 Python을 설치해야 합니다. 한 가지 권장 방법은 **[miniconda](https://conda.io/en/latest/miniconda.html)** 를 설치하는 것입니다. 비교적 가벼운 설치 방식이며, 다양한 Python `conda` 패키지 관리자와 **가상 환경**.

를 지원합니다. miniconda를 설치한 후 저장소를 복제하고 이 과정에서 사용할 가상 환경을 만드세요:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

이 과정에서는 TensorFlow 2.21, NumPy 1.26, SciPy 1.13 및 pandas 2.2.2를 사용합니다. `environment.yml` 파일은 Python 3.12를 지정하며, Binder 환경은 3.11을 사용합니다. 대신 직접 환경을 만든다면 고정된 패키지를 모두 함께 설치할 수 있도록 Python 3.11 또는 3.12를 사용하세요.

일부 강의는 다른 버전의 TensorFlow 또는 PyTorch를 사용하도록 작성되었으며, README나 노트북에 해당 내용이 명시된 경우도 있습니다. 추가 패키지를 설치하기 전에 관련 안내를 확인하세요. 강의에 다른 버전이 필요하다면 패키지를 업그레이드하는 대신 별도의 환경을 만드세요. `ai4beg`.

> **Windows 참고 사항**: 환경을 만들 때 `gdk-pixbuf` 을 `UnicodeDecodeError` 사용해 설치하다가 `gbk` codec이 언급된 오류가 발생하면 터미널에서 Python의 UTF-8 모드를 활성화한 뒤 다시 시도하세요. 사용 중인 터미널에 맞는 구문을 사용하세요:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **명령 프롬프트 (`cmd.exe`) 또는 Anaconda 프롬프트:**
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

### Python 확장과 함께 Visual Studio Code 사용하기

교육 과정을 [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) 와 [Python 확장](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) 및 [Jupyter 확장](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

에서 연 다음 노트북을 열고 **커널 선택** 을 오른쪽 위에서 클릭하여
해당 `ai4beg` 환경을 선택하세요. 커널은 노트북
셀을 실행하는 Python 프로세스입니다. 올바른 커널을 선택하면 설치된 패키지를 사용할 수 있습니다.
환경이 표시되지 않으면 [VS Code 노트북 안내서](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) 를 참조하세요.

> <strong>참고</strong>: VS Code에서 저장소를 컨테이너에서 다시 열라는 메시지가 표시되면, 로컬 Python 설치를 사용하려는 경우에는 이를 거절하세요. 

### 브라우저에서 Jupyter 사용하기

자신의 컴퓨터에서 브라우저로 Jupyter Notebook 또는 JupyterLab을 사용할 수도 있습니다.
두 도구 모두 노트북 셀을 편집하고 실행할 수 있는 대화형 환경을 제공합니다.

Jupyter를 로컬에서 시작하려면 환경을 활성화하고 `conda activate ai4beg`, 과정 디렉터리로 이동한 다음 다음 명령을 실행하세요:

```bash
jupyter notebook
```
또는
```bash
jupyter lab
```
그런 다음 원하는 `.ipynb` 파일을 찾아 열고 작업을 시작할 수 있습니다.

예제를 확인할 때는 새 커널에서 셀을 위에서 아래로 실행하세요. 이전 실행 결과만으로는 현재 코드가 실행되는지 알 수 없습니다. 코드를 실행하기 전에 검토하고, 신뢰할 수 없는 출처의 노트북이나 다운로드한 모델을 열지 마세요.

> **기여자를 위한 안내**: 노트북을 테스트하고 결과를 기록하려면 [노트북 실행 안내서](../../etc/notebook-tests/README.md).

### 컨테이너에서 실행하기

Python을 설치하는 대신 컨테이너에서 코드를 실행할 수도 있습니다. 저장소에는 이 저장소용 컨테이너를 빌드하는 방법을 지정하는 특수 `.devcontainer` 폴더가 포함되어 있어 VS Code에서 코드를 컨테이너에서 다시 열 수 있습니다. 이를 위해 Docker를 설치해야 하고 사용법도 더 복잡하므로, 숙련된 사용자에게 권장합니다.

## 클라우드에서 실행하기

Python을 로컬에 설치하고 싶지 않고 클라우드 리소스를 이용할 수 있다면, 클라우드에서 코드를 실행하는 것도 좋은 대안입니다. 다음과 같은 방법을 이용할 수 있습니다:

* 사용 **[GitHub Codespaces](https://github.com/features/codespaces)**, 은 GitHub에서 생성되어 VS Code 브라우저 인터페이스로 이용할 수 있는 가상 환경입니다. Codespaces를 이용할 수 있다면 저장소의 <strong>코드</strong> 버튼을 클릭해 codespace를 시작하면 곧바로 작업을 시작할 수 있습니다.
* 사용 **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) 는 GitHub의 코드를 시험해 볼 수 있도록 클라우드에서 무료 컴퓨팅 리소스를 제공합니다. 첫 페이지에 저장소를 Binder에서 여는 버튼이 있습니다. 이 버튼을 누르면 Binder 사이트로 이동하며, 그곳에서 기반 컨테이너를 빌드하고 Jupyter 웹 인터페이스를 시작합니다.

> <strong>참고</strong>: Binder는 일부 웹 리소스에 대한 접근을 차단하므로, 모델이나 데이터 세트를 다운로드하는 노트북은 작동하지 않을 수 있습니다. 제한을 우회하려 하지 말고, 호환되는 로컬 환경이나 이용 가능한 클라우드 서비스를 사용하세요. Binder의 컴퓨팅 리소스도 제한적이므로 뒤쪽 강의에서는 학습이 느릴 수 있습니다.

## GPU를 사용해 클라우드에서 실행하기

이 교육 과정의 후반부 강의 중 일부는 GPU 지원을 활용하면 훨씬 유리합니다. 예를 들어 모델 학습은 그렇지 않으면 매우 느릴 수 있습니다. 특히 다음을 통해 클라우드를 이용할 수 있거나 [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)또는 소속 기관을 통해 클라우드를 이용할 수 있다면 몇 가지 방법을 선택할 수 있습니다:

* 만들기 [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) 를 만든 뒤 Jupyter를 통해 연결하세요. 그런 다음 컴퓨터에 저장소를 복제하여 학습을 시작할 수 있습니다. NC 시리즈 VM은 GPU를 지원합니다.

> <strong>참고</strong>: Azure for Students를 포함한 일부 구독은 기본적으로 GPU를 지원하지 않습니다. 기술 지원 요청을 통해 추가 GPU 코어를 요청해야 할 수 있습니다.

* 만들기 [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) 를 만든 다음 그곳에서 Notebook 기능을 사용하세요. [이 동영상](https://azure-for-academics.github.io/quickstart/azureml-papers/) 에서는 Azure ML 노트북에 저장소를 복제하고 사용하는 방법을 보여 줍니다.

일부 GPU를 무료로 이용할 수 있는 Google Colab을 사용하고, Jupyter Notebook을 업로드하여 하나씩 실행할 수도 있습니다.

**GPU를 사용하기 전에**

* GPU 사용 가능 여부는 하드웨어, 서비스 할당량 및 구독에 따라 달라집니다. 요금을 확인하고 작업을 마치면 클라우드 컴퓨팅을 중지하세요.
* TensorFlow 2.11 이상 버전은 기본 Windows 환경에서 CUDA GPU를 사용할 수 없습니다. WSL2 또는 Linux를 사용하거나 CPU에서 실행하세요.
* 사용 중인 플랫폼에 맞는 [TensorFlow 설치 안내서](https://www.tensorflow.org/install/pip) 또는 [PyTorch 설치 선택기](https://pytorch.org/get-started/locally/) 를 따르세요. CUDA 패키지 버전을 혼합하지 마세요.

## 선택 사항: 언어 모델 추가 기능

Jupyter를 실행하는 위치와 언어 모델을 실행하는 위치는 별개의 선택입니다. Azure 계정이나 구독 또는 모델 API 키 없이도 자신의 컴퓨터에서 핵심 과정을 진행할 수 있습니다. 강의와 함께 언어 모델을 사용해 보고 싶다면 다음 두 가지 선택적 추가 기능을 이용할 수 있습니다: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) 은 컴퓨터에서 모델을 실행하며, [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) 는 자신의 Azure 구독에 배포한 모델을 사용하므로 비용이 발생할 수 있습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->