# Frameworks de redes neuronais

Como já aprendemos, para podermos treinar redes neuronais de forma eficiente, temos de fazer duas coisas:

* Operar sobre tensores, por exemplo, multiplicá-los, adicioná-los e calcular algumas funções, como a sigmoide ou a softmax
* Calcular os gradientes de todas as expressões, para efetuar a otimização por descida do gradiente

## [Questionário pré-aula](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Embora a `numpy` biblioteca consiga tratar da primeira parte, precisamos de algum mecanismo para calcular gradientes. Na [framework que desenvolvemos](../04-OwnFramework/OwnFramework.ipynb) na secção anterior, tivemos de programar manualmente todas as funções derivadas no `backward` método, que efetua a retropropagação. Idealmente, uma framework deve permitir-nos calcular os gradientes de *qualquer expressão* que consigamos definir.

Outra questão importante é poder efetuar cálculos numa GPU ou noutras unidades de computação especializadas, como uma [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). O treino de redes neuronais profundas exige *muitos* cálculos, e é muito importante poder paralelizá-los em GPUs.

> ✅ **Paralelizar** um cálculo significa executar partes independentes ao mesmo tempo, por exemplo, em várias unidades de processamento de uma GPU ou em vários dispositivos.

Duas frameworks de redes neuronais amplamente utilizadas são o [TensorFlow](https://www.tensorflow.org/) e o [PyTorch](https://pytorch.org/). Ambas disponibilizam operações com tensores e diferenciação automática. [Keras](https://keras.io/keras_3/) disponibiliza APIs de nível superior para criar e treinar modelos; o Keras 3 pode usar TensorFlow, PyTorch ou JAX como backend. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) disponibiliza ferramentas de treino de nível superior para PyTorch.

API de baixo nível | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API de alto nível| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> O Keras 3 também pode ser executado com PyTorch ou JAX, pelo que esta tabela apresenta a combinação habitual, não a única possível.

**As APIs de baixo nível** de ambas as frameworks permitem criar os chamados **grafos computacionais**. Este grafo define como calcular o resultado (normalmente, a função de perda) para os parâmetros de entrada fornecidos, e pode ser enviado para processamento numa GPU, caso esteja disponível. Existem funções para diferenciar este grafo computacional e calcular gradientes, que podem depois ser utilizados para otimizar os parâmetros do modelo.

**As APIs de alto nível** facilitam a criação e o treino de redes neuronais. Um modelo simples pode ser uma sequência de camadas, enquanto modelos mais complexos podem ter ramificações ou camadas partilhadas. O Keras disponibiliza um `fit` método; outras bibliotecas podem organizar as respetivas interfaces de treino de forma diferente.

A API de alto nível permite criar redes neuronais típicas muito rapidamente, sem nos preocuparmos com muitos pormenores. Ao mesmo tempo, a API de baixo nível oferece muito mais controlo sobre o processo de treino e, por isso, é muito utilizada na investigação, quando se trabalha com novas arquiteturas de redes neuronais.

Também é importante perceber que é possível utilizar ambas as APIs em conjunto: por exemplo, pode desenvolver a arquitetura de uma camada de rede própria com a API de baixo nível e, em seguida, utilizá-la numa rede maior, criada e treinada com a API de alto nível. Ou pode definir uma rede com a API de alto nível como uma sequência de camadas e, depois, utilizar o seu próprio ciclo de treino de baixo nível para efetuar a otimização. Ambas as APIs utilizam os mesmos conceitos fundamentais e foram concebidas para funcionarem bem em conjunto.

## Aprendizagem

Neste curso, disponibilizamos a maior parte do conteúdo tanto para PyTorch como para TensorFlow. Pode escolher a framework que preferir e consultar apenas os notebooks correspondentes. Se não tiver a certeza de qual escolher, leia algumas discussões na Internet sobre **PyTorch vs. TensorFlow**. Também pode experimentar ambas as frameworks para as compreender melhor.

Sempre que possível, utilizaremos APIs de alto nível por uma questão de simplicidade. No entanto, consideramos importante perceber como funcionam as redes neuronais desde os conceitos fundamentais; por isso, começamos por trabalhar com a API de baixo nível e com tensores. Porém, se quiser começar rapidamente e não quiser dedicar muito tempo à aprendizagem destes pormenores, pode ignorar essas partes e passar diretamente aos notebooks sobre a API de alto nível.

## ✍️ Exercícios: frameworks

Continue a aprendizagem nos seguintes notebooks:

API de baixo nível | [Notebook TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API de alto nível| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Depois de dominar as frameworks, vamos rever o conceito de sobreajustamento.

# Sobreajustamento

O sobreajustamento é um conceito extremamente importante em aprendizagem automática, e é muito importante compreendê-lo corretamente!

Considere o seguinte problema de aproximação de 5 pontos (representados por `x` nos gráficos abaixo):

![linear](../../../../../translated_images/pt-PT/overfit1.f24b71c6f652e59e.webp) | ![sobreajustado](../../../../../translated_images/pt-PT/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Modelo linear, 2 parâmetros** | **Modelo não linear, 7 parâmetros**
Erro de treino = 5,3 | Erro de treino = 0
Erro de validação = 5,1 | Erro de validação = 20

* À esquerda, vemos uma boa aproximação por uma linha reta. Como o número de parâmetros é adequado, o modelo capta corretamente a distribuição dos pontos.
* À direita, o modelo é demasiado poderoso. Como temos apenas 5 pontos e o modelo tem 7 parâmetros, pode ajustar-se de modo a passar por todos os pontos, fazendo com que o erro de treino seja 0. No entanto, isto impede o modelo de compreender o padrão correto subjacente aos dados, pelo que o erro de validação é muito elevado.

É muito importante encontrar o equilíbrio certo entre a complexidade do modelo (número de parâmetros) e o número de amostras de treino.

## Porque ocorre o sobreajustamento

  * Dados de treino insuficientes
  * Modelo demasiado poderoso
  * Demasiado ruído nos dados de entrada

## Como detetar o sobreajustamento

Como se pode ver no gráfico acima, é possível detetar o sobreajustamento quando o erro de treino é muito baixo e o erro de validação é elevado. Normalmente, durante o treino, os erros de treino e de validação começam ambos por diminuir; a certa altura, o erro de validação pode deixar de diminuir e começar a aumentar. Isso será um sinal de sobreajustamento e indicará que provavelmente devemos parar o treino nesse momento (ou, pelo menos, guardar uma versão do modelo).

![sobreajustamento](../../../../../translated_images/pt-PT/Overfitting.408ad91cd90b4371.webp)

## Como evitar o sobreajustamento

Se verificar que está a ocorrer sobreajustamento, pode fazer uma das seguintes coisas:

 * Aumentar a quantidade de dados de treino
 * Diminuir a complexidade do modelo
 * Utilizar alguma [técnica de regularização](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), como o [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), que abordaremos mais à frente.

## Sobreajustamento e compromisso entre viés e variância

Na verdade, o sobreajustamento é um caso de um problema estatístico mais genérico chamado [compromisso entre viés e variância](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Se considerarmos as possíveis fontes de erro no nosso modelo, podemos identificar dois tipos de erro:

* **Erros de viés** são causados pela incapacidade do nosso algoritmo para captar corretamente a relação entre os dados de treino. Podem dever-se ao facto de o nosso modelo não ser suficientemente poderoso (**subajustamento**).
* **Erros de variância**, são causados pelo modelo aproximar o ruído dos dados de entrada em vez de uma relação significativa (**sobreajustamento**).

Em termos de viés e variância, um modelo com variância elevada ajusta-se ao ruído dos dados de treino; assim, o erro de treino pode continuar a diminuir enquanto o erro de validação começa a aumentar. **Paragem antecipada** significa terminar o treino quando o erro de validação deixa de melhorar. A regularização é outra forma de reduzir o sobreajustamento. Nenhuma das duas garante que o modelo generalize bem.

## Conclusão

Nesta lição, aprendeu quais são as diferenças entre as várias APIs das duas frameworks de IA mais populares, TensorFlow e PyTorch. Além disso, aprendeu sobre um tema muito importante: o sobreajustamento.

## 🚀 Desafio

Nos notebooks que acompanham este material, encontrará «tarefas» no final; percorra os notebooks e conclua as tarefas.

## [Questionário pós-aula](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Revisão e estudo autónomo

Pesquise os seguintes temas:

- TensorFlow
- PyTorch
- Sobreajustamento

Faça a si próprio as seguintes perguntas:

- Qual é a diferença entre TensorFlow e PyTorch?
- Qual é a diferença entre sobreajustamento e subajustamento?

## [Trabalho prático](lab/README.md)

Neste laboratório, terá de resolver dois problemas de classificação utilizando redes totalmente ligadas com uma ou várias camadas, em PyTorch ou TensorFlow.

* [Instruções](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->