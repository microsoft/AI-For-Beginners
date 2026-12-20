# Ligações de modelos: implementação nativa ou ligação a outro modelo?

> **Validado em tempo real num projeto Foundry com uma implementação GlobalStandard gpt-5.4-mini, 2026-12-11**, apenas para a Parte B: o script de listagem foi executado uma vez, de facto. **Não validado em tempo real:** Parte A (o guia do instrutor e os passos do portal), uma ligação real ao projeto e Foundry User como única função. Consulte [README.md](README.md) para o suplemento completo e o final deste guia para saber o que continua por verificar.

Bem-vindo! Todos os laboratórios desta pasta enviam texto para um **modelo** que é executado na nuvem. O seu código nunca diz «utilize este ficheiro de modelo». Indica algo que existe no seu projeto Foundry, e o projeto trata do resto. Este guia explica os dois tipos de nomes que pode utilizar e ajuda-o a decidir qual é seguro para uma aula.

Tem duas partes:

* **Parte A** destina-se ao *instrutor*: a pessoa que prepara o projeto Foundry e decide que modelos a turma pode utilizar.
* **Parte B** destina-se ao *aluno*: exercício curto, **só de leitura** . Apresenta o que o seu projeto contém, para que consiga distinguir os dois tipos de nomes. Não altera nada.

Pode ler a Parte B sem fazer a Parte A e não precisa de executar nenhum script para aprender com esta página.

## Duas formas de um modelo chegar ao seu código

Algumas palavras utilizadas neste guia:

| Termo | O que significa aqui |
|---|---|
| **implementação** | uma cópia de um modelo com nome e pronta a utilizar no recurso Foundry do seu projeto. O seu código utiliza o *nome*, da implementação, escolhido por alguém, e não o nome do próprio modelo |
| **ligação** | uma referência guardada no seu projeto para algo externo, por exemplo, um modelo já implementado noutro recurso Foundry, num recurso Azure OpenAI ou por trás de um gateway. O projeto guarda o endereço e os dados de início de sessão, para que o seu código não |
| **âmbito** | quem pode utilizar uma ligação: apenas um projeto (*âmbito do projeto*), ou todos os projetos no mesmo recurso (*âmbito do recurso*) |
| **backend** | o serviço que realmente executa o modelo por trás de um nome |
| **gateway** | um serviço que se interpõe diante de um ou mais backends e lhes atribui um endereço único. O Azure API Management é um exemplo |
| **alias** | um nome que um gateway atribui a um modelo para o qual encaminha pedidos. Por trás de um alias, o gateway decide que backend responde |
| **identidade gerida** | uma identidade que o Azure atribui ao seu projeto, para que este possa chamar outros serviços do Azure sem palavra-passe nem chave |
| **só de leitura** | lê informações e não altera nada |

Este suplemento apresenta dois percursos, lado a lado:

