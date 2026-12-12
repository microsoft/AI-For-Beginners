# Introdução às Redes Neurais

![Resumo do conteúdo sobre redes neurais introdutórias em um doodle](../../../../translated_images/pt-BR/ai-neuralnetworks.1c687ae40bc86e83.webp)

Como discutimos na introdução, uma das maneiras de alcançar inteligência é treinar um **modelo computacional** ou um **cérebro artificial**. Desde meados do século XX, pesquisadores tentaram diferentes modelos matemáticos, até que, nos últimos anos, essa abordagem se mostrou extremamente bem-sucedida. Esses modelos matemáticos do cérebro são chamados de **redes neurais**.

> Às vezes, as redes neurais são chamadas de *Redes Neurais Artificiais*, ANNs, para indicar que estamos falando de modelos, não de redes reais de neurônios.

## Aprendizado de Máquina

As redes neurais fazem parte de uma disciplina mais ampla chamada **Aprendizado de Máquina**, cujo objetivo é usar dados para treinar modelos computacionais capazes de resolver problemas. O aprendizado de máquina representa uma grande parte da Inteligência Artificial; no entanto, não abordamos o aprendizado de máquina clássico neste currículo.

> Acesse nosso currículo separado de **[Aprendizado de Máquina para Iniciantes](http://github.com/microsoft/ml-for-beginners)** para saber mais sobre o aprendizado de máquina clássico.

No aprendizado de máquina, partimos do pressuposto de que temos algum conjunto de dados de exemplos **X**, e os valores de saída correspondentes **Y**. Os exemplos costumam ser vetores N-dimensionais compostos por **características**, e as saídas são chamadas de **rótulos**.

Vamos considerar os dois problemas de aprendizado de máquina mais comuns:

* **Classificação**, em que precisamos classificar um objeto de entrada em duas ou mais classes.
* **Regressão**, em que precisamos prever um valor numérico para cada uma das amostras de entrada.

> Ao representar entradas e saídas como tensores, o conjunto de dados de entrada é uma matriz de tamanho M&times;N, em que M é o número de amostras e N é o número de características. Os rótulos de saída Y formam o vetor de tamanho M.

Neste currículo, vamos nos concentrar apenas em modelos de redes neurais.

## Um modelo de neurônio

Pela biologia, sabemos que nosso cérebro é composto por células nervosas (neurônios), cada uma delas com várias "entradas" (dendritos) e uma única "saída" (axônio). Tanto os dendritos quanto os axônios podem conduzir sinais elétricos, e as conexões entre eles — conhecidas como sinapses — podem apresentar diferentes graus de condutividade, regulados por neurotransmissores.

![Modelo de um neurônio](../../../../translated_images/pt-BR/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modelo de um neurônio](../../../../translated_images/pt-BR/artneuron.1a5daa88d20ebe6f.webp)
----|----
Neurônio real *([Imagem](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) da Wikipédia)* | Neurônio artificial *(Imagem do autor)*

Assim, o modelo matemático mais simples de um neurônio contém várias entradas X<sub>1</sub>, ..., X<sub>N</sub> e uma saída Y, além de uma série de pesos W<sub>1</sub>, ..., W<sub>N</sub>. A saída é calculada da seguinte forma:

<img src="../../../../translated_images/pt-BR/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

em que f é uma função não linear de **ativação**.

> Os primeiros modelos de neurônio foram descritos no artigo clássico [A logical calculus of the ideas immanent in nervous activity](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) de Warren McCulloch e Walter Pitts, em 1943. Donald Hebb, em seu livro "[The Organization of Behavior: A Neuropsychological Theory](https://books.google.com/books?id=VNetYrB8EBoC)", propôs uma maneira de treinar essas redes.

## Nesta seção

Nesta seção, vamos aprender sobre:
* [Perceptron](03-Perceptron/README.md), um dos primeiros modelos de rede neural para classificação em duas classes
* [Redes multicamadas](04-OwnFramework/README.md) com um notebook correspondente [como criar nossa própria estrutura](04-OwnFramework/OwnFramework.ipynb)
* [Estruturas para redes neurais](05-Frameworks/README.md), com estes notebooks: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) e [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Sobreajuste](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->