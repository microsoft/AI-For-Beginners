# Representar texto como tensores

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Classificação de texto

Ao longo da primeira parte desta secção, vamos concentrar-nos na tarefa de **classificação de texto** . Vamos utilizar o conjunto de dados [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) , que contém artigos noticiosos como o seguinte:

* Categoria: Ciências/Tecnologia
* Título: Empresa do Kentucky recebe subsídio para estudar péptidos (AP)
* Corpo: AP - Uma empresa fundada por um investigador de química da Universidade de Louisville recebeu um subsídio para desenvolver...

O nosso objetivo será classificar a notícia numa das categorias com base no texto.

## Representar texto

Se quisermos resolver tarefas de processamento de linguagem natural (PLN) com redes neuronais, precisamos de alguma forma de representar texto como tensores. Os computadores já representam os caracteres textuais como números que correspondem aos tipos de letra no ecrã, usando codificações como ASCII ou UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/pt-PT/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Fonte da imagem](https://www.seobility.net/en/wiki/ASCII)

Nós, seres humanos, compreendemos o que cada letra **representa**, e como todos os caracteres se juntam para formar as palavras de uma frase. No entanto, os computadores, por si só, não têm essa compreensão, e a rede neuronal tem de aprender o significado durante o treino.

Por isso, podemos usar diferentes abordagens para representar texto:

* **Representação ao nível dos caracteres**, quando representamos texto tratando cada carácter como um número. Dado que temos *C* caracteres diferentes no nosso corpus de texto, a palavra *Olá* seria representada por um tensor de 5x*C* . Cada letra corresponderia a uma coluna do tensor numa codificação one-hot.
* **Representação ao nível das palavras**, na qual criamos um **vocabulário** de todas as palavras do nosso texto e, em seguida, representamos as palavras usando codificação one-hot. Esta abordagem é, de certa forma, melhor, porque cada letra, por si só, não tem muito significado e, por isso, ao usarmos conceitos semânticos de nível superior — as palavras — simplificamos a tarefa para a rede neuronal. No entanto, dado o grande tamanho do dicionário, temos de lidar com tensores esparsos de alta dimensionalidade.

Independentemente da representação, primeiro temos de converter o texto numa sequência de **tokens**, , sendo cada token um carácter, uma palavra ou, por vezes, até parte de uma palavra. Em seguida, convertemos o token num número, normalmente usando um **vocabulário**, , e este número pode ser introduzido numa rede neuronal usando codificação one-hot.

## N-gramas

Na linguagem natural, o significado exato das palavras só pode ser determinado pelo contexto. Por exemplo, os significados de *rede neuronal* e *rede de pesca* são completamente diferentes. Uma das formas de ter isto em conta consiste em construir o nosso modelo com base em pares de palavras e considerar os pares de palavras como tokens distintos do vocabulário. Desta forma, a frase *Gosto de ir pescar* será representada pela seguinte sequência de tokens: *Eu gosto*, *gosto de*, *de ir*, *ir pescar*. O problema desta abordagem é que o tamanho do dicionário aumenta significativamente e combinações como *ir pescar* e *ir às compras* são representadas por tokens diferentes, que não partilham qualquer semelhança semântica, apesar de terem o mesmo verbo.  

Em alguns casos, também podemos considerar a utilização de tri-gramas — combinações de três palavras. Por isso, esta abordagem é frequentemente designada por **n-gramas**. Além disso, faz sentido usar n-gramas com uma representação ao nível dos caracteres; neste caso, os n-gramas corresponderão aproximadamente a diferentes sílabas.

## Saco de palavras e TF/IDF

Ao resolver tarefas como a classificação de texto, temos de conseguir representar o texto por meio de um vetor de tamanho fixo, que usaremos como entrada para o classificador denso final. Uma das formas mais simples de o fazer é combinar todas as representações individuais das palavras, por exemplo, somando-as. Se somarmos as codificações one-hot de cada palavra, obtemos um vetor de frequências que indica quantas vezes cada palavra aparece no texto. Esta representação do texto chama-se **saco de palavras** (BoW).

<img src="../../../../../translated_images/pt-PT/bow.3811869cff59368d.webp" width="90%"/>

> Imagem do autor

Um BoW representa essencialmente que palavras aparecem no texto e em que quantidade, o que pode, de facto, ser uma boa indicação do assunto do texto. Por exemplo, é provável que um artigo noticioso sobre política contenha palavras como *presidente* e *país*, ao passo que uma publicação científica poderá conter palavras como *colisionador*, *descoberto*, etc. Assim, as frequências das palavras podem, em muitos casos, ser um bom indicador do conteúdo do texto.

O problema do BoW é que certas palavras comuns, como *e*, *é*, etc., aparecem na maioria dos textos e têm as frequências mais elevadas, ocultando as palavras realmente importantes. Podemos reduzir a importância dessas palavras tendo em conta a frequência com que ocorrem em toda a coleção de documentos. Esta é a ideia principal subjacente à abordagem TF/IDF, abordada com mais detalhe nos notebooks associados a esta lição.

No entanto, nenhuma destas abordagens consegue ter plenamente em conta a **semântica** do texto. Precisamos de modelos de redes neuronais mais poderosos para o fazer, que abordaremos mais adiante nesta secção.

## ✍️ Exercícios: representação de texto

Continue a sua aprendizagem nos seguintes notebooks:

* [Representação de texto com PyTorch](TextRepresentationPyTorch.ipynb)
* [Representação de texto com TensorFlow](TextRepresentationTF.ipynb)

## Conclusão

Até agora, estudámos técnicas que podem atribuir pesos com base na frequência a diferentes palavras. No entanto, não conseguem representar o significado nem a ordem. Como disse o famoso linguista J. R. Firth, em 1935: «O significado completo de uma palavra é sempre contextual, e nenhum estudo do significado que não tenha em conta o contexto pode ser levado a sério.» Mais adiante no curso, aprenderemos a captar informações contextuais do texto através da modelação da linguagem.

## 🚀 Desafio

Experimente outros exercícios com o modelo de saco de palavras e diferentes modelos de dados. Poderá encontrar inspiração nesta [competição no Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Revisão e estudo autónomo

Pratique as suas competências com embeddings de texto e técnicas de saco de palavras no [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Trabalho: notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->