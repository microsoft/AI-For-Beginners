# Compare embeddings com um modelo local

Boas-vindas! Este extra opcional acompanha [aula 14, Embeddings](../../5-NLP/14-Embeddings/README.md). Ele permite testar um **modelo de embeddings** (um modelo que transforma uma frase em uma lista de números) no seu próprio computador, usando o Foundry Local. O caminho necessário não exige conta, chave nem pagamento, e nenhum modelo é baixado até você autorizar.

Você vai comparar duas maneiras de medir o quanto duas frases são parecidas. A primeira é uma simples **contagem de palavras** que apenas conta as palavras em comum. A segunda é um modelo real de embeddings. As duas são avaliadas com as mesmas 20 perguntas fictícias de suporte ao curso, para que você possa ver por si mesmo onde cada uma falha.

Nenhuma das outras aulas depende desta, então você pode ignorá-la agora e voltar quando quiser.

## O que você vai aprender

* Como transformar texto em vetores com um modelo local de embeddings e como é um vetor de 1024 números
* Como medir a similaridade de dois textos usando **similaridade de cosseno**
* Como criar uma linha de base de contagem de palavras em poucas linhas de Python, para ter algo com que comparar o modelo de embeddings
* Como avaliar um método com **vizinho mais próximo, leave-one-out**, e por que uma pontuação precisa do seu *denominador* (“15 de 20”, não apenas uma porcentagem)
* Como analisar manualmente uma resposta errada e decidir quem errou: o método, o rótulo ou os dados

## Algumas palavras

| Palavra | O que significa aqui |
|---|---|
| embedding | uma lista de números que representa o significado de um texto, criada por um modelo |
| vetor | qualquer lista de números; aqui, 1024 números para o embedding e 232 contagens de palavras para a contagem de palavras |
| similaridade de cosseno | um número de -1 a 1 que indica o quanto dois vetores apontam na mesma direção; quanto maior, mais parecidos |
| contagem de palavras | contar quantas vezes cada palavra aparece e ignorar a ordem |
| vizinho mais próximo | o item mais *semelhante* outro item |
| leave-one-out | cada pergunta é comparada com as outras 19, nunca consigo mesma |
| rótulo de referência | a resposta que decidimos ser correta antes que qualquer método visse a pergunta |
| denominador | o total em relação ao qual uma pontuação é calculada: em “15 de 20”, o denominador é 20 |
| alias | o nome curto de um modelo no catálogo do Foundry Local |

## Antes de começar

| O que você precisa | Detalhes |
|---|---|
| Python | de 3.11 a 3.14, intervalo declarado pelo SDK fixado |
| Espaço em disco | cerca de 300 MB para os pacotes Python, mais 495 MB para baixar o modelo (ele ocupou 511 MB em disco na nossa execução) |
| Memória | o script usou cerca de 1,6 GB no pico da nossa execução (1556 MB) |
| Tempo | reserve alguns minutos. Nas nossas execuções, gerar embeddings das 36 frases na CPU levou de 32 a 53 segundos, e o script inteiro levou de 37 a 58 segundos, com o modelo já baixado |
| Conta, chave ou pagamento | nenhum |
| Testado em | um laptop com Windows 11 x64, com o modelo executado na CPU (consulte Diferenças entre plataformas) |

Se você ainda não configurou o Python para o curso, comece com [Como executar o código](../../0-course-setup/how-to-run.md).

## Instalação

Abra um terminal nesta pasta (`lessons/X-Extras/X4-Embeddings`) e crie um **ambiente virtual**, uma pasta privada para pacotes.

No Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

