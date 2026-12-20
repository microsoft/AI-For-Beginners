# Modelos de linguagem de grande dimensão pré-treinados

Em todas as tarefas anteriores, treinámos uma rede neuronal para executar uma tarefa específica com um conjunto de dados anotado. Com modelos Transformer de grande dimensão, como o BERT, usamos a modelação da linguagem de forma auto-supervisionada para criar um modelo de linguagem, que é depois especializado numa tarefa específica a jusante através de treino adicional, específico do domínio. No entanto, demonstrou-se que os modelos de linguagem de grande dimensão também conseguem resolver muitas tarefas sem qualquer treino específico do domínio. Uma família de modelos capaz de o fazer chama-se **GPT**: Transformer generativo pré-treinado.

## [Questionário antes da aula](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Geração de texto e perplexidade

A ideia de uma rede neuronal capaz de executar tarefas gerais sem treino a jusante é apresentada no artigo [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . A ideia principal é que muitas outras tarefas podem ser modeladas através da **geração de texto**, , porque compreender texto significa, essencialmente, ser capaz de o produzir. Como o modelo é treinado com uma enorme quantidade de texto que abrange o conhecimento humano, também adquire conhecimentos sobre uma grande variedade de assuntos.

> Compreender e ser capaz de produzir texto também implica saber algo sobre o mundo que nos rodeia. As pessoas também aprendem, em grande medida, através da leitura, e a rede GPT é semelhante neste aspeto.

As redes de geração de texto funcionam prevendo a probabilidade da palavra seguinte $$P(w_N)$$ No entanto, a probabilidade não condicionada da palavra seguinte corresponde à frequência dessa palavra no corpus de texto. O GPT consegue fornecer-nos a **probabilidade condicionada** da palavra seguinte, dadas as palavras anteriores: $$P(w_N | w_{n-1}, ..., w_0)$$

> Pode saber mais sobre probabilidades no nosso [Currículo de Ciência de Dados para Principiantes](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

A qualidade de um modelo de geração de linguagem pode ser definida através da **perplexidade**. Esta é uma métrica intrínseca que nos permite medir a qualidade do modelo sem um conjunto de dados específico para a tarefa. Baseia-se na noção de *probabilidade de uma frase* — o modelo atribui uma probabilidade elevada a uma frase que provavelmente é real ((ou seja, o modelo não fica **perplexo** com ela)) e uma probabilidade baixa a frases que fazem menos sentido (por exemplo, *Será que consegue fazer o que?*)? Quando fornecemos ao nosso modelo frases de um corpus de texto real, esperamos que tenham uma probabilidade elevada e uma **perplexidade**. baixa. Matematicamente, define-se como o inverso da probabilidade do conjunto de teste, normalizado:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Pode experimentar a geração de texto com o [Write With Transformer, uma demonstração da Hugging Face que executa os modelos GPT-2 mais antigos](https://transformer.huggingface.co/doc/gpt2-large)**. É uma demonstração antiga, pelo que pode ser lenta ou estar indisponível por vezes. Neste editor, começa a escrever o texto e, ao premir **[TAB]** ser-lhe-ão apresentadas várias opções para o completar. Se forem demasiado curtas ou não estiver satisfeito com elas, prima [TAB] novamente para obter mais opções, incluindo excertos de texto mais longos.

## O GPT é uma família de modelos

O GPT não é um único modelo, mas sim uma coleção de modelos desenvolvidos e treinados pela [OpenAI](https://openai.com). 

Eis três exemplos históricos. Mostram a evolução da família e não são recomendações de modelos a utilizar atualmente:

| [GPT-2](https://openai.com/index/better-language-models/) (anunciado em 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (descrito em 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (apresentado em 2023) |
| -- | -- | -- |
| Um modelo de linguagem de grande dimensão, baseado em Transformer, com 1,5 mil milhões de parâmetros, treinado com um conjunto de dados composto por 8 milhões de páginas Web. | Um modelo de linguagem autorregressivo (prevê cada palavra seguinte com base nas palavras anteriores) com 175 mil milhões de parâmetros. | Um modelo multimodal que aceita imagens e texto como entradas e produz texto como saída. O relatório técnico não divulga o tamanho do modelo. |

Os valores provêm do anúncio, do artigo e do relatório associados. Como o relatório do GPT-4 não indica o tamanho, considere não verificada qualquer contagem de parâmetros do GPT-4 que encontre publicada.

## Execute um modelo localmente ou aceda a uma implementação alojada

Há duas formas de trabalhar com um modelo de linguagem:

* **Modelo local**: O modelo é executado no seu próprio computador. O [bloco de notas de exemplo](GPT-PyTorch.ipynb) desta aula segue esta abordagem: transfere [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), um modelo aberto de pequenas dimensões (com 362 milhões de parâmetros e licença Apache-2.0) , treinado para prever a palavra seguinte de um texto, e executa-o com a `transformers` biblioteca. O GPT original da OpenAI ("GPT-1", 2018) é o ponto de partida histórico, mas é demasiado pequeno para seguir as instruções do bloco de notas. Não precisa de uma conta, subscrição ou chave de API do Azure.
* **Modelo alojado**: Um serviço na nuvem executa o modelo por si. No Microsoft Foundry, cria uma *implementação* (um ponto final de modelo com nome) na sua própria subscrição do Azure e acede-lhe pelo nome. Esta opção é facultativa, requer uma subscrição do Azure e pode ter custos. O serviço retira modelos de utilização de acordo com um [calendário de descontinuação publicado](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), pelo que um modelo de que tenha lido num artigo ou num tutorial mais antigo pode já não estar disponível. Verifique que modelo e versão são usados pela sua implementação e quando serão retirados.

Extras opcionais: execute um modelo pequeno no seu computador com o [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)ou experimente uma implementação alojada com o [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Engenharia de prompts

Como o GPT foi treinado com enormes volumes de dados para compreender linguagem e código, gera resultados em resposta a entradas (prompts). Os prompts são entradas ou consultas fornecidas ao GPT, através das quais se dão instruções aos modelos sobre as tarefas que devem executar. Para obter o resultado pretendido, é necessário criar o prompt mais eficaz, escolhendo as palavras, os formatos, as frases ou até os símbolos adequados. Esta abordagem chama-se [engenharia de prompts](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Esta documentação](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) fornece mais informações sobre engenharia de prompts.

## ✍️ Bloco de notas de exemplo: [Experimentar um modelo ao estilo GPT](GPT-PyTorch.ipynb)

Continue a aprendizagem nos seguintes blocos de notas:

* [Gerar texto com um modelo pequeno ao estilo GPT e o Hugging Face Transformers](GPT-PyTorch.ipynb)

## Conclusão

Os novos modelos de linguagem gerais pré-treinados não se limitam a modelar a estrutura da linguagem: também contêm uma enorme quantidade de linguagem natural. Assim, podem ser utilizados eficazmente para resolver algumas tarefas de PLN em cenários zero-shot ou few-shot.

## [Questionário após a aula](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->