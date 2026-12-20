# Redes neuronais convolucionais

Já vimos que as redes neuronais são bastante boas a lidar com imagens e que até um perceptrão de uma camada consegue reconhecer dígitos manuscritos do conjunto de dados MNIST com uma precisão razoável. No entanto, o conjunto de dados MNIST é muito específico e todos os dígitos estão centrados na imagem, o que torna a tarefa mais simples.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Na vida real, queremos conseguir reconhecer objetos numa imagem independentemente da sua localização exata. A visão por computador é diferente da classificação genérica, porque, quando tentamos encontrar um determinado objeto na imagem, percorremos a imagem à procura de certos **padrões** e das respetivas combinações. Por exemplo, ao procurar um gato, podemos começar por procurar linhas horizontais, que podem formar bigodes, e depois uma determinada combinação de bigodes pode indicar-nos que se trata realmente da imagem de um gato. A posição relativa e a presença de determinados padrões são importantes, não a sua posição exata na imagem.

Para extrair padrões, vamos recorrer à noção de **filtros convolucionais**. Como sabem, uma imagem é representada por uma matriz 2D ou por um tensor 3D com profundidade de cor. Aplicar um filtro significa que tomamos uma pequena matriz correspondente ao **núcleo do filtro** e, para cada píxel da imagem original, calculamos a média ponderada dos pontos vizinhos. Podemos imaginar isto como uma pequena janela que desliza por toda a imagem e calcula a média de todos os píxeis de acordo com os pesos da matriz do núcleo do filtro.

![Filtro de arestas verticais](../../../../../translated_images/pt-PT/filter-vert.b7148390ca0bc356.webp) | ![Filtro de arestas horizontais](../../../../../translated_images/pt-PT/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Imagem de Dmitry Soshnikov

Por exemplo, se aplicarmos filtros de 3x3 para arestas verticais e horizontais aos dígitos MNIST, podemos obter realces ((por exemplo, valores elevados)) nas zonas onde existem arestas verticais e horizontais na imagem original. Assim, estes dois filtros podem ser usados para «procurar» arestas. De forma semelhante, podemos conceber diferentes filtros para procurar outros padrões de baixo nível:

<img src="../../../../../translated_images/pt-PT/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Imagem de [Banco de filtros Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

No entanto, embora possamos conceber manualmente filtros para extrair determinados padrões, também podemos conceber a rede de modo a que aprenda os padrões automaticamente. Esta é uma das principais ideias subjacentes às CNN.

## Ideias principais subjacentes às CNN

O funcionamento das CNN baseia-se nas seguintes ideias importantes:

* Os filtros convolucionais conseguem extrair padrões
* Podemos conceber a rede de modo a que os filtros sejam treinados automaticamente
* Podemos usar a mesma abordagem para encontrar padrões em características de alto nível, não apenas na imagem original. Assim, a extração de características das CNN funciona segundo uma hierarquia de características, começando por combinações de píxeis de baixo nível e avançando até combinações de partes da imagem de nível mais elevado.

![Extração hierárquica de características](../../../../../translated_images/pt-PT/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Imagem de [um artigo de Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), com base na [investigação dos autores](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Exercícios: Redes neuronais convolucionais

Vamos continuar a explorar o funcionamento das redes neuronais convolucionais e a forma como podemos obter filtros treináveis, trabalhando nos respetivos notebooks:

* [Redes neuronais convolucionais - PyTorch](ConvNetsPyTorch.ipynb)
* [Redes neuronais convolucionais - TensorFlow](ConvNetsTF.ipynb)

## Arquitetura em pirâmide

A maioria das CNN usadas para o processamento de imagens segue uma arquitetura denominada arquitetura em pirâmide. A primeira camada convolucional aplicada às imagens originais tem normalmente um número relativamente reduzido de filtros (8-16), que correspondem a diferentes combinações de píxeis, como linhas horizontais/e verticais dos traços. No nível seguinte, reduzimos a dimensão espacial da rede e aumentamos o número de filtros, o que corresponde a um maior número de combinações possíveis de características simples. A cada camada, à medida que avançamos para o classificador final, as dimensões espaciais da imagem diminuem e o número de filtros aumenta.

Como exemplo, vejamos a arquitetura da VGG-16, uma rede que alcançou uma precisão de 92,7% na classificação top-5 do ImageNet em 2014:

![Camadas do ImageNet](../../../../../translated_images/pt-PT/vgg-16-arch1.d901a5583b3a51ba.webp)

![Pirâmide do ImageNet](../../../../../translated_images/pt-PT/vgg-16-arch.64ff2137f50dd49f.webp)

> Imagem do [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Arquiteturas CNN mais conhecidas

[Continue a explorar as arquiteturas CNN mais conhecidas](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->