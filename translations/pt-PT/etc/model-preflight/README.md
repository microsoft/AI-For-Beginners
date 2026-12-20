# Verificações prévias de modelos

Duas verificações simples que ajudam um colaborador a demonstrar, com provas datadas, que um
modelo pode ser utilizado numa aula. Execute uma antes de uma amostra que dependa de um modelo
ser integrada ou publicada e mantenha o respetivo resultado no pedido de pull.

| Ferramenta | Pergunta a que responde | Ficheiro |
|---|---|---|
| Verificação prévia do ciclo de vida | Este modelo na cloud, nesta versão, região e tipo de implementação exatos, continuará a ser disponibilizado seis meses de calendário após a data da revisão? | `lifecycle_preflight.py` |
| Verificação prévia do Foundry Local | Este alias do Foundry Local pode ser utilizado numa aula numa máquina com o SDK fixado? | `foundry_local_preflight.py` |

Ambas as ferramentas utilizam apenas a biblioteca padrão do Python. Cada uma consiste num conjunto de
funções simples que recebem uma data de referência e dados e devolvem uma decisão com
justificações, além de uma interface de linha de comandos simples. A verificação prévia do ciclo de vida lê dois ficheiros JSON
que lhe são fornecidos e não faz qualquer chamada de rede. A verificação prévia do Foundry Local lê
ficheiros de catálogo guardados; apenas a `--live` sondagem opcional utiliza o SDK instalado.
Nenhuma das ferramentas transfere um modelo nem inicia o serviço Foundry Local.

| Código de saída | Decisão | Significado |
|---|---|---|
| 0 | ACEITE | Todos os itens passaram todas as regras. |
| 1 | REJEITADO | Pelo menos uma regra rejeitou um item. |
| 2 | NÃO EXECUTADO | Nada foi comprovado: não havia dados, ferramentas ou início de sessão. Isto não é uma falha nem uma aprovação. Uma linha de comandos que não possa ser analisada também termina com o código 2. |

Cada ferramenta apresenta o resultado JSON em stdout e um breve resumo em stderr. No
PowerShell, leia o código de saída com `$LASTEXITCODE`. `--output PATH` também grava
o JSON num ficheiro UTF-8.

Um resultado aceite é um registo datado, não uma garantia. Os fornecedores podem alterar um
calendário, incluindo com uma descontinuação de emergência. Volte a executar a verificação prévia
antes da integração e da publicação, mensalmente a partir daí e imediatamente
após um aviso sobre o ciclo de vida. Deliberadamente, não existe uma lista de modelos «seguros»: a
prova é a decisão. As verificações prévias não verificam permissões, quotas,
ligações nem o suporte de ferramentas de uma implementação na cloud.

## Executar os testes

Na raiz do repositório:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Os testes não precisam de rede, subscrição do Azure nem Foundry Local. Utilizam
os ficheiros em `fixtures/` e objetos de teste, e falham se uma verificação prévia abrir uma
ligação de rede. Passam no Python 3.10, 3.11, 3.12, 3.13, 3.14 e 3.15.2
(executados apenas no Windows, em 2026-12-12). Alguns testes criam `scratch-*`
pastas temporárias junto aos ficheiros de teste e removem-nas; elimine as que ainda existirem após uma
execução interrompida.

## Verificação prévia do ciclo de vida

### O que decide

Para cada amostra distribuída, a verificação prévia compara a tupla do modelo, versão exata,
localização, tipo de implementação e política de atualização com um registo do ciclo de vida
As dependências ocultas (um avaliador, um modelo de ferramenta, uma definição de agente ou um
encaminhador) estão sujeitas às mesmas regras, e uma dependência que falhe rejeita a amostra. Um
nome de implementação ou uma variável de ambiente não identifica um modelo: documente
a que corresponde.

O limite é a data de referência mais seis meses de calendário, ajustado para o último dia
do mês: 2026-12-11 dá 2027-06-11 e 2026-08-31 dá 2027-02-28. Uma
amostra só é aceite quando as datas de descontinuação e de retirada são ambas
posteriores ao limite. Um marco temporal no limite é rejeitado. Após a
retirada, os pedidos ao modelo devolvem `410 Gone`.

