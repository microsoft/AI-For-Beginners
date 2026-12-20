# Truques para treinar redes de aprendizado profundo

À medida que as redes neurais se tornam mais profundas, o processo de treinamento fica cada vez mais desafiador. Um dos principais problemas é o chamado [desaparecimento dos gradientes](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) ou [explosão dos gradientes](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Esta postagem](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) apresenta uma boa introdução a esses problemas.

Para tornar o treinamento de redes profundas mais eficiente, há algumas técnicas que podem ser usadas.

## Mantendo os valores em um intervalo razoável

Para tornar os cálculos numéricos mais estáveis, queremos garantir que todos os valores da nossa rede neural estejam dentro de uma escala razoável, normalmente [-1..1] ou [0..1]. Esse não é um requisito muito rígido, mas a natureza dos cálculos de ponto flutuante é tal que valores de magnitudes diferentes não podem ser manipulados juntos com precisão. Por exemplo, se somarmos 10<sup>-10</sup> e 10<sup>10</sup>, provavelmente obteremos 10<sup>10</sup>, porque o valor menor seria “convertido” para a mesma ordem de grandeza que o maior e, assim, a mantissa seria perdida.

A maioria das funções de ativação tem não linearidades em torno de [-1..1], por isso faz sentido redimensionar todos os dados de entrada para o intervalo [-1..1] ou [0..1] .

## Inicialização dos pesos

Idealmente, queremos que os valores estejam na mesma faixa após passar pelas camadas da rede. Por isso, é importante inicializar os pesos de modo a preservar a distribuição dos valores.

Distribuição normal **N(0,1)** não é uma boa ideia, porque, se tivermos *n* entradas, o desvio padrão da saída será *&radic;n*, e é provável que os valores saiam do [0..1] intervalo.

As seguintes inicializações são usadas com frequência:

 * Distribuição uniforme -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garante que, para entradas com média zero e desvio padrão 1, a mesma média/e o mesmo desvio padrão sejam mantidos
 * **N(0,&radic;2/(n_in+n_out))** -- a chamada **inicialização de Xavier** (`glorot`), que ajuda a manter os sinais dentro da faixa durante a propagação direta e a retropropagação

## Normalização em lote

Mesmo com uma inicialização adequada dos pesos, eles podem ficar arbitrariamente grandes ou pequenos durante o treinamento e levar os sinais para fora da faixa adequada. Podemos trazer os sinais de volta usando uma das técnicas de **normalização** . Embora existam várias (normalização dos pesos e normalização por camada), a mais usada é a normalização em lote.

A ideia da **normalização em lote** é levar em conta todos os valores do minilote e realizar a normalização (isto é, subtrair a média e dividir pelo desvio padrão) com base nesses valores. Ela é implementada como uma camada da rede que realiza essa normalização depois da aplicação dos pesos, mas antes da função de ativação. Como resultado, é provável que obtenhamos maior precisão final e um treinamento mais rápido.

