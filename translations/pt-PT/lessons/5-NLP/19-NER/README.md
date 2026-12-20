# Reconhecimento de Entidades Nomeadas

Até agora, temos-nos concentrado sobretudo numa tarefa de PLN: a classificação. No entanto, existem também outras tarefas de PLN que podem ser realizadas com redes neuronais. Uma dessas tarefas é o **[Reconhecimento de Entidades Nomeadas](https://wikipedia.org/wiki/Named-entity_recognition)** (REN), que consiste em reconhecer entidades específicas num texto, como locais, nomes de pessoas, intervalos de data e hora, fórmulas químicas, entre outras.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Exemplo de utilização da REN

Suponha que pretende desenvolver um chatbot de linguagem natural, semelhante a um assistente de voz como a Amazon Alexa. O funcionamento dos chatbots inteligentes consiste em *compreender* o que o utilizador pretende, classificando o texto de entrada. O resultado desta classificação é aquilo a que se chama **intenção**, que determina o que o chatbot deve fazer.

<img alt="Bot NER" src="../../../../../translated_images/pt-PT/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Imagem do autor

No entanto, o utilizador pode fornecer alguns parâmetros como parte da frase. Por exemplo, ao perguntar pela meteorologia, pode especificar um local ou uma data. Um bot deve conseguir compreender essas entidades e preencher os campos dos parâmetros em conformidade antes de executar a ação. É precisamente aqui que entra a REN.

> ✅ Outro exemplo seria [analisar artigos científicos de medicina](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Uma das principais coisas que temos de procurar são termos médicos específicos, como doenças e substâncias médicas. Embora seja provavelmente possível extrair algumas doenças com uma pesquisa por substring, entidades mais complexas, como compostos químicos e nomes de medicamentos, exigem uma abordagem mais complexa.

## REN como classificação de tokens

Os modelos de REN são, essencialmente, **modelos de classificação de tokens**, porque temos de decidir, para cada token de entrada, se pertence ou não a uma entidade e, em caso afirmativo, a que classe de entidade pertence.

Considere o seguinte título de artigo:

**Regurgitação da válvula tricúspide** e **carbonato de lítio** **toxicidade** num recém-nascido.

As entidades são:

* Regurgitação da válvula tricúspide é uma doença (`DIS`)
* Carbonato de lítio é uma substância química (`CHEM`)
* Toxicidade também é uma doença (`DIS`)

Repare que uma entidade pode abranger vários tokens. E, como neste caso, temos de distinguir entre duas entidades consecutivas. Por isso, é comum utilizar duas classes para cada entidade: uma que especifica o primeiro token da entidade (muitas vezes utiliza-se o `B-` prefixo para indicar, por **b**eginning (início)), e outra para indicar a continuação de uma entidade (`I-`, para o **i**nner token (token interior)). Também utilizamos `O` como classe para representar todos os **o**ther tokens (outros tokens). Esta etiquetagem de tokens chama-se [etiquetagem BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (ou IOB). Com as etiquetas, o título ficará assim:

Token | Etiqueta
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### Leitura e escrita de etiquetas BIO

O `B-` prefixo permite-nos separar duas entidades do mesmo tipo que estejam lado a lado, pois uma nova `B-` etiqueta inicia sempre uma nova entidade. Vejamos um exemplo de uso geral com entidades de pessoa (`PER`), organização (`ORG`) e localização (`LOC`) :

Token | Etiqueta | Comentário
------|-----|--------
Angela | B-PER | uma nova entidade de pessoa começa aqui
Merkel | I-PER | ...e continua
visited | O | não faz parte de nenhuma entidade
the | O |
United | B-ORG | uma nova organização começa aqui
Nations | I-ORG | ...e continua
in | O |
New | B-LOC | uma nova localização começa aqui
York | I-LOC | ...e continua
. | O |

Passar de etiquetas a entidades é um ciclo simples: iniciar uma nova entidade em cada `B-X`, prolongá-la em cada `I-X` do mesmo tipo e fechá-la em `O` (ou na entidade seguinte): `I-X`: uma etiqueta interior sem uma entidade anterior desse tipo. Tal como na avaliação predefinida de `seqeval`, tratamo-la como o início de uma nova entidade, inclusive quando o tipo de entidade muda:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Ao chamar a função à tabela acima, obtém-se `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Para `["met", "Angela", "Merkel", "."]` com as etiquetas `O I-PER I-PER O`, o descodificador devolve `[("PER", "Angela Merkel")]`. Comparando com as etiquetas de referência, `O B-PER I-PER O`, `seqeval` produz F1 = 1.0: a entidade devolvida e a entidade avaliada coincidem. Se `I-ORG` for seguida de `I-PER`, inicia uma organização em vez de prolongar a pessoa.

O esquema descrito acima é por vezes designado IOB2. Também poderá encontrar o *IOB1* (em que `B-` só é utilizado para separar duas entidades adjacentes do mesmo tipo) e o *BIOES* (que acrescenta `E-` para o **e**nd (fim) de uma entidade e `S-` para entidades de **s**ingle-token (um único token)). Os conceitos são os mesmos; basta garantir que utiliza um único esquema de forma consistente durante o treino e a avaliação.

Como precisamos de estabelecer uma correspondência um para um entre tokens e classes, podemos treinar um modelo de rede neuronal **many-to-many** da extremidade direita, a partir desta imagem:

![Imagem que mostra padrões comuns de redes neuronais recorrentes.](../../../../../translated_images/pt-PT/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Imagem de [esta publicação de blogue](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) de [Andrej Karpathy](http://karpathy.github.io/). Os modelos de classificação de tokens para REN correspondem à arquitetura de rede situada mais à direita nesta imagem.*

## Treino de modelos de REN

Como um modelo de REN é essencialmente um modelo de classificação de tokens, podemos utilizar RNNs que já conhecemos para esta tarefa. Neste caso, cada bloco da rede recorrente devolve um ID de etiqueta. O [notebook do TensorFlow](NER-TF.ipynb) mostra como treinar uma LSTM para classificação de tokens.

### Ajuste fino de um transformador pré-treinado

As LSTMs são um bom ponto de partida, mas, na prática, a maioria dos sistemas modernos de REN ajusta um transformador pré-treinado, como o [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (consulte as [lições anteriores](../18-Transformers/README.md)). O modelo pré-treinado já «conhece» muito bem a língua, pelo que um conjunto de dados rotulados relativamente pequeno e uma quantidade moderada de treino são suficientes. O processo é o seguinte:

1. Utilize um modelo pré-treinado e acrescente uma pequena camada de classificação sobre **cada** vetor de saída do token (na biblioteca [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) isto é `AutoModelForTokenClassification`). O número de classes de saída é `2 * (number of entity types) + 1`: uma classe `B-` e uma classe `I-` para cada tipo de entidade, mais `O`.
2. Converta o seu conjunto de dados em palavras com etiquetas BIO e tokenize-o com o tokenizador do modelo pré-treinado (mais informações na secção seguinte).
3. Treine com a função de perda de entropia cruzada habitual, calculada para cada token, usando uma taxa de aprendizagem baixa (cerca de `2e-5` a `5e-5`) durante algumas épocas.
4. Avalie o modelo com métricas ao nível da entidade (ver abaixo) num conjunto de validação e aplique-o às suas próprias frases.

### Subtokens e alinhamento de etiquetas

Existe uma complicação prática. Os modelos Transformer não trabalham com palavras inteiras, mas com **subtokens**: uma palavra rara é dividida em várias partes, e são acrescentados à frase tokens especiais, como `[CLS]` e `[SEP]` . Por conseguinte, o número de tokens deixa de corresponder ao número de etiquetas ao nível da palavra! Por exemplo, um tokenizador BERT de uso geral divide a palavra `Tricuspid` em `Tri`, `##cus` e `##pid` (o `##` prefixo assinala a continuação de uma palavra), pelo que temos de decidir o que fazer com a única etiqueta `B-DIS` que corresponde a essa palavra.

O tokenizador ajuda-nos nesta tarefa: consegue indicar a que palavra original corresponde cada token (`word_ids()` nos tokenizadores Hugging Face). A estratégia mais comum é:

* atribuir a etiqueta da palavra ao **primeiro** subtoken;
* atribuir o valor especial `-100` a todos os outros tokens (tokens especiais e partes de continuação). Este é o valor que a função de perda de entropia cruzada do PyTorch ignora por predefinição; assim, estas posições não contribuem para a perda de treino e são ignoradas durante a avaliação.

Token | Palavra | Etiqueta utilizada no treino
------|------|------------------------
[CLS] | *(especial)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(especial)* | -100

Outra opção consiste em etiquetar todas as partes da palavra, alterando `B-DIS` para `I-DIS` nas partes de continuação. Seja qual for a opção escolhida, no momento da previsão, leia a etiqueta do primeiro subtoken como a etiqueta da palavra inteira. O [notebook de exemplo](NER-PyTorch.ipynb) mostra como implementar este alinhamento na prática.

## Avaliação de modelos de REN

Como sabemos se um modelo de REN é bom? A primeira ideia é medir a **exatidão dos tokens**: , ou seja, a percentagem de tokens com a etiqueta correta. Infelizmente, este valor é muito enganador, porque, na maioria dos textos, a grande maioria dos tokens são `O` (no popular conjunto de dados CoNLL-2003, são mais de 80%). Um «modelo» que devolva sempre `O` teria uma exatidão elevada sem encontrar uma única entidade!

O que realmente nos interessa é saber se encontrámos entidades **inteiras**. Na **avaliação** ao nível da entidade, uma entidade prevista só é considerada correta se tanto os seus limites *como* o seu tipo corresponderem exatamente a uma entidade (de referência) . Podemos então contar:

* **Verdadeiros positivos (VP)**: entidades previstas que correspondem exatamente a uma entidade de referência;
* **Falsos positivos (FP)**: entidades previstas que não correspondem a nenhuma entidade de referência;
* **Falsos negativos (FN)**: entidades de referência que o modelo não detetou.

A partir destes valores, calculamos a **precisão** = VP / (VP + FP) (quantas das entidades encontradas estão corretas), **abrangência** = VP / (VP + FN) (quantas das entidades reais foram encontradas), e a **F1**, , que é a respetiva média harmónica: 2 * precisão * abrangência / (precisão + abrangência).

Vejamos como funciona numa frase curta:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Referência | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Previsto | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

O modelo acerta em 7 dos 9 tokens (78% de exatidão dos tokens). As entidades de referência são `Barack Obama` (PER), `Honolulu` (LOC) e `Hawaii` (LOC). O modelo encontrou `Obama` (PER), `Honolulu` e `Hawaii`. Apenas as duas últimas correspondem exatamente, pelo que VP = 2, FP = 1 (`Obama`, limite incorreto), FN = 1 (`Barack Obama`), e precisão = abrangência = F1 = 2/3 ≈ 0,67. Um pequeno erro nos limites conta como uma falha completa, razão pela qual as pontuações ao nível da entidade são geralmente inferiores à exatidão dos tokens — e muito mais honestas.

Não precisa de implementar isto por conta própria: a biblioteca [`seqeval`](https://github.com/chakki-works/seqeval) calcula a precisão, a abrangência e a F1 ao nível da entidade a partir de listas de etiquetas BIO, tanto para cada tipo de entidade como no geral:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Se tiver vários tipos de entidade, pode calcular a média das pontuações por tipo de diferentes formas (*micro* a média contabiliza todas as entidades em conjunto; *macro* a média atribui o mesmo peso a cada tipo). Qual delas escolheria se um tipo de entidade raro fosse particularmente importante para a sua aplicação?

## ✍️ Notebooks de exemplo: REN

Continue a sua aprendizagem nos seguintes notebooks:

* [REN com TensorFlow](NER-TF.ipynb)
* [NER com PyTorch e Transformers](NER-PyTorch.ipynb) - ajuste fino de um pequeno transformador pré-treinado (DistilBERT) num subconjunto de CoNLL-2003

Para o notebook de PyTorch, utilize Python 3.11 ou 3.12 num ambiente separado das lições de TensorFlow. A partir desta pasta, crie um ambiente com `python -m venv .venv` (verifique `python --version` primeiro). Instale os pacotes da lição utilizando o comando correspondente ao seu sistema operativo:

| Sistema operativo | Comando de instalação |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS ou Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Abra o notebook no VS Code ou na sua instalação existente do Jupyter e selecione o kernel deste `.venv` ambiente. Mantenha o diretório de trabalho do notebook nesta pasta da lição. A primeira célula do notebook também executa `%pip install -r requirements.txt`; não há instalações ocultas sem versões fixadas. É necessário acesso à Internet para as transferências iniciais de pacotes, conjuntos de dados e modelos. A experiência predefinida utiliza 2 000 frases de treino durante 3 épocas e 500 frases para cada uma das fases de validação e teste.

Esta lição fixa as versões de NumPy 2 e PyArrow em conjunto, porque as versões atuais do PyArrow requerem NumPy 2. Não instale esta pilha por cima do ambiente Gensim do curso, que requer NumPy 1.

**EXECUTED-FULL, 2026-12-12:** as 17 células de código foram executadas com as definições predefinidas num contentor Docker Linux com CPU, utilizando Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 e PyArrow 26.0.1. O notebook demorou 630.29 segundos (cerca de 10,5 minutos), com dois threads de computação e um limite de quatro CPUs no contentor. A precisão das entidades na validação/revocação/F1 foi de 0.860/0.868/0.864; o F1 das entidades no teste foi de 0.829. A exatidão dos tokens na validação foi de 97,7%, face a 83,6% ao prever sempre `O`. Estes são os resultados de uma execução com uma semente fixa; não são pontuações garantidas nem constituem uma avaliação comparativa de hardware. O exemplo de frase personalizada continua a classificar incorretamente `Eiffel Tower` como uma organização.

A partir da raiz do repositório, execute os testes de regressão do descodificador com `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** os quatro testes passaram no mesmo ambiente, verificando tanto o excerto desta lição como o notebook em relação a `seqeval`. Para repetir o notebook completo com uma cópia executada e um relatório JSON, utilize o [executor de notebooks](../../../etc/notebook-tests/README.md); as respetivas dependências de execução são separadas dos requisitos desta lição. O treino nativo em Windows, macOS e GPU **NOT RUN**: esta verificação foi realizada apenas em Linux Docker com CPU. O notebook de TensorFlow e as variantes opcionais do desafio não foram alterados nem executados novamente.

**Verificação do modelo de pesos abertos, 2026-12-12.** O modelo e o tokenizador são carregados `distilbert/distilbert-base-cased` na revisão `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, utilizando pesos safetensors. O [cartão do modelo fixado pelo editor](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) e a [documentação atual de Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) descrevem o suporte à classificação de tokens. O editor não indica datas de descontinuação ou retirada, pelo que as datas do ciclo de vida e a disponibilidade durante seis meses não estão **VERIFICADAS**. Este é um exercício local, não uma aprovação do ciclo de vida de um modelo alojado. O conjunto de dados também está fixado na revisão `3a0c0677d3177b6122fceed3239dda7a5de6a514`; consulte o respetivo [cartão e licença do conjunto de dados](https://huggingface.co/datasets/tomaarsen/conll2003) antes de outras utilizações.

> **O conjunto de dados.** `NER-TF.ipynb` é utilizado para treino a partir do Kaggle [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). O ficheiro `ner_dataset.csv` não se encontra neste repositório: transfira-o do Kaggle e coloque-o junto ao notebook antes de o executar.

## Conclusão

Um modelo de NER é um **modelo de classificação de tokens**, o que significa que pode ser utilizado para efetuar a classificação de tokens. Esta é uma tarefa muito comum em PLN, que ajuda a reconhecer entidades específicas no texto, incluindo locais, nomes, datas e muito mais.

## 🚀 Desafio

Conclua o trabalho indicado abaixo para treinar um modelo de reconhecimento de entidades nomeadas para termos médicos e, em seguida, experimente-o noutro conjunto de dados.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Revisão e estudo autónomo

Leia o artigo do blogue [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) e acompanhe a secção Further Reading desse artigo para aprofundar os seus conhecimentos.

## [Trabalho](lab/README.md)

No trabalho desta lição, terá de treinar um modelo de reconhecimento de entidades médicas. Pode começar por treinar um modelo LSTM, conforme descrito nesta lição, e depois avançar para a utilização do modelo transformador BERT. Leia [as instruções](lab/README.md) para obter todos os detalhes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->