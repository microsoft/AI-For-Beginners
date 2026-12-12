# Truques de treinamento de deep learning

À medida que as redes neurais se tornam mais profundas, o processo de treinamento fica cada vez mais desafiador. Um grande problema é o chamado [gradientes que desaparecem](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) ou [gradientes explosivos](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Esta publicação](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) apresenta uma boa introdução a esses problemas.

Para tornar o treinamento de redes profundas mais eficiente, há algumas técnicas que podem ser usadas.

## Mantendo os valores em uma faixa razoável

Para tornar os cálculos numéricos mais estáveis, queremos garantir que todos os valores dentro da nossa rede neural estejam em uma escala razoável, geralmente [-1..1] ou [0..1]. Não é um requisito muito rigoroso, mas a natureza dos cálculos de ponto flutuante faz com que valores de magnitudes diferentes não possam ser manipulados juntos com precisão. Por exemplo, se somarmos 10<sup>-10</sup> e 10<sup>10</sup>, provavelmente obteremos 10<sup>10</sup>, pois o valor menor seria "convertido" para a mesma ordem que o maior e, assim, a mantissa seria perdida.

A maioria das funções de ativação tem não linearidades em torno de [-1..1]portanto faz sentido dimensionar todos os dados de entrada para [-1..1] ou [0..1] intervalo.

## Inicialização dos pesos

Idealmente, queremos que os valores estejam na mesma faixa após passarem pelas camadas da rede. Portanto, é importante inicializar os pesos de forma a preservar a distribuição dos valores.

Distribuição normal **N(0,1)** não é uma boa ideia, porque, se tivermos *n* entradas, o desvio padrão da saída seria *&radic;n*, e é provável que os valores saiam do [0..1] intervalo.

As seguintes inicializações são frequentemente usadas:

 * Distribuição uniforme -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garante que, para entradas com média zero e desvio padrão igual a 1, a mesma média/e o desvio padrão permaneceriam
 * **N(0,&radic;2/(n_in+n_out))** -- a chamada **inicialização de Xavier** (`glorot`), que ajuda a manter os sinais na faixa durante a propagação direta e reversa

## Normalização em lote

Mesmo com a inicialização adequada dos pesos, eles podem ficar arbitrariamente grandes ou pequenos durante o treinamento e fazer com que os sinais saiam da faixa adequada. Podemos trazer os sinais de volta usando uma das técnicas de **normalização** . Embora existam várias delas ((normalização de pesos, normalização de camada)), a mais usada é a normalização em lote.

A ideia da **normalização em lote** é levar em conta todos os valores do minilote e fazer a normalização (isto é, subtrair a média e dividir pelo desvio padrão) com base nesses valores. Ela é implementada como uma camada da rede que faz essa normalização depois da aplicação dos pesos, mas antes da função de ativação. Como resultado, é provável que obtenhamos maior precisão final e um treinamento mais rápido.