Aqui estão o [artigo original](https://arxiv.org/pdf/1502.03167.pdf) sobre normalização em lote, a [explicação na Wikipédia](https://en.wikipedia.org/wiki/Batch_normalization)e [uma boa postagem introdutória de blog](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (e a [em russo](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** é uma técnica interessante que remove aleatoriamente uma certa porcentagem dos neurônios durante o treinamento. Ela também é implementada como uma camada com um parâmetro: a (porcentagem de neurônios a remover, normalmente de 10% a 50%). Durante o treinamento, ela zera elementos aleatórios do vetor de entrada antes de passá-lo para a próxima camada.

Embora isso possa parecer uma ideia estranha, você pode ver o efeito do dropout no treinamento de um classificador de dígitos MNIST neste [`Dropout.ipynb`](Dropout.ipynb) notebook. Ele acelera o treinamento e nos permite obter maior precisão em menos épocas de treinamento.

Esse efeito pode ser explicado de várias maneiras:

 * Pode ser considerado um fator de perturbação aleatório para o modelo, que tira a otimização de mínimos locais
 * Também pode ser considerado uma *média implícita de modelos*, porque podemos dizer que, durante o dropout, estamos treinando modelos ligeiramente diferentes

> *Algumas pessoas dizem que, quando uma pessoa bêbada tenta aprender algo, ela se lembrará melhor disso na manhã seguinte do que uma pessoa sóbria, porque um cérebro com alguns neurônios comprometidos tenta se adaptar melhor para compreender o significado. Nunca testamos por conta própria se isso é verdade ou não*

## Como evitar o sobreajuste

Um dos aspectos mais importantes do aprendizado profundo é ser capaz de evitar o [sobreajuste](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Embora possa ser tentador usar um modelo de rede neural muito poderoso, devemos sempre equilibrar o número de parâmetros do modelo com o número de amostras de treinamento.

> Certifique-se de entender o conceito de [sobreajuste](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) que apresentamos anteriormente!

Há várias maneiras de evitar o sobreajuste:

 * Parada antecipada -- monitorar continuamente o erro no conjunto de validação e interromper o treinamento quando esse erro começar a aumentar.
 * Decaimento explícito dos pesos / Regularização -- adicionar uma penalidade extra à função de perda para valores absolutos altos dos pesos, o que impede que o modelo gere resultados muito instáveis
 * Média de modelos -- treinar vários modelos e depois calcular a média dos resultados. Isso ajuda a minimizar a variância.
 * Dropout (Média implícita de modelos)

## Otimizadores / Algoritmos de treinamento

Outro aspecto importante do treinamento é escolher um bom algoritmo de treinamento. Embora o **gradiente descendente** clássico seja uma escolha razoável, às vezes ele pode ser lento demais ou resultar em outros problemas.

No aprendizado profundo, usamos o **gradiente descendente estocástico** (SGD), que é um gradiente descendente aplicado a minibatches selecionados aleatoriamente do conjunto de treinamento. Os pesos são ajustados usando esta fórmula:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

No **SGD com momentum**, mantemos uma parte do gradiente das etapas anteriores. É semelhante a quando estamos nos deslocando com inércia e recebemos um empurrão em outra direção: nossa trajetória não muda imediatamente, mas mantém parte do movimento original. Aqui, introduzimos outro vetor v para representar a *velocidade*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Aqui, o parâmetro &gamma; indica o quanto levamos a inércia em conta: &gamma;=0 corresponde ao SGD clássico; &gamma;=1 corresponde a uma equação de movimento puro.

### Adam, Adagrad etc.

Como, em cada camada, multiplicamos os sinais por alguma matriz W<sub>i</sub>, dependendo de ||W<sub>i</sub>||, o gradiente pode diminuir e ficar próximo de 0 ou crescer indefinidamente. Essa é a essência do problema dos gradientes que explodem ou/desaparecem.

Uma das soluções para esse problema é usar apenas a direção do gradiente na equação e ignorar o valor absoluto, ou seja,

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), em que ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Esse algoritmo é chamado de **Adagrad**. Outros algoritmos que usam a mesma ideia: **RMSProp**, **Adam**

> **Adam** é considerado um algoritmo muito eficiente para muitas aplicações. Portanto, se você não tiver certeza de qual usar, use o Adam.

### Clipping de gradiente

O clipping de gradiente é uma extensão da ideia acima. Quando ||&nabla;&lagran;|| &le; &theta;, consideramos o gradiente original na otimização dos pesos; quando ||&nabla;&lagran;|| > &theta; , dividimos o gradiente por sua norma. Aqui, &theta; é um parâmetro; na maioria dos casos, podemos usar &theta;=1 ou &theta;=10.

### Decaimento da taxa de aprendizado

O sucesso do treinamento geralmente depende do parâmetro da taxa de aprendizado &eta;. É lógico supor que valores maiores de &eta; resultem em um treinamento mais rápido, algo que normalmente queremos no início do treinamento, enquanto valores menores de &eta; nos permitem ajustar a rede com mais precisão. Assim, na maioria dos casos, queremos diminuir &eta; ao longo do processo de treinamento.

Isso pode ser feito multiplicando &eta; por algum número (por exemplo, 0,98) após cada época de treinamento ou usando um **cronograma de taxa de aprendizado**.

## Diferentes arquiteturas de rede

Escolher a arquitetura de rede certa para o seu problema pode ser complicado. Normalmente, escolheríamos uma arquitetura que comprovadamente funciona para a nossa tarefa específica (ou para uma tarefa semelhante). Aqui está uma [boa visão geral](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) das arquiteturas de redes neurais para visão computacional.

> É importante escolher uma arquitetura que seja potente o suficiente para o número de amostras de treinamento disponíveis. Escolher um modelo potente demais pode resultar em [sobreajuste](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Outra boa opção seria usar uma arquitetura que se ajuste automaticamente à complexidade necessária. Em certa medida, as arquiteturas **ResNet** e **Inception** se ajustam automaticamente. [Mais sobre arquiteturas de visão computacional](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->