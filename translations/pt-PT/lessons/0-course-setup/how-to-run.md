# Como executar o código

Este currículo contém muitos exemplos executáveis e laboratórios que poderá querer executar. Para isso, precisa de conseguir executar código Python nos Jupyter Notebooks fornecidos como parte deste currículo. Existem várias opções para executar o código:

## Executar localmente no seu computador

Para executar o código localmente no seu computador, é necessária uma instalação de Python. Uma recomendação é instalar o **[miniconda](https://conda.io/en/latest/miniconda.html)** — trata-se de uma instalação relativamente leve que suporta o `conda` gestor de pacotes para diferentes ambientes virtuais de **Python**.

Depois de instalar o miniconda, clone o repositório e crie um ambiente virtual para utilizar neste curso:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

O curso utiliza TensorFlow 2.21 com NumPy 1.26, SciPy 1.13 e pandas 2.2.2. O `environment.yml` ficheiro fixa o Python 3.12, e o ambiente Binder utiliza a versão 3.11. Se criar o seu próprio ambiente, utilize Python 3.11 ou 3.12 para que todo o conjunto de pacotes fixados possa ser instalado em conjunto.

Algumas aulas foram criadas para outras versões do TensorFlow ou do PyTorch, e algumas indicam-no no respetivo README ou notebook. Leia essas notas antes de instalar pacotes adicionais. Se uma aula precisar de versões diferentes, crie um ambiente separado para ela em vez de atualizar os pacotes em `ai4beg`.

> **Nota para Windows**: Se a criação do ambiente falhar durante a instalação de `gdk-pixbuf` com um `UnicodeDecodeError` que mencione o `gbk` codec, ative o modo UTF-8 do Python no terminal e tente novamente. Utilize a sintaxe correspondente ao terminal que está a utilizar:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Linha de Comandos (`cmd.exe`) ou Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, incluindo Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Se uma tentativa falhada tiver deixado o ambiente `ai4beg` criado, desative-o e remova-o antes de tentar novamente. Utilize primeiro `conda deactivate` se houver um ambiente ativo:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Utilizar o Visual Studio Code com a extensão Python

Abra o currículo no [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) com a [extensão Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) e a [extensão Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Abra um notebook e utilize a opção **Selecionar kernel** no canto superior direito para escolher o
seu `ai4beg` ambiente. Um kernel é o processo Python que executa as
células do notebook; ao selecionar o correto, os pacotes instalados ficam disponíveis.
Consulte o [guia de notebooks do VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) se o ambiente não aparecer.

> **Nota**: Se o VS Code lhe sugerir que volte a abrir o repositório num contentor, recuse para utilizar a instalação local do Python. 

### Utilizar o Jupyter no browser

Também pode utilizar o Jupyter Notebook ou o JupyterLab num browser no seu próprio computador.
Ambos proporcionam um ambiente interativo para editar e executar células de notebooks.

Para iniciar o Jupyter localmente, ative o seu ambiente com `conda activate ai4beg`, aceda ao diretório do curso e execute:

```bash
jupyter notebook
```
ou
```bash
jupyter lab
```
Pode então navegar para qualquer um dos ficheiros `.ipynb` , abri-los e começar a trabalhar.

Ao verificar um exemplo, execute as células pela ordem, de cima para baixo, num kernel novo. Os resultados antigos não mostram se o código atual funciona. Reveja o código antes de o executar e não abra notebooks nem modelos transferidos de fontes em que não confie.

> **Para os colaboradores**: que pretendam testar notebooks e registar os resultados, consulte o [guia de execução de notebooks](../../etc/notebook-tests/README.md).

### Executar num contentor

Uma alternativa à instalação do Python é executar o código num contentor. Como o nosso repositório inclui uma pasta especial `.devcontainer` que indica como criar um contentor para este repositório, o VS Code oferece a possibilidade de voltar a abrir o código num contentor. Isto requer a instalação do Docker e também é mais complexo, pelo que recomendamos esta opção a utilizadores mais experientes.

## Executar na cloud

Se não quiser instalar o Python localmente e tiver acesso a alguns recursos na cloud, uma boa alternativa é executar o código na cloud. Existem várias formas de o fazer:

* Utilizar o **[GitHub Codespaces](https://github.com/features/codespaces)**, que é um ambiente virtual criado para si no GitHub, acessível através de uma interface do VS Code no browser. Se tiver acesso ao Codespaces, basta clicar no botão **Código** no repositório, iniciar um codespace e começar a trabalhar num instante.
* Utilizar o **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [O Binder](https://mybinder.org) disponibiliza recursos de computação gratuitos na cloud para que pessoas como si possam testar código no GitHub. Na página inicial existe um botão para abrir o repositório no Binder — este deverá levá-lo rapidamente ao site do Binder, que criará um contentor e iniciará uma interface Web do Jupyter sem complicações.

> **Nota**: O Binder bloqueia o acesso a alguns recursos Web, pelo que os notebooks que transferem modelos ou conjuntos de dados poderão não funcionar. Utilize um ambiente local compatível ou um serviço cloud a que tenha acesso, em vez de tentar contornar as restrições. O Binder também tem recursos de computação limitados, pelo que a formação poderá ser lenta nas aulas mais avançadas.

## Executar na cloud com GPU

Algumas das aulas mais avançadas deste currículo beneficiariam muito do suporte de GPU. Por exemplo, caso contrário, a formação de modelos pode ser extremamente lenta. Existem algumas opções que pode seguir, especialmente se tiver acesso à cloud através do [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), ou através da sua instituição:

* Crie uma [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) e ligue-se a ela através do Jupyter. Pode então clonar o repositório diretamente para a máquina e começar a aprender. As VMs da série NC têm suporte de GPU.

> **Nota**: Algumas subscrições, incluindo o Azure for Students, não incluem suporte de GPU por predefinição. Poderá ter de pedir núcleos de GPU adicionais através de um pedido de suporte técnico.

* Crie um [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) e utilize a funcionalidade Notebook aí. [Este vídeo](https://azure-for-academics.github.io/quickstart/azureml-papers/) mostra como clonar um repositório para um notebook do Azure ML e começar a utilizá-lo.

Também pode utilizar o Google Colab, que inclui algum suporte de GPU gratuito, e carregar para lá Jupyter Notebooks para os executar um a um.

**Antes de depender de uma GPU**

* A disponibilidade de GPU depende do seu hardware, das quotas do serviço e da sua subscrição. Verifique os preços e pare a computação na cloud quando terminar.
* O TensorFlow 2.11 e versões posteriores não conseguem utilizar uma GPU CUDA no Windows nativo. Utilize WSL2 ou Linux, ou execute na CPU.
* Consulte o [guia de instalação do TensorFlow](https://www.tensorflow.org/install/pip) ou o [seletor de instalação do PyTorch](https://pytorch.org/get-started/locally/) para a sua plataforma. Não misture versões de pacotes CUDA.

## Opcional: extras de modelos de linguagem

O local onde o Jupyter é executado e o local onde é executado um modelo de linguagem são escolhas independentes. Pode seguir o curso principal no seu próprio computador sem uma conta ou subscrição do Azure, nem uma chave de API de modelo. Se quiser experimentar um modelo de linguagem juntamente com as aulas, existem dois extras opcionais: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) executa um modelo no seu computador, e o [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) utiliza uma implementação de modelo na sua própria subscrição do Azure, o que poderá implicar custos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->