| | Implementação nativa | Ligação do projeto |
|---|---|---|
| O que é | um modelo implementado no recurso Foundry do seu projeto | uma ligação a um modelo já implementado noutro local |
| O que configura em `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Para um gateway, `<model-name>` é o alias selecionado para a ligação |
| `01_first_response.py` | procura a implementação (só de leitura), apresenta o modelo, a versão e o tipo de implementação e, em seguida, faz uma pergunta | apresenta uma nota, ignora a pesquisa e faz a pergunta na mesma. Se o serviço a recusar, o script termina com essa resposta |
| `03_prompt_agent.py` e `04_agent_framework.py` | guarde o nome no agente e leia-o de volta: «utiliza a implementação do modelo '...'» | guarde a referência e leia-a de volta: «utiliza a ligação do projeto '...'» (modelo '...')" |
| Quem é responsável por todo o ciclo de vida do modelo | o proprietário do seu recurso Foundry | o proprietário do destino, que pode ser outra pessoa ou equipa |
| O que pode mudar sem que faça nada | a quota e a data de retirada do modelo | esses dois aspetos, além de uma chave renovada, uma permissão revogada, uma implementação eliminada ou um alias que agora aponta para outro modelo |

No Learn, o segundo percurso é designado por *modelo ligado* (antes era designado por *modelo ligado pelo administrador*). Existem outros tipos de ligações, como uma ligação a um serviço de pesquisa, que não são relevantes para este guia.

## Parte A: Guia do instrutor

Leia esta parte antes de pedir a uma turma que utilize uma ligação. Se só pretender utilizar o percurso nativo, avance para a Parte B.

### A1. Comece pela implementação nativa

Utilize uma implementação nativa, a menos que tenha um motivo para não o fazer. Uma ligação justifica o trabalho adicional quando o modelo de que precisa está *já* implementado noutro local, por exemplo, num recurso Azure OpenAI que a sua organização já utiliza ou por trás de um gateway controlado pela sua organização. Uma implementação nativa é mais simples e permite-lhe controlar todo o respetivo ciclo de vida.

### A2. Criar a ligação (Apenas para instrutores)

**Um script de aluno nunca deve criar nem alterar uma ligação**, e um bloco de notas utilizado numa aula nunca deve configurar infraestrutura partilhada. As ligações são da responsabilidade das pessoas que gerem o projeto e o destino. Crie uma no portal Foundry (os nomes dos menus mudam, por isso siga a página do Learn nas Referências se os seus forem diferentes):

1. Inicie sessão em <https://ai.azure.com> e certifique-se de que o botão de alternar **Novo Foundry** está ativado.
2. Abra o projeto e selecione **Ligações**. (**Modelos > Ligações** apresenta as ligações de modelos.)
3. Selecione **Adicionar ligação**, e, em seguida, **Modelo**.
4. Selecione a origem. Para uma turma, **Microsoft Foundry**, **Azure OpenAI** e **AI Gateway** são as origens abrangidas por este guia. A origem **OpenAI** — (um endereço compatível com OpenAI e uma chave —) e a origem **Serverless Model (em pré-visualização)** não são opções predefinidas aqui.
5. Selecione o **âmbito mínimo**. Utilize o *âmbito do projeto*, para que apenas o projeto da turma possa utilizar a ligação. Uma ligação com *âmbito do recurso* fica disponível para todos os projetos desse recurso, que podem incluir outras turmas.
6. Selecione **apenas os modelos ou aliases de que a turma precisa.** O Learn pede «pelo menos um modelo ou alias compatível com o protocolo e as ferramentas do agente». Para este suplemento, isso significa o protocolo Responses e a chamada de (funções) .
7. Conceda à identidade gerida do seu projeto acesso ao destino. Peça ao proprietário do destino a **função com os privilégios mínimos que permita apenas chamar o modelo**, nunca Owner nem Contributor. A página do Learn não indica nenhuma função para este passo, pelo que este guia também não o faz.

Se puder escolher, prefira o Microsoft Entra ID (a identidade gerida do projeto) em vez de uma chave. Uma chave ignora as verificações de funções e é mais um segredo a proteger. Se a ligação contiver uma chave, deixe-a onde está: não a copie para um script, um bloco de notas, um `.env` ficheiro ou este repositório.

### A3. Decidir se deve aceitar a ligação

Verifique cada linha. Se alguma verificação falhar, **rejeite a ligação**.

| Verificação | Rejeite-a quando | Como verificar |
|---|---|---|
| Âmbito | for mais abrangente do que o necessário para a turma (a ligação tiver âmbito do recurso e puder ser utilizada por outros projetos nesse recurso), ou estiver num projeto diferente do projeto dos alunos | o portal apresenta o âmbito. Abra a ligação a partir do projeto dos alunos |
| Destino | o projeto não conseguir aceder ao destino ou o proprietário do destino não tiver concedido acesso à identidade gerida | o pedido de teste no A4 falhar com uma resposta de início de sessão, permissão ou recurso não encontrado. Não tente «resolver» o problema com uma chave que não lhe foi fornecida |
| Protocolo | o modelo ou alias selecionado não for compatível com o protocolo **Responses** utilizado pelos laboratórios, ou não for compatível com chamadas de ferramentas | Verificação do próprio Learn: envie um pedido simples e, em seguida, teste as chamadas de ferramentas (A4). Para um gateway, o URL base termina em `/openai/v1`, sem nome de implementação no caminho e sem `api-version` |
| Backend | não conseguir identificar o modelo, a versão e a região reais por trás dele, ou o proprietário não se comprometer a mantê-lo disponível durante pelo menos seis meses após a aula | pergunte por escrito ao proprietário do destino. Um alias ou uma chave que seja renovada pode alterar as respostas sem qualquer mudança no seu projeto |
| Encaminhamento | o gateway escolher o backend por si (encaminhamento opaco) ou recorrer a outro modelo quando um falhar | peça as regras de encaminhamento. Se não conseguir confirmar que um dos backends é possível, rejeite a ligação |
| Avaliador | um **avaliador baseado num modelo** (um modelo que atribui uma pontuação às respostas de outro modelo) que adicione ao exercício de avaliação ser acedido através de uma ligação que não passe estas verificações | a pontuação deste suplemento é calculada com Python simples (uma correspondência exata) e não precisa de avaliador. Se adicionar um, tem de permanecer disponível durante os mesmos seis meses que o modelo que avalia |
| Funcionalidades | um passo do laboratório precisar de memória de agente, guardrails, Foundry IQ, otimização de agentes, geração de dados sintéticos, áudio em tempo real ou um modelo de decisão com visão | o Learn indica que estas funcionalidades não são compatíveis com modelos ligados. Não as inclua na aula |

> **Uma ligação bem-sucedida, por si só, não significa que o modelo esteja aprovado.** Uma ligação mostra que o seu projeto consegue aceder a algo. Não indica que modelo responde, se esse modelo ainda existirá daqui a seis meses, quem paga por ele nem que quota se aplica. Este guia não verificou como é faturado um modelo ligado, por isso pergunte ao proprietário do destino.

### A4. Testar um pedido e, em seguida, a ferramenta, separadamente

Defina as duas variáveis de ambiente conforme indicado em [README.md](README.md), passo 3, mas utilize a referência da ligação como modelo:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Analise o resultado em duas partes distintas:

1. **Um pedido.** A linha `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` mostra que o agente guardou a sua referência e que o projeto a devolveu. As linhas seguintes mostram a pergunta identificada, por exemplo, `The agent answered 'setup', which counts as: setup`. Trata-se de uma resposta a um pedido através da ligação.
2. **O contrato da ferramenta.** As linhas `Tool call: lookup_lesson(...)` e `The answer contains the lesson path the tool returned: yes` mostram que o modelo pediu a função, o seu código verificou os argumentos e executou-a, e o modelo utilizou o resultado. Um modelo pode responder a um pedido simples e, ainda assim, falhar nas chamadas de ferramentas, por isso esta é uma verificação separada.

Se qualquer uma das partes falhar, a ligação não está pronta para a turma. O script envia cerca de três pedidos ao modelo. O Learn também sugere o Agent Playground no portal para fazer as mesmas duas verificações.

### A5. Se algo falhar, pare

Os scripts apresentam uma mensagem breve e terminam. A mensagem acaba com «Não foi tentado nenhum outro modelo, ligação ou ponto final». Deve fazer o mesmo: corrigir a ligação ou escolher outro percurso aprovado e informar os alunos. Nunca:

* direcione um script para o endereço do próprio backend, pois isso contorna o gateway e tudo o que este impõe;
* copie uma chave do destino para um script, um bloco de notas ou uma variável de ambiente;
* transmita o token de início de sessão do próprio aluno a um modelo ligado ou a um gateway (o Learn alerta para este risco no caso de ferramentas que atuam em nome de um utilizador, e nenhum dos scripts aqui o faz);
* permita que o código tente silenciosamente utilizar outro modelo quando um falhar.

Não foi verificado o que o serviço real devolve quando uma ligação é eliminada ou fica inacessível. Os scripts respondem aos códigos 400, 401, 403, 404 e 429 com uma indicação específica e a qualquer outro estado HTTP com «O serviço respondeu com HTTP ...» e a mesma frase final.

### A6. Gateways e utilização do seu próprio modelo: apenas para extensões do instrutor

Um gateway ou a opção **traga o seu próprio modelo** (utilizar um modelo alojado por outra pessoa)não fazem parte do percurso dos alunos. Se adicionar um destes elementos:

* **Comprove todos os backends** que o gateway pode utilizar: o modelo, a versão e a região, se é compatível com o protocolo Responses e se suporta chamadas de ferramentas. Rejeite o encaminhamento opaco, o recurso automático a outro modelo e qualquer alias que não consiga associar a um backend identificado.
* Envie o endereço de execução completo do gateway, nunca o do backend. Para Responses, o Learn indica que se deve utilizar um URL base terminado em `/openai/v1`, sem o nome da implementação no caminho e sem `api-version`.
* Mantenha as ligações **Serverless Model** , que estão em pré-visualização, fora da aula, a menos que a sua equipa tenha aceitado esse risco.
* Não baseie os passos do laboratório numa funcionalidade não suportada por modelos ligados (consulte a última linha do A3).

### A7. O que registar

Mantenha um registo breve **fora do repositório**: da data, do nome do projeto (não do respetivo ponto final), do nome, da origem e do âmbito da ligação, do proprietário do destino e do modelo, da versão e da região do backend *conforme indicados pelo proprietário*, da data de retirada, do protocolo que testou, do resultado de `03_prompt_agent.py`e do que não verificou. Nunca registe chaves, tokens, pontos finais, IDs de inquilino ou de subscrição, nem mensagens reais dos alunos.

## Parte B: Exercício do aluno (Só de leitura)

Neste exercício, enumera o que o teu projeto contém e identifica quais os modelos *nativos* e quais são acedidos através de uma *ligação*. Precisas da configuração indicada em [README.md](README.md), passos 1 a 3 (os pacotes, o início de sessão e as variáveis de ambiente). Este script apenas lê informações `FOUNDRY_PROJECT_ENDPOINT`, por isso funciona mesmo antes de escolher uma implementação.

### B1. Guardar o script

Guarda isto como `list_models.py` nesta pasta, ao lado de `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

