# Comparar embeddings com um modelo local

Bem-vindo! Este extra opcional acompanha a [lição 14, Embeddings](../../5-NLP/14-Embeddings/README.md). Permite-lhe experimentar um **modelo de embeddings** (um modelo que transforma uma frase numa lista de números) no seu próprio computador, usando o Foundry Local. O percurso necessário não exige conta, chave nem pagamento, e nenhum modelo é transferido até dar autorização.

Vai comparar duas formas de medir a semelhança entre duas frases. A primeira é um simples **saco de palavras** que apenas conta as palavras partilhadas. A segunda é um modelo de embeddings real. Ambos são avaliados com as mesmas 20 perguntas fictícias de apoio ao curso, para que possa ver por si mesmo onde cada um falha.

Nenhuma das outras lições depende desta, por isso pode saltá-la agora e voltar quando quiser.

## O que vai aprender

* Como transformar texto em vetores com um modelo de embeddings local e como é um vetor com 1024 números
* Como medir a semelhança entre dois textos com **similaridade do cosseno**
* Como criar uma referência de saco de palavras com algumas linhas de Python, para poder comparar o modelo de embeddings
* Como avaliar um método com **vizinho mais próximo, deixando um de fora**, e porque uma pontuação precisa do seu *denominador* («15 em 20», não uma percentagem isolada)
* Como analisar manualmente uma resposta errada e decidir quem cometeu o erro: o método, o rótulo ou os dados

## Algumas palavras

| Palavra | O que significa aqui |
|---|---|
| embedding | uma lista de números que representa o significado de um texto, criada por um modelo |
| vetor | qualquer lista de números; aqui, 1024 números para o embedding e 232 contagens de palavras para o saco de palavras |
| similaridade do cosseno | um número entre -1 e 1 que indica até que ponto dois vetores apontam na mesma direção; quanto maior, mais semelhantes |
| saco de palavras | contar a frequência de cada palavra e ignorar a ordem |
| vizinho mais próximo | o item mais semelhante *outro* item |
| deixar um de fora | cada pergunta é comparada com as outras 19, nunca consigo própria |
| rótulo de referência | a resposta que decidimos estar correta antes de qualquer método ver a pergunta |
| denominador | o total em relação ao qual uma pontuação é calculada: em «15 em 20», o denominador é 20 |
| alias | o nome abreviado de um modelo no catálogo do Foundry Local |

## Antes de começar

| O que precisa | Detalhes |
|---|---|
| Python | de 3.11 a 3.14, o intervalo declarado pelo SDK fixado |
| Espaço em disco | cerca de 300 MB para os pacotes Python, mais 495 MB para transferir o modelo (na nossa execução, ocupou 511 MB em disco) |
| Memória | na nossa execução, o script usou cerca de 1,6 GB no pico (1556 MB) |
| Tempo | reserve alguns minutos. Nas nossas execuções, a criação dos embeddings das 36 frases no CPU demorou 32 a 53 segundos, e o script completo demorou 37 a 58 segundos, com o modelo já transferido |
| Conta, chave ou pagamento | nenhum |
| Testado em | Um portátil com Windows 11 x64, com o modelo a ser executado no CPU (consulte Diferenças entre plataformas) |

Se ainda não configurou o Python para o curso, comece por [Como executar o código](../../0-course-setup/how-to-run.md).

## Instalação

Abra um terminal nesta pasta (`lessons/X-Extras/X4-Embeddings`) e crie um **ambiente virtual**, uma pasta privada para pacotes.

No Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

