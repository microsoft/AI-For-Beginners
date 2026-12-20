# Embeddings

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Ao treinar classificadores baseados em BoW ou TF/-IDF, trabalhámos com vetores de saco de palavras de elevada dimensionalidade, com comprimento `vocab_size`, e convertíamos explicitamente vetores de representação posicional de baixa dimensionalidade em representações esparsas one-hot. No entanto, esta representação one-hot não é eficiente em termos de memória. Além disso, cada palavra é tratada independentemente das outras, ou seja, os vetores codificados em one-hot não expressam qualquer semelhança semântica entre palavras.

A ideia de **embedding** é representar palavras através de vetores densos de menor dimensionalidade, que de alguma forma refletem o significado semântico de uma palavra. Mais tarde, discutiremos como criar embeddings de palavras significativos, mas, por agora, basta pensar nos embeddings como uma forma de reduzir a dimensionalidade de um vetor de palavras.

Assim, a camada de embedding receberia uma palavra como entrada e produziria um vetor de saída com a dimensão especificada `embedding_size`. `Linear` camada, mas, em vez de receber um vetor codificado em one-hot, poderá receber como entrada o número de uma palavra, permitindo-nos evitar a criação de grandes vetores codificados em one-hot.

Ao utilizar uma camada de embedding como primeira camada da nossa rede de classificação, podemos passar de um saco de palavras para um modelo de **saco de embeddings** , no qual primeiro convertemos cada palavra do nosso texto no embedding correspondente e, depois, calculamos uma função agregada sobre todos esses embeddings, como `sum`, `average` ou `max`.  

![Imagem que mostra um classificador de embeddings para cinco palavras de uma sequência.](../../../../../translated_images/pt-PT/embedding-classifier-example.b77f021a7ee67eee.webp)

> Imagem do autor

## ✍️ Exercícios: Embeddings

Continue a aprender nos seguintes notebooks:
* [Embeddings com PyTorch](EmbeddingsPyTorch.ipynb)
* [Embeddings com TensorFlow](EmbeddingsTF.ipynb)

## Embeddings semânticos: Word2Vec

No entanto, embora a camada de embedding aprendesse a mapear palavras para uma representação vetorial, essa representação não tinha necessariamente muito significado semântico. Seria útil aprender uma representação vetorial em que palavras semelhantes ou sinónimos correspondessem a vetores próximos uns dos outros segundo alguma distância vetorial (por exemplo, a distância euclidiana).

Para isso, temos de pré-treinar o nosso modelo de embeddings com uma grande coleção de texto, de uma forma específica. Uma das formas de treinar embeddings semânticos chama-se [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Baseia-se em duas arquiteturas principais utilizadas para produzir uma representação distribuída das palavras:

 - **saco de palavras contínuo** (CBoW) — nesta arquitetura, treinamos o modelo para prever uma palavra a partir do contexto que a rodeia. Dado o n-grama $(W_{-2},W_{-1},W_0,W_1,W_2)$, o objetivo do modelo é prever $W_0$ a partir de $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** inverte a tarefa do CBoW: utiliza a palavra atual para prever as palavras do contexto que a rodeia.

O CBoW é mais rápido, enquanto o skip-gram é mais lento, mas representa melhor as palavras pouco frequentes.

![Imagem que mostra os algoritmos CBoW e Skip-Gram a converter palavras em vetores.](../../../../../translated_images/pt-PT/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Imagem retirada de [deste artigo](https://arxiv.org/pdf/1301.3781.pdf)

Os embeddings pré-treinados do Word2Vec (bem como outros modelos semelhantes, como o GloVe,) também podem ser utilizados em vez de uma camada de embedding em redes neuronais. No entanto, temos de lidar com os vocabulários, porque o vocabulário utilizado para pré-treinar o Word2Vec/e o GloVe é provavelmente diferente do vocabulário do nosso corpus de texto. Consulte os notebooks acima para ver como resolver este problema.

## Embeddings contextuais

Uma limitação importante das representações tradicionais de embeddings pré-treinadas, como as do Word2Vec, é o problema da desambiguação do sentido das palavras. Embora os embeddings pré-treinados consigam captar parte do significado das palavras em contexto, todos os sentidos possíveis de uma palavra são codificados no mesmo embedding. Isto pode causar problemas nos modelos subsequentes, uma vez que muitas palavras, como «play», têm significados diferentes consoante o contexto em que são utilizadas.

Por exemplo, a palavra «play» tem significados bastante diferentes nestas duas frases:

- Fui assistir a uma **peça de teatro** no teatro.
- O John quer **brincar** com os amigos.

Os embeddings pré-treinados acima representam estes dois significados da palavra «play» no mesmo embedding. Para ultrapassar esta limitação, temos de criar embeddings com base no **modelo de linguagem**, que é treinado com um grande corpus de texto e *sabe* como as palavras podem ser combinadas em diferentes contextos. A discussão dos embeddings contextuais está fora do âmbito deste tutorial, mas voltaremos a este tema quando falarmos de modelos de linguagem mais à frente no curso.

## Conclusão

Nesta lição, descobriu como criar e utilizar camadas de embedding no TensorFlow e no PyTorch para refletir melhor os significados semânticos das palavras.

## 🚀 Desafio

O Word2Vec foi utilizado em algumas aplicações interessantes, incluindo a geração de letras de canções e poesia. Consulte [este artigo](https://www.politetype.com/blog/word2vec-color-poems) que explica como o autor utilizou o Word2Vec para gerar poesia. Veja também [este vídeo de Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) para descobrir outra explicação desta técnica. Depois, experimente aplicar estas técnicas ao seu próprio corpus de texto, talvez obtido no Kaggle.

## Extra opcional: compare embeddings no seu próprio computador

Se quiser comparar um modelo moderno de embeddings com um simples saco de palavras, experimente o laboratório opcional [Comparar embeddings com um modelo local](../../X-Extras/X4-Embeddings/README.md) . Executa um modelo pequeno com o Foundry Local no seu próprio computador, não requer conta nem chave e só transfere cerca de 495 MB se der autorização. Nenhuma outra parte do curso depende dele.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Revisão e estudo autónomo

Leia este artigo sobre Word2Vec: [Estimativa eficiente de representações de palavras no espaço vetorial](https://arxiv.org/pdf/1301.3781.pdf)

## [Trabalho: Notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->