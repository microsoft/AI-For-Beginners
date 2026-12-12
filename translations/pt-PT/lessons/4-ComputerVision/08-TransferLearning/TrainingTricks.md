# Truques para treinar modelos de aprendizagem profunda

À medida que as redes neuronais se tornam mais profundas, o processo de treino torna-se cada vez mais desafiante. Um dos principais problemas é o chamado [desvanecimento dos gradientes](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) ou [explosão dos gradientes](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Esta publicação](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) apresenta uma boa introdução a estes problemas.

Para tornar o treino de redes profundas mais eficiente, existem algumas técnicas que podem ser utilizadas.

## Manter os valores dentro de um intervalo razoável

Para tornar os cálculos numéricos mais estáveis, queremos garantir que todos os valores da nossa rede neuronal se mantêm numa escala razoável, normalmente [-1..1] ou [0..1]. Não é um requisito muito rigoroso, mas a natureza dos cálculos em vírgula flutuante faz com que não seja possível manipular com precisão valores de magnitudes diferentes em conjunto. Por exemplo, se somarmos 10<sup>-10</sup> e 10<sup>10</sup>, é provável que obtenhamos 10<sup>10</sup>, porque o valor mais pequeno seria «convertido» para a mesma ordem de grandeza que o maior e, por isso, perder-se-ia a mantissa.

A maioria das funções de ativação tem não linearidades em torno de [-1..1], pelo que faz sentido dimensionar todos os dados de entrada para o intervalo [-1..1] ou [0..1] .

## Inicialização dos pesos

Idealmente, queremos que os valores se mantenham no mesmo intervalo depois de passarem pelas camadas da rede. Por isso, é importante inicializar os pesos de forma a preservar a distribuição dos valores.

Distribuição normal **N(0,1)** não é uma boa ideia, porque, se tivermos *n* entradas, o desvio-padrão da saída será *&radic;n*, e é provável que os valores ultrapassem o intervalo [0..1] .

São frequentemente utilizadas as seguintes inicializações:

 * Distribuição uniforme -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garante que, para entradas com média zero e desvio-padrão igual a 1, a mesma média e o mesmo/desvio-padrão se mantêm
 * **N(0,&radic;2/(n_in+n_out))** -- a chamada **inicialização de Xavier** (`glorot`), que ajuda a manter os sinais dentro do intervalo durante a propagação para a frente e para trás

## Normalização por lotes

Mesmo com uma inicialização adequada dos pesos, estes podem tornar-se arbitrariamente grandes ou pequenos durante o treino, fazendo com que os sinais saiam do intervalo adequado. Podemos trazer os sinais de volta ao intervalo utilizando uma das técnicas de **normalização** . Embora existam várias (normalização dos pesos, normalização das camadas), a mais utilizada é a normalização por lotes.

A ideia da **normalização por lotes** consiste em ter em conta todos os valores do minilote e efetuar a normalização (ou seja, subtrair a média e dividir pelo desvio-padrão) com base nesses valores. É implementada como uma camada da rede que efetua esta normalização depois de aplicar os pesos, mas antes da função de ativação. Como resultado, é provável que obtenhamos uma maior precisão final e um treino mais rápido.