No macOS ou Linux (só testámos os comandos do Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` contém uma linha: `foundry-local-sdk==2.4.1; python_version < "3.15"`. O `==` fixa deliberadamente uma versão: é a versão que testámos, e [lição X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) explica por que motivo uma versão mais recente não é automaticamente melhor. Não testámos este laboratório com o SDK 2.5.0. O marcador `python_version < "3.15"` impede o pip de prosseguir com uma versão do Python não suportada pelo SDK, e o script termina então com uma mensagem clara. O pacote é `foundry-local-sdk`; um pacote chamado `foundry-local` é outra coisa.

## Veja antes de transferir

Um modelo é um ficheiro grande, por isso este laboratório nunca o transfere sem o seu conhecimento. Primeiro, veja o que o seu catálogo disponibiliza (isto não transfere nada):

```powershell
python 01_compare_embeddings.py --list
```

*Exemplo de execução em 2026-12-12, portátil com Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Use o mais pequeno. O modelo 8b é mais de dez vezes maior e não o executámos. Não existe um alias predefinido de propósito: é você que escolhe o modelo.

Em seguida, execute o script com o alias. Se o modelo não estiver disponível e não tiver dado autorização, o script apresenta os detalhes, informa que nada foi transferido e termina com o código de saída 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Para autorizar, acrescente a opção. A transferência é feita uma única vez:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Uma nota sobre a verificação de modelos do curso

O curso tem uma [verificação prévia do modelo](../../../etc/model-preflight/README.md) que verifica um modelo antes de uma lição o utilizar. Para `qwen3-embedding-0.6b` aceitou os detalhes do catálogo (uma variante para CPU, 495 MB, `apache-2.0`, uma origem pública), mas as sondagens em tempo real só sabem testar um modelo de chat ou um modelo de chamada de ferramentas. Não conseguiu sondar um modelo de embeddings e nunca transfere modelos. Por isso, a verificação em tempo real deste laboratório é o próprio laboratório: este script recusa um modelo cuja tarefa não seja `embeddings` ou cuja licença não seja `apache-2.0` ou `mit`, e executámo-lo uma vez com o modelo real (consulte O que testámos).

## Passo 1: Faça primeiro uma previsão

Abra `support_questions.json`. Contém 20 perguntas fictícias, cada uma com um rótulo de referência: `setup`, `notebook`, `concept`, `ethics` ou `other`. Por exemplo, «Qual é a diferença entre sobreajustamento e subajustamento?» tem o rótulo `concept`.

Antes de executar qualquer coisa, anote uma estimativa: em 20 perguntas, quantas terão um vizinho mais próximo com o *mesmo* rótulo, para o saco de palavras e para o modelo de embeddings? Depois execute o laboratório e compare.

## Passo 2: Execute-o

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

O script faz cinco coisas, por esta ordem:

1. apresenta os detalhes do modelo e verifica-os;
2. cria embeddings das 20 perguntas e das 16 frases de `pairs.json` num único pedido e apresenta a forma e o tempo;
3. cria um vetor de saco de palavras para os mesmos textos (um vocabulário de 232 palavras);
4. para cada pergunta, encontra a pergunta mais semelhante *outra* com cada método e verifica os rótulos de referência;
5. apresenta a pontuação de cada método, a tabela de pares e as perguntas a rever.

Opções úteis: `--limit 10` usa apenas as primeiras 10 perguntas (a pontuação passa então a ser em 10), e `--results-json out.json` guarda as pontuações e os tempos, sem os vetores.

*Exemplo de execução (excerto), portátil com Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Em quatro execuções no mesmo computador, as duas pontuações foram iguais (7 em 20 e 15 em 20); apenas os tempos mudaram. Trata-se de **uma** experiência pequena: consulte Limitações assumidas.

## Passo 3: Mesmo significado ou mesmas palavras?

`pairs.json` tem 8 pares de frases fictícias. Quatro partilham um significado e poucas palavras (`same_meaning`), e quatro partilham palavras, mas não o significado (`shared_words`). O script apresenta a similaridade do cosseno de cada par para ambos os métodos:

| Par | Tipo | Saco de palavras | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Nos quatro pares com `same_meaning` o embedding apresentou sempre um valor superior ao do saco de palavras. Para p05 e p06, o saco de palavras apresentou um valor superior, apesar de os significados serem diferentes. Analise com atenção p07 e p08: o embedding atribuiu a p07 0.964, um valor elevado para um par que classificámos como *não* partilhando um significado. É um resultado que merece ser analisado, não ocultado: abra `pairs.json` e decida se a culpa é do par, do nosso rótulo ou do modelo. Tenha também em conta que os valores de cosseno de modelos diferentes estão em escalas diferentes, pelo que 0.6 num modelo não significa o mesmo que 0.6 noutro.

## Passo 4: Analise manualmente um erro

Na nossa execução, o método de embeddings teve 5 erros: q03↔q04, q06, q08 e q10. Por exemplo, q03 («Qual é a diferença entre sobreajustamento e subajustamento?», com o rótulo de referência `concept`) teve q04 («Como pode um conjunto de treino que representa insuficientemente alguns grupos conduzir a resultados injustos?», com o rótulo de referência `ethics`) como vizinho mais próximo, com um cosseno de 0.581, e q04 apontou de volta para q03. Ambas são perguntas sobre a forma como um modelo aprende com os dados, pelo que um leitor poderia discutir os rótulos.

Escolha um dos seus próprios erros e faça três perguntas: o *modelo* está errado, o *rótulo* é discutível ou os *dados* são demasiado limitados para o método encontrar um vizinho melhor? Escreva uma frase para cada pergunta. Só a primeira indica um erro do modelo.

## Como interpretar os resultados

* **Uma pontuação é uma contagem em relação a um denominador.** «15 em 20» significa que 15 das 20 perguntas tiveram um vizinho mais próximo com o mesmo rótulo.
* **Cada `ERR` linha** apresenta a pergunta, o respetivo vizinho mais próximo e o cosseno. Verifique o rótulo de referência do vizinho.
* **O script termina deliberadamente com um aviso:** é uma execução num conjunto minúsculo e não mostra qual dos métodos é melhor.

## Exercícios

1. **Altere o vocabulário.** Em `embedding_tools.py`, localize `tokenize` e faça com que elimine as palavras `the`, `a`, `is`, `how` e `i`. Execute os testes offline e, em seguida, o laboratório. A pontuação do saco de palavras mudou? Apresente-a com o respetivo denominador.
2. **Escreva um novo par.** Adicione um nono par a `pairs.json` que, na sua opinião, o saco de palavras classificará incorretamente e o embedding classificará corretamente. Execute o laboratório. A sua previsão estava certa?
3. **Altere o rótulo.** Copie `support_questions.json` para um novo ficheiro, altere um rótulo de referência que considere discutível e execute com `--questions your-file.json`. Como mudou a pontuação e o que lhe diz isso sobre uma pontuação baseada em 20 itens?
4. **Use `--limit`.** Execute com `--limit 10`. Porque é que uma pontuação em 10 não é comparável com uma pontuação em 20?
5. **Experimente o outro modelo.** Se tiver espaço em disco para 5773 MB, execute `--list` e, em seguida, o alias 8b com `--consent-download`. Compare os *tipos* de erros. Nunca compare um vetor de um modelo com um vetor de outro.

## Limitações assumidas

* **20 perguntas são muito poucas para constituir uma referência de comparação.** Uma resposta certa a mais ou a menos altera a pontuação em 5 pontos percentuais. As perguntas foram escritas pelos mesmos autores dos rótulos.
* **Uma execução não prova nada sobre qual dos métodos é melhor.** O resultado diz respeito a este modelo, a estes dados e a este computador.
* **O saco de palavras usado aqui é a referência mais simples possível.** Uma referência melhor (por exemplo, uma que atribua pesos maiores às palavras raras) poderia ter melhores resultados, mas não testámos nenhuma.
* **Os vetores de modelos diferentes não podem ser comparados** entre si, porque os números têm significados diferentes.
* **Apenas dados fictícios.** Não cole mensagens reais de alunos nem qualquer informação confidencial num modelo, a menos que tenha autorização para o fazer. As instruções permanecem no seu computador, porque o script não utiliza a rede para gerar embeddings de texto. A transferência do modelo utiliza a rede e o SDK poderá continuar a contactar a rede para obter os seus próprios componentes. Não inspecionámos o tráfego de rede.
* **Verifique a licença.** O laboratório só aceita modelos cujos metadados indiquem `apache-2.0` ou `mit`. Os metadados correspondem à declaração do publicador.

## Custos e segurança

| Item | O que esperar |
|---|---|
| Custo | nenhum. Sem conta, chave ou serviço alojado |
| Transferência | uma vez, cerca de 495 MB para `qwen3-embedding-0.6b` (cerca de 511 MB em disco na nossa execução) |
| Memória | cerca de 1,6 GB no pico da nossa execução |
| Tempo de CPU | 32 a 53 segundos para gerar embeddings de 36 frases nas nossas quatro execuções |
| Localização do modelo | numa pasta de cache com o nome do laboratório: `.ai-for-beginners-x4` na sua pasta de utilizador, se não indicar `--cache-dir` |
| Como o eliminar | feche qualquer programa que o utilize e, em seguida, elimine essa pasta. No Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. No macOS ou Linux: `rm -rf ~/.ai-for-beginners-x4`. Verifique primeiro o caminho, pois a eliminação não pode ser anulada |

## Resolução de problemas

| O que vê | Porque acontece | O que fazer |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Ou o pip apresenta `Ignoring foundry-local-sdk: markers ...` | A sua versão do Python é mais recente do que as versões suportadas pelo SDK | Crie um ambiente virtual com Python 3.11 a 3.14 e volte a instalar |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | O SDK não está instalado no ambiente que executa o script | Instale os requisitos nesse ambiente |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | O alias está mal escrito ou não consta do seu catálogo | Execute `--list` e copie um alias daí. Não foi transferido nada |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Este é o passo de consentimento, não um erro | Aceite com `--consent-download` |
| `cached: False` apesar de já ter transferido o modelo | O SDK procurou numa pasta diferente | Adicione `--cache-dir <folder with your downloaded models>` |
| A execução demora um minuto ou mais | A geração de embeddings numa CPU é lenta e, num computador ocupado, é ainda mais lenta | Aguarde e feche os programas de que não precisa |
| As suas pontuações diferem dos exemplos | Outra versão do SDK, ficheiros do modelo ou hardware | Compare os números *com os respetivos denominadores* e os tipos de erros |

## Diferenças entre plataformas

Segundo a documentação da Microsoft, o Foundry Local é compatível com Windows, macOS (com Apple Silicon) e Linux. **Executámos este laboratório num portátil com Windows 11 x64, utilizando o modelo na CPU.** Não o executámos em macOS nem em Linux, e não utilizámos variantes para GPU ou NPU. O laboratório pede deliberadamente a variante para CPU, para que todos os alunos obtenham o mesmo tipo de execução.

A página do Microsoft Learn «Generate text embeddings with Foundry Local» apresenta uma forma aparentemente mais recente de ler um embedding (uma `embedding.dimensions` propriedade). Essa propriedade não existe na versão fixada do SDK, a 2.4.1, por isso este laboratório descodifica os números em bruto, em `01_compare_embeddings.py`. Se atualizar para uma versão mais recente do SDK, volte a executar os testes offline e o laboratório.

## O que testámos e o que não testámos

| O quê | Como | Estado |
|---|---|---|
| Matemática, saco de palavras, vizinho mais próximo, pontuação, formatação, adaptador do SDK com um SDK simulado, fluxo de consentimento e documentos | Os testes offline, sem SDK nem modelo: `python -W error -m unittest discover -s tests`, em Windows 11 x64 | Executado: 70 testes passaram com Python 3.11.18, 3.12.16, 3.13.14 e 3.14.10 |
| O modelo real | O script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: quatro execuções, a primeira com a transferência | Executado |
| `--list`, o alias desconhecido e o ramo de consentimento (pasta de cache vazia, nada transferido) | Python 3.13.14 | Executado |
| O modelo 8b | | **Não executado** |
| macOS, Linux, GPU e NPU | | **Não executado** |
| SDK 2.5.0 | | **Não executado** |
| Os comandos bash deste README | | **Não executado** |
| As verificações preliminares do curso neste modelo | As verificações do catálogo foram aprovadas; as verificações em tempo real não se aplicam a um modelo de embeddings (consulte a nota acima) | Parcialmente executado |

## Executar os testes offline

```powershell
python -W error -m unittest discover -s tests
```

Não precisam de SDK nem de modelo e demoram menos de um segundo.

## Próximos passos

Se quiser experimentar um modelo alojado, consulte o [extra do Microsoft Foundry](../X3-Foundry/README.md). Essa opção requer uma subscrição do Azure e poderá ter custos, e este laboratório não depende dela. Para executar localmente um modelo de chat pequeno, consulte o [extra do Foundry Local](../X2-FoundryLocal/README.md).

## Ficheiros nesta pasta

| Ficheiro | Descrição |
|---|---|
| `README.md` | Este laboratório |
| `01_compare_embeddings.py` | O script de linha de comandos e o adaptador do Foundry Local |
| `embedding_tools.py` | O código auxiliar: cosseno, saco de palavras, vizinho mais próximo, pontuação e formatação |
| `support_questions.json` | As 20 perguntas fictícias com as respetivas etiquetas de referência (o mesmo ficheiro que em X2) |
| `pairs.json` | Os 8 pares de frases fictícias |
| `requirements.txt` | O SDK fixado |
| `tests/test_tools.py` | Testes offline do código auxiliar e dos dados |
| `tests/test_lab.py` | Testes offline do script, com um SDK simulado |
| `tests/test_docs.py` | Testes offline que mantêm este README e o código sincronizados |

## Referências

* [Generate text embeddings with Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [What is Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lesson 14: Embeddings](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->