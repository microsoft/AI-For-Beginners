# Autoencoders

Ao treinar CNNs, um dos problemas é precisarmos de muitos dados rotulados. No caso da classificação de imagens, temos de separar as imagens em diferentes classes, o que exige trabalho manual.

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/17)

No entanto, podemos querer utilizar dados (não rotulados) para treinar extratores de características de CNN, uma abordagem designada por **aprendizagem auto-supervisionada**. Em vez de rótulos, utilizaremos as imagens de treino tanto como entrada como saída da rede. A ideia principal de um **autoencoder** é termos uma **rede codificadora** que converte a imagem de entrada num **espaço latente** (normalmente, apenas um vetor de dimensão mais reduzida), e depois a **rede descodificadora**, cujo objetivo é reconstruir a imagem original.

> ✅ Um [autoencoder](https://wikipedia.org/wiki/Autoencoder) é «um tipo de rede neuronal artificial utilizado para aprender codificações eficientes de dados não rotulados».

Como treinamos um autoencoder para captar o máximo possível da informação da imagem original e reconstruí-la com precisão, a rede tenta encontrar a melhor **representação** das imagens de entrada para captar o seu significado.

![Diagrama de um autoencoder](../../../../../translated_images/pt-PT/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Imagem do [blogue da Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Cenários de utilização dos autoencoders

Embora reconstruir as imagens originais não pareça, por si só, útil, há alguns cenários em que os autoencoders são particularmente úteis:

* **Reduzir a dimensão das imagens para visualização** ou **treinar representações de imagens**. Normalmente, os autoencoders dão melhores resultados do que o PCA, porque têm em conta a natureza espacial das imagens e as características hierárquicas.
* **Remoção de ruído**, ou seja, remover o ruído da imagem. Como o ruído contém muita informação inútil, o autoencoder não consegue ajustá-lo por completo a um espaço latente relativamente pequeno e, por isso, capta apenas a parte importante da imagem. Ao treinar modelos de remoção de ruído, começamos com imagens originais e utilizamos imagens com ruído adicionado artificialmente como entrada do autoencoder.
* **Super-resolução**, aumentar a resolução da imagem. Começamos com imagens de alta resolução e utilizamos a imagem de resolução inferior como entrada do autoencoder.
* **Modelos generativos**. Depois de treinarmos o autoencoder, podemos utilizar a parte descodificadora para criar novos objetos a partir de vetores latentes aleatórios.

## Autoencoders variacionais (VAE)

Os autoencoders tradicionais reduzem de alguma forma a dimensão dos dados de entrada, identificando as características importantes das imagens de entrada. No entanto, muitas vezes, os vetores latentes não fazem muito sentido. Por outras palavras, tomando como exemplo o conjunto de dados MNIST, não é fácil perceber que algarismos correspondem a diferentes vetores latentes, porque vetores latentes próximos não correspondem necessariamente aos mesmos algarismos.

Por outro lado, para treinar *generativos* é melhor compreender o espaço latente. Esta ideia conduz-nos ao **autoencoder variacional** (VAE).

O VAE é o autoencoder que aprende a prever uma *distribuição estatística* dos parâmetros latentes, a chamada **distribuição latente**. Por exemplo, podemos querer que os vetores latentes tenham uma distribuição normal com uma média z<sub>média</sub> e um desvio-padrão z<sub>sigma</sub> ((a média e o desvio-padrão são ambos vetores de dimensão d). O codificador do VAE aprende a prever esses parâmetros e, depois, o descodificador utiliza um vetor aleatório dessa distribuição para reconstruir o objeto.

Em resumo:

 * A partir do vetor de entrada, prevemos `z_mean` e `z_log_sigma` (em vez de prevermos o próprio desvio-padrão, prevemos o seu logaritmo)
 * Amostramos um vetor `sample` da distribuição N(z<sub>média</sub>,exp(z<sub>log\_sigma</sub>))
 * O descodificador tenta descodificar a imagem original utilizando `sample` como vetor de entrada

 <img src="../../../../../translated_images/pt-PT/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Imagem de [esta publicação do blogue](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) de Isaak Dykeman

Os autoencoders variacionais utilizam uma função de perda complexa, composta por duas partes:

* **Perda de reconstrução** é a função de perda que indica o quão próxima está uma imagem reconstruída do objetivo (pode ser o erro quadrático médio, ou MSE). É a mesma função de perda que nos autoencoders normais.
* **Perda KL**, que garante que as distribuições das variáveis latentes se mantêm próximas de uma distribuição normal. Baseia-se na noção de [divergência de Kullback-Leibler](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) — uma métrica para estimar o grau de semelhança entre duas distribuições estatísticas.

Uma vantagem importante dos VAE é permitirem gerar novas imagens com relativa facilidade, porque sabemos de que distribuição devemos amostrar os vetores latentes. Por exemplo, se treinarmos um VAE com um vetor latente 2D no MNIST, podemos depois variar as componentes do vetor latente para obter diferentes algarismos:

<img alt="vaemnist" src="../../../../../translated_images/pt-PT/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

Repare como as imagens se fundem à medida que começamos a obter vetores latentes de diferentes regiões do espaço dos parâmetros latentes. Também podemos visualizar este espaço em 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/pt-PT/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Imagem de [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Exercícios: autoencoders

Saiba mais sobre autoencoders nestes notebooks relacionados:

* [Autoencoders em TensorFlow](AutoencodersTF.ipynb)
* [Autoencoders em PyTorch](AutoEncodersPyTorch.ipynb)

A secção sobre VAE do notebook de TensorFlow utiliza APIs legadas em modo de grafo e não é compatível com o Keras 3. Para uma implementação atual, utilize o [exemplo de VAE do Keras](https://keras.io/examples/generative/vae/).

## Propriedades dos autoencoders

* **Específicos dos dados** — só funcionam bem com o tipo de imagens com que foram treinados. Por exemplo, se treinarmos uma rede de super-resolução com flores, não funcionará bem com retratos. Isto deve-se ao facto de a rede poder gerar uma imagem de maior resolução recorrendo a pormenores subtis das características aprendidas a partir do conjunto de dados de treino.
* **Com perdas** — a imagem reconstruída não é igual à imagem original. A natureza da perda é definida pela *função de perda* utilizada durante o treino
* Funcionam com **dados não rotulados**

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Conclusão

Nesta lição, aprendeu sobre os vários tipos de autoencoders disponíveis para quem trabalha na área da IA. Aprendeu a construí-los e a utilizá-los para reconstruir imagens. Aprendeu também sobre o VAE e a forma de o utilizar para gerar novas imagens.

## 🚀 Desafio

Nesta lição, aprendeu a utilizar autoencoders com imagens. Mas também podem ser utilizados com música! Consulte o projeto Magenta [MusicVAE](https://magenta.tensorflow.org/music-vae) , que utiliza autoencoders para aprender a reconstruir música. Faça algumas [experiências](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) com esta biblioteca para ver o que consegue criar.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Revisão e estudo autónomo

Para referência, leia mais sobre autoencoders nestes recursos:

* [Construir autoencoders em Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Publicação no blogue NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Autoencoders variacionais explicados](https://kvfrans.com/variational-autoencoders-explained/)
* [Autoencoders variacionais condicionais](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Trabalho

No final de [este notebook que utiliza TensorFlow](AutoencodersTF.ipynb), encontrará uma «tarefa» — utilize-a como trabalho.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->