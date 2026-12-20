# Representando texto como tensores

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Classificação de texto

Durante a primeira parte desta seção, vamos nos concentrar na tarefa de **classificação de texto** . Usaremos o [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) Dataset, que contém artigos de notícias como o seguinte:

* Categoria: Ciên/cia e tecnologia
* Título: Empresa de Kentucky ganha subsídio para estudar peptídeos (AP)
* Texto: AP - Uma empresa fundada por um pesquisador de química da Universidade de Louisville ganhou um subsídio para desenvolver...

Nosso objetivo será classificar o artigo de notícia em uma das categorias com base no texto.

## Representando texto

Se quisermos resolver tarefas de processamento de linguagem natural (PLN) com redes neurais, precisamos de alguma forma de representar texto como tensores. Os computadores já representam os caracteres de texto como números que são associados às fontes exibidas na tela, usando codificações como ASCII ou UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/pt-BR/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Fonte da imagem](https://www.seobility.net/en/wiki/ASCII)

Como seres humanos, entendemos o que cada letra **representa**, e como todos os caracteres se combinam para formar as palavras de uma frase. No entanto, os computadores, por si só, não têm esse entendimento, e a rede neural precisa aprender o significado durante o treinamento.

Portanto, podemos usar diferentes abordagens para representar texto:

* **Representação em nível de caractere**, quando representamos o texto tratando cada caractere como um número. Como temos *C* caracteres diferentes em nosso corpus de texto, a palavra *Hello* seria representada por um tensor de 5x*C* . Cada letra corresponderia a uma coluna do tensor na codificação one-hot.
* **Representação em nível de palavra**, na qual criamos um **vocabulário** com todas as palavras do nosso texto e, em seguida, representamos as palavras usando a codificação one-hot. Essa abordagem é de certa forma melhor, porque cada letra, por si só, não tem muito significado e, assim, ao usar conceitos semânticos de nível mais alto — as palavras — simplificamos a tarefa para a rede neural. No entanto, como o dicionário é grande, precisamos lidar com tensores esparsos de alta dimensionalidade.

Independentemente da representação, primeiro precisamos converter o texto em uma sequência de **tokens**, , sendo cada token um caractere, uma palavra ou, às vezes, até mesmo parte de uma palavra. Em seguida, convertemos o token em um número, geralmente usando um **vocabulário**, e esse número pode ser inserido em uma rede neural usando a codificação one-hot.

## N-gramas

Na linguagem natural, o significado preciso das palavras só pode ser determinado pelo contexto. Por exemplo, os significados de *rede neural* e *rede de pesca* são completamente diferentes. Uma das maneiras de levar isso em conta é criar nosso modelo com base em pares de palavras e considerar cada par como um token separado do vocabulário. Dessa forma, a frase *Eu gosto de ir pescar* será representada pela seguinte sequência de tokens: *Eu gosto*, *gosto de*, *de ir*, *ir pescar*. O problema dessa abordagem é que o tamanho do dicionário aumenta significativamente, e combinações como *ir pescar* e *ir às compras* são representadas por tokens diferentes, que não compartilham nenhuma semelhança semântica, apesar de terem o mesmo verbo.  

Em alguns casos, também podemos considerar o uso de trigramas — combinações de três palavras. Por isso, essa abordagem costuma ser chamada de **n-gramas**. Além disso, faz sentido usar n-gramas com uma representação em nível de caractere; nesse caso, os n-gramas corresponderão aproximadamente a diferentes sílabas.

## Saco de palavras e TF/IDF

Ao resolver tarefas como classificação de texto, precisamos ser capazes de representar o texto como um vetor de tamanho fixo, que usaremos como entrada para o classificador denso final. Uma das maneiras mais simples de fazer isso é combinar todas as representações individuais das palavras, por exemplo, somando-as. Se somarmos as codificações one-hot de cada palavra, obteremos um vetor de frequências, que mostra quantas vezes cada palavra aparece no texto. Essa representação do texto é chamada de **saco de palavras** (BoW).

<img src="../../../../../translated_images/pt-BR/bow.3811869cff59368d.webp" width="90%"/>

> Imagem do autor

Um BoW representa essencialmente quais palavras aparecem no texto e em que quantidade, o que pode, de fato, ser um bom indicador do assunto do texto. Por exemplo, é provável que um artigo de notícias sobre política contenha palavras como *presidente* e *país*, enquanto uma publicação científica teria algo como *colisor*, *descoberto*, etc. Assim, as frequências das palavras podem, em muitos casos, ser um bom indicador do conteúdo do texto.

O problema do BoW é que certas palavras comuns, como *e*, *é*, etc., aparecem na maioria dos textos e têm as frequências mais altas, ocultando as palavras que são realmente importantes. Podemos reduzir a importância dessas palavras levando em conta a frequência com que elas ocorrem em toda a coleção de documentos. Essa é a ideia principal por trás da abordagem TF/IDF, que é abordada com mais detalhes nos notebooks anexados a esta lição.

No entanto, nenhuma dessas abordagens consegue levar totalmente em conta a **semântica** do texto. Precisamos de modelos de redes neurais mais poderosos para fazer isso, e vamos falar sobre eles mais adiante nesta seção.

## ✍️ Exercícios: Representação de texto

Continue seu aprendizado nos seguintes notebooks:

* [Representação de texto com PyTorch](TextRepresentationPyTorch.ipynb)
* [Representação de texto com TensorFlow](TextRepresentationTF.ipynb)

## Conclusão

Até agora, estudamos técnicas que podem atribuir pesos de frequência diferentes às palavras. No entanto, elas não conseguem representar o significado nem a ordem. Como disse o famoso linguista J. R. Firth em 1935: "O significado completo de uma palavra é sempre contextual, e nenhum estudo do significado fora do contexto pode ser levado a sério." Mais adiante no curso, aprenderemos como capturar informações contextuais do texto usando modelagem de linguagem.

## 🚀 Desafio

Experimente outros exercícios usando saco de palavras e diferentes modelos de dados. Esta [competição no Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Revisão e estudo autodirigido

Pratique suas habilidades com embeddings de texto e técnicas de saco de palavras no [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Tarefa: Notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->