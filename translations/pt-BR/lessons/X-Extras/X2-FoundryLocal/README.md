# Execute um modelo de linguagem pequeno no seu próprio computador com o Foundry Local

Boas-vindas! Este complemento opcional mostra como executar um **modelo de linguagem** (um programa que lê texto e escreve texto) inteiramente **no seu próprio computador**. O percurso obrigatório não exige conta, chave nem pagamento, e nenhum modelo é baixado até você autorizar.

Você dará ao modelo duas pequenas tarefas. Primeiro, ele classifica 20 perguntas fictícias de suporte a cursos em cinco categorias, e você **avalia** as respostas usando regras simples em Python. Em seguida, ele responde a uma pergunta consultando uma pequena função de busca, somente de leitura, para descobrir (qual **lição**) aborda um tópico. Um modelo muito pequeno comete muitos erros, e esse é o objetivo desta lição: você vai medir os erros, analisar alguns deles manualmente e decidir até que ponto pode confiar no modelo.

Nenhuma das outras lições depende desta, então você pode ignorá-la agora e voltar quando quiser.

## O que você vai aprender

* O que é o Foundry Local e como executar um modelo com o SDK do Python
* Como ver informações sobre um modelo (tamanho, licença, dispositivo) *antes* de aceitar baixá-lo
* Como enviar uma mensagem de chat e ler a resposta, a contagem de tokens e o tempo de execução
* Como avaliar um modelo com 20 perguntas rotuladas e por que uma pontuação precisa do seu *denominador* (“6 de 20”, não apenas uma porcentagem)
* Como revisar manualmente uma resposta errada e decidir se é um erro do modelo, um rótulo discutível ou um problema do avaliador
* Como um modelo pode chamar uma ferramenta com segurança: verificar os argumentos, executar uma função somente de leitura e enviar o resultado de volta

## O que é o Foundry Local?

**O Foundry Local** é um ambiente de execução da Microsoft para executar modelos de IA no seu próprio dispositivo. Ele oferece um **SDK** (kit de desenvolvimento de software: um pacote que permite que seu código o utilize), um catálogo de modelos preparados para computadores comuns e o uso automático do seu hardware, com a CPU como alternativa. Cada modelo pode estar disponível em várias *variantes*. Uma variante é uma versão compilada de um modelo para um tipo de hardware: o processador (CPU)uma placa de vídeo (GPU) ou uma unidade de processamento neural (NPU). Esta lição sempre solicita a variante para CPU, para que todos os alunos tenham o mesmo tipo de execução.

Com o SDK, o modelo é executado **dentro do seu próprio programa Python**, então você não precisa iniciar um servidor separado. O Foundry Local também tem uma ferramenta de linha de comando (ainda em versão prévia) e um servidor Web local opcional. Esta lição não usa nenhum dos dois.

É privado? A documentação da Microsoft diz que os prompts e as respostas são processados no dispositivo e que o Foundry Local ainda pode usar a rede para baixar modelos e componentes e para diagnósticos opcionais. Ele não exige uma assinatura do Azure. A execução local mantém seu texto no computador, mas não torna um modelo correto ou inofensivo; portanto, leia a seção Uso responsável antes de usar um modelo em algo real.

Algumas palavras usadas nesta lição:

| Termo | O que significa aqui |
|---|---|
| modelo | o arquivo grande de números que transforma seu texto em uma resposta |
| alias | o nome curto de um modelo no catálogo, como `qwen2.5-0.5b` (o `0.5b` significa cerca de meio bilhão de números ajustáveis, o que é muito pouco em comparação com os modelos por trás dos serviços de chat hospedados) |
| token | um pequeno trecho de texto, aproximadamente uma palavra curta ou parte de uma palavra |
| rótulo correto | a resposta que decidimos ser a certa *antes* de qualquer modelo ver a pergunta |
| denominador | o total usado como base para uma pontuação: em “6 de 20”, o denominador é 20 |
| ferramenta | uma função comum que o modelo pode *pedir* para seu código executar |

## Antes de começar

