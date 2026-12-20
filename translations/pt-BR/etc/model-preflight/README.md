# Verificações prévias de modelos

Duas verificações simples que ajudam um colaborador a demonstrar, com evidências datadas, que um
modelo pode ser usado em uma aula. Execute uma antes de um exemplo que dependa de um modelo
ser integrado ou publicado e mantenha o resultado junto à pull request.

| Ferramenta | Pergunta respondida | Arquivo |
|---|---|---|
| Verificação prévia do ciclo de vida | Este modelo de nuvem, nesta versão exata, região e tipo de implantação, ainda será oferecido seis meses corridos após a data da análise? | `lifecycle_preflight.py` |
| Verificação prévia do Foundry Local | Este alias do Foundry Local pode ser usado em uma aula em uma máquina com o SDK fixado? | `foundry_local_preflight.py` |

As duas ferramentas usam apenas a biblioteca padrão do Python. Cada uma consiste em
funções simples que recebem uma data de referência e dados e retornam uma decisão com
os motivos, além de uma interface de linha de comando simples. A verificação prévia do ciclo de vida lê dois arquivos JSON
fornecidos por você e não faz chamadas de rede. A verificação prévia do Foundry Local lê
arquivos de catálogo salvos; somente a `--live` sondagem opcional usa o SDK instalado.
Nenhuma das ferramentas baixa um modelo ou inicia o serviço do Foundry Local.

| Código de saída | Decisão | Significado |
|---|---|---|
| 0 | ACEITO | Todos os itens passaram por todas as regras. |
| 1 | REJEITADO | Pelo menos uma regra rejeitou um item. |
| 2 | NÃO EXECUTADO | Nada foi comprovado: não havia dados, ferramentas ou autenticação. Isso não é uma falha nem uma aprovação. Uma linha de comando que não puder ser analisada também termina com o código 2. |

Cada ferramenta imprime o resultado JSON em stdout e um breve resumo em stderr. No
PowerShell, leia o código de saída usando `$LASTEXITCODE`. `--output PATH` também grava
o JSON em um arquivo UTF-8.

Um resultado aceito é um registro datado, não uma garantia. Os provedores podem alterar um
cronograma, inclusive com uma desativação emergencial. Execute a verificação prévia novamente
antes da integração e da publicação, depois mensalmente e imediatamente
após um aviso sobre o ciclo de vida. Não há, deliberadamente, uma lista de modelos "seguros": a
evidência é a decisão. As verificações prévias não conferem permissões, cotas,
conexões ou suporte a ferramentas de uma implantação na nuvem.

## Executar os testes

Na raiz do repositório:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Os testes não precisam de rede, assinatura do Azure nem do Foundry Local. Eles usam
os arquivos em `fixtures/` e dublês de teste, e falham se uma verificação prévia abrir uma
conexão de rede. Eles passam no Python 3.10, 3.11, 3.12, 3.13, 3.14 e 3.15.2
(executados somente no Windows, em 2026-12-12). Alguns testes criam pastas temporárias `scratch-*`
ao lado dos arquivos de teste e as removem; exclua as que restarem após uma
execução interrompida.

## Verificação prévia do ciclo de vida

### O que ela decide

Para cada exemplo distribuído, a verificação prévia recebe a tupla de modelo, versão exata,
localização, tipo de implantação e política de atualização, e a confere com um registro do ciclo de vida. Dependências ocultas
como (um avaliador, um modelo de ferramenta, uma definição de agente ou um
roteador) seguem as mesmas regras, e uma dependência que falhe rejeita o exemplo. Um
nome de implantação ou uma variável de ambiente não identifica um modelo: registre
a que ele corresponde.

O limite é a data de referência mais seis meses corridos, ajustado para o último dia
do mês: 2026-12-11 resulta em 2027-06-11 e 2026-08-31 resulta em 2027-02-28. Um
exemplo só é aceito quando as datas de descontinuação e de desativação são
posteriores ao limite. Um marco que coincida com o limite é rejeitado. Após a
desativação, as solicitações ao modelo retornam `410 Gone`.

A ferramenta adota uma postura de falha segura. Há dois tipos de rejeição:

| Tipo | Quando | O que o colaborador pode fazer |
|---|---|---|
| excluído | As evidências indicam que o modelo não é adequado: estágio de prévia, legado, em descontinuação, descontinuado ou desativado; marco dentro do período; ou política de atualização ou implantação que possa usar outra versão. | Escolha outro modelo. |
| não verificado | As evidências estão ausentes, desatualizadas, contraditórias ou se referem a outra região, tipo de implantação ou versão, ou a data é apenas um limite inferior que não ultrapassa o limite. | Corrija as evidências ou ofereça apenas o exercício local. |

### Limites inferiores e estágios

Um registro pode indicar uma data como limite inferior, significando "não antes de". Um limite
inferior posterior ao limite é aprovado; um que coincida com ele ou seja anterior é não verificado, pois
não se sabe se a data real é posterior. Limites inferiores são permitidos somente quando o
registro indica que `cloud` é `public` e `fine_tuned` é `false`. Se um
publicador segue um ciclo de vida excepcional é uma decisão do revisor, não da
ferramenta.

Não derive um limite inferior apenas com cálculos de política. A data de
desativação publicada para a `gpt-5.2` versão `2025-12-11` é 2027-06-08, três dias antes da
data da versão mais 18 meses (2027-06-11), então uma data calculada com base na
política pode ser posterior à data real. Registre um limite inferior somente quando um
documento o garantir e identifique esse documento nas evidências.

Somente `GenerallyAvailable` (ou `GA`) é aprovado. A API Models também pode informar
`Stable`, que a verificação prévia trata como não verificado: confirme o estágio no cronograma de desativação e registre
junto `GenerallyAvailable` às evidências.

### Entradas

Dois arquivos JSON. Os dados de exemplo em `fixtures/lifecycle/` mostram todos os campos.

O inventário é um objeto com uma `samples` lista (uma lista simples também funciona), com uma
entrada para cada exemplo distribuído:

| Campo | Significado |
|---|---|
| `sample_path` | O notebook, script ou arquivo de aula que usa o modelo. |
| `publisher` | Opcional. O publicador do modelo. |
| `model` | O nome do modelo, conforme publicado pelo provedor. |
| `version` | A versão exata analisada. `latest`, `default`, `auto` e um valor vazio são rejeitados. |
| `location` | A região do Azure da implantação. |
| `deployment_type` | O SKU da implantação; por exemplo, `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` também é aceito). Uma política que possa transferir a implantação para outra versão é rejeitada. |
| `resolved_version` | Opcional. A versão servida pela implantação no momento. Um valor diferente de `version` é rejeitado por indicar que o alias foi alterado. |
| `dependencies` | Opcional. Dependências ocultas, cada uma com um `role` e os mesmos campos da tupla, por exemplo, um modelo de avaliador. |

Os dados do ciclo de vida são um objeto com uma `records` lista (uma lista simples também funciona)
e `authenticated`:

| Campo | Significado |
|---|---|
| `model`, `version`, `location`, `deployment_type` | A tupla descrita pelo registro. Um registro de outra região ou tipo de implantação não é evidência para este caso. |
| `cloud`, `fine_tuned` | Ambos são necessários para permitir um limite inferior: `public` e `false`. |
| `stage` | `GenerallyAvailable` ou `GA` é aprovado. `Preview` e `Legacy` são excluídos, assim como `Deprecating`, `Deprecated` e `Retired`. |
| `deprecation_date`, `retirement_date` | Uma data como `2027-06-08` ou uma data e hora. Um valor ausente ou inválido é considerado não verificado. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` quando a data é apenas um limite inferior. |
| `deprecation_evidence`, `retirement_evidence` | Texto que informa a origem de cada data. Obrigatório. |
| `sources` | Pelo menos uma fonte: um link para a documentação ou o comando executado. |
| `checked_utc` | A data UTC em que os dados foram consultados. Uma verificação com mais de um mês corrido de antecedência em relação à data de referência está desatualizada. |
| `authenticated` | Autodeclarado: a verificação prévia não pode conferir esse dado. `false` significa que os dados foram exportados sem autenticação; isso não é evidência e a execução NÃO É EXECUTADA. |

### Executar

Passe `--reference-date` para manter a saída igual todos os dias; omita
para usar a data de hoje em UTC.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

O inventário de regressão contém `gpt-5.2` versão `2025-12-11`, `gpt-4o-mini`
versão `2024-07-18` e um modelo Mistral cuja descontinuação aparece apenas em uma nota de rodapé do
cronograma. Nas datas indicadas, os três são rejeitados:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

Dados exportados sem autenticação não são evidências. A execução NÃO É
EXECUTADA e não faz chamadas de rede:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Para analisar seus próprios exemplos, aponte o mesmo comando para seus próprios arquivos:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Um inventário vazio, um arquivo ausente ou ilegível e um arquivo de ciclo de vida sem
registros também resultam em NÃO EXECUTADO, pois nada foi verificado.

### Ler o resultado

Cada exemplo recebe um registro de análise na lista JSON `review_records` . Cole
o registro na pull request.

| Campo do registro de análise | Chave JSON |
|---|---|
| Caminho do exemplo | `sample_path` |
| Modelo e versão | `model`, `version` e `resolved_version` |
| Localização | `location` e `deployment_type` |
| Estágio | `stage` |
| Evidências para os dois marcos | `deprecation.evidence` e `retirement.evidence`, cada um com seu `date` e `basis` (`exact` ou `lower_bound`) |
| Fontes | `sources` |
| Data da verificação em UTC | `checked_utc` |
| Revisor | `reviewer` |
| Limite | `cutoff` |
| Decisão | `decision`, `rejection_kind` e `reasons` |
| Próxima análise | `next_review`: um mês após a data de referência ou antes, quando um marco estiver prestes a entrar no período. Somente um exemplo aceito tem uma. |

A chave de nível superior `network_calls` é sempre `0`. É uma constante, não uma
medição: os testes de proteção verificam que nenhuma das ferramentas importa um módulo de rede
e que uma execução não abre nenhum soquete.

### Coletar os dados somente para leitura

Use fontes somente para leitura e identifique-as em `sources`:

- O cronograma de desativação de modelos e a política de desativação no Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  e
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- A lista regional de modelos (Models - List, API 2024-10-01), que informa
  `lifecycleStatus` e `deprecation.inference`, a data de desativação:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  A consulta da CLI do Azure `az cognitiveservices model list --location <region>`
  lê os metadados regionais dos modelos. O formato da saída não foi verificado para esta
  ferramenta; por isso, copie os valores manualmente para o JSON e identifique o comando como
  fonte.

De acordo com a referência de permissões do Learn, listar modelos requer
`Microsoft.CognitiveServices/locations/models/read` e listar implantações
requer `Microsoft.CognitiveServices/accounts/deployments/read`. A função interna
Leitor tem `*/read` no plano de controle, portanto abrange ambos. Isso vem
da documentação; não foi executado em uma assinatura.

Nunca inclua chaves, tokens, IDs de locatário ou assinatura nem pontos de extremidade nesses arquivos.
Os testes examinam os arquivos desta pasta em busca de GUIDs, caminhos de recursos do Azure e
nomes de host de pontos de extremidade, tokens bearer, sequências semelhantes a chaves e caminhos de perfis de usuário,
mas não podem examinar seus próprios arquivos.

### Validar uma implantação compartilhada (instrutores)

Uma implantação compartilhada é aquela que uma turma acessa por meio de uma conexão de projeto ou
um gateway. Estas etapas leem apenas metadados:

1. Leia o nome, a versão e o publicador do modelo da implantação (`properties.model`),
   seu SKU (`sku.name`) e sua opção de atualização (`properties.versionUpgradeOption`).
   A referência de List Deployments (API 2024-10-01) os descreve:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   O comando da CLI do Azure para listar implantações não foi verificado aqui.
2. Escreva uma entrada de inventário. `deployment_type` é o nome do SKU. Coloque a
   versão que você revisou em `version` e a versão que a implantação atende agora
   em `resolved_version`; uma divergência é rejeitada. A política de atualização deve ser
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` e
   `OnceCurrentVersionExpired` pode mover a implantação para outra versão, e
   uma implantação sem versão explícita recebe um padrão que pode mudar.