Eis o [artigo original](https://arxiv.org/pdf/1502.03167.pdf) sobre a normalização por lotes, a [explicação na Wikipédia](https://en.wikipedia.org/wiki/Batch_normalization)e [uma boa publicação introdutória](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (e a [em russo](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** é uma técnica interessante que remove uma determinada percentagem de neurónios aleatórios durante o treino. Também é implementada como uma camada com um parâmetro: a (percentagem de neurónios a remover, normalmente 10%-50%). Durante o treino, anula elementos aleatórios do vetor de entrada antes de o passar à camada seguinte.

Embora possa parecer uma ideia estranha, é possível ver o efeito do dropout no treino de um classificador de dígitos MNIST neste [`Dropout.ipynb`](Dropout.ipynb) bloco de notas. Acelera o treino e permite-nos obter uma maior precisão com menos épocas de treino.

Este efeito pode ser explicado de várias formas:

 * Pode ser considerado um fator de perturbação aleatório aplicado ao modelo, que o retira de um mínimo local durante a otimização
 * Pode ser considerado como *uma média implícita de modelos*, porque podemos dizer que, durante o dropout, estamos a treinar um modelo ligeiramente diferente

> *Há quem diga que, quando uma pessoa bêbeda tenta aprender algo, se lembra melhor na manhã seguinte do que uma pessoa sóbria, porque um cérebro com alguns neurónios a funcionar mal tenta adaptar-se melhor para compreender o significado. Nunca verificámos por nós próprios se isto é verdade ou não*

## Evitar o sobreajuste

Um dos aspetos mais importantes da aprendizagem profunda é conseguir evitar o [sobreajuste](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Embora possa ser tentador utilizar um modelo de rede neuronal muito poderoso, devemos sempre equilibrar o número de parâmetros do modelo com o número de amostras de treino.

> Certifique-se de que compreende o conceito de [sobreajuste](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) que apresentámos anteriormente!

Existem várias formas de evitar o sobreajuste:

 * Paragem antecipada -- monitorizar continuamente o erro no conjunto de validação e parar o treino quando esse erro começar a aumentar.
 * Decaimento explícito dos pesos / Regularização -- adicionar uma penalização extra à função de perda para valores absolutos elevados dos pesos, o que impede que o modelo produza resultados muito instáveis
 * Média de modelos -- treinar vários modelos e, em seguida, calcular a média dos resultados. Isto ajuda a minimizar a variância.
 * Dropout (Média implícita de modelos)

## Otimizadores / Algoritmos de treino

Outro aspeto importante do treino é escolher um bom algoritmo de treino. Embora a clássica **descida do gradiente** seja uma opção razoável, por vezes pode ser demasiado lenta ou causar outros problemas.

Na aprendizagem profunda, utilizamos a **descida estocástica do gradiente** (SGD), que consiste numa descida do gradiente aplicada a minilotes selecionados aleatoriamente do conjunto de treino. Os pesos são ajustados através desta fórmula:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momento

Na **SGD com momento**, mantemos uma parte do gradiente dos passos anteriores. É semelhante ao que acontece quando nos deslocamos com inércia e recebemos um empurrão numa direção diferente: a nossa trajetória não muda imediatamente, mas conserva parte do movimento original. Aqui, introduzimos outro vetor, v, para representar a *velocidade*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Aqui, o parâmetro &gamma; indica até que ponto temos em conta a inércia: &gamma;=0 corresponde à SGD clássica; &gamma;=1 corresponde a uma equação do movimento pura.

### Adam, Adagrad, etc.

Como em cada camada multiplicamos os sinais por uma matriz W<sub>i</sub>, dependendo de ||W<sub>i</sub>||, o gradiente pode diminuir e aproximar-se de 0, ou aumentar indefinidamente. Esta é a essência do problema dos gradientes explosivos e dos/gradientes que desaparecem.

Uma das soluções para este problema consiste em utilizar apenas a direção do gradiente na equação e ignorar o valor absoluto, ou seja,

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), em que ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Este algoritmo chama-se **Adagrad**. Outros algoritmos que utilizam a mesma ideia: **RMSProp**, **Adam**

> **Adam** é considerado um algoritmo muito eficiente para muitas aplicações. Por isso, se não tiver a certeza de qual utilizar, escolha o Adam.

### Recorte do gradiente

O recorte do gradiente é uma extensão da ideia acima. Quando ||&nabla;&lagran;|| &le; &theta;, consideramos o gradiente original na otimização dos pesos e, quando ||&nabla;&lagran;|| > &theta; - dividimos o gradiente pela sua norma. Aqui, &theta; é um parâmetro; na maioria dos casos, podemos escolher &theta;=1 ou &theta;=10.

### Decréscimo da taxa de aprendizagem

O sucesso do treino depende muitas vezes do parâmetro da taxa de aprendizagem &eta;. É lógico supor que valores mais elevados de &eta; resultam num treino mais rápido, algo que normalmente queremos no início do treino, ao passo que um valor mais baixo de &eta; nos permite ajustar a rede com maior precisão. Assim, na maioria dos casos, queremos diminuir &eta; ao longo do processo de treino.

Isto pode ser feito multiplicando &eta; por um número (por exemplo, 0.98) após cada época de treino, ou utilizando um **esquema de taxa de aprendizagem**.

## Diferentes arquiteturas de redes

Escolher a arquitetura de rede adequada para o seu problema pode ser complicado. Normalmente, escolheríamos uma arquitetura que tivesse demonstrado funcionar para a tarefa específica em causa (ou para uma tarefa semelhante). Eis uma [boa visão geral](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) das arquiteturas de redes neuronais para visão por computador.

> É importante escolher uma arquitetura suficientemente poderosa para o número de amostras de treino disponíveis. Escolher um modelo demasiado poderoso pode resultar em [sobreajuste](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Outra boa opção seria utilizar uma arquitetura que se ajustasse automaticamente à complexidade necessária. Até certo ponto, as arquiteturas **ResNet** e **Inception** ajustam-se automaticamente. [Mais informações sobre arquiteturas para visão por computador](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->