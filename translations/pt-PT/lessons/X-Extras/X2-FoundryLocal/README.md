# Executar um modelo de linguagem pequeno no seu próprio computador com o Foundry Local

Boas-vindas! Este conteúdo opcional mostra-lhe como executar um **modelo de linguagem** (um programa que lê texto e escreve texto) inteiramente **no seu próprio computador**. O percurso obrigatório não requer conta, chave nem pagamento, e nenhum modelo é transferido até autorizar.

Vai dar ao modelo duas tarefas simples. Primeiro, classifica 20 perguntas fictícias sobre apoio a cursos em cinco categorias e depois vai **avaliar** as respostas com regras simples em Python. Em segundo lugar, responde a uma pergunta pedindo a uma pequena função de consulta, só de leitura, (uma **ferramenta**) que indica que aula aborda um tema. Um modelo muito pequeno comete muitos erros, e esse é o objetivo desta aula: vai medir os erros, ler alguns manualmente e decidir até que ponto pode confiar no modelo.

Nenhuma das outras aulas depende desta, por isso pode ignorá-la agora e voltar a ela quando quiser.

## O que vai aprender

* O que é o Foundry Local e como executar um modelo com o respetivo SDK de Python
* Como consultar os dados de um modelo (tamanho, licença, dispositivo) *antes* de aceitar transferi-lo
* Como enviar uma mensagem de chat e consultar a resposta, a contagem de tokens e o tempo de execução
* Como avaliar um modelo com 20 perguntas rotuladas e porque é que uma pontuação precisa do seu *denominador* («6 em 20», e não apenas uma percentagem)
* Como rever manualmente uma resposta errada e decidir se é um erro do modelo, um rótulo discutível ou um problema do sistema de avaliação
* Como um modelo pode chamar uma ferramenta em segurança: verificar os argumentos, executar uma função só de leitura e enviar o resultado de volta

## O que é o Foundry Local?

**O Foundry Local** é um runtime da Microsoft para executar modelos de IA no seu próprio dispositivo. Disponibiliza um **SDK** (kit de desenvolvimento de software: um pacote que permite ao seu código utilizá-lo), um catálogo de modelos preparados para computadores comuns e utilização automática do seu hardware, com o CPU como alternativa. Cada modelo pode ter várias *variantes*. Uma variante é uma compilação de um modelo para um tipo de hardware: o processador (CPU), uma placa gráfica (GPU) ou uma unidade de processamento neuronal (NPU). Esta aula pede sempre a variante CPU, para que todos os formandos tenham o mesmo tipo de execução.

Com o SDK, o modelo é executado **dentro do seu próprio programa Python**, para que não tenha de iniciar um servidor separado. O Foundry Local também tem uma ferramenta de linha de comandos (ainda em pré-visualização) e um servidor Web local opcional. Esta aula não utiliza nenhum dos dois.

É privado? A documentação da Microsoft indica que os pedidos e as respostas são processados no dispositivo e que o Foundry Local pode continuar a utilizar a rede para transferir modelos e componentes e para diagnósticos opcionais. Não precisa de uma subscrição do Azure. A execução local mantém o seu texto no computador, mas não torna um modelo correto ou inofensivo, por isso leia a secção Utilização Responsável antes de utilizar um modelo em algo real.

Alguns termos utilizados nesta aula:

| Termo | O que significa aqui |
|---|---|
| modelo | o ficheiro grande de números que transforma o seu texto numa resposta |
| alias | o nome curto de um modelo no catálogo, por exemplo `qwen2.5-0.5b` (o `0.5b` significa cerca de meio milhar de milhão de números ajustáveis, o que é muito pouco em comparação com os modelos por detrás dos serviços de chat alojados) |
| token | um pequeno fragmento de texto, aproximadamente uma palavra curta ou parte de uma palavra |
| rótulo de referência | a resposta que decidimos ser a correta *antes* de qualquer modelo ver a pergunta |
| denominador | o total pelo qual se divide uma pontuação: em «6 em 20», o denominador é 20 |
| ferramenta | uma função comum que o modelo pode *pedir* ao seu código para executar |

## Antes de começar