| O que você precisa | Detalhes |
|---|---|
| Python | 3.11 a 3.14, intervalo declarado pelo SDK fixado. Executamos a lição com o modelo real no Python 3.13.14 e os testes de unidade em todas as versões do intervalo (consulte [O que testamos e o que não testamos](#what-we-tested-and-what-we-did-not)) |
| Espaço em disco | cerca de 300 MB para os pacotes Python, mais 822 MB para o modelo que testamos, depois que você autorizar o download |
| Memória | nos nossos testes, o script usou cerca de 1,6 GB no pico |
| Tempo | reserve alguns minutos. Nos nossos testes, o SDK levou de 20 a 36 segundos para iniciar, e a lição inteira levou 97 segundos (a execução mais rápida do nosso script) até 213 segundos (a execução do notebook) em um computador ocupado |
| Conta, chave ou pagamento | nenhum |
| Testado em | um notebook Windows 11 x64, com o modelo executado na CPU (consulte Diferenças entre plataformas) |

Se você ainda não configurou o Python para o curso, comece com [Como executar o código](../../0-course-setup/how-to-run.md).

## Instalação

Abra um terminal nesta pasta (`lessons/X-Extras/X2-FoundryLocal`) e crie um **ambiente virtual**. Essa é uma pasta privada de pacotes, para que esta lição não altere seus outros ambientes Python.

No Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

No macOS ou Linux (testamos apenas os comandos do Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` deve exibir uma versão entre 3.11 e 3.14. Se você usar o ambiente conda do curso, execute `python --version` primeiro nele, pois este SDK não é instalado em versões anteriores ou posteriores. `pip install -r requirements.txt` e, em seguida, instala o SDK e os componentes necessários, que são a única etapa de instalação. Você não precisa instalar a ferramenta de linha de comando do Foundry Local.

O script não precisa de mais nada. Para executar o **notebook** em um ambiente virtual novo, esse ambiente também precisa de um kernel de notebook: execute `pip install ipykernel` nele (executamos o notebook com `ipykernel` 7.4.0)ou use o ambiente conda do curso, que já inclui esse componente.

### Por que esta versão exata do SDK?

`requirements.txt` contém uma linha: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** fixa uma versão de propósito. Escolhemos a versão mais recente que passou nas nossas verificações, que não é a versão mais recente disponível: em 2026-12-11, a versão mais recente no índice de pacotes que usamos era a 2.5.0. Em um pequeno teste de ferramenta que não faz parte desta pasta (uma ferramenta de clima, seguida por uma segunda solicitação que envia o resultado da ferramenta de volta), a versão 2.4.1 usou o resultado na resposta, mas a 2.5.0 fez a mesma chamada de ferramenta e depois respondeu “Desculpe, mas não posso ajudar com essa solicitação”. Executamos esse teste com a 2.4.1 e com a 2.5.0 em 2026-12-11. Verificações anteriores das versões 2.2.1, 2.3.0, 2.3.1 e 2.4.0 também deram uma resposta correta, e não as repetimos. O chat simples funcionou na 2.5.0. O teste usou um modelo muito pequeno, então não podemos dizer se modelos maiores são afetados, e não executamos o script desta lição com a 2.5.0. Fixamos a versão 2.4.1. Se quiser usar um SDK mais recente depois, execute novamente os testes de unidade e a etapa da ferramenta antes de confiar nele.
* **`; python_version < "3.15"`** é um *marcador*. Ele informa ao pip para usar esta linha somente no Python anterior à versão 3.15, pois os próprios metadados do SDK dizem que ele é compatível com Python 3.11 a 3.14. No Python 3.15, o pip exibe `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` e não instala nada; em seguida, o script para com uma mensagem clara (consulte Solução de problemas).
* O pacote se chama **`foundry-local-sdk`**. Um pacote chamado `foundry-local` (sem `-sdk`) não é este SDK, então não o instale.

### Verifique a instalação (Nenhum modelo é baixado)

```powershell
python foundry_local_labeller.py --list
```

Isso inicia o Foundry Local, exibe os modelos que esta lição pode usar e não baixa nenhum modelo. Nos nossos testes, a primeira inicialização levou de 20 a 36 segundos. A lista é limitada de propósito: o modelo precisa indicar que a licença é `apache-2.0` ou `mit`, ter uma variante para CPU e ser um modelo de texto para chat ou programação.

*Exemplo de execução em 2026-12-11, notebook Windows 11 x64, Python 3.13.14, SDK 2.4.1 (trecho: três linhas da saída real do `--list` comando, com as outras linhas omitidas):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Cada linha mostra o alias, o tamanho do download, se o SDK encontrou o modelo na pasta que verificou (`downloaded`)e se o catálogo informa que o modelo é compatível com chamadas de ferramentas. Essa última informação é uma declaração do editor, não uma prova; por isso, a lição testa essa capacidade com uma execução completa na seção “Permita que o modelo chame uma ferramenta”. Testamos apenas `qwen2.5-0.5b`. As outras linhas estão incluídas para que você veja o que o seu próprio catálogo oferece.

Aqui `downloaded=no` foi exibido mesmo que o modelo já estivesse no computador, porque não tínhamos informado ao script onde estavam os modelos. As seções “Confira antes de baixar” e “Solução de problemas” explicam o motivo.

## Confira antes de baixar

Um modelo é um arquivo grande, então uma lição nunca deve baixá-lo sem avisar. Esta lição nunca faz isso. Sempre que o modelo estiver ausente, o script primeiro exibe as informações e para; ele só baixa o modelo se você adicionar `--consent-download` (no notebook, se você alterar `I_CONSENT_TO_DOWNLOAD` para `True`).

| Situação | O que acontece |
|---|---|
| O modelo já está no seu computador | Não há nada para baixar, e a lição continua |
| O modelo está ausente e você não autorizou o download | O script exibe as informações, informa que nada foi baixado e para com o código de saída 2 |
| O modelo está ausente e você adicionou `--consent-download` | O script baixa o modelo, exibindo uma linha a cada 10%, e continua |

As informações são o alias, a variante exata, o dispositivo, o tamanho do download, a licença e a pasta onde os arquivos seriam armazenados. Veja o que observamos em um computador cuja pasta padrão de modelos do SDK estava vazia:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Exemplo de execução em 2026-12-11, notebook Windows 11 x64, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (saída real, código de saída 2, nada baixado):*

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

Leia estas informações antes de autorizar. Confira se você tem espaço em disco e uma conexão que esteja disposto a usar, e leia a licença do modelo. A licença listada é uma declaração do editor; portanto, leia a licença real antes de criar qualquer coisa com base no modelo. Para autorizar:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Não executamos o download em si, pois o modelo já estava no computador que usamos; portanto, não há uma saída real de download para mostrar. A lógica de decisão é coberta pelos testes de unidade, que usam um modelo fictício.

Se você já baixou modelos com a ferramenta de linha de comando do Foundry Local, o SDK pode procurar em uma pasta diferente daquela usada pela ferramenta. No nosso computador, isso aconteceu: o SDK indicou `cached: False` até adicionarmos `--cache-dir <folder with your downloaded models>`. O comando da ferramenta de linha de comando `foundry cache location` mostra a pasta dela.

## ✍️ Exemplo: [Rotulando perguntas e chamando uma ferramenta com o Foundry Local](X2-FoundryLocal.ipynb)

Abra o [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notebook e execute célula por célula. Selecione o kernel (o ambiente Python) em que você executou `pip install -r requirements.txt`. O notebook explica cada etapa à medida que avança e inclui a saída de uma execução real salva, para que você possa comparar os resultados. Nenhum modelo é baixado, a menos que você altere `I_CONSENT_TO_DOWNLOAD`.

Prefere um terminal? Execute a mesma lição como um script nesta pasta:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Opção | O que faz |
|---|---|
| `--alias` | O alias do modelo a ser usado. É obrigatório e não tem valor padrão. `qwen2.5-0.5b` é o alias que *testamos*, não é uma recomendação |
| `--list` | Lista os modelos que esta lição pode usar e, em seguida, para |
| `--cache-dir` | A pasta que contém os modelos baixados. Não informe esse argumento para usar a pasta padrão do SDK |
| `--consent-download` | Autoriza o download do modelo, caso ele esteja ausente |
| `--system-prompt-file` | Usa seu próprio prompt de sistema, de um arquivo de texto, em vez do prompt integrado |
| `--limit N` | Usa apenas as primeiras N perguntas. A pontuação usa N como denominador |
| `--skip-tool` | Ignora a execução completa da ferramenta |
| `--results-json` | Grava as respostas brutas, os tempos e a pontuação em um arquivo JSON |
| `--questions` | Usa outro arquivo de perguntas rotuladas |

O script termina com o código 0 quando é concluído, 1 quando algo falha e 2 quando é ignorado (por exemplo, um alias que não está no catálogo ou um modelo que não foi baixado sem que o consentimento tenha sido dado).

`qwen2.5-0.5b` é um modelo muito pequeno de uma família mais antiga. Um modelo pequeno mais novo pode ter um desempenho melhor, mas não testamos nenhum outro modelo, e cada modelo novo exigiria sua própria decisão de download e suas próprias verificações.

Os resultados abaixo vêm de nossas execuções do script e do notebook. Todos são reais, e nenhum foi editado, exceto quando um bloco indica “trecho”.

> **Execução de exemplo em 2026-12-11, laptop com Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB de memória; o modelo foi executado na CPU, compartilhada com outros programas e ocupada naquele momento), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** O modelo já estava neste computador e nós o apontamos `--cache-dir` para ele. Seus tempos serão diferentes.

## Uma conclusão de chat

Uma **conclusão de chat** consiste em uma pergunta e uma resposta. O script carrega o modelo na memória (9,2 segundos na execução do notebook) e pede que ele explique um perceptron em uma frase, limitando a resposta a 80 tokens para que um computador lento não precise esperar por um texto longo.

*Execução de exemplo em 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (execução do script, trecho):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

O que observar:

* A resposta termina no meio de uma frase. `finish: length` indica que nosso limite de 80 tokens a encerrou, não o modelo. `finish: stop` significaria que o próprio modelo terminou.
* Pedimos *uma* frase e recebemos várias. Modelos pequenos frequentemente ignoram instruções de tamanho.
* Fluência não é o mesmo que correção. “Classificação binária” significa duas classes, mas a resposta diz “dois ou mais grupos”. Um texto bem escrito pode esconder um erro, por isso o restante da lição avalia as respostas em vez de confiar na forma como elas soam.
* A temperatura é 0, o que significa que o modelo sempre escolhe o próximo token mais provável; portanto, a mesma pergunta deveria produzir a mesma resposta. Isso torna os resultados *reproduzíveis*. Mas não os torna corretos.

## Rotular as perguntas e avaliar as respostas

`support_questions.json` contém 20 **perguntas fictícias** que um aluno poderia enviar para este curso, sem dados reais de alunos. Cada uma tem um rótulo de referência. Há cinco rótulos (`setup`, `notebook`, `concept`, `ethics` e `other`) quatro perguntas para cada rótulo. Um programa que sempre adivinhasse o rótulo *mesmo* acertaria 4 de 20, assim como uma tentativa aleatória acertaria, em média, (uma em cada cinco). Esse é o valor que o modelo precisa superar para mostrar que está fazendo algo útil.

A **instrução do sistema** é a instrução que o modelo lê antes de cada pergunta. Esta é a instrução integrada:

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

Cada pergunta é enviada ao modelo como `Question: <the question>` seguida de `Label:`, em uma nova sessão de chat, para que uma pergunta nunca veja outra. Cada resposta é limitada a 16 tokens.

Os modelos nem sempre respondem com uma única palavra clara, então o avaliador é rigoroso e simples. `normalise_answer` remove os espaços nas duas extremidades, converte a resposta para minúsculas e mantém a **primeira sequência de letras**. Assim, `Setup.` e `**Setup**` se tornam `setup`, e `I think this is about ethics` se torna `i`, que não é um rótulo. Uma resposta vazia ou que não seja um dos cinco rótulos é considerada **inválida**. Ela está errada e ainda assim entra no total de 20. Você pode discordar dessa regra. É uma regra que *nós* definimos, e uma regra diferente produziria uma pontuação diferente.

`score_labels` compara as respostas normalizadas com os rótulos de referência. Ela retorna o número de acertos, o total (o denominador), o número de respostas inválidas e uma **matriz de confusão**: com uma linha para cada rótulo de referência e uma coluna para cada resposta, de modo que as respostas corretas ficam na diagonal. Ela não exibe porcentagens, porque uma porcentagem calculada com 20 perguntas parece mais precisa do que realmente é.

*Execução de exemplo em 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (execução do script com a instrução integrada, trecho):*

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

Como interpretar isto:

* O modelo acertou **6 de 20** perguntas, contra 4 de 20 ao sempre adivinhar um único rótulo. Duas perguntas a mais é **não** uma evidência de que se trata de um bom classificador; com apenas 20 perguntas, uma ou duas respostas podem mudar o resultado.
* O modelo **nunca** respondeu `concept` ou `other`. Respondeu `notebook` 8 vezes e `ethics` 7 vezes, então 15 das 20 respostas usaram apenas essas duas palavras.
* 3 das 20 respostas foram **inválidas**: `activation`, `convolutions` e `language` são palavras copiadas da pergunta, não rótulos.
* As respostas são curtas (37 tokens de conclusão para todas as 20 respostas), mas a instrução e a pergunta são enviadas novamente a cada chamada. É daí que vêm os 2636 tokens de prompt.
* Os tempos são de um computador compartilhado e bastante ocupado. As mesmas 20 perguntas levaram 70,21 segundos nesta execução do script e 84,74 segundos na execução do notebook, que também produziu as mesmas 20 respostas brutas.

### Um relato honesto de uma mudança na instrução

Depois da primeira execução, testamos **uma** mudança na instrução: a última linha, `Reply with the label only: one lowercase word and nothing else.`, passou a ser `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Estas são todas as execuções que fizemos:

| Execução (script ou notebook) | Instrução | Acertos | Inválidas | Tempo para 20 chamadas |
|---|---|---|---|---|
| Script | Integrada | 6 de 20 | 3 de 20 | 70,21 s |
| Notebook | Integrada | 6 de 20 | 3 de 20 | 84,74 s |
| Script | Última linha alterada | 7 de 20 | 4 de 20 | 47,83 s |

* A linha alterada modificou **15 das 20 respostas** (apenas 5 permaneceram iguais após a normalização), mas a pontuação mudou em uma pergunta (de 6 para 7 de 20) e o número de respostas inválidas passou de 3 para 4. Uma mudança que altera a pontuação em uma pergunta de um total de 20 é ruído, não progresso.
* O ponto cego do modelo mudou. Com a instrução integrada, ele nunca respondeu `concept` ou `other`. Com a linha alterada, nunca respondeu `setup` ou `notebook`.
* Editamos a instrução *depois de* analisar os erros do modelo nessas mesmas 20 perguntas, então 7 de 20 **não é uma estimativa justa** do desempenho da instrução alterada em perguntas novas. As perguntas e a instrução também têm os mesmos autores. Considere todos esses números um exercício de sala de aula, não um benchmark.

## Analise um erro manualmente

Uma pontuação não revela *por que* uma resposta estava errada; por isso, o script termina a rotulagem com uma lista de todas as perguntas que não foram consideradas corretas (14 de 20 na execução acima), junto com a resposta bruta. Sua tarefa é ler algumas delas por conta própria. Veja uma análise passo a passo.

*Execução de exemplo em 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (execução do script, trecho: 2 das 14 entradas):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Análise detalhada de q17**

1. **Leia a pergunta.** Ela menciona um notebook específico da lição e uma célula dentro dele. A instrução diz que `notebook` significa “um problema ou uma pergunta sobre a execução de um notebook específico da lição”, então o rótulo de referência é coerente com a instrução.
2. **Leia as outras definições da instrução.** `setup` significa “instalar ou configurar software, ambientes, kernels, hardware ou espaços de trabalho na nuvem”. Ela menciona *kernels*, e um kernel que continua reiniciando enquanto carrega imagens pode indicar um problema de memória, que é uma questão de hardware. A instrução aponta para as duas possibilidades.
3. **Dê seu veredito.** Este é um **rótulo de referência discutível** em meio a definições de rótulos sobrepostas. Não é um erro claro do modelo: outro leitor poderia escolher razoavelmente `setup`.
4. **Decida o que fazer.** Mantenha o rótulo de referência como está. Alterar um rótulo depois de ver a resposta do modelo aumentaria a pontuação pelo motivo errado. Se quiser mudar um rótulo ou uma definição, faça isso *antes* de uma execução e, depois, avalie novamente as 20 perguntas.

**Nem todo erro é como este.** Leia q03: “Qual é a diferença entre sobreajuste e subajuste?”, que recebeu `ethics`. Nenhuma interpretação dessa pergunta torna `ethics` correto, então esse é um erro claro do modelo. Classificar os erros por tipo informa mais do que a pontuação isolada. E, se o rótulo de referência de q17 fosse `setup`, a primeira execução teria pontuação de 7 em 20 em vez de 6: um único rótulo discutível pode alterar a pontuação em uma pergunta inteira, o que mostra o quanto 20 perguntas podem revelar tão pouco.

## Deixe o modelo chamar uma ferramenta

Uma **ferramenta** (também chamada de *chamada de função*) é uma função Python comum que o modelo pode solicitar que seu código execute. O modelo nunca executa nada por conta própria: ele escreve o nome de uma ferramenta e alguns argumentos, e **seu código decide** se deve executá-la. A ferramenta desta lição é `lookup_lesson(topic)`. Ela é intencionalmente pequena e segura: lê apenas uma tabela escrita dentro de `foundry_local_labeller.py`, não abre arquivos, não usa a rede e retorna o título e o caminho de uma lição ou um `error`.

A interação de ida e volta tem quatro etapas:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Nunca confie em argumentos recebidos de um modelo.** Eles chegam como texto, e o texto pode estar vazio, ser longo demais, ter o tipo errado ou nem sequer ser JSON. `run_tool_call` verifica o nome da ferramenta e os argumentos *antes que* a consulta seja executada: exatamente uma chave, `topic`, contendo uma string de 1 a 60 caracteres. Essas chamadas foram inventadas por nós; (elas não são saídas do modelo):

*Execução de exemplo em 2026-12-11, SDK 2.4.1 (execução do notebook; nenhum modelo é usado neste bloco):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Agora, a interação real de ida e volta com o modelo. Nós *forçamos* a primeira etapa com `ToolChoice.REQUIRED`, para que a demonstração sempre mostre uma chamada de ferramenta.

*Execução de exemplo em 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (execução do script):*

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

* **A interação de ida e volta funcionou.** O modelo escreveu `{"topic":"perceptron"}`, nosso código verificou, executou a consulta e enviou o resultado de volta. Como forçamos a primeira etapa, esta execução não nos diz se o modelo teria escolhido usar a ferramenta por conta própria. Não testamos isso.
* **Compare o texto final com o resultado da ferramenta.** A primeira frase corresponde ao título `Perceptron` e à pasta `lessons/3-NeuralNetworks/03-Perceptron/` (o modelo omitiu o nome do arquivo `README.md`). A segunda frase **não** veio da ferramenta, que retornou apenas um título e um caminho. O modelo a acrescentou, mas ela diz muito pouco. Um resultado de ferramenta pode dar suporte a parte de uma resposta sem dar suporte a tudo.
* **`True` na última linha é uma verificação fraca.** Ela apenas indica que a resposta menciona a pasta ou o caminho da lição. Não indica que todas as afirmações da resposta tenham respaldo.

## Exercícios

Cada exercício usa apenas o notebook, o script e esta pasta, e não requer nenhum download adicional.

1. **Analise um erro manualmente.** Escolha uma pergunta da sua lista de erros que *não seja* q17. Anote a pergunta, o rótulo de referência, a resposta bruta e seu veredito: *erro do modelo*, *rótulo de referência discutível*, *avaliador rigoroso demais* ou *instrução pouco clara*. Se escolher “rótulo de referência discutível”, diga qual rótulo você daria e por quê. Um modelo:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Supere a linha de base?** Compare a pontuação do modelo com a pontuação de “sempre adivinhar um rótulo”, que é 4 de 20. Com apenas 20 perguntas, a diferença é grande o bastante para significar algo? O que você precisaria descobrir?
3. **Altere o prompt e depois faça uma verificação justa.** Copie o prompt do sistema para seu próprio arquivo de texto, altere a redação e execute o script com `--system-prompt-file`. Anote todas as versões de texto que você experimentar. Se ajustar a redação enquanto analisa estas 20 perguntas, a nova pontuação deixa de ser uma estimativa justa. Escreva de 5 a 10 **novas** perguntas com rótulos de referência *antes de* executá-las e informe ambas as pontuações com seus denominadores.
4. **Ensine uma nova palavra à ferramenta.** A ferramenta ainda não conhece a palavra "neuron", então `lookup_lesson("neuron")` retorna um erro. Em `foundry_local_labeller.py`, adicione `"neuron"` às palavras-chave da entrada Perceptron na `LESSONS` tabela, chame `lookup_lesson("neuron")` e confira se agora ela retorna a lição sobre Perceptron. Depois, execute os testes de unidade desta pasta: `python -m unittest discover -s tests`. Eles não precisam de SDK nem de modelo. Por fim, altere sua palavra-chave para `"Neuron"` com letra maiúscula e execute os testes novamente. Qual teste falha e por que a busca também falha? (Dica: a busca converte o tópico para minúsculas antes de compará-lo.)

## Uso responsável

* **Um modelo com meio bilhão de parâmetros não é um bom classificador.** A pontuação acima é uma evidência disso. Ela também é uma pontuação baseada em 20 perguntas inventadas, escritas pelos mesmos autores do prompt; portanto, trate-a como um exercício em sala de aula, não como um benchmark. Não use um modelo como este para decidir nada sobre pessoas reais, inclusive mensagens de estudantes reais.
* **Confira o que o modelo diz, mesmo depois de uma chamada de ferramenta.** O texto final em "Deixe o modelo chamar uma ferramenta" contém uma afirmação que a ferramenta nunca retornou. Compare uma resposta com o resultado da ferramenta antes de repeti-la.
* **Use dados inventados ou fornecidos com consentimento.** Não cole mensagens de estudantes reais, dados pessoais ou qualquer informação confidencial em um modelo, a menos que você tenha autorização e saiba para onde o texto será enviado. A execução local mantém o *modelo* no seu computador. A lição instrui o SDK a não enviar telemetria não essencial, mas não inspecionamos o tráfego de rede, então não podemos garantir que nada saia do seu computador. Baixar um modelo usa a rede.
* **Imponha limites de segurança às ferramentas.** Valide o que o modelo envia, exponha apenas o necessário, mantenha as ferramentas somente para leitura a menos que uma pessoa aprove a ação e registre o que foi executado. `lookup_lesson` lê uma tabela fixa e nada mais.
* **Confira a licença.** A lição só aceita modelos cujos metadados indiquem `apache-2.0` ou `mit`. Os metadados são uma declaração do publicador; por isso, leia a licença de qualquer modelo antes de usá-lo como base.
* **Informe o que você mediu.** Sempre informe a pontuação com seu denominador, o modelo, a versão do SDK e o prompt, e diga se o prompt foi alterado depois que você viu os erros.

## Solução de problemas

Tudo o que aparece abaixo é normal quando você experimenta algo novo, e nada disso é um erro seu.

| O que você vê | Por que isso acontece | O que fazer |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Ou o pip exibe `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Sua versão do Python é mais recente do que o intervalo compatível com o SDK | Crie um novo ambiente virtual com Python 3.11 a 3.14 e instale novamente |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | O SDK não está instalado no ambiente que executa o código. Em um notebook, esse é o ambiente do kernel, não o do seu terminal | Instale os requisitos nesse ambiente e reinicie o kernel |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | O alias está escrito incorretamente ou não consta no seu catálogo | Execute `--list` e copie um alias da lista. Nenhum modelo foi baixado |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Esta é a etapa de consentimento, não um erro | Concorde com `--consent-download`, ou leia a linha seguinte |
| `cached: False` ou `downloaded=no`, mas você já baixou o modelo | O SDK procurou em uma pasta diferente daquela em que o modelo está | Adicione `--cache-dir <folder with your downloaded models>` (no notebook, defina `CACHE_DIR`) |
| Você alterou `CACHE_DIR` no notebook, mas nada mudou | O SDK já está em execução neste kernel e mantém a primeira configuração | Reinicie o kernel e execute as células novamente desde o início |
| A primeira inicialização é lenta ou a execução inteira leva alguns minutos | Em nossas execuções, a inicialização do SDK levou de 20 a 36 segundos, e um computador ocupado é mais lento | Aguarde e feche os programas desnecessários. Em nossas execuções, o script usou cerca de 1,6 GB de memória no pico |
| Uma resposta para no meio de uma frase e mostra `finish: length` | O limite de tokens encerrou a resposta | Aumente `max_output_tokens`, ou aceite o resultado, como a etapa de rotulagem faz intencionalmente |
| Suas pontuações diferem dos exemplos aqui | Outra versão do SDK, arquivos de modelo, hardware ou prompt pode produzir outras respostas | Compare os números *com seus denominadores*, e compare os tipos de erro, não a pontuação exata |
| Depois que você atualiza o SDK por conta própria, a etapa da ferramenta responde "I'm sorry, but I can't assist with that request." | Foi isso que observamos no SDK 2.5.0 em um pequeno teste de ferramenta (consulte "Por que esta versão específica do SDK?") | Volte para a versão fixada ou execute novamente a etapa da ferramenta e os testes de unidade antes de confiar na nova versão |
| A etapa da ferramenta para com um erro que menciona `multi-call assistant turn` (o script exibe `FAILED: FoundryLocalException: ...`) | O modelo pediu duas chamadas de ferramenta em uma resposta, mas `ask_with_tool` retorna um resultado apenas para a primeira chamada, e o SDK exige um resultado para cada chamada. Não observamos isso nas três execuções desta lição (duas execuções do script e uma do notebook) | Ignore a etapa com `--skip-tool`, ou altere `ask_with_tool` para responder a cada chamada: uma `ToolResultItem` para cada ID de chamada, todas na mesma solicitação de acompanhamento |

## Diferenças entre plataformas

De acordo com a documentação da Microsoft, o Foundry Local é compatível com Windows, macOS (com Apple Silicon) e Linux. **Executamos esta lição em um laptop com Windows 11 x64, usando o modelo na CPU.** O laptop também tem processadores gráficos (GPUs) e uma unidade de processamento neural (NPU), mas não os usamos. Não executamos a lição no macOS nem no Linux, então não podemos afirmar que o SDK fixado será instalado nesses sistemas ou que o mesmo alias e a mesma variante de CPU estejam no seu catálogo. Execute `--list` para ver o que seu computador oferece. Se um alias não estiver disponível, o script será interrompido com uma mensagem clara e não baixará nada.

A lição solicita intencionalmente a **variante de CPU** de um modelo, para que todos os estudantes executem o mesmo tipo de tarefa. Um catálogo também pode oferecer variantes de GPU e NPU. Não as testamos, e elas podem ser mais rápidas ou se comportar de forma diferente. Os comandos para criar e ativar um ambiente virtual variam entre Windows e macOS ou Linux (consulte Instalação), e a pasta padrão para os modelos baixados depende do seu sistema; portanto, adicione `--cache-dir` se o script não encontrar um modelo que você já baixou.

## O que testamos e o que não testamos

| O que | Como | Status |
|---|---|---|
| Avaliador, ferramenta de busca, verificações de argumentos, normalização de respostas, decisões de consentimento | 62 testes de unidade com um modelo simulado, sem SDK nem modelo: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Executado |
| Os mesmos 62 testes de unidade nas outras versões do intervalo | O mesmo comando no Windows 11 x64 com Python 3.11.18, 3.12.16, 3.14.10 e 3.15.2, em ambientes sem o SDK (os testes não precisam dele) | Executado |
| Instalação do SDK no Python 3.14 | Em um novo ambiente virtual no Python 3.14.10, `pip install -r requirements.txt` instalou `foundry-local-sdk` 2.4.1 e `onnxruntime` 1.31.0, e ambos foram importados. Os 62 testes também passaram nesse ambiente. Nenhum modelo foi carregado | Executado (teste básico) |
| Conclusão de chat, rotulagem de 20 perguntas e ciclo completo de chamada à ferramenta com o modelo real | O script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (duas execuções, uma com o prompt alterado) | Executado |
| O notebook | Executado do início ao fim uma vez, em um kernel novo, com o modelo já no computador | Executado |
| A ramificação de consentimento | O script em um computador cuja pasta padrão do SDK não continha um modelo | Executado |
| Ignorar mensagens | Um alias inexistente (Python 3.13.14) e Python 3.15.2 (uma simulação de execução do pip e o script, sem o SDK) | Executado |
| O próprio download | | **Não executado** (o modelo já estava no computador) |
| O script com um modelo real no Python 3.11, 3.12 e 3.14, e a instalação do SDK no 3.11 e 3.12 | | **Não executado** |
| macOS, Linux e variantes de GPU e NPU | | **Não executado** |
| Qualquer modelo diferente de `qwen2.5-0.5b`; deixar o modelo escolher a ferramenta por conta própria | | **Não executado** |
| Um pequeno teste de ferramenta no SDK 2.4.1 e 2.5.0, não incluído nesta pasta | Uma ferramenta de clima, seguida por uma segunda solicitação que envia o resultado de volta: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Executado |
| SDK 2.5.0 com o próprio script desta lição | | **Não executado** (consulte "Por que esta versão específica do SDK?") |

## Próximos passos

Se quiser experimentar um modelo hospedado, consulte o [complemento Microsoft Foundry](../X3-Foundry/README.md). Essa opção exige uma assinatura do Azure e pode ter custos, mas esta lição não depende dela. Para ver como um modelo local transforma frases em vetores, experimente o [complemento de embeddings](../X4-Embeddings/README.md).

## Arquivos nesta pasta

| Arquivo | O que é |
|---|---|
| `README.md` | Esta lição |
| `X2-FoundryLocal.ipynb` | O notebook, com a saída de uma execução real salva nele |
| `foundry_local_labeller.py` | O código auxiliar e o script de linha de comando: o avaliador, a ferramenta de busca e o adaptador do Foundry Local |
| `support_questions.json` | As 20 perguntas inventadas com seus rótulos de referência |
| `requirements.txt` | O SDK fixado |
| `tests/test_scorer.py` | Os testes de unidade offline |

## Referências

* [O que é o Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Introdução ao Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Referência do SDK do Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Referência da CLI do Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (a ferramenta de linha de comando está em versão prévia)
* [Foundry Local no GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->