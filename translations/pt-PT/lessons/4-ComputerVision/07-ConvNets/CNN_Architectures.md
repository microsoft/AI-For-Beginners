# Arquiteturas CNN bem conhecidas

### VGG-16

A VGG-16 é uma rede que alcançou uma precisão de 92,7% na classificação top-5 do ImageNet em 2014. Tem a seguinte estrutura de camadas:

![Camadas da ImageNet](../../../../../translated_images/pt-PT/vgg-16-arch1.d901a5583b3a51ba.webp)

Como pode ver, a VGG segue uma arquitetura piramidal tradicional, que consiste numa sequência de camadas de convolução e de pooling.

![Pirâmide da ImageNet](../../../../../translated_images/pt-PT/vgg-16-arch.64ff2137f50dd49f.webp)

> Imagem de [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

A ResNet é uma família de modelos proposta pela Microsoft Research em 2015. A ideia principal da ResNet consiste em utilizar **blocos residuais**:

<img src="../../../../../translated_images/pt-PT/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Imagem de [este artigo](https://arxiv.org/pdf/1512.03385.pdf)

A razão para utilizar a ligação de passagem direta por identidade é fazer com que a nossa camada preveja **a diferença** entre o resultado de uma camada anterior e a saída do bloco residual — daí o nome *residual*. Estes blocos são muito mais fáceis de treinar, e é possível construir redes muito profundas empilhando muitos destes blocos (as variantes mais comuns são ResNet-50, ResNet-101 e ResNet-152, em que o número corresponde à quantidade de camadas).

Também pode pensar nesta rede como sendo capaz de ajustar a sua complexidade ao conjunto de dados. Inicialmente, quando começa a treinar a rede, os valores dos pesos são pequenos e a maior parte do sinal passa pelas camadas de passagem direta por identidade. À medida que o treino progride e os pesos aumentam, a importância dos parâmetros da rede cresce e a rede ajusta-se para acomodar a capacidade de representação necessária para classificar corretamente as imagens de treino.

### Google Inception

A arquitetura Google Inception leva esta ideia um passo mais além e constrói cada camada da rede como uma combinação de vários percursos diferentes:

<img src="../../../../../translated_images/pt-PT/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Imagem de [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Aqui, é necessário salientar o papel das convoluções 1x1, pois, à primeira vista, não fazem sentido. Porque seria necessário percorrer a imagem com um filtro 1x1? No entanto, é preciso lembrar que os filtros de convolução também funcionam com vários canais de profundidade (originalmente, canais para as cores RGB; nas camadas seguintes, canais para diferentes filtros), e a convolução 1x1 é utilizada para combinar esses canais de entrada usando diferentes pesos treináveis. Também pode ser vista como uma redução da amostragem (pooling) ao longo da dimensão dos canais.

Eis [uma boa publicação num blogue](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) sobre o tema, e [o artigo original](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

A MobileNet é uma família de modelos de tamanho reduzido, adequada para dispositivos móveis. Utilize-os se tiver poucos recursos e puder sacrificar um pouco de precisão. A ideia principal por detrás destes modelos é a chamada **convolução separável em profundidade**, que permite representar filtros de convolução como uma composição de convoluções espaciais e de uma convolução 1x1 ao longo dos canais de profundidade. Isto reduz significativamente o número de parâmetros, tornando a rede mais pequena e também mais fácil de treinar com menos dados.

Eis [uma boa publicação num blogue sobre MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Conclusão

Nesta unidade, aprendeu o conceito principal subjacente às redes neuronais de visão por computador: as redes convolucionais. As arquiteturas utilizadas em aplicações reais de classificação de imagens, deteção de objetos e até geração de imagens baseiam-se todas em CNN, apenas com mais camadas e alguns truques de treino adicionais.

## 🚀 Desafio

Nos blocos de notas que acompanham este material, encontrará no final algumas notas sobre como obter uma maior precisão. Faça algumas experiências para ver se consegue alcançar uma precisão superior.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Revisão e estudo autónomo

Embora as CNN sejam utilizadas sobretudo em tarefas de visão por computador, são geralmente boas a extrair padrões de tamanho fixo. Por exemplo, se estivermos a trabalhar com sons, também podemos querer utilizar CNN para procurar padrões específicos num sinal de áudio — nesse caso, os filtros seriam unidimensionais (e esta CNN seria denominada CNN 1D). Além disso, por vezes utiliza-se uma CNN 3D para extrair características num espaço multidimensional, como determinados eventos que ocorrem num vídeo — uma CNN pode captar certos padrões de alteração das características ao longo do tempo. Faça uma revisão e um estudo autónomo sobre outras tarefas que podem ser realizadas com CNN.

## [Trabalho](lab/README.md)

Neste laboratório, terá de classificar diferentes raças de gatos e cães. Estas imagens são mais complexas do que o conjunto de dados MNIST e têm dimensões superiores, além de haver mais de 10 classes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->