O que o script faz, por palavras: inicia sessão com `DefaultAzureCredential` (a tua `az login` sessão), abre o teu projeto e faz dois pedidos de **leitura** , um para implementações e outro para ligações. Cada lista fica no seu próprio `try`, por isso, se uma das listas não estiver autorizada, continuas a ver a outra. Imprime os nomes e tipos das ligações e *nada mais sobre elas*: o endereço, as credenciais e os metadados de uma ligação podem conter segredos, e o script nunca pede credenciais ao serviço.

Executámos este script uma vez num projeto real. Enviou dois `GET` pedidos `GET` pedidos

### B2. Executar

```powershell
python list_models.py
```

O resultado abaixo provém do simulador offline em `tests/`. Os nomes são inventados para o teste e não provêm de um projeto real. Na nossa execução em direto, a lista real tinha as mesmas colunas: uma implementação nativa com o respetivo modelo, versão e `GlobalStandard` tipo, e uma lista de ligações vazia.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Interpretar o resultado

* **nome** é o que o teu código coloca em `FOUNDRY_MODEL_DEPLOYMENT` para uma implementação nativa.
* **modelo** e **versão** são aquilo que o teu projeto indica estar por trás desse nome. `not reported` significa que o projeto não indicou, o que não é o mesmo que «nada».
* **tipo de implementação** indica como a implementação é alojada e faturada. `Standard` e `GlobalStandard` são exemplos.
* **ligação** é `none (native)` para uma implementação nativa. Um nome significa que a implementação é fornecida através dessa ligação.
* **Ligações** mostram apenas um nome e um tipo. A lista não mostra que modelos uma ligação expõe. Pergunta ao teu instrutor ou abre **Modelos > Ligações** no portal.

