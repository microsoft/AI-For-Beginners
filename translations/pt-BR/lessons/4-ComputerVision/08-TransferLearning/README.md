# Redes pré-treinadas e aprendizado por transferência

Treinar CNNs pode levar muito tempo, e essa tarefa exige muitos dados. No entanto, boa parte do tempo é dedicada a aprender os melhores filtros de baixo nível que uma rede pode usar para extrair padrões de imagens. Surge uma pergunta natural: podemos usar uma rede neural treinada em um conjunto de dados e adaptá-la para classificar imagens diferentes, sem precisar realizar um processo completo de treinamento?

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Essa abordagem é chamada de **aprendizado por transferência**, porque transferimos parte do conhecimento de um modelo de rede neural para outro. No aprendizado por transferência, geralmente começamos com um modelo pré-treinado, que foi treinado em um grande conjunto de dados de imagens, como o **ImageNet**. Esses modelos já conseguem extrair diferentes características de imagens genéricas com bons resultados e, em muitos casos, basta construir um classificador sobre as características extraídas para obter um bom resultado.

> ✅ Aprendizado por transferência é um termo encontrado em outras áreas acadêmicas, como a Educação. Ele se refere ao processo de obter conhecimento de um domínio e aplicá-lo a outro.

## Modelos pré-treinados como extratores de características

As redes convolucionais sobre as quais falamos na seção anterior continham várias camadas, cada uma delas destinada a extrair algumas características da imagem, começando por combinações de pixels de baixo nível (como uma linha horizontal/linha vertical ou traço), até combinações de características de nível mais alto, correspondentes a coisas como um olho ou uma chama. Se treinarmos uma CNN com um conjunto de dados suficientemente grande de imagens genéricas e diversificadas, a rede deverá aprender a extrair essas características comuns.

Tanto o Keras quanto o PyTorch têm funções para carregar facilmente pesos pré-treinados de algumas arquiteturas comuns, a maioria delas treinada com imagens do ImageNet. As mais usadas são descritas na página [Arquiteturas de CNN](../07-ConvNets/CNN_Architectures.md) da aula anterior. Em particular, você pode considerar o uso de uma das seguintes:

* **VGG-16/VGG-19** são modelos relativamente simples que ainda oferecem boa precisão, por isso são uma boa primeira opção para ver como funciona o aprendizado por transferência. No entanto, são grandes (os pesos da VGG-16 têm cerca de 500 MB), portanto, em projetos reais, muitas vezes você obterá maior precisão para o mesmo tamanho com modelos mais recentes, como o ResNet.
* **ResNet** é uma família de modelos proposta pela Microsoft Research em 2015. Eles têm mais camadas do que a VGG, mas geralmente são mais precisos e precisam de menos parâmetros.
* **MobileNet** é uma família de modelos de tamanho reduzido, adequada para dispositivos móveis. Use-os se seus recursos forem limitados e você puder abrir mão de um pouco de precisão.

Veja alguns exemplos de características extraídas de uma imagem de gato pela rede VGG-16:

![Características extraídas pela VGG-16](../../../../../translated_images/pt-BR/features.6291f9c7ba3a0b95.webp)

## Conjunto de dados de gatos e cães

Neste exemplo, usaremos um conjunto de dados de [Gatos e cães](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), que se aproxima bastante de um cenário real de classificação de imagens.

## ✍️ Exercício: aprendizado por transferência

Vamos ver o aprendizado por transferência em ação nos notebooks correspondentes:

* [Aprendizado por transferência - PyTorch](TransferLearningPyTorch.ipynb)
* [Aprendizado por transferência - TensorFlow](TransferLearningTF.ipynb)

## Visualizando o gato adversarial

Uma rede neural pré-treinada contém diferentes padrões dentro de seu *cérebro*, incluindo conceitos de **gato ideal** (assim como de cão ideal, zebra ideal etc.). Seria interessante de alguma forma **visualizar essa imagem**. No entanto, isso não é simples, porque os padrões estão espalhados pelos pesos da rede e também organizados em uma estrutura hierárquica.

Uma abordagem possível é começar com uma imagem aleatória e, em seguida, tentar usar a técnica de **otimização por descida do gradiente** para ajustar essa imagem de modo que a rede comece a pensar que ela é um gato. 

![Ciclo de otimização da imagem](../../../../../translated_images/pt-BR/ideal-cat-loop.999fbb8ff306e044.webp)

No entanto, se fizermos isso, obteremos algo muito parecido com ruído aleatório. Isso acontece porque *há muitas maneiras de fazer a rede pensar que a imagem de entrada é um gato*, inclusive algumas que não fazem sentido visualmente. Embora essas imagens contenham muitos padrões típicos de um gato, nada as restringe para que sejam visualmente distintas.

Para melhorar o resultado, podemos adicionar outro termo à função de perda, chamado **perda de variação**. Essa métrica indica o quanto os pixels vizinhos da imagem são semelhantes. Minimizar a perda de variação deixa a imagem mais suave e elimina o ruído, revelando padrões visualmente mais atraentes. Veja um exemplo dessas imagens "ideais", classificadas como gato e zebra com alta probabilidade:

![Gato ideal](../../../../../translated_images/pt-BR/ideal-cat.203dd4597643d6b0.webp) | ![Zebra ideal](../../../../../translated_images/pt-BR/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Gato ideal* | *Zebra ideal*

Uma abordagem semelhante pode ser usada para realizar os chamados **ataques adversariais** em uma rede neural. Suponha que queiramos enganar uma rede neural e fazer um cão parecer um gato. Se pegarmos a imagem de um cão, que a rede reconhece como sendo de um cão, podemos então modificá-la um pouco usando a otimização por descida do gradiente, até que a rede comece a classificá-la como um gato:

![Imagem de um cão](../../../../../translated_images/pt-BR/original-dog.8f68a67d2fe0911f.webp) | ![Imagem de um cão classificado como gato](../../../../../translated_images/pt-BR/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Imagem original de um cão* | *Imagem de um cão classificado como gato*

Veja o código para reproduzir os resultados acima no seguinte notebook:

* [Gato ideal e adversarial - TensorFlow](AdversarialCat_TF.ipynb)
## Conclusão

Com o aprendizado por transferência, você consegue montar rapidamente um classificador para uma tarefa personalizada de classificação de objetos e obter alta precisão. Você pode perceber que as tarefas mais complexas que estamos resolvendo agora exigem maior poder computacional e não podem ser resolvidas facilmente na CPU. Na próxima unidade, tentaremos usar uma implementação mais leve para treinar o mesmo modelo com menos recursos computacionais, o que resulta em uma precisão apenas um pouco menor.

## 🚀 Desafio

Nos notebooks correspondentes, há observações no final sobre como o aprendizado por transferência funciona melhor com dados de treinamento um tanto semelhantes (um novo tipo de animal, talvez). Faça alguns experimentos com tipos de imagens completamente novos para ver como seus modelos de aprendizado por transferência se comportam.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Revisão e estudo individual

Leia [TrainingTricks.md](TrainingTricks.md) para aprofundar seus conhecimentos sobre outras maneiras de treinar seus modelos.

## [Tarefa](lab/README.md)

Neste laboratório, usaremos o conjunto de dados real [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) de animais de estimação, com 37 raças de gatos e cães, e construiremos um classificador com aprendizado por transferência.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->