A ferramenta rejeita por omissão. Uma rejeição tem um de dois tipos:

| Tipo | Quando | O que o colaborador pode fazer |
|---|---|---|
| excluído | As provas indicam que o modelo não é adequado: uma fase de pré-visualização, legado, em descontinuação, descontinuado ou retirado; um marco temporal dentro do período; ou uma política de atualização ou implementação que possa passar para outra versão. | Escolha outro modelo. |
| não verificado | As provas estão em falta, desatualizadas, são contraditórias ou dizem respeito a outra região, tipo de implementação ou versão; ou uma data é apenas um limite inferior que não é posterior ao limite. | Corrija as provas ou disponibilize apenas o exercício local. |

### Limites inferiores e fases

Um registo pode assinalar uma data como limite inferior, ou seja, «não anterior a». Um limite
inferior posterior ao limite é aprovado; um que coincida com o limite ou seja anterior é não verificado, porque
não se sabe se a data real é posterior. Os limites inferiores só são permitidos quando o
registo indica `cloud` como `public` e `fine_tuned` como `false`. A decisão sobre se um
fornecedor cumpre um ciclo de vida excecional cabe ao revisor, não à
ferramenta.

Não deduza um limite inferior apenas através de cálculos com base numa política. A data de
retirada publicada para a `gpt-5.2` versão `2025-12-11` é 2027-06-08, três dias antes da
data da versão mais 18 meses (2027-06-11), pelo que uma data calculada a partir da
política pode ser posterior à data real. Registe um limite inferior apenas quando um
documento o garantir e identifique esse documento nas provas.

Apenas `GenerallyAvailable` (ou `GA`) é aprovado. A API Models também pode indicar
`Stable`, que a verificação prévia considera não verificado: confirme a fase no calendário de
retirada e registe `GenerallyAvailable` juntamente com as provas.

### Dados de entrada

Dois ficheiros JSON. Os exemplos em `fixtures/lifecycle/` mostram todos os campos.

O inventário é um objeto com uma `samples` lista (também é aceite uma lista simples), com uma
entrada para cada amostra distribuída:

| Campo | Significado |
|---|---|
| `sample_path` | O bloco de notas, script ou ficheiro da aula que utiliza o modelo. |
| `publisher` | Opcional. O editor do modelo. |
| `model` | O nome do modelo tal como é publicado pelo fornecedor. |
| `version` | A versão exata analisada. `latest`, `default`, `auto` e um valor vazio são rejeitados. |
| `location` | A região do Azure da implementação. |
| `deployment_type` | O SKU da implementação, por exemplo `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` também é aceite). É rejeitada uma política que possa mudar a implementação para outra versão. |
| `resolved_version` | Opcional. A versão atualmente disponibilizada pela implementação. Um valor diferente de `version` é rejeitado, pois indica que o alias mudou. |
| `dependencies` | Opcional. Dependências ocultas, cada uma com um `role` e os mesmos campos da tupla, por exemplo um modelo de avaliador. |

Os dados do ciclo de vida são um objeto com uma `records` lista (também é aceite uma lista simples)
e `authenticated`:

| Campo | Significado |
|---|---|
| `model`, `version`, `location`, `deployment_type` | A tupla descrita pelo registo. Um registo relativo a outra região ou tipo de implementação não constitui prova para este caso. |
| `cloud`, `fine_tuned` | Ambos são necessários para permitir um limite inferior: `public` e `false`. |
| `stage` | `GenerallyAvailable` ou `GA` são aprovados. `Preview` e `Legacy` são excluídos, tal como `Deprecating`, `Deprecated` e `Retired`. |
| `deprecation_date`, `retirement_date` | Uma data como `2027-06-08` ou uma data e hora. Um valor em falta ou inválido não é verificado. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` quando a data é apenas um limite inferior. |
| `deprecation_evidence`, `retirement_evidence` | Texto que indica a origem de cada data. Obrigatório. |
| `sources` | Pelo menos uma origem: uma ligação para a documentação ou o comando executado. |
| `checked_utc` | A data UTC em que os dados foram consultados. Uma verificação com mais de um mês de calendário de diferença em relação à data de referência está desatualizada. |
| `authenticated` | Autodeclarado: a verificação prévia não pode confirmá-lo. `false` significa que os dados foram exportados sem iniciar sessão; não constituem prova e a execução é NÃO EXECUTADA. |

### Executar

Indique `--reference-date` para manter o resultado igual em todos os dias; omita-o
para utilizar a data atual em UTC.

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
versão `2024-07-18` e um modelo Mistral cuja descontinuação consta apenas de uma nota de rodapé do
calendário. Os três são rejeitados nessa data:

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

Os dados exportados sem iniciar sessão não constituem prova. A execução é NÃO
EXECUTADA e não faz qualquer chamada de rede:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Para analisar as suas próprias amostras, aponte o mesmo comando para os seus ficheiros:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Um inventário vazio, um ficheiro em falta ou ilegível e um ficheiro do ciclo de vida sem
registos também resultam em NÃO EXECUTADO, porque nada foi verificado.

### Ler o resultado

Cada amostra recebe um registo de revisão na `review_records` lista JSON. Cole
o registo no pedido de pull.

| Campo do registo de revisão | Chave JSON |
|---|---|
| Caminho da amostra | `sample_path` |
| Modelo e versão | `model`, `version` e `resolved_version` |
| Localização | `location` e `deployment_type` |
| Fase | `stage` |
| Provas relativas a ambos os marcos temporais | `deprecation.evidence` e `retirement.evidence`, cada um com o respetivo `date` e `basis` (`exact` ou `lower_bound`) |
| Origens | `sources` |
| Data da verificação UTC | `checked_utc` |
| Revisor | `reviewer` |
| Limite | `cutoff` |
| Decisão | `decision`, `rejection_kind` e `reasons` |
| Próxima revisão | `next_review`: um mês após a data de referência, ou antes se um marco temporal estiver prestes a entrar no período. Só as amostras aceites têm uma. |

A chave de nível superior `network_calls` é sempre `0`. É uma constante, não uma
medição: os testes de proteção verificam que nenhuma das ferramentas importa um módulo de rede
e que nenhuma execução abre um socket.

### Recolher os dados em modo só de leitura

Utilize fontes só de leitura e identifique-as em `sources`:

- O calendário de retirada dos modelos e a política de retirada no Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  e
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- A lista regional de modelos (Models - List, API 2024-10-01), que indica
  `lifecycleStatus` e `deprecation.inference`, a data de retirada:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  A consulta da CLI do Azure `az cognitiveservices model list --location <region>`
  lê os metadados dos modelos regionais. O formato do resultado não foi verificado para esta
  ferramenta; por isso, copie manualmente os valores para o JSON e identifique o comando como
  origem.

De acordo com a referência de permissões do Learn, para listar modelos é necessária a permissão
`Microsoft.CognitiveServices/locations/models/read` e para listar implementações, a permissão
é necessária `Microsoft.CognitiveServices/accounts/deployments/read`. A função incorporada
Leitor tem `*/read` no plano de controlo, pelo que abrange ambas. Esta informação provém
da documentação; não foi testada numa subscrição.

Nunca inclua chaves, tokens, IDs de inquilino ou de subscrição, nem pontos finais, nestes ficheiros.
Os testes analisam os ficheiros desta pasta à procura de GUIDs, caminhos de recursos do Azure e
nomes de anfitrião de pontos finais, tokens bearer, cadeias semelhantes a chaves e caminhos de perfis de utilizador,
mas não conseguem analisar os seus próprios ficheiros.

### Validar uma implementação partilhada (formadores)

Uma implementação partilhada é aquela a que uma turma acede através de uma ligação de projeto ou
de um gateway. Estes passos apenas leem metadados:

1. Leia o nome, a versão e o editor do modelo da implementação (`properties.model`),
   o respetivo SKU (`sku.name`) e a respetiva opção de atualização (`properties.versionUpgradeOption`).
   A referência Deployments - List (API 2024-10-01) descreve-os:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   O comando da CLI do Azure para listar implementações não foi verificado aqui.
2. Escreva uma entrada de inventário. `deployment_type` é o nome do SKU. Indique a
   versão que analisou em `version` e a versão que a implementação disponibiliza atualmente
   em `resolved_version`; uma divergência é rejeitada. A política de atualização tem de ser
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` e
   `OnceCurrentVersionExpired` pode alterar a versão da implementação, e
   uma implementação sem uma versão explícita recebe uma predefinição que pode mudar.
