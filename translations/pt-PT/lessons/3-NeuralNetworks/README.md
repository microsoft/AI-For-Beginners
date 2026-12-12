# Introdução às redes neuronais

![Resumo do conteúdo sobre redes neuronais introdutórias, sob a forma de um desenho](../../../../translated_images/pt-PT/ai-neuralnetworks.1c687ae40bc86e83.webp)

Como discutimos na introdução, uma das formas de alcançar inteligência é treinar um **modelo computacional** ou um **cérebro artificial**. Desde meados do século XX, os investigadores experimentaram diferentes modelos matemáticos, até que, nos últimos anos, esta abordagem se revelou extremamente bem-sucedida. Estes modelos matemáticos do cérebro são chamados **redes neuronais**.

> Por vezes, as redes neuronais são chamadas *Redes Neuronais Artificiais*, (RNA), para indicar que estamos a falar de modelos, e não de redes reais de neurónios.

## Aprendizagem automática

As redes neuronais fazem parte de uma disciplina mais abrangente chamada **aprendizagem automática**, cujo objetivo é utilizar dados para treinar modelos computacionais capazes de resolver problemas. A aprendizagem automática constitui uma grande parte da inteligência artificial; no entanto, este currículo não aborda a aprendizagem automática clássica.

> Consulte o nosso currículo separado sobre **[Aprendizagem Automática para Principiantes](http://github.com/microsoft/ml-for-beginners)** para saber mais sobre a aprendizagem automática clássica.

Na aprendizagem automática, partimos do princípio de que temos um conjunto de dados com exemplos **X**, e os valores de saída correspondentes **Y**. Os exemplos são frequentemente vetores N-dimensionais constituídos por **características**, e as saídas são chamadas **rótulos**.

Vamos considerar os dois problemas de aprendizagem automática mais comuns:

* **Classificação**, em que temos de classificar um objeto de entrada em duas ou mais classes.
* **Regressão**, em que temos de prever um valor numérico para cada amostra de entrada.

> Ao representar as entradas e as saídas como tensores, o conjunto de dados de entrada é uma matriz de dimensão M&times;N, em que M é o número de amostras e N é o número de características. Os rótulos de saída Y formam um vetor de dimensão M.

Neste currículo, vamos concentrar-nos apenas nos modelos de redes neuronais.

## Um modelo de neurónio

Sabemos, pela biologia, que o nosso cérebro é constituído por células nervosas (neurónios), cada uma com várias «entradas» (dendrites) e uma única «saída» (axónio). Tanto as dendrites como os axónios podem conduzir sinais elétricos, e as ligações entre eles — conhecidas como sinapses — podem apresentar diferentes graus de condutividade, regulados por neurotransmissores.

![Modelo de um neurónio](../../../../translated_images/pt-PT/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modelo de um neurónio](../../../../translated_images/pt-PT/artneuron.1a5daa88d20ebe6f.webp)
----|----
Neurónio real *([Imagem](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) da Wikipédia)* | Neurónio artificial *(Imagem do autor)*

Assim, o modelo matemático mais simples de um neurónio contém várias entradas X<sub>1</sub>, ..., X<sub>N</sub> e uma saída Y, bem como uma série de pesos W<sub>1</sub>, ..., W<sub>N</sub>. A saída é calculada da seguinte forma:

<img src="../../../../translated_images/pt-PT/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

em que f é uma **função de ativação não linear**.

> Os primeiros modelos de neurónio foram descritos no artigo clássico [Um cálculo lógico das ideias imanentes à atividade nervosa](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) de Warren McCullock e Walter Pitts, publicado em 1943. Donald Hebb, no seu livro «A[Organização do Comportamento: Uma Teoria Neuropsicológica](https://books.google.com/books?id=VNetYrB8EBoC)», propôs uma forma de treinar essas redes.

## Nesta secção

Nesta secção, vamos aprender sobre:
* [Perceptrão](03-Perceptron/README.md), um dos primeiros modelos de rede neuronal para classificação em duas classes
* [Redes multicamada](04-OwnFramework/README.md) com um caderno associado [como construir a nossa própria estrutura](04-OwnFramework/OwnFramework.ipynb)
* [Estruturas para redes neuronais](05-Frameworks/README.md), com estes cadernos: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) e [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Sobreajuste](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->