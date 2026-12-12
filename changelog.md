# Changelog

This file records notable changes to the English course content, newest first. Translations are completed automatically by [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator), so they are not listed here. When a change is one that learners will notice, add a line under the newest date. [AGENTS.md](./AGENTS.md) explains the rules for changes.

## December 11, 2026

A content refresh. It moves notebooks to current libraries and models, corrects explanations, repairs links, and adds tools that show whether a notebook really ran.

### Models and AI services

- **DALL·E is retired.** [Multi-modal networks](./lessons/X-Extras/X1-MultiModal/README.md) now presents DALL·E as history and describes the image models that replaced it. The Pixray VQGAN+CLIP library is labelled as a historical example.
- **New optional lab.** [Generate and edit images with an MAI image model](./lessons/4-ComputerVision/X1-MAIVision/README.md) is a hosted lab that costs money. It was tested live on one model on 2026-12-11 (generate and edit), and its client does not follow redirects. The live run showed that the service asks a client to wait with a `retry-after-ms` header, so the client now reads it, and a throttled request (HTTP 429) no longer uses up the image budget. The lab's status note lists what was and was not run live. The [computer vision overview](./lessons/4-ComputerVision/README.md), the [GANs lesson](./lessons/4-ComputerVision/10-GANs/README.md) and the multimodal lesson link to it.
- **Two optional Foundry labs.** [Foundry Local](./lessons/X-Extras/X2-FoundryLocal/README.md) runs a small language model on your own computer, with no account and no key, and downloads nothing until you agree. You score the model on 20 labelled questions and let it call a read-only lookup tool. [Microsoft Foundry in the cloud](./lessons/X-Extras/X3-Foundry/README.md) needs an Azure subscription and can cost money. It signs in with Microsoft Entra ID instead of a key, calls a hosted deployment and creates a disposable prompt agent. The cloud lab was tested live once, on 2026-12-11, with one model. Its README lists what was and was not run, and records that this model did not pass the course's six-month lifecycle check, so the lab names no model for you to deploy.
- **Language models.** [Lesson 20](./lessons/5-NLP/20-LangModels/README.md) replaces unverified GPT claims and labels the Write With Transformer link as an older GPT-2 demo. The [NLP overview](./lessons/5-NLP/README.md) no longer presents GPT-3 as the example.
- **Language-model sample.** [The GPT notebook](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb) replaces GPT-1, a 2018 model that cannot follow the few-shot prompts, with the open SmolLM2-360M model. It loads the model in float32, because the bfloat16 checkpoint is extremely slow on a CPU. It says which calls sample and which are greedy, and its saved outputs come from a full run at the short generation lengths that the notebook states.
- **Transformers lesson.** [Lesson 18](./lessons/5-NLP/18-Transformers/README.md) drops the OpenGPT3 wording and uses the canonical BERT identifier.
- **Named entity recognition.** The [lab](./lessons/5-NLP/19-NER/lab/README.md) uses the BiomedBERT model name, and its sample code is fixed.
- **Historical labels.** The old YOLO and RetinaNet Keras repositories in [object detection](./lessons/4-ComputerVision/11-ObjectDetection/README.md) are labelled historical. [Deep reinforcement learning](./lessons/6-Other/22-DeepRL/README.md) fixes the AlphaZero wording and drops the retired Project Bonsai link. The [image classifier example](./examples/03-image-classifier.ipynb) no longer calls MobileNetV2 state of the art.
- **Model lifecycle checks.** [etc/model-preflight](./etc/model-preflight/README.md) adds two checks that record, with dated evidence, whether a hosted model or a Foundry Local alias may be used in a lesson.

### Code that no longer ran

