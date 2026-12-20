# Redes Adversariais Generativas

Na secção anterior, aprendemos sobre **modelos generativos**: modelos que podem gerar novas imagens semelhantes às do conjunto de dados de treino. O VAE foi um bom exemplo de modelo generativo.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/19)

No entanto, se tentarmos gerar algo realmente significativo, como uma pintura com uma resolução razoável, usando um VAE, veremos que o treino não converge bem. Para este caso de utilização, devemos aprender sobre outra arquitetura especificamente concebida para modelos generativos — **Redes Adversariais Generativas**, ou GAN.

A ideia principal de uma GAN é ter duas redes neuronais que serão treinadas uma contra a outra:

<img src="../../../../../translated_images/pt-PT/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Um pouco de vocabulário:
> * **Gerador** é uma rede que recebe um vetor aleatório e produz uma imagem como resultado
> * **Discriminador** é uma rede que recebe uma imagem e deve indicar se é uma imagem real (do conjunto de dados de treino), ou se foi gerada por um gerador. É essencialmente um classificador de imagens.

### Discriminador

A arquitetura do discriminador não difere da de uma rede normal de classificação de imagens. No caso mais simples, pode ser um classificador totalmente ligado, mas o mais provável é ser uma [rede convolucional](../07-ConvNets/README.md).

