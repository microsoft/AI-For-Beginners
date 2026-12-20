# Arquiteturas conhecidas de CNNs

### VGG-16

A VGG-16 é uma rede que alcançou 92,7% de precisão na classificação top-5 do ImageNet em 2014. Ela tem a seguinte estrutura de camadas:

![Camadas do ImageNet](../../../../../translated_images/pt-BR/vgg-16-arch1.d901a5583b3a51ba.webp)

Como você pode ver, a VGG segue uma arquitetura piramidal tradicional, que consiste em uma sequência de camadas de convolução e pooling.

![Pirâmide do ImageNet](../../../../../translated_images/pt-BR/vgg-16-arch.64ff2137f50dd49f.webp)

> Imagem de [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

A ResNet é uma família de modelos proposta pela Microsoft Research em 2015. A ideia principal da ResNet é usar **blocos residuais**:

<img src="../../../../../translated_images/pt-BR/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Imagem de [este artigo](https://arxiv.org/pdf/1512.03385.pdf)

O motivo para usar a conexão de identidade é fazer com que nossa camada preveja **a diferença** entre o resultado de uma camada anterior e a saída do bloco residual — daí o nome *residual*. Esses blocos são muito mais fáceis de treinar, e é possível construir redes muito profundas empilhando vários deles (as variantes mais comuns são ResNet-50, ResNet-101 e ResNet-152, em que o número corresponde à contagem de camadas).

Você também pode pensar nessa rede como sendo capaz de ajustar sua complexidade ao conjunto de dados. No início do treinamento da rede, os valores dos pesos são pequenos, e a maior parte do sinal passa pelas camadas de conexão de identidade. À medida que o treinamento avança e os pesos aumentam, a importância dos parâmetros da rede cresce, e a rede se ajusta para acomodar o poder de representação necessário para classificar corretamente as imagens de treinamento.

### Google Inception

A arquitetura Google Inception leva essa ideia um passo adiante e constrói cada camada da rede como uma combinação de vários caminhos diferentes:

<img src="../../../../../translated_images/pt-BR/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Imagem de [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Aqui, precisamos enfatizar o papel das convoluções 1x1, porque, à primeira vista, elas não fazem sentido. Por que precisaríamos percorrer a imagem com um filtro 1x1? No entanto, é preciso lembrar que os filtros de convolução também operam em vários canais de profundidade (originalmente, cores RGB; nas camadas subsequentes, canais para diferentes filtros), e a convolução 1x1 é usada para combinar esses canais de entrada usando diferentes pesos treináveis. Ela também pode ser vista como redução de amostragem (pooling) na dimensão dos canais.

Aqui está [uma boa publicação de blog](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) sobre o assunto, e [o artigo original](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet é uma família de modelos de tamanho reduzido, adequada para dispositivos móveis. Use-os se seus recursos forem limitados e você puder abrir mão de um pouco de precisão. A ideia principal por trás deles é a chamada **convolução separável em profundidade**, que permite representar filtros de convolução como uma composição de convoluções espaciais e convolução 1x1 nos canais de profundidade. Isso reduz significativamente o número de parâmetros, tornando a rede menor e também mais fácil de treinar com menos dados.

Aqui está [uma boa publicação de blog sobre MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Conclusão

Nesta unidade, você aprendeu o conceito principal por trás das redes neurais de visão computacional: as redes convolucionais. As arquiteturas usadas em aplicações reais para classificação de imagens, detecção de objetos e até geração de imagens são todas baseadas em CNNs, apenas com mais camadas e alguns truques adicionais de treinamento.

## 🚀 Desafio

Nos notebooks que acompanham esta unidade, há observações ao final sobre como obter maior precisão. Faça alguns experimentos para ver se consegue alcançar uma precisão maior.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Revisão e estudo individual

Embora as CNNs sejam usadas com mais frequência em tarefas de visão computacional, elas geralmente são boas para extrair padrões de tamanho fixo. Por exemplo, se estivermos lidando com sons, também poderemos querer usar CNNs para procurar padrões específicos no sinal de áudio — nesse caso, os filtros seriam unidimensionais (e essa CNN seria chamada de CNN 1D). Além disso, às vezes uma CNN 3D é usada para extrair características em um espaço multidimensional, como certos eventos que ocorrem em um vídeo — a CNN consegue capturar determinados padrões de mudança das características ao longo do tempo. Faça uma revisão e estude por conta própria outras tarefas que podem ser realizadas com CNNs.

## [Tarefa](lab/README.md)

Neste laboratório, sua tarefa é classificar diferentes raças de gatos e cães. Essas imagens são mais complexas do que as do conjunto de dados MNIST, têm dimensões maiores e há mais de 10 classes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->