# Changelog

This file records notable changes to the English course content, newest first. Translations are completed automatically by [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator), so they are not listed here. When a change is one that learners will notice, add a line under the newest date. [AGENTS.md](./AGENTS.md) explains the rules for changes.

## December 11, 2026

A content refresh. It moves notebooks to current libraries and models, corrects explanations, repairs links, and adds tools that show whether a notebook really ran.

### Models and AI services

- **DALL·E is retired.** [Multi-modal networks](./lessons/X-Extras/X1-MultiModal/README.md) now presents DALL·E as history and describes the image models that replaced it. The Pixray VQGAN+CLIP library is labelled as a historical example.
- **New optional lab.** [Generate and edit images with an MAI image model](./lessons/4-ComputerVision/X1-MAIVision/README.md) is a hosted lab that costs money. It was tested live on one model on 2026-12-11 (generate and edit), and its client does not follow redirects. The [computer vision overview](./lessons/4-ComputerVision/README.md), the [GANs lesson](./lessons/4-ComputerVision/10-GANs/README.md) and the multimodal lesson link to it.
- **Language models.** [Lesson 20](./lessons/5-NLP/20-LangModels/README.md) replaces unverified GPT claims and labels the Write With Transformer link as an older GPT-2 demo. The [NLP overview](./lessons/5-NLP/README.md) no longer presents GPT-3 as the example.
- **Transformers lesson.** [Lesson 18](./lessons/5-NLP/18-Transformers/README.md) drops the OpenGPT3 wording and uses the canonical BERT identifier.
- **Named entity recognition.** The [lab](./lessons/5-NLP/19-NER/lab/README.md) uses the BiomedBERT model name, and its sample code is fixed.
- **Historical labels.** The old YOLO and RetinaNet Keras repositories in [object detection](./lessons/4-ComputerVision/11-ObjectDetection/README.md) are labelled historical. [Deep reinforcement learning](./lessons/6-Other/22-DeepRL/README.md) fixes the AlphaZero wording and drops the retired Project Bonsai link. The [image classifier example](./examples/03-image-classifier.ipynb) no longer calls MobileNetV2 state of the art.
- **Model lifecycle checks.** [etc/model-preflight](./etc/model-preflight/README.md) adds two checks that record, with dated evidence, whether a hosted model or a Foundry Local alias may be used in a lesson.

### Code that no longer ran

- **Computer vision.** The notebooks for [transfer learning](./lessons/4-ComputerVision/08-TransferLearning/README.md), [autoencoders](./lessons/4-ComputerVision/09-Autoencoders/README.md), [style transfer](./lessons/4-ComputerVision/10-GANs/README.md) and [segmentation](./lessons/4-ComputerVision/12-Segmentation/README.md) use current TorchVision and Keras APIs.
- **Segmentation.** The PyTorch notebook in [lesson 12](./lessons/4-ComputerVision/12-Segmentation/README.md) no longer produces masks that are all foreground.
- **Natural language processing.** The shared `torchnlp.py` helper in lessons 14, 16, 17 and 18 and the notebooks for [embeddings](./lessons/5-NLP/14-Embeddings/README.md), [RNNs](./lessons/5-NLP/16-RNN/README.md), [transformers](./lessons/5-NLP/18-Transformers/README.md) and [named entity recognition](./lessons/5-NLP/19-NER/README.md) fix the BERT inputs, unknown-token handling and the NER evaluation.
- **Lesson 13 without torchtext.** [Text representation](./lessons/5-NLP/13-TextRep/README.md) loads AG News and builds its vocabulary with a standard-library helper, `nlpdata.py`, because torchtext is no longer maintained. Downloads are checked against a hash, downloaded data is ignored by Git, and the helper has offline tests. This is a prototype.
- **Gymnasium.** The CartPole notebooks and the MountainCar lab in [lesson 22](./lessons/6-Other/22-DeepRL/README.md) move from the old `gym` package to Gymnasium.
- **Concept graph.** The [ConceptNet notebook](./lessons/2-Symbolic/MSConceptGraph.ipynb) shows request failures instead of hiding them.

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
- The README explains the choice between a local and a hosted model route, and how-to-run points to optional language-model extras.

### Testing and evidence

- [etc/notebook-tests](./etc/notebook-tests/README.md) adds a harness that runs notebooks in a fresh kernel and saves executed copies and a JSON report outside the checkout. It comes with regression tests for the NLP helpers and for NER evaluation.

### Documentation

- [AGENTS.md](./AGENTS.md) is rewritten. It now sets the rules for translations (never edited by hand), for models (none deprecated, ideally six months of availability, replace and revalidate) and for evidence.
- [CONTRIBUTING.md](./CONTRIBUTING.md) is rewritten with the same rules and a pull request checklist. [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md), [SUPPORT.md](./SUPPORT.md) and this changelog are new at the root, and there is now a [pull request template](./.github/PULL_REQUEST_TEMPLATE.md).
- Translation feedback now goes to the [Co-op Translator issues](https://github.com/Azure/co-op-translator/issues/new/choose). [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md) explains why, and the in-repository translation form is replaced by a link to that project.