3. Liste as dependências ocultas (avaliadores, modelos de ferramentas, definições de agentes,
   roteadores) como `dependencies`.
4. Quando uma conexão de projeto ou um gateway estiver na frente do modelo, verifique
   as duas extremidades e a versão real do backend. Uma conexão funcional não significa aprovação do
   modelo.
5. Execute a verificação prévia novamente após qualquer alteração de versão, região ou SKU, após um
   aviso do provedor e mensalmente.

## Verificação prévia do Foundry Local

### O que ela verifica

As verificações são executadas nesta ordem. Python e o SDK vêm do ambiente, as
verificações do catálogo vêm de dois arquivos de catálogo salvos e a sondagem vem de uma execução ao vivo:

1. Python está entre 3.11 e 3.14, o intervalo do SDK fixado.
2. O `foundry-local-sdk` instalado corresponde exatamente à versão fixada.
3. O alias está no catálogo. Nenhum outro modelo é substituído.
4. O alias e sua variante de CPU vêm da `Public` origem com uma licença
   `apache-2.0` ou `MIT` licença, e a variante de CPU lista um tamanho de download. O
   tamanho é informado para que o aluno possa vê-lo antes de qualquer download.
5. Uma aula com agente exige que a sinalização de chamada de ferramentas do catálogo seja verdadeira. Uma sinalização falsa
   e uma sinalização não informada pelo catálogo tornam o modelo inelegível.
6. A sondagem é aprovada. Um modelo é aceito pelo que faz, não por uma sinalização: um modelo
   pode informar que a sinalização é verdadeira e ainda assim falhar na interação de ida e volta com a ferramenta. Uma aula de chat
   exige uma resposta curta, e uma aula com agente exige uma interação de ida e volta com a ferramenta.

Sem `--live` não há sondagem, então o melhor resultado é NÃO EXECUTADO
(`probe_not_run`, ou `sdk_not_installed` quando o SDK está ausente). Somente uma
sondagem aprovada recebe o status ACEITO. Uma rejeição sempre prevalece sobre um motivo de NÃO EXECUTADO, e ambos
são listados.

Um alias ausente é rejeitado aqui. Em uma aula, resolva o alias no código durante
a execução e ignore-o com uma mensagem clara; nunca substitua por outro modelo.

### Salve o catálogo

A ferramenta lê o catálogo de dois arquivos salvos da CLI do Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

A primeira execução dessa CLI inicia o serviço do Foundry Local e pode baixar
provedores de execução. A verificação prévia nunca executa a CLI. O Windows PowerShell 5.1
grava em UTF-16 quando você redireciona com `>`; a ferramenta lê somente UTF-8 e informa
`catalog_unreadable` em vez de tentar adivinhar.

### Execute-a

Uma aula com agente usando um alias cuja sinalização de catálogo é falsa:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

A data da verificação é a data de hoje em UTC. Esta máquina não tem Foundry Local, então
a rejeição é listada junto ao motivo de NÃO EXECUTADO. Um alias que passa
por todas as verificações do catálogo em uma máquina sem Foundry Local recebe NÃO EXECUTADO, o que
nunca é uma falha nem um download:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python e o SDK

| Python | SDK instalado | Resultado |
|---|---|---|
| 3.11 a 3.14 | `foundry-local-sdk` 2.4.1 | Continue com as verificações do catálogo. |
| 3.11 a 3.14 | Qualquer outra versão | REJEITADO, `sdk_outside_pin`. |
| 3.11 a 3.14 | Nenhum | NÃO EXECUTADO, `sdk_not_installed`. |
| 3.15 ou posterior, ou abaixo de 3.11 | Qualquer | REJEITADO, `python_version_unsupported`. |

