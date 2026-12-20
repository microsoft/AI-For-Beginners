# Modelos de linguagem grandes pré-treinados

Em todas as tarefas anteriores, treinávamos uma rede neural para realizar uma tarefa específica usando um conjunto de dados rotulado. Com grandes modelos de transformadores, como o BERT, usamos a modelagem de linguagem de forma autossupervisionada para construir um modelo de linguagem, que depois é especializado para uma tarefa específica subsequente por meio de treinamento adicional com dados do domínio. No entanto, demonstrou-se que grandes modelos de linguagem também podem resolver muitas tarefas sem NENHUM treinamento específico do domínio. Uma família de modelos capaz de fazer isso é chamada de **GPT**: Transformador generativo pré-treinado.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Geração de texto e perplexidade

A ideia de uma rede neural capaz de realizar tarefas gerais sem treinamento posterior é apresentada no artigo [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . A ideia principal é que muitas outras tarefas podem ser modeladas usando **geração de texto**, porque compreender um texto significa, essencialmente, ser capaz de produzi-lo. Como o modelo é treinado com uma enorme quantidade de texto que abrange o conhecimento humano, ele também passa a conhecer uma ampla variedade de assuntos.

> Compreender e ser capaz de produzir textos também implica saber algo sobre o mundo ao nosso redor. As pessoas também aprendem, em grande medida, lendo, e a rede GPT é semelhante nesse aspecto.

As redes de geração de texto funcionam prevendo a probabilidade da próxima palavra $$P(w_N)$$ No entanto, a probabilidade incondicional da próxima palavra equivale à frequência dessa palavra no corpus de texto. O GPT é capaz de nos fornecer a **probabilidade condicional** da próxima palavra, dadas as palavras anteriores: $$P(w_N | w_{n-1}, ..., w_0)$$

> Você pode ler mais sobre probabilidades em nosso [Currículo de Ciência de Dados para Iniciantes](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

A qualidade de um modelo de geração de linguagem pode ser definida usando a **perplexidade**. Essa é uma métrica intrínseca que nos permite medir a qualidade do modelo sem um conjunto de dados específico para uma tarefa. Ela se baseia na noção de *probabilidade de uma frase* — o modelo atribui alta probabilidade a uma frase que provavelmente é real (isto é, o modelo não fica **perplexo** com ela), e baixa probabilidade a frases que fazem menos sentido (por exemplo, *Pode ele fazer o que?*). Quando fornecemos ao nosso modelo frases de um corpus de texto real, esperamos que elas tenham alta probabilidade e baixa **perplexidade**. Matematicamente, ela é definida como o inverso normalizado da probabilidade do conjunto de teste:
$$
\mathrm{Perplexidade}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Você pode experimentar a geração de texto com o [Write With Transformer, uma demonstração da Hugging Face que executa os modelos GPT-2 mais antigos](https://transformer.huggingface.co/doc/gpt2-large)**. É uma demonstração mais antiga, então pode ficar lenta ou estar indisponível às vezes. Neste editor, você começa a escrever seu texto e, ao pressionar **[TAB]** serão oferecidas várias opções de conclusão. Se elas forem curtas demais ou você não ficar satisfeito com elas, pressione [TAB] novamente para receber mais opções, incluindo trechos de texto mais longos.

## GPT é uma família

GPT não é um único modelo, mas sim uma coleção de modelos desenvolvidos e treinados pela [OpenAI](https://openai.com). 

Aqui estão três exemplos históricos. Eles mostram como a família cresceu e não são recomendações de modelos para usar atualmente:

| [GPT-2](https://openai.com/index/better-language-models/) (anunciado em 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (descrito em 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (divulgado em 2023) |
| -- | -- | -- |
| Um grande modelo de linguagem baseado em transformador, com 1,5 bilhão de parâmetros, treinado em um conjunto de dados composto por 8 milhões de páginas da web. | Um modelo de linguagem autorregressivo (ele prevê cada palavra seguinte a partir das palavras anteriores) com 175 bilhões de parâmetros. | Um modelo multimodal que aceita imagens e textos como entrada e produz textos como saída. Seu relatório técnico não divulga o tamanho do modelo. |

Os números vêm do anúncio, do artigo e do relatório vinculados. Como o relatório do GPT-4 não informa o tamanho, considere não verificada qualquer contagem de parâmetros atribuída ao GPT-4.

## Execute um modelo localmente ou acesse uma implantação hospedada

Há duas maneiras de trabalhar com um modelo de linguagem:

* **Modelo local**: O modelo é executado no seu próprio computador. O [notebook de exemplo](GPT-PyTorch.ipynb) desta lição segue essa abordagem: ele baixa [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), um modelo aberto pequeno (com 362 milhões de parâmetros e licença Apache-2.0) que é treinado para prever a próxima palavra de um texto e o executa com a `transformers` biblioteca. O GPT original da OpenAI ("GPT-1", 2018) é o ponto de partida histórico, mas é pequeno demais para seguir as instruções do notebook. Você não precisa de uma conta, assinatura ou chave de API do Azure.
* **Modelo hospedado**: Um serviço em nuvem executa o modelo para você. No Microsoft Foundry, você cria uma *implantação* (um endpoint de modelo nomeado) na sua própria assinatura do Azure e o acessa pelo nome. Essa opção é opcional, requer uma assinatura do Azure e pode ter custos. O serviço descontinua modelos de acordo com um [cronograma de descontinuação publicado](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), portanto, um modelo sobre o qual você leu em um artigo ou tutorial mais antigo pode não estar mais disponível. Confira qual modelo e versão sua implantação usa e quando ele será descontinuado.

Extras opcionais: execute um modelo pequeno no seu computador com o [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)ou experimente uma implantação hospedada com o [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Engenharia de prompts

Como o GPT foi treinado com grandes volumes de dados para compreender linguagem e código, ele fornece resultados em resposta a entradas (prompts). Prompts são entradas ou consultas do GPT que fornecem instruções aos modelos sobre as tarefas que eles devem executar. Para obter o resultado desejado, é necessário criar o prompt mais eficaz, o que envolve selecionar as palavras, os formatos, as frases ou até mesmo os símbolos certos. Essa abordagem é chamada de [Engenharia de prompts](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Esta documentação](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) fornece mais informações sobre engenharia de prompts.

## ✍️ Notebook de exemplo: [Experimentando um modelo no estilo GPT](GPT-PyTorch.ipynb)

Continue seu aprendizado com os seguintes notebooks:

* [Gerando texto com um modelo pequeno no estilo GPT e o Hugging Face Transformers](GPT-PyTorch.ipynb)

## Conclusão

Os novos modelos de linguagem gerais pré-treinados não apenas modelam a estrutura da linguagem, mas também contêm uma enorme quantidade de linguagem natural. Assim, podem ser usados com eficácia para resolver algumas tarefas de PLN em cenários zero-shot ou few-shot.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->