| O que precisa | Detalhes |
|---|---|
| Python | 3.11 a 3.14, o intervalo declarado pelo SDK fixado. Executámos a aula com o modelo real em Python 3.13.14 e os testes unitários em todas as versões do intervalo (consulte [O que testámos e o que não testámos](#what-we-tested-and-what-we-did-not)) |
| Espaço em disco | cerca de 300 MB para os pacotes Python, mais 822 MB para o modelo que testámos, depois de aceitar transferi-lo |
| Memória | nos nossos testes, o script utilizou cerca de 1,6 GB no pico |
| Tempo | reserve alguns minutos. Nos nossos testes, o SDK demorou 20 a 36 segundos a iniciar e a aula inteira demorou 97 segundos (a execução mais rápida do nosso script) a 213 segundos (a execução do notebook) num computador ocupado |
| Conta, chave ou pagamento | nenhum |
| Testado em | um portátil com Windows 11 x64, com o modelo a ser executado no CPU (consulte Diferenças entre plataformas) |

Se ainda não configurou o Python para o curso, comece por [Como executar o código](../../0-course-setup/how-to-run.md).

## Instalação

Abra um terminal nesta pasta (`lessons/X-Extras/X2-FoundryLocal`) e crie um **ambiente virtual**. Trata-se de uma pasta privada de pacotes, para que esta aula não altere os seus outros ambientes Python.

No Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

No macOS ou Linux (testámos apenas os comandos do Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` tem de apresentar uma versão entre 3.11 e 3.14. Se utilizar o ambiente conda do curso, execute `python --version` primeiro nesse ambiente, porque este SDK não é instalado em versões anteriores ou posteriores. `pip install -r requirements.txt` instala então o SDK e os componentes necessários, sendo este o único passo de instalação. Não precisa de instalar a ferramenta de linha de comandos do Foundry Local.

O script não precisa de mais nada. Para executar o **notebook** a partir de um novo ambiente virtual, esse ambiente também precisa de um kernel de notebook: execute `pip install ipykernel` nesse ambiente (executámos o notebook com `ipykernel` 7.4.0), ou utilize o ambiente conda do curso, que já o inclui.

### Porquê esta versão específica do SDK?

`requirements.txt` contém uma linha: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** fixa deliberadamente uma versão. Escolhemos a versão mais recente que passou nas nossas verificações, que não é a versão mais recente disponível: em 2026-12-11, a versão mais recente no índice de pacotes que utilizámos era a 2.5.0. Num pequeno teste de ferramenta que não faz parte desta pasta (uma ferramenta meteorológica e, em seguida, um segundo pedido que envia o resultado da ferramenta de volta), a versão 2.4.1 utilizou o resultado na resposta, mas a versão 2.5.0 fez a mesma chamada à ferramenta e depois respondeu «Lamento, mas não posso ajudar com esse pedido.» Executámos esse teste com a versão 2.4.1 e com a 2.5.0 em 2026-12-11. Verificações anteriores das versões 2.2.1, 2.3.0, 2.3.1 e 2.4.0 também deram uma resposta correta, mas não as repetimos. O chat normal funcionou na versão 2.5.0. O teste utilizou um modelo muito pequeno, por isso não podemos dizer se os modelos maiores são afetados, e não executámos o script desta aula na versão 2.5.0. Fixamos a versão 2.4.1. Se quiser utilizar uma versão mais recente do SDK mais tarde, volte a executar os testes unitários e o passo da ferramenta antes de confiar nela.
* **`; python_version < "3.15"`** é um *marcador*. Indica ao pip que utilize esta linha apenas em versões do Python anteriores à 3.15, porque os metadados do próprio SDK indicam suporte para Python 3.11 a 3.14. No Python 3.15, o pip apresenta `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` e não instala nada; em seguida, o script é interrompido com uma mensagem clara (consulte Resolução de problemas).
* O pacote chama-se **`foundry-local-sdk`**. Um pacote chamado `foundry-local` (sem `-sdk`) não é este SDK, por isso não o instale.

### Verificar a instalação (Não é transferido nenhum modelo)

```powershell
python foundry_local_labeller.py --list
```

Isto inicia o Foundry Local, apresenta os modelos que esta aula pode utilizar e não transfere nenhum modelo. Nos nossos testes, o primeiro arranque demorou 20 a 36 segundos. A lista é limitada deliberadamente: um modelo tem de indicar que a respetiva licença é `apache-2.0` ou `mit`, tem de ter uma variante CPU e tem de ser um modelo de texto para chat ou programação.

*Exemplo de execução em 2026-12-11, num portátil com Windows 11 x64, Python 3.13.14 e SDK 2.4.1 (excerto: três linhas do resultado real do `--list` comando, omitindo as restantes linhas):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Cada linha apresenta o alias, o tamanho da transferência, se o SDK encontrou o modelo na pasta onde o procurou (`downloaded`)e se o catálogo indica que o modelo suporta chamadas a ferramentas. Esta última informação é uma declaração do publicador, não uma prova; por isso, a aula testa essa capacidade com uma execução completa na secção «Permitir que o modelo chame uma ferramenta». Só testámos `qwen2.5-0.5b`. As outras linhas permitem-lhe ver o que o seu próprio catálogo disponibiliza.

Aqui `downloaded=no` foi apresentado apesar de o modelo já estar nesse computador, porque não tínhamos indicado ao script onde se encontravam os modelos. As secções «Verificar antes de transferir» e «Resolução de problemas» explicam porquê.

## Verificar antes de transferir

Um modelo é um ficheiro grande, por isso uma aula nunca deve transferi-lo sem o seu conhecimento. Esta aula nunca o faz. Sempre que o modelo não está disponível, o script apresenta primeiro os dados e é interrompido; só o transfere se adicionar `--consent-download` (no notebook, se alterar `I_CONSENT_TO_DOWNLOAD` para `True`).

| Situação | O que acontece |
|---|---|
| O modelo já está no seu computador | Não há nada para transferir e a aula continua |
| O modelo não está disponível e não deu autorização | O script apresenta os dados, indica que nada foi transferido e é interrompido com o código de saída 2 |
| O modelo não está disponível e adicionou `--consent-download` | O script transfere-o, apresentando uma linha por cada 10%, e continua |

Os dados incluem o alias, a variante exata, o dispositivo, o tamanho da transferência, a licença e a pasta onde os ficheiros seriam guardados. Eis o que observámos num computador em que a pasta predefinida de modelos do SDK estava vazia:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Exemplo de execução em 2026-12-11, num portátil com Windows 11 x64, Python 3.13.14, SDK 2.4.1 e alias qwen2.5-0.5b (resultado real, código de saída 2, nada transferido):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Leia estes dados antes de dar autorização. Confirme que tem espaço em disco e uma ligação que esteja disposto a utilizar, e leia a licença do modelo. A licença apresentada é uma declaração do publicador, por isso leia a licença verdadeira antes de desenvolver algo com base no modelo. Para dar autorização:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Não executámos a transferência, porque o modelo já estava no computador que utilizámos; por isso, não há nenhum resultado real de transferência para apresentar. A lógica de decisão é abrangida pelos testes unitários, que utilizam um modelo simulado.

Se já tiver transferido modelos com a ferramenta de linha de comandos do Foundry Local, o SDK poderá procurar numa pasta diferente da utilizada pela ferramenta. No nosso computador, foi o que aconteceu: o SDK indicou `cached: False` até adicionarmos `--cache-dir <folder with your downloaded models>`. A ferramenta de linha de comandos `foundry cache location` mostra a respetiva pasta.

## ✍️ Exemplo: [Rotular perguntas e chamar uma ferramenta com o Foundry Local](X2-FoundryLocal.ipynb)

Abra o [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notebook e execute as células uma a uma. Selecione o kernel (o ambiente Python) em que executou `pip install -r requirements.txt`. O notebook explica cada passo à medida que avança e inclui o resultado de uma execução real guardado, para que possa comparar os seus resultados. Nenhum modelo é transferido, a menos que altere `I_CONSENT_TO_DOWNLOAD`.

Prefere um terminal? Execute a mesma aula como script a partir desta pasta:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Opção | O que faz |
|---|---|
| `--alias` | O alias do modelo a utilizar. É obrigatório e não tem valor predefinido. `qwen2.5-0.5b` é o alias que *testámos*, não é uma recomendação |
| `--list` | Apresenta os modelos que esta aula pode utilizar e depois termina |
| `--cache-dir` | A pasta que contém os modelos transferidos. Se não a indicar, será utilizada a pasta predefinida do SDK |
| `--consent-download` | Autoriza a transferência do modelo se este não estiver disponível |
| `--system-prompt-file` | Utiliza o seu próprio pedido de sistema, a partir de um ficheiro de texto, em vez do pedido incorporado |
| `--limit N` | Utiliza apenas as primeiras N perguntas. A pontuação utiliza então N como denominador |
| `--skip-tool` | Ignora a execução completa da ferramenta |
| `--results-json` | Grava as respostas em bruto, os tempos e a pontuação num ficheiro JSON |
| `--questions` | Utiliza outro ficheiro de perguntas rotuladas |

O script termina com o código 0 quando é concluído, com o código 1 quando algo falha e com o código 2 quando não executa (por exemplo, um alias que não consta do catálogo ou um modelo que não foi transferido e para o qual não foi dado consentimento).

`qwen2.5-0.5b` é um modelo muito pequeno de uma família mais antiga. Um modelo pequeno mais recente poderá ter melhores resultados, mas não testámos nenhum outro modelo, e cada modelo novo exigiria a sua própria decisão de transferência e as suas próprias verificações.

Os resultados abaixo provêm das nossas execuções do script e do notebook. São todos reais e nenhum foi editado, exceto quando um bloco indica «excerto».

> **Exemplo de execução em 2026-12-11, num portátil com Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB de memória; o modelo foi executado no CPU; partilhado com outros programas e ocupado na altura), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** O modelo já estava neste computador e indicámos `--cache-dir` como localização. Os seus tempos serão diferentes.

## Uma conclusão de chat

Uma **conclusão de chat** consiste numa pergunta e numa resposta. O script carrega o modelo para a memória (9,2 segundos na execução do notebook) e pede-lhe que explique um perceptrão numa frase, limitando a resposta a 80 tokens para que um computador lento não tenha de esperar por um ensaio longo.

*Exemplo de execução em 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (execução do script, excerto):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

O que observar:

* A resposta termina a meio de uma frase. `finish: length` indica que o limite de 80 tokens a interrompeu, não que o modelo tenha terminado. `finish: stop` significaria que o modelo terminou por si próprio.
* Pedimos *uma* frase e obtivemos várias. Os modelos pequenos ignoram muitas vezes as instruções sobre o comprimento.
* Fluência não é o mesmo que correção. «Classificação binária» significa duas classes, mas a resposta diz «dois ou mais grupos». Um texto fluido pode ocultar um erro, e é por isso que o resto da lição avalia as respostas em vez de confiar na forma como soam.
* A temperatura é 0, o que significa que o modelo escolhe sempre o token seguinte mais provável, pelo que a mesma pergunta deverá produzir a mesma resposta. Isso torna os resultados *repetíveis*. Mas não os torna corretos.

## Rotular as perguntas e avaliar as respostas

`support_questions.json` contém 20 **inventadas** perguntas que um formando poderia enviar a este curso, sem dados de formandos reais. Cada uma tem um rótulo de referência. Há cinco rótulos (`setup`, `notebook`, `concept`, `ethics` e `other`) e quatro perguntas por rótulo. Um programa que adivinhasse sempre o *mesmo* rótulo acertaria 4 em 20, tal como aconteceria, em média, com palpites aleatórios (uma em cada cinco). Esse é o valor que o modelo tem de superar para demonstrar que está a fazer algo útil.

A **instrução de sistema** é a instrução que o modelo lê antes de cada pergunta. Esta é a instrução incorporada:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Cada pergunta é enviada ao modelo como `Question: <the question>` seguida de `Label:`, numa sessão de chat nova, para que uma pergunta nunca veja outra. Cada resposta está limitada a 16 tokens.

Os modelos nem sempre respondem com uma única palavra clara, por isso o avaliador é rigoroso e simples. `normalise_answer` remove os espaços no início e no fim, converte a resposta em minúsculas e conserva a sua **primeira sequência de letras**. Assim, `Setup.` e `**Setup**` passam a `setup`, e `I think this is about ethics` passa a `i`, que não é um rótulo. Uma resposta vazia ou que não seja um dos cinco rótulos conta como **inválida**. Está errada e continua a contar no total de 20. Poderá discordar desta regra. É uma regra que *nós* definimos, e uma regra diferente produziria uma pontuação diferente.

`score_labels` compara as respostas normalizadas com os rótulos de referência. Devolve o número de respostas corretas, o total (o denominador), o número de respostas inválidas e uma **tabela de confusão**: com uma linha por rótulo de referência e uma coluna por resposta, pelo que as respostas corretas ficam na diagonal. Não apresenta uma percentagem, porque uma percentagem de 20 perguntas parece mais precisa do que realmente é.

*Exemplo de execução em 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (execução do script com a instrução incorporada, excerto):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Como interpretar:

* O modelo acertou em **6 em 20** perguntas, face a 4 em 20 se adivinhasse sempre um rótulo. Acertar em mais duas perguntas não é **uma** prova de que seja um bom classificador e, com apenas 20 perguntas, uma ou duas respostas podem alterar o resultado.
* O modelo **nunca** respondeu `concept` ou `other`. Respondeu `notebook` 8 vezes e `ethics` 7 vezes, pelo que 15 das 20 respostas utilizaram apenas essas duas palavras.
* 3 das 20 respostas foram **inválidas**: `activation`, `convolutions` e `language` são palavras copiadas da pergunta, não rótulos.
* As respostas são curtas (37 tokens de conclusão para as 20 respostas), mas as instruções e a pergunta são reenviadas em cada chamada. É daí que vêm os 2636 tokens de instrução.
* Os tempos correspondem a um computador partilhado e ocupado. As mesmas 20 perguntas demoraram 70,21 segundos nesta execução do script e 84,74 segundos na execução do notebook, que também produziu as mesmas 20 respostas em bruto.

### Relato honesto de uma alteração à instrução

Depois da primeira execução, experimentámos **uma** alteração à instrução: a última linha, `Reply with the label only: one lowercase word and nothing else.`, passou a ser `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Eis todas as execuções que fizemos:

| Execução (script ou notebook) | Instrução | Corretas | Inválidas | Tempo para 20 chamadas |
|---|---|---|---|---|
| Script | Incorporada | 6 em 20 | 3 em 20 | 70,21 s |
| Notebook | Incorporada | 6 em 20 | 3 em 20 | 84,74 s |
| Script | Última linha alterada | 7 em 20 | 4 em 20 | 47,83 s |

* A linha alterada modificou **15 das 20 respostas** (apenas 5 permaneceram iguais após a normalização), mas a pontuação aumentou uma pergunta (de 6 para 7 em 20) e o número de respostas inválidas passou de 3 para 4. Uma alteração que aumenta a pontuação em uma pergunta de 20 é ruído, não progresso.
* O ponto cego do modelo mudou. Com a instrução incorporada, nunca respondeu `concept` ou `other`. Com a linha alterada, nunca respondeu `setup` ou `notebook`.
* Editámos a instrução *depois de* lermos os erros do modelo nestas mesmas 20 perguntas, pelo que o resultado de 7 em 20 **não é uma estimativa imparcial** do desempenho da instrução alterada em perguntas novas. As perguntas e a instrução também têm os mesmos autores. Considere todos estes números um exercício em sala de aula, não uma referência de avaliação.

## Analisar manualmente um erro

Uma pontuação oculta *porquê* uma resposta estava errada, pelo que o script termina a rotulagem com uma lista de todas as perguntas que não classificou como corretas (14 em 20 na execução acima), juntamente com a resposta em bruto. Cabe-lhe ler algumas delas. Eis uma análise passo a passo.

*Exemplo de execução em 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (execução do script, excerto: 2 das 14 entradas):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Análise detalhada de q17**

1. **Leia a pergunta.** Menciona um notebook de uma lição específico e uma célula dentro dele. A instrução diz que `notebook` significa «um problema ou uma pergunta sobre a execução de um notebook de uma lição específico», pelo que o rótulo de referência está de acordo com a instrução.
2. **Leia as outras definições da instrução.** `setup` significa «instalar ou configurar software, ambientes, kernels, hardware ou espaços de trabalho na cloud». A definição menciona *kernels*, e um kernel que reinicia continuamente enquanto carrega imagens pode indicar um problema de memória, que é uma questão de hardware. A instrução aponta nos dois sentidos.
3. **Dê um parecer.** Este é um **rótulo de referência discutível** e as definições dos rótulos sobrepõem-se. Não se trata de um erro claro do modelo: outro leitor poderia razoavelmente escolher `setup`.
4. **Decida o que fazer.** Mantenha o rótulo de referência tal como está. Alterar um rótulo depois de ver a resposta do modelo aumentaria a pontuação pela razão errada. Se pretender alterar um rótulo ou uma definição, faça-o *antes* de uma execução e, em seguida, avalie novamente as 20 perguntas.

**Nem todos os erros são como este.** Leia q03: «Qual é a diferença entre sobreajustamento e subajustamento?», que recebeu `ethics`. Nenhuma interpretação dessa pergunta torna `ethics` correto, pelo que esse é um erro claro do modelo. Classificar os erros por tipo diz-lhe mais do que a pontuação, por si só. E, se o rótulo de referência de q17 fosse `setup`, a primeira execução teria uma pontuação de 7 em 20 em vez de 6: um único rótulo discutível pode alterar a pontuação em uma pergunta inteira, o que mostra quão pouco 20 perguntas nos podem dizer.

## Permitir que o modelo chame uma ferramenta

Uma **ferramenta** (também chamada *chamada de função*) é uma função Python normal que o modelo pode pedir ao seu código para executar. O modelo nunca executa nada por si próprio: escreve o nome de uma ferramenta e alguns argumentos, e **o seu código decide** se a executa. A ferramenta desta lição é `lookup_lesson(topic)`. É deliberadamente simples e segura: só lê uma tabela escrita dentro de `foundry_local_labeller.py`, não abre ficheiros nem utiliza a rede, e devolve o título e o caminho de uma lição ou uma `error`.

O processo de ida e volta tem quatro passos:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Nunca confie nos argumentos recebidos de um modelo.** Chegam como texto, e o texto pode estar vazio, ser demasiado longo, ter o tipo errado ou nem sequer ser JSON. `run_tool_call` verifica o nome da ferramenta e os argumentos *antes de* executar a pesquisa: exatamente uma chave, `topic`, que contenha uma cadeia de 1 a 60 caracteres. Estas chamadas foram inventadas por nós (não são resultados do modelo):

*Exemplo de execução em 2026-12-11, SDK 2.4.1 (execução do notebook; não há qualquer modelo envolvido neste bloco):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Agora, o processo de ida e volta real com o modelo. Nós *forçamos* o primeiro passo com `ToolChoice.REQUIRED`, para que a demonstração apresente sempre uma chamada de ferramenta.

*Exemplo de execução em 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (execução do script):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

O que observar:

* **O processo de ida e volta funcionou.** O modelo escreveu `{"topic":"perceptron"}`, o nosso código verificou a chamada, executou a pesquisa e enviou o resultado de volta. Como forçámos o primeiro passo, esta execução não nos diz se o modelo teria escolhido utilizar a ferramenta por iniciativa própria. Não testámos isso.
* **Compare o texto final com o resultado da ferramenta.** A primeira frase corresponde ao título `Perceptron` e à pasta `lessons/3-NeuralNetworks/03-Perceptron/` (o modelo omitiu o nome do ficheiro `README.md`). A segunda frase **não** veio da ferramenta, que devolveu apenas um título e um caminho. Foi acrescentada pelo modelo e diz muito pouco. Um resultado de ferramenta pode sustentar parte de uma resposta sem a sustentar por completo.
* **`True` na última linha é uma verificação pouco fiável.** Só indica que a resposta menciona a pasta ou o caminho da lição. Não indica que todas as afirmações da resposta estejam fundamentadas.

## Exercícios

Cada exercício utiliza apenas o notebook, o script e esta pasta, e não requer transferências adicionais.

1. **Analise manualmente um erro.** Escolha uma pergunta da sua lista de erros que *não seja* q17. Anote a pergunta, o rótulo de referência, a resposta em bruto e o seu parecer: *erro do modelo*, *rótulo de referência discutível*, *avaliador demasiado rigoroso* ou *instrução pouco clara*. Se escolher «rótulo de referência discutível», indique que rótulo atribuiria e porquê. Um modelo:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Superar o valor de referência?** Compare a pontuação do modelo com a pontuação de «adivinhar sempre um rótulo», que é 4 em 20. Com apenas 20 perguntas, a diferença é suficientemente grande para significar alguma coisa? O que precisaria de descobrir?
3. **Altere o prompt e, em seguida, faça uma verificação justa.** Copie o prompt do sistema para o seu próprio ficheiro de texto, altere a redação e execute o script com `--system-prompt-file`. Tome nota de cada formulação que experimentar. Se ajustar a redação enquanto consulta estas 20 perguntas, a nova pontuação deixa de ser uma estimativa justa. Escreva 5 a 10 **novas** perguntas com etiquetas de referência *antes de* as executar e indique ambas as pontuações, com os respetivos denominadores.
4. **Ensine uma nova palavra à ferramenta.** A ferramenta ainda não conhece a palavra "neuron", por isso `lookup_lesson("neuron")` devolve um erro. Em `foundry_local_labeller.py`, adicione `"neuron"` às palavras-chave da entrada Perceptron na `LESSONS` tabela, chame `lookup_lesson("neuron")` e confirme que agora devolve a lição Perceptron. Em seguida, execute os testes unitários a partir desta pasta: `python -m unittest discover -s tests`. Não precisam de SDK nem de modelo. Por fim, altere a palavra-chave para `"Neuron"` com inicial maiúscula e volte a executar os testes. Qual teste falha e por que razão também falha a pesquisa? (Sugestão: a pesquisa converte o tópico para minúsculas antes de o comparar.)

## Utilização responsável

* **Um modelo com meio milhar de milhão de parâmetros não é um bom classificador.** A pontuação acima é prova disso. Também é uma pontuação obtida com 20 perguntas inventadas, escritas pelos mesmos autores do prompt; por isso, encare-a como um exercício de sala de aula e não como uma referência de desempenho. Não utilize um modelo como este para tomar decisões sobre pessoas reais, incluindo mensagens de alunos reais.
* **Verifique o que o modelo diz, mesmo depois de uma chamada a uma ferramenta.** O texto final de "Deixar o modelo chamar uma ferramenta" contém uma afirmação que a ferramenta nunca devolveu. Compare uma resposta com o resultado da ferramenta antes de a repetir.
* **Utilize dados inventados ou dados cujo uso tenha sido autorizado.** Não cole mensagens de alunos reais, dados pessoais ou informações confidenciais num modelo, a menos que tenha autorização para o fazer e saiba para onde vão os dados. A execução local mantém o *modelo* no seu computador. A lição instrui o SDK a não enviar telemetria não essencial, mas não inspecionámos o tráfego de rede, pelo que não podemos garantir que nada sai do seu computador. A transferência de um modelo utiliza a rede.
* **Imponha limites de segurança às ferramentas.** Valide o que o modelo envia, disponibilize apenas o necessário, mantenha as ferramentas em modo só de leitura a menos que alguém aprove a ação e registe o que foi executado. `lookup_lesson` lê uma tabela fixa e nada mais.
* **Verifique a licença.** A lição só aceita modelos cujos metadados indiquem `apache-2.0` ou `mit`. Os metadados são uma declaração do publicador, por isso leia a licença de qualquer modelo antes de o utilizar.
* **Indique o que mediu.** Indique sempre a pontuação com o respetivo denominador, o modelo, a versão do SDK e o prompt, e diga se alterou o prompt depois de ver os erros.

## Resolução de problemas

Tudo o que se segue é normal quando experimenta algo novo; nada disto é um erro da sua parte.

| O que vê | Por que acontece | O que fazer |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Ou o pip apresenta `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | A sua versão do Python é mais recente do que o intervalo suportado pelo SDK | Crie um novo ambiente virtual com Python 3.11 a 3.14 e volte a instalar |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | O SDK não está instalado no ambiente que executa o código. Num notebook, esse ambiente é o do kernel, não o do terminal | Instale os requisitos nesse ambiente e reinicie o kernel |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | O alias está mal escrito ou não consta do seu catálogo | Execute `--list` e copie um alias da lista. Não foi transferido nenhum modelo |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Este é o passo de consentimento, não um erro | Aceite com `--consent-download`, ou consulte a linha seguinte |
| `cached: False` ou `downloaded=no`, mas já transferiu o modelo | O SDK procurou numa pasta diferente daquela onde está o modelo | Adicione `--cache-dir <folder with your downloaded models>` (no notebook, defina `CACHE_DIR`) |
| Alterou `CACHE_DIR` no notebook, mas nada mudou | O SDK já está em execução neste kernel e mantém a primeira definição | Reinicie o kernel e volte a executar as células desde o início |
| O primeiro arranque é lento ou a execução completa demora vários minutos | Nos nossos testes, o arranque do SDK demorou entre 20 e 36 segundos; num computador ocupado, demora mais | Aguarde e feche os programas de que não precisa. Nos nossos testes, o script utilizou cerca de 1,6 GB de memória no pico |
| Uma resposta termina a meio de uma frase e apresenta `finish: length` | O limite de tokens interrompeu-a | Aumente `max_output_tokens`, ou aceite-a, como a etapa de classificação faz deliberadamente |
| As suas pontuações são diferentes dos exemplos apresentados aqui | Outra versão do SDK, ficheiros de modelo, hardware ou prompt produzem respostas diferentes | Compare os valores *com os respetivos denominadores*, e compare os tipos de erros, não a pontuação exata |
| Depois de atualizar o SDK por sua conta, a etapa da ferramenta responde «Lamento, mas não posso ajudar com esse pedido.» | Foi isso que observámos num pequeno teste da ferramenta com o SDK 2.5.0 (consulte «Por que razão esta versão específica do SDK?») | Volte à versão fixada ou volte a executar a etapa da ferramenta e os testes unitários antes de confiar na nova versão |
| A etapa da ferramenta termina com um erro que menciona `multi-call assistant turn` (o script apresenta `FAILED: FoundryLocalException: ...`) | O modelo pediu duas chamadas a ferramentas numa só resposta, mas `ask_with_tool` devolve um resultado apenas para a primeira chamada, e o SDK espera um resultado para cada chamada. Não observámos isto nas três execuções desta lição (duas execuções do script e uma do notebook) | Ignore a etapa com `--skip-tool`, ou altere `ask_with_tool` para responder a todas as chamadas: um `ToolResultItem` para cada ID de chamada, todos no mesmo pedido de seguimento |

## Diferenças entre plataformas

O Foundry Local é compatível com Windows, macOS (com Apple silicon) e Linux, de acordo com a documentação da Microsoft. **Executámos esta lição num portátil com Windows 11 x64, com o modelo a funcionar na CPU.** O portátil também tem processadores gráficos (GPUs) e uma unidade de processamento neural (NPU), mas não os utilizámos. Não executámos a lição em macOS nem em Linux, pelo que não podemos afirmar que o SDK fixado seja instalado nesses sistemas, nem que o mesmo alias e a mesma variante de CPU estejam disponíveis no seu catálogo. Execute `--list` para ver o que o seu computador disponibiliza. Se faltar um alias, o script termina com uma mensagem clara e não transfere nada.

A lição pede a **variante de CPU** de um modelo de propósito, para que todos os alunos tenham o mesmo tipo de execução. Um catálogo também pode disponibilizar variantes para GPU e NPU. Não as testámos e podem ser mais rápidas ou comportar-se de forma diferente. Os comandos para criar e ativar um ambiente virtual variam entre Windows e macOS ou Linux (consulte «Instalação»), e a pasta predefinida para os modelos transferidos depende do seu sistema; por isso, adicione `--cache-dir` se o script não conseguir encontrar um modelo que já tenha transferido.

## O que testámos e o que não testámos

| O quê | Como | Estado |
|---|---|---|
| Avaliador, ferramenta de pesquisa, verificações de argumentos, normalização de respostas, decisões de consentimento | 62 testes unitários com um modelo simulado, sem SDK nem modelo: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Executado |
| Os mesmos 62 testes unitários nas outras versões do intervalo | O mesmo comando no Windows 11 x64 com Python 3.11.18, 3.12.16, 3.14.10 e 3.15.2, em ambientes sem o SDK (os testes não precisam dele) | Executado |
| Instalação do SDK no Python 3.14 | Num novo ambiente virtual com Python 3.14.10, `pip install -r requirements.txt` foram instalados `foundry-local-sdk` 2.4.1 e `onnxruntime` 1.31.0, e ambos foram importados. Os 62 testes também passaram nesse ambiente. Não foi carregado nenhum modelo | Executado (de verificação rápida) |
| Conclusão de chat, classificação de 20 perguntas e ciclo de chamada à ferramenta com o modelo real | O script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (duas execuções, uma com o prompt alterado) | Executado |
| O notebook | Uma execução do princípio ao fim, num kernel novo, com o modelo já no computador | Executado |
| O ramo de consentimento | O script num computador em que a pasta predefinida do SDK não continha nenhum modelo | Executado |
| Mensagens de omissão | Um alias inexistente (Python 3.13.14) e Python 3.15.2 (uma simulação de execução do pip e o script, sem o SDK) | Executado |
| A transferência propriamente dita | | **Não executado** (o modelo já estava no computador) |
| O script com um modelo real em Python 3.11, 3.12 e 3.14, e a instalação do SDK em 3.11 e 3.12 | | **Não executado** |
| macOS, Linux, variantes para GPU e NPU | | **Não executado** |
| Qualquer modelo que não seja `qwen2.5-0.5b`; deixar o modelo escolher a ferramenta por si próprio | | **Não executado** |
| Um pequeno teste da ferramenta com o SDK 2.4.1 e 2.5.0, não incluído nesta pasta | Uma ferramenta meteorológica, seguida de um segundo pedido que envia o resultado de volta: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Executado |
| SDK 2.5.0 com o próprio script desta lição | | **Não executado** (consulte «Por que razão esta versão específica do SDK?») |

## O que fazer a seguir

Se quiser experimentar um modelo alojado, consulte o extra [Microsoft Foundry](../X3-Foundry/README.md). Essa opção requer uma subscrição do Azure e pode ter custos, e esta lição não depende dela. Para ver como um modelo local converte frases em vetores, experimente o extra de [embeddings](../X4-Embeddings/README.md).

## Ficheiros nesta pasta

| Ficheiro | Descrição |
|---|---|
| `README.md` | Esta lição |
| `X2-FoundryLocal.ipynb` | O notebook, com o resultado de uma execução real guardado |
| `foundry_local_labeller.py` | O código auxiliar e o script de linha de comandos: o avaliador, a ferramenta de pesquisa e o adaptador do Foundry Local |
| `support_questions.json` | As 20 perguntas inventadas com as respetivas etiquetas de referência |
| `requirements.txt` | O SDK fixado |
| `tests/test_scorer.py` | Os testes unitários offline |

## Referências

* [O que é o Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Começar a utilizar o Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Referência do SDK do Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Referência da CLI do Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (a ferramenta de linha de comandos está em pré-visualização)
* [Foundry Local no GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->