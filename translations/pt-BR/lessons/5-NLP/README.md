# Processamento de Linguagem Natural

![Resumo das tarefas de PLN em um doodle](../../../../translated_images/pt-BR/ai-nlp.b22dcb8ca4707cea.webp)

Nesta seção, vamos nos concentrar no uso de redes neurais para lidar com tarefas relacionadas ao **Processamento de Linguagem Natural (PLN)**. Há muitos problemas de PLN que queremos que os computadores sejam capazes de resolver:

* **Classificação de texto** é um problema típico de classificação de sequências de texto. Alguns exemplos são classificar mensagens de e-mail como spam ou não spam, ou categorizar artigos como esporte, negócios, política etc. Além disso, ao desenvolver chatbots, muitas vezes precisamos entender o que o usuário quis dizer — nesse caso, estamos lidando com a **classificação de intenção**. Muitas vezes, na classificação de intenção, precisamos lidar com várias categorias.
* **Análise de sentimentos** identifica o sentimento expresso em um texto. Pode ser uma tarefa de classificação (por exemplo, positivo ou negativo) ou uma tarefa de regressão (prevendo uma pontuação contínua). Na **análise de sentimentos baseada em aspectos** (ABSA), atribuímos sentimentos a diferentes aspectos. Por exemplo: *Neste restaurante, gostei da comida, mas o ambiente era péssimo*.
* **Reconhecimento de Entidades Nomeadas** (REN) refere-se ao problema de extrair determinadas entidades de um texto. Por exemplo, podemos precisar entender que, na frase *Preciso voar para Paris amanhã* a palavra *amanhã* refere-se a uma DATA, e *Paris* é uma LOCALIZAÇÃO.  
* **Extração de palavras-chave** é semelhante ao REN, mas precisamos extrair automaticamente as palavras importantes para o significado da frase, sem treinamento prévio para tipos específicos de entidades.
* **Agrupamento de texto** pode ser útil quando queremos agrupar frases semelhantes, por exemplo, solicitações semelhantes em conversas com o suporte técnico.
* **Resposta a perguntas** refere-se à capacidade de um modelo responder a uma pergunta específica. O modelo recebe como entrada um trecho de texto e uma pergunta, e precisa indicar o trecho do texto que contém a resposta à pergunta (ou, às vezes, gerar o texto da resposta).
* **Geração de texto** é a capacidade de um modelo gerar novos textos. Pode ser considerada uma tarefa de classificação que prevê a próxima letra/palavra com base em algum *prompt de texto*. Modelos avançados de geração de texto, conhecidos como grandes modelos de linguagem (a família GPT é um exemplo; consulte a [lição 20](./20-LangModels/README.md)), são capazes de resolver outras tarefas de PLN, como classificação, usando uma técnica chamada [programação por prompts](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) ou [engenharia de prompts](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Sumarização de texto** é uma técnica usada quando queremos que um computador “leia” um texto longo e o resuma em algumas frases.
* **Tradução automática** pode ser vista como uma combinação da compreensão de texto em um idioma com a geração de texto em outro.

Inicialmente, a maioria das tarefas de PLN era resolvida com métodos tradicionais, como gramáticas. Por exemplo, na tradução automática, analisadores sintáticos eram usados para transformar a frase inicial em uma árvore sintática; em seguida, estruturas semânticas de nível mais alto eram extraídas para representar o significado da frase e, com base nesse significado e na gramática do idioma de destino, o resultado era gerado. Hoje em dia, muitas tarefas de PLN são resolvidas com mais eficácia por redes neurais.

> Muitos métodos clássicos de PLN são implementados no [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) Uma biblioteca Python. Há um ótimo [Livro do NLTK](https://www.nltk.org/book/) disponível on-line, que explica como diferentes tarefas de PLN podem ser resolvidas com o NLTK.

Neste curso, vamos nos concentrar principalmente no uso de redes neurais para PLN e usar o NLTK quando necessário.

Já aprendemos a usar redes neurais para lidar com dados tabulares e imagens. A principal diferença entre esses tipos de dados e o texto é que o texto é uma sequência de comprimento variável, enquanto o tamanho da entrada, no caso das imagens, é conhecido antecipadamente. Embora as redes convolucionais possam extrair padrões dos dados de entrada, os padrões no texto são mais complexos. Por exemplo, a negação pode estar separada do sujeito por um número arbitrário de palavras (por exemplo, *Não gosto de laranjas*, em contraste com *Não gosto daquelas laranjas grandes, coloridas e saborosas*), e ainda assim isso deve ser interpretado como um único padrão. Portanto, para lidar com a linguagem, precisamos introduzir novos tipos de redes neurais, como *redes recorrentes* e *transformers*.

## Instalar bibliotecas

Os requisitos do PyTorch (`requirements-pytorch.txt`) e os requisitos do TensorFlow (`requirements-tf.txt`) foram atualizados para os notebooks atuais. Em particular:

* Os notebooks do PyTorch não usam mais `torchtext`, cujo desenvolvimento foi interrompido [o desenvolvimento foi interrompido](https://docs.pytorch.org/text/stable/). Eles carregam dados e criam vocabulários com o pequeno `nlpdata.py` auxiliar em cada pasta de lição, e os vetores GloVe no notebook de embeddings vêm de `gensim.downloader`.
* Os notebooks do TensorFlow usam o Keras 3 com as versões fixadas em [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). O arquivo não lista o Hugging Face Transformers: [O Transformers v5 remove o backend do TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), então o notebook de transformers do TensorFlow cria seu próprio bloco transformer e não ajusta modelos BERT do Hugging Face; para isso, use o notebook do PyTorch.
* `tensorflow_text` não tem wheels para Windows, então é instalado apenas no Linux e no macOS. Nenhum dos notebooks do TensorFlow precisa dele.
* `tensorflow-datasets` importa `importlib_resources` mas o declara apenas para versões do Python anteriores à 3.9; por isso, tanto este arquivo quanto os requisitos do curso o incluem. Eles também fixam o PyArrow na versão 25.0.0 para manter a compatibilidade com o ambiente NumPy 1.26 do curso. Agora, os requisitos da raiz usam a mesma família TensorFlow 2.21; ambientes mais antigos com TensorFlow 2.17 podem ter um conflito com protobuf (consulte [troubleshoot.md](../../troubleshoot.md)).
* O notebook de reconhecimento de entidades nomeadas do TensorFlow precisa do `ner_dataset.csv` arquivo do [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), que você deve baixar para a pasta do notebook.

Use um ambiente isolado e verifique as dependências do notebook escolhido. Os dois frameworks têm requisitos separados.

**EXECUÇÃO COMPLETA:** Os requisitos atuais do TensorFlow foram instalados junto com os requisitos do curso e do Binder em um Docker Linux, com Python 3.11.18 e 3.12.16, NumPy 1.26.4 e SciPy 1.13.1. A partir da raiz do repositório, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` passou em todas as oito verificações offline, incluindo preparação do conjunto de dados, tokenização, treinamento e salvamento do modelo.

**TESTE RÁPIDO EXECUTADO:** Versões anteriores desses requisitos foram instaladas no Python 3.13, onde os seis notebooks do TensorFlow Datasets e os sete notebooks do PyTorch executaram suas primeiras seis células de código.

**NÃO EXECUTADO:** Os notebooks de PLN não foram executados novamente até o fim na pilha atualizada. Alguns baixam conjuntos de dados ou modelos pré-treinados (o notebook de embeddings baixa cerca de 1,7 GB), o que pode exigir bastante espaço em disco e acesso à rede.

> Você pode experimentar PLN com TensorFlow no [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Observações sobre o código auxiliar do PyTorch

Os auxiliares do PyTorch reservam o índice 0 para preenchimento e o índice 1 para palavras desconhecidas no vocabulário do conjunto de dados. Ao usar um vocabulário externo sem `<unk>`, forneça um `unk` índice para `encode` e garanta que o modelo tenha uma linha de embedding correspondente. A perda de época informada é a média das perdas escalares dos lotes, ponderada pelo número de amostras; perdas com redução por soma são divididas pelo número de exemplos.

## Aviso sobre GPU

Nesta seção, em alguns exemplos, vamos treinar modelos bastante grandes.
* **Use um computador com GPU**: É recomendável executar os notebooks em um computador com GPU para reduzir o tempo de espera ao trabalhar com modelos grandes.
* **Limitações de memória da GPU**: A execução em uma GPU pode levar a situações em que a memória da GPU se esgota, especialmente durante o treinamento de modelos grandes.
* **Consumo de memória da GPU**: A quantidade de memória da GPU consumida durante o treinamento depende de vários fatores, incluindo o tamanho do minibatch.
* **Reduza o tamanho do minibatch**: Se encontrar problemas de memória na GPU, considere reduzir o tamanho do minibatch no código como uma possível solução.
* **Liberação de memória da GPU pelo TensorFlow**: Versões mais antigas do TensorFlow podem não liberar corretamente a memória da GPU ao treinar vários modelos no mesmo kernel do Python. Para gerenciar o uso da memória da GPU com eficácia, você pode configurar o TensorFlow para alocar memória da GPU somente quando necessário.
* **Inclusão de código**: Para configurar o TensorFlow para aumentar a alocação de memória da GPU somente quando necessário, inclua o código a seguir nos notebooks:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Se tiver interesse em aprender PLN pela perspectiva do aprendizado de máquina clássico, acesse [esta série de lições](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Nesta seção
Nesta seção, vamos aprender sobre:

* [Representação de texto como tensores](13-TextRep/README.md)
* [Embeddings de palavras](14-Embeddings/README.md)
* [Modelagem de linguagem](15-LanguageModeling/README.md)
* [Redes neurais recorrentes](16-RNN/README.md)
* [Redes generativas](17-GenerativeNetworks/README.md)
* [Transformers](18-Transformers/README.md)
* [Reconhecimento de entidades nomeadas](19-NER/README.md)
* [Grandes modelos de linguagem pré-treinados](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->