Fixe a versão do SDK nos requisitos de uma aula desta forma:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Os wheels 2.4.1 e 2.5.0 declaram `Requires-Python: <3.15,>=3.11`. Sem o marcador
pip no Python 3.15 resolve silenciosamente para a antiga linha 1.2.x (1.2.4 foi
observado) em vez de falhar. Com ele, o pip falha claramente. Nunca execute
`pip install foundry-local`: esse nome é um marcador de posição de terceiros sem relação com o assunto.
Instale usando a origem de pacotes aprovada pela sua organização. A verificação prévia é
mais rigorosa que o `==`do pip: uma versão de pré-lançamento, pós-lançamento ou local, como
`2.4.1+cpu` é `sdk_outside_pin`.

Os testes rápidos registrados quando a versão foi fixada mostraram o fluxo oficial da ferramenta de clima
respondendo corretamente com `qwen2.5-0.5b` no SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
e 2.4.1, e o SDK 2.5.0 recusando-o. Execute a sondagem ao vivo antes de alterar a
versão fixada.

### Sondagem ao vivo

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Com `--live` e sem arquivos de catálogo, as listas de aliases e variantes vêm do
SDK instalado. Com os dois arquivos de catálogo, eles fornecem o catálogo e o SDK
é usado somente para a sondagem. `--cache-dir` direciona o SDK para um cache de modelos.

- A variante já precisa estar no cache local. Uma variante que não esteja em cache é
  ignorada (NÃO EXECUTADO, `probe_skipped`) e nunca é baixada.
- Uma aula de chat é aprovada com uma resposta de 1 a 40 palavras.
- Uma aula com agente é aprovada com uma interação de ida e volta usando uma ferramenta somente de leitura,
  `lookup_course_topic`: o modelo precisa chamar a ferramenta, usar o nome correto e
  argumentos válidos, a busca precisa encontrar o tópico e a resposta final precisa
  usar o resultado.
- O texto do erro da sondagem é limitado a 500 caracteres. Ele pode conter caminhos locais, então
  leia-o antes de compartilhá-lo.
- A verificação prévia nunca chama as funções do SDK que baixam um modelo ou
  provedores de execução, registram um modelo ou iniciam um serviço web. Um teste falha se
  um desses nomes aparecer no código.
- O caminho ao vivo não foi executado com um SDK real. Consulte o final deste arquivo.

### Ciclo de vida de modelos locais

Não foi encontrada nenhuma política de ciclo de vida ou aposentadoria do Foundry Local. Registre "nenhum aviso
encontrado", com a data e as fontes verificadas, na solicitação de pull, e
verifique novamente antes da publicação e mensalmente. A verificação prévia não pode fazer isso por
você. Ela só pode detectar que um alias deixou o catálogo (`alias_missing`).

Um alias `phi-3` adiciona o aviso `older_family`: prefira uma família mais recente em novas
amostras. Essa é uma preferência por atualidade, não um aviso de aposentadoria, e um aviso
nunca altera a decisão.

## Regras e testes

Cada regra, motivo de NÃO EXECUTADO e aviso tem um teste chamado `test_` mais seu
código. Um teste de proteção em `tests/test_guards.py` falha quando essas tabelas e o
código não correspondem.

### Regras de ciclo de vida

