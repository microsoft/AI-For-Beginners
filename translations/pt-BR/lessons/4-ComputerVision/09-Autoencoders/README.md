# Autoencoders

Ao treinar CNNs, um dos problemas é que precisamos de muitos dados rotulados. No caso da classificação de imagens, precisamos separá-las em diferentes classes, o que exige trabalho manual.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/17)

No entanto, talvez queiramos usar dados brutos (não rotulados) para treinar extratores de características de CNNs, o que é chamado de **aprendizado auto-supervisionado**. Em vez de rótulos, usaremos imagens de treinamento tanto como entrada quanto como saída da rede. A ideia principal do **autoencoder** é que teremos uma **rede codificadora** que converte a imagem de entrada em algum **espaço latente** (normalmente, apenas um vetor de tamanho menor), e então a **rede decodificadora**, terá como objetivo reconstruir a imagem original.

> ✅ Um [autoencoder](https://wikipedia.org/wiki/Autoencoder) é “um tipo de rede neural artificial usada para aprender codificações eficientes de dados não rotulados”.

Como treinamos um autoencoder para capturar o máximo possível de informações da imagem original e reconstruí-la com precisão, a rede tenta encontrar a melhor **representação vetorial** das imagens de entrada para capturar seu significado.

![Diagrama de um autoencoder](../../../../../translated_images/pt-BR/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Imagem do [blog da Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Cenários de uso de autoencoders

Embora reconstruir imagens originais não pareça útil por si só, há alguns cenários em que os autoencoders são especialmente úteis:

* **Reduzir a dimensão das imagens para visualização** ou **treinar embeddings de imagens**. Em geral, os autoencoders apresentam resultados melhores que o PCA, pois levam em conta a natureza espacial das imagens e as características hierárquicas.
* **Remoção de ruído**, ou seja, remoção de ruído da imagem. Como o ruído contém muitas informações inúteis, o autoencoder não consegue ajustar tudo isso a um espaço latente relativamente pequeno e, assim, captura apenas as partes importantes da imagem. Ao treinar modelos de remoção de ruído, começamos com imagens originais e usamos imagens com ruído adicionado artificialmente como entrada do autoencoder.
* **Super-resolução**, aumento da resolução da imagem. Começamos com imagens de alta resolução e usamos a imagem de resolução mais baixa como entrada do autoencoder.
* **Modelos generativos**. Depois de treinarmos o autoencoder, a parte decodificadora pode ser usada para criar novos objetos a partir de vetores latentes aleatórios.

## Autoencoders variacionais (VAE)

Os autoencoders tradicionais reduzem de alguma forma a dimensão dos dados de entrada, identificando as características importantes das imagens de entrada. No entanto, muitas vezes os vetores latentes não fazem muito sentido. Em outras palavras, usando o conjunto de dados MNIST como exemplo, não é fácil descobrir quais dígitos correspondem a diferentes vetores latentes, pois vetores latentes próximos não necessariamente correspondem aos mesmos dígitos.

Por outro lado, para treinar *modelos* generativos, é melhor ter alguma compreensão do espaço latente. Essa ideia nos leva ao **autoencoder variacional** (VAE).

O VAE é um autoencoder que aprende a prever a *distribuição estatística* dos parâmetros latentes, chamada de **distribuição latente**. Por exemplo, podemos querer que os vetores latentes tenham uma distribuição normal com alguma média z<sub>mean</sub> e desvio padrão z<sub>sigma</sub> (tanto a média quanto o desvio padrão são vetores de alguma dimensão d). O codificador do VAE aprende a prever esses parâmetros, e então o decodificador usa um vetor aleatório dessa distribuição para reconstruir o objeto.

Em resumo:

 * A partir do vetor de entrada, prevemos `z_mean` e `z_log_sigma` (em vez de prever o próprio desvio padrão, prevemos seu logaritmo)
 * Amostramos um vetor `sample` da distribuição N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * O decodificador tenta decodificar a imagem original usando `sample` como vetor de entrada

 <img src="../../../../../translated_images/pt-BR/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Imagem do [artigo do blog](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) de Isaak Dykeman

Os autoencoders variacionais usam uma função de perda complexa composta por duas partes:

* **Perda de reconstrução** é a função de perda que mostra o quanto uma imagem reconstruída se aproxima do alvo (pode ser o erro quadrático médio, ou MSE). É a mesma função de perda usada em autoencoders comuns.
* **Perda KL**, que garante que as distribuições das variáveis latentes permaneçam próximas da distribuição normal. Ela se baseia na noção de [divergência de Kullback-Leibler](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) — uma métrica para estimar a semelhança entre duas distribuições estatísticas.

Uma vantagem importante dos VAEs é que eles nos permitem gerar novas imagens com relativa facilidade, pois sabemos de qual distribuição amostrar os vetores latentes. Por exemplo, se treinarmos um VAE com um vetor latente 2D no MNIST, poderemos variar os componentes do vetor latente para obter dígitos diferentes:

<img alt="vaemnist" src="../../../../../translated_images/pt-BR/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

Observe como as imagens se misturam à medida que começamos a obter vetores latentes de diferentes partes do espaço dos parâmetros latentes. Também podemos visualizar esse espaço em 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/pt-BR/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Exercícios: autoencoders

Saiba mais sobre autoencoders nestes notebooks relacionados:

* [Autoencoders no TensorFlow](AutoencodersTF.ipynb)
* [Autoencoders no PyTorch](AutoEncodersPyTorch.ipynb)

A seção sobre VAE do notebook do TensorFlow usa APIs legadas do modo de grafo e não é compatível com o Keras 3. Para uma implementação atual, use o [exemplo de VAE do Keras](https://keras.io/examples/generative/vae/).

## Propriedades dos autoencoders

* **Específicos dos dados** — funcionam bem apenas com o tipo de imagens com que foram treinados. Por exemplo, se treinarmos uma rede de super-resolução com flores, ela não funcionará bem com retratos. Isso acontece porque a rede consegue gerar uma imagem de maior resolução usando detalhes finos das características aprendidas com o conjunto de dados de treinamento.
* **Com perda** — a imagem reconstruída não é igual à imagem original. A natureza da perda é definida pela *função de perda* usada durante o treinamento
* Funcionam com **dados não rotulados**

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Conclusão

Nesta aula, você aprendeu sobre os vários tipos de autoencoders disponíveis para cientistas de IA. Aprendeu a criá-los e a usá-los para reconstruir imagens. Também aprendeu sobre o VAE e como usá-lo para gerar novas imagens.

## 🚀 Desafio

Nesta aula, você aprendeu a usar autoencoders para imagens. Mas eles também podem ser usados para música! Confira o projeto Magenta [MusicVAE](https://magenta.tensorflow.org/music-vae) , que usa autoencoders para aprender a reconstruir músicas. Faça alguns [experimentos](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) com essa biblioteca para ver o que você consegue criar.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Revisão e estudo individual

Para consulta, saiba mais sobre autoencoders nestes recursos:

* [Como criar autoencoders no Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Artigo no blog NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Autoencoders variacionais explicados](https://kvfrans.com/variational-autoencoders-explained/)
* [Autoencoders variacionais condicionais](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Tarefa

No final de [deste notebook usando TensorFlow](AutoencodersTF.ipynb), você encontrará uma “tarefa” — use-a como sua atividade.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->