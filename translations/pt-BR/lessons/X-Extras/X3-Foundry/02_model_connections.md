# Conexões de modelos: uma implantação nativa ou uma conexão com outro modelo?

> **Validado ao vivo em um projeto Foundry com uma implantação GlobalStandard gpt-5.4-mini, em 2026-12-11**, somente para a Parte B: o script de listagem foi executado uma vez de verdade. **Não validado ao vivo:** Parte A (o guia do instrutor e as etapas do portal), uma conexão real com o projeto e Foundry User como única função. Consulte [README.md](README.md) para ver todo o material extra e o final deste guia para saber o que continua sem verificação.

Boas-vindas! Cada laboratório nesta pasta envia texto para um **modelo** que é executado na nuvem. Seu código nunca diz "use este arquivo de modelo". Ele indica algo que existe no seu projeto Foundry, e o projeto resolve o restante. Este guia explica os dois tipos de nomes que você pode usar e ajuda a decidir qual é seguro para uma turma.

Ele tem duas partes:

* **Parte A** é para o *instrutor*: a pessoa que prepara o projeto Foundry e decide quais modelos a turma pode usar.
* **Parte B** é para o *aluno*: um exercício curto, **somente leitura** . Ele lista o que há no seu projeto para que você consiga distinguir os dois tipos de nomes. Ele não altera nada.

Você pode ler a Parte B sem fazer a Parte A, e não precisa executar nenhum script para aprender com esta página.

## Duas maneiras de um modelo chegar ao seu código

Algumas palavras usadas neste guia:

| Termo | O que significa aqui |
|---|---|
| **implantação** | uma cópia nomeada e pronta para uso de um modelo dentro do recurso Foundry do seu projeto. Seu código usa o *nome*, da implantação, escolhido por alguém, e não o nome do próprio modelo |
| **conexão** | um link armazenado no seu projeto para algo externo, por exemplo, um modelo já implantado em outro recurso Foundry, em um recurso Azure OpenAI ou por trás de um gateway. O projeto mantém o endereço e os dados de entrada, para que seu código não |
| **escopo** | quem pode usar uma conexão: apenas um projeto (*escopo do projeto*), ou todos os projetos no mesmo recurso (*escopo do recurso*) |
| **back-end** | o serviço que realmente executa o modelo por trás de um nome |
| **gateway** | um serviço diante de um ou mais back-ends que fornece um endereço único para eles. O Azure API Management é um exemplo |
| **alias** | um nome que um gateway atribui a um modelo para o qual encaminha solicitações. Por trás de um alias, o gateway decide qual back-end responde |
| **identidade gerenciada** | uma identidade que o Azure fornece ao seu projeto para que ele possa chamar outros serviços do Azure sem senha nem chave |
| **somente leitura** | lê informações e não altera nada |

Este material extra ensina dois caminhos, lado a lado:

