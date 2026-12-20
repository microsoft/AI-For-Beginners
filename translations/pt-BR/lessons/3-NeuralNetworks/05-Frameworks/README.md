# Estruturas de redes neurais

Como já aprendemos, para treinar redes neurais com eficiência, precisamos fazer duas coisas:

* Operar em tensores, por exemplo, multiplicar, somar e calcular algumas funções, como sigmoid ou softmax
* Calcular gradientes de todas as expressões para realizar a otimização por descida do gradiente

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Embora a `numpy` biblioteca consiga fazer a primeira parte, precisamos de algum mecanismo para calcular gradientes. Em [nossa estrutura](../04-OwnFramework/OwnFramework.ipynb) que desenvolvemos na seção anterior, tivemos que programar manualmente todas as funções derivadas dentro do `backward` método, que faz a retropropagação. Idealmente, uma estrutura deve nos dar a possibilidade de calcular gradientes de *qualquer expressão* que possamos definir.

Outra coisa importante é poder realizar computações na GPU ou em outras unidades de computação especializadas, como [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). O treinamento de redes neurais profundas exige *muitas* computações, e poder paralelizá-las em GPUs é muito importante.

> ✅ Paralelizar **uma computação** é realizar partes independentes ao mesmo tempo, por exemplo, em muitas unidades de processamento dentro de uma GPU ou em vários dispositivos.

