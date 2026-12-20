# Utilizar o Microsoft Foundry na cloud (Extra opcional)

> **Validado em tempo real com um projeto do Foundry e uma implementação GlobalStandard gpt-5.4-mini, em 2026-12-11**, apenas com uma implementação nativa. **Não validado em tempo real:** ligações de projeto, outros modelos, Foundry User como única função, limites HTTP 429, argumentos de ferramentas malformados e qualquer sistema que não seja Windows com Python 3.13 (consulte [O que testámos e o que não testámos](#what-we-tested-and-what-we-did-not)).
>
> **Este extra requer uma subscrição do Azure e pode ter custos** (consulte [Custos](#cost)). Se não tiver uma subscrição, comece pelo [Foundry Local](../X2-FoundryLocal/README.md), que executa um modelo no seu próprio computador, sem precisar de uma conta.

Boas-vindas! Na maior parte do curso, o código é executado no seu próprio computador. Este extra opcional mostra o que muda quando o modelo é executado na **cloud**, dentro de um **projeto do Microsoft Foundry** que lhe pertence ou pertence ao seu formador. Enviará um primeiro pedido, aprenderá como os modelos acedem a um projeto, criará e chamará um pequeno **agente de pedidos**, e, em seguida, executará as mesmas 20 perguntas de rotulagem através de duas abordagens do **Microsoft Agent Framework**, para poder comparar as abordagens com uma única grelha de avaliação fixa.

Nenhuma das outras lições depende desta, por isso pode ignorá-la agora e voltar quando quiser.

| Parte | Ficheiro | O que vai fazer |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Consultar o modelo associado ao nome da implementação e, em seguida, enviar um pedido curto e fictício |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Aprender as duas formas de um modelo aceder a um projeto e listar o que o seu projeto tem (só de leitura) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Criar um agente de pedidos com versão e um nome descartável, chamá-lo e eliminá-lo |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Executar as mesmas perguntas e a mesma grelha de avaliação através de duas abordagens do Agent Framework e compará-las |
| 5 (opcional) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Executar as mesmas perguntas com e sem uma pequena **competência do agente**, de texto simples e ver quando o modelo a carrega |

## O que vai aprender

* O que são um projeto do Foundry, um ponto final de projeto e uma implementação de modelo
* Como iniciar sessão com o Microsoft Entra ID em vez de uma chave de API e de que função precisa
* Como enviar um pedido à Responses API com o SDK do Azure AI Projects e como verificar qual é realmente o modelo associado a um nome de implementação
* A diferença entre uma implementação nativa e uma ligação de projeto a um modelo noutro recurso
* Como criar, chamar e eliminar um agente de pedidos com versão
* Em que difere um agente pertencente à aplicação de um agente gerido pelo serviço, usando a mesma tarefa e a mesma grelha de avaliação
* Como avaliar respostas com uma grelha de avaliação fixa, indicar o denominador e rever manualmente um erro
* O que é uma competência de agente, como chega ao modelo passo a passo e como a rever antes de confiar nela (parte opcional 5)
* Quanto podem custar um primeiro pedido, uma execução de agente e uma lição completa, antes de os executar

## O que é o Microsoft Foundry?

**O Microsoft Foundry** é a plataforma de cloud da Microsoft para criar aplicações e agentes de IA. Organiza o seu trabalho num **projeto**. Um projeto contém as suas **implementações de modelos**, os seus agentes e as ligações a outros recursos, e tem um endereço Web, o **ponto final do projeto**. O seu código inicia sessão com o **Microsoft Entra ID**, o serviço de início de sessão que protege a sua conta do Azure, e o serviço determina o que a sua conta pode fazer através de uma **função**.

Alguns termos utilizados neste extra:

| Termo | O que significa aqui |
|---|---|
| Projeto do Foundry | um espaço de trabalho na sua subscrição do Azure que contém as suas implementações, os seus agentes e as suas ligações |
| ponto final do projeto | o endereço Web do seu projeto, no formato `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Não é um segredo, mas não o publique |
| implementação de modelo | uma cópia identificada de um modelo que o seu projeto pode chamar. Quem a cria escolhe o nome, por isso o nome de uma implementação é uma alcunha, não uma prova da identidade do modelo |
| Responses API | o formato de pedido que os scripts utilizam para enviar um pedido e obter uma resposta. Num ponto final de projeto, é compatível com a OpenAI Responses API |
| Microsoft Entra ID | o serviço de início de sessão da Microsoft. Inicia sessão uma vez com o `az login`, e os scripts reutilizam essa sessão. Não é utilizada nenhuma chave de API |
| função | um conjunto de permissões no Azure. A função com o menor privilégio para este extra é **Foundry User** (consulte [A função de que precisa](#the-role-you-need-foundry-user)) |
| token | um pequeno trecho de texto, aproximadamente uma palavra curta ou parte de uma palavra. Os modelos leem e escrevem tokens, e o serviço cobra normalmente por token |
| agente de pedidos | um modelo, instruções e ferramentas opcionais guardados no seu projeto com um nome e um número de versão |
| ferramenta | uma função comum que o modelo pode *pedir* ao seu código para executar. Neste caso, é uma consulta só de leitura a uma lição do curso |
| Microsoft Agent Framework | a biblioteca de código aberto da Microsoft para criar agentes em Python e .NET. Este extra utiliza o respetivo pacote Python |

O nome Foundry foi alterado ao longo do tempo. As páginas e capturas de ecrã mais antigas podem indicar *Azure AI Foundry* ou *Azure AI Studio*, e as funções também mudaram de nome. O portal do Foundry tem uma opção **Novo Foundry** Ative-a, pois os passos abaixo referem-se ao novo portal.

## Foundry Local ou um projeto do Foundry alojado?

Ambas as abordagens utilizam a palavra *Foundry*, , mas referem-se a coisas diferentes. O Foundry Local executa um modelo no seu computador. Um projeto do Foundry alojado executa-o na cloud.

| | Foundry Local ([o outro extra](../X2-FoundryLocal/README.md)) | Projeto do Foundry alojado (este extra) |
|---|---|---|
| Onde o modelo é executado | no seu próprio computador | na cloud, na região do Azure da sua implementação |
| O que precisa | nenhuma conta, chave ou pagamento | uma subscrição do Azure, um projeto do Foundry, uma implementação de modelo e uma função |
| Custo | nenhum custo do serviço. Utiliza o processador e o disco do seu computador | normalmente cobrado por token, pelo que cada execução tem um custo |
| Início de sessão | nenhum | Microsoft Entra ID (`az login`) |
| Qual é o modelo | o modelo que escolher e transferir | o modelo associado ao nome da sua implementação. Um nome não identifica o modelo, por isso o script 01 consulta essa informação |
| Para onde vai o seu texto | os pedidos e as respostas são processados no seu computador | os seus pedidos são enviados para o serviço. Utilize apenas dados fictícios ou dados para os quais tenha consentimento |
| Quem mantém o modelo disponível | o utilizador, como ficheiro no seu disco | o serviço e o proprietário da implementação. Os modelos são retirados de serviço segundo um calendário publicado |
| O que pode correr mal | uma transferência grande, um computador lento | problemas de início de sessão ou de função, limites de quota (HTTP 429), uma implementação em falta ou retirada de serviço, uma fatura inesperada |
| Adequado para | aprender sem uma conta | um projeto partilhado de turma, agentes que um serviço guarda por si e praticar os hábitos necessários em projetos reais |

Se ainda não conhece nada disto, comece pelo extra do [Foundry Local](../X2-FoundryLocal/README.md) . É o primeiro degrau: não precisa de uma subscrição e ensina os conceitos de avaliação que este extra reutiliza.

Também é possível chamar diretamente um modelo alojado através do endereço do recurso do Azure que o contém, sem utilizar um projeto. Esta abordagem não dispõe de agentes, avaliações nem ferramentas da plataforma Foundry, por isso este extra não a utiliza e não a testámos.

## Quem é responsável pelo quê?

O script 01 é o caso mais simples: o seu código envia um pedido diretamente para uma implementação no seu projeto, e nada é guardado além da resposta (consulte [Custos](#cost)). Os scripts 03 e 04 acrescentam *agentes*, e a palavra *agente* pode ter dois significados diferentes. Leia esta tabela antes de executar o script 04:

| | Abordagem 1: propriedade da aplicação (`Agent` + `FoundryChatClient`) | Abordagem 2: gerida pelo serviço (`FoundryAgent`) |
|---|---|---|
| O que é | um `Agent` objeto que existe no processo Python e chama a sua implementação | um cliente de um agente guardado no seu projeto e associado a um nome e a um número de versão |
| Quem é responsável pelas instruções e pela grelha de avaliação | o seu script | a versão do agente guardada (o script 04 cria uma versão descartável com o mesmo texto) |
| Quem declara a ferramenta | o seu script | a versão do agente guardada |
| Quem executa a função | o seu script | o seu script. O serviço nunca a executa `lookup_lesson`; pede ao seu código que a execute |
| Qual é o modelo | a implementação indicada em `FOUNDRY_MODEL_DEPLOYMENT` | o modelo (ou a ligação) guardada na versão do agente. O Agent Framework não recebe nenhuma definição de modelo nesta abordagem |
| O que é guardado no seu projeto | respostas, conservadas durante 30 dias por predefinição | o agente e as respetivas versões, além das respostas |
| O que tem de limpar | nada do que tenha criado manualmente | o agente descartável. Os scripts eliminam-no num bloco `finally` de código |
| O que paga | tokens do modelo | tokens do modelo (uma execução de agente é cobrada com base nas chamadas ao modelo e em quaisquer ferramentas; este extra não utiliza ferramentas do lado do serviço) |

* **Cada pergunta começa de novo** em ambas as abordagens. Dentro de cada pergunta, o pedido de seguimento após uma chamada de ferramenta refere-se à resposta anterior pelo respetivo ID: ambas as abordagens enviam `previous_response_id` para esse pedido de seguimento. A nossa execução em tempo real confirmou que um serviço real aceita este pedido de seguimento no script 03 e nas duas abordagens do script 04.
* Um agente `Agent` no seu processo Python **não é** um agente alojado no Foundry. A implementação de um agente alojado e a criação de sistemas com vários agentes estão fora do âmbito deste extra.
* Os scripts não utilizam a antiga API Assistants (threads e execuções) nem funcionalidades disponíveis apenas em versões de pré-visualização.

## Antes de começar

Numa turma, normalmente é o formador que prepara o projeto, a implementação e a função. Se trabalhar sozinho, o [guia de início rápido da Microsoft para configurar recursos do Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) explica como fazê-lo.

| O que precisa | Detalhes |
|---|---|
| Uma subscrição do Azure | sua, da sua escola ou do seu formador. Este extra pode ter custos, por isso leia primeiro [Custos](#cost) as informações sobre custos |
| Um projeto do Foundry | criado no portal do Foundry, em [ai.azure.com](https://ai.azure.com) com a opção **Novo Foundry** ativada. Precisa do ponto final do projeto |
| Uma implementação de modelo nesse projeto | uma implementação de um modelo compatível com a Responses API e com chamadas a ferramentas, numa região onde tenha quota. Este extra não recomenda nenhum modelo: pergunte ao formador que implementação deve utilizar. A implementação deverá continuar disponível durante, pelo menos, seis meses após a aula, por isso verifique a data de retirada de serviço |
| Início de sessão com o Microsoft Entra | a CLI do Azure, com sessão iniciada com `az login` ([instalá-la](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Uma função | **Foundry User** no seu projeto ou recurso do Foundry (consulte abaixo) |
| Python | 3.11 a 3.14. Os scripts param e apresentam uma mensagem se a versão estiver fora deste intervalo. Na nossa execução em tempo real, utilizámos o Python 3.13.14 no Windows. Os nossos testes sem ligação passam no Windows com Python 3.11, 3.12, 3.13 e 3.14 |
| Espaço em disco | cerca de 110 MB para os pacotes Python |
| Tempo | medido uma vez no Windows, não é uma garantia: o script 01 demorou cerca de 10 segundos e o script 03 cerca de 24 (a criação do agente demorou cerca de 11 desses segundos), o script 04 com `--limit 5` cerca de 36 segundos e o script 04 completo cerca de 78. O início de sessão pode acrescentar cerca de um segundo, enquanto a biblioteca de início de sessão tenta outras fontes de credenciais antes de utilizar a sua `az login` sessão. O primeiro arranque de cada script pode demorar mais tempo, porque o Python carrega pacotes grandes (entre 30 e 60 segundos em algumas das nossas execuções sem ligação, num computador Windows ocupado) |

Se ainda não configurou o Python para o curso, comece por [Como executar o código](../../0-course-setup/how-to-run.md).

### A função necessária: Foundry User

**Foundry User** é a função com menos privilégios que a Microsoft Learn recomenda para quem cria e testa agentes e utiliza modelos implementados. Peça esta função, não a função Owner nem Contributor. **Não verificámos se Foundry User é suficiente (NÃO VERIFICADO):** a conta que utilizámos na nossa execução em tempo real também tinha funções mais abrangentes, pelo que a execução não demonstra o que é possível fazer apenas com Foundry User.

* **Nome:** Foundry User chamava-se **Azure AI User** até a Microsoft mudar o nome das funções do Foundry. As permissões não foram alteradas. As páginas mais antigas e alguns locais do portal podem continuar a apresentar o nome antigo enquanto a alteração é implementada.
* **Âmbito:** A página da Microsoft sobre a função indica que deve ser atribuída ao **recurso do Foundry**, e a descrição geral do SDK indica que deve ser atribuída ao **projeto do Foundry**. Peça a função no projeto e, se a autenticação ou as chamadas continuarem a falhar, peça-a no recurso. Não verificámos qual dos âmbitos é suficiente para todas as chamadas deste material complementar.
* **O que não pode fazer:** criar projetos ou contas, gerir implementações de modelos ou publicar agentes. Este material complementar não precisa de nada disso.
* **As consultas só de leitura:** os scripts 01 e 04 leem os detalhes da sua implementação, e a parte 2 apresenta as implementações e ligações. Estas consultas funcionaram na nossa execução em tempo real, mas a conta tinha funções mais abrangentes, pelo que não verificámos se apenas a função Foundry User permite lê-las. Se uma consulta for recusada, o script indica que a identidade do modelo é `UNVERIFIED` e prossegue com a implementação que indicou. Nunca muda para outra.
* **Quem a atribui:** o proprietário do projeto ou do recurso. No portal do Foundry, um proprietário abre **Gerir**, depois **Detalhes do projeto**, depois **Utilizadores**, depois **Adicionar utilizador**.
* **Nos scripts:** A documentação do Microsoft Learn recomenda usar o ID de definição de uma função em vez do respetivo nome enquanto a alteração de nome é implementada. Este material complementar não atribui funções no código, pelo que não precisa de nenhum dos dois.

Os scripts nunca usam uma chave de API. As chaves ignoram as verificações de funções, por isso usamos apenas o Microsoft Entra ID. A [página da função](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) contém os detalhes.

### Região e quota

Uma implementação reside numa região do Azure e nem todos os modelos estão disponíveis em todas as regiões. Cada implementação consome uma **quota**: um limite definido por subscrição, região e modelo, medido em tokens por minuto. Se muitos formandos partilharem uma implementação, ou se executar o script 04 várias vezes seguidas, o serviço poderá responder com **HTTP 429** (demasiados pedidos). O script indica então «Limite de taxa ou quota (HTTP 429)». Aguarde um minuto e volte a executá-lo, ou peça mais quota ao formador. Para uma execução mais pequena, use `python 04_agent_framework.py --limit 5`. A consulta da quota poderá exigir outra função, por isso peça ajuda ao formador.

Leia mais nas páginas da Microsoft sobre [quotas](https://learn.microsoft.com/azure/foundry/how-to/quota) e [disponibilidade por região](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Custos

> **A execução destes scripts não é gratuita.** Medimos uma vez o número de pedidos e de tokens, numa execução em tempo real, mas não indicamos preços nem podemos dizer quanto custou em dinheiro. Use esta secção para fazer uma estimativa antes de executar qualquer coisa.

* Os tipos de implementação padrão são faturados **por token**: os tokens na sua instrução mais os tokens na resposta. Um tipo de implementação *aprovisionado* é faturado pela capacidade reservada à hora, quer processe pedidos ou não. O script 01 apresenta o tipo da sua implementação.
* Uma execução de agente é faturada pelas chamadas ao modelo, além de quaisquer ferramentas executadas pelo serviço. Este material complementar não usa nenhuma ferramenta do lado do serviço.
* Não indicamos preços, porque dependem do modelo, da região e do tipo de implementação. Use o [guia para estimar os custos](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) com a sua própria tabela de preços.

| Script | Pedidos enviados (pelo menos) | Dos quais, chamadas ao modelo (pelo menos) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| a lista da parte 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (todas as 20 perguntas) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (todas as 20 perguntas) | 41 | 40 |

*Pedidos* incluem as consultas só de leitura e as chamadas para criar e eliminar um agente. *Chamadas ao modelo* são os pedidos de Responses que usam tokens. As contagens são **mínimas**: pressupõem que o modelo chama a ferramenta uma vez, para a pergunta sobre a ferramenta, e nunca numa pergunta de classificação. Se chamar a ferramenta mais vezes, o script envia mais pedidos, até atingir um limite fixo. Na nossa execução em tempo real, o script 04 completo enviou 49 pedidos, 45 dos quais eram chamadas ao modelo, porque, na Rota 2, o modelo chamou a ferramenta numa pergunta de classificação. Para o script 05, o mínimo é uma consulta à implementação mais uma chamada ao modelo por pergunta em cada uma das duas execuções. Sempre que o modelo carrega a competência ou lê um dos respetivos ficheiros, a execução B envia mais uma chamada ao modelo (até mais 3 por pergunta), e cada uma dessas chamadas repete o texto da competência, pelo que os tokens de entrada aumentam. Na nossa única execução em tempo real, `--limit 5` fez 13 chamadas ao modelo (5 na execução A e 8 na execução B), e a execução B leu 6706 tokens de entrada, contra 624 na execução A.

Uma execução completa do script 04 utiliza cerca de 10 000 a 15 000 tokens. Trata-se de uma estimativa aproximada baseada no tamanho das instruções. Na nossa única execução em tempo real, medimos cerca de 12 400 tokens, somando as duas rotas. O script 04 apresenta os totais reais quando termina.

* Os dados de custos podem demorar 8 a 24 horas a aparecer no Azure. Um orçamento no Azure Cost Management envia alertas, mas não interrompe os gastos. Consulte [Gerir custos](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Elimine o que já não precisar (consulte [Passo 9](#step-9-clean-up)).

## Passos

Execute todos os comandos nesta pasta (`lessons/X-Extras/X3-Foundry`), na mesma janela do terminal.

### Passo 1: Criar um ambiente virtual e instalar os pacotes

Um **ambiente virtual** é uma pasta privada de pacotes Python. A utilização de um mantém estes pacotes separados do `ai4beg` ambiente do curso.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ou Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` fixa as versões exatas que testámos. Existem versões mais recentes, que não testámos. Se atualizar, execute primeiro os testes offline (consulte [Executar os testes offline](#run-the-offline-tests)).

### Passo 2: Iniciar sessão

```text
az login
```

É aberta uma janela do browser. Escolha a conta que tem a função **Foundry User** Se pertencer a vários inquilinos (organizações), adicione `--tenant <your-tenant-id>` para escolher o correto.

Os scripts usam `DefaultAzureCredential`, que procura uma sessão iniciada no seu computador, incluindo a sua sessão `az login` . Tenta várias fontes por ordem, sendo a primeira um conjunto de `AZURE_` variáveis de ambiente. Se tiver definido essas variáveis para outro trabalho, poderá iniciar sessão com essa identidade. Se um erro de permissões o surpreender, remova essas variáveis deste terminal e execute `az account show` para ver que conta `az login` está a ser usada.

### Passo 3: Definir duas variáveis de ambiente

Uma **variável de ambiente** é uma definição com um nome que o terminal transmite aos programas que inicia a partir dele. Os scripts leem as respetivas definições destas duas variáveis:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS ou Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Substitua cada marcador de posição, incluindo os parênteses angulares.

* **`FOUNDRY_PROJECT_ENDPOINT`:** abra [ai.azure.com](https://ai.azure.com) com o botão **Novo Foundry** ativado, selecione o projeto e copie o ponto final do projeto na página de boas-vindas do projeto. Algumas páginas chamam a essa página *Início* ou *Descrição geral*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** o *nome* da implementação, não o nome do modelo. Procure em **Criar**, e depois em **Modelos** (algumas páginas indicam **Criar**, e depois **Implementações**). Os nomes dos menus podem mudar, por isso, se não conseguir encontrar essa opção, peça ajuda ao formador.

Estas são as únicas duas definições que os scripts leem. A biblioteca de autenticação também lê as suas próprias `AZURE_` variáveis (consulte o Passo 2). Os scripts não leem nenhum ficheiro `.env` , e nenhuma das definições tem um valor predefinido. É intencional: um script nunca pode usar um modelo que não tenha escolhido. Se faltar uma definição, o script para e informa-o. Não coloque chaves nestas variáveis nem as inclua no controlo de versões. Tem de as definir novamente em cada nova janela do terminal.

### Passo 4: Enviar a sua primeira resposta

```text
python 01_first_response.py
```

O script faz duas coisas:

1. Faz uma **consulta à** sua implementação (só de leitura) e apresenta o que o projeto indica estar associado a esse nome: o publicador, o modelo, a respetiva versão, o tipo de implementação e as capacidades. O nome de uma implementação é apenas uma alcunha, por isso leia este relatório antes de confiar numa resposta. O relatório não mostra a cloud, a região nem a política de atualização: verifique esses dados no portal e consulte a [data de descontinuação](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Envia uma instrução curta, inventada: («Explique o que é um perceptrão numa frase.») com `responses.create`, e apresenta a resposta, o nome que o serviço indica na `Model:` linha (na nossa execução em tempo real, era o nome da implementação; por isso, leia o relatório da implementação acima para saber qual é o modelo real), a latência e as contagens de tokens. A latência inclui o primeiro início de sessão.

Custo: 2 pedidos, 1 chamada ao modelo. Se a consulta for recusada, o script indica que a identidade do modelo é **NÃO VERIFICADA** e envia a instrução para a implementação que indicou. Nunca tenta outra implementação.

### Passo 5: Ler sobre as ligações a modelos (opcional)

Abra [`02_model_connections.md`](02_model_connections.md). A parte A é um guia para um formador que configura uma ligação. A parte B é um exercício só de leitura para formandos: copie um pequeno script para `list_models.py` e execute-o para listar as implementações e ligações do seu projeto (apenas nomes, modelos e tipos; nunca endereços ou chaves).

```text
python list_models.py
```

Custo: 2 pedidos, nenhuma chamada ao modelo.

### Passo 6: Criar, chamar e eliminar um agente de prompt

```text
python 03_prompt_agent.py
```

O script cria um agente de prompt com um nome exclusivo e descartável (`ai4beg-disposable-` seguido de 12 carateres aleatórios), lê novamente a versão armazenada para mostrar que modelo (ou ligação) utiliza, faz-lhe uma pergunta de classificação e uma pergunta sobre uma ferramenta e, em seguida, elimina o agente num bloco `finally` , para que a limpeza seja executada mesmo que algo falhe. Custo: 6 pedidos, 3 chamadas ao modelo. Na nossa execução em tempo real, a criação do agente demorou cerca de 11 segundos, por isso não pare o script enquanto está à espera.

### Passo 7: Comparar as duas rotas do Agent Framework

Experimente primeiro uma execução pequena e, depois, a execução completa:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` faz apenas as primeiras N das 20 perguntas. Ambas as rotas recebem as mesmas perguntas, as mesmas instruções e o mesmo sistema de avaliação, pelo que qualquer diferença se deve a quem controla o agente (consulte [Quem controla o quê?](#who-owns-what)). A Rota 2 cria um agente descartável, fixado pelo nome e pela versão, e elimina-o no final. Se o modelo ou a ligação que indicou não estiver disponível, ou se ocorrer qualquer outro erro, o script para e apresenta uma mensagem clara. Não recorre a outro modelo.

O script também verifica o percurso da ferramenta. A ferramenta, `lookup_lesson`, aceita apenas uma cadeia de carateres com 1 a 60 carateres; os argumentos que não respeitam esse limite nunca são transmitidos à função.

### Passo 8: Executar as mesmas perguntas com e sem uma competência de agente (opcional)

```text
python 05_agent_skill.py --limit 5
```

Uma **competência de agente** é uma pasta com um ficheiro chamado `SKILL.md`: uma breve descrição no início e instruções abaixo. O formato é uma especificação aberta (a especificação Agent Skills, ligada a partir da página do Agent Framework em [Referências](#references)), e o Microsoft Agent Framework lê estas pastas a partir do seu próprio disco. A competência nesta pasta é [`skills/support-triage/`](skills/support-triage/SKILL.md): texto simples com conselhos para desempatar entre as cinco categorias. O script apresenta cada passo:

1. **Descobrir.** O seu código lê a pasta. O modelo recebe apenas o nome e a descrição da competência.
2. **Carregar.** Quando uma pergunta é adequada, o modelo pede a competência pelo nome (através da `load_skill` ferramenta). O seu código devolve o texto de `SKILL.md`. O seu código executa a ferramenta, nunca o serviço.
3. **Ler mais.** O modelo pode pedir um ficheiro adicional da pasta (através da `read_skill_resource` ferramenta).

A execução A usa apenas a grelha de avaliação do curso. A execução B usa a mesma grelha, as mesmas perguntas e o mesmo sistema de avaliação, além da competência. O script apresenta as duas pontuações com os respetivos denominadores, o número de perguntas que levou o modelo a carregar a competência e os pedidos e tokens adicionais gerados pela competência. O modelo pode nunca carregar a competência, e o script informa-o quando isso acontece. **Uma execução com 5 ou 20 perguntas não permite demonstrar que uma competência ajuda**, e uma competência acrescenta tokens e pedidos.

**Nada é armazenado no seu projeto.** A Rota 1 pertence à aplicação, por isso a competência reside no seu processo Python e o script não cria nenhum agente, nenhuma competência nem qualquer outro objeto no projeto. Não há nada para eliminar. Este extra não utiliza a funcionalidade de competências do lado do serviço do Foundry, que a Microsoft Learn descreve como uma pré-visualização; o suporte para competências aqui utilizado está no estável `agent-framework-core` pacote que já instalou, por isso `requirements.txt` não foi alterado.

O script executa a revisão offline abaixo na pasta antes de enviar qualquer pedido e para se a competência não passar na revisão.

#### Rever uma competência antes de a utilizar

Uma competência é texto que um modelo irá seguir, por isso trate-a como código que descarregou. Utilize apenas competências provenientes de fontes em que confia e leia todos os ficheiros. A documentação do Agent Framework dá o mesmo conselho. A lista de verificação que `skill_review.py` é aplicada automaticamente:

* O nome da pasta corresponde ao `name` em `SKILL.md` (letras minúsculas, algarismos e hífenes simples, até 64 caracteres), e o `description` está presente e tem até 1024 caracteres.
* Só aparecem os campos da especificação Agent Skills. `allowed-tools`, que pré-aprova ferramentas, é recusado.
* Apenas `.md` e `.txt` ficheiros, no máximo 10 ficheiros, 8 000 bytes cada e 20 000 bytes no total. Sem scripts, ficheiros ocultos, ligações ou bytes invulgares.
* Sem endereços Web e sem blocos de código. Uma competência apenas de texto não contém nenhum dos dois.
* Sem formulações que tentem sobrepor-se à aplicação, como «ignora as instruções anteriores» ou «revela as tuas instruções».
* Todos os ficheiros que `SKILL.md` são mencionados existem.

Depois **leia** o texto: diz apenas o que a descrição indica? Pede ao modelo que faça, oculte ou envie alguma coisa? Um script não consegue avaliar isso. O script desativa os pedidos de confirmação para as duas ferramentas de competências só de leitura, o que só é aceitável para uma pasta que tenha passado esta revisão. Uma competência com scripts precisaria de manter os pedidos ativos, e este extra não inclui nenhum.

### Passo 9: Limpeza

* Os scripts 03 e 04 eliminam o agente que criam. O script 05 não cria nada no seu projeto. Ainda assim, abra a lista de agentes do seu projeto no portal do Foundry, procure nomes que comecem por `ai4beg-disposable-`e elimine os que ainda existirem. Se não conseguir encontrar a lista, peça ajuda ao formador.
* A Microsoft Learn indica que, por predefinição, os dados das respostas são conservados durante 30 dias, e os scripts não os eliminam. Pode [eliminar uma resposta armazenada através do respetivo ID](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Se criou um grupo de recursos apenas para esta lição, peça ao respetivo proprietário que o elimine, o que removerá tudo o que estiver dentro dele. Faça-o apenas se não existir lá mais nada, porque eliminar um grupo de recursos também elimina as implementações nele contidas.
* Feche a janela do terminal para remover dela as variáveis de ambiente.

## Como ler o resultado

Os scripts 01, 03, 04 e 05 imprimem primeiro uma linha de **validação em tempo real** ; (indica o que foi e não foi executado em tempo real). Depois disso:

* **O relatório da implementação** (do script 01 e o início do script 04) mostra o publicador, o modelo, a versão, o tipo de implementação e as capacidades. Se indicar **NÃO VERIFICADO**, a identidade do modelo não está confirmada: verifique a implementação no portal e anote o que encontrar.
* **`Score: N of M correct; ...`** mostra sempre o denominador. Segue-se uma **tabela de confusão** . Cada linha corresponde à etiqueta esperada e cada coluna ao que o modelo indicou; assim, um valor fora da diagonal representa um erro.
* **`Review one error by hand`** identifica a primeira resposta errada, para que a possa ler (consulte [Exercício de avaliação](#evaluation-exercise)).
* **`Usage`:** no script 03, *chamadas* conta os pedidos ao modelo. No script 04, *perguntas* conta as execuções do agente, incluindo a pergunta à ferramenta, pelo que é mais um do que o número de perguntas etiquetadas. Os tokens abrangem todos os pedidos, incluindo o pedido adicional após uma chamada à ferramenta.
* **`Tool check`** mostra os argumentos enviados pelo modelo, o resultado e uma última linha que indica `The answer contains the lesson path the tool returned: yes` ou `no`. Um `no` pode significar que o modelo nunca chamou a ferramenta ou que ignorou o resultado.
* **`Side by side`** (O script 04) apresenta as duas rotas lado a lado: a pontuação, as respostas que não eram uma etiqueta, a latência média, os tokens e a linha da ferramenta.
* Na Rota 2, o Agent Framework regista um aviso a indicar que as declarações de ferramentas não são enviadas com um pedido ao agente. É esperado: a versão armazenada já declara a ferramenta e o seu código apenas executa a chamada.
* **O script 05** imprime, para cada execução, a pontuação com o respetivo denominador, a utilização e `Model calls counted from the responses`, que é lido das respostas e não estimado. A Execução B acrescenta `The model loaded the skill for N of M questions` e as chamadas à ferramenta de competências, como `load_skill(support-triage)`. Se indicar `The model never called a skill tool`, a competência não teve efeito nessa execução. A tabela lado a lado mostra o custo da competência em chamadas ao modelo e tokens.

## Exercício de avaliação

O script 04 também é uma pequena avaliação. Mede a eficácia de cada rota a etiquetar perguntas e pratica a apresentação honesta dos resultados. As perguntas correspondem ao conjunto fixo de 20 perguntas fictícias em [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), quatro para cada etiqueta: `setup`, `notebook`, `concept`, `ethics` e `other`. É o mesmo ficheiro utilizado no extra do Foundry Local, pelo que poderá comparar os dois mais tarde.

1. **Faça primeiro uma previsão.** Antes de executar o script 04, anote quantas das 20 perguntas espera que cada rota acerte e qual etiqueta espera que seja confundida com maior frequência.
2. **Execute-o.** Execute `python 04_agent_framework.py --limit 5`, e depois a execução completa.
3. **Leia os critérios de avaliação.** A pontuação é calculada com Python simples, sem recorrer a um modelo. A resposta do modelo é convertida em minúsculas, mantém-se a primeira palavra (apenas letras)e compara-se com a **etiqueta de referência**, , a resposta que decidimos ser correta antes de qualquer modelo ver a pergunta. Se a palavra não for uma das cinco etiquetas ou se a resposta estiver vazia, é contabilizada como `invalid`. Se for outra etiqueta, é uma resposta errada.
4. **Indique o denominador.** Apresente «N em 20», nunca uma percentagem isolada. Se utilizou `--limit`, N é inferior.
5. **Leia a tabela de confusão.** Procure o maior valor fora da diagonal.
6. **Analise manualmente um erro.** O script 04 imprime a primeira resposta errada de cada rota, caso exista. Decida se se trata de um *erro do modelo*, de uma *etiqueta discutível* (ou seja, uma pessoa também poderia escolher a etiqueta do modelo), ou de um *problema do avaliador*. Por exemplo, a resposta «Penso que esta é uma pergunta de configuração» é pontuada como `invalid` porque a primeira palavra é «penso». O modelo pode estar certo, mas o avaliador é rigoroso.
7. **Analise a latência e a utilização.** Compare a latência média e os tokens das duas rotas. A primeira chamada inclui o início de sessão e a pergunta à ferramenta custa um pedido adicional, por isso interprete estes números com cuidado. Uma ferramenta também pode desviar o modelo da tarefa de etiquetagem: na nossa execução em tempo real, uma resposta da Rota 2 foi pontuada como `invalid` porque o modelo chamou `lookup_lesson` numa pergunta de etiquetagem e respondeu com um percurso da lição em vez de uma etiqueta.
8. **Registe os resultados.** Registe a pontuação com o respetivo denominador, o modelo e a versão do relatório da implementação, o tipo de implementação, a data e qualquer alteração que tenha feito às instruções. Não registe uma pontuação que não tenha sido apresentada pela sua própria execução. Este README não inclui nenhuma, intencionalmente.

Tenha presentes duas limitações. Uma diferença de uma ou duas respostas entre as rotas não permite concluir qual é a melhor: 20 perguntas são poucas e um modelo pode responder de forma diferente de cada vez. Além disso, os scripts não ativam o rastreio nem a avaliação do lado do serviço. O Foundry disponibiliza ambos. Se o formador quiser que os experimente, utilize dados fictícios ou dados cujo uso tenha sido autorizado, remova primeiro os dados pessoais e mantenha a execução pequena. Não utilize aqui um modelo como avaliador, porque queremos uma pontuação que possa verificar manualmente.

Exercícios opcionais:

* Execute o script completo duas vezes sem alterações. As pontuações mudaram? O que lhe diz isso sobre uma única execução?
* Antes de o executar, estime os tokens e o custo com base na tabela de [custos](#cost) e na sua lista de preços. Um dia depois, compare a estimativa com a Gestão de Custos do Azure.
* Adicione uma palavra-chave a uma lição em `LESSONS` em `foundry_common.py`, para que `lookup_lesson` encontre um tema do seu interesse. Depois, execute os testes offline.

## Utilização responsável

* **O seu texto sai do computador.** Um pedido é enviado para um serviço na nuvem. Envie apenas texto fictício ou cujo envio tenha sido autorizado; nunca envie segredos nem dados pessoais. As 20 perguntas aqui são fictícias.
* **Uma pontuação em 20 perguntas não é uma referência de desempenho.** Apresente-a com o denominador, a versão do modelo, o tipo de implementação, a data e qualquer alteração que tenha feito às instruções.
* **Verifique o texto do modelo, mesmo após uma chamada à ferramenta.** A ferramenta devolve um percurso da lição a partir de uma tabela fixa, mas a frase que o acompanha continua a ser do modelo.
* **Uma competência é texto que um modelo segue.** Utilize apenas competências em que confia, leia todos os ficheiros antes de as utilizar e mantenha desativados os scripts e os pedidos de aprovação, a menos que tenha revisto aquilo que executam (consulte [Rever uma competência antes de a utilizar](#review-a-skill-before-you-use-it)). Uma competência não garante respostas corretas: também pode acrescentar tokens, custos e novos erros.
* **As ferramentas precisam de salvaguardas.** `lookup_lesson` aceita uma cadeia curta, lê uma tabela fixa na memória e nunca acede a ficheiros nem à rede. Argumentos malformados nunca a executam. Dê uma ferramenta a um modelo apenas se estiver disposto a executar quaisquer argumentos que este envie.
* **Sem segredos nos ficheiros.** Os scripts utilizam o Microsoft Entra ID, não chaves. Não inclua chaves, tokens nem ficheiros `.env` no git. O ponto final do projeto não é secreto, mas não o publique em problemas públicos.
* **Custos e quota partilhados.** Todos os que podem chamar uma implementação partilham a respetiva quota e os custos. Avise o formador antes de executar o script 04 numa aula e elimine o que criar.
* **Privilégios mínimos.** Utilize a função Foundry User e nunca partilhe uma conta de proprietário.
* **Os modelos são retirados.** Uma implementação que funciona hoje pode deixar de funcionar numa data anunciada. Consulte o [calendário de retirada](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) antes de desenvolver com base num modelo.

Para saber mais sobre o desenvolvimento responsável de IA, consulte a [lição de Ética da IA](../../7-Ethics/README.md).

## Resolução de problemas

Quando o serviço responde com um erro, os scripts apresentam deliberadamente uma explicação breve. Nunca apresentam o seu ponto final, o corpo de um pedido nem o texto bruto do erro, e a explicação termina com «Não foi experimentado nenhum outro modelo, ligação ou ponto final.»

| O que vê | O que significa | O que fazer |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (ou o mesmo para `FOUNDRY_MODEL_DEPLOYMENT`) | falta uma definição neste terminal | execute [o Passo 3](#step-3-set-two-environment-variables) na mesma janela |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | o ambiente virtual não está ativo ou a instalação não foi concluída | repita [o Passo 1](#step-1-create-a-virtual-environment-and-install-the-packages) e ative o ambiente nesta janela |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | a sua versão do Python está fora do intervalo suportado | crie o ambiente virtual com Python 3.11 a 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 ou 403, ou não foi encontrado nenhum início de sessão | execute `az login`, peça a um proprietário que verifique a sua função e procure variáveis `AZURE_` perdidas (Passo 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | o ponto final ou o nome da implementação está incorreto | copie novamente ambos do portal. O nome é o da implementação, não o do modelo |
| `The service rejected the request (HTTP 400). ...` | a implementação pode estar em falta, indisponível ou não ser utilizável nesta chamada. Na nossa execução em tempo real, uma `<connection-name>/<model-name>` referência inventada também produziu esta resposta | peça ajuda ao formador e confirme se o modelo é compatível com a API Responses e com ferramentas |
| `Rate or quota limit (HTTP 429). ...` | a quota da implementação esgotou-se | aguarde um minuto e volte a executar, utilize `--limit 5`ou peça mais quota |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | o pedido não recebeu resposta | verifique a rede, qualquer VPN ou proxy e o ponto final do projeto |
| uma mensagem a indicar *ligação* em vez de *implementação* | definiu `FOUNDRY_MODEL_DEPLOYMENT` para uma ligação de projeto, e esta está em falta, indisponível ou não é permitida | ler [`02_model_connections.md`](02_model_connections.md). O script para e não recorre a uma implementação nativa |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | a consulta não obteve uma resposta utilizável. HTTP 404 significa que o projeto não tem nenhuma implementação com esse nome. HTTP 401 ou 403 significa que a sua conta poderá não ter permissão para ler implementações | a execução prossegue. No caso de um 404, verifique o nome. No caso de um 401 ou 403, peça ajuda ao formador. Em qualquer dos casos, verifique a implementação no portal e anote o que encontrar |
| `Stopped during <stage>.` | o script 04 indica o passo em que parou e, em seguida, explica a causa como acima | resolva a causa e, em seguida, execute novamente |
| `The skill folder failed the offline review, so no request was sent (N problems)` | o script 05 encontrou um problema em `skills/support-triage/`, por exemplo, um nome alterado, uma ligação ou um script. Nada foi enviado para o serviço | leia cada problema apresentado, corrija o ficheiro ou restaure-o com `git checkout -- skills`. Não desative as verificações |
| `The model never called a skill tool, so the skill had no effect on this run.` | o modelo respondeu apenas com base na rubrica, o que é permitido. Uma skill é disponibilizada, não imposta | não há nada de errado. Interprete a pontuação como uma execução sem uma skill. Tente novamente ou leia a pergunta para ver se se enquadra na descrição da skill |
| `WARNING: could not delete the disposable agent '<name>' ...` | a limpeza falhou, pelo que o agente poderá ainda existir | elimine-o no portal do Foundry. Os agentes criados por este extra começam por `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) ou `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | o modelo respondeu sem utilizar a ferramenta | por vezes, os modelos fazem isto. Execute novamente e comunique o resultado tal como está. Um modelo que nunca chama ferramentas não é adequado para este laboratório |
| `N answers did not end normally: ...` | o serviço interrompeu algumas respostas antes de estarem concluídas, pelo que a pontuação poderá ser inferior à real | leia o motivo apresentado e tente novamente |
| o Agent Framework regista um aviso sobre declarações de ferramentas (Rota 2) | esperado; consulte [Como ler o resultado](#how-to-read-the-output) | não há nada a fazer |
| o PowerShell recusa-se a executar `Activate.ps1` | a execução de scripts está restringida no seu computador | execute Python diretamente a partir do ambiente: `.venv\Scripts\python.exe 01_first_response.py` |
| um primeiro arranque lento | os pacotes são grandes | aguarde. Em algumas das nossas execuções offline, cada arranque demorou entre 30 e 60 segundos num computador Windows ocupado. Na nossa execução em direto, o script 01 demorou cerca de 10 segundos no total |

## O que testámos e o que não testámos

| O quê | Estado | Detalhes |
|---|---|---|
| Os testes offline em `tests/` | **Executados** | todos passam no Windows com Python 3.11, 3.12, 3.13 e 3.14: na versão 3.13.14 no nosso ambiente de laboratório e, nas restantes, num novo ambiente virtual criado a partir de `requirements.txt`. Verificam as estruturas dos pedidos, o avaliador, as proteções das ferramentas, a limpeza e este README relativamente a um serviço simulado. Um teste, que compara o conjunto de dados com o extra Foundry Local, é ignorado quando essa pasta não existe |
| Script 01, a primeira resposta | **Executado na íntegra** | uma execução em direto num projeto Foundry com uma implementação GlobalStandard gpt-5.4-mini, em 2026-12-11, com uma implementação nativa: 2 pedidos, 1 chamada ao modelo, cerca de 10 segundos, estado da resposta `completed`. O relatório da implementação correspondia à implementação e a `Model:` linha apresentou o nome da implementação |
| A listagem da parte 2 de `02_model_connections.md` | **Executada na íntegra** | 2 pedidos só de leitura. A lista de implementações apresentou a nossa implementação, com o respetivo modelo, versão e tipo, e a lista de ligações estava vazia. A conta tinha funções mais abrangentes do que Foundry User, pelo que isto não demonstra o que Foundry User, por si só, consegue ler |
| Script 03, o agente de prompt | **Executado na íntegra** | 6 pedidos, 3 chamadas ao modelo, cerca de 24 segundos (a criação do agente demorou cerca de 11 segundos). A versão armazenada utilizou a implementação, a interação com a ferramenta funcionou, o agente foi eliminado e uma consulta posterior não encontrou nenhum agente nosso remanescente |
| Script 04 com `--limit 5` | **Executado (teste de fumo)** | 18 pedidos, 14 chamadas ao modelo, cerca de 36 segundos. Ambas as rotas acertaram 4 em 5 |
| Script 04, as 20 perguntas | **Executado na íntegra** | 49 pedidos, 45 chamadas ao modelo (a tabela de custos apresenta os valores mínimos), cerca de 78 segundos, cerca de 12 400 tokens. A Rota 1 acertou 18 em 20 e a Rota 2 acertou 17 em 20, com uma resposta `invalid` resposta (consulte [Exercício de avaliação](#evaluation-exercise)). Esta é uma única execução: as pontuações não mostram qual das rotas é melhor |
| Script 05 com `--limit 5` | **Executado (teste de fumo)** | uma execução em direto com Python 3.13.14, em 2026-12-12, contra uma implementação do mesmo tipo, com cerca de 32 segundos: 13 chamadas ao modelo (5 na execução A, 8 na execução B) mais a consulta da implementação, e nada ficou na lista de agentes do projeto. O modelo carregou a skill para 3 das 5 perguntas. Ambas as execuções acertaram 4 em 5 e cometeram o mesmo erro, pelo que esta execução não demonstra se a skill ajuda. A execução B utilizou 6 706 tokens de entrada, contra 624 na execução A. O Script 05 com as 20 perguntas não foi **executado** |
| Um nome de implementação incorreto ou uma referência de ligação inventada | **Executado** | um nome de implementação desconhecido devolveu HTTP 404 e uma referência `<connection-name>/<model-name>` inventada devolveu HTTP 400 (ligação não encontrada). Os scripts 01, 03 e 04 pararam com as mensagens indicadas em [Resolução de problemas](#troubleshooting). Ainda assim, o script 03 eliminou o agente e o script 04 não tentou nem a Rota 2 nem outro modelo |
| Uma ligação de projeto real e a parte A de `02_model_connections.md` | **Não executado** | o nosso projeto não tinha nenhuma ligação, pelo que só foi testada uma referência inventada |
| Foundry User como única função | **Não verificado** | a conta que utilizámos para a execução em direto também tinha funções mais abrangentes. A recomendação do Microsoft Learn é a única evidência de que Foundry User é suficiente |
| Argumentos de ferramenta malformados, em direto | **Não executado** | não conseguimos fazer com que um modelo real os enviasse. Os testes offline verificam que nunca executam a ferramenta |
| HTTP 429 (quota) | **Não executado** | é necessária uma implementação com uma quota baixa |
| Qualquer outro modelo ou tipo de implementação | **Não executado** | a execução em direto utilizou uma única implementação |
| A verificação do ciclo de vida do modelo na nossa execução em direto | **Rejeitado** | em 2026-12-11, a verificação do ciclo de vida do curso (`etc/model-preflight`) rejeitou esta implementação como amostra de longa duração. O Microsoft Learn indica a data de descontinuação do modelo (2027-09-21) mas não uma data de preterição, e a respetiva política situa a fase de preterição — após a qual apenas os clientes existentes podem utilizar um modelo — 12 meses após o lançamento, por volta de 2027-03-17. Isso fica dentro dos seis meses exigidos por este curso. Também não consultámos a política de atualização da implementação. Por isso, o extra não indica nenhum modelo para implementar: execute a verificação no modelo que escolher |
| Tudo o resto que descreve o comportamento em direto | **Não executado** | provém do Microsoft Learn e do código-fonte do pacote instalado |
| Os scripts num projeto real com Python 3.11, 3.12 e 3.14 | **Não executados** | executámos os testes offline nessas versões, mas não os scripts. A nossa execução em direto utilizou Python 3.13.14 no Windows |
| macOS e Linux | **Não executados** | os comandos bash foram adaptados dos comandos do PowerShell e não foram executados |
| Os passos no portal e os nomes das funções | **Não verificados** | baseiam-se na nossa leitura do Microsoft Learn. Não navegámos no portal e os nomes dos menus mudam |
| Versões mais recentes dos pacotes | **Não executadas** | existem versões mais recentes do que as fixadas em `requirements.txt`. Só atualize depois de voltar a executar os testes offline |

## Executar os testes offline

Os testes em `tests/` não requerem conta, início de sessão nem rede. Utilizam credenciais e um serviço simulados no mesmo processo e verificam todos os pedidos criados pelos scripts: o caminho do ponto final, os campos do corpo, que a rota Responses do projeto não inclui `api-version`, o esquema da ferramenta e a versão fixada do agente. Também verificam o avaliador, as proteções das ferramentas e a limpeza, e confirmam que este README e `02_model_connections.md` correspondem ao código: as mensagens citadas, a tabela de custos, as versões fixadas e o script de listagem da parte 2.

```text
python -m unittest discover -s tests
```

Execute-o a partir desta pasta, com o ambiente virtual ativo. Nas nossas execuções, demorou cerca de 8 segundos num computador pouco ocupado e vários minutos num computador muito ocupado, sobretudo porque Python carrega os pacotes grandes. Deverá ver `OK` no final. Um teste, que compara o conjunto de dados com a cópia do extra Foundry Local, é ignorado quando essa pasta não existe.

A aprovação nestes testes demonstra que o *código* cria os pedidos que esperamos. Não **demonstra** que um serviço Foundry real os aceite: a execução em direto da tabela acima é uma verificação separada e abrange apenas o que a tabela indica.

## Ficheiros nesta pasta

| Ficheiro | Descrição |
|---|---|
| `README.md` | esta lição |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | procura uma implementação e, em seguida, envia um prompt através da API Responses |
| [`02_model_connections.md`](02_model_connections.md) | guia do formador e exercício de leitura para o aluno sobre implementações nativas e ligações de projeto |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | cria, utiliza e elimina um agente de prompt temporário |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | executa as mesmas perguntas através de duas rotas do Agent Framework e compara-as |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | opcional: executa as mesmas perguntas com e sem uma skill de agente apenas de texto |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | as verificações offline para uma pasta de skill (apenas biblioteca padrão, sem rede). O script 05 executa-o antes de qualquer pedido |
| [`skills/`](skills/support-triage/SKILL.md) | a skill utilizada pelo script 05: `support-triage/SKILL.md` e `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | ajudantes partilhados pelos scripts: as instruções, o avaliador, a ferramenta e as mensagens de erro. Não fazem chamadas de rede |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 perguntas fictícias com etiquetas de referência, o mesmo ficheiro que no extra Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | as versões exatas dos pacotes que testámos |
| `tests/` | os testes offline |

## Referências

* [Configurar recursos do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Controlo de acesso baseado em funções para o Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Descrição geral do SDK do Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Guia de início rápido da API Responses](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Guia de início rápido dos agentes de prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Modelos ligados](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry como fornecedor de modelos](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: skills de agente](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), que remete para a especificação aberta Agent Skills
* [Quotas](https://learn.microsoft.com/azure/foundry/how-to/quota) e [disponibilidade por região](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Tipos de implementação](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) e [faturação de débito aprovisionado](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Conceitos de faturação](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [estimar custos](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) e [gerir custos](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Calendário de descontinuação de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Instalar a CLI do Azure](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Próximos passos

* Leia [`02_model_connections.md`](02_model_connections.md) se não o leu.
* Veja como se compara um modelo no seu próprio computador, com [Foundry Local](../X2-FoundryLocal/README.md).
* Leia a lição do curso sobre [Ética da IA](../../7-Ethics/README.md), e mantenha os hábitos do exercício de Avaliação: indique o denominador, reveja manualmente um erro e nunca invente uma pontuação.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->