Dois resultados são válidos e não são erros:

* `could not list: Sign-in or permission problem ...` significa que a tua função poderá não ter permissão para ler essa lista. Escreve «não permitido» na tabela abaixo e continua. (Ambas as listas funcionaram na nossa execução em direto, mas a conta tinha funções mais abrangentes do que Foundry User, por isso NÃO ESTÁ VERIFICADO que funções podem listar implementações ou ligações.)
* Uma lista de ligações vazia significa que o teu projeto não tem ligações.

Todos os erros de serviço explicados por estes scripts terminam com a frase `No other model, connection or endpoint was tried.` Algumas dessas mensagens mencionam `FOUNDRY_MODEL_DEPLOYMENT`, que este script não utiliza. Ignora essa parte aqui.

### B4. Preencher a tabela e responder

Copia esta tabela e preenche uma linha para cada implementação que viste:

| Nome | Nativa ou ligada? | O que colocaria em `FOUNDRY_MODEL_DEPLOYMENT` | Quem é o proprietário do modelo? |
|---|---|---|---|
| | | | |

Depois responde pelas tuas próprias palavras:

1. Quais as implementações que são nativas e como o podes saber?
2. Algum nome de implementação identifica uma ligação? O que te diz isso sobre onde é executado o respetivo modelo?
3. Para cada um dos dois caminhos, que cadeia exata definirias em `FOUNDRY_MODEL_DEPLOYMENT`, e onde obterias cada parte?
4. Quem é o proprietário do modelo por trás de uma ligação? Indica duas coisas que esse proprietário poderia fazer sem que te apercebesses do teu lado.

