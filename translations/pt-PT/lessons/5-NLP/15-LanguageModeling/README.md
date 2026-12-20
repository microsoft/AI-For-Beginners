# Modelação da linguagem

As incorporações semânticas, como Word2Vec e GloVe, são, na verdade, um primeiro passo para a **modelação da linguagem** — criar modelos que, de alguma forma, *compreendem* (ou *representam*) a natureza da língua.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/29)

A ideia principal da modelação da linguagem é treiná-los em conjuntos de dados não rotulados, de forma não supervisionada. Isto é importante porque temos enormes quantidades de texto não rotulado disponíveis, enquanto a quantidade de texto rotulado será sempre limitada pelo esforço que podemos dedicar à sua rotulagem. Na maioria das vezes, podemos criar modelos de linguagem capazes de **prever palavras em falta** no texto, porque é fácil ocultar uma palavra aleatória no texto e usá-la como exemplo de treino.

## Treino de incorporações

Nos exemplos anteriores, usámos incorporações semânticas pré-treinadas, mas é interessante ver como podem ser treinadas. Há várias ideias possíveis que podem ser usadas:

* **N-grama** modelação da linguagem, em que prevemos um token observando os N tokens anteriores (N-grama)
* **Saco contínuo de palavras** (CBoW), em que prevemos o token do meio $W_0$ numa sequência de tokens $W_{-N}$, ..., $W_N$.
* **Skip-gram**, em que prevemos um conjunto de tokens vizinhos {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} a partir do token do meio $W_0$.

![imagem do artigo sobre a conversão de palavras em vetores](../../../../../translated_images/pt-PT/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Imagem de [este artigo](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Notebooks de exemplo: Treinar um modelo CBoW

Continue a aprender com os seguintes notebooks:

* [Treinar CBoW Word2Vec com TensorFlow](CBoW-TF.ipynb)
* [Treinar CBoW Word2Vec com PyTorch](CBoW-PyTorch.ipynb)

## Treinar Word2Vec e FastText com Gensim

Depois de escrever por si próprio um ciclo de treino, experimente uma biblioteca que trate do ciclo por si. [Treinar Word2Vec e FastText com Gensim](Embeddings-Gensim.ipynb), originalmente contribuído por @pravin-python, treina incorporações CBoW, skip-gram e FastText com o conjunto de dados AG News. Explora palavras semelhantes, visualiza os vetores, guarda-os e volta a carregá-los, e compara incorporações congeladas e ajustadas durante o treino num classificador de notícias.

Use Python 3.11 ou 3.12 com Gensim 4.4.0. Instale as [dependências](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) deste notebook num ambiente separado; o ficheiro mantém NumPy 1.26.4 e SciPy 1.17.1 em conjunto. As execuções completas na CPU, em Docker no Linux, a 2026-12-12, demoraram 143 segundos com Python 3.11.18 e 151 segundos com Python 3.12.16, usando um limite de quatro CPUs e as definições predefinidas de dados e treino. Estes valores são medições, não limites de tempo; noutros computadores, a execução pode demorar mais. O notebook explica como lida com artigos sem palavras conhecidas.

## Conclusão

Na aula anterior, vimos que os embeddings de palavras funcionam como magia! Agora sabemos que treinar embeddings de palavras não é uma tarefa muito complexa e que, se necessário, devemos conseguir treinar os nossos próprios embeddings de palavras para texto específico de um domínio. 

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Revisão e estudo autónomo

* [Tutorial oficial do PyTorch sobre modelação da linguagem](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Tutorial oficial do TensorFlow sobre o treino de um modelo Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Consulte a [documentação do Word2Vec do Gensim](https://radimrehurek.com/gensim/models/word2vec.html) para consultar os parâmetros de treino da biblioteca.

## 🚀 [Tarefa: Treinar um modelo Skip-Gram](lab/README.md)

No laboratório, desafiamos-te a modificar o código desta aula para treinar um modelo skip-gram em vez de CBoW. [Lê os detalhes](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->