> ✅ Uma GAN baseada em redes convolucionais chama-se [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Um discriminador CNN é constituído pelas seguintes camadas: várias convoluções + pooling (com uma dimensão espacial decrescente) e uma ou mais camadas totalmente ligadas para obter um «vetor de características» e um classificador binário final.

> ✅ Neste contexto, «pooling» é uma técnica que reduz o tamanho da imagem. «As camadas de pooling reduzem as dimensões dos dados ao combinar as saídas de grupos de neurónios numa camada num único neurónio na camada seguinte.» - [fonte](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Gerador

Um gerador é um pouco mais complexo. Pode considerá-lo como um discriminador invertido. Começando por um vetor latente (em vez de um vetor de características), tem uma camada totalmente ligada para o converter no tamanho necessário/e forma, seguida de desconvoluções + aumento de escala. Isto é semelhante à parte do *descodificador* do [autoencoder](../09-Autoencoders/README.md).

> ✅ Como a camada de convolução é implementada como um filtro linear que percorre a imagem, a desconvolução é essencialmente semelhante à convolução e pode ser implementada usando a mesma lógica de camada.

<img src="../../../../../translated_images/pt-PT/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

### Treinar a GAN

As GAN são chamadas **adversariais** porque existe uma competição constante entre o gerador e o discriminador. Durante esta competição, tanto o gerador como o discriminador melhoram, pelo que a rede aprende a produzir imagens cada vez melhores.

O treino ocorre em duas fases:

* **Treino do discriminador**. Esta tarefa é bastante simples: geramos um lote de imagens com o gerador, atribuindo-lhes o rótulo 0, que representa uma imagem falsa, e obtemos um lote de imagens do conjunto de dados de entrada (com o rótulo 1, imagem real). Obtemos uma *perda do discriminador*, e efetuamos a retropropagação.
* **Treino do gerador**. Isto é um pouco mais complexo, porque não conhecemos diretamente a saída esperada do gerador. Pegamos em toda a rede GAN, constituída por um gerador seguido de um discriminador, alimentamo-la com alguns vetores aleatórios e esperamos que o resultado seja 1 (correspondente a imagens reais). Em seguida, congelamos os parâmetros do discriminador (não queremos que seja treinado nesta fase)e efetuamos a retropropagação.

Durante este processo, as perdas do gerador e do discriminador não diminuem significativamente. Na situação ideal, devem oscilar, correspondendo à melhoria do desempenho de ambas as redes.

## ✍️ Exercícios: GAN

* [Notebook GAN no TensorFlow/Keras](GANTF.ipynb)
* [Notebook GAN no PyTorch](GANPyTorch.ipynb)

### Problemas no treino de GAN

As GAN são conhecidas por serem especialmente difíceis de treinar. Eis alguns problemas:

* **Colapso de modos**. O gerador produz uma variedade reduzida de imagens que conseguem enganar o discriminador, em vez de captar a diversidade dos dados de treino.
* **Sensibilidade aos hiperparâmetros**. É frequente observar que uma GAN não converge de todo e, em seguida, uma redução súbita da taxa de aprendizagem leva à convergência.
* Manter um **equilíbrio** entre o gerador e o discriminador. Em muitos casos, a perda do discriminador pode chegar rapidamente a zero, impedindo o gerador de continuar a ser treinado. Para ultrapassar esta situação, podemos tentar definir taxas de aprendizagem diferentes para o gerador e o discriminador, ou ignorar o treino do discriminador se a perda já for demasiado baixa.
* Treino para **alta resolução**. Refletindo o mesmo problema dos autoencoders, este problema é desencadeado porque a reconstrução de demasiadas camadas da rede convolucional provoca artefactos. Este problema é normalmente resolvido com o chamado **crescimento progressivo**, em que primeiro se treinam algumas camadas com imagens de baixa resolução e, depois, as camadas são «desbloqueadas» ou adicionadas. Outra solução seria adicionar ligações extra entre camadas e treinar várias resoluções em simultâneo — consulte este [artigo sobre Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) para mais detalhes.

## Transferência de estilo

As GAN são uma excelente forma de gerar imagens artísticas. Outra técnica interessante é a chamada **transferência de estilo**, que utiliza uma **imagem de conteúdo**, e a redesenha num estilo diferente, aplicando filtros de uma **imagem de estilo**. 

O funcionamento é o seguinte:
* Começamos com uma imagem de ruído aleatório (ou com uma imagem de conteúdo, mas, para facilitar a compreensão, é mais fácil começar com ruído aleatório)
* O nosso objetivo é criar uma imagem que seja semelhante tanto à imagem de conteúdo como à imagem de estilo. Isto seria determinado por duas funções de perda:
   - **Perda de conteúdo** é calculada com base nas características extraídas pela CNN em determinadas camadas da imagem atual e da imagem de conteúdo
   - **Perda de estilo** é calculada entre a imagem atual e a imagem de estilo de uma forma engenhosa, usando matrizes de Gram (mais detalhes no [notebook de exemplo](StyleTransfer.ipynb))
* Para tornar a imagem mais suave e remover o ruído, também introduzimos a **Perda de variação**, que calcula a distância média entre píxeis adjacentes
* O ciclo principal de otimização ajusta a imagem atual usando descida do gradiente (ou algum outro algoritmo de otimização) para minimizar a perda total, que é uma soma ponderada das três perdas. 

## ✍️ Exemplo: [Transferência de estilo](StyleTransfer.ipynb)

## Uma abordagem moderna: modelos de imagens alojados

Atualmente, muitos geradores e editores de imagens são baseados em modelos de difusão em vez de GAN. Um modelo de difusão começa com ruído aleatório e remove-o passo a passo, orientado por um comando de texto. Se quiser experimentar um modelo alojado deste tipo, o [laboratório de modelos de imagem MAI](../X1-MAIVision/README.md) opcional mostra como gerar e editar imagens. Requer uma conta Azure, tem um custo por imagem e foi testado em direto num modelo em 2026-12-11. Não substitui esta lição: aqui aprende como um gerador e um discriminador são treinados um contra o outro.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Conclusão

Nesta lição, aprendeu sobre GAN e como treiná-las. Também aprendeu sobre os desafios específicos que este tipo de rede neuronal pode enfrentar e algumas estratégias para os ultrapassar.

## 🚀 Desafio

Percorra o [notebook de Transferência de estilo](StyleTransfer.ipynb) usando as suas próprias imagens.

## Revisão e estudo autónomo

Para referência, leia mais sobre GAN nestes recursos:

* Marco Pasini, [10 lições que aprendi ao treinar GAN durante um ano](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), uma *de facto* arquitetura GAN a considerar
* [Criar arte generativa com GAN no Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Trabalho

Volte a consultar um dos dois notebooks associados a esta lição e volte a treinar a GAN com as suas próprias imagens. O que consegue criar?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->