Duas estruturas de redes neurais amplamente utilizadas são [TensorFlow](https://www.tensorflow.org/) e [PyTorch](https://pytorch.org/). Ambas oferecem operações com tensores e diferenciação automática. [Keras](https://keras.io/keras_3/) oferece APIs de nível mais alto para criar e treinar modelos; o Keras 3 pode usar TensorFlow, PyTorch ou JAX como backend. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) oferece ferramentas de treinamento de nível mais alto para PyTorch.

API de baixo nível | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API de alto nível| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> O Keras 3 também pode ser executado com PyTorch ou JAX; portanto, esta tabela mostra a combinação mais comum, não a única.

**APIs de baixo nível** em ambas as estruturas permitem criar os chamados **grafos computacionais**. Esse grafo define como calcular a saída (geralmente a função de perda) com determinados parâmetros de entrada, e pode ser enviado para processamento na GPU, se ela estiver disponível. Há funções para diferenciar esse grafo computacional e calcular gradientes, que podem então ser usados para otimizar os parâmetros do modelo.

**APIs de alto nível** facilitam a criação e o treinamento de redes neurais. Um modelo simples pode ser uma sequência de camadas, enquanto modelos mais complexos podem ter ramificações ou camadas compartilhadas. O Keras oferece um `fit` método; outras bibliotecas podem organizar suas interfaces de treinamento de outra forma.

A API de alto nível permite criar redes neurais típicas com muita rapidez, sem se preocupar com muitos detalhes. Ao mesmo tempo, a API de baixo nível oferece muito mais controle sobre o processo de treinamento e, por isso, é bastante usada em pesquisas, quando se trabalha com novas arquiteturas de redes neurais.

Também é importante entender que você pode usar as duas APIs em conjunto. Por exemplo, pode desenvolver sua própria arquitetura de camadas de rede usando a API de baixo nível e, em seguida, usá-la na rede maior criada e treinada com a API de alto nível. Ou pode definir uma rede usando a API de alto nível como uma sequência de camadas e, então, usar seu próprio ciclo de treinamento de baixo nível para realizar a otimização. As duas APIs usam os mesmos conceitos básicos subjacentes e foram projetadas para funcionar bem em conjunto.

## Aprendizado

Neste curso, oferecemos a maior parte do conteúdo tanto para PyTorch quanto para TensorFlow. Você pode escolher sua estrutura preferida e estudar apenas os notebooks correspondentes. Se não tiver certeza de qual estrutura escolher, leia algumas discussões na internet sobre **PyTorch versus TensorFlow**. Você também pode conhecer as duas estruturas para entendê-las melhor.

Sempre que possível, usaremos APIs de alto nível para simplificar. No entanto, acreditamos que é importante entender como as redes neurais funcionam desde os fundamentos; por isso, no início, começaremos trabalhando com APIs de baixo nível e tensores. Mas, se você quiser avançar rapidamente e não quiser dedicar muito tempo ao aprendizado desses detalhes, pode ignorá-los e ir direto para os notebooks de APIs de alto nível.

## ✍️ Exercícios: estruturas

Continue seu aprendizado nos seguintes notebooks:

API de baixo nível | [Notebook de TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API de alto nível| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Depois de dominar as estruturas, vamos recapitular o conceito de sobreajuste.

# Sobreajuste

O sobreajuste é um conceito extremamente importante em aprendizado de máquina, e é muito importante compreendê-lo corretamente!

Considere o seguinte problema de aproximar 5 pontos (representados por `x` nos gráficos abaixo):

![linear](../../../../../translated_images/pt-BR/overfit1.f24b71c6f652e59e.webp) | ![sobreajuste](../../../../../translated_images/pt-BR/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Modelo linear, 2 parâmetros** | **Modelo não linear, 7 parâmetros**
Erro de treinamento = 5,3 | Erro de treinamento = 0
Erro de validação = 5,1 | Erro de validação = 20

* À esquerda, vemos uma boa aproximação por uma linha reta. Como o número de parâmetros é adequado, o modelo capta corretamente a lógica por trás da distribuição dos pontos.
* À direita, o modelo é poderoso demais. Como temos apenas 5 pontos e o modelo tem 7 parâmetros, ele pode se ajustar de modo a passar por todos os pontos, fazendo com que o erro de treinamento seja 0. No entanto, isso impede que o modelo compreenda o padrão correto por trás dos dados; assim, o erro de validação é muito alto.

É muito importante encontrar o equilíbrio certo entre a complexidade do modelo (número de parâmetros) e o número de amostras de treinamento.

## Por que ocorre o sobreajuste

  * Poucos dados de treinamento
  * Modelo poderoso demais
  * Muito ruído nos dados de entrada

## Como detectar o sobreajuste

Como você pode ver no gráfico acima, é possível detectar o sobreajuste quando o erro de treinamento é muito baixo e o erro de validação é alto. Normalmente, durante o treinamento, vemos os erros de treinamento e validação começarem a diminuir; em certo momento, o erro de validação pode parar de diminuir e começar a aumentar. Isso será um sinal de sobreajuste e indicará que provavelmente devemos parar o treinamento nesse ponto (ou pelo menos salvar uma cópia do modelo).

![sobreajuste](../../../../../translated_images/pt-BR/Overfitting.408ad91cd90b4371.webp)

## Como evitar o sobreajuste

Se perceber que está ocorrendo sobreajuste, você pode fazer uma das seguintes coisas:

 * Aumentar a quantidade de dados de treinamento
 * Diminuir a complexidade do modelo
 * Usar alguma [técnica de regularização](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), como [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), que veremos mais adiante.

## Sobreajuste e compromisso viés-variância

Na verdade, o sobreajuste é um caso de um problema mais geral da estatística chamado [compromisso viés-variância](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Se considerarmos as possíveis fontes de erro em nosso modelo, veremos dois tipos de erro:

* **Erros de viés** são causados pela incapacidade do nosso algoritmo de capturar corretamente a relação entre os dados de treinamento. Isso pode ocorrer porque nosso modelo não é poderoso o suficiente (**subajuste**).
* **Erros de variância**, são causados pelo modelo aproximar o ruído nos dados de entrada em vez de uma relação significativa (**sobreajuste**).

Em termos de viés e variância, um modelo com alta variância se ajusta ao ruído nos dados de treinamento; assim, o erro de treinamento pode continuar diminuindo enquanto o erro de validação começa a aumentar. **Parada antecipada** significa encerrar o treinamento quando o erro de validação deixa de melhorar. A regularização é outra maneira de reduzir o sobreajuste. Nenhuma das duas garante que o modelo generalizará bem.

## Conclusão

Nesta aula, você aprendeu sobre as diferenças entre as várias APIs das duas estruturas de IA mais populares, TensorFlow e PyTorch. Além disso, aprendeu sobre um tema muito importante: o sobreajuste.

## 🚀 Desafio

Nos notebooks que acompanham este material, você encontrará “tarefas” no final. Resolva-as para concluir os notebooks.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Revisão e estudo individual

Pesquise os seguintes tópicos:

- TensorFlow
- PyTorch
- Sobreajuste

Faça a si mesmo as seguintes perguntas:

- Qual é a diferença entre TensorFlow e PyTorch?
- Qual é a diferença entre sobreajuste e subajuste?

## [Tarefa](lab/README.md)

Neste laboratório, você deverá resolver dois problemas de classificação usando redes totalmente conectadas de uma ou várias camadas com PyTorch ou TensorFlow.

* [Instruções](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->