Aqui está o [artigo original](https://arxiv.org/pdf/1502.03167.pdf) sobre normalização em lote, a [explicação na Wikipédia](https://en.wikipedia.org/wiki/Batch_normalization)e [uma boa publicação introdutória em um blog](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (e a [em russo](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** é uma técnica interessante que remove uma determinada porcentagem de neurônios aleatórios durante o treinamento. Ela também é implementada como uma camada com um parâmetro (que define a porcentagem de neurônios a remover, normalmente entre 10% e 50%), e, durante o treinamento, zera elementos aleatórios do vetor de entrada antes de passá-lo para a próxima camada.

Embora isso possa parecer uma ideia estranha, você pode ver o efeito do dropout no treinamento de um classificador de dígitos MNIST neste [`Dropout.ipynb`](Dropout.ipynb) notebook. Ele acelera o treinamento e nos permite alcançar maior precisão em menos épocas de treinamento.

Esse efeito pode ser explicado de várias maneiras:

 * Pode ser considerado um fator de choque aleatório para o modelo, que tira a otimização de um mínimo local
 * Pode ser considerado uma *média implícita de modelos*, porque podemos dizer que, durante o dropout, estamos treinando um modelo ligeiramente diferente

> *Algumas pessoas dizem que, quando uma pessoa bêbada tenta aprender algo, ela se lembrará melhor disso na manhã seguinte do que uma pessoa sóbria, porque um cérebro com alguns neurônios com mau funcionamento tenta se adaptar melhor para compreender o significado. Nunca testamos por conta própria se isso é verdade ou não*

## Como evitar o sobreajuste

Um aspecto muito importante do deep learning é ser capaz de evitar o [sobreajuste](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Embora possa ser tentador usar um modelo de rede neural muito poderoso, devemos sempre equilibrar o número de parâmetros do modelo com o número de exemplos de treinamento.

> Certifique-se de que você entende o conceito de [sobreajuste](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) que apresentamos anteriormente!

Há várias maneiras de evitar o sobreajuste:

 * Parada antecipada -- monitorar continuamente o erro no conjunto de validação e interromper o treinamento quando o erro de validação começar a aumentar.
 * Decaimento explícito dos pesos / Regularização -- adicionar uma penalidade extra à função de perda para valores absolutos elevados dos pesos, o que impede que o modelo produza resultados muito instáveis
 * Média de modelos -- treinar vários modelos e depois calcular a média dos resultados. Isso ajuda a minimizar a variância.
 * Dropout (Média implícita de modelos)

## Otimizadores / Algoritmos de treinamento

Outro aspecto importante do treinamento é escolher um bom algoritmo de treinamento. Embora a clássica **descida do gradiente** seja uma opção razoável, às vezes ela pode ser lenta demais ou resultar em outros problemas.

Em deep learning, usamos a **descida estocástica do gradiente** (SGD), que é uma descida do gradiente aplicada a minilotes selecionados aleatoriamente do conjunto de treinamento. Os pesos são ajustados usando esta fórmula:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

No **SGD com momentum**, mantemos uma parte do gradiente das etapas anteriores. É semelhante ao que acontece quando estamos nos deslocando com inércia e recebemos um empurrão em outra direção: nossa trajetória não muda imediatamente, mas mantém parte do movimento original. Aqui introduzimos outro vetor, v, para representar a *velocidade*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Aqui, o parâmetro &gamma; indica até que ponto levamos a inércia em consideração: &gamma;=0 corresponde ao SGD clássico; &gamma;=1 corresponde a uma equação de movimento pura.

### Adam, Adagrad etc.

Como em cada camada multiplicamos os sinais por uma matriz W<sub>i</sub>, dependendo de ||W<sub>i</sub>||, o gradiente pode diminuir e ficar próximo de 0, ou crescer indefinidamente. Essa é a essência do problema dos gradientes explosivos e dos/gradientes que desaparecem.

Uma das soluções para esse problema é usar apenas a direção do gradiente na equação e ignorar o valor absoluto, isto é,

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), em que ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Esse algoritmo é chamado **Adagrad**. Outros algoritmos que usam a mesma ideia: **RMSProp**, **Adam**

> **Adam** é considerado um algoritmo muito eficiente para muitas aplicações; portanto, se você não tiver certeza de qual usar, use o Adam.

### Clipping de gradiente

O clipping de gradiente é uma extensão da ideia acima. Quando o ||&nabla;&lagran;|| &le; &theta;, consideramos o gradiente original na otimização dos pesos e, quando ||&nabla;&lagran;|| > &theta; - dividimos o gradiente pela sua norma. Aqui &theta; é um parâmetro; na maioria dos casos, podemos usar &theta;=1 ou &theta;=10.

### Decaimento da taxa de aprendizado

O sucesso do treinamento geralmente depende do parâmetro da taxa de aprendizado &eta;. É lógico supor que valores maiores de &eta; resultem em um treinamento mais rápido, o que normalmente queremos no início do treinamento, enquanto um valor menor de &eta; nos permite ajustar a rede com mais precisão. Portanto, na maioria dos casos, queremos diminuir &eta; ao longo do treinamento.

Isso pode ser feito multiplicando &eta; por algum número (por exemplo, 0,98) após cada época de treinamento, ou usando um **cronograma de taxa de aprendizado**.

## Diferentes arquiteturas de rede

Escolher a arquitetura de rede certa para o seu problema pode ser complicado. Normalmente, escolheríamos uma arquitetura que já tenha demonstrado funcionar para a nossa tarefa específica (ou para uma tarefa semelhante). Aqui está uma [boa visão geral](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) das arquiteturas de redes neurais para visão computacional.

> É importante selecionar uma arquitetura que seja suficientemente poderosa para o número de exemplos de treinamento que temos. Escolher um modelo poderoso demais pode resultar em [sobreajuste](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Outra boa opção seria usar uma arquitetura que se ajuste automaticamente à complexidade necessária. Em certa medida, as arquiteturas **ResNet** e **Inception** se ajustam automaticamente. [Mais informações sobre arquiteturas de visão computacional](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->