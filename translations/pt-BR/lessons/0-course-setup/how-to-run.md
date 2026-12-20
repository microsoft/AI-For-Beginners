# Como executar o código

Este currículo contém muitos exemplos executáveis e laboratórios que você provavelmente vai querer executar. Para isso, é necessário executar código Python nos Jupyter Notebooks fornecidos como parte deste currículo. Há várias opções para executar o código:

## Executar localmente no computador

Para executar o código localmente no computador, é necessário ter uma instalação do Python. Uma opção recomendada é instalar o **[miniconda](https://conda.io/en/latest/miniconda.html)** — é uma instalação relativamente leve que oferece suporte ao `conda` gerenciador de pacotes para diferentes ambientes virtuais do **Python**.

Depois de instalar o miniconda, clone o repositório e crie um ambiente virtual para este curso:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

O curso usa TensorFlow 2.21 com NumPy 1.26, SciPy 1.13 e pandas 2.2.2. O `environment.yml` arquivo fixa o Python 3.12, enquanto o ambiente do Binder usa a versão 3.11. Se você criar seu próprio ambiente, use o Python 3.11 ou 3.12 para que todo o conjunto de pacotes fixados possa ser instalado em conjunto.

Algumas aulas foram preparadas para outras versões do TensorFlow ou do PyTorch, e algumas delas indicam isso no README ou no notebook. Leia essas observações antes de instalar pacotes adicionais. Se uma aula precisar de versões diferentes, crie um ambiente separado para ela em vez de atualizar os pacotes em `ai4beg`.

> **Observação para Windows**: Se a criação do ambiente falhar durante a instalação de `gdk-pixbuf` com um `UnicodeDecodeError` que mencione o `gbk` codec, ative o modo UTF-8 do Python no terminal e tente novamente. Use a sintaxe correspondente ao terminal que você está usando:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Prompt de Comando (`cmd.exe`) ou Prompt do Anaconda:**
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
> Se uma tentativa malsucedida deixou o ambiente `ai4beg` no sistema, desative-o e remova-o antes de tentar novamente. Se um ambiente estiver ativo, use `conda deactivate` primeiro:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Usar o Visual Studio Code com a extensão Python

Abra o currículo no [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) com a [extensão Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) e a [extensão Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Abra um notebook e use **Selecionar Kernel** no canto superior direito para escolher o
seu ambiente. Um kernel é o processo Python que executa as `ai4beg` células do notebook. Selecionar o kernel correto disponibiliza os pacotes instalados.
Consulte o
guia de notebooks do VS Code [se o ambiente não aparecer.](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) Observação

> **Se o VS Code sugerir que você reabra o repositório em um contêiner, recuse para usar a instalação local do Python.**: Usar o Jupyter no navegador 

### Você também pode usar o Jupyter Notebook ou o JupyterLab em um navegador no seu próprio computador.

Ambos oferecem um ambiente interativo para editar e executar células de notebooks.
Para iniciar o Jupyter localmente, ative o ambiente com

, acesse o diretório do curso e execute: `conda activate ai4beg`ou

```bash
jupyter notebook
```
Em seguida, você pode acessar qualquer um dos
```bash
jupyter lab
```
arquivos, abri-los e começar a trabalhar. `.ipynb` Execute as células de cima para baixo em um kernel novo ao verificar um exemplo. Resultados antigos não indicam se o código atual funciona. Revise o código antes de executá-lo e não abra notebooks ou modelos baixados de fontes em que você não confia.

Para colaboradores

> **Para testar notebooks e registrar os resultados, consulte o**: guia de execução de notebooks [Executar em um contêiner](../../etc/notebook-tests/README.md).

### Uma alternativa à instalação do Python é executar o código em um contêiner. Como nosso repositório inclui uma pasta especial

que contém instruções para criar um contêiner para este repositório, o VS Code oferece a opção de reabrir o código em um contêiner. Isso exige a instalação do Docker e também é mais complexo, por isso recomendamos essa opção a usuários mais experientes. `.devcontainer` Executar na nuvem

## Se não quiser instalar o Python localmente e tiver acesso a alguns recursos de nuvem, uma boa alternativa é executar o código na nuvem. Há várias maneiras de fazer isso:

Usar

* GitHub Codespaces **[que é um ambiente virtual criado para você no GitHub, acessível por meio de uma interface do VS Code no navegador. Se você tiver acesso ao Codespaces, basta clicar no botão](https://github.com/features/codespaces)**, Código **no repositório, iniciar um codespace e começar a trabalhar rapidamente.** Usar
* Binder **[O](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [oferece recursos computacionais gratuitos na nuvem para que pessoas como você testem código no GitHub. Há um botão na página inicial para abrir o repositório no Binder. Isso deve levar você rapidamente ao site do Binder, que criará um contêiner nos bastidores e iniciará uma interface web do Jupyter para você.](https://mybinder.org) Observação

> **O Binder bloqueia o acesso a alguns recursos da web, então notebooks que baixam modelos ou conjuntos de dados podem não funcionar nele. Em vez de tentar contornar as restrições, use um ambiente local compatível ou um serviço de nuvem ao qual você tenha acesso. O Binder também tem recursos computacionais limitados, então o treinamento pode ser lento nas aulas posteriores.**: Executar na nuvem com GPU

## Algumas aulas posteriores deste currículo se beneficiariam bastante do suporte a GPU. O treinamento de modelos, por exemplo, pode ser muito lento sem ela. Há algumas opções que você pode seguir, especialmente se tiver acesso à nuvem por meio do

Azure for Students [, ou por meio da sua instituição:](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)Criar uma

* Máquina Virtual de Ciência de Dados [e conectar-se a ela pelo Jupyter. Você poderá então clonar o repositório diretamente na máquina e começar a aprender. As VMs da série NC têm suporte a GPU.](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) Observação

> **Algumas assinaturas, incluindo o Azure for Students, não oferecem suporte a GPU por padrão. Talvez seja necessário solicitar núcleos de GPU adicionais por meio de uma solicitação ao suporte técnico.**: Criar um

* workspace do Azure Machine Learning [e usar o recurso Notebook nele.](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) Este vídeo [mostra como clonar um repositório em um notebook do Azure ML e começar a usá-lo.](https://azure-for-academics.github.io/quickstart/azureml-papers/) Você também pode usar o Google Colab, que oferece algum suporte gratuito a GPU, e carregar seus Jupyter Notebooks nele para executá-los um por um.

Antes de contar com uma GPU

**A disponibilidade de GPU depende do seu hardware, das cotas do serviço e da sua assinatura. Confira os preços e interrompa a computação na nuvem quando terminar.**

* O TensorFlow 2.11 e versões posteriores não podem usar uma GPU CUDA no Windows nativo. Use WSL2 ou Linux, ou execute na CPU.
* Siga o
* guia de instalação do TensorFlow [ou o](https://www.tensorflow.org/install/pip) seletor de instalação do PyTorch [para sua plataforma. Não misture versões de pacotes CUDA.](https://pytorch.org/get-started/locally/) Opcional: complementos para modelos de linguagem

## O local em que o Jupyter é executado e o local em que um modelo de linguagem é executado são escolhas independentes. Você pode acompanhar o curso principal no seu próprio computador, sem uma conta do Azure, uma assinatura ou uma chave de API de modelo. Se quiser experimentar um modelo de linguagem junto com as aulas, há dois complementos opcionais disponíveis:

Foundry Local [executa um modelo no seu computador, e o](../X-Extras/X2-FoundryLocal/README.md) Microsoft Foundry [usa uma implantação de modelo na sua própria assinatura do Azure, o que pode gerar custos.](../X-Extras/X3-Foundry/README.md) ע

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->