3. Liste as dependências ocultas (avaliadores, modelos de ferramentas, definições de agentes,
   encaminhadores) como `dependencies`.
4. Quando uma ligação de projeto ou um gateway está à frente do modelo, verifique
   ambos os extremos e a versão real do back-end. Uma ligação funcional não é uma aprovação
   do modelo.
5. Volte a executar a verificação preliminar após qualquer alteração de versão, região ou SKU, após um
   aviso do fornecedor e mensalmente.

## Verificação preliminar do Foundry Local

### O que verifica

As verificações são executadas por esta ordem. O Python e o SDK provêm do ambiente, as
verificações do catálogo provêm de dois ficheiros de catálogo guardados e o teste de diagnóstico provém de uma execução em tempo real:

1. O Python está entre 3.11 e 3.14, o intervalo da versão fixa do SDK.
2. A versão instalada de `foundry-local-sdk` é exatamente a versão fixa.
3. O alias consta do catálogo. Não é substituído por outro modelo.
4. O alias e a sua variante de CPU provêm da fonte `Public` com uma licença
   `apache-2.0` ou `MIT` , e a variante de CPU indica um tamanho de transferência. O
   tamanho é comunicado para que o formando o possa ver antes de qualquer transferência.
5. Uma lição com agente exige que o sinalizador de chamada de ferramentas do catálogo seja verdadeiro. Um sinalizador falso
   e um sinalizador não indicado pelo catálogo tornam ambos o modelo não elegível.
6. O teste de diagnóstico é bem-sucedido. A admissão de um modelo depende do que faz, não de um sinalizador: um modelo
   pode indicar que o sinalizador é verdadeiro e, ainda assim, falhar a interação completa com a ferramenta. Uma lição de chat
   exige uma resposta curta e uma lição com agente exige uma interação completa com a ferramenta.

Sem `--live` não há teste de diagnóstico, pelo que o melhor resultado é NOT EXECUTED
(`probe_not_run`, ou `sdk_not_installed` quando o SDK está em falta). Só um
teste de diagnóstico bem-sucedido recebe o estado ACCEPTED. Uma rejeição prevalece sempre sobre um motivo NOT EXECUTED, e ambos
são indicados.

Um alias em falta é rejeitado neste caso. Numa lição, resolva o alias no código em
tempo de execução e ignore-o com uma mensagem clara; nunca o substitua por outro modelo.

### Guardar o catálogo

A ferramenta lê o catálogo a partir de dois ficheiros guardados da CLI do Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

A primeira execução dessa CLI inicia o serviço Foundry Local e pode transferir
fornecedores de execução. A verificação preliminar nunca executa a CLI. O Windows PowerShell 5.1
escreve em UTF-16 quando redireciona com `>`; a ferramenta só lê UTF-8 e comunica
`catalog_unreadable` o problema em vez de tentar adivinhar.

### Executá-la

Uma lição com agente num alias cujo sinalizador de catálogo é falso:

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

A data da verificação é a data de hoje em UTC. Esta máquina não tem Foundry Local, pelo que
a rejeição é indicada juntamente com o motivo NOT EXECUTED. Um alias que passe
todas as verificações do catálogo numa máquina sem Foundry Local recebe NOT EXECUTED, o que
nunca representa uma falha nem uma transferência:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python e SDK

| Python | SDK instalado | Resultado |
|---|---|---|
| 3.11 a 3.14 | `foundry-local-sdk` 2.4.1 | Prossiga com as verificações do catálogo. |
| 3.11 a 3.14 | Qualquer outra versão | REJECTED, `sdk_outside_pin`. |
| 3.11 a 3.14 | Nenhum | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 ou posterior, ou inferior a 3.11 | Qualquer | REJECTED, `python_version_unsupported`. |

Fixe a versão do SDK nos requisitos de uma lição, por exemplo:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Os wheels 2.4.1 e 2.5.0 declaram `Requires-Python: <3.15,>=3.11`. Sem o
marcador, o pip no Python 3.15 resolve silenciosamente para a antiga linha 1.2.x (Foi
observada) a versão 1.2.4 em vez de falhar. Com o marcador, o pip falha explicitamente. Nunca execute
`pip install foundry-local`: esse nome é um marcador de posição de terceiros sem relação.
Instale a partir da origem de pacotes aprovada pela sua organização. A verificação preliminar é
mais rigorosa do que o `==`pip: uma versão de pré-lançamento, pós-lançamento ou local, como
`2.4.1+cpu` é `sdk_outside_pin`.

