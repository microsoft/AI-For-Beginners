# Guia de estudos

Este guia ajuda você a planejar seu percurso pelo curso IA para Iniciantes. Ele mostra por onde começar, o que fazer em cada lição, quanto tempo reservar e como saber se você está pronto para a próxima etapa. Ele não substitui as lições. A página e o notebook de cada lição continuam sendo as fontes de referência.

Verificação dos links: os links deste guia foram verificados em 11 de dezembro de 2026.

Páginas relacionadas: o [README do curso](./README.md), o [guia de solução de problemas](./troubleshoot.md)e o [guia de configuração](./lessons/0-course-setup/setup.md).

## Sumário

- [Escolha seu percurso](#choose-your-path)
- [Antes de começar](#before-you-begin)
- [Percurso de aprendizagem](#learning-path)
- [Dicas de estudo](#study-tips)
- [Continue aprendendo](#keep-learning)
- [Problemas comuns](#common-problems)

## Escolha seu percurso

Escolha a linha que mais combina com você. Você pode mudar de percurso a qualquer momento.

| Se você... | Comece aqui | Depois |
| -- | -- | -- |
| Está começando em IA | [Lição 1](./lessons/1-Intro/README.md), depois siga o [Percurso de aprendizagem](#learning-path) na ordem | Faça uma lição por vez. Faça os questionários e um notebook por lição. |
| Tem pouco tempo | A [trilha rápida](#fast-track) abaixo | Volte depois para fazer as lições que pulou. |
| Já conhece bem aprendizado de máquina | [Já conhece aprendizado de máquina?](#already-know-ml) abaixo | Passe rapidamente pelas lições que já conhece. Pare para fazer os notebooks que forem novos para você. |
| Não tem GPU nem conta na nuvem | [Sem GPU e sem conta na nuvem](#no-gpu-no-cloud-account) abaixo | Comece localmente. Você não precisa de uma conta para começar. |
| Está escolhendo entre TensorFlow e PyTorch | [TensorFlow ou PyTorch?](#tensorflow-or-pytorch) abaixo | Escolha um e continue com ele. |
| Tem curiosidade sobre modelos de linguagem hospedados | [Modelos locais ou hospedados](#local-or-hosted-ai-models) abaixo | Conclua primeiro as lições principais. Os modelos hospedados são opcionais. |

### Está começando em IA

1. Leia a seção [Antes de começar](#before-you-begin) deste guia.
2. Aquecimento opcional: os [exemplos para iniciantes](./examples/README.md) são programas curtos e independentes. Confira nessa página qual versão do Python é necessária. Os notebooks do curso precisam do Python 3.11 ou 3.12.
3. Siga o [Percurso de aprendizagem](#learning-path) desde a Lição 1. O curso foi planejado para 12 semanas, com cerca de duas lições por semana, mas você pode avançar mais devagar.

### Trilha rápida

Esta sequência mantém um fio condutor ao longo do curso: fundamentos de redes neurais, visão, texto, modelos de linguagem e ética. Ela pula a lição sobre métodos simbólicos, a lição sobre criar seu próprio framework e as lições posteriores sobre visão.

| Ordem | Lição | Por que faz parte da trilha rápida |
| -- | -- | -- |
| 1 | [Lição 1: Introdução e história da IA](./lessons/1-Intro/README.md) | Apresenta o vocabulário necessário para todo o restante. |
| 2 | [Lição 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Seu primeiro modelo treinável. |
| 3 | [Lição 5: Introdução a frameworks e overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Apresenta o framework escolhido e o overfitting. |
| 4 | [Lição 7: Redes neurais convolucionais](./lessons/4-ComputerVision/07-ConvNets/README.md) | A ideia central por trás dos modelos modernos de imagens. |
| 5 | [Lição 8: Redes pré-treinadas e aprendizado por transferência](./lessons/4-ComputerVision/08-TransferLearning/README.md) | A maioria dos projetos começa reutilizando modelos existentes. |
| 6 | [Lição 13: Representação de texto](./lessons/5-NLP/13-TextRep/README.md) | Como o texto se transforma em números. |
| 7 | [Lição 14: Embeddings](./lessons/5-NLP/14-Embeddings/README.md) | Palavras representadas como vetores. |
| 8 | [Lição 16: Redes neurais recorrentes](./lessons/5-NLP/16-RNN/README.md) | Modelos para sequências. |
| 9 | [Lição 18: Transformers](./lessons/5-NLP/18-Transformers/README.md) | A arquitetura por trás dos modelos de linguagem atuais. |
| 10 | [Lição 20: Grandes modelos de linguagem pré-treinados](./lessons/5-NLP/20-LangModels/README.md) | Como usar um modelo de linguagem pré-treinado. |
| 11 | [Lição 24: Ética em IA e IA responsável](./lessons/7-Ethics/README.md) | Não pule esta lição. |

Estimativa de planejamento para toda a sequência: cerca de 12 a 21 horas, sem contar os laboratórios. As estimativas são explicadas em [Antes de começar](#before-you-begin).

### Já conhece aprendizado de máquina?

Você pode começar o curso pelo meio. As lições se baseiam nas ideias da Seção III (redes neurais), então passe rapidamente pelas Lições 3 a 5 primeiro. A Lição 5 apresenta os notebooks dos frameworks, para que você se familiarize rapidamente com o estilo do curso em TensorFlow ou PyTorch.

| Seu objetivo | Comece na | Observações |
| -- | -- | -- |
| Visão computacional | [Lição 7: Redes neurais convolucionais](./lessons/4-ComputerVision/07-ConvNets/README.md) | A Lição 6 aborda o processamento de imagens com OpenCV. Faça-a se você ainda não usou o OpenCV. |
| Processamento de linguagem natural | [Lição 13: Representação de texto](./lessons/5-NLP/13-TextRep/README.md) | Leia primeiro o [README da seção de PLN](./lessons/5-NLP/README.md) . Ele lista observações sobre as bibliotecas. |
| Modelos de linguagem | [Lição 18: Transformers](./lessons/5-NLP/18-Transformers/README.md), depois a [Lição 20](./lessons/5-NLP/20-LangModels/README.md) | A Lição 14 e a Lição 16 oferecem uma base útil. |
| Aprendizado por reforço, algoritmos genéticos ou agentes | [Seção VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Essas lições são, em grande parte, independentes das demais. |

### Sem GPU e sem conta na nuvem

Você pode fazer o curso inteiro no seu próprio computador. A página [Como executar o código](./lessons/0-course-setup/how-to-run.md) diz que você pode acompanhá-lo sem uma conta do Azure, assinatura ou chave de API de modelo.

- Comece pelas primeiras lições. Elas usam exemplos pequenos.
- As lições posteriores de visão e PLN treinam modelos maiores. O texto da lição diz que algumas tarefas "não podem ser resolvidas facilmente na CPU" (Lição 8), e o README da seção de PLN recomenda uma GPU para modelos grandes. Quando o treinamento estiver lento, use uma opção menor (consulte [Dicas de estudo](#study-tips)) ou leia a saída salva do notebook em vez de executá-lo novamente.
- No Windows nativo, o TensorFlow 2.11 e versões posteriores não oferecem suporte a GPUs CUDA. A página sobre como executar o código sugere WSL2, Linux ou execução na CPU.
- O Binder bloqueia alguns acessos à web, então notebooks que baixam conjuntos de dados ou modelos podem falhar lá.
- Há opções gratuitas de GPU, como o Google Colab, mas você não precisa delas para começar.

### TensorFlow ou PyTorch?

A maioria das lições oferece as duas versões de um notebook. A Lição 5 diz que você pode escolher seu framework preferido e fazer apenas os notebooks correspondentes. Leia pelo menos uma versão na íntegra, pois os notebooks também apresentam teoria.

| Lição | O que está disponível |
| -- | -- |
| 2, 3, 4, 6, 21 | Não há versões separadas para PyTorch e TensorFlow. Esses notebooks não importam nenhum dos dois frameworks. |
| 5 | PyTorch, TensorFlow com Keras (baixo nível)e Keras (alto nível). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Um notebook de PyTorch e um notebook de TensorFlow. |
| 8 | Aprendizado por transferência com PyTorch e TensorFlow. O notebook "Adversarial Cat" está disponível somente para TensorFlow. |
| 11 | Dois notebooks que ensinam coisas diferentes. O de TensorFlow aborda uma abordagem ingênua baseada em blocos e regressão de caixas delimitadoras em Keras. O de PyTorch cria IoU, supressão não máxima e Average Precision, além de executar um detector pré-treinado. Leia os dois. |
| 19 | Somente TensorFlow. |
| 20 | Somente PyTorch. |
| 23, 24 | Sem framework. A Lição 23 usa NetLogo. A Lição 24 é de leitura. |

Confira a página da lição antes de instalar qualquer coisa. Por exemplo, as lições de PLN têm um arquivo de requisitos para os notebooks de PyTorch e outro para os de TensorFlow, e o notebook de reconhecimento de entidades nomeadas em TensorFlow precisa de um conjunto de dados que você deve baixar primeiro do Kaggle.

### Modelos de IA locais ou hospedados

Isto corresponde à seção "Escolha seu caminho" do [README do curso](./README.md).

| | Percurso local (comece aqui) | Percurso hospedado (opcional) |
| -- | -- | -- |
| Onde o modelo é executado | No seu computador | No seu próprio projeto do Microsoft Foundry |
| Do que você precisa | Sem conta do Azure, assinatura ou chave de API | Uma assinatura do Azure e uma conta do Microsoft Entra ID |
| Custo | Seu próprio hardware | O uso pode ter custos |
| Quem gerencia o modelo | Você | O serviço. Os modelos são desativados conforme um cronograma publicado. |

As lições principais não precisam do percurso hospedado. O notebook de exemplo da Lição 20 executa um modelo localmente. As lições sobre modelos hospedados são opcionais: [o laboratório do modelo de imagens MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) precisa de uma conta do Azure, tem custo por imagem e não foi testado com um serviço ativo. Se você experimentar um modelo hospedado, confira primeiro o [cronograma de desativação](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) e consulte a lição para saber qual é o modelo atual.

## Antes de começar

### O que você precisa saber

- **Noções básicas de Python.** Você deve conseguir ler scripts curtos: variáveis, loops, funções e listas. Não precisa ser especialista.
- **Matemática de nível escolar.** Médias, probabilidade simples e a ideia de um gráfico são suficientes para começar. As lições explicam o restante ao longo do caminho, incluindo o gradiente descendente.
- **Curiosidade.** Você vai alterar o código e observar o que acontece.

O curso não ensina matemática avançada. O README recomenda um livro didático para isso.

### Configure seu computador

1. Leia [Introdução a este currículo](./lessons/0-course-setup/setup.md).
2. Siga [Como executar o código](./lessons/0-course-setup/how-to-run.md). O percurso local usa miniconda e um ambiente chamado `ai4beg`.
3. Use o Python 3.11 ou 3.12. O [guia de solução de problemas](./troubleshoot.md) diz que as versões fixadas do Keras, TensorFlow e Gensim não são instaladas em versões mais antigas ou mais recentes do Python.
4. Mantenha em ambientes separados as dependências incompatíveis das lições, conforme recomendado na página sobre como executar o código.

Se preferir não instalar nada ainda, você pode ler as lições no GitHub e consultar as saídas salvas nos notebooks.

### O que significam os níveis deste guia

As lições não são classificadas por nível. Este guia usa três categorias como ajuda para o planejamento:

| Categoria | Significado |
| -- | -- |
| Iniciante | Principalmente leitura e pequenas alterações no código. Executa rapidamente em um laptop. |
| Intermediário | Você treina um modelo ou trabalha com um conjunto de dados maior. Espere algum tempo de processamento. |
| Avançado | Bibliotecas adicionais, downloads grandes ou uma GPU são de grande ajuda. |

### Sobre as estimativas de tempo

Todos os tempos deste guia são estimativas para planejamento, não garantias. São intervalos baseados na quantidade de leitura e de notebooks de cada lição. Eles pressupõem:

- Leitura da página da lição e realização dos questionários: 20 a 40 minutos.
- Trabalho com um notebook: 45 a 90 minutos.
- Laboratórios: acrescente de 1 a 3 horas.

Eles não incluem configuração, downloads de conjuntos de dados e modelos nem longas execuções de treinamento. O tempo depende do seu hardware.

### Questionários

Cada lição tem um questionário pré-aula e outro pós-aula. Eles não valem nota. O primeiro prepara você para o tema, e o segundo ajuda a fixar o conteúdo. Todos os questionários estão no [aplicativo de questionários online](https://ff-quizzes.netlify.app/), e cada lição tem um link para o seu. Você também pode executar o aplicativo de questionários localmente a partir da `etc/quiz-app` pasta, conforme explicado no [README do curso](./README.md#quizzes) .

### O que pode ter custos

- O curso principal no seu próprio computador não exige nenhum serviço pago.
- Os percursos com modelos hospedados são opcionais e podem gerar cobranças na sua assinatura do Azure. O laboratório de imagens MAI tem custo por imagem.
- Máquinas com GPU na nuvem (por exemplo, máquinas virtuais do Azure) também podem gerar cobranças. Confira os preços e desligue a máquina quando terminar.

## Percurso de aprendizagem

O percurso acompanha as seções do curso. Em cada tabela, "Faça isto" lista as atividades da pasta da lição. Os itens marcados como **Opcional** ou **Extra** podem ser ignorados.

Para todas as lições, o roteiro dos [passos de autoestudo](./lessons/0-course-setup/setup.md) funciona bem:

1. Faça o questionário pré-aula.
2. Leia a página da aula.
3. Execute um notebook e tente o desafio nele.
4. Faça o questionário pós-aula.
5. Faça o laboratório ou a tarefa, se houver.

### Etapa 1: Fundamentos (Aulas 1 e 2)

**Objetivo:** Entender o que é IA, como ela se desenvolveu e como a IA simbólica representa o conhecimento.

**Pré-requisitos:** Não é necessário configurar nada para ler a Aula 1. A Aula 2 tem notebooks, então conclua [a configuração](#set-up-your-computer) primeiro.

| Ordem | Aula | O que fazer | Frameworks | Tempo estimado |
| -- | -- | -- | -- | -- |
| 1 | [Introdução e história da IA](./lessons/1-Intro/README.md) | Questionários, leitura, desafio. Tarefa (opcional): [Game Jam](./lessons/1-Intro/assignment.md), uma redação curta. | Nenhum | 20 a 40 min, mais cerca de 1 h para a redação |
| 2 | [Representação do conhecimento e sistemas especialistas](./lessons/2-Symbolic/README.md) | Questionários, leitura. Notebooks: [Animais](./lessons/2-Symbolic/Animals.ipynb) (sistema especialista), [Ontologia de família](./lessons/2-Symbolic/FamilyOntology.ipynb), [Grafo conceitual](./lessons/2-Symbolic/MSConceptGraph.ipynb). Tarefa (opcional): [Criar uma ontologia](./lessons/2-Symbolic/assignment.md). | Nenhum | 2 a 4 h para os três notebooks |

**Ponto de verificação.** Você estará pronto para continuar quando conseguir:

- Explicar a diferença entre IA fraca e IA forte e descrever o Teste de Turing.
- Diferenciar a abordagem top-down da abordagem bottom-up em IA.
- Explicar a diferença entre inferência progressiva e regressiva em um sistema especialista.
- Descrever o que é uma ontologia e dar um exemplo simples.

### Etapa 2: Redes neurais (Aulas 3 a 5)

**Objetivo:** Construir uma rede neural manualmente e, depois, ver como os frameworks facilitam o processo. Aprender a identificar o overfitting.

**Pré-requisitos:** Python e Jupyter funcionando no seu computador. Escolha TensorFlow ou PyTorch agora.

| Ordem | Aula | O que fazer | Frameworks | Tempo estimado |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Questionários, leitura, [notebook do Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laboratório: [classificação multiclasse](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Um notebook | 1 a 2 h, laboratório +1 a 3 h |
| 4 | [Perceptron multicamadas e criação do nosso próprio framework](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Questionários, leitura, [notebook OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laboratório: [MNIST com seu próprio framework](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Um notebook | 1 a 2 h, laboratório +1 a 3 h |
| 5 | [Introdução a frameworks e overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Questionários, leitura. Um de: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow com Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), ou [Keras (alto nível)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laboratório: [classificação com PyTorch ou TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 a 3 h, laboratório +1 a 3 h |

A [visão geral da seção](./lessons/3-NeuralNetworks/README.md) apresenta o modelo de um neurônio. Se quiser avançar rapidamente, a Aula 5 diz que você pode pular os notebooks de baixo nível e ir direto para o de alto nível.

**Ponto de verificação.** Você estará pronto para continuar quando conseguir:

- Descrever um neurônio artificial como entradas, pesos e uma função de ativação.
- Explicar com suas próprias palavras o que fazem o gradiente descendente e a retropropagação.
- Treinar um modelo com os dígitos MNIST e informar sua acurácia.
- Dizer como detectar overfitting e citar uma maneira de reduzi-lo.

### Etapa 3: Visão computacional (Aulas 6 a 12, além de extras)

**Objetivo:** Trabalhar com imagens: processá-las, classificá-las, gerá-las, encontrar objetos nelas e rotular pixels.

**Pré-requisitos:** Estar à vontade com o ponto de verificação da Etapa 2. Vários notebooks desta etapa baixam conjuntos de dados ou modelos pré-treinados.

| Ordem | Aula | O que fazer | Frameworks | Tempo estimado |
| -- | -- | -- | -- | -- |
| 6 | [Introdução à visão computacional. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [Notebook do OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laboratório: [detectar movimento com fluxo óptico](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 a 2 h, laboratório +1 a 3 h |
| 7 | [Redes neurais convolucionais](./lessons/4-ComputerVision/07-ConvNets/README.md) | Um notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Leitura: [arquiteturas de CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laboratório: [rostos de animais de estimação](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 a 2 h, laboratório +1 a 3 h |
| 8 | [Redes pré-treinadas e aprendizado por transferência](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Um notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Leitura: [Dicas de treinamento](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Extra: [Gato adversarial](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laboratório: [animais de estimação de Oxford](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 a 3 h, laboratório +1 a 3 h |
| 9 | [Autoencoders e VAEs](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Um notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). A tarefa é o exercício no final do notebook do TensorFlow. | PyTorch, TensorFlow | 1 a 2 h |
| 10 | [Redes adversariais generativas e transferência de estilo](./lessons/4-ComputerVision/10-GANs/README.md) | Um notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Opcional: [Transferência de estilo](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 a 3 h |
| 11 | [Detecção de objetos](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Os dois notebooks ensinam coisas diferentes: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) e [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laboratório: [detecção de cabeças](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 a 2 h por notebook, laboratório +1 a 3 h |
| 12 | [Segmentação semântica. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Um notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laboratório: [segmentação corporal](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), que exige o download manual de um conjunto de dados do Kaggle. | PyTorch, TensorFlow | 1 a 2 h, laboratório +1 a 3 h |
| Opcional | [Gerar e editar imagens com um modelo de imagem MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [Notebook MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Hospedado, exige uma conta do Azure, custa por imagem e não foi validado em tempo real. Consulte a aula para ver o modelo atual. | Modelo hospedado | 1 a 2 h, além da configuração do Azure |
| Extra | [Redes multimodais, CLIP e VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [Notebook do CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Consulte a aula | 1 a 2 h |

Observações sobre esta etapa:

- A Aula 15 também oferece [treinamento de Word2Vec e FastText com Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Ele treina seus próprios vetores e os compara em um classificador de notícias. Use os [requisitos separados](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) com Python 3.11 ou 3.12.
- O [README da Aula 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) diz que a seção sobre VAE do notebook do TensorFlow usa APIs legadas que não são compatíveis com o Keras 3 e indica um exemplo do Keras como alternativa.
- O [README da Aula 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) classifica os artigos sobre YOLO como históricos. Leia-os para conhecer as ideias.
- O laboratório MAI cria e edita imagens. Ele não classifica nem detecta, portanto não substitui as Aulas 7 a 12.

**Ponto de verificação.** Você estará pronto para continuar quando conseguir:

- Carregar uma imagem com OpenCV e aplicar um filtro ou uma operação simples.
- Explicar o que fazem os filtros de uma rede convolucional e o que é uma arquitetura em pirâmide.
- Descrever o aprendizado por transferência e usar uma rede pré-treinada como extrator de características.
- Explicar como um gerador e um discriminador são treinados um contra o outro.
- Definir IoU e supressão não máxima e dizer o que a segmentação acrescenta à detecção.

### Etapa 4: Processamento de linguagem natural (Aulas 13 a 20)

**Objetivo:** Transformar texto em números, aprender embeddings de palavras e, depois, passar de redes recorrentes para transformers e modelos de linguagem.

**Pré-requisitos:** Leia o [README da seção de NLP](./lessons/5-NLP/README.md) antes de instalar qualquer coisa. Ele explica ressalvas sobre bibliotecas e dicas sobre memória de GPU. Também informa que os arquivos de requisitos das aulas são históricos e não devem ser instalados sem alterações.

| Ordem | Aula | O que fazer | Frameworks | Tempo estimado |
| -- | -- | -- | -- | -- |
| 13 | [Representação de texto. BoW e TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Um notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Tarefa: [notebooks](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 a 2 h |
| 14 | [Embeddings. Word2Vec e GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Um notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Tarefa: [notebooks](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 a 2 h |
| 15 | [Modelagem de linguagem](./lessons/5-NLP/15-LanguageModeling/README.md) | Um notebook CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laboratório: [treinar um modelo skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 a 2 h, laboratório +1 a 3 h |
| 16 | [Redes neurais recorrentes](./lessons/5-NLP/16-RNN/README.md) | Um notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Tarefa: [notebooks](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 a 2 h |
| 17 | [Redes recorrentes generativas](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Um notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laboratório: [geração de texto em nível de palavras](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 a 2 h, laboratório +1 a 3 h |
| 18 | [Transformers e BERT](./lessons/5-NLP/18-Transformers/README.md) | Um notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Tarefa: [consulte a aula](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 a 2 h |
| 19 | [Reconhecimento de entidades nomeadas](./lessons/5-NLP/19-NER/README.md) | [Notebook de NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laboratório: [entidades médicas](./lessons/5-NLP/19-NER/lab/README.md), que exige um conjunto de dados que você baixa após se cadastrar. | Somente TensorFlow | 1 a 2 h, laboratório +1 a 3 h |
| 20 | [Grandes modelos de linguagem pré-treinados](./lessons/5-NLP/20-LangModels/README.md) | [Notebook GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Ele executa um modelo localmente. A opção hospedada da aula é opcional. | Somente PyTorch | 1 a 2 h |

Observações sobre esta etapa:

- A Aula 20 cita vários modelos como parte da história. Eles mostram como a área se desenvolveu. Para ver um modelo hospedado atual, consulte a aula e o cronograma de descontinuação ao qual ela direciona.
- O README da seção de NLP recomenda uma GPU para modelos grandes e dá dicas para problemas de memória da GPU.

**Ponto de verificação.** Você estará pronto para avançar quando conseguir:

- Transformar uma frase em um vetor de saco de palavras ou TF-IDF e explicar por que o TF-IDF reduz o peso de palavras comuns.
- Explicar o que é uma incorporação de palavras e usar incorporações pré-treinadas.
- Descrever como uma célula recorrente e uma LSTM se lembram de palavras anteriores.
- Explicar a autoatenção em alto nível e dizer como o BERT difere de uma rede recorrente.
- Dizer o que a perplexidade mede e qual é a diferença entre um modelo local e um hospedado.

### Etapa 5: Outras técnicas (Lições 21 a 23)

**Objetivo:** Conhecer abordagens fora da corrente principal das redes neurais: evolução, aprendizado por recompensas e grupos de agentes.

**Pré-requisitos:** As lições 21 e 23 exigem pouco das etapas anteriores. A lição 22 se baseia nas lições sobre redes neurais.

| Ordem | Lição | Faça isto | Frameworks | Tempo estimado |
| -- | -- | -- | -- | -- |
| 21 | [Algoritmos genéticos](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Notebook de genética](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Tarefa: [equação diofantina](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Um notebook | 1 a 2 h |
| 22 | [Aprendizado por reforço profundo](./lessons/6-Other/22-DeepRL/README.md) | Um notebook do CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) ou [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Laboratório: [treinar um Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 a 3 h; laboratório: mais 1 a 3 h |
| 23 | [Sistemas multiagentes](./lessons/6-Other/23-MultiagentSystems/README.md) | Leitura e modelos do NetLogo. Tarefa: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Nenhum | 1 a 2 h |

A lição 22 usa Gymnasium. Depois de experimentar um notebook de gradiente de política ou ator-crítico, compare-o com [Redes Q profundas em PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), que aprende o valor de cada ação. Reserve tempo extra para seus 400 episódios de treinamento. Desenhar o ambiente na tela requer bibliotecas adicionais e uma tela. Os resultados de uma execução com uma semente definida não comprovam a confiabilidade em várias execuções.

**Ponto de verificação.** Você estará pronto para avançar quando conseguir:

- Descrever as etapas de um algoritmo genético: população, seleção, cruzamento e mutação.
- Explicar, com suas próprias palavras, o que são uma política e uma recompensa no aprendizado por reforço.
- Executar um ambiente do Gymnasium e descrever o que o agente observa e faz.
- Descrever o que um modelo do NetLogo simula e quais são seus limites.

### Etapa 6: Ética (Lição 24)

**Objetivo:** Aprender os princípios da IA responsável e por que eles são importantes para aquilo que você cria.

**Pré-requisitos:** O texto da lição diz que, nesse ponto, você está quase terminando o curso; por isso, ela funciona melhor como a última lição. Se quiser, você pode lê-la antes.

| Ordem | Lição | Faça isto | Frameworks | Tempo estimado |
| -- | -- | -- | -- | -- |
| 24 | [Ética em IA e IA responsável](./lessons/7-Ethics/README.md) | Questionários, leitura e o percurso do Microsoft Learn vinculado para estudo independente. | Nenhum | 20 a 40 min |

**Ponto de verificação.** Você estará pronto para concluir o curso quando conseguir:

- Citar os seis princípios de IA responsável apresentados na lição e dar um exemplo de cada um.
- Explicar por que equilibrar os dados, por si só, não garante a imparcialidade.
- Citar duas ferramentas do Responsible AI Toolbox.

## Dicas de estudo

1. **Reinicie e execute tudo.** Antes de confiar em um notebook, reinicie o kernel e execute todas as células desde o início. A página sobre como executar recomenda isso, pois resultados antigos não mostram se o código atual funciona.
2. **Mude uma coisa de cada vez.** Muitos notebooks têm desafios que pedem para você ajustar o código. Mude uma configuração, execute-o e anote o que mudou.
3. **Mantenha um diário de aprendizado.** Depois de cada lição, escreva três linhas: o que aprendeu, o que não entendeu e o que quer experimentar em seguida.
4. **Faça os questionários.** O primeiro questionário indica o que você deve observar. O segundo mostra o que ficou na memória.
5. **Escolha um framework.** As lições dizem que você pode seguir com um único framework. Trocar no meio dificulta as comparações.
6. **Use uma opção menor quando o treinamento estiver lento.** O guia de solução de problemas sugere usar dados de amostra, e o README de NLP sugere reduzir o tamanho do minibatch quando a memória se esgota. Leia os resultados salvos no notebook se não puder esperar.
7. **Leia antes de executar.** Revise o código antes de executá-lo e não carregue notebooks ou arquivos de modelo de fontes em que você não confia.
8. **Mantenha os ambientes separados.** Se uma lição precisar de uma versão diferente de uma biblioteca, crie um novo ambiente. Não atualize tudo no ambiente do curso.

## Continue aprendendo

### Microsoft Learn

O README do curso inclui links para estes módulos e coleções:

- [Coleção do Microsoft Learn para este curso](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Introdução à visão computacional com TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Introdução ao processamento de linguagem natural com TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Adote princípios e práticas de IA responsável](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Comece a usar aplicativos e agentes de IA no Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Desenvolva aplicativos de IA generativa no Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Outros currículos

O README do curso lista cursos relacionados da mesma equipe. Estas são boas próximas etapas:

| Se quiser aprender sobre... | Experimente |
| -- | -- |
| Aprendizado de máquina clássico | [ML for Beginners](https://aka.ms/ml-beginners) |
| Trabalho com dados | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| Aplicativos de IA generativa | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agentes | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| O Model Context Protocol | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

Consulte a seção "Outros currículos" no [README do curso](./README.md) para ver a lista completa.

### Comunidade

- Participe do [servidor do Microsoft Foundry no Discord](https://discord.gg/nTYy5BXMWG) para conhecer outros alunos.
- Faça perguntas sobre produtos no [Fórum de desenvolvedores do Microsoft Foundry](https://aka.ms/foundry/forum).
- Participe das [discussões do curso](https://github.com/microsoft/AI-For-Beginners/discussions) ou [abra um problema](https://github.com/microsoft/AI-For-Beginners/issues) se encontrar um erro.

## Problemas comuns

Estas entradas estão no [guia de solução de problemas](./troubleshoot.md). Comece por ele para ver as etapas.

| Se você encontrar... | Consulte |
| -- | -- |
| `ModuleNotFoundError` ou erros de importação, ou uma versão incorreta do Python | Problemas no ambiente Python (item 2) |
| `jupyter: command not found` | Jupyter não instalado (item 3) |
| Conflitos de versão ou avisos sobre pacotes incompatíveis | Conflitos de versão de dependências (item 4) |
| Uma configuração ausente ou `KeyError` para uma configuração | Variáveis de ambiente não definidas (item 5) |
| Um notebook que não abre | O notebook não abre ou não executa (item 6) |
| O kernel trava ou reinicia, ou a memória se esgota | Kernel travando ou congelando (item 7) |
| Notebooks lentos | Notebooks executando lentamente (item 8) |
| Falha ao clonar | O repositório não está sendo clonado corretamente (item 1) |

Ainda está com dificuldades? Pesquise primeiro os [problemas existentes](https://github.com/microsoft/AI-For-Beginners/issues) e, em seguida, abra um novo problema com o nome da lição e a mensagem de erro completa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->