# Redes neurais convolucionais

Vimos anteriormente que as redes neurais são muito boas em lidar com imagens, e até mesmo um perceptron de uma camada consegue reconhecer dígitos manuscritos do conjunto de dados MNIST com uma precisão razoável. No entanto, o conjunto de dados MNIST é muito específico, e todos os dígitos estão centralizados na imagem, o que simplifica a tarefa.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Na vida real, queremos conseguir reconhecer objetos em uma imagem independentemente de sua localização exata. A visão computacional é diferente da classificação genérica, porque, quando tentamos encontrar um determinado objeto na imagem, percorremos a imagem procurando por alguns tipos específicos de **padrões** e suas combinações. Por exemplo, ao procurar um gato, podemos primeiro procurar linhas horizontais, que podem formar bigodes, e então uma determinada combinação de bigodes pode nos indicar que, na verdade, é uma imagem de um gato. A posição relativa e a presença de certos padrões são importantes, não sua posição exata na imagem.

Para extrair padrões, usaremos a noção de **filtros convolucionais**. Como você sabe, uma imagem é representada por uma matriz 2D ou um tensor 3D com profundidade de cor. Aplicar um filtro significa que pegamos uma relativamente pequena **matriz** de kernel do filtro e, para cada pixel da imagem original, calculamos a média ponderada com os pontos vizinhos. Podemos imaginar isso como uma pequena janela que desliza por toda a imagem e calcula a média de todos os pixels de acordo com os pesos da matriz do kernel do filtro.

![Filtro de borda vertical](../../../../../translated_images/pt-BR/filter-vert.b7148390ca0bc356.webp) | ![Filtro de borda horizontal](../../../../../translated_images/pt-BR/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Imagem de Dmitry Soshnikov

Por exemplo, se aplicarmos filtros de borda vertical e horizontal 3x3 aos dígitos do MNIST, podemos obter realces (por exemplo, valores altos) onde há bordas verticais e horizontais na imagem original. Assim, esses dois filtros podem ser usados para “procurar” bordas. Da mesma forma, podemos criar diferentes filtros para procurar outros padrões de baixo nível:

<img src="../../../../../translated_images/pt-BR/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Imagem do [banco de filtros de Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

No entanto, embora possamos criar filtros manualmente para extrair alguns padrões, também podemos projetar a rede de modo que ela aprenda os padrões automaticamente. Essa é uma das principais ideias por trás das CNNs.

## Principais ideias por trás das CNNs

O funcionamento das CNNs se baseia nas seguintes ideias importantes:

* Os filtros convolucionais podem extrair padrões
* Podemos projetar a rede de modo que os filtros sejam treinados automaticamente
* Podemos usar a mesma abordagem para encontrar padrões em características de alto nível, não apenas na imagem original. Assim, a extração de características por CNNs funciona em uma hierarquia de características, começando por combinações de pixels de baixo nível e avançando até combinações de partes da imagem de nível mais alto.

![Extração hierárquica de características](../../../../../translated_images/pt-BR/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Imagem de [um artigo de Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), com base em [sua pesquisa](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Exercícios: Redes neurais convolucionais

Vamos continuar explorando como as redes neurais convolucionais funcionam e como podemos criar filtros treináveis, trabalhando nos notebooks correspondentes:

* [Redes neurais convolucionais - PyTorch](ConvNetsPyTorch.ipynb)
* [Redes neurais convolucionais - TensorFlow](ConvNetsTF.ipynb)

## Arquitetura em pirâmide

A maioria das CNNs usadas para processamento de imagens segue a chamada arquitetura em pirâmide. A primeira camada convolucional aplicada às imagens originais normalmente tem um número relativamente pequeno de filtros (8-16), que correspondem a diferentes combinações de pixels, como linhas horizontais// verticais de traços. No nível seguinte, reduzimos a dimensão espacial da rede e aumentamos o número de filtros, o que corresponde a mais combinações possíveis de características simples. A cada camada, à medida que avançamos em direção ao classificador final, as dimensões espaciais da imagem diminuem e o número de filtros aumenta.

Como exemplo, vamos observar a arquitetura da VGG-16, uma rede que alcançou 92,7% de precisão na classificação top-5 do ImageNet em 2014:

![Camadas do ImageNet](../../../../../translated_images/pt-BR/vgg-16-arch1.d901a5583b3a51ba.webp)

![Pirâmide do ImageNet](../../../../../translated_images/pt-BR/vgg-16-arch.64ff2137f50dd49f.webp)

> Imagem de [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Arquiteturas de CNN mais conhecidas

[Continue seus estudos sobre as arquiteturas de CNN mais conhecidas](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->