Os testes rápidos registados quando a versão fixa foi escolhida mostraram que o fluxo da ferramenta meteorológica oficial
respondia corretamente com `qwen2.5-0.5b` no SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
e 2.4.1, e que o SDK 2.5.0 a rejeitava. Execute o teste de diagnóstico em tempo real antes de alterar a
versão fixa.

### Teste de diagnóstico em tempo real

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Com `--live` e sem ficheiros de catálogo, as listas de aliases e variantes provêm do
SDK instalado. Com ambos os ficheiros de catálogo, os ficheiros fornecem o catálogo e o SDK
é usado apenas para o teste de diagnóstico. `--cache-dir` indica ao SDK a localização da cache de modelos.

- A variante já tem de estar na cache local. Uma variante que não esteja na cache é
  ignorada (com o estado NOT EXECUTED `probe_skipped`) e nunca é transferida.
- Uma lição de chat é aprovada com uma resposta de 1 a 40 palavras.
- Uma lição com agente é aprovada quando conclui uma interação completa com uma ferramenta só de leitura,
  `lookup_course_topic`: o modelo tem de chamar a ferramenta, usar o nome correto e
  argumentos válidos, a pesquisa tem de encontrar o tópico e a resposta final tem de
  usar o resultado.
- O texto de erro do teste de diagnóstico é truncado para 500 caracteres. Pode conter caminhos locais, por isso
  leia-o antes de o partilhar.
- A verificação preliminar nunca chama as funções do SDK que transferem um modelo ou
  fornecedores de execução, registam um modelo ou iniciam um serviço Web. Um teste falha se
  um desses nomes aparecer no código.
- O fluxo em tempo real não foi executado com um SDK real. Consulte o final deste ficheiro.

### Ciclo de vida dos modelos locais

Não foi encontrada nenhuma política de ciclo de vida ou de descontinuação do Foundry Local. Registe «não foi encontrado
nenhum aviso», juntamente com a data e as fontes consultadas, no pedido de integração, e
volte a verificar antes da publicação e mensalmente. A verificação preliminar não pode fazer isto
por si. Só pode detetar que um alias deixou de constar do catálogo (`alias_missing`).

Um `phi-3` alias acrescenta o aviso `older_family`: prefira uma família mais recente em novos
exemplos. Esta é uma preferência de atualidade, não um aviso de descontinuação, e um aviso
nunca altera a decisão.

## Regras e respetivos testes

Todas as regras, todos os motivos NOT EXECUTED e todos os avisos têm um teste com o nome `test_` e o respetivo
código. Um teste de salvaguarda em `tests/test_guards.py` falha quando estas tabelas e o
código não coincidem.

### Regras do ciclo de vida

