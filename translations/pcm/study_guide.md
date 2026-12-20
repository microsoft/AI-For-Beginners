# Study Guide

Dis guide go help you plan how you go take go through AI for Beginners course. E show you where to start, wetin to do for each lesson, how much time to plan, and how you go know say you ready for di next stage. E no replace di lessons. Every lesson page and notebook na di correct source of information.

Link check: dem check di links for dis guide on December 11, 2026.

Related pages: di [course README](./README.md), di [troubleshooting guide](./troubleshoot.md), and di [setup guide](./lessons/0-course-setup/setup.md).

## Contents

- [Choose your path](#choose-your-path)
- [Before you start](#before-you-begin)
- [Learning path](#learning-path)
- [Study tips](#study-tips)
- [Continue to learn](#keep-learning)
- [Common problems](#common-problems)

## Choose your path

Choose di row wey sound most like you. You fit change path anytime.

| If you... | Start here | Then |
| -- | -- | -- |
| Just dey start AI | [Lesson 1](./lessons/1-Intro/README.md), then follow di [Learning path](#learning-path) in order | Do one lesson at a time. Do di quizzes and one notebook for each lesson. |
| You no get plenty time | Di [fast track](#fast-track) wey dey below | Come back later for di lessons wey you skip. |
| You don sabi machine learning well | [You don sabi ML?](#already-know-ml) wey dey below | Skim di lessons wey you sabi. Stop make you do di notebooks wey new to you. |
| You no get GPU or cloud account | [No GPU, no cloud account](#no-gpu-no-cloud-account) wey dey below | Start for your computer. You no need account to begin. |
| Choosing between TensorFlow and PyTorch | [TensorFlow or PyTorch?](#tensorflow-or-pytorch) wey dey below | Choose one and stick with am. |
| You wan know about hosted language models | [Local or hosted models](#local-or-hosted-ai-models) wey dey below | Finish di main lessons first. Hosted models na optional. |

### New to AI

1. Read di [Before you start](#before-you-begin) part for dis guide.
2. Optional warm-up: di [examples wey easy for beginners](./examples/README.md) na short programs wey dey work by demself. Check dat page to see di Python version wey e need. Di course notebooks need Python 3.11 or 3.12.
3. Follow di [Learning path](#learning-path) from Lesson 1. Dem plan di course for 12 weeks, around two lessons every week, but you fit take am slower.

### Fast track

Dis order follow one main idea through di course: basics of neural networks, vision, text, language models, and ethics. E skip di symbolic lesson, di lesson on making your own framework, and di later vision lessons.

| Order | Lesson | Why e dey inside di fast track |
| -- | -- | -- |
| 1 | [Lesson 1: Introduction and History of AI](./lessons/1-Intro/README.md) | E teach you di words wey you go need for everything else. |
| 2 | [Lesson 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Your first model wey you fit train. |
| 3 | [Lesson 5: Intro to Frameworks and Overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | E introduce di framework wey you choose and overfitting. |
| 4 | [Lesson 7: Convolutional Neural Networks](./lessons/4-ComputerVision/07-ConvNets/README.md) | Di main idea behind modern image models. |
| 5 | [Lesson 8: Pre-trained Networks and Transfer Learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | To reuse models wey don already dey na how most projects dey start. |
| 6 | [Lesson 13: Text Representation](./lessons/5-NLP/13-TextRep/README.md) | How text dey turn to numbers. |
| 7 | [Lesson 14: Embeddings](./lessons/5-NLP/14-Embeddings/README.md) | Words as vectors. |
| 8 | [Lesson 16: Recurrent Neural Networks](./lessons/5-NLP/16-RNN/README.md) | Models for sequences. |
| 9 | [Lesson 18: Transformers](./lessons/5-NLP/18-Transformers/README.md) | Di architecture wey dey behind current language models. |
| 10 | [Lesson 20: Pre-Trained Large Language Models](./lessons/5-NLP/20-LangModels/README.md) | How to use language model wey dem don train already. |
| 11 | [Lesson 24: AI Ethics and Responsible AI](./lessons/7-Ethics/README.md) | No skip dis one. |

Time estimate to finish di whole sequence: around 12 to 21 hours, no include labs. Dem explain di estimates for [Before you start](#before-you-begin).

### You don sabi ML?

You fit join di course for di middle. Di lessons build on di ideas for Section III (neural networks), so skim Lessons 3 to 5 first. Lesson 5 show di framework notebooks, so you fit quickly understand di TensorFlow or PyTorch style wey di course dey use.

| Wetin you wan do | Start for | Notes |
| -- | -- | -- |
| Computer vision | [Lesson 7: Convolutional Neural Networks](./lessons/4-ComputerVision/07-ConvNets/README.md) | Lesson 6 cover OpenCV image processing. Do am if you never use OpenCV before. |
| Natural language processing | [Lesson 13: Text Representation](./lessons/5-NLP/13-TextRep/README.md) | Read di [NLP section README](./lessons/5-NLP/README.md) first. E list things to watch out for with di libraries. |
| Language models | [Lesson 18: Transformers](./lessons/5-NLP/18-Transformers/README.md), then [Lesson 20](./lessons/5-NLP/20-LangModels/README.md) | Lesson 14 and Lesson 16 give useful background. |
| Reinforcement learning, genetic algorithms or agents | [Section VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Di lessons here dey mostly independent from di rest. |

### No GPU, no cloud account

You fit do di whole course for your own computer. Di [How to run di code](./lessons/0-course-setup/how-to-run.md) page talk say you fit follow am without Azure account, subscription or model API key.

- Start with di early lessons. Dem use small examples.
- Later vision and NLP lessons train bigger models. Di lesson text talk say some tasks "no easy to solve for CPU" (Lesson 8), and di NLP section README recommend GPU for big models. If training dey slow, use smaller option (see [Study tips](#study-tips)) or read di output wey don save for di notebook instead of running am again.
- For native Windows, TensorFlow 2.11 and later no support CUDA GPUs. Di how-to-run page suggest WSL2, Linux, or make you run am on CPU.
- Binder block some web access, so notebooks wey download datasets or models fit fail there.
- Free GPU options dey, like Google Colab, but you no need dem to start.

### TensorFlow or PyTorch?

Most lessons get both versions of di notebook. Lesson 5 talk say you fit choose di framework wey you prefer and only go through di notebooks wey match am. But read at least one version from start to finish, because di notebooks still teach theory.

| Lesson | Wetin dey available |
| -- | -- |
| 2, 3, 4, 6, 21 | No PyTorch or TensorFlow versions. Dis notebooks no import either framework. |
| 5 | PyTorch, TensorFlow with Keras (low level), and Keras (high level). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | One PyTorch notebook and one TensorFlow notebook. |
| 8 | PyTorch and TensorFlow transfer learning. Di "Adversarial Cat" notebook na TensorFlow only. |
| 11 | Two notebooks wey teach different things. Di TensorFlow one cover naive tile approach and bounding box regression for Keras. Di PyTorch one build IoU, non-maximum suppression and Average Precision, then run detector wey dem don train already. Read both. |
| 19 | TensorFlow only. |
| 20 | PyTorch only. |
| 23, 24 | No framework. Lesson 23 use NetLogo. Lesson 24 na reading. |

Check di lesson page before you install anything. For example, di NLP lessons get one requirements file for di PyTorch notebooks and another one for di TensorFlow notebooks, and you need download dataset from Kaggle first before you fit use di TensorFlow named entity recognition notebook.

### Local or hosted AI models

Dis one match di "Choose your route" part of di [course README](./README.md).

| | Local route (start here) | Hosted route (optional) |
| -- | -- | -- |
| Where di model dey run | For your computer | For your own Microsoft Foundry project |
| Wetin you need | No Azure account, subscription or API key | Azure subscription and Microsoft Entra ID sign-in |
| Cost | Your own hardware | You fit need pay for usage |
| Who dey manage di model | You | Di service. E retire models according to schedule wey dem publish. |

Di main lessons no need hosted route. Di example notebook for Lesson 20 run model locally. Di hosted-model lessons na optional: [di MAI image model lab](./lessons/4-ComputerVision/X1-MAIVision/README.md) need Azure account, e cost money for each image and nobody don test am against live service. If you try hosted model, check di [retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) first, and check di lesson for di model wey dey current now.

## Before you start

### Wetin you need to know

- **Python basics.** You suppose fit read short scripts: variables, loops, functions, lists. You no need be expert.
- **Maths wey dem teach for school.** Averages, simple probability, and di idea of graph dey enough to start. Di lessons go explain di rest as dem dey go, including gradient descent.
- **Curiosity.** You go change code and see wetin go happen.

Di course no teach deep mathematics. Di README point to textbook for dat one.

### Set up your computer

1. Read [Getting Started with this Curriculum](./lessons/0-course-setup/setup.md).
2. Follow [How to run di code](./lessons/0-course-setup/how-to-run.md). Di local route use miniconda and environment wey dem name `ai4beg`.
3. Use Python 3.11 or 3.12. Di [troubleshooting guide](./troubleshoot.md) talk say pinned versions of Keras, TensorFlow and Gensim no dey install for older or newer Python releases.
4. Keep lesson dependencies wey no dey work together for separate environments, as di how-to-run page advise.

If you no wan install anything yet, you fit read di lessons for GitHub and look at di outputs wey don save inside di notebooks.

### Wetin di levels for dis guide mean

Di lessons no give demself levels. Dis guide use three labels to help with planning:

| Label | Meaning |
| -- | -- |
| Beginner | Na mostly reading and small code changes. E run quick for laptop. |
| Intermediate | You go train model or work with bigger dataset. Expect to wait. |
| Advanced | Extra libraries, big downloads, or GPU go help plenty. |

### About di time estimates

All di times for dis guide na estimates to help you plan, no be promise. Dem na ranges based on how much reading and how many notebooks di lesson get. Dem assume say:

- To read lesson page and do quizzes: 20 to 40 minutes.
- To work through one notebook: 45 to 90 minutes.
- Labs: add 1 to 3 hours.

Dem no include setup, dataset and model downloads, or long training runs. How long e go take depend on your hardware.

### Quizzes

Each lesson get quiz before lecture and quiz after lecture. Dem no carry big stakes. Di first quiz prepare you for di topic, and di second one help you remember am. All quizzes dey inside di [online quiz app](https://ff-quizzes.netlify.app/), and each lesson link to its own quiz. You fit also run di quiz app locally from di `etc/quiz-app` folder, as di [course README](./README.md#quizzes) explain.

### Wetin fit cost money

- Di main course for your own computer no need paid service.
- Hosted-model routes na optional and fit charge your Azure subscription. Di MAI image lab cost money for each image.
- Cloud GPU machines (for example, Azure virtual machines) fit also charge you. Check di price and stop di machine when you finish.

## Learning path

Di path follow di course sections. For each table, "Do this" list di activities from di lesson folder. You fit skip items wey get mark **Optional** or **Extra** .

For every lesson, di routine for di [self-study steps](./lessons/0-course-setup/setup.md) dey work well:

1. Do quiz wey dey before lecture.
2. Read lesson page.
3. Run notebook, come try challenge wey dey inside am.
4. Do quiz wey dey after lecture.
5. Do lab or assignment, if e dey.

### Stage 1: Foundations (Lessons 1 and 2)

**Goal:** Understand wetin AI be, how e take develop, and how symbolic AI dey represent knowledge.

**Wetin you need first:** You no need set up anything to read Lesson 1. Lesson 2 get notebooks, so finish [setup](#set-up-your-computer) first.

| Order | Lesson | Wetin to do | Frameworks | Time wey e go take |
| -- | -- | -- | -- | -- |
| 1 | [Introduction and History of AI](./lessons/1-Intro/README.md) | Quizzes, reading, challenge. Assignment (optional): [Game Jam](./lessons/1-Intro/assignment.md), one short essay. | None | 20 to 40 min, plus about 1 h for the essay |
| 2 | [Knowledge Representation and Expert Systems](./lessons/2-Symbolic/README.md) | Quizzes, reading. Notebooks: [Animals](./lessons/2-Symbolic/Animals.ipynb) (expert system), [Family Ontology](./lessons/2-Symbolic/FamilyOntology.ipynb), [Concept Graph](./lessons/2-Symbolic/MSConceptGraph.ipynb). Assignment (optional): [Build an Ontology](./lessons/2-Symbolic/assignment.md). | None | 2 to 4 h for all three notebooks |

**Checkpoint.** You ready to continue when you fit:

- Explain the difference between weak AI and strong AI, and describe the Turing Test.
- Tell the difference between top-down approach and bottom-up approach to AI.
- Explain the difference between forward and backward inference for expert system.
- Describe wetin ontology be and give small example.

### Stage 2: Neural networks (Lessons 3 to 5)

**Goal:** Build neural network by hand, then see how frameworks dey make am easier. Learn how to spot overfitting.

**Wetin you need first:** Make Python and Jupyter dey work for your computer. Choose TensorFlow or PyTorch now.

| Order | Lesson | Wetin to do | Frameworks | Time wey e go take |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Quizzes, reading, [Perceptron notebook](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Lab: [multi-class classification](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | One notebook | 1 to 2 h, lab +1 to 3 h |
| 4 | [Multi-Layered Perceptron and Creating our own Framework](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Quizzes, reading, [OwnFramework notebook](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Lab: [MNIST with your own framework](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | One notebook | 1 to 2 h, lab +1 to 3 h |
| 5 | [Intro to Frameworks and Overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Quizzes, reading. Choose one: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow with Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), or [Keras (high level)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Lab: [classification with PyTorch or TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1.5 to 3 h, lab +1 to 3 h |

The [section overview](./lessons/3-NeuralNetworks/README.md) introduce model of neuron. If you wan move fast, Lesson 5 talk say you fit skip the low-level notebooks and go straight to the high-level one.

**Checkpoint.** You ready to continue when you fit:

- Describe artificial neuron as inputs, weights and activation function.
- Explain with your own words wetin gradient descent and backpropagation dey do.
- Train model on MNIST digits and report the accuracy.
- Talk how you fit detect overfitting and name one way to reduce am.

### Stage 3: Computer vision (Lessons 6 to 12, plus extras)

**Goal:** Work with images: process dem, classify dem, generate dem, find objects inside dem and label pixels.

**Wetin you need first:** Make you dey comfortable with Stage 2 checkpoint. Some notebooks for here go download datasets or pre-trained models.

| Order | Lesson | Wetin to do | Frameworks | Time wey e go take |
| -- | -- | -- | -- | -- |
| 6 | [Intro to Computer Vision. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV notebook](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Lab: [detect movement with optical flow](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 to 2 h, lab +1 to 3 h |
| 7 | [Convolutional Neural Networks](./lessons/4-ComputerVision/07-ConvNets/README.md) | One notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) or [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Reading: [CNN architectures](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Lab: [pet faces](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 to 2 h, lab +1 to 3 h |
| 8 | [Pre-trained Networks and Transfer Learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | One notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) or [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Reading: [Training Tricks](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Extra: [Adversarial Cat](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Lab: [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1.5 to 3 h, lab +1 to 3 h |
| 9 | [Autoencoders and VAEs](./lessons/4-ComputerVision/09-Autoencoders/README.md) | One notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) or [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). The assignment na the task wey dey end of the TensorFlow notebook. | PyTorch, TensorFlow | 1 to 2 h |
| 10 | [Generative Adversarial Networks and Style Transfer](./lessons/4-ComputerVision/10-GANs/README.md) | One notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) or [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Optional: [Style Transfer](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1.5 to 3 h |
| 11 | [Object Detection](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Both notebooks dey teach different things: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) and [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Lab: [head detection](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 to 2 h for each notebook, lab +1 to 3 h |
| 12 | [Semantic Segmentation. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | One notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) or [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Lab: [body segmentation](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), wey need you to download dataset manually from Kaggle. | PyTorch, TensorFlow | 1 to 2 h, lab +1 to 3 h |
| Optional | [Generate and edit images with MAI image model](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI notebook](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Dem host am online; e need Azure account, e dey cost money for each image, and dem never validate am live. Check the lesson for the model wey dey current. | Hosted model | 1 to 2 h, plus Azure setup |
| Extra | [Multi-Modal Networks, CLIP and VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP notebook](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Check lesson | 1 to 2 h |

Notes for this stage:

- Lesson 15 still get [training Word2Vec and FastText with Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). E dey train your own vectors and compare dem inside news classifier. Use the [separate requirements](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) with Python 3.11 or 3.12.
- The [Lesson 9 README](./lessons/4-ComputerVision/09-Autoencoders/README.md) talk say the VAE section for the TensorFlow notebook dey use legacy APIs wey Keras 3 no support, and e point to Keras example instead.
- The [Lesson 11 README](./lessons/4-ComputerVision/11-ObjectDetection/README.md) mark the YOLO articles as history. Read dem to understand the ideas.
- The MAI lab dey create and edit images. E no dey classify or detect, so e no replace Lessons 7 to 12.

**Checkpoint.** You ready to continue when you fit:

- Load image with OpenCV and apply simple filter or operation.
- Explain wetin the filters for convolutional network dey do and wetin pyramid architecture be.
- Describe transfer learning and use pre-trained network as feature extractor.
- Explain how generator and discriminator dey train against each other.
- Define IoU and non-maximum suppression, and talk wetin segmentation dey add to detection.

### Stage 4: Natural language processing (Lessons 13 to 20)

**Goal:** Turn text to numbers, learn word embeddings, then move from recurrent networks go transformers and language models.

**Wetin you need first:** Read the [NLP section README](./lessons/5-NLP/README.md) before you install anything. E explain library caveats and tips for GPU memory. E talk say the lesson requirement files na old ones, and make you no install dem as dem be.

| Order | Lesson | Wetin to do | Frameworks | Time wey e go take |
| -- | -- | -- | -- | -- |
| 13 | [Text Representation. BoW and TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | One notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) or [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Assignment: [notebooks](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 to 2 h |
| 14 | [Embeddings. Word2Vec and GloVe](./lessons/5-NLP/14-Embeddings/README.md) | One notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) or [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Assignment: [notebooks](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 to 2 h |
| 15 | [Language Modeling](./lessons/5-NLP/15-LanguageModeling/README.md) | One CBoW notebook: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) or [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Lab: [train skip-gram model](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 to 2 h, lab +1 to 3 h |
| 16 | [Recurrent Neural Networks](./lessons/5-NLP/16-RNN/README.md) | One notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) or [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Assignment: [notebooks](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 to 2 h |
| 17 | [Generative Recurrent Networks](./lessons/5-NLP/17-GenerativeNetworks/README.md) | One notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) or [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Lab: [word-level text generation](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 to 2 h, lab +1 to 3 h |
| 18 | [Transformers and BERT](./lessons/5-NLP/18-Transformers/README.md) | One notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) or [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Assignment: [check the lesson](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 to 2 h |
| 19 | [Named Entity Recognition](./lessons/5-NLP/19-NER/README.md) | [NER notebook](./lessons/5-NLP/19-NER/NER-TF.ipynb). Lab: [medical entities](./lessons/5-NLP/19-NER/lab/README.md), wey need dataset wey you go download after you register. | TensorFlow only | 1 to 2 h, lab +1 to 3 h |
| 20 | [Pre-Trained Large Language Models](./lessons/5-NLP/20-LangModels/README.md) | [GPT notebook](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). E dey run model for your own computer. The hosted option for the lesson no compulsory. | PyTorch only | 1 to 2 h |

Notes for this stage:

- Lesson 20 mention some models as history. Dem show how the field take develop. For current hosted model, check the lesson and the retirement schedule wey e link.
- README for NLP section dey recommend GPU for big models, and e give tips for wahala wey concern GPU memory.

**Checkpoint.** You don ready to move on when you fit:

- Turn sentence to bag-of-words or TF-IDF vector, then talk why TF-IDF dey reduce the weight of common words.
- Explain wetin word embedding be and use embeddings wey dem don train before.
- Describe how recurrent cell and LSTM dey remember words wey come before.
- Explain self-attention for high level and talk how BERT dey different from recurrent network.
- Talk wetin perplexity dey measure, and the difference between local model and hosted model.

### Stage 5: Other techniques (Lessons 21 to 23)

**Goal:** See methods wey dey outside the main neural network approach: evolution, reward learning, and groups of agents.

**Entry:** Lessons 21 and 23 no need much from earlier stages. Lesson 22 dey build on the neural network lessons.

| Order | Lesson | Wetin to do | Frameworks | Estimated time |
| -- | -- | -- | -- | -- |
| 21 | [Genetic Algorithms](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Genetic notebook](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Assignment: [Diophantine equation](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | One notebook | 1 to 2 h |
| 22 | [Deep Reinforcement Learning](./lessons/6-Other/22-DeepRL/README.md) | One CartPole notebook: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) or [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Lab: [train a Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1.5 to 3 h, lab +1 to 3 h |
| 23 | [Multi-Agent Systems](./lessons/6-Other/23-MultiagentSystems/README.md) | Reading and NetLogo models. Assignment: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | None | 1 to 2 h |

Lesson 22 dey use Gymnasium. After you try policy-gradient or actor-critic notebook, compare am with [Deep Q-Networks in PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), wey dey learn the value of each action. Add extra time for the 400 training episodes. To draw the environment for screen, you need extra libraries and display. Results from one run wey use seed no dey prove say e go reliable across different runs.

**Checkpoint.** You don ready to move on when you fit:

- Describe the steps for genetic algorithm: population, selection, crossover, and mutation.
- Explain with your own words wetin policy and reward mean for reinforcement learning.
- Run Gymnasium environment and describe wetin the agent dey observe and do.
- Describe wetin NetLogo model dey simulate and wetin e no fit do.

### Stage 6: Ethics (Lesson 24)

**Goal:** Learn the principles of responsible AI and why dem matter for wetin you dey build.

**Entry:** The lesson text talk say you don nearly finish the course for this point, so e work best as the last lesson. You fit read am earlier if you like.

| Order | Lesson | Wetin to do | Frameworks | Estimated time |
| -- | -- | -- | -- | -- |
| 24 | [AI Ethics and Responsible AI](./lessons/7-Ethics/README.md) | Quizzes, reading, and the Microsoft Learn path wey dem link for self-study. | None | 20 to 40 min |

**Checkpoint.** You don ready to finish the course when you fit:

- Name the six responsible AI principles for the lesson and give one example for each.
- Explain why balancing data by itself no dey guarantee fairness.
- Name two tools from Responsible AI Toolbox.

## Study tips

1. **Restart and run all.** Before you trust notebook, restart the kernel and run every cell from the top. The how-to-run page dey recommend this, because old outputs no show whether the current code dey work.
2. **Change one thing at a time.** Many notebooks get challenges wey ask you to adjust the code. Change one setting, run am, and write down wetin change.
3. **Keep a learning log.** After each lesson, write three lines: wetin you learn, wetin confuse you, and wetin you wan try next.
4. **Do the quizzes.** The first quiz dey tell you wetin to look for. The second one dey show wetin remain for your head.
5. **Pick one framework.** The lessons talk say you fit follow one framework. If you switch for the middle, e go hard to compare.
6. **Use smaller option when training dey slow.** The troubleshooting guide dey suggest make you use sample data, and the NLP README dey suggest smaller minibatch size when memory finish. Read the outputs wey don save for the notebook if you no fit wait.
7. **Read before you run.** Check code before you run am, and no load notebooks or model files from places wey you no trust.
8. **Keep environments separate.** If lesson need different library version, create new environment. No upgrade everything for your course environment.

## Keep learning

### Microsoft Learn

The course README dey link these modules and collections:

- [Microsoft Learn collection for this course](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Introduction to computer vision with TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Introduction to natural language processing with TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Embrace responsible AI principles and practices](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Get started with AI applications and agents on Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Develop generative AI apps in Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Other curricula

The course README list related courses from the same team. These na good next steps:

| If you wan learn... | Try |
| -- | -- |
| Classic machine learning | [ML for Beginners](https://aka.ms/ml-beginners) |
| Working with data | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| Generative AI applications | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agents | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| The Model Context Protocol | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

See the "Other Curricula" section for [course README](./README.md) to see the full list.

### Community

- Join the [Microsoft Foundry Discord server](https://discord.gg/nTYy5BXMWG) to meet other learners.
- Ask questions about products for the [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum).
- Join the [course discussions](https://github.com/microsoft/AI-For-Beginners/discussions) or [open an issue](https://github.com/microsoft/AI-For-Beginners/issues) if you notice mistake.

## Common problems

These entries dey inside the [troubleshooting guide](./troubleshoot.md). Start there to see the steps.

| If you see... | Read |
| -- | -- |
| `ModuleNotFoundError` or import errors, or wrong Python version | Python Environment Issues (item 2) |
| `jupyter: command not found` | Jupyter Not Installed (item 3) |
| Version conflicts or warnings about packages wey no compatible | Dependency Version Conflicts (item 4) |
| Configuration wey dey miss or `KeyError` for one setting | Environment Variables Not Set (item 5) |
| Notebook wey no go open | Notebook Will Not Open or Run (item 6) |
| Kernel dey crash or restart, or you dey run out of memory | Kernel Crashing or Freezing (item 7) |
| Notebooks wey dey slow | Notebooks Running Slowly (item 8) |
| Clone dey fail | Repository Not Cloning Properly (item 1) |

You still dey stuck? First search the [issues wey don already dey](https://github.com/microsoft/AI-For-Beginners/issues) first, then open new issue with the lesson name and the full error message.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->