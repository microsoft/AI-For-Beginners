# NER

Atividade de laboratório do [Currículo de IA para Iniciantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Neste laboratório, você precisa treinar um modelo de reconhecimento de entidades nomeadas para termos médicos.

## O conjunto de dados

Para treinar um modelo NER, precisamos de um conjunto de dados devidamente rotulado com entidades médicas. [Conjunto de dados BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) contém entidades de doenças e substâncias químicas rotuladas, extraídas de mais de 1.500 artigos. Você pode baixar o conjunto de dados depois de se cadastrar no site.

O conjunto de dados BC5CDR é assim:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Nesse conjunto de dados, as duas primeiras linhas contêm o título e o resumo do artigo, seguidos por entidades individuais com as posições inicial e final dentro do bloco formado pelo título e pelo resumo. Além do tipo da entidade, você obtém o ID de ontologia dessa entidade em uma ontologia médica.

Você precisará escrever algum código Python para converter esses dados para a codificação BIO.

## A rede

Uma primeira tentativa de NER pode ser feita usando uma rede LSTM, como no exemplo que você viu durante a aula. No entanto, em tarefas de PLN, a [arquitetura transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), e especificamente os [modelos de linguagem BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) apresentam resultados muito melhores. Os modelos BERT pré-treinados compreendem a estrutura geral de um idioma e podem ser ajustados para tarefas específicas com conjuntos de dados e custos computacionais relativamente pequenos.

Como planejamos aplicar NER a um cenário médico, faz sentido usar um modelo BERT treinado com textos médicos. A Microsoft Research lançou um modelo pré-treinado chamado [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (anteriormente chamado *PubMedBERT*; consulte a [publicação](https://arxiv.org/abs/2007.15779)). Ele foi pré-treinado do zero com resumos do repositório [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

O *padrão de fato* para treinar modelos transformer é a biblioteca [Hugging Face Transformers](https://huggingface.co/) . Ela também contém um repositório de modelos pré-treinados mantidos pela comunidade, incluindo o BiomedBERT. Para carregar e usar esse modelo, precisamos apenas de algumas linhas de código:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Isso nos fornece o `model` próprio modelo, desenvolvido para a tarefa de classificação de tokens usando `classes` número de classes, bem como o `tokenizer` objeto capaz de dividir o texto de entrada em tokens. Você precisará converter o conjunto de dados para o formato BIO, levando em conta a tokenização do BiomedBERT. Você pode usar [este trecho de código Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) como inspiração.

## Conclusão

Esta tarefa é muito semelhante à tarefa real que você provavelmente terá se quiser obter mais insights sobre grandes volumes de textos em linguagem natural. No nosso caso, podemos aplicar nosso modelo treinado ao [conjunto de dados de artigos relacionados à COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) e ver quais insights conseguiremos obter. [Esta publicação de blog](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) e [este artigo](https://www.mdpi.com/2504-2289/6/1/4) descrevem a pesquisa que pode ser feita neste corpus de artigos usando NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->