| Regra | Tipo | Significado | Teste |
|---|---|---|---|
| `inventory_incomplete` | não verificado | Falta o caminho do exemplo, o modelo, a localização ou o tipo de implementação. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | não verificado | A versão está vazia, é latest, default ou auto, e não corresponde exatamente à versão analisada. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | excluído | A versão resolvida para a implementação é diferente da versão analisada. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | excluído | A política de atualização pode alterar a implementação para outra versão. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | não verificado | Não está registada nenhuma política de atualização. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | não verificado | Não existe nenhum registo do ciclo de vida para o modelo e a versão. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | não verificado | Os registos abrangem outra localização, pelo que não há provas para esta. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | não verificado | Os registos abrangem outro tipo de implementação, pelo que não há provas para este. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | não verificado | Dois registos da mesma combinação divergem quanto à fase ou às datas. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | excluído | A fase é de pré-visualização. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | excluído | A fase é legada. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | excluído | A fase está em descontinuação, foi descontinuada ou foi retirada. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | não verificado | A fase não é de disponibilidade geral nem uma das fases conhecidas pela verificação preliminar (por exemplo, Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | não verificado | A data de descontinuação está em falta ou não é uma data. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | não verificado | A data de retirada está em falta ou não é uma data. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | excluído | A data de descontinuação é igual ou anterior à data-limite (não verificado quando a data é um limite inferior). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | excluído | A data de retirada é igual ou anterior à data-limite (não verificado quando a data é um limite inferior). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | não verificado | Um limite inferior só é válido para a cloud pública e para um modelo que não tenha sido afinado. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | não verificado | Não há texto de evidência que indique a origem da data de um marco. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | não verificado | O registo não indica nenhuma fonte. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | não verificado | A data da verificação em UTC está em falta, não é uma data ou é posterior à data de referência. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | não verificado | A verificação foi feita há mais de um mês civil relativamente à data de referência. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | excluído, ou não verificado quando a dependência | Uma dependência oculta (avaliador, modelo de ferramenta, definição de agente, encaminhador) não passou as mesmas regras. | `LifecycleRuleTests.test_ineligible_dependency` |

### Ciclo de vida: NOT EXECUTED

| Motivo | Tipo | Significado | Teste |
|---|---|---|---|
| `no_inventory` | não executado | O inventário não indica nenhum exemplo fornecido, pelo que nada foi verificado. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | não executado | Não existem registos do ciclo de vida, pelo que não há provas disponíveis. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | não executado | Os dados do ciclo de vida foram exportados sem iniciar sessão; não constituem prova. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | não executado | Falta um ficheiro de dados, este não é um JSON UTF-8 ou tem uma estrutura incorreta. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Regras do Foundry Local

| Regra | Tipo | Significado | Teste |
|---|---|---|---|
| `python_version_unsupported` | rejeitado | O Python está fora do intervalo de 3.11 a 3.14, correspondente à versão fixa do SDK. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | rejeitado | A versão instalada de foundry-local-sdk não corresponde exatamente à versão fixa. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | rejeitado | O alias não consta do catálogo. Não é substituído por outro modelo. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | rejeitado | O registo do alias ou a respetiva variante de CPU não provém da fonte Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | rejeitado | A licença está em falta ou não é apache-2.0 nem MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | rejeitado | O alias não tem nenhuma variante de CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | rejeitado | A variante de CPU não indica um tamanho de transferência. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | rejeitado | Uma lição de agente requer chamadas a ferramentas e a flag do catálogo é false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | rejeitado | Uma lição de agente requer chamadas a ferramentas e o catálogo não tem uma flag. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | rejeitado | A sondagem foi executada e o modelo não passou, independentemente do valor da flag. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NÃO EXECUTADO

| Motivo | Tipo | O que significa | Teste |
|---|---|---|---|
| `sdk_not_installed` | não executado | foundry-local-sdk não está instalado, por isso não existe Foundry Local neste ambiente. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | não executado | Não foram fornecidos dados do catálogo. Passe os dois ficheiros do catálogo ou use --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | não executado | Falta um ficheiro do catálogo, este não está em formato JSON UTF-8 ou tem uma estrutura incorreta. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | não executado | Não foi pedida nenhuma sondagem em direto. Passe --live com a variante em cache. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | não executado | A variante não está na cache local de modelos; esta verificação prévia nunca faz transferências. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | não executado | Não foi possível abrir o runtime em direto. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: avisos

| Aviso | Tipo | O que significa | Teste |
|---|---|---|---|
| `older_family` | aviso | A família phi-3 é mais antiga; os novos exemplos devem preferir uma família mais recente. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | aviso | A sondagem terminou, mas ocorreu uma falha ao fechar o SDK. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Outros casos e respetivos testes

| Caso | Teste |
|---|---|
| É aceite uma combinação elegível com evidências e ambos os marcos posteriores | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| É rejeitado um marco que coincide com a data-limite | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| É aceite um limite inferior um dia depois da data-limite | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| A amostra é rejeitada se qualquer um dos marcos estiver dentro do período | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| A data-limite é ajustada ao fim do mês | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` versão 2025-12-11 com descontinuação em 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` versão 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Uma descontinuação que só é indicada numa nota de rodapé | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Cada caso de rejeição aciona a sua própria regra | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Um avaliador que já foi descontinuado rejeita a amostra | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Uma exportação sem autenticação NÃO É EXECUTADA | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Cada resultado do ciclo de vida indica zero chamadas de rede | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Uma lição de chat só é aceite após uma sondagem bem-sucedida | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Uma lição de agente só é aceite após uma interação com ferramentas bem-sucedida | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Uma máquina sem Foundry Local NÃO EXECUTA a operação e não abre nada | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Uma execução em direto não toca numa variante que não esteja em cache | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Dados de teste

Todos os dados de teste são ficheiros JSON offline com um `description`. Nenhum contém um inquilino,
uma subscrição, um nome de implementação, uma chave ou um ponto final.

| Dados de teste | Conteúdo |
|---|---|
| `lifecycle/records.json` | Registos do ciclo de vida. Os `gpt-5.2`, `gpt-4o-mini` e `mistral-document-ai-2512` registos contêm valores lidos da lista regional de modelos e do calendário de descontinuação em 2026-12-11 (a `gpt-5.2` descontinuação é um limite inferior). Cada `example-*` registo é SINTÉTICO. |
| `lifecycle/records_unauthenticated.json` | Uma exportação tentada sem iniciar sessão. |
| `lifecycle/inventory_eligible.json` | Amostras SINTÉTICAS aceites em 2026-12-11. |
| `lifecycle/inventory_regression.json` | As três amostras de regressão, todas rejeitadas em 2026-12-11. |
| `lifecycle/inventory_rejections.json` | Amostras SINTÉTICAS que acionam, cada uma, uma regra. |
| `lifecycle/inventory_empty.json` | Sem amostras: NÃO EXECUTADO. |
| `foundry_local/aliases.json` | A estrutura de `foundry model list -o json`: nove registos copiados de uma exportação real e três SINTÉTICOS `example-*` registos para as regras relativas à origem, licença e tamanho. |
| `foundry_local/variants.json` | A estrutura de `foundry model list --variants -o json`, com a mesma divisão entre dados reais e SINTÉTICOS. |
| `foundry_local/environments.json` | Combinações identificadas de Python e SDK, incluindo Python 3.15 e os SDKs 2.5.0 e 1.2.4. São descrições, não interpretadores reais. |
| `foundry_local/probe_results.json` | Resultados de sondagens usados como substitutos de teste. As duas falhas foram registadas com o SDK 2.5.0; as formas correspondentes a uma sondagem bem-sucedida e a uma variante não colocada em cache foram construídas. |

Os caminhos nos inventários são marcadores de posição, não ficheiros deste repositório.
As datas dos registos reais foram consultadas em 2026-12-11 e ficarão desatualizadas: atualize
as com base nas fontes antes de confiar nelas para tomar uma nova decisão.

## O que não foi verificado

- A sondagem em direto do Foundry Local não foi executada com um SDK real. Os testes
  só a exercitam através de um SDK falso (`tests/_fake_sdk.py`).
- Não foi verificado se a inicialização do SDK ou a listagem do respetivo catálogo faz
  pedidos de rede. Considere que `--live` poderá usar a rede.
- Não foi verificado como o catálogo do SDK corresponde à `Public` origem. Numa
  execução registada, o SDK listou 52 aliases, enquanto a CLI listou 53, sem
  `deepseek-r1-1.5b`. Um catálogo em direto indica esse alias como `alias_missing` e uma
  exportação da CLI como `no_cpu_variant`. Ambos rejeitam.
- As estruturas de saída de `az cognitiveservices model list` e de um comando que
  lista implementações não foram verificadas.
- As falhas registadas usam o SDK 2.5.0, não a versão fixada 2.4.1. A
  `lookup_course_topic` sondagem não foi executada com a versão 2.4.1.
- Parte-se do princípio de que existe uma variante de CPU por alias: a primeira listada.
- Uma data e hora sem desvio horário é interpretada como UTC.
- Os testes de proteção são mecanismos de deteção, não provas. Analisam importações e nomes e
  não conseguem demonstrar que nenhum caminho de execução acede à rede.
- Os testes foram executados apenas no Windows, com Python 3.10 a 3.15.2. O caso do Python 3.15
  da verificação prévia do Foundry Local é verificado com um ambiente descrito,
  e não com um SDK num interpretador real do 3.15, porque o SDK fixado não
  suporta o 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->