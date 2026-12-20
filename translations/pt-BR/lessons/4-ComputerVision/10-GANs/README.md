# Redes Adversariais Generativas

Na seção anterior, aprendemos sobre **modelos generativos**: modelos capazes de gerar novas imagens semelhantes às do conjunto de dados de treinamento. O VAE foi um bom exemplo de modelo generativo.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/19)

No entanto, se tentarmos gerar algo realmente significativo, como uma pintura em uma resolução razoável, com um VAE, veremos que o treinamento não converge bem. Para esse caso de uso, devemos aprender sobre outra arquitetura voltada especificamente para modelos generativos — **Redes Adversariais Generativas**, ou GANs.

A ideia principal de uma GAN é ter duas redes neurais treinadas uma contra a outra:

<img src="../../../../../translated_images/pt-BR/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Um pouco de vocabulário:
> * **Gerador** é uma rede que recebe um vetor aleatório e produz uma imagem como resultado
> * **Discriminador** é uma rede que recebe uma imagem e deve dizer se ela é uma imagem real (do conjunto de dados de treinamento)ou se foi gerada por um gerador. Essencialmente, é um classificador de imagens.

### Discriminador

A arquitetura do discriminador não difere da de uma rede comum de classificação de imagens. No caso mais simples, pode ser um classificador totalmente conectado, mas o mais provável é que seja uma [rede convolucional](../07-ConvNets/README.md).

