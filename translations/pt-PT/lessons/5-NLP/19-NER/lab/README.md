# NER

Trabalho prático do [Currículo de IA para principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Neste trabalho prático, tem de treinar um modelo de reconhecimento de entidades nomeadas para termos médicos.

## O conjunto de dados

Para treinar um modelo de NER, precisamos de um conjunto de dados devidamente anotado com entidades médicas. [conjunto de dados BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) contém entidades de doenças e substâncias químicas anotadas em mais de 1500 artigos. Pode descarregar o conjunto de dados depois de se registar no respetivo sítio Web.

O conjunto de dados BC5CDR tem o seguinte aspeto:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Neste conjunto de dados, as duas primeiras linhas contêm o título e o resumo do artigo; em seguida, são apresentadas as entidades individuais, com as posições inicial e final no bloco que inclui o título e o resumo. Além do tipo de entidade, obtém o ID ontológico dessa entidade numa determinada ontologia médica.

Terá de escrever algum código Python para converter isto para a codificação BIO.

## A rede

A primeira tentativa de NER pode ser feita com uma rede LSTM, como no exemplo que viu durante a aula. No entanto, em tarefas de PLN, a [arquitetura Transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), e, mais especificamente, os [modelos de linguagem BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) apresentam resultados muito melhores. Os modelos BERT pré-treinados compreendem a estrutura geral de uma língua e podem ser ajustados para tarefas específicas com conjuntos de dados e custos computacionais relativamente reduzidos.

Como tencionamos aplicar o NER a um contexto médico, faz sentido utilizar um modelo BERT treinado com textos médicos. A Microsoft Research lançou um modelo pré-treinado chamado [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (anteriormente denominado *PubMedBERT*; consulte a [publicação](https://arxiv.org/abs/2007.15779)). Foi pré-treinado de raiz com resumos do repositório [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

O *de facto* padrão para treinar modelos Transformer é a biblioteca [Hugging Face Transformers](https://huggingface.co/) . Também inclui um repositório de modelos pré-treinados mantidos pela comunidade, incluindo o BiomedBERT. Para carregar e utilizar este modelo, bastam-nos algumas linhas de código:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Isto dá-nos o `model` em si, concebido para a tarefa de classificação de tokens, utilizando `classes` como número de classes, bem como o objeto `tokenizer` que pode dividir o texto de entrada em tokens. Terá de converter o conjunto de dados para o formato BIO, tendo em conta a tokenização do BiomedBERT. Pode usar [este excerto de código Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) como inspiração.

## Conclusão

Esta tarefa é muito semelhante àquela que provavelmente terá de realizar se quiser obter mais informações a partir de grandes volumes de textos em linguagem natural. No nosso caso, podemos aplicar o modelo que treinámos ao [conjunto de dados de artigos relacionados com a COVID-19](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) e ver que conclusões conseguimos retirar. [Esta publicação de blogue](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) e [este artigo científico](https://www.mdpi.com/2504-2289/6/1/4) descrevem a investigação que pode ser realizada neste corpus de artigos utilizando NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->