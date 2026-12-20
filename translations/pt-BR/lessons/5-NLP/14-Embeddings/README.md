# Embeddings

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Ao treinar classificadores com base em BoW ou TF/IDF, trabalhávamos com vetores de saco de palavras de alta dimensionalidade, com comprimento `vocab_size`, e convertíamos explicitamente vetores de representação posicional de baixa dimensionalidade em representações one-hot esparsas. Essa representação one-hot, no entanto, não é eficiente em termos de memória. Além disso, cada palavra é tratada de forma independente, ou seja, os vetores codificados em one-hot não expressam nenhuma semelhança semântica entre as palavras.

A ideia de **embedding** é representar palavras por vetores densos de menor dimensionalidade, que de alguma forma refletem o significado semântico de uma palavra. Mais adiante, discutiremos como criar embeddings de palavras significativos, mas, por enquanto, basta pensar nos embeddings como uma forma de reduzir a dimensionalidade de um vetor de palavras.

Assim, a camada de embedding receberia uma palavra como entrada e produziria um vetor de saída com dimensão especificada `embedding_size`. Nesse sentido, ela é muito semelhante a uma camada `Linear` , mas, em vez de receber um vetor codificado em one-hot, poderá receber um número de palavra como entrada, permitindo evitar a criação de grandes vetores codificados em one-hot.

Ao usar uma camada de embedding como primeira camada da nossa rede classificadora, podemos passar de um saco de palavras para um modelo de **saco de embeddings** , no qual primeiro convertemos cada palavra do texto no embedding correspondente e, em seguida, calculamos alguma função agregada sobre todos esses embeddings, como `sum`, `average` ou `max`.  

![Imagem mostrando um classificador de embeddings para cinco palavras de uma sequência.](../../../../../translated_images/pt-BR/embedding-classifier-example.b77f021a7ee67eee.webp)

> Imagem do autor

## ✍️ Exercícios: Embeddings

Continue seu aprendizado nos seguintes notebooks:
* [Embeddings com PyTorch](EmbeddingsPyTorch.ipynb)
* [Embeddings com TensorFlow](EmbeddingsTF.ipynb)

## Embeddings semânticos: Word2Vec

Embora a camada de embedding tenha aprendido a mapear palavras para representações vetoriais, essa representação não necessariamente tinha muito significado semântico. Seria bom aprender uma representação vetorial em que palavras semelhantes ou sinônimos correspondessem a vetores próximos uns dos outros segundo alguma distância vetorial (por exemplo, a distância euclidiana).

Para isso, precisamos pré-treinar nosso modelo de embedding com um grande conjunto de textos de uma maneira específica. Uma forma de treinar embeddings semânticos é chamada de [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Ela se baseia em duas arquiteturas principais usadas para produzir uma representação distribuída das palavras:

 - **saco contínuo de palavras** (CBoW) — nessa arquitetura, treinamos o modelo para prever uma palavra a partir do contexto ao redor. Dado o n-grama $(W_{-2},W_{-1},W_0,W_1,W_2)$, o objetivo do modelo é prever $W_0$ a partir de $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** inverte a tarefa do CBoW: usa a palavra atual para prever as palavras no contexto ao seu redor.

O CBoW é mais rápido, enquanto o skip-gram é mais lento, mas representa melhor palavras pouco frequentes.

![Imagem mostrando os algoritmos CBoW e Skip-Gram convertendo palavras em vetores.](../../../../../translated_images/pt-BR/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Imagem de [este artigo](https://arxiv.org/pdf/1301.3781.pdf)

Embeddings pré-treinados do Word2Vec (assim como outros modelos semelhantes, como o GloVe,) também podem ser usados no lugar de uma camada de embedding em redes neurais. No entanto, precisamos lidar com os vocabulários, porque o vocabulário usado para pré-treinar o Word2Vec/e o GloVe provavelmente será diferente do vocabulário do nosso corpus de texto. Consulte os notebooks acima para ver como esse problema pode ser resolvido.

## Embeddings contextuais

Uma limitação importante das representações tradicionais de embeddings pré-treinados, como o Word2Vec, é o problema da desambiguação do sentido das palavras. Embora os embeddings pré-treinados consigam capturar parte do significado das palavras no contexto, todos os significados possíveis de uma palavra são codificados no mesmo embedding. Isso pode causar problemas em modelos usados em etapas posteriores, pois muitas palavras, como “play”, têm significados diferentes dependendo do contexto em que são usadas.

Por exemplo, a palavra “play” tem significados bem diferentes nestas duas frases:

- Fui a uma **peça** no teatro.
- John quer **brincar** com os amigos.

Os embeddings pré-treinados acima representam os dois significados da palavra “play” no mesmo embedding. Para superar essa limitação, precisamos criar embeddings com base no **modelo de linguagem**, que é treinado em um grande corpus de texto e *sabe* como as palavras podem ser combinadas em diferentes contextos. A discussão sobre embeddings contextuais está fora do escopo deste tutorial, mas voltaremos a eles quando falarmos sobre modelos de linguagem mais adiante no curso.

## Conclusão

Nesta lição, você descobriu como criar e usar camadas de embedding no TensorFlow e no PyTorch para representar melhor os significados semânticos das palavras.

## 🚀 Desafio

O Word2Vec tem sido usado em algumas aplicações interessantes, incluindo a geração de letras de músicas e poemas. Confira [este artigo](https://www.politetype.com/blog/word2vec-color-poems) que explica como o autor usou o Word2Vec para gerar poemas. Assista também a [este vídeo de Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) para conhecer outra explicação dessa técnica. Depois, tente aplicar essas técnicas ao seu próprio corpus de texto, talvez obtido no Kaggle.

## Extra opcional: compare embeddings no seu próprio computador

Se quiser comparar um modelo moderno de embeddings com um simples saco de palavras, experimente o laboratório opcional [Comparar embeddings com um modelo local](../../X-Extras/X4-Embeddings/README.md) . Ele executa um modelo pequeno com o Foundry Local no seu próprio computador, não exige conta nem chave e baixa cerca de 495 MB somente se você concordar. Nada mais no curso depende dele.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Revisão e estudo individual

Leia este artigo sobre Word2Vec: [Estimativa eficiente de representações de palavras no espaço vetorial](https://arxiv.org/pdf/1301.3781.pdf)

## [Tarefa: notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->