- **Computer vision.** The notebooks for [transfer learning](./lessons/4-ComputerVision/08-TransferLearning/README.md), [autoencoders](./lessons/4-ComputerVision/09-Autoencoders/README.md), [style transfer](./lessons/4-ComputerVision/10-GANs/README.md) and [segmentation](./lessons/4-ComputerVision/12-Segmentation/README.md) use current TorchVision and Keras APIs.
- **Segmentation.** The PyTorch notebook in [lesson 12](./lessons/4-ComputerVision/12-Segmentation/README.md) no longer produces masks that are all foreground.
- **Natural language processing.** The shared `torchnlp.py` helper in lessons 14, 16, 17 and 18 and the notebooks for [embeddings](./lessons/5-NLP/14-Embeddings/README.md), [RNNs](./lessons/5-NLP/16-RNN/README.md), [transformers](./lessons/5-NLP/18-Transformers/README.md) and [named entity recognition](./lessons/5-NLP/19-NER/README.md) fix the BERT inputs, unknown-token handling and the NER evaluation.
- **Lesson 13 without torchtext.** [Text representation](./lessons/5-NLP/13-TextRep/README.md) loads AG News and builds its vocabulary with a standard-library helper, `nlpdata.py`, because torchtext is no longer maintained. Downloads are checked against a hash, downloaded data is ignored by Git, and the helper has offline tests. This is a prototype.
- **Gymnasium.** The CartPole notebooks and the MountainCar lab in [lesson 22](./lessons/6-Other/22-DeepRL/README.md) move from the old `gym` package to Gymnasium. The PyTorch CartPole notebook sets a seed so that its results repeat. The Q-learning notebook keeps a real copy of its best Q-table: `Qbest = Q` only gave the same table a second name, so the animation replayed the final table instead of the best one.
- **Concept graph.** The [ConceptNet notebook](./lessons/2-Symbolic/MSConceptGraph.ipynb) shows request failures instead of hiding them.
- **TensorFlow notebooks for NLP.** The TensorFlow notebooks for [text representation](./lessons/5-NLP/13-TextRep/README.md), [language modelling](./lessons/5-NLP/15-LanguageModeling/README.md), [RNNs](./lessons/5-NLP/16-RNN/README.md) and [text generation](./lessons/5-NLP/17-GenerativeNetworks/README.md) use Keras 3 `TextVectorization`. The embeddings notebook moves to Gensim 4 and Keras 3, the named entity recognition notebook loads its dataset again, and the transformers notebook drops the BERT cells that Keras 3 cannot run.
- **Scratch notebook removed.** `lessons/6-Other/22-DeepRL/tmp.ipynb` is deleted. Nothing linked to it, it imported the old `gym` package, and it used a Keras optimizer argument (`lr`) that Keras 3 rejects.

### Corrections to explanations

- [Introduction](./lessons/1-Intro/README.md): updated voice assistant examples.
- [Symbolic AI](./lessons/2-Symbolic/README.md), [your own framework](./lessons/3-NeuralNetworks/04-OwnFramework/README.md), [PyTorch and Keras](./lessons/3-NeuralNetworks/05-Frameworks/README.md) and [AI ethics](./lessons/7-Ethics/README.md): corrected explanations.
- [Genetic algorithms](./lessons/6-Other/21-GeneticAlgorithms/README.md): the description no longer promises an optimal solution.
- The post-quiz question in the ethics lesson no longer names a single cause of discrimination. This and the two quiz typo fixes below are in the English quiz source, `etc/quiz-src/questions-en.txt`. A maintainer must regenerate the quiz data before the quiz app shows them.
- [CNN architectures](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md): fixed the ResNet variant name and block count.
- [Transfer learning](./lessons/4-ComputerVision/08-TransferLearning/README.md): the model advice is honest about what each model is good for, the pet breed count is correct, and the validation-versus-test wording is fixed in the TensorFlow notebook.
- [Segmentation](./lessons/4-ComputerVision/12-Segmentation/README.md): the PH2 dataset is identified and the scores are explained.
- Embeddings notebooks: GloVe is described correctly, a Word2Vec and GloVe mix-up is fixed, and the accuracy that is measured on training data only is labelled as such.
- The BERT input and training explanations in the PyTorch transformers notebook are restored, and the NER notebook explains held-out evaluation for beginners.
- [Autoencoders](./lessons/4-ComputerVision/09-Autoencoders/README.md): the adversarial autoencoder in the PyTorch notebook never trained its discriminator, because its forward pass skipped the last layer and the update step used the decoder's optimizer. It trains now. The variational autoencoder samples with the standard deviation `exp(0.5 * z_log)` that its loss assumes, the denoiser draws fresh noise for every batch, and the `vae.png` figure has alt text.
- [Your own framework](./lessons/3-NeuralNetworks/04-OwnFramework/README.md): the notebook no longer describes the 0-1 loss backwards. The loss counts mistakes, and its formula, code and plot now agree.
- The PyTorch embeddings notebook really copies the word2vec vectors into the embedding matrix (assigning to the `.data` of one row changed nothing), and the CBoW notebook no longer swaps its train and test sets.
- [Style transfer](./lessons/4-ComputerVision/10-GANs/README.md): the first notebook's image download works on Windows and no longer overwrites the images in the repository, and the notebook casts images to float32 before `preprocess_input`, because uint8 values wrapped around. The second notebook, which used TensorFlow 1 graph code, is rewritten for Keras 3.
- Fixed 15 typos in 8 notebooks, two typos in the English quiz source, the quiz count in the quiz app README, and six small errors in the README tables and the quiz note.

### Accessibility

- Diagrams in the [NLP](./lessons/5-NLP/18-Transformers/README.md) and [segmentation](./lessons/4-ComputerVision/12-Segmentation/README.md) lessons now have descriptions for screen-reader users.
- The notebook links in the [symbolic AI lesson](./lessons/2-Symbolic/README.md) use descriptive link text.

### Links

- Replaced dead links to PyTorch Lightning, the Microsoft Concept Graph and an arXiv paper in the [multi-agent lesson](./lessons/6-Other/23-MultiagentSystems/README.md). Fixed the Dropout anchor in the frameworks lesson. Linked the PH2 paper through its DOI. Added a trailing slash to the ethics quiz links.
- Fixed other dead and moved links in the root README, the mind map and several lesson pages.

### Setup and environment