### B5. Prever, não executar

Definis `FOUNDRY_MODEL_DEPLOYMENT` como referência a uma ligação e, em seguida, executas `01_first_response.py`. O que imprime o script *antes* de enviar o pedido? Que pedido **não** envia? O que acontece se o serviço recusar a referência? Escreve a tua previsão e, em seguida, compara-a com a chave de respostas.

### Chave de respostas para instrutores

| Pergunta | Resposta |
|---|---|
| B4.1 | As linhas em que a coluna da ligação indica `none (native)` |
| B4.2 | Uma ligação identificada pelo nome significa que a implementação é fornecida através dessa ligação, pelo que o modelo é executado no destino, não no teu recurso. Um resultado vazio não prova nada: não verificámos que o serviço lista modelos ligados desta forma |
| B4.3 | Nativa: `<your-deployment-name>`. Ligação: `<connection-name>/<model-name>`. O nome do modelo, ou o alias do gateway, é fornecido pelo instrutor ou por **Modelos > Ligações** no portal, porque a listagem não o mostra |
| B4.4 | O proprietário do destino. Poderia eliminar a implementação, rodar uma chave, retirar o acesso do projeto, mover um alias para outro modelo ou descontinuar o modelo. Um pedido recusado surge como erro, mas um alias que aponta silenciosamente para outro modelo não, razão pela qual A3 pede que o backend seja indicado por escrito |
| B5 | Imprime a nota "`FOUNDRY_MODEL_DEPLOYMENT` parece uma ligação de projeto ('<connection-name>/<model-name>')", não um nome de implementação, por isso este script não a procura ... **nenhuma** consulta de implementação. Em seguida, envia o pedido com a referência como modelo. Se o serviço a recusar, o script imprime o erro explicado e para, indicando que não foi tentado nenhum outro modelo, ligação ou ponto final. Na nossa execução em direto, uma referência inventada foi recusada com HTTP 400 (ligação não encontrada)", o que mostra que o serviço interpreta a parte antes da barra como nome de ligação. Não foi testada uma ligação real |

## O que este guia não verificou

| Não verificado | Porque é importante |
|---|---|
| Que o percurso Responses no ponto final do projeto aceita uma referência real `<connection-name>/<model-name>` quando lhe é chamado diretamente (`01_first_response.py`) | o nosso projeto não tinha nenhuma ligação. Uma referência inventada foi interpretada como nome de ligação e recusada com (HTTP 400), tanto neste percurso direto como quando foi invocado um agente (`03_prompt_agent.py`). `03_prompt_agent.py` e `04_agent_framework.py` armazenam a referência num agente, que é a utilização documentada |
| Que uma implementação fornecida através de uma ligação indica o nome da ligação na lista | o SDK tem um campo `connection_name` , mas a lista real que vimos não tinha nenhuma implementação ligada |
| O código de estado real de uma ligação eliminada ou inacessível | uma ligação inventada devolveu HTTP 400. Para uma ligação real que tenha sido eliminada ou não possa ser alcançada, os scripts tratam-na de forma segura, mas a indicação exata poderá ser diferente |
| Que funções podem listar implementações e ligações | A Parte B poderá mostrar `could not list` |
| Como é faturada a utilização de um modelo ligado e que quota se aplica | pergunta ao proprietário do destino |
| Que função o destino tem de conceder à identidade gerida do projeto | a página Learn não indica nenhuma |

## Referências

* [Modelos ligados para agentes (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Controlo de acesso baseado em funções para o Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Calendário de descontinuação de modelos (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Que SDK e ponto final utilizar (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Voltar ao README do extra](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->