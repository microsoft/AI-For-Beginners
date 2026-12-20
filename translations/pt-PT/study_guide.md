# Guia de estudo

Este guia ajuda-o a planear o seu percurso no curso AI for Beginners. Mostra por onde começar, o que fazer em cada aula, quanto tempo reservar e como saber se está pronto para a etapa seguinte. Não substitui as aulas. A página e o bloco de notas de cada aula continuam a ser a fonte de informação definitiva.

Verificação das ligações: as ligações deste guia foram verificadas em 11 de dezembro de 2026.

Páginas relacionadas: o [README do curso](./README.md), o [guia de resolução de problemas](./troubleshoot.md)e o [guia de configuração](./lessons/0-course-setup/setup.md).

## Índice

- [Escolha o seu percurso](#choose-your-path)
- [Antes de começar](#before-you-begin)
- [Percurso de aprendizagem](#learning-path)
- [Dicas de estudo](#study-tips)
- [Continue a aprender](#keep-learning)
- [Problemas comuns](#common-problems)

## Escolha o seu percurso

Escolha a linha que mais se adequa ao seu caso. Pode mudar de percurso a qualquer momento.

| Se... | Comece aqui | Depois |
| -- | -- | -- |
| Nunca teve contacto com IA | [Aula 1](./lessons/1-Intro/README.md), e depois siga o [percurso de aprendizagem](#learning-path) pela ordem indicada | Faça uma aula de cada vez. Faça os questionários e um bloco de notas por aula. |
| Tem pouco tempo | O [percurso acelerado](#fast-track) abaixo | Mais tarde, volte às aulas que ignorou. |
| Já se sente à vontade com aprendizagem automática | [Já conhece a aprendizagem automática?](#already-know-ml) abaixo | Percorra rapidamente as aulas que já conhece. Pare para fazer os blocos de notas que ainda não conhece. |
| Não tem GPU nem conta na cloud | [Sem GPU nem conta na cloud](#no-gpu-no-cloud-account) abaixo | Comece localmente. Não precisa de uma conta para começar. |
| Está a decidir entre TensorFlow e PyTorch | [TensorFlow ou PyTorch?](#tensorflow-or-pytorch) abaixo | Escolha um e mantenha-se nele. |
| Tem curiosidade sobre modelos de linguagem alojados | [Modelos locais ou alojados](#local-or-hosted-ai-models) abaixo | Conclua primeiro as aulas principais. Os modelos alojados são opcionais. |

### Nunca teve contacto com IA

1. Leia a secção [Antes de começar](#before-you-begin) deste guia.
2. Aquecimento opcional: os [exemplos para principiantes](./examples/README.md) são programas curtos e autónomos. Consulte essa página para ver a versão de Python necessária. Os blocos de notas do curso requerem Python 3.11 ou 3.12.
3. Siga o [percurso de aprendizagem](#learning-path) a partir da Aula 1. O curso está planeado para 12 semanas, com cerca de duas aulas por semana, mas pode avançar mais devagar.

### Percurso acelerado

Esta sequência mantém um fio condutor ao longo do curso: noções básicas de redes neuronais, visão, texto, modelos de linguagem e ética. Exclui a aula sobre modelos simbólicos, a aula sobre criar a sua própria framework e as aulas posteriores sobre visão.

| Ordem | Aula | Porque faz parte do percurso acelerado |
| -- | -- | -- |
| 1 | [Aula 1: Introdução e história da IA](./lessons/1-Intro/README.md) | Apresenta o vocabulário necessário para tudo o resto. |
| 2 | [Aula 3: Perceptrão](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | O seu primeiro modelo treinável. |
| 3 | [Aula 5: Introdução a frameworks e sobreajuste](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Apresenta a framework escolhida e o sobreajuste. |
| 4 | [Aula 7: Redes neuronais convolucionais](./lessons/4-ComputerVision/07-ConvNets/README.md) | A ideia fundamental por detrás dos modelos de imagem modernos. |
| 5 | [Aula 8: Redes pré-treinadas e aprendizagem por transferência](./lessons/4-ComputerVision/08-TransferLearning/README.md) | A maioria dos projetos começa por reutilizar modelos existentes. |
| 6 | [Aula 13: Representação de texto](./lessons/5-NLP/13-TextRep/README.md) | Como o texto se transforma em números. |
| 7 | [Aula 14: Embeddings](./lessons/5-NLP/14-Embeddings/README.md) | Palavras representadas como vetores. |
| 8 | [Aula 16: Redes neuronais recorrentes](./lessons/5-NLP/16-RNN/README.md) | Modelos para sequências. |
| 9 | [Aula 18: Transformers](./lessons/5-NLP/18-Transformers/README.md) | A arquitetura por detrás dos modelos de linguagem atuais. |
| 10 | [Aula 20: Grandes modelos de linguagem pré-treinados](./lessons/5-NLP/20-LangModels/README.md) | Utilizar um modelo de linguagem pré-treinado. |
| 11 | [Aula 24: Ética da IA e IA responsável](./lessons/7-Ethics/README.md) | Não salte esta aula. |

Estimativa de planeamento para toda a sequência: cerca de 12 a 21 horas, sem laboratórios. As estimativas são explicadas em [Antes de começar](#before-you-begin).

### Já conhece a aprendizagem automática?

Pode começar o curso a meio. As aulas desenvolvem as ideias da Secção III (redes neuronais), por isso, percorra primeiro as Aulas 3 a 5. A Aula 5 apresenta os blocos de notas das frameworks, para que possa familiarizar-se rapidamente com o estilo TensorFlow ou PyTorch do curso.

| O seu objetivo | Comece em | Notas |
| -- | -- | -- |
| Visão por computador | [Aula 7: Redes neuronais convolucionais](./lessons/4-ComputerVision/07-ConvNets/README.md) | A Aula 6 aborda o processamento de imagens com OpenCV. Faça-a se ainda não utilizou OpenCV. |
| Processamento de linguagem natural | [Aula 13: Representação de texto](./lessons/5-NLP/13-TextRep/README.md) | Leia primeiro o [README da secção de PLN](./lessons/5-NLP/README.md) . Contém informações sobre as limitações das bibliotecas. |
| Modelos de linguagem | [Aula 18: Transformers](./lessons/5-NLP/18-Transformers/README.md), e depois a [Aula 20](./lessons/5-NLP/20-LangModels/README.md) | A Aula 14 e a Aula 16 fornecem informações úteis. |
| Aprendizagem por reforço, algoritmos genéticos ou agentes | [Secção VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Estas aulas são, em grande parte, independentes das restantes. |

### Sem GPU nem conta na cloud

Pode fazer o curso todo no seu próprio computador. A página [Como executar o código](./lessons/0-course-setup/how-to-run.md) indica que pode acompanhá-lo sem uma conta do Azure, subscrição ou chave de API de modelos.

- Comece pelas primeiras aulas. Utilizam exemplos pequenos.
- As aulas posteriores sobre visão e PLN treinam modelos maiores. O texto da aula indica que algumas tarefas «não podem ser resolvidas facilmente no CPU» (Aula 8), e o README da secção de PLN recomenda uma GPU para modelos grandes. Quando o treino for lento, utilize uma opção mais pequena (consulte [Dicas de estudo](#study-tips)) ou leia os resultados guardados no bloco de notas, em vez de o voltar a executar.
- No Windows nativo, o TensorFlow 2.11 e versões posteriores não suportam GPUs CUDA. A página sobre como executar o código sugere utilizar WSL2, Linux ou executar no CPU.
- O Binder bloqueia algum acesso à Web, pelo que os blocos de notas que transferem conjuntos de dados ou modelos podem falhar.
- Existem opções gratuitas de GPU, como o Google Colab, mas não precisa delas para começar.

### TensorFlow ou PyTorch?

A maioria das aulas disponibiliza as duas versões de um bloco de notas. A Aula 5 indica que pode escolher a framework da sua preferência e consultar apenas os blocos de notas correspondentes. Leia pelo menos uma versão na íntegra, pois os blocos de notas também incluem teoria.

| Aula | O que existe |
| -- | -- |
| 2, 3, 4, 6, 21 | Sem separação entre PyTorch e TensorFlow. Estes blocos de notas não importam nenhuma das frameworks. |
| 5 | PyTorch, TensorFlow com Keras (baixo nível)e Keras de (alto nível). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Um bloco de notas de PyTorch e outro de TensorFlow. |
| 8 | Aprendizagem por transferência com PyTorch e TensorFlow. O bloco de notas «Adversarial Cat» é apenas para TensorFlow. |
| 11 | Dois blocos de notas que ensinam coisas diferentes. O de TensorFlow aborda uma abordagem ingénua baseada em mosaicos e a regressão de caixas delimitadoras em Keras. O de PyTorch implementa IoU, supressão de não máximos e Average Precision, e executa um detetor pré-treinado. Leia ambos. |
| 19 | Apenas TensorFlow. |
| 20 | Apenas PyTorch. |
| 23, 24 | Sem framework. A Aula 23 utiliza NetLogo. A Aula 24 consiste em leitura. |

Consulte a página da aula antes de instalar qualquer coisa. Por exemplo, as aulas de PLN têm um ficheiro de requisitos para os blocos de notas de PyTorch e outro para os de TensorFlow, e o bloco de notas de reconhecimento de entidades com nome em TensorFlow requer primeiro a transferência de um conjunto de dados do Kaggle.

### Modelos de IA locais ou alojados

Esta informação corresponde à secção «Escolha o seu percurso» do [README do curso](./README.md).

| | Percurso local (comece aqui) | Percurso alojado (opcional) |
| -- | -- | -- |
| Onde o modelo é executado | No seu computador | No seu próprio projeto do Microsoft Foundry |
| O que é necessário | Sem conta do Azure, subscrição ou chave de API | Uma subscrição do Azure e início de sessão com Microsoft Entra ID |
| Custo | O seu próprio hardware | A utilização pode ter custos |
| Quem gere o modelo | Você | O serviço. Os modelos são retirados de acordo com um calendário publicado. |

As aulas principais não requerem o percurso alojado. O bloco de notas de exemplo da Aula 20 executa um modelo localmente. As aulas sobre modelos alojados são opcionais: [o laboratório do modelo de imagens MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) requer uma conta do Azure, tem um custo por imagem e não foi testado com um serviço ativo. Se experimentar um modelo alojado, consulte primeiro o [calendário de descontinuação](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) e consulte a aula para saber qual é o modelo atual.

## Antes de começar

### O que precisa de saber

- **Noções básicas de Python.** Deve conseguir ler scripts curtos: variáveis, ciclos, funções e listas. Não precisa de ser especialista.
- **Matemática ao nível do ensino secundário.** As médias, a probabilidade simples e a noção de grafo são suficientes para começar. As aulas explicam o resto à medida que avançam, incluindo a descida do gradiente.
- **Curiosidade.** Vai alterar código e ver o que acontece.

O curso não ensina matemática avançada. O README recomenda um manual para esse efeito.

### Configure o seu computador

1. Leia [Introdução a este currículo](./lessons/0-course-setup/setup.md).
2. Siga [Como executar o código](./lessons/0-course-setup/how-to-run.md). O percurso local utiliza miniconda e um ambiente com o nome `ai4beg`.
3. Utilize Python 3.11 ou 3.12. O [guia de resolução de problemas](./troubleshoot.md) indica que as versões fixadas de Keras, TensorFlow e Gensim não são instaladas em versões anteriores ou posteriores do Python.
4. Mantenha em ambientes separados as dependências incompatíveis das aulas, conforme recomendado na página sobre como executar o código.

Se preferir não instalar nada por enquanto, pode ler as aulas no GitHub e consultar os resultados guardados nos blocos de notas.

### O significado dos níveis neste guia

As aulas não se classificam por níveis. Este guia utiliza três etiquetas como ajuda ao planeamento:

| Etiqueta | Significado |
| -- | -- |
| Principiante | Na sua maioria, leitura e pequenas alterações ao código. Executa rapidamente num computador portátil. |
| Intermédio | Treina um modelo ou trabalha com um conjunto de dados maior. Conte com algum tempo de espera. |
| Avançado | Bibliotecas adicionais, transferências grandes ou uma GPU são de grande ajuda. |

### Sobre as estimativas de tempo

Todos os tempos deste guia são estimativas para planeamento, não garantias. São intervalos baseados na quantidade de leitura e no número de blocos de notas de cada aula. Pressupõem:

- Leitura da página da aula e realização dos questionários: 20 a 40 minutos.
- Trabalho com um bloco de notas: 45 a 90 minutos.
- Laboratórios: acrescente 1 a 3 horas.

Não incluem a configuração, a transferência de conjuntos de dados e modelos nem execuções de treino demoradas. O tempo depende do seu hardware.

### Questionários

Cada aula tem um questionário pré-aula e outro pós-aula. São de baixo risco. O primeiro prepara-o para o tema e o segundo ajuda-o a fixar o que aprendeu. Todos os questionários estão na [aplicação de questionários online](https://ff-quizzes.netlify.app/), e cada aula tem uma ligação para o respetivo questionário. Também pode executar a aplicação localmente a partir da `etc/quiz-app` pasta, conforme explica o [README do curso](./README.md#quizzes) .

### O que pode ter custos

- O curso principal, no seu próprio computador, não requer serviços pagos.
- Os percursos com modelos alojados são opcionais e podem gerar cobranças na sua subscrição do Azure. O laboratório de imagens MAI tem um custo por imagem.
- As máquinas GPU na cloud (por exemplo, máquinas virtuais do Azure) também podem gerar custos. Consulte os preços e pare a máquina quando terminar.

## Percurso de aprendizagem

O percurso segue as secções do curso. Em cada tabela, «Faça isto» enumera as atividades da pasta da aula. Os itens assinalados como **Opcionais** ou **Adicionais** podem ser ignorados.

Para cada aula, a rotina indicada nas [etapas de estudo autónomo](./lessons/0-course-setup/setup.md) é eficaz:

1. Faça o questionário antes da aula.
2. Leia a página da lição.
3. Execute um notebook e experimente o desafio nele.
4. Faça o questionário depois da aula.
5. Faça o laboratório ou o trabalho, se existir.

### Etapa 1: Fundamentos (Lições 1 e 2)

**Objetivo:** Compreender o que é a IA, como se desenvolveu e como a IA simbólica representa o conhecimento.

**Pré-requisitos:** Não é necessária qualquer configuração para ler a Lição 1. A Lição 2 inclui notebooks; por isso, conclua primeiro a [configuração](#set-up-your-computer) .

| Ordem | Lição | O que fazer | Frameworks | Tempo estimado |
| -- | -- | -- | -- | -- |
| 1 | [Introdução e história da IA](./lessons/1-Intro/README.md) | Questionários, leitura, desafio. Trabalho (opcional): [Game Jam](./lessons/1-Intro/assignment.md), um pequeno ensaio. | Nenhum | 20 a 40 min, mais cerca de 1 h para o ensaio |
| 2 | [Representação do conhecimento e sistemas especialistas](./lessons/2-Symbolic/README.md) | Questionários, leitura. Notebooks: [Animais](./lessons/2-Symbolic/Animals.ipynb) (sistema especialista), [Ontologia da família](./lessons/2-Symbolic/FamilyOntology.ipynb), [Grafo de conceitos](./lessons/2-Symbolic/MSConceptGraph.ipynb). Trabalho (opcional): [Construir uma ontologia](./lessons/2-Symbolic/assignment.md). | Nenhum | 2 a 4 h para os três notebooks |

**Ponto de controlo.** Pode avançar quando conseguir:

- Explicar a diferença entre IA fraca e IA forte e descrever o Teste de Turing.
- Distinguir a abordagem top-down da abordagem bottom-up à IA.
- Explicar a diferença entre inferência progressiva e regressiva num sistema especialista.
- Descrever o que é uma ontologia e dar um pequeno exemplo.

### Etapa 2: Redes neuronais (Lições 3 a 5)

**Objetivo:** Construir uma rede neuronal à mão e, depois, ver como os frameworks facilitam esse processo. Aprender a identificar o sobreajustamento.

**Pré-requisitos:** Python e Jupyter a funcionar no computador. Escolha já TensorFlow ou PyTorch.

| Ordem | Lição | O que fazer | Frameworks | Tempo estimado |
| -- | -- | -- | -- | -- |
| 3 | [Perceptrão](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Questionários, leitura, [notebook Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laboratório: [classificação multiclasse](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Um notebook | 1 a 2 h; laboratório: +1 a 3 h |
| 4 | [Perceptrão multicamada e criação do nosso próprio framework](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Questionários, leitura, [notebook OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laboratório: [MNIST com o seu próprio framework](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Um notebook | 1 a 2 h; laboratório: +1 a 3 h |
| 5 | [Introdução aos frameworks e ao sobreajustamento](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Questionários, leitura. Uma opção: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow com Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), ou [Keras (de alto nível)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laboratório: [classificação com PyTorch ou TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 a 3 h; laboratório: +1 a 3 h |

A [visão geral da secção](./lessons/3-NeuralNetworks/README.md) apresenta o modelo de um neurónio. Se quiser avançar rapidamente, a Lição 5 diz que pode saltar os notebooks de baixo nível e passar diretamente ao notebook de alto nível.

**Ponto de controlo.** Pode avançar quando conseguir:

- Descrever um neurónio artificial como um conjunto de entradas, pesos e uma função de ativação.
- Explicar pelas suas próprias palavras o que fazem o gradiente descendente e a retropropagação.
- Treinar um modelo com os dígitos MNIST e indicar a sua precisão.
- Dizer como pode detetar o sobreajustamento e indicar uma forma de o reduzir.

### Etapa 3: Visão por computador (Lições 6 a 12, mais extras)

**Objetivo:** Trabalhar com imagens: processá-las, classificá-las, gerá-las, detetar objetos nelas e rotular os seus píxeis.

**Pré-requisitos:** Estar à vontade com os conteúdos do ponto de controlo da Etapa 2. Vários notebooks desta etapa transferem conjuntos de dados ou modelos pré-treinados.

| Ordem | Lição | O que fazer | Frameworks | Tempo estimado |
| -- | -- | -- | -- | -- |
| 6 | [Introdução à visão por computador. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [notebook OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laboratório: [detetar movimento com fluxo ótico](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 a 2 h; laboratório: +1 a 3 h |
| 7 | [Redes neuronais convolucionais](./lessons/4-ComputerVision/07-ConvNets/README.md) | Um notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Leitura: [arquiteturas CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laboratório: [rostos de animais de estimação](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 a 2 h; laboratório: +1 a 3 h |
| 8 | [Redes pré-treinadas e aprendizagem por transferência](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Um notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Leitura: [técnicas de treino](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Extra: [Gato adversarial](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laboratório: [animais de estimação de Oxford](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 a 3 h; laboratório: +1 a 3 h |
| 9 | [Autoencoders e VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Um notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). O trabalho é a tarefa no final do notebook de TensorFlow. | PyTorch, TensorFlow | 1 a 2 h |
| 10 | [Redes adversariais generativas e transferência de estilo](./lessons/4-ComputerVision/10-GANs/README.md) | Um notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Opcional: [transferência de estilo](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 a 3 h |
| 11 | [Deteção de objetos](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Os dois notebooks ensinam coisas diferentes: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) e [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laboratório: [deteção de cabeças](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 a 2 h por notebook; laboratório: +1 a 3 h |
| 12 | [Segmentação semântica. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Um notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laboratório: [segmentação de corpos](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), que requer a transferência manual de um conjunto de dados do Kaggle. | PyTorch, TensorFlow | 1 a 2 h; laboratório: +1 a 3 h |
| Opcional | [Gerar e editar imagens com um modelo de imagens MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [notebook MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Alojado; requer uma conta Azure, tem um custo por imagem e não foi validado em tempo real. Consulte a lição para ver o modelo atual. | Modelo alojado | 1 a 2 h, mais configuração do Azure |
| Extra | [Redes multimodais, CLIP e VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [notebook CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Consulte a lição | 1 a 2 h |

Notas para esta etapa:

- A Lição 15 também propõe [treinar Word2Vec e FastText com Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Treina os seus próprios vetores e compara-os num classificador de notícias. Utilize os [requisitos separados](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) com Python 3.11 ou 3.12.
- O [README da Lição 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) indica que a secção VAE do notebook de TensorFlow utiliza APIs antigas que não são suportadas pelo Keras 3 e aponta para um exemplo de Keras.
- O [README da Lição 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) assinala os artigos sobre YOLO como históricos. Leia-os para conhecer as ideias.
- O laboratório MAI cria e edita imagens. Não as classifica nem deteta, pelo que não substitui as Lições 7 a 12.

**Ponto de controlo.** Pode avançar quando conseguir:

- Carregar uma imagem com OpenCV e aplicar um filtro ou uma operação simples.
- Explicar o que fazem os filtros de uma rede convolucional e o que é uma arquitetura em pirâmide.
- Descrever a aprendizagem por transferência e utilizar uma rede pré-treinada como extrator de características.
- Explicar como um gerador e um discriminador são treinados um contra o outro.
- Definir IoU e supressão não máxima e dizer o que a segmentação acrescenta à deteção.

### Etapa 4: Processamento de linguagem natural (Lições 13 a 20)

**Objetivo:** Converter texto em números, aprender embeddings de palavras e, depois, passar das redes recorrentes aos transformers e aos modelos de linguagem.

**Pré-requisitos:** Leia o [README da secção de NLP](./lessons/5-NLP/README.md) antes de instalar qualquer coisa. Explica as ressalvas relativas às bibliotecas e dá dicas sobre a memória da GPU. Indica que os ficheiros de requisitos das lições são antigos e não devem ser instalados sem alterações.

| Ordem | Lição | O que fazer | Frameworks | Tempo estimado |
| -- | -- | -- | -- | -- |
| 13 | [Representação de texto. BoW e TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Um notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Trabalho: [notebooks](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 a 2 h |
| 14 | [Embeddings. Word2Vec e GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Um notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Trabalho: [notebooks](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 a 2 h |
| 15 | [Modelação da linguagem](./lessons/5-NLP/15-LanguageModeling/README.md) | Um notebook CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laboratório: [treinar um modelo skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 a 2 h; laboratório: +1 a 3 h |
| 16 | [Redes neuronais recorrentes](./lessons/5-NLP/16-RNN/README.md) | Um notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Trabalho: [notebooks](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 a 2 h |
| 17 | [Redes recorrentes generativas](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Um notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laboratório: [geração de texto ao nível das palavras](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 a 2 h; laboratório: +1 a 3 h |
| 18 | [Transformers e BERT](./lessons/5-NLP/18-Transformers/README.md) | Um notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Trabalho: [consulte a lição](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 a 2 h |
| 19 | [Reconhecimento de entidades nomeadas](./lessons/5-NLP/19-NER/README.md) | [notebook NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laboratório: [entidades médicas](./lessons/5-NLP/19-NER/lab/README.md), que requer um conjunto de dados que terá de transferir depois de se registar. | Apenas TensorFlow | 1 a 2 h; laboratório: +1 a 3 h |
| 20 | [Modelos de linguagem de grande dimensão pré-treinados](./lessons/5-NLP/20-LangModels/README.md) | [notebook GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Executa um modelo localmente. A opção alojada descrita na lição é opcional. | Apenas PyTorch | 1 a 2 h |

Notas para esta etapa:

- A Lição 20 menciona vários modelos como parte da história. Estes mostram como o campo se desenvolveu. Para utilizar um modelo alojado atual, consulte a lição e o calendário de descontinuação para o qual esta remete.
- O README da secção de NLP recomenda uma GPU para modelos grandes e dá sugestões para resolver problemas de memória da GPU.

**Ponto de controlo.** Está pronto para avançar quando conseguir:

- Transformar uma frase num vetor de saco de palavras ou TF-IDF e explicar por que razão o TF-IDF reduz o peso das palavras comuns.
- Explicar o que é uma incorporação de palavras e utilizar incorporações pré-treinadas.
- Descrever como uma célula recorrente e uma LSTM se lembram de palavras anteriores.
- Explicar, em termos gerais, a autoatenção e dizer em que difere o BERT de uma rede recorrente.
- Dizer o que mede a perplexidade e qual é a diferença entre um modelo local e um modelo alojado.

### Etapa 5: Outras técnicas (Lições 21 a 23)

**Objetivo:** Conhecer abordagens fora da corrente dominante das redes neuronais: evolução, aprendizagem por recompensa e grupos de agentes.

**Pré-requisitos:** As lições 21 e 23 exigem poucos conhecimentos das etapas anteriores. A lição 22 baseia-se nas lições sobre redes neuronais.

| Ordem | Lição | O que fazer | Frameworks | Tempo estimado |
| -- | -- | -- | -- | -- |
| 21 | [Algoritmos genéticos](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Bloco de notas sobre algoritmos genéticos](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Trabalho prático: [equação diofantina](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Um bloco de notas | 1 a 2 h |
| 22 | [Aprendizagem profunda por reforço](./lessons/6-Other/22-DeepRL/README.md) | Um bloco de notas sobre CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) ou [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Laboratório: [treinar um Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 a 3 h; laboratório: mais 1 a 3 h |
| 23 | [Sistemas multiagente](./lessons/6-Other/23-MultiagentSystems/README.md) | Leitura e modelos NetLogo. Trabalho prático: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Nenhum | 1 a 2 h |

A lição 22 utiliza Gymnasium. Depois de experimentar um bloco de notas sobre gradientes de política ou ator-crítico, compare-o com [Redes Q Profundas em PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), que aprende o valor de cada ação. Reserve tempo adicional para as respetivas 400 épocas de treino. Desenhar o ambiente no ecrã requer bibliotecas adicionais e um ecrã. Os resultados de uma execução com uma semente fixa não demonstram a fiabilidade entre várias execuções.

**Ponto de controlo.** Está pronto para avançar quando conseguir:

- Descrever as etapas de um algoritmo genético: população, seleção, cruzamento e mutação.
- Explicar, pelas suas próprias palavras, o que são uma política e uma recompensa na aprendizagem por reforço.
- Executar um ambiente Gymnasium e descrever o que o agente observa e faz.
- Descrever o que simula um modelo NetLogo e quais são os seus limites.

### Etapa 6: Ética (Lição 24)

**Objetivo:** Aprender os princípios da IA responsável e perceber por que razão são importantes para aquilo que cria.

**Pré-requisitos:** O texto da lição indica que, nesta altura, está quase a terminar o curso, pelo que é mais adequado fazê-la como última lição. Se preferir, pode lê-la mais cedo.

| Ordem | Lição | O que fazer | Frameworks | Tempo estimado |
| -- | -- | -- | -- | -- |
| 24 | [Ética da IA e IA responsável](./lessons/7-Ethics/README.md) | Testes, leitura e o percurso Microsoft Learn associado para estudo autónomo. | Nenhum | 20 a 40 min |

**Ponto de controlo.** Está pronto para terminar o curso quando conseguir:

- Indicar os seis princípios de IA responsável apresentados na lição e dar um exemplo de cada um.
- Explicar por que razão equilibrar os dados, por si só, não garante a equidade.
- Indicar duas ferramentas do Responsible AI Toolbox.

## Sugestões de estudo

1. **Reinicie e execute tudo.** Antes de confiar num bloco de notas, reinicie o kernel e execute todas as células desde o início. A página sobre como executar o curso recomenda este procedimento, porque os resultados antigos não mostram se o código atual funciona.
2. **Altere uma coisa de cada vez.** Muitos blocos de notas incluem desafios que pedem para ajustar o código. Altere uma definição, execute o código e registe o que mudou.
3. **Mantenha um registo de aprendizagem.** Depois de cada lição, escreva três linhas: o que aprendeu, o que não percebeu e o que quer experimentar a seguir.
4. **Faça os testes.** O primeiro teste indica-lhe aquilo a que deve estar atento. O segundo mostra o que reteve.
5. **Escolha um framework.** As lições indicam que pode seguir apenas um framework. Mudar a meio dificulta as comparações.
6. **Utilize uma opção mais pequena se o treino for lento.** O guia de resolução de problemas sugere a utilização de dados de exemplo, e o README de NLP sugere reduzir o tamanho do minibatch quando a memória se esgota. Se não puder esperar, leia os resultados guardados no bloco de notas.
7. **Leia antes de executar.** Reveja o código antes de o executar e não carregue blocos de notas nem ficheiros de modelos de fontes em que não confie.
8. **Mantenha os ambientes separados.** Se uma lição exigir uma versão diferente de uma biblioteca, crie um novo ambiente. Não atualize tudo no ambiente do curso.

## Continue a aprender

### Microsoft Learn

O README do curso inclui ligações para estes módulos e coleções:

- [Coleção Microsoft Learn para este curso](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Introdução à visão por computador com TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Introdução ao processamento de linguagem natural com TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Adote princípios e práticas de IA responsável](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Comece a utilizar aplicações e agentes de IA no Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Desenvolva aplicações de IA generativa no Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Outros currículos

O README do curso indica cursos relacionados da mesma equipa. Estes são bons passos seguintes:

| Se quiser aprender... | Experimente |
| -- | -- |
| Aprendizagem automática clássica | [ML for Beginners](https://aka.ms/ml-beginners) |
| Trabalhar com dados | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| Aplicações de IA generativa | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agentes | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| O Model Context Protocol | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

Consulte a secção «Other Curricula» do [README do curso](./README.md) para ver a lista completa.

### Comunidade

- Junte-se ao [servidor Discord do Microsoft Foundry](https://discord.gg/nTYy5BXMWG) para conhecer outros formandos.
- Coloque perguntas sobre produtos no [fórum de programadores do Microsoft Foundry](https://aka.ms/foundry/forum).
- Participe nas [discussões do curso](https://github.com/microsoft/AI-For-Beginners/discussions) ou [abra um problema](https://github.com/microsoft/AI-For-Beginners/issues) se encontrar um erro.

## Problemas comuns

Estas entradas estão incluídas no [guia de resolução de problemas](./troubleshoot.md). Comece por aí para consultar os passos a seguir.

| Se vir... | Consulte |
| -- | -- |
| `ModuleNotFoundError` erros de ou na importação, ou uma versão incorreta do Python | Problemas com o ambiente Python (item 2) |
| `jupyter: command not found` | Jupyter não está instalado (item 3) |
| Conflitos de versões ou avisos sobre pacotes incompatíveis | Conflitos de versões das dependências (item 4) |
| Uma configuração em falta ou `KeyError` para uma definição | Variáveis de ambiente não definidas (item 5) |
| Um bloco de notas que não abre | O bloco de notas não abre ou não é executado (item 6) |
| O kernel falha ou reinicia, ou fica sem memória | O kernel falha ou bloqueia (item 7) |
| Blocos de notas lentos | Os blocos de notas são executados lentamente (item 8) |
| A clonagem falha | O repositório não é clonado corretamente (item 1) |

Continua com dificuldades? Pesquise primeiro os [problemas existentes](https://github.com/microsoft/AI-For-Beginners/issues) e, em seguida, abra um novo problema com o nome da lição e a mensagem de erro completa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->