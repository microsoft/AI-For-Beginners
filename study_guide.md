# Study Guide

This guide helps you plan your way through the AI for Beginners course. It shows where to start, what to do in each lesson, how long to plan, and how to tell that you are ready for the next stage. It does not replace the lessons. Every lesson page and notebook stays the source of truth.

Link check: the links in this guide were checked on December 11, 2026.

Related pages: the [course README](./README.md), the [troubleshooting guide](./troubleshoot.md), and the [setup guide](./lessons/0-course-setup/setup.md).

## Contents

- [Choose your path](#choose-your-path)
- [Before you begin](#before-you-begin)
- [Learning path](#learning-path)
- [Study tips](#study-tips)
- [Keep learning](#keep-learning)
- [Common problems](#common-problems)

## Choose your path

Pick the row that sounds most like you. You can change paths at any time.

| If you are... | Start here | Then |
| -- | -- | -- |
| New to AI | [Lesson 1](./lessons/1-Intro/README.md), then follow the [Learning path](#learning-path) in order | Do one lesson at a time. Do the quizzes and one notebook per lesson. |
| Short on time | The [fast track](#fast-track) below | Return later for the lessons you skipped. |
| Already comfortable with machine learning | [Already know ML?](#already-know-ml) below | Skim the lessons you know. Stop to do the notebooks that are new to you. |
| Without a GPU or a cloud account | [No GPU, no cloud account](#no-gpu-no-cloud-account) below | Start locally. You do not need an account to begin. |
| Choosing between TensorFlow and PyTorch | [TensorFlow or PyTorch?](#tensorflow-or-pytorch) below | Pick one and stay with it. |
| Curious about hosted language models | [Local or hosted models](#local-or-hosted-ai-models) below | Finish the core lessons first. Hosted models are optional. |

### New to AI

1. Read this guide's [Before you begin](#before-you-begin) section.
2. Optional warm-up: the [beginner-friendly examples](./examples/README.md) are short, stand-alone programs. Check that page for the Python version it asks for. The course notebooks need Python 3.11 or 3.12.
3. Follow the [Learning path](#learning-path) from Lesson 1. The course is planned as 12 weeks with about two lessons per week, but you can go slower.

### Fast track

This sequence keeps one thread through the course: neural network basics, vision, text, language models, and ethics. It skips the symbolic lesson, the own-framework lesson and the later vision lessons.

| Order | Lesson | Why it is on the fast track |
| -- | -- | -- |
| 1 | [Lesson 1: Introduction and History of AI](./lessons/1-Intro/README.md) | Gives the vocabulary for everything else. |
| 2 | [Lesson 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Your first trainable model. |
| 3 | [Lesson 5: Intro to Frameworks and Overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Introduces your chosen framework and overfitting. |
| 4 | [Lesson 7: Convolutional Neural Networks](./lessons/4-ComputerVision/07-ConvNets/README.md) | The core idea behind modern image models. |
| 5 | [Lesson 8: Pre-trained Networks and Transfer Learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Reusing existing models is how most projects start. |
| 6 | [Lesson 13: Text Representation](./lessons/5-NLP/13-TextRep/README.md) | How text becomes numbers. |
| 7 | [Lesson 14: Embeddings](./lessons/5-NLP/14-Embeddings/README.md) | Words as vectors. |
| 8 | [Lesson 16: Recurrent Neural Networks](./lessons/5-NLP/16-RNN/README.md) | Models for sequences. |
| 9 | [Lesson 18: Transformers](./lessons/5-NLP/18-Transformers/README.md) | The architecture behind current language models. |
| 10 | [Lesson 20: Pre-Trained Large Language Models](./lessons/5-NLP/20-LangModels/README.md) | Using a pre-trained language model. |
| 11 | [Lesson 24: AI Ethics and Responsible AI](./lessons/7-Ethics/README.md) | Do not skip this one. |

Planning estimate for the whole sequence: about 12 to 21 hours, without labs. The estimates are explained in [Before you begin](#before-you-begin).

### Already know ML?

You can enter the course in the middle. The lessons build on the ideas in Section III (neural networks), so skim Lessons 3 to 5 first. Lesson 5 shows the framework notebooks, so you can pick up the course's TensorFlow or PyTorch style quickly.

| Your goal | Start at | Notes |
| -- | -- | -- |
| Computer vision | [Lesson 7: Convolutional Neural Networks](./lessons/4-ComputerVision/07-ConvNets/README.md) | Lesson 6 covers OpenCV image processing. Do it if you have not used OpenCV. |
| Natural language processing | [Lesson 13: Text Representation](./lessons/5-NLP/13-TextRep/README.md) | Read the [NLP section README](./lessons/5-NLP/README.md) first. It lists library caveats. |
| Language models | [Lesson 18: Transformers](./lessons/5-NLP/18-Transformers/README.md), then [Lesson 20](./lessons/5-NLP/20-LangModels/README.md) | Lesson 14 and Lesson 16 give useful background. |
| Reinforcement learning, genetic algorithms or agents | [Section VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | These lessons are largely independent of the others. |

### No GPU, no cloud account

You can take the whole course on your own computer. The [How to run the code](./lessons/0-course-setup/how-to-run.md) page says that you can follow it without an Azure account, subscription or model API key.

- Start with the early lessons. They use small examples.
- Later vision and NLP lessons train larger models. The lesson text says some tasks "cannot be easily solved on the CPU" (Lesson 8), and the NLP section README recommends a GPU for large models. When training is slow, use a smaller option (see [Study tips](#study-tips)) or read the notebook's saved output instead of re-running it.
- On native Windows, TensorFlow 2.11 and later does not support CUDA GPUs. The how-to-run page suggests WSL2, Linux, or running on CPU.
- Binder blocks some web access, so notebooks that download datasets or models may fail there.
- Free GPU options exist, such as Google Colab, but you do not need them to start.

### TensorFlow or PyTorch?

Most lessons give both versions of a notebook. Lesson 5 says you can choose your preferred framework and only go through the matching notebooks. Do read at least one version in full, because the notebooks also carry theory.

| Lesson | What exists |
| -- | -- |
| 2, 3, 4, 6, 21 | No PyTorch or TensorFlow split. These notebooks do not import either framework. |
| 5 | PyTorch, TensorFlow with Keras (low level), and Keras (high level). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | A PyTorch notebook and a TensorFlow notebook. |
| 8 | PyTorch and TensorFlow transfer learning. The "Adversarial Cat" notebook is TensorFlow only. |
| 11 | Two notebooks that teach different things. The TensorFlow one covers a naive tile approach and bounding box regression in Keras. The PyTorch one builds IoU, non-maximum suppression and Average Precision and runs a pre-trained detector. Read both. |
| 19 | TensorFlow only. |
| 20 | PyTorch only. |
| 23, 24 | No framework. Lesson 23 uses NetLogo. Lesson 24 is reading. |

Check the lesson page before you install anything. For example, the NLP lessons have one requirements file for the PyTorch notebooks and another for the TensorFlow notebooks, and the TensorFlow named entity recognition notebook needs a dataset that you download from Kaggle first.

### Local or hosted AI models

This matches the "Choose your route" section of the [course README](./README.md).

| | Local route (start here) | Hosted route (optional) |
| -- | -- | -- |
| Where the model runs | On your computer | In your own Microsoft Foundry project |
| What you need | No Azure account, subscription or API key | An Azure subscription and a Microsoft Entra ID sign-in |
| Cost | Your own hardware | Usage may cost money |
| Who manages the model | You | The service. It retires models on a published schedule. |

The core lessons do not need the hosted route. Lesson 20's example notebook runs a model locally. The hosted-model lessons are optional: [the MAI image model lab](./lessons/4-ComputerVision/X1-MAIVision/README.md) needs an Azure account, costs money per image and has not been tested against a live service. If you try a hosted model, check the [retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) first and see the lesson for the current model.

## Before you begin

### What you need to know

- **Python basics.** You should be able to read short scripts: variables, loops, functions, lists. You do not need to be an expert.
- **School-level maths.** Averages, simple probability and the idea of a graph are enough to start. The lessons explain the rest as they go, including gradient descent.
- **Curiosity.** You will change code and see what happens.

The course does not teach deep mathematics. The README points to a textbook for that.

### Set up your computer

1. Read [Getting Started with this Curriculum](./lessons/0-course-setup/setup.md).
2. Follow [How to run the code](./lessons/0-course-setup/how-to-run.md). The local route uses miniconda and an environment named `ai4beg`.
3. Use Python 3.11 or 3.12. The [troubleshooting guide](./troubleshoot.md) says the pinned versions of Keras, TensorFlow and Gensim do not install on older or newer Python releases.
4. Keep incompatible lesson dependencies in separate environments, as the how-to-run page advises.

If you prefer not to install anything yet, you can read the lessons on GitHub and look at the saved outputs in the notebooks.

### What the levels mean in this guide

The lessons do not label themselves with levels. This guide uses three labels as a planning aid:

| Label | Meaning |
| -- | -- |
| Beginner | Mostly reading and small code changes. Runs quickly on a laptop. |
| Intermediate | You train a model or work with a larger dataset. Expect waiting. |
| Advanced | Extra libraries, large downloads, or a GPU helps a lot. |

### About the time estimates

All times in this guide are planning estimates, not promises. They are ranges based on how much reading and how many notebooks a lesson has. They assume:

- Reading a lesson page and doing the quizzes: 20 to 40 minutes.
- Working through one notebook: 45 to 90 minutes.
- Labs: add 1 to 3 hours.

They exclude setup, dataset and model downloads, and long training runs. Your time depends on your hardware.

### Quizzes

Each lesson has a pre-lecture quiz and a post-lecture quiz. They are low-stakes. The first quiz prepares you for the topic, and the second helps you remember it. All quizzes are in the [online quiz app](https://ff-quizzes.netlify.app/), and each lesson links to its own. You can also run the quiz app locally from the `etc/quiz-app` folder, as the [course README](./README.md#quizzes) explains.

### What can cost money

- The core course on your own computer needs no paid service.
- Hosted-model routes are optional and may bill your Azure subscription. The MAI image lab costs money per image.
- Cloud GPU machines (for example, Azure virtual machines) can also bill you. Check pricing and stop the machine when you finish.

## Learning path

The path follows the course sections. In each table, "Do this" lists the activities from the lesson folder. Items marked **Optional** or **Extra** can be skipped.

For every lesson, the routine in the [self-study steps](./lessons/0-course-setup/setup.md) works well:

1. Take the pre-lecture quiz.
2. Read the lesson page.
3. Run a notebook, and try the challenge in it.
4. Take the post-lecture quiz.
5. Do the lab or assignment, if there is one.

### Stage 1: Foundations (Lessons 1 and 2)

**Goal:** Understand what AI is, how it developed, and how symbolic AI represents knowledge.

**Entry:** No setup is needed to read Lesson 1. Lesson 2 has notebooks, so finish [setup](#set-up-your-computer) first.

| Order | Lesson | Do this | Frameworks | Estimated time |
| -- | -- | -- | -- | -- |
| 1 | [Introduction and History of AI](./lessons/1-Intro/README.md) | Quizzes, reading, challenge. Assignment (optional): [Game Jam](./lessons/1-Intro/assignment.md), a short essay. | None | 20 to 40 min, plus about 1 h for the essay |
| 2 | [Knowledge Representation and Expert Systems](./lessons/2-Symbolic/README.md) | Quizzes, reading. Notebooks: [Animals](./lessons/2-Symbolic/Animals.ipynb) (expert system), [Family Ontology](./lessons/2-Symbolic/FamilyOntology.ipynb), [Concept Graph](./lessons/2-Symbolic/MSConceptGraph.ipynb). Assignment (optional): [Build an Ontology](./lessons/2-Symbolic/assignment.md). | None | 2 to 4 h for all three notebooks |

**Checkpoint.** Ready to move on when you can:

- Explain the difference between weak AI and strong AI, and describe the Turing Test.
- Tell the top-down approach from the bottom-up approach to AI.
- Explain the difference between forward and backward inference in an expert system.
- Describe what an ontology is and give a small example.

### Stage 2: Neural networks (Lessons 3 to 5)

**Goal:** Build a neural network by hand, then see how frameworks make it easier. Learn to spot overfitting.

**Entry:** Python and Jupyter working on your computer. Choose TensorFlow or PyTorch now.

| Order | Lesson | Do this | Frameworks | Estimated time |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Quizzes, reading, [Perceptron notebook](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Lab: [multi-class classification](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | One notebook | 1 to 2 h, lab +1 to 3 h |
| 4 | [Multi-Layered Perceptron and Creating our own Framework](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Quizzes, reading, [OwnFramework notebook](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Lab: [MNIST with your own framework](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | One notebook | 1 to 2 h, lab +1 to 3 h |
| 5 | [Intro to Frameworks and Overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Quizzes, reading. One of: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow with Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), or [Keras (high level)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Lab: [classification with PyTorch or TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1.5 to 3 h, lab +1 to 3 h |

The [section overview](./lessons/3-NeuralNetworks/README.md) introduces the model of a neuron. If you want to move quickly, Lesson 5 says you can skip the low-level notebooks and go straight to the high-level one.

**Checkpoint.** Ready to move on when you can:

- Describe an artificial neuron as inputs, weights and an activation function.
- Explain in your own words what gradient descent and backpropagation do.
- Train a model on MNIST digits and report its accuracy.
- Say how you can detect overfitting and name one way to reduce it.

### Stage 3: Computer vision (Lessons 6 to 12, plus extras)

**Goal:** Work with images: process them, classify them, generate them, find objects in them and label pixels.

**Entry:** Comfortable with the Stage 2 checkpoint. Several notebooks here download datasets or pre-trained models.

| Order | Lesson | Do this | Frameworks | Estimated time |
| -- | -- | -- | -- | -- |
| 6 | [Intro to Computer Vision. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV notebook](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Lab: [detect movement with optical flow](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 to 2 h, lab +1 to 3 h |
| 7 | [Convolutional Neural Networks](./lessons/4-ComputerVision/07-ConvNets/README.md) | One notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) or [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Reading: [CNN architectures](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Lab: [pet faces](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 to 2 h, lab +1 to 3 h |
| 8 | [Pre-trained Networks and Transfer Learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | One notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) or [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Reading: [Training Tricks](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Extra: [Adversarial Cat](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Lab: [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1.5 to 3 h, lab +1 to 3 h |
| 9 | [Autoencoders and VAEs](./lessons/4-ComputerVision/09-Autoencoders/README.md) | One notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) or [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). The assignment is the task at the end of the TensorFlow notebook. | PyTorch, TensorFlow | 1 to 2 h |
| 10 | [Generative Adversarial Networks and Style Transfer](./lessons/4-ComputerVision/10-GANs/README.md) | One notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) or [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Optional: [Style Transfer](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1.5 to 3 h |
| 11 | [Object Detection](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Both notebooks teach different things: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) and [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Lab: [head detection](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 to 2 h per notebook, lab +1 to 3 h |
| 12 | [Semantic Segmentation. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | One notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) or [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Lab: [body segmentation](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), which needs a manual dataset download from Kaggle. | PyTorch, TensorFlow | 1 to 2 h, lab +1 to 3 h |
| Optional | [Generate and edit images with an MAI image model](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI notebook](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Hosted, needs an Azure account, costs money per image, not live-validated. See the lesson for the current model. | Hosted model | 1 to 2 h, plus Azure setup |
| Extra | [Multi-Modal Networks, CLIP and VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP notebook](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | See lesson | 1 to 2 h |

Notes for this stage:

- Lesson 15 also offers [training Word2Vec and FastText with Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). It trains your own vectors and compares them in a news classifier. Use its [separate requirements](./lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) with Python 3.11 or 3.12.
- The [Lesson 9 README](./lessons/4-ComputerVision/09-Autoencoders/README.md) says the TensorFlow notebook's VAE section uses legacy APIs that Keras 3 does not support, and points to a Keras example instead.
- The [Lesson 11 README](./lessons/4-ComputerVision/11-ObjectDetection/README.md) marks the YOLO articles as historical. Read them for the ideas.
- The MAI lab creates and edits images. It does not classify or detect, so it does not replace Lessons 7 to 12.

**Checkpoint.** Ready to move on when you can:

- Load an image with OpenCV and apply a simple filter or operation.
- Explain what the filters of a convolutional network do and what a pyramid architecture is.
- Describe transfer learning and use a pre-trained network as a feature extractor.
- Explain how a generator and a discriminator train against each other.
- Define IoU and non-maximum suppression, and say what segmentation adds to detection.

### Stage 4: Natural language processing (Lessons 13 to 20)

**Goal:** Turn text into numbers, learn word embeddings, then move from recurrent networks to transformers and language models.

**Entry:** Read the [NLP section README](./lessons/5-NLP/README.md) before you install anything. It explains library caveats and GPU memory tips. It says the lesson requirement files are historical and should not be installed unchanged.

| Order | Lesson | Do this | Frameworks | Estimated time |
| -- | -- | -- | -- | -- |
| 13 | [Text Representation. BoW and TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | One notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) or [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Assignment: [notebooks](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 to 2 h |
| 14 | [Embeddings. Word2Vec and GloVe](./lessons/5-NLP/14-Embeddings/README.md) | One notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) or [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Assignment: [notebooks](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 to 2 h |
| 15 | [Language Modeling](./lessons/5-NLP/15-LanguageModeling/README.md) | One CBoW notebook: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) or [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Lab: [train a skip-gram model](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 to 2 h, lab +1 to 3 h |
| 16 | [Recurrent Neural Networks](./lessons/5-NLP/16-RNN/README.md) | One notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) or [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Assignment: [notebooks](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 to 2 h |
| 17 | [Generative Recurrent Networks](./lessons/5-NLP/17-GenerativeNetworks/README.md) | One notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) or [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Lab: [word-level text generation](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 to 2 h, lab +1 to 3 h |
| 18 | [Transformers and BERT](./lessons/5-NLP/18-Transformers/README.md) | One notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) or [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Assignment: [see the lesson](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 to 2 h |
| 19 | [Named Entity Recognition](./lessons/5-NLP/19-NER/README.md) | [NER notebook](./lessons/5-NLP/19-NER/NER-TF.ipynb). Lab: [medical entities](./lessons/5-NLP/19-NER/lab/README.md), which needs a dataset you download after registering. | TensorFlow only | 1 to 2 h, lab +1 to 3 h |
| 20 | [Pre-Trained Large Language Models](./lessons/5-NLP/20-LangModels/README.md) | [GPT notebook](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). It runs a model locally. The hosted route in the lesson is optional. | PyTorch only | 1 to 2 h |

Notes for this stage:

- Lesson 20 names several models as history. They show how the field developed. For a current hosted model, see the lesson and the retirement schedule it links.
- The NLP section README recommends a GPU for large models, and gives tips for GPU memory problems.

**Checkpoint.** Ready to move on when you can:

- Turn a sentence into a bag-of-words or TF-IDF vector and say why TF-IDF lowers the weight of common words.
- Explain what a word embedding is and use pre-trained embeddings.
- Describe how a recurrent cell, and an LSTM, remembers earlier words.
- Explain self-attention at a high level and say how BERT differs from a recurrent network.
- Say what perplexity measures, and the difference between a local and a hosted model.

### Stage 5: Other techniques (Lessons 21 to 23)

**Goal:** See approaches outside the neural network mainstream: evolution, reward learning and groups of agents.

**Entry:** Lessons 21 and 23 need little from earlier stages. Lesson 22 builds on the neural network lessons.

| Order | Lesson | Do this | Frameworks | Estimated time |
| -- | -- | -- | -- | -- |
| 21 | [Genetic Algorithms](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Genetic notebook](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Assignment: [Diophantine equation](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | One notebook | 1 to 2 h |
| 22 | [Deep Reinforcement Learning](./lessons/6-Other/22-DeepRL/README.md) | One CartPole notebook: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) or [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Lab: [train a Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1.5 to 3 h, lab +1 to 3 h |
| 23 | [Multi-Agent Systems](./lessons/6-Other/23-MultiagentSystems/README.md) | Reading and NetLogo models. Assignment: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | None | 1 to 2 h |

Lesson 22 uses Gymnasium. After trying a policy-gradient or actor-critic notebook, compare it with [Deep Q-Networks in PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), which learns the value of each action. Allow extra time for its 400 training episodes. Drawing the environment on screen needs extra libraries and a display. Results from one seeded run do not establish reliability across runs.

**Checkpoint.** Ready to move on when you can:

- Describe the steps of a genetic algorithm: population, selection, crossover and mutation.
- Explain, in your own words, what a policy and a reward are in reinforcement learning.
- Run a Gymnasium environment and describe what the agent observes and does.
- Describe what a NetLogo model simulates and what its limits are.

### Stage 6: Ethics (Lesson 24)

**Goal:** Learn the principles of responsible AI and why they matter for what you build.

**Entry:** The lesson text says you have almost finished the course at this point, so it works best as the last lesson. You can read it earlier if you like.

| Order | Lesson | Do this | Frameworks | Estimated time |
| -- | -- | -- | -- | -- |
| 24 | [AI Ethics and Responsible AI](./lessons/7-Ethics/README.md) | Quizzes, reading, and the linked Microsoft Learn path for self-study. | None | 20 to 40 min |

**Checkpoint.** Ready to finish the course when you can:

- Name the six principles of responsible AI in the lesson and give an example of each.
- Explain why balancing data alone does not guarantee fairness.
- Name two tools from the Responsible AI Toolbox.

## Study tips

1. **Restart and run all.** Before you trust a notebook, restart the kernel and run every cell from the top. The how-to-run page recommends this, because old outputs do not show whether the current code works.
2. **Change one thing at a time.** Many notebooks have challenges that ask you to tweak the code. Change one setting, run it, and write down what changed.
3. **Keep a learning log.** After each lesson, write three lines: what you learned, what confused you, what you want to try next.
4. **Do the quizzes.** The first quiz tells you what to look for. The second shows what stuck.
5. **Pick one framework.** The lessons say you can follow one framework. Switching in the middle makes comparisons hard.
6. **Use a smaller option when training is slow.** The troubleshooting guide suggests using sample data, and the NLP README suggests a smaller minibatch size when memory runs out. Read the saved outputs in the notebook if you cannot wait.
7. **Read before you run.** Review code before you run it, and do not load notebooks or model files from sources you do not trust.
8. **Keep environments separate.** If a lesson needs a different library version, make a new environment. Do not upgrade everything in your course environment.

## Keep learning

### Microsoft Learn

The course README links these modules and collections:

- [Microsoft Learn collection for this course](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Introduction to computer vision with TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Introduction to natural language processing with TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Embrace responsible AI principles and practices](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Get started with AI applications and agents on Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Develop generative AI apps in Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Other curricula

The course README lists related courses from the same team. These are good next steps:

| If you want to learn... | Try |
| -- | -- |
| Classic machine learning | [ML for Beginners](https://aka.ms/ml-beginners) |
| Working with data | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| Generative AI applications | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agents | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| The Model Context Protocol | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

See the "Other Curricula" section in the [course README](./README.md) for the full list.

### Community

- Join the [Microsoft Foundry Discord server](https://discord.gg/nTYy5BXMWG) to meet other learners.
- Ask product questions in the [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum).
- Join the [course discussions](https://github.com/microsoft/AI-For-Beginners/discussions) or [open an issue](https://github.com/microsoft/AI-For-Beginners/issues) if you find a mistake.

## Common problems

These entries exist in the [troubleshooting guide](./troubleshoot.md). Start there for the steps.

| If you see... | Read |
| -- | -- |
| `ModuleNotFoundError` or import errors, or the wrong Python version | Python Environment Issues (item 2) |
| `jupyter: command not found` | Jupyter Not Installed (item 3) |
| Version conflicts or warnings about incompatible packages | Dependency Version Conflicts (item 4) |
| A missing configuration or `KeyError` for a setting | Environment Variables Not Set (item 5) |
| A notebook that will not open | Notebook Will Not Open or Run (item 6) |
| The kernel dies or restarts, or you run out of memory | Kernel Crashing or Freezing (item 7) |
| Slow notebooks | Notebooks Running Slowly (item 8) |
| Clone fails | Repository Not Cloning Properly (item 1) |

Still stuck? Search the [existing issues](https://github.com/microsoft/AI-For-Beginners/issues) first, then open a new issue with the lesson name and the full error message.