- The [setup](./lessons/0-course-setup/setup.md) and [how to run](./lessons/0-course-setup/how-to-run.md) guides are updated. The supported Python versions are now stated: Python 3.11 or 3.12, as [troubleshoot.md](./troubleshoot.md) explains.
- `requirements.txt`, `.devcontainer/requirements.txt` and `binder/requirements.txt` add Gymnasium and PyTorch Lightning, and Binder's Keras pin is fixed.
- The root and dev container requirements now pin `transformers` 5.26.0 and `tokenizers` 0.23.3, and none of the three files lists the old `gym` package any more, because no lesson imports it (the lessons use Gymnasium). We installed an earlier version of the root file, which still listed `gym`, in a new Python 3.12 environment (TensorFlow 2.17.0, Keras 3.16.0): `pip check` was clean, two TensorFlow notebooks ran in full, and the first six cells of four more ran. We have not installed the final file as it stands; the resolver check shows that only `promise`, which pip builds from source, has no wheel on Python 3.12. The other TensorFlow notebooks were not run on this stack. The six NLP notebooks that call `tfds.load` need `lessons/5-NLP/requirements-tf.txt` instead: for the pinned TensorFlow 2.17, pip chooses `protobuf` 4.25.9 and `tensorflow-metadata` 1.21.0, and with those two `import tensorflow_datasets` fails (we reproduced this without TensorFlow installed; [troubleshoot.md](./troubleshoot.md) has the error text).
- The README explains the choice between a local and a hosted model route, and how-to-run points to optional language-model extras.
- The environment files (`environment.yml` in the root, `.devcontainer` and `binder`) and the dev container image no longer install torchtext and torchdata. No lesson imports them, and the last torchtext release is built for PyTorch 2.3.0, so keeping it held PyTorch back.
- `lessons/5-NLP/requirements-pytorch.txt` replaces its historical pins with what the notebooks import, and `lessons/5-NLP/requirements-tf.txt` moves to TensorFlow 2.21 and Keras 3. The TensorFlow file no longer lists `transformers`, because Transformers v5 removed its TensorFlow backend and no TensorFlow notebook imports it. It adds `importlib_resources`, which `tensorflow-datasets` imports but declares only for Python below 3.9; without it `tfds.load` fails on a fresh install.

### Testing and evidence

- [etc/notebook-tests](./etc/notebook-tests/README.md) adds a harness that runs notebooks in a fresh kernel and saves executed copies and a JSON report outside the checkout. It comes with regression tests for the NLP helpers and for NER evaluation.
- [etc/compat-check](./etc/compat-check/README.md) is an optional checker. It asks pip's resolver whether each requirement file can be installed from wheels on Python 3.11 to 3.15, on Windows and Linux, and it never installs anything. It ships recorded results, so that its tests run offline, and a draft CI workflow that is kept outside `.github` and is not active.
- The MAI, Foundry Local and hosted Foundry labs each have offline tests. The hosted lab's README says which parts were run against a real service and which were not.
- We ran the offline tests on Windows on several Python releases. The compat-check tests (87) and the model preflight tests (172) pass on Python 3.10 to 3.15, and the Foundry Local lab's tests (62) pass on 3.11 to 3.15. The Foundry Local SDK 2.4.1 also installs and imports on 3.14. The hosted Foundry lab's tests (236) pass on 3.11, 3.12, 3.13 and 3.14; on 3.15 its scripts stop with the version message, as designed. The notebook harness tests (18) and the NLP helper tests (18, one skipped) pass on 3.14 and 3.15.
- We installed `lessons/5-NLP/requirements-pytorch.txt` and `lessons/5-NLP/requirements-tf.txt` into new Python 3.13 environments (`pip check` was clean) and ran the seven PyTorch notebooks and the six TensorFlow Datasets notebooks through their first six code cells. These were smoke runs, not full runs. This check found the missing `importlib_resources` line in the TensorFlow file.

### Documentation

- [AGENTS.md](./AGENTS.md) is rewritten. It now sets the rules for translations (never edited by hand), for models (none deprecated, ideally six months of availability, replace and revalidate) and for evidence.
- [CONTRIBUTING.md](./CONTRIBUTING.md) is rewritten with the same rules and a pull request checklist. [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md), [SUPPORT.md](./SUPPORT.md) and this changelog are new at the root, and there is now a [pull request template](./.github/PULL_REQUEST_TEMPLATE.md).
- Translation feedback now goes to the [Co-op Translator issues](https://github.com/Azure/co-op-translator/issues/new/choose). [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md) explains why, and the in-repository translation form is replaced by a link to that project.
- [study_guide.md](./study_guide.md) is new. It helps a learner pick a path, plan the time for each lesson and tell when they are ready for the next stage, and the README links to it.
- [troubleshoot.md](./troubleshoot.md) no longer sends learners to Azure Notebooks, which Microsoft retired, and recommends notebooks in Azure Machine Learning instead. It also has a new entry for a TensorFlow notebook that seems stuck on a convolution, with the one setting to try and what we measured.
