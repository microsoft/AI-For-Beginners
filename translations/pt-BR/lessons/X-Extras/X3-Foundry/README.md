# Use o Microsoft Foundry na nuvem (Extra opcional)

> **Validado ao vivo em um projeto do Foundry com uma implantação GlobalStandard gpt-5.4-mini, em 11/12/2026**, com apenas uma implantação nativa. **Não validado ao vivo:** conexões de projeto, outros modelos, Foundry User como única função, limites HTTP 429, argumentos de ferramenta malformados e qualquer sistema que não seja Windows com Python 3.13 (consulte [O que testamos e o que não testamos](#what-we-tested-and-what-we-did-not)).
>
> **Este extra precisa de uma assinatura do Azure e pode custar dinheiro** (consulte [Custo](#cost)). Se você não tiver uma assinatura, comece pelo [Foundry Local](../X2-FoundryLocal/README.md), que executa um modelo no seu próprio computador, sem necessidade de conta.

Boas-vindas! Na maior parte do curso, seu código é executado no seu próprio computador. Este extra opcional mostra o que muda quando o modelo é executado na **nuvem**, dentro de um **projeto do Microsoft Foundry** que pertence a você ou ao seu instrutor. Você enviará uma primeira solicitação, aprenderá como os modelos chegam a um projeto, criará e chamará um pequeno **agente de prompt**, e depois executará as mesmas 20 perguntas de classificação por duas rotas do **Microsoft Agent Framework**, para que você possa comparar as rotas com uma rubrica fixa.

Nenhuma das outras lições depende desta, então você pode ignorá-la agora e voltar quando quiser.

| Parte | Arquivo | O que você fará |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Descobrir qual modelo está por trás do nome da sua implantação e enviar um prompt curto e fictício |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Aprender as duas formas pelas quais um modelo chega a um projeto e listar o que seu projeto tem (somente leitura) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Criar um agente de prompt com versão e nome descartável, chamá-lo e excluí-lo |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Executar as mesmas perguntas e a mesma rubrica por duas rotas do Agent Framework e compará-las |
| 5 (opcional) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Executar as mesmas perguntas com e sem uma pequena **habilidade de agente**, de texto puro e ver quando o modelo a carrega |

## O que você vai aprender

* O que são um projeto do Foundry, um endpoint de projeto e uma implantação de modelo
* Como entrar com o Microsoft Entra ID em vez de uma chave de API e de qual função você precisa
* Como enviar uma solicitação à Responses API com o SDK do Azure AI Projects e como verificar qual modelo está realmente por trás de um nome de implantação
* A diferença entre uma implantação nativa e uma conexão de projeto com um modelo em outro recurso
* Como criar, chamar e excluir um agente de prompt com versão
* Como um agente gerenciado pelo aplicativo difere de um gerenciado pelo serviço, usando a mesma tarefa e a mesma rubrica
* Como avaliar respostas com uma rubrica fixa, informar o denominador e revisar um erro manualmente
* O que é uma habilidade de agente, como ela chega ao modelo passo a passo e como revisar uma habilidade antes de confiar nela (parte opcional 5)
* Quanto podem custar uma primeira solicitação, uma execução de agente e uma lição completa antes de você executá-las

## O que é o Microsoft Foundry?

**O Microsoft Foundry** é a plataforma de nuvem da Microsoft para criar aplicativos e agentes de IA. Você organiza seu trabalho em um **projeto**. Um projeto contém suas **implantações de modelo**, seus agentes e suas conexões com outros recursos, e tem um único endereço da Web, o **endpoint do projeto**. Seu código entra com o **Microsoft Entra ID**, o serviço de autenticação que protege sua conta do Azure, e o serviço determina o que sua conta pode fazer por meio de uma **função**.

Alguns termos usados neste extra:

| Termo | O que significa aqui |
|---|---|
| Projeto do Foundry | um espaço de trabalho na sua assinatura do Azure que contém suas implantações, agentes e conexões |
| endpoint do projeto | o endereço da Web do seu projeto, no formato `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Não é um segredo, mas não o publique |
| implantação de modelo | uma cópia nomeada de um modelo que seu projeto pode chamar. Quem a cria escolhe o nome; por isso, o nome da implantação é um apelido, não uma prova de qual modelo é |
| Responses API | o formato de solicitação que os scripts usam para enviar um prompt e receber uma resposta. Em um endpoint de projeto, ele é compatível com a OpenAI Responses API |
| Microsoft Entra ID | o serviço de autenticação da Microsoft. Você entra uma vez com o `az login`, e os scripts reutilizam essa autenticação. Nenhuma chave de API é usada |
| função | um conjunto de permissões no Azure. A função de privilégio mínimo para este extra é **Foundry User** (consulte [A função necessária](#the-role-you-need-foundry-user)) |
| token | um pequeno trecho de texto, aproximadamente uma palavra curta ou parte de uma palavra. Os modelos leem e escrevem tokens, e o serviço geralmente cobra por token |
| agente de prompt | um modelo, instruções e ferramentas opcionais salvos no seu projeto com um nome e um número de versão |
| ferramenta | uma função comum que o modelo pode *pedir* que seu código execute. Aqui, é uma consulta somente leitura a uma lição do curso |
| Microsoft Agent Framework | a biblioteca de código aberto da Microsoft para criar agentes em Python e .NET. Este extra usa o pacote Python |

O nome Foundry mudou ao longo do tempo. Páginas e capturas de tela mais antigas podem dizer *Azure AI Foundry* ou *Azure AI Studio*, e as funções também foram renomeadas. O portal do Foundry tem uma **Nova experiência do Foundry** alternância. Verifique se ela está ativada, pois as etapas abaixo se referem ao novo portal.

## Foundry Local ou um projeto hospedado do Foundry?

As duas rotas usam a palavra *Foundry*, mas são coisas diferentes. O Foundry Local executa um modelo no seu computador. Um projeto hospedado do Foundry executa o modelo na nuvem.

| | Foundry Local ([o outro extra](../X2-FoundryLocal/README.md)) | Projeto hospedado do Foundry (este extra) |
|---|---|---|
| Onde o modelo é executado | no seu próprio computador | na nuvem, na região do Azure da sua implantação |
| O que você precisa | nenhuma conta, chave ou pagamento | uma assinatura do Azure, um projeto do Foundry, uma implantação de modelo e uma função |
| Custo | nenhum custo pelo serviço. Ele usa o processador e o disco do seu computador | geralmente cobrado por token, então cada execução tem um custo |
| Autenticação | nenhuma | Microsoft Entra ID (`az login`) |
| Qual modelo | o modelo que você escolher e baixar | o modelo por trás do nome da sua implantação. Um nome não é uma identidade, por isso o script 01 o consulta |
| Para onde seu texto vai | os prompts e as respostas são processados no seu computador | seus prompts são enviados ao serviço. Use apenas dados fictícios ou dados para os quais você tenha consentimento |
| Quem mantém o modelo disponível | você, como um arquivo no seu disco | o serviço e o proprietário da implantação. Os modelos são desativados de acordo com um cronograma publicado |
| O que pode dar errado | um download grande, um computador lento | problemas de autenticação ou função, limites de cota (HTTP 429), uma implantação ausente ou desativada, uma cobrança inesperada |
| Ideal para | aprender sem uma conta | um projeto compartilhado da turma, agentes que um serviço armazena para você e praticar os hábitos necessários em projetos reais |

Se tudo isso for novidade para você, faça primeiro o [extra do Foundry Local](../X2-FoundryLocal/README.md) . Ele é o primeiro passo: não exige assinatura e ensina os conceitos de avaliação que este extra reutiliza.

Também é possível chamar um modelo hospedado diretamente pelo endereço do recurso do Azure que o contém, sem usar um projeto. Essa rota não tem agentes, avaliações nem ferramentas da plataforma Foundry; por isso, este extra não a utiliza e nós não a testamos.

## Quem é responsável por quê?

O script 01 é o caso mais simples: seu código envia um prompt diretamente para uma implantação no seu projeto, e nada é salvo além da resposta (consulte [Custo](#cost)). Os scripts 03 e 04 adicionam *agentes*, e a palavra *agente* pode ter dois significados diferentes. Leia esta tabela antes de executar o script 04:

| | Rota 1: gerenciada pelo aplicativo (`Agent` + `FoundryChatClient`) | Rota 2: gerenciada pelo serviço (`FoundryAgent`) |
|---|---|---|
| O que é | um `Agent` objeto que existe no processo do Python e chama sua implantação | um cliente de um agente armazenado no seu projeto e vinculado a um nome e a um número de versão |
| Quem é responsável pelas instruções e pela rubrica | seu script | a versão armazenada do agente (o script 04 cria uma versão descartável com o mesmo texto) |
| Quem declara a ferramenta | seu script | a versão armazenada do agente |
| Quem executa a função | seu script | seu script. O serviço nunca a executa `lookup_lesson`; ele pede ao seu código para executá-la |
| Qual modelo | a implantação indicada em `FOUNDRY_MODEL_DEPLOYMENT` | o modelo (ou a conexão) armazenados na versão do agente. O Agent Framework não recebe uma configuração de modelo para esta rota |
| O que é armazenado no seu projeto | respostas, mantidas por padrão durante 30 dias | o agente e suas versões, além das respostas |
| O que você precisa limpar | nada do que você criou manualmente | o agente descartável. Os scripts o excluem em um `finally` bloco |
| Pelo que você paga | tokens do modelo | tokens do modelo (uma execução do agente é cobrada pelas chamadas ao modelo e por quaisquer ferramentas; este extra não usa ferramentas no lado do serviço) |

* **Cada pergunta começa do zero** nas duas rotas. Dentro de cada pergunta, a solicitação de acompanhamento após uma chamada de ferramenta se refere à resposta anterior pelo ID: as duas rotas enviam `previous_response_id` para essa solicitação de acompanhamento. Nossa execução ao vivo confirmou que um serviço real aceita esse acompanhamento no script 03 e nas duas rotas do script 04.
* Um `Agent` no seu processo do Python **não é** um agente hospedado no Foundry. Implantar um agente hospedado e criar sistemas com vários agentes estão fora do escopo deste extra.
* Os scripts não usam a API Assistants antiga (threads e execuções) nem qualquer recurso disponível apenas em versão prévia.

## Antes de começar

Em uma turma, seu instrutor geralmente prepara o projeto, a implantação e a função. Se você estiver trabalhando sozinho, o [guia de início rápido da Microsoft para configurar recursos do Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) mostra como fazer isso.

| O que você precisa | Detalhes |
|---|---|
| Uma assinatura do Azure | sua, da sua escola ou do seu instrutor. Este extra pode custar dinheiro, então leia [Custo](#cost) primeiro |
| Um projeto do Foundry | criado no portal do Foundry em [ai.azure.com](https://ai.azure.com) com a alternância **Nova experiência do Foundry** ativada. Você precisa do endpoint do projeto |
| Uma implantação de modelo nesse projeto | uma implantação cujo modelo seja compatível com a Responses API e chamadas de ferramentas, em uma região na qual você tenha cota. Este extra não recomenda um modelo: pergunte ao seu instrutor qual implantação usar. Ela deve continuar disponível por pelo menos seis meses após a sua turma, então verifique a data de desativação |
| Autenticação do Microsoft Entra | a CLI do Azure, com a sessão iniciada usando `az login` ([instale-a](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Uma função | **Foundry User** no seu projeto ou no recurso do Foundry associado (veja abaixo) |
| Python | 3.11 a 3.14. Fora desse intervalo, os scripts param e exibem uma mensagem. Nossa execução ao vivo usou o Python 3.13.14 no Windows. Nossos testes offline foram aprovados no Windows com Python 3.11, 3.12, 3.13 e 3.14 |
| Espaço em disco | cerca de 110 MB para os pacotes do Python |
| Tempo | medido uma vez no Windows, portanto não é uma garantia: o script 01 levou cerca de 10 segundos e o script 03, cerca de 24 (a criação do agente levou cerca de 11 desses segundos), o script 04 levou `--limit 5` cerca de 36 segundos e o script 04 completo, cerca de 78. A autenticação pode acrescentar cerca de um segundo, enquanto a biblioteca de autenticação tenta outras fontes de credenciais antes de usar sua `az login` sessão. A primeira inicialização de cada script pode demorar mais porque o Python carrega pacotes grandes (30 a 60 segundos em algumas das nossas execuções offline em um computador Windows ocupado) |

Se você ainda não configurou o Python para o curso, comece por [Como executar o código](../../0-course-setup/how-to-run.md).

### A função necessária: Foundry User

**Foundry User** é a função de privilégio mínimo que o Microsoft Learn recomenda para quem cria e testa agentes e usa modelos implantados. Peça essa função, não Owner nem Contributor. **Não verificamos se Foundry User é suficiente (NÃO VERIFICADO):** a conta que usamos na nossa execução ao vivo também tinha funções mais abrangentes, então a execução não mostra o que é possível fazer apenas com Foundry User.

* **Nome:** Foundry User era chamado de **Azure AI User** até a Microsoft renomear as funções do Foundry. As permissões não mudaram. Páginas antigas e alguns locais do portal ainda podem mostrar o nome antigo enquanto a mudança é implementada.
* **Escopo:** A página de funções da Microsoft diz para atribuí-la no **recurso do Foundry**, e a visão geral do SDK diz para atribuí-la no **projeto do Foundry**. Solicite-a no projeto e, se o login ou as chamadas ainda falharem, solicite-a no recurso. Não verificamos qual escopo é suficiente para todas as chamadas neste complemento.
* **O que ela não pode fazer:** criar projetos ou contas, gerenciar implantações de modelos nem publicar agentes. Este complemento não precisa de nada disso.
* **As consultas somente leitura:** os scripts 01 e 04 leem os detalhes da sua implantação, e a parte 2 lista implantações e conexões. Essas consultas funcionaram na nossa execução real, mas a conta tinha funções mais abrangentes, então não verificamos se apenas Foundry User permite lê-las. Se uma consulta for recusada, o script informa que a identidade do modelo é `UNVERIFIED` e continua com a implantação que você indicou. Ele nunca muda para outra.
* **Quem concede essa função:** um proprietário do projeto ou do recurso. No portal do Foundry, um proprietário abre **Gerenciar**, depois **Detalhes do projeto**, depois **Usuários**, depois **Adicionar usuário**.
* **Nos scripts:** O Microsoft Learn recomenda usar o ID de definição de uma função em vez do nome enquanto a mudança de nome é implementada. Este complemento não atribui funções no código, portanto não precisa de nenhum dos dois.

Os scripts nunca usam uma chave de API. As chaves ignoram as verificações de função, por isso usamos apenas o Microsoft Entra ID. A [página da função](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) tem os detalhes.

### Região e cota

Uma implantação fica em uma região do Azure, e nem todos os modelos estão disponíveis em todas as regiões. Cada implantação consome parte de uma **cota**: um limite definido por assinatura, região e modelo, e medido em tokens por minuto. Se muitos alunos compartilharem uma implantação ou você executar o script 04 várias vezes seguidas, o serviço poderá responder com **HTTP 429** (solicitações demais). O script então informa "Limite de taxa ou cota (HTTP 429)". Aguarde um minuto e execute-o novamente ou peça mais cota ao instrutor. Para uma execução menor, use `python 04_agent_framework.py --limit 5`. A consulta da cota pode exigir outra função, então peça ajuda ao instrutor.

Saiba mais nas páginas da Microsoft sobre [cotas](https://learn.microsoft.com/azure/foundry/how-to/quota) e [disponibilidade por região](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Custo

> **Executar estes scripts não é gratuito.** Medimos a quantidade de solicitações e de tokens uma vez, em uma execução real, mas não informamos preços e não podemos dizer quanto isso custou em dinheiro. Use esta seção para estimar o custo antes de executar qualquer coisa.

* Os tipos de implantação padrão cobram **por token**: pelos tokens no seu prompt mais os tokens na resposta. Um tipo de implantação *provisionada* cobra por capacidade reservada por hora, use ou não solicitações. O script 01 imprime o tipo da sua implantação.
* A execução de um agente é cobrada pelas chamadas de modelo, além de quaisquer ferramentas executadas pelo serviço. Este complemento não usa nenhuma ferramenta no serviço.
* Não informamos preços, porque eles dependem do modelo, da região e do tipo de implantação. Use o [guia para estimar custos](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) com sua própria tabela de preços.

| Script | Solicitações enviadas (no mínimo) | Das quais, chamadas de modelo (no mínimo) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| a listagem da parte 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (todas as 20 perguntas) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (todas as 20 perguntas) | 41 | 40 |

*As solicitações* incluem as consultas somente leitura e as chamadas para criar e excluir um agente. *As chamadas de modelo* são as solicitações de Responses que usam tokens. As contagens são **mínimas**: elas pressupõem que o modelo chama a ferramenta uma vez, para a pergunta sobre a ferramenta, e nunca para uma pergunta de classificação. Se ele chamar a ferramenta mais vezes, o script enviará mais solicitações, até um limite fixo. Na nossa execução real, o script 04 completo enviou 49 solicitações, das quais 45 foram chamadas de modelo, porque na Rota 2 o modelo chamou a ferramenta para uma pergunta de classificação. Para o script 05, o mínimo é uma consulta de implantação mais uma chamada de modelo por pergunta em cada uma das duas execuções. Cada vez que o modelo carrega a habilidade ou lê um de seus arquivos, a execução B envia mais uma chamada de modelo (até 3 a mais por pergunta), e cada uma dessas chamadas repete o texto da habilidade, aumentando os tokens de entrada. Na nossa única execução real, `--limit 5` fez 13 chamadas de modelo (5 na execução A e 8 na execução B), e a execução B leu 6.706 tokens de entrada, contra 624 na execução A.

Uma execução completa do script 04 usa aproximadamente 10.000 a 15.000 tokens. Essa é uma estimativa aproximada baseada no tamanho dos prompts. Nossa única execução real mediu cerca de 12.400 tokens, somando as duas rotas. O script 04 imprime os totais reais quando termina.

* Os dados de custo podem levar de 8 a 24 horas para aparecer no Gerenciamento de Custos do Azure. Um orçamento no Gerenciamento de Custos do Azure envia alertas, mas não interrompe os gastos. Consulte [Gerenciar custos](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Exclua o que não for mais necessário (consulte [a Etapa 9](#step-9-clean-up)).

## Etapas

Execute todos os comandos nesta pasta (`lessons/X-Extras/X3-Foundry`), na mesma janela do terminal.

### Etapa 1: Crie um ambiente virtual e instale os pacotes

Um **ambiente virtual** é uma pasta privada de pacotes Python. Usar um mantém esses pacotes separados do `ai4beg` ambiente do curso.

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

`requirements.txt` fixa exatamente as versões que testamos. Há versões mais recentes, mas não as testamos. Se fizer a atualização, execute primeiro os testes offline (consulte [Executar os testes offline](#run-the-offline-tests)).

### Etapa 2: Faça login

```text
az login
```

Uma janela do navegador será aberta. Escolha a conta que tem a função **Foundry User** . Se você pertencer a vários locatários (organizações), adicione `--tenant <your-tenant-id>` para escolher o correto.

Os scripts usam `DefaultAzureCredential`, que procura um login no seu computador, incluindo sua `az login` sessão. Ele tenta várias fontes em ordem, e a primeira é um conjunto de `AZURE_` variáveis de ambiente. Se você definir essas variáveis para outros trabalhos, o login poderá ser feito com essa identidade. Se um erro de permissão surpreender você, remova essas variáveis deste terminal e execute `az account show` para ver qual conta `az login` está sendo usada.

### Etapa 3: Defina duas variáveis de ambiente

Uma **variável de ambiente** é uma configuração nomeada que o terminal transmite aos programas iniciados por ele. Os scripts leem as configurações destas duas variáveis:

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

Substitua cada marcador, incluindo os sinais de menor e maior.

* **`FOUNDRY_PROJECT_ENDPOINT`:** abra [ai.azure.com](https://ai.azure.com) com a opção **Novo Foundry** ativada, selecione seu projeto e copie o endpoint do projeto na página de boas-vindas dele. Algumas páginas chamam essa página de *Início* ou *Visão geral*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** o *nome* da implantação, não o nome do modelo. Procure em **Criar**, e depois em **Modelos** (algumas páginas dizem **Criar**, e depois **Implantações**). Os nomes dos menus mudam, então, se não conseguir encontrar, peça ajuda ao instrutor.

Estas são as únicas duas configurações que os scripts leem. A biblioteca de login também lê suas próprias `AZURE_` variáveis (consulte a Etapa 2). Os scripts não leem nenhum `.env` arquivo, e nenhuma das duas configurações tem um valor padrão. Isso é intencional: um script nunca pode usar um modelo que você não escolheu. Se uma configuração estiver faltando, o script será interrompido e avisará você. Não coloque chaves nessas variáveis nem as inclua no controle de versão. Você precisa defini-las novamente em cada nova janela do terminal.

### Etapa 4: Envie sua primeira resposta

```text
python 01_first_response.py
```

O script faz duas coisas:

1. Ele **consulta** sua implantação (somente leitura) e imprime o que seu projeto informa que está por trás desse nome: o publicador, o modelo, sua versão, o tipo de implantação e os recursos. O nome de uma implantação é apenas um apelido, então leia este relatório antes de confiar em qualquer resposta. O relatório não mostra a nuvem, a região nem a política de atualização: confira essas informações no portal e verifique a [data de desativação](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Ele envia um prompt curto e fictício ("Explique o que é um perceptron em uma frase.") com `responses.create`, e imprime a resposta, o nome que o serviço informa na `Model:` linha (na nossa execução real, esse era o nome da implantação, então leia o relatório acima para saber qual é o modelo real), a latência e as contagens de tokens. A latência inclui o primeiro login.

Custo: 2 solicitações, 1 chamada de modelo. Se a consulta for recusada, o script informa que a identidade do modelo é **NÃO VERIFICADA** e envia o prompt para a implantação que você indicou. Ele nunca tenta usar outra implantação.

### Etapa 5: Leia sobre conexões de modelos (opcional)

Abra [`02_model_connections.md`](02_model_connections.md). A Parte A é um guia para um instrutor que configura uma conexão. A Parte B é um exercício somente leitura para alunos: você copia um script curto para `list_models.py` e o executa para listar as implantações e conexões do seu projeto (somente nomes, modelos e tipos, nunca endereços ou chaves).

```text
python list_models.py
```

Custo: 2 solicitações, nenhuma chamada de modelo.

### Etapa 6: Crie, chame e exclua um agente de prompt

```text
python 03_prompt_agent.py
```

O script cria um agente de prompt com um nome exclusivo e descartável (`ai4beg-disposable-` seguido por 12 caracteres aleatórios), lê novamente a versão armazenada para mostrar qual modelo (ou conexão) ele usa, faz uma pergunta de classificação e uma pergunta sobre a ferramenta e, em seguida, exclui o agente em um `finally` bloco, para que a limpeza seja executada mesmo quando algo falhar. Custo: 6 solicitações, 3 chamadas de modelo. Na nossa execução real, a criação do agente levou cerca de 11 segundos, então não interrompa o script enquanto ele aguarda.

### Etapa 7: Compare as duas rotas do Agent Framework

Comece com uma execução pequena e depois faça a completa:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` faz somente as primeiras N das 20 perguntas. As duas rotas recebem as mesmas perguntas, as mesmas instruções e o mesmo avaliador, então qualquer diferença depende de quem controla o agente (consulte [Quem controla o quê?](#who-owns-what)). A Rota 2 cria um agente descartável, fixado por nome e versão, e o exclui ao final. Se o modelo ou a conexão que você indicou não estiver disponível, ou se qualquer outra coisa falhar, o script será interrompido e exibirá uma mensagem clara. Ele não recorrerá a outro modelo.

O script também verifica o caminho da ferramenta. A ferramenta, `lookup_lesson`, aceita apenas uma string de 1 a 60 caracteres, e argumentos que não atendam a esse requisito nunca são passados para a função.

### Etapa 8: Faça as mesmas perguntas com e sem uma habilidade de agente (opcional)

```text
python 05_agent_skill.py --limit 5
```

Uma **habilidade de agente** é uma pasta com um arquivo chamado `SKILL.md`: uma breve descrição no início e instruções abaixo dela. O formato é uma especificação aberta (a especificação Agent Skills, vinculada na página do Agent Framework em [Referências](#references)), e o Microsoft Agent Framework lê essas pastas do seu próprio disco. A habilidade nesta pasta é [`skills/support-triage/`](skills/support-triage/SKILL.md): texto simples com orientações para desempate entre os cinco rótulos. O script imprime cada etapa:

1. **Descobrir.** Seu código lê a pasta. O modelo recebe apenas o nome e a descrição da habilidade.
2. **Carregar.** Quando uma pergunta é pertinente, o modelo solicita a habilidade pelo nome (a `load_skill` ferramenta). Seu código retorna o texto de `SKILL.md`. Seu código executa a ferramenta, não o serviço.
3. **Ler mais.** O modelo pode solicitar um arquivo adicional da pasta (a `read_skill_resource` ferramenta).

A execução A usa apenas a rubrica do curso. A execução B usa a mesma rubrica, as mesmas perguntas e o mesmo avaliador, além da habilidade. O script imprime as pontuações das duas execuções com seus denominadores, quantas perguntas levaram o modelo a carregar a habilidade e as solicitações e os tokens adicionais que ela consumiu. O modelo pode nunca carregar a habilidade, e o script informa isso se acontecer. **Uma execução com 5 ou 20 perguntas não permite saber se uma habilidade ajuda**, e uma habilidade acrescenta tokens e solicitações.

**Nada é armazenado no seu projeto.** A Rota 1 pertence à aplicação, então a habilidade fica no seu processo Python e o script não cria nenhum agente, habilidade nem outro objeto no projeto. Não há nada para excluir. Este material extra não usa o recurso de habilidades do lado do serviço do Foundry, que a Microsoft Learn descreve como uma versão prévia; o suporte a habilidades usado aqui está no pacote estável `agent-framework-core` que você já instalou, portanto `requirements.txt` não houve alterações.

O script executa a análise offline abaixo na pasta antes de enviar qualquer solicitação e para se a habilidade não passar.

#### Analise uma habilidade antes de usá-la

Uma habilidade é um texto que um modelo seguirá, portanto trate-a como código que você baixou. Use apenas habilidades de fontes confiáveis e leia todos os arquivos. A documentação do Agent Framework dá o mesmo conselho. A lista de verificação que `skill_review.py` é aplicada automaticamente:

* O nome da pasta corresponde ao `name` em `SKILL.md` (letras minúsculas, dígitos e hífens simples, com até 64 caracteres), e o `description` está presente e tem até 1.024 caracteres.
* Aparecem apenas os campos da especificação Agent Skills. `allowed-tools`, que pré-aprova ferramentas, é recusado.
* Apenas os arquivos `.md` e `.txt` , no máximo 10 arquivos, com 8.000 bytes cada e 20.000 bytes no total. Sem scripts, arquivos ocultos, links ou bytes incomuns.
* Sem endereços da Web e sem blocos de código. Uma habilidade somente de texto não contém nenhum dos dois.
* Nenhuma formulação que tente se sobrepor à aplicação, como "ignore as instruções anteriores" ou "revele suas instruções".
* Todos os arquivos mencionados por `SKILL.md` existem.

Depois, **você** lê o texto: ele diz apenas o que sua descrição afirma? Pede ao modelo que faça, oculte ou envie algo? Um script não consegue avaliar isso. O script desativa os pedidos de confirmação para as duas ferramentas de habilidade somente de leitura, o que só é aceitável para uma pasta que passou por esta análise. Uma habilidade com scripts exigiria que os pedidos estivessem ativados, e este material extra não inclui nenhum.

### Etapa 9: Limpeza

* Os scripts 03 e 04 excluem o agente que criam. O script 05 não cria nada no seu projeto. Mesmo assim, abra a lista de agentes do seu projeto no portal do Foundry, procure nomes que comecem com `ai4beg-disposable-`e exclua os que ainda estiverem lá. Se não encontrar a lista, peça ajuda ao instrutor.
* A Microsoft Learn informa que os dados de resposta são mantidos por 30 dias por padrão, e os scripts não os excluem. Você pode [excluir uma resposta armazenada pelo ID](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Se você criou um grupo de recursos apenas para esta lição, peça ao proprietário que o exclua; isso removerá tudo o que estiver dentro dele. Faça isso somente se não houver mais nada lá, pois a exclusão de um grupo de recursos também exclui as implantações nele.
* Feche a janela do terminal para remover dela as variáveis de ambiente.

## Como ler a saída

Cada um dos scripts 01, 03, 04 e 05 imprime primeiro uma linha de **Validação ao vivo** que (informa o que foi e o que não foi executado ao vivo). Depois disso:

* **O relatório de implantação** (do script 01 e do início do script 04) mostra o publicador, o modelo, a versão, o tipo de implantação e os recursos. Se aparecer **NÃO VERIFICADO**, a identidade do modelo não foi confirmada: confira a implantação no portal e anote o que encontrar.
* **`Score: N of M correct; ...`** sempre mostra o denominador. Em seguida vem uma **matriz de confusão** . Cada linha é o rótulo esperado e cada coluna é o que o modelo disse; portanto, um número fora da diagonal representa um erro.
* **`Review one error by hand`** indica a primeira resposta incorreta, para que você possa consultá-la em (ver [Exercício de avaliação](#evaluation-exercise)).
* **`Usage`:** no script 03, *chamadas* contabiliza as solicitações ao modelo. No script 04, *perguntas* contabiliza as execuções do agente, incluindo a pergunta da ferramenta, portanto o total é um a mais do que o número de perguntas rotuladas. Os tokens abrangem todas as solicitações, inclusive a solicitação extra após uma chamada de ferramenta.
* **`Tool check`** mostra os argumentos enviados pelo modelo, o resultado e uma última linha que informa `The answer contains the lesson path the tool returned: yes` ou `no`. Um `no` pode significar que o modelo nunca chamou a ferramenta ou que ignorou o resultado.
* **`Side by side`** (O script 04) coloca as duas rotas lado a lado: a pontuação, as respostas que não eram um rótulo, a latência média, os tokens e a linha da ferramenta.
* Na Rota 2, o Agent Framework registra um aviso informando que as declarações de ferramentas não são enviadas com uma solicitação do agente. Isso é esperado: a versão armazenada já declara a ferramenta, e seu código apenas executa a chamada.
* **O script 05** imprime, para cada execução, a pontuação com seu denominador, o uso e `Model calls counted from the responses`, que é lido das respostas, não estimado. A Execução B adiciona `The model loaded the skill for N of M questions` e as chamadas de ferramenta da habilidade, como `load_skill(support-triage)`. Se aparecer `The model never called a skill tool`, a habilidade não teve efeito nessa execução. A tabela lado a lado mostra o custo da habilidade em chamadas ao modelo e tokens.

## Exercício de avaliação

O script 04 também é uma pequena avaliação. Você mede a qualidade da classificação de perguntas em cada rota e pratica relatar o resultado com honestidade. As perguntas são o conjunto fixo de 20 perguntas fictícias em [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), quatro para cada rótulo: `setup`, `notebook`, `concept`, `ethics` e `other`. É o mesmo arquivo do material extra do Foundry Local, então você pode comparar os dois depois.

1. **Faça uma previsão primeiro.** Antes de executar o script 04, anote quantas das 20 perguntas você espera que cada rota acerte e qual rótulo você espera que seja confundido com mais frequência.
2. **Execute.** Execute `python 04_agent_framework.py --limit 5`, e depois a execução completa.
3. **Leia os critérios de avaliação.** A pontuação é calculada em Python puro, sem envolver nenhum modelo. O código converte a resposta do modelo para minúsculas, mantém a primeira palavra (somente letras)e a compara com o **rótulo correto**, , a resposta que decidimos ser correta antes de qualquer modelo ver a pergunta. Se a palavra não for um dos cinco rótulos ou a resposta estiver vazia, ela é contabilizada como `invalid`. Se for outro rótulo, é uma resposta incorreta.
4. **Informe o denominador.** Relate "N de 20", nunca uma porcentagem isolada. Se você usou `--limit`, N é menor.
5. **Leia a matriz de confusão.** Procure o maior número fora da diagonal.
6. **Analise um erro manualmente.** O script 04 imprime a primeira resposta incorreta de cada rota, se houver. Decida se é um *erro do modelo*, um *rótulo discutível* (uma pessoa também poderia escolher o rótulo do modelo)ou um *problema na avaliação*. Por exemplo, a resposta "Acho que esta é uma pergunta de configuração" recebe a pontuação `invalid` porque sua primeira palavra é "a". O modelo pode estar certo, mas a avaliação é rigorosa.
7. **Confira a latência e o uso.** Compare a latência média e os tokens das duas rotas. A primeira chamada inclui sua autenticação, e a pergunta da ferramenta custa uma solicitação extra, então analise esses números com cuidado. Uma ferramenta também pode desviar um modelo da tarefa de classificação: na nossa execução ao vivo, uma resposta da Rota 2 recebeu a pontuação `invalid` porque o modelo chamou `lookup_lesson` em uma pergunta de classificação e respondeu com o caminho de uma lição em vez de um rótulo.
8. **Anote os resultados.** Registre a pontuação com seu denominador, o modelo e a versão do relatório de implantação, o tipo de implantação, a data e qualquer alteração feita nas instruções. Não registre uma pontuação que sua própria execução não tenha exibido. Este README não contém nenhuma, de propósito.

Lembre-se de duas limitações. Uma diferença de uma ou duas respostas entre as rotas não diz nada sobre qual delas é melhor: 20 perguntas são poucas demais, e um modelo pode responder de forma diferente a cada vez. Além disso, os scripts não ativam o rastreamento nem a avaliação do lado do serviço. O Foundry oferece ambos. Se o instrutor quiser que você os experimente, use dados fictícios ou obtidos com consentimento, remova primeiro os dados pessoais e mantenha a execução pequena. Não use um modelo como avaliador aqui, pois queremos uma pontuação que você possa verificar manualmente.

Exercícios opcionais:

* Execute o script completo duas vezes sem alterações. As pontuações mudaram? O que isso revela sobre uma única execução?
* Antes de executar, estime os tokens e o custo com base na tabela de [Custos](#cost) e na sua tabela de preços. Um dia depois, compare sua estimativa com o Azure Cost Management.
* Adicione uma palavra-chave a uma lição em `LESSONS` em `foundry_common.py`, para que `lookup_lesson` encontre um tópico do seu interesse. Depois, execute os testes offline.

## Uso responsável

* **Seu texto sai do seu computador.** Uma solicitação vai para um serviço de nuvem. Envie somente textos fictícios ou obtidos com consentimento, nunca segredos ou dados pessoais. As 20 perguntas aqui são fictícias.
* **Uma pontuação em 20 perguntas não é um benchmark.** Relate-a com seu denominador, a versão do modelo, o tipo de implantação, a data e qualquer alteração feita nas instruções.
* **Confira o texto do modelo, mesmo depois de uma chamada de ferramenta.** A ferramenta retorna um caminho de lição de uma tabela fixa, mas a frase ao redor ainda é do modelo.
* **Uma habilidade é um texto que um modelo segue.** Use apenas habilidades confiáveis, leia todos os arquivos antes de usá-las e mantenha desativados os scripts e os pedidos de aprovação, a menos que tenha analisado o que eles executam (consulte [Analise uma habilidade antes de usá-la](#review-a-skill-before-you-use-it)). Uma habilidade não garante respostas corretas: ela também pode acrescentar tokens, custos e novos erros.
* **As ferramentas precisam de proteções.** `lookup_lesson` aceita uma única string curta, lê uma tabela fixa na memória e nunca acessa arquivos nem a rede. Argumentos malformados nunca a executam. Só dê uma ferramenta a um modelo se você estiver disposto a executar quaisquer argumentos que ele enviar.
* **Não coloque segredos em arquivos.** Os scripts usam o Microsoft Entra ID, não chaves. Mantenha chaves, tokens e arquivos `.env` fora do git. O endpoint do projeto não é um segredo, mas não o publique em problemas públicos.
* **Custos e cotas compartilhados.** Todos que podem chamar uma implantação compartilham sua cota e seus custos. Avise o instrutor antes de executar o script 04 em uma aula e exclua o que criar.
* **Privilégio mínimo.** Use a função Foundry User e nunca compartilhe uma conta de proprietário.
* **Os modelos são descontinuados.** Uma implantação que funciona hoje pode parar de funcionar em uma data anunciada. Confira o [cronograma de descontinuação](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) antes de criar algo baseado em um modelo.

Para saber mais sobre como criar IA de forma responsável, consulte a [lição de Ética em IA](../../7-Ethics/README.md).

## Solução de problemas

Quando o serviço responde com um erro, os scripts imprimem intencionalmente uma explicação breve. Eles nunca imprimem seu endpoint, o corpo de uma solicitação nem o texto bruto do erro, e a explicação termina com "Nenhum outro modelo, conexão ou endpoint foi testado."

| O que você vê | O que significa | O que fazer |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (ou o mesmo para `FOUNDRY_MODEL_DEPLOYMENT`) | falta uma configuração neste terminal | execute [a Etapa 3](#step-3-set-two-environment-variables) na mesma janela |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | o ambiente virtual não está ativo ou a instalação não foi concluída | repita [a Etapa 1](#step-1-create-a-virtual-environment-and-install-the-packages) e ative o ambiente nesta janela |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | sua versão do Python está fora do intervalo compatível | crie o ambiente virtual com Python 3.11 a 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 ou 403, ou nenhuma autenticação foi encontrada | execute `az login`, peça a um proprietário que confira sua função e verifique se há `AZURE_` variáveis (da Etapa 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | o endpoint ou o nome da implantação está incorreto | copie ambos novamente do portal. O nome é o da implantação, não o do modelo |
| `The service rejected the request (HTTP 400). ...` | talvez a implantação não exista, esteja indisponível ou não possa ser usada nesta chamada. Na nossa execução ao vivo, uma referência inventada `<connection-name>/<model-name>` também gerou esta resposta | peça ajuda ao instrutor e confira se o modelo funciona com a API Responses e com ferramentas |
| `Rate or quota limit (HTTP 429). ...` | a cota da implantação foi esgotada | aguarde um minuto e tente novamente, use `--limit 5`, ou solicite mais cota |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | a solicitação não recebeu resposta | verifique sua rede, qualquer VPN ou proxy e o endpoint do projeto |
| uma mensagem que diz *conexão* em vez de *implantação* | você definiu `FOUNDRY_MODEL_DEPLOYMENT` para uma conexão de projeto, e ela está ausente, indisponível ou sem permissão | leia [`02_model_connections.md`](02_model_connections.md). O script para e não recorre a uma implantação nativa |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | a consulta não retornou nenhuma resposta utilizável. HTTP 404 significa que seu projeto não tem uma implantação com esse nome. HTTP 401 ou 403 significa que talvez sua conta não tenha permissão para ler implantações | a execução continua. Para um 404, confira o nome. Para um 401 ou 403, peça ajuda ao instrutor. Em qualquer caso, confira a implantação no portal e anote o que encontrar |
| `Stopped during <stage>.` | o script 04 identifica a etapa em que parou e, em seguida, explica a causa conforme descrito acima | corrija a causa e execute novamente |
| `The skill folder failed the offline review, so no request was sent (N problems)` | o script 05 encontrou um problema em `skills/support-triage/`, como um nome alterado, um link ou um script. Nada foi enviado ao serviço | leia cada problema exibido, corrija o arquivo ou restaure-o com `git checkout -- skills`. Não desative as verificações |
| `The model never called a skill tool, so the skill had no effect on this run.` | o modelo respondeu apenas com base na rubrica, o que é permitido. Uma skill é oferecida, não imposta | nada está quebrado. Leia a pontuação como uma execução sem skill. Tente novamente ou leia a pergunta para ver se ela se encaixa na descrição da skill |
| `WARNING: could not delete the disposable agent '<name>' ...` | a limpeza falhou, então o agente ainda pode existir | exclua-o no portal do Foundry. Os agentes criados por este extra começam com `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) ou `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | o modelo respondeu sem usar a ferramenta | às vezes, os modelos fazem isso. Execute novamente e relate o resultado como ele ocorreu. Um modelo que nunca chama ferramentas não é adequado para este laboratório |
| `N answers did not end normally: ...` | o serviço interrompeu algumas respostas antes da hora, então a pontuação pode estar abaixo do real | leia o motivo exibido e tente novamente |
| o Agent Framework registra um aviso sobre declarações de ferramentas (Rota 2) | esperado; consulte [Como ler a saída](#how-to-read-the-output) | nada a fazer |
| o PowerShell se recusa a executar `Activate.ps1` | a execução de scripts está restrita no seu computador | execute o Python diretamente do ambiente: `.venv\Scripts\python.exe 01_first_response.py` |
| uma primeira inicialização lenta | os pacotes são grandes | aguarde. Em algumas de nossas execuções offline, cada inicialização levou de 30 a 60 segundos em um computador Windows ocupado. Em nossa execução ao vivo, o script 01 levou cerca de 10 segundos no total |

## O que testamos e o que não testamos

| O quê | Status | Detalhes |
|---|---|---|
| Os testes offline em `tests/` | **Executado** | todos passam no Windows com Python 3.11, 3.12, 3.13 e 3.14: na versão 3.13.14 em nosso ambiente de laboratório e nas outras versões em um novo ambiente virtual criado a partir de `requirements.txt`. Eles verificam os formatos das solicitações, o avaliador, as proteções da ferramenta, a limpeza e este README em relação a um serviço fictício. Um teste, a comparação do conjunto de dados com o extra do Foundry Local, é ignorado quando essa pasta está ausente |
| Script 01, a primeira resposta | **Executado por completo** | uma execução ao vivo contra um projeto do Foundry com uma implantação GlobalStandard gpt-5.4-mini, em 2026-12-11, usando uma implantação nativa: 2 solicitações, 1 chamada ao modelo, cerca de 10 segundos, status da resposta `completed`. O relatório da implantação correspondia à implantação, e a `Model:` linha exibiu o nome da implantação |
| A listagem da parte 2 de `02_model_connections.md` | **Executado por completo** | 2 solicitações somente de leitura. A lista de implantações mostrou nossa implantação com o modelo, a versão e o tipo; a lista de conexões estava vazia. A conta tinha funções mais abrangentes do que Foundry User, portanto isso não demonstra o que alguém com apenas a função Foundry User consegue ler |
| Script 03, o agente de prompt | **Executado por completo** | 6 solicitações, 3 chamadas ao modelo, cerca de 24 segundos (a criação do agente levou cerca de 11 segundos). A versão armazenada usou a implantação, a interação de ida e volta com a ferramenta funcionou, o agente foi excluído e uma consulta posterior não encontrou nenhum agente nosso restante |
| Script 04 com `--limit 5` | **Executado (teste rápido)** | 18 solicitações, 14 chamadas ao modelo, cerca de 36 segundos. Ambas as rotas acertaram 4 de 5 |
| Script 04, todas as 20 perguntas | **Executado por completo** | 49 solicitações, 45 chamadas ao modelo (a tabela de custos apresenta os mínimos), cerca de 78 segundos, cerca de 12.400 tokens. A Rota 1 acertou 18 de 20 e a Rota 2 acertou 17 de 20, com uma `invalid` resposta (consulte [Exercício de avaliação](#evaluation-exercise)). Esta é uma única execução: as pontuações não mostram qual rota é melhor |
| Script 05 com `--limit 5` | **Executado (teste rápido)** | uma execução ao vivo no Python 3.13.14 contra uma implantação do mesmo tipo, em 2026-12-12, com duração aproximada de 32 segundos: 13 chamadas ao modelo (5 na execução A, 8 na execução B) além da consulta da implantação; não restou nada na lista de agentes do projeto. O modelo carregou a skill para 3 das 5 perguntas. Ambas as execuções acertaram 4 de 5 e cometeram o mesmo erro, então esta execução não mostra se a skill ajuda. A execução B usou 6.706 tokens de entrada, contra 624 na execução A. O Script 05 com todas as 20 perguntas não foi **executado** |
| Um nome de implantação incorreto ou uma referência de conexão inventada | **Executado** | um nome de implantação desconhecido retornou HTTP 404, e uma `<connection-name>/<model-name>` referência inventada retornou HTTP 400 (conexão não encontrada). Os scripts 01, 03 e 04 pararam com as mensagens em [Solução de problemas](#troubleshooting). O script 03 ainda excluiu seu agente, e o script 04 não tentou a Rota 2 nem outro modelo |
| Uma conexão de projeto real e a parte A de `02_model_connections.md` | **Não executado** | nosso projeto não tinha nenhuma conexão, então só foi testada uma referência inventada |
| Foundry User como única função | **Não verificado** | a conta que usamos para a execução ao vivo também tinha funções mais abrangentes. A recomendação do Microsoft Learn é a única evidência de que Foundry User é suficiente |
| Argumentos de ferramenta malformados, ao vivo | **Não executado** | não conseguimos fazer um modelo real enviá-los. Os testes offline verificam que eles nunca executam a ferramenta |
| HTTP 429 (cota) | **Não executado** | isso exige uma implantação com uma cota baixa |
| Qualquer outro modelo ou tipo de implantação | **Não executado** | a execução ao vivo usou uma única implantação |
| A verificação do ciclo de vida do modelo em nossa execução ao vivo | **Reprovado** | em 2026-12-11, a verificação do ciclo de vida do curso (`etc/model-preflight`) reprovou esta implantação como amostra de longa duração. O Microsoft Learn informa a data de aposentadoria do modelo (2027-09-21) mas não uma data de descontinuação, e a política determina que a etapa de descontinuação, após a qual apenas os clientes existentes podem usar um modelo, ocorre 12 meses após o lançamento, por volta de 2027-03-17. Isso está dentro dos seis meses exigidos por este curso. Também não consultamos a política de atualização da implantação. Por isso, o extra não indica qual modelo você deve implantar: execute a verificação no modelo que escolher |
| Todo o restante que descreve o comportamento ao vivo | **Não executado** | vem do Microsoft Learn e do código-fonte do pacote instalado |
| Os scripts em um projeto real com Python 3.11, 3.12 e 3.14 | **Não executado** | executamos os testes offline nessas versões, mas não os scripts. Nossa execução ao vivo usou Python 3.13.14 no Windows |
| macOS e Linux | **Não executado** | os comandos bash foram adaptados dos comandos do PowerShell e não foram executados |
| As etapas do portal e os nomes das funções | **Não executado** | vêm da nossa leitura do Microsoft Learn. Não navegamos pelo portal, e os nomes dos menus mudam |
| Versões mais recentes dos pacotes | **Não executado** | há versões mais recentes do que as fixadas em `requirements.txt`. Atualize somente depois de executar novamente os testes offline |

## Executar os testes offline

Os testes em `tests/` não precisam de conta, autenticação nem rede. Eles usam credenciais e um serviço fictícios no mesmo processo e verificam cada solicitação criada pelos scripts: o caminho do endpoint, os campos do corpo, que a rota Responses do projeto não contém `api-version`, o esquema da ferramenta e a fixação da versão do agente. Eles também verificam o avaliador, as proteções da ferramenta e a limpeza, além de confirmar que este README e `02_model_connections.md` estão de acordo com o código: as mensagens citadas, a tabela de custos, as versões fixadas e o script de listagem da parte 2.

```text
python -m unittest discover -s tests
```

Execute-o nesta pasta, com o ambiente virtual ativado. Em nossas execuções, levou cerca de 8 segundos em um computador pouco ocupado e vários minutos em um computador muito ocupado, principalmente porque o Python carrega os pacotes grandes. Você deverá ver `OK` no final. Um teste, que compara o conjunto de dados com a cópia do extra do Foundry Local, é ignorado quando essa pasta está ausente.

A aprovação nesses testes mostra que o *código* cria as solicitações que esperamos. Ela **não** demonstra que um serviço real do Foundry as aceita: a execução ao vivo na tabela acima é uma verificação separada e cobre apenas o que a tabela informa.

## Arquivos nesta pasta

| Arquivo | O que é |
|---|---|
| `README.md` | esta lição |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | consulta uma implantação e, em seguida, envia um prompt pela API Responses |
| [`02_model_connections.md`](02_model_connections.md) | guia do instrutor e exercício de leitura para alunos sobre implantações nativas e conexões de projeto |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | cria, chama e exclui um agente de prompt descartável |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | executa as mesmas perguntas por duas rotas do Agent Framework e as compara |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | opcional: executa as mesmas perguntas com e sem uma skill de agente somente de texto |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | as verificações offline de uma pasta de skill (somente biblioteca padrão, sem rede). O script 05 a executa antes de qualquer solicitação |
| [`skills/`](skills/support-triage/SKILL.md) | a skill usada pelo script 05: `support-triage/SKILL.md` e `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | auxiliares compartilhados pelos scripts: as instruções, o avaliador, a ferramenta e as mensagens de erro. Não fazem chamadas de rede |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 perguntas inventadas com rótulos de referência, o mesmo arquivo usado no extra do Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | as versões exatas dos pacotes que testamos |
| `tests/` | os testes offline |

## Referências

* [Configurar recursos do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Controle de acesso baseado em função para o Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Visão geral do SDK do Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Início rápido da API Responses](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Início rápido do agente de prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Modelos conectados](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry como provedor de modelos](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: skills de agente](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), que inclui um link para a especificação aberta Agent Skills
* [Cotas](https://learn.microsoft.com/azure/foundry/how-to/quota) e [disponibilidade por região](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Tipos de implantação](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) e [cobrança de taxa de transferência provisionada](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Conceitos de cobrança](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [estimar custos](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) e [gerenciar custos](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Cronograma de aposentadoria de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Instalar a CLI do Azure](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Próximos passos

* Leia [`02_model_connections.md`](02_model_connections.md) se você pulou essa parte.
* Veja como um modelo no seu próprio computador se compara, com [Foundry Local](../X2-FoundryLocal/README.md).
* Leia a aula do curso sobre [Ética em IA](../../7-Ethics/README.md), e mantenha os hábitos do exercício de avaliação: informe o denominador, revise um erro manualmente e nunca invente uma pontuação.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->