| | Implantação nativa | Conexão do projeto |
|---|---|---|
| O que é | um modelo implantado no recurso Foundry do seu projeto | um link para um modelo que já está implantado em outro lugar |
| O que você define em `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Para um gateway, `<model-name>` é o alias selecionado para a conexão |
| `01_first_response.py` | procura a implantação (somente leitura), imprime seu modelo, versão e tipo de implantação e, em seguida, faz uma pergunta | imprime uma observação, ignora a consulta e ainda faz a pergunta. Se o serviço recusar, o script para e mostra essa resposta |
| `03_prompt_agent.py` e `04_agent_framework.py` | armazena o nome no agente e o lê de volta: "usa a implantação do modelo '...'" | armazena a referência e a lê de volta: "usa a conexão do projeto '...'" (modelo '...')" |
| Quem controla todo o ciclo de vida do modelo | o responsável pelo seu recurso Foundry | o responsável pelo destino, que pode ser outra pessoa ou equipe |
| O que pode mudar sem que você faça nada | a cota e a data de desativação do modelo | esses dois itens, além de uma chave rotacionada, uma permissão revogada, uma implantação excluída ou um alias que agora aponta para outro modelo |

O Learn chama o segundo caminho de *modelo conectado* (antes, chamava *modelo conectado pelo administrador*). Existem outros tipos de conexão, como uma conexão com um serviço de pesquisa, mas eles não têm relação com este guia.

## Parte A: Guia do instrutor

Leia esta parte antes de dizer à turma para usar uma conexão. Se você quiser apenas o caminho nativo, pule para a Parte B.

### A1. Comece com a implantação nativa

Use uma implantação nativa, a menos que haja um motivo para não fazê-lo. Uma conexão vale o trabalho extra quando o modelo de que você precisa está *já* implantado em outro lugar, por exemplo, em um recurso Azure OpenAI que sua organização já executa ou por trás de um gateway controlado pela sua organização. Uma implantação nativa é mais simples, e você controla todo o ciclo de vida dela.

### A2. Crie a conexão (Somente para instrutores)

**Um script de aluno nunca deve criar nem alterar uma conexão**, e um notebook de sala de aula nunca deve configurar uma infraestrutura compartilhada. As conexões são responsabilidade das pessoas que administram o projeto e o destino. Crie uma no portal Foundry (os nomes dos menus mudam; se forem diferentes no seu caso, siga a página do Learn indicada em Referências):

1. Entre em <https://ai.azure.com> e confirme se a opção **New Foundry** está ativada.
2. Abra seu projeto e selecione **Conexões**. (**Modelos > Conexões** mostra as conexões de modelos.)
3. Selecione **Adicionar conexão**, e depois **Modelo**.
4. Escolha a origem. Para uma turma, **Microsoft Foundry**, **Azure OpenAI** e **AI Gateway** são as origens abordadas neste guia. A origem **OpenAI** (um endereço compatível com OpenAI e uma chave) (e a origem) Serverless Model **em versão prévia (não são opções padrão aqui.)** Escolha o
5. escopo mínimo **Use**. o escopo do projeto *para que somente o projeto da turma possa usar a conexão. Uma conexão com*, escopo do recurso *fica disponível para todos os projetos nesse recurso, o que pode incluir outras turmas.* Selecione
6. somente os modelos ou aliases de que a turma precisa **O Learn exige "pelo menos um modelo ou alias compatível com o protocolo e as ferramentas do seu agente". Neste material extra, isso significa o protocolo Responses e chamadas de.** função (.) Conceda à identidade gerenciada do seu projeto acesso ao destino. Peça ao responsável pelo destino a
7. função de menor privilégio que permita apenas chamar o modelo **nunca Owner nem Contributor. A página do Learn não especifica uma função para esta etapa, então este guia também não o faz.**, Se puder escolher, prefira a ID do Microsoft Entra

a identidade gerenciada do projeto (em vez de uma chave. Uma chave contorna as verificações de função e é mais um segredo a proteger. Se a conexão tiver uma chave, deixe-a onde está: não a copie para um script, um notebook, um) arquivo ou este repositório. `.env` A3. Decida se deve aceitá-la

### Verifique cada linha. Se alguma verificação falhar,

rejeite a conexão **Verificação**.

| Rejeite quando | Como descobrir | Escopo |
|---|---|---|
| for mais amplo do que o da turma | uma conexão com escopo do recurso que outros projetos no recurso podem usar (, ou estiver em um projeto diferente daquele dos alunos)o portal mostra o escopo. Abra a conexão no projeto dos alunos | Destino |
| o projeto não conseguir acessar o destino ou o responsável pelo destino não tiver concedido acesso à identidade gerenciada | o prompt de teste em A4 falhar com uma resposta de autenticação, permissão ou recurso não encontrado. Não tente "corrigir" isso com uma chave que não recebeu | Protocolo |
| o modelo ou alias selecionado não for compatível com o protocolo | Responses **usado pelos laboratórios ou não for compatível com chamadas de ferramentas** Verificação do próprio Learn: envie um prompt básico e, em seguida, teste as chamadas de ferramentas | A4 (. Para um gateway, a URL base termina em), sem nome de implantação no caminho e sem `/openai/v1`Back-end `api-version` |
| você não conseguir identificar o modelo real, a versão e a região por trás dele, ou o responsável não se comprometer a mantê-lo disponível por pelo menos seis meses após a aula | pergunte por escrito ao responsável pelo destino. Um alias ou uma chave que seja rotacionada pode alterar o que responde sem que nada mude no seu projeto | Roteamento |
| o gateway escolhe o back-end para você | roteamento opaco (ou recorre a outro modelo quando um deles falha) peça as regras de roteamento. Se não puder comprovar que qualquer back-end é impossível, rejeite a conexão | Avaliador |
| um | avaliador baseado em modelo **um modelo que pontua as respostas de outro modelo** (que você adicionar ao exercício de avaliação também é acessado por uma conexão que não passa nestas verificações) a pontuação deste material extra é calculada com Python simples | uma correspondência exata (e não precisa de avaliador. Se você adicionar um, ele deverá permanecer disponível pelo mesmo período de seis meses que o modelo que avalia) Recursos |
| uma etapa do laboratório precisar de memória de agente, proteções, Foundry IQ, otimização de agente, geração de dados sintéticos, áudio em tempo real ou um modelo de decisão com visão | o Learn lista esses recursos como não compatíveis com modelos conectados. Não os inclua na turma | Uma conexão bem-sucedida, por si só, não significa que o modelo foi aprovado |

> **Uma conexão mostra que seu projeto consegue acessar algo. Ela não informa qual modelo responde, se esse modelo ainda existirá daqui a seis meses, quem paga por ele ou qual cota se aplica. Este guia não verificou como um modelo conectado é cobrado, então pergunte ao responsável pelo destino..** A4. Teste um prompt e, em seguida, a ferramenta, separadamente

### Defina as duas variáveis de ambiente conforme descrito em

README.md [, etapa 3, mas use a referência da conexão como modelo:](README.md)Observe a saída em duas partes separadas:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Um prompt

1. **A linha.** mostra que o agente armazenou sua referência e o projeto a devolveu. As linhas seguintes mostram a pergunta identificada, por exemplo `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` . Essa é uma resposta a um prompt por meio da conexão. `The agent answered 'setup', which counts as: setup`O contrato da ferramenta
2. **As linhas.** e `Tool call: lookup_lesson(...)` mostram que o modelo solicitou a função, seu código verificou os argumentos e a executou, e o modelo usou o resultado. Um modelo pode responder a um prompt simples e ainda assim falhar nas chamadas de ferramentas, por isso esta é uma verificação separada. `The answer contains the lesson path the tool returned: yes` Se qualquer uma das partes falhar, a conexão não está pronta para a turma. O script envia cerca de três solicitações ao modelo. O Learn também sugere o Agent Playground no portal para fazer as mesmas duas verificações.

A5. Se algo falhar, pare

### Os scripts exibem uma mensagem curta e param. A mensagem termina com "Nenhum outro modelo, conexão ou endpoint foi testado." Faça o mesmo: corrija a conexão ou escolha outro caminho aprovado e avise os alunos. Nunca:

direcione um script ao endereço do próprio back-end, pois isso contorna o gateway e tudo o que ele impõe;

* copie uma chave do destino para um script, um notebook ou uma variável de ambiente;
* passe o token de entrada do próprio aluno para um modelo conectado ou gateway
* O Learn alerta sobre isso para ferramentas que atuam em nome de um usuário, e nenhum dos scripts aqui faz isso (permita que o código tente silenciosamente outro modelo quando um falhar.);
* Não foi verificado o que o serviço real retorna para uma conexão excluída ou inacessível. Os scripts respondem a 400, 401, 403, 404 e 429 com uma dica específica e, para qualquer outro status HTTP, com "O serviço respondeu com HTTP ..." e a mesma frase final.

A6. Gateways e BYOM (traga seu próprio modelo): somente extensões do instrutor

### Um gateway ou

traga seu próprio modelo **(usar um modelo hospedado por outra pessoa)** (não faz parte do caminho do aluno. Se você adicionar um:)Comprove cada back-end

* **que o gateway pode usar: modelo, versão e região; se é compatível com o protocolo Responses e se aceita chamadas de ferramentas. Rejeite o roteamento opaco, o failover automático e qualquer alias que não possa ser associado a um back-end identificado.** Envie o endereço de execução completo do gateway, nunca o do back-end. Para Responses, o Learn recomenda usar uma URL base que termine em
* , sem o nome da implantação no caminho e sem `/openai/v1`Mantenha as conexões `api-version`.
* Serverless Model **, que estão em versão prévia, fora da turma, a menos que sua equipe tenha aceitado esse risco.** Não baseie etapas do laboratório em um recurso que modelos conectados não oferecem
* consulte a última linha de A3 (A7. O que registrar).

### Mantenha um breve registro

fora do repositório **da data, do nome do projeto**: (não do endpoint), do nome, da origem e do escopo da conexão, do responsável pelo destino, do modelo do back-end, da versão e da região (conforme informados pelo responsável)da data de desativação, do protocolo testado, do resultado de *e do que você não verificou. Nunca registre chaves, tokens, endpoints, IDs de locatário ou de assinatura, nem mensagens reais dos alunos.*, Parte B: Exercício do aluno `03_prompt_agent.py`Somente leitura

## Neste exercício, você lista o que seu projeto contém e descobre quais modelos são (nativos)

e quais são acessados por uma *conexão* Você precisa da configuração descrita nas etapas 1 a 3 do *README.md*. , dos pacotes, da entrada e das variáveis de ambiente [. Este script apenas lê informações](README.md), então funciona mesmo antes de você escolher uma implantação. (B1. Salve o script)nativo `FOUNDRY_PROJECT_ENDPOINT`conexão

### B1. Salve o script

Salve isto como `list_models.py` nesta pasta, ao lado de `foundry_common.py`:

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

O que o script faz, em palavras: ele entra usando `DefaultAzureCredential` (sua `az login` sessão), abre seu projeto e faz duas **somente leitura** solicitações, uma para implantações e outra para conexões. Cada lista fica em seu próprio `try`, então, se uma lista não for permitida, você ainda verá a outra. Ele imprime os nomes e os tipos das conexões e *nada mais sobre elas*: o endereço, as credenciais e os metadados de uma conexão podem conter segredos, e o script nunca solicita credenciais ao serviço.

Executamos este script uma vez em um projeto real. Ele enviou duas `GET` solicitações e imprimiu as duas listas. Os testes offline também o executam em um serviço falso e verificam que ele envia apenas `GET` solicitações e nunca imprime um segredo.

### B2. Execute-o

```powershell
python list_models.py
```

A saída abaixo vem do serviço falso offline em `tests/`. Os nomes foram inventados para o teste e não são de um projeto real. Em nossa execução real, a lista real tinha as mesmas colunas: uma implantação nativa com seu modelo, versão e `GlobalStandard` tipo, e uma lista de conexões vazia.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Leia a saída

* **nome** é o que seu código coloca em `FOUNDRY_MODEL_DEPLOYMENT` para uma implantação nativa.
* **modelo** e **versão** são o que seu projeto informa estar por trás desse nome. `not reported` significa que o projeto não informou, o que não é o mesmo que "nada".
* **tipo de implantação** indica como a implantação é hospedada e cobrada. `Standard` e `GlobalStandard` são exemplos.
* **conexão** é `none (native)` para uma implantação nativa. Um nome significa que a implantação vem por meio dessa conexão.
* **Conexões** mostram apenas um nome e um tipo. A lista não mostra quais modelos uma conexão expõe. Pergunte ao instrutor ou abra **Modelos > Conexões** no portal.

Dois resultados são válidos e não são erros:

* `could not list: Sign-in or permission problem ...` significa que talvez sua função não tenha permissão para ler essa lista. Escreva "sem permissão" na tabela abaixo e prossiga. (As duas listas funcionaram em nossa execução real, mas a conta tinha funções mais amplas que Foundry User, então NÃO FOI VERIFICADO quais funções podem listar implantações ou conexões.)
* Uma lista de conexões vazia significa que seu projeto não tem conexões.

Todo erro de serviço que esses scripts explicam termina com a frase `No other model, connection or endpoint was tried.` Algumas dessas mensagens mencionam `FOUNDRY_MODEL_DEPLOYMENT`, que este script não usa. Ignore essa parte aqui.

### B4. Preencha a tabela e responda

Copie esta tabela e preencha uma linha para cada implantação que você viu:

| Nome | Nativa ou conectada? | O que eu colocaria em `FOUNDRY_MODEL_DEPLOYMENT` | Quem é o proprietário do modelo? |
|---|---|---|---|
| | | | |

Depois, responda com suas próprias palavras:

1. Quais implantações são nativas e como você pode saber?
2. Algum nome de implantação indica uma conexão? O que isso informa sobre onde o modelo é executado?
3. Para cada um dos dois caminhos, qual string exata você definiria em `FOUNDRY_MODEL_DEPLOYMENT`, e de onde obteria cada parte?
4. Quem é o proprietário do modelo por trás de uma conexão? Cite duas coisas que esse proprietário poderia fazer sem que você percebesse do seu lado.

### B5. Faça uma previsão, não execute

Você define `FOUNDRY_MODEL_DEPLOYMENT` como uma referência de conexão e então executa `01_first_response.py`. O que o script imprime *antes* de enviar o prompt? Qual solicitação ele **não** envia? O que acontece se o serviço rejeitar a referência? Anote sua previsão e depois confira com o gabarito.

### Gabarito para instrutores

| Pergunta | Resposta |
|---|---|
| B4.1 | As linhas em que a coluna de conexão diz `none (native)` |
| B4.2 | Uma conexão nomeada significa que a implantação vem por meio dessa conexão, portanto, o modelo é executado no destino, não no seu recurso. Um resultado vazio não prova nada: não verificamos se o serviço lista modelos conectados dessa maneira |
| B4.3 | Nativa: `<your-deployment-name>`. Conexão: `<connection-name>/<model-name>`. O nome do modelo, ou o alias do gateway, vem do instrutor ou de **Modelos > Conexões** no portal, pois a listagem não mostra isso |
| B4.4 | O proprietário do destino. Ele poderia excluir a implantação, alternar uma chave, revogar o acesso do projeto, mover um alias para outro modelo ou desativar o modelo. Uma solicitação rejeitada aparece como erro, mas um alias que aponta silenciosamente para outro modelo não aparece, por isso A3 pede o backend por escrito |
| B5 | Ele imprime a observação "`FOUNDRY_MODEL_DEPLOYMENT` parece ser uma conexão de projeto ('<connection-name>/<model-name>'), não um nome de implantação, então este script não o consulta ...". Ele envia **nenhuma** consulta de implantação. Em seguida, envia o prompt com a referência como modelo. Se o serviço a rejeitar, o script imprime o erro explicado e para, informando que nenhum outro modelo, conexão ou endpoint foi tentado. Em nossa execução real, uma referência inventada foi rejeitada com HTTP 400 (conexão não encontrada), o que mostra que o serviço lê a parte antes da barra como um nome de conexão. Uma conexão real não foi testada |

## O que este guia não verificou

| Não verificado | Por que isso importa |
|---|---|
| Que a rota Responses no endpoint do projeto aceita uma referência real `<connection-name>/<model-name>` quando você a chama diretamente (`01_first_response.py`) | nosso projeto não tinha conexão. Uma referência inventada foi interpretada como nome de conexão e rejeitada (HTTP 400), tanto nessa rota direta quanto ao invocar um agente (`03_prompt_agent.py`). `03_prompt_agent.py` e `04_agent_framework.py` armazenar a referência em um agente, que é o uso documentado |
| Que uma implantação que vem por meio de uma conexão informa o nome da conexão na lista | o SDK tem um campo `connection_name` , mas a lista real que vimos não tinha nenhuma implantação conectada |
| O código de status real de uma conexão excluída ou inacessível | uma conexão inventada retornou HTTP 400. Para uma conexão real excluída ou inacessível, os scripts a tratam com segurança, mas a dica exata pode ser diferente |
| Quais funções podem listar implantações e conexões | A Parte B pode mostrar `could not list` |
| Como o uso de um modelo conectado é cobrado e qual cota se aplica | pergunte ao proprietário do destino |
| Qual função o destino deve conceder à identidade gerenciada do projeto | a página do Learn não especifica uma |

## Referências

* [Modelos conectados para agentes (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Controle de acesso baseado em função para Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Cronograma de desativação de modelos (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Qual SDK e endpoint usar (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Voltar ao README do extra](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->