| Regra | Tipo | O que significa | Teste |
|---|---|---|---|
| `inventory_incomplete` | não verificado | O caminho de exemplo, o modelo, a localização ou o tipo de implantação está ausente. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | não verificado | A versão está vazia ou é latest, default ou auto, em vez da versão exata revisada. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | excluído | A implantação resolve para uma versão diferente da versão revisada. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | excluído | A política de atualização pode mover a implantação para outra versão. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | não verificado | Nenhuma política de atualização foi registrada. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | não verificado | Não há registro de ciclo de vida para o modelo e a versão. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | não verificado | Os registros abrangem outra localização, portanto não há evidências para esta. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | não verificado | Os registros abrangem outro tipo de implantação, portanto não há evidências para este. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | não verificado | Dois registros para a mesma combinação divergem quanto ao estágio ou às datas. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | excluído | O estágio é de prévia. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | excluído | O estágio é legado. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | excluído | O estágio está em descontinuação, obsoleto ou aposentado. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | não verificado | O estágio não está disponível de forma geral nem é um dos conhecidos pela verificação prévia (por exemplo, Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | não verificado | A data de descontinuação está ausente ou não é uma data. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | não verificado | A data de aposentadoria está ausente ou não é uma data. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | excluído | A descontinuação ocorre na data limite ou antes dela (não verificado quando a data é um limite inferior). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | excluído | A aposentadoria ocorre na data limite ou antes dela (não verificado quando a data é um limite inferior). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | não verificado | Um limite inferior só é válido para a nuvem pública e para um modelo que não seja ajustado finamente. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | não verificado | Um marco não tem texto de evidência que indique a origem da data. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | não verificado | O registro não lista nenhuma fonte. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | não verificado | A data da verificação em UTC está ausente, não é uma data ou é posterior à data de referência. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | não verificado | A verificação é mais de um mês-calendário anterior à data de referência. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | excluído, ou não verificado quando a dependência | Uma dependência oculta (avaliador, modelo de ferramenta, definição de agente, roteador) falhou nas mesmas regras. | `LifecycleRuleTests.test_ineligible_dependency` |

### Ciclo de vida: NÃO EXECUTADO

| Motivo | Tipo | O que significa | Teste |
|---|---|---|---|
| `no_inventory` | não executado | O inventário não lista nenhuma amostra distribuída, então nada foi verificado. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | não executado | Não há registros de ciclo de vida, portanto nada pode ser comprovado. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | não executado | Os dados de ciclo de vida foram exportados sem entrar na conta; não constituem evidência. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | não executado | Um arquivo de dados está ausente, não é JSON UTF-8 ou tem formato incorreto. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Regras do Foundry Local

| Regra | Tipo | O que significa | Teste |
|---|---|---|---|
| `python_version_unsupported` | rejeitado | O Python está fora do intervalo de 3.11 a 3.14, correspondente ao SDK fixado. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | rejeitado | O foundry-local-sdk instalado não corresponde exatamente à versão fixada. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | rejeitado | O alias não está no catálogo. Nenhum outro modelo é substituído. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | rejeitado | O registro do alias ou sua variante de CPU não vem da origem Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | rejeitado | A licença está ausente ou não é apache-2.0 nem MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | rejeitado | O alias não tem uma variante de CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | rejeitado | A variante de CPU não lista um tamanho de download. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | rejeitado | Uma lição de agente precisa de chamadas de ferramentas, e o sinalizador do catálogo é falso. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | rejeitado | Uma lição de agente precisa de chamadas de ferramentas, e o catálogo não tem sinalizador. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | rejeitado | A sondagem foi executada e o modelo não passou, independentemente do que o sinalizador indique. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NÃO EXECUTADO

| Motivo | Tipo | O que significa | Teste |
|---|---|---|---|
| `sdk_not_installed` | não executado | foundry-local-sdk não está instalado, portanto não há Foundry Local aqui. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | não executado | Nenhum dado de catálogo foi fornecido. Passe os dois arquivos do catálogo ou use --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | não executado | Um arquivo do catálogo está ausente, não é JSON UTF-8 ou tem o formato incorreto. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | não executado | Nenhuma sondagem ao vivo foi solicitada. Passe --live com a variante em cache. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | não executado | A variante não está no cache local de modelos; esta verificação preliminar nunca faz downloads. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | não executado | Não foi possível abrir o runtime ao vivo. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: avisos

| Aviso | Tipo | O que significa | Teste |
|---|---|---|---|
| `older_family` | aviso | A família phi-3 é mais antiga; novos exemplos devem dar preferência a uma família mais recente. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | aviso | A sondagem foi concluída, mas houve falha ao fechar o SDK. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Outros casos e seus testes

| Caso | Teste |
|---|---|
| Uma tupla elegível com evidências e ambas as datas posteriores é aceita | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Uma data igual ao limite é rejeitada | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Um limite inferior um dia após a data de corte é aceito | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Qualquer uma das datas dentro da janela rejeita o exemplo | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| A data de corte é limitada ao fim do mês | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` versão 2025-12-11 com descontinuação em 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` versão 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Uma descontinuação mostrada apenas em uma nota de rodapé | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Cada fixture de rejeição aciona sua própria regra | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Um avaliador que já está descontinuado rejeita o exemplo | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Uma exportação sem autenticação NÃO É EXECUTADA | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Cada resultado do ciclo de vida informa zero chamadas de rede | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Uma lição de chat só é aceita após passar em uma sondagem | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Uma lição de agente só é aceita após uma interação de ida e volta bem-sucedida com a ferramenta | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Uma máquina sem Foundry Local NÃO EXECUTA nada e não abre nada | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Uma execução ao vivo deixa intacta uma variante que não está em cache | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixtures

Todas as fixtures são arquivos JSON offline com um `description`. Nenhuma contém um locatário,
assinatura, nome de implantação, chave ou endpoint.

| Fixture | Conteúdo |
|---|---|
| `lifecycle/records.json` | Registros do ciclo de vida. O `gpt-5.2`, `gpt-4o-mini` e `mistral-document-ai-2512` registros contêm valores lidos da lista regional de modelos e do cronograma de descontinuação em 2026-12-11 (a `gpt-5.2` descontinuação é um limite inferior). Cada `example-*` registro é SINTÉTICO. |
| `lifecycle/records_unauthenticated.json` | Uma exportação tentada sem entrar na conta. |
| `lifecycle/inventory_eligible.json` | Exemplos SINTÉTICOS aceitos em 2026-12-11. |
| `lifecycle/inventory_regression.json` | Os três exemplos de regressão, todos rejeitados em 2026-12-11. |
| `lifecycle/inventory_rejections.json` | Exemplos SINTÉTICOS, cada um acionando uma regra. |
| `lifecycle/inventory_empty.json` | Nenhum exemplo: NÃO EXECUTADO. |
| `foundry_local/aliases.json` | O formato de `foundry model list -o json`: nove registros copiados de uma exportação real e três SINTÉTICOS `example-*` registros para as regras de origem, licença e tamanho. |
| `foundry_local/variants.json` | O formato de `foundry model list --variants -o json`, com a mesma divisão entre dados reais e SINTÉTICOS. |
| `foundry_local/environments.json` | Combinações identificadas de Python e SDK, incluindo Python 3.15 e os SDKs 2.5.0 e 1.2.4. São descrições, não interpretadores reais. |
| `foundry_local/probe_results.json` | Resultados de sondagem usados como dublês de teste. As duas falhas foram registradas com o SDK 2.5.0; os formatos de aprovação e de variante não armazenada em cache foram construídos. |

Os caminhos nos inventários são espaços reservados, não arquivos deste repositório.
As datas nos registros reais foram consultadas em 2026-12-11 e ficarão desatualizadas: atualize
com base nas fontes antes de usá-las para tomar uma nova decisão.

## O que não foi verificado

- A sondagem ao vivo do Foundry Local não foi executada com um SDK real. Os testes
  a exercitam apenas por meio de um SDK falso (`tests/_fake_sdk.py`).
- Não foi verificado se inicializar o SDK ou listar seu catálogo faz
  solicitações de rede. Considere `--live` como algo que pode usar a rede.
- Não foi verificado como o catálogo do SDK é mapeado para a `Public` origem. Em uma
  execução registrada, o SDK listou 52 aliases enquanto a CLI listou 53, sem
  `deepseek-r1-1.5b`. Um catálogo ao vivo informa esse alias como `alias_missing` e uma
  exportação da CLI como `no_cpu_variant`. Ambos rejeitam.
- Os formatos de saída de `az cognitiveservices model list` e de um comando que
  lista implantações não foram verificados.
- As falhas registradas usam o SDK 2.5.0, não o 2.4.1 fixado. A
  `lookup_course_topic` sondagem não foi executada no 2.4.1.
- Pressupõe-se uma variante de CPU por alias: a primeira listada.
- Uma data e hora sem deslocamento é interpretada como UTC.
- Os testes de proteção são alertas, não provas. Eles verificam importações e nomes e
  não conseguem demonstrar que nenhum caminho de código acessa a rede.
- Os testes foram executados apenas no Windows, com Python de 3.10 a 3.15.2. O caso do Python 3.15
  na verificação preliminar do Foundry Local é checado em um ambiente descrito,
  não com um SDK em um interpretador 3.15 real, porque o SDK fixado não
  oferece suporte ao 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->