> ✅ Uma GAN baseada em redes convolucionais é chamada de [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Um discriminador CNN consiste nas seguintes camadas: várias convoluções + operações de pooling (com tamanho espacial decrescente) e uma ou mais camadas totalmente conectadas para obter um "vetor de características" e um classificador binário final.

> ✅ Neste contexto, 'pooling' é uma técnica que reduz o tamanho da imagem. "As camadas de pooling reduzem as dimensões dos dados combinando as saídas de grupos de neurônios de uma camada em um único neurônio na camada seguinte." — [fonte](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Gerador

Um gerador é um pouco mais complicado. Você pode considerá-lo um discriminador invertido. Começando por um vetor latente (em vez de um vetor de características), ele tem uma camada totalmente conectada para convertê-lo no tamanho necessário/e formato, seguida por deconvoluções + ampliação. Isso é semelhante à parte do *decodificador* do [autoencoder](../09-Autoencoders/README.md).

> ✅ Como a camada convolucional é implementada como um filtro linear que percorre a imagem, a deconvolução é essencialmente semelhante à convolução e pode ser implementada usando a mesma lógica de camada.

<img src="../../../../../translated_images/pt-BR/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

### Treinamento da GAN

As GANs são chamadas de **adversariais** porque há uma competição constante entre o gerador e o discriminador. Durante essa competição, ambos melhoram e, assim, a rede aprende a produzir imagens cada vez melhores.

O treinamento ocorre em duas etapas:

* **Treinar o discriminador**. Essa tarefa é bastante simples: geramos um lote de imagens pelo gerador, atribuímos a elas o rótulo 0, que representa uma imagem falsa, e pegamos um lote de imagens do conjunto de dados de entrada (com o rótulo 1, que representa uma imagem real). Obtemos uma *perda do discriminador*, e realizamos a retropropagação.
* **Treinar o gerador**. Isso é um pouco mais complicado, porque não sabemos diretamente qual é a saída esperada para o gerador. Pegamos a rede GAN inteira, composta por um gerador seguido de um discriminador, alimentamos-a com alguns vetores aleatórios e esperamos que o resultado seja 1 (correspondente a imagens reais). Em seguida, congelamos os parâmetros do discriminador (pois não queremos treiná-lo nesta etapa)e realizamos a retropropagação.

Durante esse processo, as perdas do gerador e do discriminador não diminuem significativamente. Na situação ideal, elas devem oscilar, refletindo a melhora no desempenho das duas redes.

## ✍️ Exercícios: GANs

* [Notebook de GAN no TensorFlow/Keras](GANTF.ipynb)
* [Notebook de GAN no PyTorch](GANPyTorch.ipynb)

### Problemas no treinamento de GANs

As GANs são conhecidas por serem especialmente difíceis de treinar. Veja alguns problemas:

* **Colapso de modos**. O gerador produz uma variedade limitada de imagens que conseguem enganar o discriminador, em vez de capturar a diversidade dos dados de treinamento.
* **Sensibilidade aos hiperparâmetros**. Muitas vezes, uma GAN não converge de jeito nenhum e, de repente, uma redução na taxa de aprendizado leva à convergência.
* Manter um **equilíbrio** entre o gerador e o discriminador. Em muitos casos, a perda do discriminador pode chegar a zero relativamente rápido, impedindo que o gerador continue sendo treinado. Para superar isso, podemos tentar definir taxas de aprendizado diferentes para o gerador e o discriminador ou pular o treinamento do discriminador se a perda já estiver muito baixa.
* Treinamento em **alta resolução**. Assim como no caso dos autoencoders, esse problema é causado pelo fato de que reconstruir muitas camadas de uma rede convolucional leva à formação de artefatos. Esse problema costuma ser resolvido com o chamado **crescimento progressivo**, em que primeiro algumas camadas são treinadas com imagens de baixa resolução e, depois, as camadas são "desbloqueadas" ou adicionadas. Outra solução seria adicionar conexões extras entre as camadas e treinar várias resoluções de uma só vez — veja este artigo sobre [GANs com gradientes em múltiplas escalas](https://arxiv.org/abs/1903.06048) para saber mais.

## Transferência de estilo

As GANs são uma ótima maneira de gerar imagens artísticas. Outra técnica interessante é a chamada **transferência de estilo**, que usa uma **imagem de conteúdo**, e a redesenha em um estilo diferente, aplicando filtros de uma **imagem de estilo**. 

O funcionamento é o seguinte:
* Começamos com uma imagem de ruído aleatório (ou com uma imagem de conteúdo, mas, para facilitar o entendimento, é mais simples começar com ruído aleatório)
* Nosso objetivo é criar uma imagem que se pareça tanto com a imagem de conteúdo quanto com a imagem de estilo. Isso seria determinado por duas funções de perda:
   - **Perda de conteúdo** é calculada com base nas características extraídas pela CNN em algumas camadas, tanto da imagem atual quanto da imagem de conteúdo
   - **Perda de estilo** é calculada entre a imagem atual e a imagem de estilo de uma maneira inteligente, usando matrizes de Gram (mais detalhes no [notebook de exemplo](StyleTransfer.ipynb))
* Para deixar a imagem mais suave e remover o ruído, também introduzimos a **perda de variação**, que calcula a distância média entre pixels vizinhos
* O principal ciclo de otimização ajusta a imagem atual usando descida do gradiente (ou algum outro algoritmo de otimização) para minimizar a perda total, que é uma soma ponderada das três perdas. 

## ✍️ Exemplo: [Transferência de estilo](StyleTransfer.ipynb)

## Uma abordagem moderna: modelos de imagem hospedados

Hoje, muitos geradores e editores de imagens são baseados em modelos de difusão, em vez de GANs. Um modelo de difusão começa com ruído aleatório e o remove passo a passo, seguindo as instruções de um prompt de texto. Se quiser experimentar um modelo desse tipo hospedado, o laboratório opcional [Laboratório de modelos de imagem MAI](../X1-MAIVision/README.md) mostra como gerar e editar imagens. Ele requer uma conta do Azure, custa dinheiro por imagem e foi testado ao vivo com um modelo em 2026-12-11. Ele não substitui esta lição: aqui você aprende como um gerador e um discriminador são treinados um contra o outro.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Conclusão

Nesta lição, você aprendeu sobre GANs e como treiná-las. Também aprendeu sobre os desafios específicos que esse tipo de rede neural pode enfrentar e algumas estratégias para superá-los.

## 🚀 Desafio

Faça o [notebook de transferência de estilo](StyleTransfer.ipynb) usando suas próprias imagens.

## Revisão e estudo individual

Para referência, leia mais sobre GANs nestes recursos:

* Marco Pasini, [10 lições que aprendi ao treinar GANs por um ano](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), uma arquitetura de GAN *de fato* a ser considerada
* [Criação de arte generativa usando GANs no Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Tarefa

Volte a um dos dois notebooks associados a esta lição e treine novamente a GAN com suas próprias imagens. O que você consegue criar?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->