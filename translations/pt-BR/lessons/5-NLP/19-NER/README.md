# Reconhecimento de Entidades Nomeadas

Até agora, nos concentramos principalmente em uma tarefa de PLN: classificação. No entanto, há outras tarefas de PLN que podem ser realizadas com redes neurais. Uma dessas tarefas é o **[Reconhecimento de Entidades Nomeadas](https://wikipedia.org/wiki/Named-entity_recognition)** (REN), que trata do reconhecimento de entidades específicas em um texto, como lugares, nomes de pessoas, períodos de data e hora, fórmulas químicas e assim por diante.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Exemplo de uso de REN

Suponha que você queira desenvolver um chatbot de linguagem natural, semelhante a um assistente de voz como a Amazon Alexa. O funcionamento de chatbots inteligentes consiste em *entender* o que o usuário deseja, classificando o texto da frase de entrada. O resultado dessa classificação é o chamado **intenção**, que determina o que o chatbot deve fazer.

<img alt="Bot NER" src="../../../../../translated_images/pt-BR/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Imagem feita pelo autor

No entanto, o usuário pode fornecer alguns parâmetros como parte da frase. Por exemplo, ao perguntar sobre o clima, ele pode especificar um local ou uma data. Um bot deve ser capaz de entender essas entidades e preencher os campos de parâmetros correspondentes antes de executar a ação. É exatamente aí que a REN entra em cena.

> ✅ Outro exemplo seria [analisar artigos científicos da área médica](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Uma das principais coisas que precisamos procurar são termos médicos específicos, como doenças e substâncias medicinais. Embora provavelmente seja possível extrair algumas doenças usando uma busca por substring, entidades mais complexas, como compostos químicos e nomes de medicamentos, exigem uma abordagem mais sofisticada.

## REN como classificação de tokens

Os modelos de REN são, essencialmente, **modelos de classificação de tokens**, porque, para cada token de entrada, precisamos decidir se ele pertence ou não a uma entidade e, em caso afirmativo, a qual classe de entidade.

Considere o título de artigo a seguir:

**Regurgitação da válvula tricúspide** e **carbonato de lítio** **toxicidade** em um recém-nascido.

As entidades aqui são:

* Regurgitação da válvula tricúspide é uma doença (`DIS`)
* Carbonato de lítio é uma substância química (`CHEM`)
* Toxicidade também é uma doença (`DIS`)

Observe que uma entidade pode abranger vários tokens. E, como neste caso, precisamos distinguir entre duas entidades consecutivas. Portanto, é comum usar duas classes para cada entidade: uma que especifica o primeiro token da entidade (geralmente o `B-` prefixo é usado para indicar o **b**início)e outra para indicar a continuação de uma entidade (`I-`para o **i**token interno). Também usamos `O` como classe para representar todos os **o**utros tokens. Essa marcação de tokens é chamada de [marcação BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (ou IOB). Com as marcações, nosso título ficará assim:

Token | Rótulo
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

### Leitura e escrita de marcações BIO

O `B-` prefixo é o que nos permite separar duas entidades do mesmo tipo que aparecem lado a lado, porque uma nova `B-` marcação sempre inicia uma nova entidade. Vamos ver um exemplo de uso geral com entidades de pessoas (`PER`), organizações (`ORG`) e locais (`LOC`) :

Token | Rótulo | Comentário
------|-----|--------
Angela | B-PER | uma nova entidade de pessoa começa aqui
Merkel | I-PER | ...e continua
visited | O | não faz parte de nenhuma entidade
the | O |
United | B-ORG | uma nova organização começa aqui
Nations | I-ORG | ...e continua
in | O |
New | B-LOC | um novo local começa aqui
York | I-LOC | ...e continua
. | O |

Converter marcações em entidades é um loop simples: iniciar uma nova entidade a cada `B-X`, estendê-la a cada `I-X` do mesmo tipo e fechá-la ao encontrar `O` (ou a próxima entidade). Um modelo pode produzir uma marcação órfã `I-X`: uma marcação interna sem uma entidade anterior desse tipo. Assim como na avaliação padrão do `seqeval`, tratamos isso como o início de uma nova entidade, inclusive quando o tipo da entidade muda:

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

Ao aplicar isso à tabela acima, o resultado é `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Para `["met", "Angela", "Merkel", "."]` com as marcações `O I-PER I-PER O`, o decodificador retorna `[("PER", "Angela Merkel")]`. Em comparação com as marcações de referência, `O B-PER I-PER O`, `seqeval` resulta em F1 = 1.0: a entidade retornada e a entidade avaliada coincidem. Se `I-ORG` vier em seguida `I-PER`, inicia uma organização em vez de estender a entidade de pessoa.

O esquema descrito acima às vezes é chamado de IOB2. Você também pode encontrar o *IOB1* (em que `B-` é usado apenas para separar duas entidades adjacentes do mesmo tipo) e o *BIOES* (que acrescenta `E-` para o **e**final de uma entidade e `S-` para **s**entidades de um único token). Os conceitos são os mesmos; basta garantir que você use um único esquema de forma consistente no treinamento e na avaliação.

Como precisamos criar uma correspondência um a um entre tokens e classes, podemos treinar um modelo de rede neural **muitos para muitos** a partir desta imagem:

![Imagem mostrando padrões comuns de redes neurais recorrentes.](../../../../../translated_images/pt-BR/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Imagem de [esta publicação do blog](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) de [Andrej Karpathy](http://karpathy.github.io/). Os modelos de classificação de tokens para REN correspondem à arquitetura de rede mais à direita nesta imagem.*

## Treinamento de modelos de REN

Como um modelo de REN é, essencialmente, um modelo de classificação de tokens, podemos usar RNNs que já conhecemos para essa tarefa. Nesse caso, cada bloco da rede recorrente retorna um ID de rótulo. O [notebook do TensorFlow](NER-TF.ipynb) mostra como treinar uma LSTM para classificação de tokens.

### Ajuste fino de um transformer pré-treinado

As LSTMs são um bom ponto de partida, mas, na prática, a maioria dos sistemas modernos de REN ajusta um transformer pré-treinado, como o [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (consulte as [aulas anteriores](../18-Transformers/README.md)). O modelo pré-treinado já “conhece” bastante a língua, então um conjunto de dados rotulados relativamente pequeno e uma quantidade modesta de treinamento são suficientes. O procedimento é:

1. Use um modelo pré-treinado e adicione uma pequena camada de classificação sobre **cada** vetor de saída do token (na [biblioteca Hugging Face Transformers; ela](https://huggingface.co/docs/transformers/tasks/token_classification) é `AutoModelForTokenClassification`). O número de classes de saída é `2 * (number of entity types) + 1`: uma classe `B-` e uma classe `I-` para cada tipo de entidade, além de uma classe `O`.
2. Converta seu conjunto de dados em palavras com marcações BIO e tokenize-o com o tokenizador do modelo pré-treinado (falaremos mais sobre isso na próxima seção).
3. Treine usando a perda usual de entropia cruzada, calculada para cada token, com uma taxa de aprendizado pequena (em torno de `2e-5` a `5e-5`) por algumas épocas.
4. Avalie o modelo usando métricas no nível da entidade (veja abaixo) em um conjunto reservado e execute-o em suas próprias frases.

### Tokens de subpalavra e alinhamento de rótulos

Há uma complicação prática. Os modelos transformer não trabalham com palavras inteiras, mas com **tokens de subpalavra**: uma palavra rara é dividida em várias partes, e tokens especiais, como `[CLS]` e `[SEP]` , são adicionados à frase. Como resultado, o número de tokens deixa de corresponder ao número de rótulos no nível da palavra! Por exemplo, um tokenizador BERT de uso geral divide a palavra `Tricuspid` em `Tri`, `##cus` e `##pid` (o `##` prefixo indica a continuação de uma palavra), então precisamos decidir o que fazer com o único rótulo `B-DIS` que pertence a essa palavra.

O tokenizador nos ajuda com isso: ele pode informar de qual palavra original veio cada token (`word_ids()` nos tokenizadores Hugging Face). A estratégia mais comum é:

* atribuir o rótulo da palavra ao **primeiro** token de subpalavra;
* atribuir o valor especial `-100` a todos os outros tokens (tokens especiais e partes de continuação). Esse é o valor que a perda de entropia cruzada do PyTorch ignora por padrão, portanto essas posições não contribuem para a perda de treinamento e são ignoradas durante a avaliação.

Token | Palavra | Rótulo usado no treinamento
------|------|------------------------
[CLS] | *(especial)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(especial)* | -100

Outra opção é rotular todas as partes da palavra, alterando `B-DIS` para `I-DIS` nas partes de continuação. Seja qual for sua escolha, no momento da previsão, use o rótulo da primeira subpalavra como rótulo da palavra inteira. O [notebook de exemplo](NER-PyTorch.ipynb) mostra como implementar esse alinhamento na prática.

## Avaliação de modelos de REN

Como saber se um modelo de REN é bom? A primeira ideia é medir a **acurácia de tokens**: porcentagem de tokens com o rótulo correto. Infelizmente, esse número é muito enganoso, porque, na maioria dos textos, a grande maioria dos tokens são `O` (no popular conjunto de dados CoNLL-2003, mais de 80%). Um “modelo” que sempre prevê `O` teria uma alta acurácia sem encontrar nenhuma entidade!

O que realmente importa é se encontramos entidades **inteiras**. Na **avaliação no nível da entidade** , uma entidade prevista só é considerada correta se seus limites *e* seu tipo corresponderem exatamente aos de uma entidade (de referência) . Então podemos contar:

* **Verdadeiros positivos (VP)**: entidades previstas que correspondem exatamente a uma entidade de referência;
* **Falsos positivos (FP)**: entidades previstas que não correspondem a nenhuma entidade de referência;
* **Falsos negativos (FN)**: entidades de referência que o modelo não encontrou.

Com esses valores, calculamos **precisão** = VP / (VP + FP) (quantas das entidades encontradas estão corretas), **revocação** = VP / (VP + FN) (quantas das entidades reais foram encontradas), e **F1**, , que é a média harmônica entre elas: 2 × * precisão * revocação / (precisão + revocação).

Vamos ver como isso funciona em uma frase curta:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Referência | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Previsto | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

O modelo acerta 7 dos 9 tokens (78% de acurácia de tokens). As entidades de referência são `Barack Obama` (PER), `Honolulu` (LOC) e `Hawaii` (LOC). O modelo encontrou `Obama` (PER), `Honolulu` e `Hawaii`. Apenas as duas últimas correspondem exatamente, então VP = 2, FP = 1 (`Obama`, limite incorreto), FN = 1 (`Barack Obama`), e precisão = revocação = F1 = 2/3 ≈ 0,67. Errar um pouco o limite conta como uma falha completa, por isso as pontuações no nível da entidade costumam ser inferiores à acurácia de tokens — e muito mais honestas.

Você não precisa implementar isso por conta própria: a biblioteca [`seqeval`](https://github.com/chakki-works/seqeval) calcula precisão, revocação e F1 no nível da entidade a partir de listas de marcações BIO, tanto para cada tipo de entidade quanto no geral:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Se você tiver vários tipos de entidade, poderá calcular a média das pontuações por tipo de diferentes maneiras (*a média* micro contabiliza todas as entidades em conjunto; a *média* macro atribui o mesmo peso a cada tipo). Qual delas você escolheria se um tipo de entidade raro fosse particularmente importante para sua aplicação?

## ✍️ Notebooks de exemplo: REN

Continue seu aprendizado nos seguintes notebooks:

* [REN com TensorFlow](NER-TF.ipynb)
* [NER com PyTorch e Transformers](NER-PyTorch.ipynb) - ajuste fino de um pequeno transformer pré-treinado (DistilBERT) em um subconjunto de CoNLL-2003

Para o notebook do PyTorch, use Python 3.11 ou 3.12 em um ambiente separado das aulas de TensorFlow. Nesta pasta, crie um ambiente com `python -m venv .venv` (verifique `python --version` primeiro). Instale os pacotes da aula usando o comando correspondente ao seu sistema operacional:

| Sistema operacional | Comando de instalação |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS ou Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Abra o notebook no VS Code ou na instalação existente do Jupyter e selecione o kernel deste `.venv` ambiente. Mantenha o diretório de trabalho do notebook nesta pasta da aula. A primeira célula do notebook também executa `%pip install -r requirements.txt`; não há instalações ocultas sem versão fixada. É necessário ter acesso à internet para os downloads iniciais dos pacotes, do dataset e do modelo. O experimento padrão usa 2.000 sentenças de treinamento por 3 épocas e 500 sentenças para validação e teste, cada.

Esta aula fixa o NumPy 2 e o PyArrow em conjunto porque as versões atuais do PyArrow precisam do NumPy 2. Não instale esta pilha sobre o ambiente Gensim do curso, que precisa do NumPy 1.

**EXECUTED-FULL, 2026-12-12:** todas as 17 células de código foram executadas com as configurações padrão em um contêiner Linux Docker com CPU, usando Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 e PyArrow 26.0.1. O notebook levou 630.29 segundos (cerca de 10,5 minutos), com duas threads de computação e um limite de quatro CPUs no contêiner. A precisão de entidades na validação/revocação/F1 foi 0.860/0.868/0.864; o F1 de entidades no teste foi 0.829. A acurácia de tokens na validação foi de 97,7%, contra 83,6% ao sempre prever `O`. Estes são os resultados de uma execução com semente fixa, não pontuações garantidas nem um benchmark de hardware. O exemplo com frase personalizada ainda classificou incorretamente `Eiffel Tower` como uma organização.

Na raiz do repositório, execute os testes de regressão do decodificador com `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** os quatro testes passaram no mesmo ambiente, verificando tanto o trecho de código desta aula quanto o notebook em relação a `seqeval`. Para repetir o notebook completo com uma cópia executada e um relatório JSON, use o [harness do notebook](../../../etc/notebook-tests/README.md); as dependências de execução dele são separadas dos requisitos desta aula. O treinamento nativo no Windows, macOS e GPU **NOT RUN**: esta verificação usou apenas CPU em Linux Docker. O notebook de TensorFlow e as variantes opcionais do desafio não foram alterados nem executados novamente.

**Verificação do modelo de pesos abertos, 2026-12-12.** O modelo e o tokenizer carregam `distilbert/distilbert-base-cased` na revisão `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, usando pesos safetensors. O [cartão do modelo fixado pelo publicador](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) e a [documentação atual do Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) descrevem o suporte à classificação de tokens. O publicador não informa datas de descontinuação nem de aposentadoria; por isso, as datas do ciclo de vida e a disponibilidade por seis meses são **UNVERIFIED**. Este é um exercício local, não uma aprovação do ciclo de vida de um modelo hospedado. O dataset também está fixado na revisão `3a0c0677d3177b6122fceed3239dda7a5de6a514`; consulte o [cartão e a licença do dataset](https://huggingface.co/datasets/tomaarsen/conll2003) antes de outros usos.

> **Dataset.** `NER-TF.ipynb` treina com o [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). O arquivo `ner_dataset.csv` não está neste repositório: baixe-o do Kaggle e coloque-o ao lado do notebook antes de executá-lo.

## Conclusão

Um modelo de NER é um **modelo de classificação de tokens**, o que significa que pode ser usado para realizar a classificação de tokens. Essa é uma tarefa muito comum em PLN, que ajuda a reconhecer entidades específicas no texto, como lugares, nomes, datas e muito mais.

## 🚀 Desafio

Conclua a tarefa indicada abaixo para treinar um modelo de reconhecimento de entidades nomeadas para termos médicos e, em seguida, experimente-o em outro dataset.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Revisão e estudo autônomo

Leia o artigo do blog [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) e acompanhe a seção Further Reading desse artigo para aprofundar seus conhecimentos.

## [Tarefa](lab/README.md)

Na tarefa desta aula, você deverá treinar um modelo de reconhecimento de entidades médicas. Você pode começar treinando um modelo LSTM, conforme descrito nesta aula, e depois usar o modelo transformer BERT. Leia [as instruções](lab/README.md) para ver todos os detalhes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->