No macOS ou Linux (testamos apenas os comandos do Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` contém uma linha: `foundry-local-sdk==2.4.1; python_version < "3.15"`. O `==` fixa intencionalmente uma versão: é a versão que testamos, e [aula X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) explica por que uma versão mais nova não é automaticamente melhor. Não testamos este laboratório com o SDK 2.5.0. O marcador `python_version < "3.15"` impede que o pip seja executado em uma versão do Python não compatível com o SDK, e então o script para com uma mensagem clara. O pacote é `foundry-local-sdk`; um pacote chamado `foundry-local` é outra coisa.

## Confira antes de baixar

Um modelo é um arquivo grande, então este laboratório nunca o baixa sem avisar. Primeiro, veja o que o seu catálogo oferece (isso não baixa nada):

```powershell
python 01_compare_embeddings.py --list
```

*Exemplo de execução em 2026-12-12, laptop com Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Use o menor. O modelo 8b é mais de dez vezes maior, e não o executamos. Não há alias padrão de propósito: você escolhe o modelo.

Em seguida, execute o script com o alias. Se o modelo estiver ausente e você não tiver autorizado, ele imprime os dados, informa que nada foi baixado e para com o código de saída 2:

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

Para autorizar, adicione a flag. O download acontece uma vez:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Uma observação sobre a verificação de modelos do curso

O curso tem uma [verificação prévia do modelo](../../../etc/model-preflight/README.md) que verifica um modelo antes de uma aula usá-lo. Para `qwen3-embedding-0.6b` ele aceitou os dados do catálogo (uma variante de CPU, 495 MB, `apache-2.0`, uma fonte pública), mas as verificações ativas só sabem testar um modelo de chat ou um modelo que chama ferramentas. Não foi possível verificar um modelo de embeddings, e ele nunca baixa nada. Portanto, a verificação ativa deste laboratório é o próprio laboratório: este script rejeita um modelo cuja tarefa não seja `embeddings` ou cuja licença não seja `apache-2.0` ou `mit`, e nós o executamos uma vez com o modelo real (consulte O que testamos).

## Etapa 1: faça uma previsão primeiro

Abra `support_questions.json`. Ele contém 20 perguntas fictícias, cada uma com um rótulo de referência: `setup`, `notebook`, `concept`, `ethics` ou `other`. Por exemplo, “Qual é a diferença entre overfitting e underfitting?” é `concept`.

Antes de executar qualquer coisa, anote um palpite: de 20, quantas perguntas terão um vizinho mais próximo com o *mesmo* rótulo, na contagem de palavras e no modelo de embeddings? Depois, execute o laboratório e compare.

## Etapa 2: Execute

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

O script faz cinco coisas, nesta ordem:

1. imprime os dados do modelo e os verifica;
2. gera embeddings para as 20 perguntas e as 16 frases de `pairs.json` em uma única solicitação e imprime as dimensões e o tempo;
3. cria um vetor de contagem de palavras para os mesmos textos (um vocabulário de 232 palavras);
4. para cada pergunta, encontra a pergunta mais *semelhante* entre as demais com cada método e verifica os rótulos de referência;
5. imprime a pontuação de cada método, a tabela de pares e as perguntas para revisar.

Opções úteis: `--limit 10` usa apenas as 10 primeiras perguntas (a pontuação passa a ser calculada sobre 10), e `--results-json out.json` salva as pontuações e os tempos, sem os vetores.

*Exemplo de execução (trecho), laptop com Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Em quatro execuções no mesmo computador, as duas pontuações foram iguais (7 de 20 e 15 de 20); só os tempos mudaram. Este é **um** pequeno experimento: consulte Limitações honestas.

## Etapa 3: Mesmo significado ou mesmas palavras?

`pairs.json` contém 8 pares fictícios de frases. Quatro compartilham um significado e poucas palavras (`same_meaning`), e quatro compartilham palavras, mas não um significado (`shared_words`). O script imprime a similaridade de cosseno de cada par para os dois métodos:

| Par | Tipo | Contagem de palavras | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Para os quatro `same_meaning` pares, o embedding deu um valor maior do que a contagem de palavras todas as vezes. Para p05 e p06, a contagem de palavras deu o valor maior, embora os significados sejam diferentes. Observe p07 e p08 com atenção: o embedding atribuiu 0.964 a p07, um valor alto para um par que rotulamos como *não* compartilhando um significado. É um resultado que vale a pena analisar, não esconder: abra `pairs.json` e decida se o par, nosso rótulo ou o modelo está errado. Observe também que os valores de cosseno de modelos diferentes estão em escalas diferentes, então 0,6 de um modelo não significa o mesmo que 0,6 de outro.

## Etapa 4: Analise manualmente um erro

Na nossa execução, o método de embeddings teve 5 erros: q03↔q04, q06, q08 e q10. Por exemplo, q03 (“Qual é a diferença entre overfitting e underfitting?”, referência `concept`) teve q04 (“Como um conjunto de treinamento que representa pouco alguns grupos pode levar a resultados injustos?”, referência `ethics`) como seu vizinho mais próximo, com cosseno de 0,581, e q04 apontou de volta para q03. Ambas são perguntas sobre como um modelo aprende com dados, então alguém poderia questionar os rótulos.

Escolha um erro seu e faça três perguntas: o *modelo* está errado, o *rótulo* é discutível ou os *dados* são insuficientes para o método encontrar um vizinho melhor? Escreva uma frase para cada. Apenas a primeira é um erro do modelo.

## Como interpretar a saída

* **Uma pontuação é uma contagem relativa a um denominador.** “15 de 20” significa que 15 das 20 perguntas tiveram um vizinho mais próximo com o mesmo rótulo.
* **Cada `ERR` linha** mostra a pergunta, seu vizinho mais próximo e o cosseno. Confira o rótulo de referência do vizinho.
* **O script termina com um aviso de propósito:** é uma execução em um conjunto minúsculo e não mostra qual método é melhor.

## Exercícios

1. **Altere o vocabulário.** Em `embedding_tools.py`, encontre `tokenize` e faça com que ele descarte as palavras `the`, `a`, `is`, `how` e `i`. Execute os testes offline e depois o laboratório. A pontuação da contagem de palavras mudou? Informe-a com seu denominador.
2. **Escreva um novo par.** Adicione um nono par a `pairs.json` que você espera que a contagem de palavras classifique errado e o embedding classifique certo. Execute o laboratório. Sua previsão estava certa?
3. **Altere o rótulo.** Copie `support_questions.json` para um novo arquivo, altere um rótulo de referência que você considere discutível e execute com `--questions your-file.json`. Como a pontuação mudou e o que isso mostra sobre uma pontuação calculada com 20 itens?
4. **Use `--limit`.** Execute com `--limit 10`. Por que uma pontuação calculada sobre 10 não é comparável a uma pontuação calculada sobre 20?
5. **Experimente o outro modelo.** Se você tiver espaço em disco para 5773 MB, execute `--list` e depois o alias 8b com `--consent-download`. Compare os *tipos* de erros. Nunca compare um vetor de um modelo com um vetor de outro.

## Limitações honestas

* **20 perguntas são muito poucas para um benchmark.** Uma resposta correta a mais ou a menos altera a pontuação em 5 pontos percentuais. As perguntas foram escritas pelos mesmos autores dos rótulos.
* **Uma execução não prova nada sobre qual método é melhor.** O resultado vale para este modelo, estes dados e este computador.
* **A contagem de palavras aqui é a linha de base mais simples possível.** Uma linha de base melhor (por exemplo, uma que dê pesos maiores a palavras raras) poderia ter resultados melhores, e não testamos nenhuma.
* **Vetores de modelos diferentes não podem ser comparados** entre si, porque os números significam coisas diferentes.
* **Somente dados fictícios.** Não cole mensagens reais de alunos nem qualquer conteúdo confidencial em um modelo, a menos que você tenha autorização para isso. Os prompts permanecem no seu computador, pois o script não faz chamadas de rede para gerar embeddings do texto. O download do modelo usa a rede, e o SDK ainda pode se conectar à rede para obter seus próprios componentes. Não inspecionamos o tráfego de rede.
* **Verifique a licença.** O laboratório só aceita modelos cujos metadados indiquem `apache-2.0` ou `mit`. Os metadados são uma declaração do publicador.

## Custos e segurança

| Item | O que esperar |
|---|---|
| Custo | nenhum. Sem conta, chave ou serviço hospedado |
| Download | uma vez, cerca de 495 MB para `qwen3-embedding-0.6b` (cerca de 511 MB em disco na nossa execução) |
| Memória | cerca de 1,6 GB no pico da nossa execução |
| Tempo de CPU | 32 a 53 segundos para gerar embeddings de 36 frases em nossas quatro execuções |
| Onde o modelo é armazenado | em uma pasta de cache com o nome do laboratório: `.ai-for-beginners-x4` na sua pasta de usuário, quando você não informa `--cache-dir` |
| Como excluí-lo | feche qualquer programa que o use e, em seguida, exclua essa pasta. No Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. No macOS ou Linux: `rm -rf ~/.ai-for-beginners-x4`. Verifique o caminho primeiro, pois a exclusão não pode ser desfeita |

## Solução de problemas

| O que você vê | Por que isso acontece | O que fazer |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Ou o pip exibe `Ignoring foundry-local-sdk: markers ...` | Sua versão do Python é mais recente do que as versões compatíveis com o SDK | Crie um ambiente virtual com Python 3.11 a 3.14 e instale novamente |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | O SDK não está instalado no ambiente que executa o script | Instale os requisitos nesse ambiente |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | O alias está escrito incorretamente ou não consta no seu catálogo | Execute `--list` e copie um alias da lista. Nada foi baixado |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Esta é a etapa de consentimento, não um erro | Concorde com `--consent-download` |
| `cached: False` embora você já tenha baixado o modelo | O SDK procurou em outra pasta | Adicione `--cache-dir <folder with your downloaded models>` |
| A execução leva um minuto ou mais | A geração de embeddings em uma CPU é lenta, e um computador ocupado é ainda mais lento | Aguarde e feche os programas desnecessários |
| Suas pontuações diferem dos exemplos | Outra versão do SDK, arquivos de modelo ou hardware | Compare os números *com seus denominadores* e os tipos de erros |

## Diferenças entre plataformas

O Foundry Local é compatível com Windows, macOS (com Apple Silicon) e Linux, segundo a documentação da Microsoft. **Executamos este laboratório em um laptop Windows 11 x64, com o modelo na CPU.** Não o executamos no macOS nem no Linux, e não usamos variantes de GPU ou NPU. O laboratório solicita intencionalmente a variante de CPU, para que todos os alunos tenham o mesmo tipo de execução.

A página do Microsoft Learn “Gerar embeddings de texto com o Foundry Local” mostra uma maneira aparentemente mais recente de ler um embedding (uma `embedding.dimensions` propriedade). Essa propriedade não existe no SDK 2.4.1 fixado, então este laboratório decodifica os números brutos por conta própria, em `01_compare_embeddings.py`. Se você atualizar para um SDK mais recente, execute novamente os testes offline e o laboratório.

## O que testamos e o que não testamos

| O quê | Como | Status |
|---|---|---|
| Matemática, saco de palavras, vizinho mais próximo, pontuação, formatação, adaptador do SDK com um SDK simulado, fluxo de consentimento, documentos | Os testes offline, sem SDK nem modelo: `python -W error -m unittest discover -s tests`, no Windows 11 x64 | Executado: 70 testes aprovados no Python 3.11.18, 3.12.16, 3.13.14 e 3.14.10 |
| O modelo real | O script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: quatro execuções, a primeira com o download | Executado |
| `--list`, o alias desconhecido e o fluxo de consentimento (pasta de cache vazia, nada baixado) | Python 3.13.14 | Executado |
| O modelo 8b | | **Não executado** |
| macOS, Linux, GPU e NPU | | **Não executado** |
| SDK 2.5.0 | | **Não executado** |
| Os comandos bash deste README | | **Não executado** |
| As verificações preliminares do curso neste modelo | As verificações do catálogo foram aprovadas; as verificações em tempo real não se aplicam a um modelo de embeddings (consulte a observação acima) | Executado parcialmente |

## Execute os testes offline

```powershell
python -W error -m unittest discover -s tests
```

Eles não precisam de SDK nem de modelo e levam menos de um segundo.

## Próximos passos

Se quiser experimentar um modelo hospedado, consulte o [extra do Microsoft Foundry](../X3-Foundry/README.md). Essa opção exige uma assinatura do Azure e pode ter custos, e este laboratório não depende dela. Para executar localmente um modelo de chat pequeno, consulte o [extra do Foundry Local](../X2-FoundryLocal/README.md).

## Arquivos nesta pasta

| Arquivo | O que é |
|---|---|
| `README.md` | Este laboratório |
| `01_compare_embeddings.py` | O script de linha de comando e o adaptador do Foundry Local |
| `embedding_tools.py` | O código auxiliar: cosseno, saco de palavras, vizinho mais próximo, pontuação, formatação |
| `support_questions.json` | As 20 perguntas fictícias com seus rótulos de referência (o mesmo arquivo que em X2) |
| `pairs.json` | Os 8 pares de frases fictícios |
| `requirements.txt` | O SDK fixado |
| `tests/test_tools.py` | Testes offline do código auxiliar e dos dados |
| `tests/test_lab.py` | Testes offline do script, com um SDK simulado |
| `tests/test_docs.py` | Testes offline que mantêm este README e o código em sincronia |

## Referências

* [Gerar embeddings de texto com o Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [O que é o Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Referência do SDK do Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lição 14: Embeddings](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->