# Redes pré-treinadas e aprendizagem por transferência

O treino de CNN pode demorar muito tempo e requer uma grande quantidade de dados. No entanto, grande parte do tempo é dedicada a aprender os melhores filtros de baixo nível que uma rede pode utilizar para extrair padrões das imagens. Surge uma pergunta natural: podemos utilizar uma rede neuronal treinada com um conjunto de dados e adaptá-la para classificar imagens diferentes, sem ter de realizar um processo de treino completo?

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Esta abordagem chama-se **aprendizagem por transferência**, porque transferimos algum conhecimento de um modelo de rede neuronal para outro. Na aprendizagem por transferência, começamos normalmente com um modelo pré-treinado, treinado com um conjunto de dados de imagens de grandes dimensões, como o **ImageNet**. Estes modelos já conseguem extrair várias características de imagens genéricas com bons resultados e, em muitos casos, basta criar um classificador sobre essas características extraídas para obter um bom resultado.

> ✅ A aprendizagem por transferência é um termo que também se encontra noutras áreas académicas, como a Educação. Refere-se ao processo de aproveitar conhecimentos de um domínio e aplicá-los noutro.

## Modelos pré-treinados como extratores de características

As redes convolucionais de que falámos na secção anterior continham várias camadas, cada uma das quais se destina a extrair determinadas características da imagem, começando por combinações de píxeis de baixo nível (como linhas horizontais/linhas verticais ou traços), até combinações de características de nível superior, correspondentes a elementos como um olho ou uma chama. Se treinarmos uma CNN com um conjunto de dados suficientemente grande de imagens genéricas e diversificadas, a rede deverá aprender a extrair essas características comuns.

Tanto o Keras como o PyTorch incluem funções que permitem carregar facilmente os pesos de redes neuronais pré-treinadas para algumas arquiteturas comuns, a maioria das quais foi treinada com imagens do ImageNet. As mais utilizadas são descritas na página [Arquiteturas de CNN](../07-ConvNets/CNN_Architectures.md) da aula anterior. Em particular, poderá querer considerar a utilização de uma das seguintes:

* **VGG-16/VGG-19** são modelos relativamente simples que continuam a proporcionar uma boa precisão, pelo que são uma boa primeira opção para perceber como funciona a aprendizagem por transferência. No entanto, são grandes (os pesos do VGG-16 ocupam cerca de 500 MB), por isso, em projetos reais, os modelos mais recentes, como o ResNet, proporcionam muitas vezes uma precisão superior para o mesmo tamanho.
* **ResNet** é uma família de modelos proposta pela Microsoft Research em 2015. Tem mais camadas do que o VGG, mas, geralmente, é mais precisa e requer menos parâmetros.
* **MobileNet** é uma família de modelos de tamanho reduzido, adequada para dispositivos móveis. Utilize-os se tiver recursos limitados e puder prescindir de um pouco de precisão.

Eis algumas características extraídas de uma imagem de um gato pela rede VGG-16:

![Características extraídas pelo VGG-16](../../../../../translated_images/pt-PT/features.6291f9c7ba3a0b95.webp)

## Conjunto de dados de gatos e cães

Neste exemplo, vamos utilizar um conjunto de dados de [gatos e cães](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), muito semelhante a um cenário real de classificação de imagens.

## ✍️ Exercício: aprendizagem por transferência

Vejamos a aprendizagem por transferência em ação nos notebooks correspondentes:

* [Aprendizagem por transferência - PyTorch](TransferLearningPyTorch.ipynb)
* [Aprendizagem por transferência - TensorFlow](TransferLearningTF.ipynb)

## Visualizar um gato adversarial

Uma rede neuronal pré-treinada contém diferentes padrões no seu *cérebro*, incluindo conceitos de **gato ideal** (bem como de cão ideal, zebra ideal, etc.). Seria interessante, de alguma forma, **visualizar esta imagem**. No entanto, não é simples, porque os padrões estão distribuídos por todos os pesos da rede e também organizados numa estrutura hierárquica.

Uma abordagem possível é começar com uma imagem aleatória e, em seguida, tentar utilizar a técnica de **otimização por descida do gradiente** para ajustar essa imagem de modo a que a rede comece a pensar que é um gato. 

![Ciclo de otimização da imagem](../../../../../translated_images/pt-PT/ideal-cat-loop.999fbb8ff306e044.webp)

No entanto, se fizermos isso, obteremos algo muito semelhante a ruído aleatório. Isto acontece porque *há muitas formas de fazer a rede pensar que a imagem de entrada é um gato*, incluindo algumas que não fazem sentido visualmente. Embora essas imagens contenham muitos padrões típicos de um gato, nada as obriga a serem visualmente distintas.

Para melhorar o resultado, podemos acrescentar outro termo à função de perda, chamado **perda de variação**. É uma métrica que indica o grau de semelhança entre píxeis vizinhos da imagem. Minimizar a perda de variação torna a imagem mais suave e elimina o ruído, revelando assim padrões visualmente mais apelativos. Eis um exemplo de imagens «ideais» deste tipo, classificadas como gato e zebra com elevada probabilidade:

![Gato ideal](../../../../../translated_images/pt-PT/ideal-cat.203dd4597643d6b0.webp) | ![Zebra ideal](../../../../../translated_images/pt-PT/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Gato ideal* | *Zebra ideal*

Uma abordagem semelhante pode ser utilizada para realizar os chamados **ataques adversariais** a uma rede neuronal. Suponhamos que queremos enganar uma rede neuronal e fazer com que um cão pareça um gato. Se pegarmos numa imagem de um cão, que a rede reconhece como sendo de um cão, podemos alterá-la ligeiramente, utilizando a otimização por descida do gradiente, até que a rede comece a classificá-la como a imagem de um gato:

![Imagem de um cão](../../../../../translated_images/pt-PT/original-dog.8f68a67d2fe0911f.webp) | ![Imagem de um cão classificado como gato](../../../../../translated_images/pt-PT/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Imagem original de um cão* | *Imagem de um cão classificado como gato*

Consulte o código para reproduzir os resultados acima no seguinte notebook:

* [Gato ideal e gato adversarial - TensorFlow](AdversarialCat_TF.ipynb)
## Conclusão

Com a aprendizagem por transferência, pode criar rapidamente um classificador para uma tarefa de classificação de objetos personalizada e obter uma elevada precisão. Como se pode ver, as tarefas mais complexas que estamos agora a resolver requerem maior capacidade computacional e não podem ser facilmente resolvidas no CPU. Na unidade seguinte, vamos tentar utilizar uma implementação mais leve para treinar o mesmo modelo com menos recursos computacionais, obtendo uma precisão apenas ligeiramente inferior.

## 🚀 Desafio

Nos notebooks que acompanham esta unidade, há notas no final sobre como a transferência de conhecimento funciona melhor com dados de treino algo semelhantes (um novo tipo de animal, por exemplo). Faça algumas experiências com tipos de imagens completamente novos para ver até que ponto os seus modelos de transferência de conhecimento têm bons ou maus resultados.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Revisão e estudo autónomo

Leia [TrainingTricks.md](TrainingTricks.md) para aprofundar os seus conhecimentos sobre outras formas de treinar os seus modelos.

## [Trabalho prático](lab/README.md)

Neste laboratório, vamos utilizar o conjunto de dados real [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) de animais de estimação, com 37 raças de gatos e cães, e criar um classificador com aprendizagem por transferência.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->