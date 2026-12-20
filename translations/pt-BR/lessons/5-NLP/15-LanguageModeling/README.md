# Modelagem de linguagem

Embeddings semânticos, como Word2Vec e GloVe, são na verdade um primeiro passo em direção à **modelagem de linguagem** - criando modelos que de alguma forma *compreendem* (ou *representam*) a natureza da linguagem.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/29)

A ideia principal por trás da modelagem de linguagem é treiná-los em conjuntos de dados sem rótulos, de maneira não supervisionada. Isso é importante porque temos enormes quantidades de texto sem rótulos disponíveis, enquanto a quantidade de texto rotulado será sempre limitada pelo esforço que podemos dedicar à rotulagem. Na maioria das vezes, podemos criar modelos de linguagem capazes de **prever palavras ausentes** no texto, pois é fácil mascarar uma palavra aleatória no texto e usá-la como amostra de treinamento.

## Treinamento de embeddings

Nos exemplos anteriores, usamos embeddings semânticos pré-treinados, mas é interessante ver como esses embeddings podem ser treinados. Há várias ideias possíveis que podem ser usadas:

* **N-Gram** modelagem de linguagem, na qual prevemos um token observando os N tokens anteriores (N-grama)
* **Saco Contínuo de Palavras** (CBoW), na qual prevemos o token do meio $W_0$ em uma sequência de tokens $W_{-N}$, ..., $W_N$.
* **Skip-gram**, em que prevemos um conjunto de tokens vizinhos {$W_{-N},\pontos, W_{-1}, W_1,\pontos, W_N$} a partir do token do meio $W_0$.

![imagem do artigo sobre a conversão de palavras em vetores](../../../../../translated_images/pt-BR/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Imagem de [este artigo](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Notebooks de exemplo: treinamento de um modelo CBoW

Continue seu aprendizado nos seguintes notebooks:

* [Treinamento de Word2Vec CBoW com TensorFlow](CBoW-TF.ipynb)
* [Treinamento de Word2Vec CBoW com PyTorch](CBoW-PyTorch.ipynb)

## Treinamento de Word2Vec e FastText com Gensim

Depois de escrever você mesmo um loop de treinamento, experimente uma biblioteca que cuide do loop para você. [Treinamento de Word2Vec e FastText com Gensim](Embeddings-Gensim.ipynb), contribuído originalmente por @pravin-python, treina embeddings CBoW, skip-gram e FastText com o AG News. O notebook explora palavras semelhantes, visualiza os vetores, salva e recarrega os embeddings e compara embeddings congelados e ajustados em um classificador de notícias.

Use Python 3.11 ou 3.12 com Gensim 4.4.0. Instale os [requisitos](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) em um ambiente separado; o arquivo mantém NumPy 1.26.4 e SciPy 1.17.1 juntos. Execuções completas na CPU em Docker Linux, em 2026-12-12, levaram 143 segundos com Python 3.11.18 e 151 segundos com Python 3.12.16, usando um limite de quatro CPUs e as configurações padrão de dados e treinamento. Essas são medições, não limites de tempo; em outras máquinas, a execução pode levar mais tempo. O notebook explica como lida com artigos que não contêm nenhuma palavra conhecida.

## Conclusão

Na aula anterior, vimos que os embeddings de palavras funcionam como mágica! Agora sabemos que treinar embeddings de palavras não é uma tarefa muito complexa e que, se necessário, devemos conseguir treinar nossos próprios embeddings de palavras para textos específicos de um domínio. 

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Revisão e estudo individual

* [Tutorial oficial do PyTorch sobre modelagem de linguagem](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Tutorial oficial do TensorFlow sobre o treinamento de um modelo Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Consulte a [documentação do Word2Vec do Gensim](https://radimrehurek.com/gensim/models/word2vec.html) para ver os parâmetros de treinamento da biblioteca.

## 🚀 [Tarefa: treinar um modelo Skip-Gram](lab/README.md)

No laboratório, desafiamos você a modificar o código desta aula para treinar um modelo skip-gram em vez de CBoW. [Leia os detalhes](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->