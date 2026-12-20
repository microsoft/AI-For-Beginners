# Processamento de Linguagem Natural

![Resumo das tarefas de PLN num desenho](../../../../translated_images/pt-PT/ai-nlp.b22dcb8ca4707cea.webp)

Nesta secção, vamos centrar-nos na utilização de redes neuronais para realizar tarefas relacionadas com **Processamento de Linguagem Natural (PLN)**. Há muitos problemas de PLN que queremos que os computadores consigam resolver:

* **Classificação de texto** é um problema de classificação típico aplicado a sequências de texto. Entre os exemplos contam-se a classificação de mensagens de correio eletrónico como spam ou não spam, ou a categorização de artigos como desporto, negócios, política, etc. Além disso, ao desenvolver chatbots, muitas vezes precisamos de perceber o que o utilizador queria dizer — neste caso, estamos a lidar com a **classificação de intenções**. Muitas vezes, na classificação de intenções, temos de lidar com muitas categorias.
* **Análise de sentimentos** identifica o sentimento de um texto. Pode ser uma tarefa de classificação (por exemplo, positivo ou negativo) ou uma tarefa de regressão (prevendo uma pontuação contínua). Na **análise de sentimentos baseada em aspetos** (ABSA), atribuímos sentimentos a diferentes aspetos. Por exemplo: *Neste restaurante, gostei da cozinha, mas o ambiente era horrível*.
* **Reconhecimento de entidades nomeadas** (REN) refere-se ao problema de extrair determinadas entidades de um texto. Por exemplo, podemos precisar de perceber que, na frase *Preciso de voar para Paris amanhã* a palavra *amanhã* se refere a uma DATA, e *Paris* é uma LOCALIZAÇÃO.  
* **Extração de palavras-chave** é semelhante ao reconhecimento de entidades nomeadas, mas precisamos de extrair automaticamente as palavras importantes para o significado da frase, sem pré-treino para tipos de entidades específicos.
* **Agrupamento de texto** pode ser útil quando queremos agrupar frases semelhantes, por exemplo, pedidos semelhantes em conversas de apoio técnico.
* **Resposta a perguntas** refere-se à capacidade de um modelo responder a uma pergunta específica. O modelo recebe como entradas um excerto de texto e uma pergunta, e tem de indicar o local do texto onde se encontra a resposta à pergunta (ou, por vezes, gerar o texto da resposta).
* **Geração de texto** é a capacidade de um modelo gerar texto novo. Pode ser considerada uma tarefa de classificação que prevê a letra seguinte/palavra com base num determinado *prompt de texto*. Os modelos avançados de geração de texto, conhecidos como grandes modelos de linguagem (a família GPT é um exemplo; consulte a [lição 20](./20-LangModels/README.md)), conseguem realizar outras tarefas de PLN, como a classificação, utilizando uma técnica chamada [programação de prompts](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) ou [engenharia de prompts](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Sumarização de texto** é uma técnica que permite ao computador «ler» um texto longo e resumi-lo em algumas frases.
* **Tradução automática** pode ser vista como uma combinação da compreensão de texto numa língua e da geração de texto noutra.

Inicialmente, a maioria das tarefas de PLN era resolvida através de métodos tradicionais, como as gramáticas. Por exemplo, na tradução automática, eram utilizados analisadores sintáticos para transformar a frase inicial numa árvore sintática; em seguida, extraíam-se estruturas semânticas de nível superior para representar o significado da frase e, com base nesse significado e na gramática da língua de destino, gerava-se o resultado. Atualmente, muitas tarefas de PLN são resolvidas de forma mais eficaz com redes neuronais.

> Muitos métodos clássicos de PLN estão implementados no [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) uma biblioteca Python. Está disponível online um excelente [Livro do NLTK](https://www.nltk.org/book/) que explica como resolver diferentes tarefas de PLN com o NLTK.

Neste curso, vamos centrar-nos sobretudo na utilização de redes neuronais para PLN e recorrer ao NLTK quando necessário.

Já aprendemos a utilizar redes neuronais para trabalhar com dados tabulares e imagens. A principal diferença entre esses tipos de dados e o texto é que o texto é uma sequência de comprimento variável, enquanto o tamanho da entrada no caso das imagens é conhecido antecipadamente. Embora as redes convolucionais consigam extrair padrões dos dados de entrada, os padrões no texto são mais complexos. Por exemplo, a negação pode estar separada do sujeito por um número arbitrário de palavras (por ex., *Não gosto de laranjas*, em vez de *Não gosto daquelas laranjas grandes, coloridas e saborosas*), e, ainda assim, isso deve ser interpretado como um único padrão. Assim, para processar a linguagem, precisamos de introduzir novos tipos de redes neuronais, como as *redes recorrentes* e os *transformadores*.

## Instalar bibliotecas

Os requisitos do PyTorch (`requirements-pytorch.txt`) e os requisitos do TensorFlow (`requirements-tf.txt`) foram atualizados para os notebooks atuais. Em particular:

* Os notebooks do PyTorch já não utilizam `torchtext`, cujo [desenvolvimento foi descontinuado](https://docs.pytorch.org/text/stable/). Carregam os dados e criam vocabulários com o pequeno `nlpdata.py` auxiliar incluído na pasta de cada lição, e os vetores GloVe do notebook de embeddings são obtidos a partir de `gensim.downloader`.
* Os notebooks do TensorFlow utilizam o Keras 3 com as versões fixadas em [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). O ficheiro não inclui o Hugging Face Transformers: [o Transformers v5 remove o suporte para TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), pelo que o notebook do TensorFlow sobre transformadores cria o seu próprio bloco de transformador e não ajusta modelos BERT do Hugging Face; para isso, utilize o notebook do PyTorch.
* `tensorflow_text` não tem wheels para Windows, pelo que só é instalado em Linux e macOS. Nenhum dos notebooks do TensorFlow precisa dele.
* `tensorflow-datasets` importa `importlib_resources` mas só o declara para versões de Python anteriores à 3.9, pelo que este ficheiro e os requisitos do curso o incluem. Também fixam o PyArrow 25.0.0 para manter a compatibilidade com o ambiente NumPy 1.26 do curso. Os requisitos da pasta raiz utilizam agora a mesma série TensorFlow 2.21; os ambientes TensorFlow 2.17 mais antigos podem ter um conflito com protobuf (consulte [troubleshoot.md](../../troubleshoot.md)).
* O notebook do TensorFlow sobre reconhecimento de entidades nomeadas precisa do ficheiro `ner_dataset.csv` que se encontra em [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), que tem de transferir para a pasta do notebook.

Utilize um ambiente isolado e verifique as dependências do notebook que escolher. Os dois frameworks têm requisitos separados.

**EXECUTADO-COMPLETO:** Os requisitos atuais do TensorFlow foram instalados juntamente com os requisitos do curso e do Binder, num contentor Docker Linux com Python 3.11.18 e 3.12.16, NumPy 1.26.4 e SciPy 1.13.1. A partir da raiz do repositório, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` passou as oito verificações offline, incluindo a preparação do conjunto de dados, a tokenização, o treino e a gravação do modelo.

**EXECUTADO-TESTE RÁPIDO:** Versões anteriores destes requisitos foram instaladas em Python 3.13, onde os seis notebooks TensorFlow Datasets e os sete notebooks PyTorch executaram as primeiras seis células de código.

**NÃO EXECUTADO:** Os notebooks de PLN não foram novamente executados na íntegra com a configuração atualizada. Alguns transferem conjuntos de dados ou modelos pré-treinados (o notebook de embeddings transfere cerca de 1,7 GB), o que pode exigir bastante espaço em disco e acesso à rede.

> Pode experimentar PLN com TensorFlow no [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Notas sobre o código auxiliar do PyTorch

Os auxiliares do PyTorch reservam o índice 0 para o preenchimento e o índice 1 para palavras desconhecidas no vocabulário do conjunto de dados. Ao utilizar um vocabulário externo sem `<unk>`, forneça um índice `unk` para `encode` e certifique-se de que o modelo tem uma linha de embedding correspondente. A perda por época apresentada é a média das perdas escalares dos lotes ponderada pelo número de amostras; as perdas somadas são divididas pelo número de exemplos.

## Aviso sobre GPU

Nesta secção, em alguns exemplos, vamos treinar modelos bastante grandes.
* **Utilize um computador com GPU**: É aconselhável executar os notebooks num computador com GPU para reduzir os tempos de espera ao trabalhar com modelos grandes.
* **Limitações da memória da GPU**: A execução numa GPU pode levar a situações em que a memória da GPU se esgota, especialmente durante o treino de modelos grandes.
* **Consumo de memória da GPU**: A quantidade de memória da GPU consumida durante o treino depende de vários fatores, incluindo o tamanho do minibatch.
* **Reduzir o tamanho do minibatch**: Se tiver problemas de memória da GPU, considere reduzir o tamanho do minibatch no código como possível solução.
* **Libertação de memória da GPU no TensorFlow**: As versões mais antigas do TensorFlow podem não libertar corretamente a memória da GPU ao treinar vários modelos no mesmo kernel Python. Para gerir eficazmente a utilização da memória da GPU, pode configurar o TensorFlow para alocar memória da GPU apenas quando necessário.
* **Inclusão de código**: Para configurar o TensorFlow de modo a aumentar a alocação de memória da GPU apenas quando necessário, inclua o seguinte código nos notebooks:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Se tiver interesse em aprender PLN numa perspetiva clássica de aprendizagem automática, consulte [este conjunto de lições](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Nesta secção
Nesta secção, vamos aprender sobre:

* [Representação de texto como tensores](13-TextRep/README.md)
* [Embeddings de palavras](14-Embeddings/README.md)
* [Modelação da linguagem](15-LanguageModeling/README.md)
* [Redes neuronais recorrentes](16-RNN/README.md)
* [Redes generativas](17-GenerativeNetworks/README.md)
* [Transformadores](18-Transformers/README.md)
* [Reconhecimento de entidades nomeadas](19-NER/README.md)
* [Grandes modelos de linguagem pré-treinados](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->