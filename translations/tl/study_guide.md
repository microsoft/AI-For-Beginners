# Gabay sa Pag-aaral

Tinutulungan ka ng gabay na ito na planuhin ang pag-aaral mo sa kursong AI for Beginners. Ipinapakita nito kung saan magsisimula, ano ang gagawin sa bawat aralin, gaano katagal ang dapat ilaan, at paano malalaman kung handa ka na sa susunod na yugto. Hindi nito pinapalitan ang mga aralin. Nananatiling pangunahing sanggunian ang bawat pahina ng aralin at notebook.

Pagsusuri ng mga link: sinuri ang mga link sa gabay na ito noong Disyembre 11, 2026.

Mga kaugnay na pahina: ang [README ng kurso](./README.md), ang [gabay sa pag-troubleshoot](./troubleshoot.md), at ang [gabay sa pag-setup](./lessons/0-course-setup/setup.md).

## Mga Nilalaman

- [Piliin ang landas mo](#choose-your-path)
- [Bago ka magsimula](#before-you-begin)
- [Landas ng pag-aaral](#learning-path)
- [Mga tip sa pag-aaral](#study-tips)
- [Ipagpatuloy ang pag-aaral](#keep-learning)
- [Mga karaniwang problema](#common-problems)

## Piliin ang landas mo

Piliin ang hanay na pinakanaaangkop sa iyo. Maaari kang magpalit ng landas anumang oras.

| Kung ikaw ay... | Magsimula rito | Pagkatapos |
| -- | -- | -- |
| Bago sa AI | [Aralin 1](./lessons/1-Intro/README.md), pagkatapos ay sundan ang [Landas ng pag-aaral](#learning-path) nang sunod-sunod | Isang aralin lang muna bawat pagkakataon. Sagutan ang mga pagsusulit at gawin ang isang notebook sa bawat aralin. |
| Kapos sa oras | Ang [mabilisang landas](#fast-track) sa ibaba | Balikan sa ibang pagkakataon ang mga araling nilaktawan mo. |
| Pamilyar na sa machine learning | [Alam na ang ML?](#already-know-ml) sa ibaba | Basahin nang pahapyaw ang mga araling alam mo na. Huminto para gawin ang mga notebook na bago sa iyo. |
| Walang GPU o cloud account | [Walang GPU, walang cloud account](#no-gpu-no-cloud-account) sa ibaba | Magsimula nang lokal. Hindi mo kailangan ng account para makapagsimula. |
| Pagpili sa pagitan ng TensorFlow at PyTorch | [TensorFlow o PyTorch?](#tensorflow-or-pytorch) sa ibaba | Pumili ng isa at iyon na ang gamitin. |
| Interesado sa mga naka-host na language model | [Mga lokal o naka-host na modelo](#local-or-hosted-ai-models) sa ibaba | Tapusin muna ang mga pangunahing aralin. Opsyonal ang mga naka-host na modelo. |

### Bago sa AI

1. Basahin ang seksyong [Bago ka magsimula](#before-you-begin) sa gabay na ito.
2. Opsyonal na paghahanda: ang mga [halimbawang angkop para sa mga baguhan](./examples/README.md) ay maiikling programang magkakahiwalay. Tingnan sa pahinang iyon kung anong bersyon ng Python ang kailangan. Nangangailangan ng Python 3.11 o 3.12 ang mga notebook ng kurso.
3. Sundan ang [Landas ng pag-aaral](#learning-path) mula sa Aralin 1. Binalak ang kurso bilang 12 linggo na may humigit-kumulang dalawang aralin bawat linggo, pero maaari kang mag-aral nang mas mabagal.

### Mabilisang landas

Pinananatili ng pagkakasunod-sunod na ito ang iisang daloy sa buong kurso: mga batayan ng neural network, computer vision, teksto, language model, at etika. Nilalaktawan nito ang aralin tungkol sa simbolikong AI, ang aralin sa paggawa ng sariling framework, at ang mga susunod na aralin sa computer vision.

| Pagkakasunod-sunod | Aralin | Bakit kasama sa mabilisang landas |
| -- | -- | -- |
| 1 | [Aralin 1: Panimula at Kasaysayan ng AI](./lessons/1-Intro/README.md) | Itinuturo ang mga terminong kailangan sa lahat ng iba pang aralin. |
| 2 | [Aralin 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Ang una mong modelong maaaring sanayin. |
| 3 | [Aralin 5: Panimula sa mga Framework at Overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Ipinapakilala ang pinili mong framework at ang overfitting. |
| 4 | [Aralin 7: Convolutional Neural Network](./lessons/4-ComputerVision/07-ConvNets/README.md) | Ang pangunahing ideya sa likod ng mga modernong modelo ng larawan. |
| 5 | [Aralin 8: Mga Pre-trained Network at Transfer Learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Karaniwang nagsisimula ang karamihan sa mga proyekto sa muling paggamit ng mga umiiral na modelo. |
| 6 | [Aralin 13: Representasyon ng Teksto](./lessons/5-NLP/13-TextRep/README.md) | Paano nagiging mga numero ang teksto. |
| 7 | [Aralin 14: Embeddings](./lessons/5-NLP/14-Embeddings/README.md) | Mga salita bilang mga vector. |
| 8 | [Aralin 16: Recurrent Neural Network](./lessons/5-NLP/16-RNN/README.md) | Mga modelo para sa mga sequence. |
| 9 | [Aralin 18: Transformer](./lessons/5-NLP/18-Transformers/README.md) | Ang arkitekturang nasa likod ng kasalukuyang mga language model. |
| 10 | [Aralin 20: Mga Pre-trained na Large Language Model](./lessons/5-NLP/20-LangModels/README.md) | Paggamit ng pre-trained na language model. |
| 11 | [Aralin 24: Etika ng AI at Responsableng AI](./lessons/7-Ethics/README.md) | Huwag itong laktawan. |

Tinatayang oras para sa buong pagkakasunod-sunod: humigit-kumulang 12 hanggang 21 oras, hindi kasama ang mga lab. Ipinaliliwanag ang mga pagtatantya sa [Bago ka magsimula](#before-you-begin).

### Alam na ang ML?

Maaari kang magsimula sa gitna ng kurso. Nakabatay ang mga aralin sa mga ideya sa Seksyon III (mga neural network), kaya basahin muna nang pahapyaw ang Aralin 3 hanggang 5. Ipinapakita sa Aralin 5 ang mga notebook para sa framework, para mabilis mong makuha ang estilo ng TensorFlow o PyTorch na ginagamit sa kurso.

| Layunin mo | Magsimula sa | Mga tala |
| -- | -- | -- |
| Computer vision | [Aralin 7: Convolutional Neural Network](./lessons/4-ComputerVision/07-ConvNets/README.md) | Tinuturuan ng Aralin 6 ang pagproseso ng larawan gamit ang OpenCV. Gawin ito kung hindi mo pa nagagamit ang OpenCV. |
| Pagproseso ng natural na wika | [Aralin 13: Representasyon ng Teksto](./lessons/5-NLP/13-TextRep/README.md) | Basahin muna ang [README ng seksyong NLP](./lessons/5-NLP/README.md) Naglalaman ito ng mga paalala tungkol sa mga library. |
| Mga language model | [Aralin 18: Transformer](./lessons/5-NLP/18-Transformers/README.md), pagkatapos ay [Aralin 20](./lessons/5-NLP/20-LangModels/README.md) | Nagbibigay ng kapaki-pakinabang na batayang kaalaman ang Aralin 14 at Aralin 16. |
| Reinforcement learning, genetic algorithm o agent | [Seksyon VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Karamihan sa mga araling ito ay hindi nakadepende sa iba. |

### Walang GPU, walang cloud account

Maaari mong gawin ang buong kurso sa sarili mong computer. Sinasabi sa pahinang [Paano patakbuhin ang code](./lessons/0-course-setup/how-to-run.md) na masusundan mo ito nang walang Azure account, subscription o model API key.

- Magsimula sa mga unang aralin. Gumagamit ang mga ito ng maliliit na halimbawa.
- Nagsasanay ng mas malalaking modelo ang mga susunod na aralin sa computer vision at NLP. Sinasabi sa teksto ng aralin na may ilang gawain na “hindi madaling malulutas sa CPU” (Aralin 8), at inirerekomenda ng README ng seksyong NLP ang GPU para sa malalaking modelo. Kapag mabagal ang pagsasanay, gumamit ng mas maliit na opsyon (tingnan ang [Mga tip sa pag-aaral](#study-tips)) o basahin ang naka-save na output ng notebook sa halip na patakbuhin itong muli.
- Sa katutubong Windows, hindi sinusuportahan ng TensorFlow 2.11 at mas bago ang mga CUDA GPU. Iminumungkahi ng pahinang tungkol sa pagpapatakbo ng code ang WSL2, Linux, o paggamit ng CPU.
- Hinaharangan ng Binder ang ilang web access, kaya maaaring pumalya roon ang mga notebook na nagda-download ng mga dataset o modelo.
- May mga libreng GPU option, gaya ng Google Colab, pero hindi mo kailangan ang mga ito para makapagsimula.

### TensorFlow o PyTorch?

Karamihan sa mga aralin ay may dalawang bersyon ng notebook. Sinasabi sa Aralin 5 na maaari mong piliin ang gusto mong framework at ang mga notebook na katugma lang nito ang gawin. Basahin nang buo ang kahit isang bersyon, dahil naglalaman din ng teorya ang mga notebook.

| Aralin | Mga available |
| -- | -- |
| 2, 3, 4, 6, 21 | Walang paghahati sa PyTorch o TensorFlow. Hindi ini-import ng mga notebook na ito ang alinman sa dalawang framework. |
| 5 | PyTorch, TensorFlow na may Keras (mababang antas), at Keras na (mataas na antas). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Isang PyTorch notebook at isang TensorFlow notebook. |
| 8 | Transfer learning gamit ang PyTorch at TensorFlow. TensorFlow lang ang ginagamit ng notebook na “Adversarial Cat”. |
| 11 | Dalawang notebook na nagtuturo ng magkaibang bagay. Tinutalakay ng TensorFlow notebook ang payak na paraan ng pag-tile at ang regression ng bounding box sa Keras. Binubuo naman ng PyTorch notebook ang IoU, non-maximum suppression at Average Precision, at pinapatakbo nito ang isang pre-trained detector. Basahin ang dalawa. |
| 19 | TensorFlow lang. |
| 20 | PyTorch lang. |
| 23, 24 | Walang framework. NetLogo ang ginagamit sa Aralin 23. Pagbabasa ang Aralin 24. |

Tingnan ang pahina ng aralin bago mag-install ng anuman. Halimbawa, may magkahiwalay na requirements file ang mga aralin sa NLP para sa PyTorch notebook at TensorFlow notebook, at kailangan munang mag-download mula sa Kaggle ng dataset na ginagamit ng TensorFlow notebook para sa pagkilala ng pinangalanang entidad.

### Mga lokal o naka-host na AI model

Katugma ito ng seksyong “Piliin ang ruta mo” sa [README ng kurso](./README.md).

| | Lokal na ruta (magsimula rito) | Naka-host na ruta (opsyonal) |
| -- | -- | -- |
| Kung saan pinapatakbo ang modelo | Sa computer mo | Sa sarili mong Microsoft Foundry project |
| Mga kailangan | Walang Azure account, subscription o API key | Azure subscription at pag-sign in gamit ang Microsoft Entra ID |
| Gastos | Sarili mong hardware | Maaaring may bayad ang paggamit |
| Sino ang namamahala sa modelo | Ikaw | Ang serbisyo. Inaalis nito sa paggamit ang mga modelo ayon sa naka-publikong iskedyul. |

Hindi kailangan ng mga pangunahing aralin ang naka-host na ruta. Lokal na nagpapatakbo ng modelo ang halimbawang notebook sa Aralin 20. Opsyonal ang mga aralin tungkol sa naka-host na modelo: [ang lab tungkol sa MAI image model](./lessons/4-ComputerVision/X1-MAIVision/README.md) ay nangangailangan ng Azure account, may bayad sa bawat larawan, at hindi pa nasubukan sa isang aktibong serbisyo. Kung susubukan mo ang naka-host na modelo, tingnan muna ang [iskedyul ng pag-aalis sa paggamit](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) at tingnan ang aralin para sa kasalukuyang modelo.

## Bago ka magsimula

### Mga kailangang malaman

- **Mga batayan ng Python.** Dapat kaya mong magbasa ng maiikling script: mga variable, loop, function at list. Hindi mo kailangang maging eksperto.
- **Matematika sa antas-paaralan.** Sapat na para makapagsimula ang mga average, payak na probabilidad at ideya ng graph. Ipinapaliwanag ng mga aralin ang iba pang kailangan habang nagpapatuloy, pati ang gradient descent.
- **Pag-uusisa.** Babaguhin mo ang code at pagmamasdan ang mangyayari.

Hindi nagtuturo ng mas malalim na matematika ang kurso. May itinuturong aklat ang README para rito.

### I-setup ang computer mo

1. Basahin ang [Pagsisimula sa Kurikulum na Ito](./lessons/0-course-setup/setup.md).
2. Sundin ang [Paano patakbuhin ang code](./lessons/0-course-setup/how-to-run.md). Gumagamit ang lokal na ruta ng miniconda at environment na pinangalanang `ai4beg`.
3. Gumamit ng Python 3.11 o 3.12. Sinasabi sa [gabay sa pag-troubleshoot](./troubleshoot.md) na hindi nai-install ang mga naka-pin na bersyon ng Keras, TensorFlow at Gensim sa mas luma o mas bagong bersyon ng Python.
4. Ilagay sa magkakahiwalay na environment ang mga dependency ng araling hindi magkatugma, gaya ng ipinapayo sa pahina tungkol sa pagpapatakbo ng code.

Kung ayaw mo pang mag-install ng anuman, maaari mong basahin ang mga aralin sa GitHub at tingnan ang mga naka-save na output sa mga notebook.

### Kahulugan ng mga antas sa gabay na ito

Walang itinalagang antas ang mga aralin. Gumagamit ang gabay na ito ng tatlong label bilang tulong sa pagpaplano:

| Label | Kahulugan |
| -- | -- |
| Baguhan | Kadalasang pagbabasa at maliliit na pagbabago sa code. Mabilis patakbuhin sa laptop. |
| Nasa gitna | Magsasanay ka ng modelo o gagamit ng mas malaking dataset. Asahan ang paghihintay. |
| Mas mataas | Malaki ang maitutulong ng mga karagdagang library, malalaking download o GPU. |

### Tungkol sa mga pagtatantya ng oras

Mga pagtatantya lang para sa pagpaplano ang lahat ng oras sa gabay na ito, hindi mga pangako. Mga saklaw ang mga ito batay sa dami ng babasahin at notebook sa isang aralin. Ipinapalagay na:

- 20 hanggang 40 minuto ang pagbabasa ng pahina ng aralin at pagsagot sa mga pagsusulit.
- 45 hanggang 90 minuto ang paggawa ng isang notebook.
- Magdagdag ng 1 hanggang 3 oras para sa mga lab.

Hindi kasama rito ang pag-setup, pag-download ng mga dataset at modelo, at mahahabang proseso ng pagsasanay. Nakadepende ang oras mo sa hardware mo.

### Mga pagsusulit

May pagsusulit bago ang lektura at pagkatapos ng lektura ang bawat aralin. Hindi mataas ang nakataya rito. Inihahanda ka ng unang pagsusulit sa paksa, at tinutulungan ka ng pangalawa na matandaan ito. Nasa [online na app para sa pagsusulit](https://ff-quizzes.netlify.app/)ang lahat ng pagsusulit, at may link ang bawat aralin papunta sa sarili nitong pagsusulit. Maaari mo ring patakbuhin nang lokal ang app para sa pagsusulit mula sa `etc/quiz-app` folder, gaya ng ipinapaliwanag ng [README ng kurso](./README.md#quizzes) .

### Mga posibleng magastos

- Walang binabayarang serbisyo na kailangan para sa pangunahing kurso sa sarili mong computer.
- Opsyonal ang mga rutang gumagamit ng naka-host na modelo at maaaring singilin sa Azure subscription mo. May bayad sa bawat larawan ang MAI image lab.
- Maaaring may singil din ang mga cloud GPU machine (halimbawa, ang mga Azure virtual machine) . Tingnan ang mga presyo at ihinto ang machine kapag tapos ka na.

## Landas ng pag-aaral

Sinusundan ng landas ang mga seksyon ng kurso. Sa bawat talahanayan, inililista sa “Gawin ito” ang mga aktibidad mula sa folder ng aralin. Maaaring laktawan ang mga may markang **Opsyonal** o **Dagdag** .

Para sa bawat aralin, mainam sundin ang gawain sa [mga hakbang sa sariling pag-aaral](./lessons/0-course-setup/setup.md) :

1. Sagutan ang pagsusulit bago ang lektura.
2. Basahin ang pahina ng aralin.
3. Patakbuhin ang notebook at subukan ang hamon dito.
4. Sagutan ang pagsusulit pagkatapos ng lektura.
5. Gawin ang lab o takdang-aralin, kung mayroon.

### Yugto 1: Mga Batayan (Mga Aralin 1 at 2)

**Layunin:** Unawain kung ano ang AI, kung paano ito umunlad, at kung paano kinakatawan ng symbolic AI ang kaalaman.

**Mga kailangan bago magsimula:** Hindi kailangan ng anumang setup para basahin ang Aralin 1. May mga notebook ang Aralin 2, kaya tapusin muna ang [pag-setup](#set-up-your-computer) bago magpatuloy.

| Pagkakasunod-sunod | Aralin | Gawin ito | Mga framework | Tinatayang oras |
| -- | -- | -- | -- | -- |
| 1 | [Panimula at Kasaysayan ng AI](./lessons/1-Intro/README.md) | Mga pagsusulit, pagbabasa, hamon. Takdang-aralin (opsyonal): [Game Jam](./lessons/1-Intro/assignment.md), isang maikling sanaysay. | Wala | 20 hanggang 40 minuto, dagdag ang humigit-kumulang 1 oras para sa sanaysay |
| 2 | [Representasyon ng Kaalaman at mga Expert System](./lessons/2-Symbolic/README.md) | Mga pagsusulit, pagbabasa. Mga notebook: [Mga Hayop](./lessons/2-Symbolic/Animals.ipynb) (expert system), [Family Ontology](./lessons/2-Symbolic/FamilyOntology.ipynb), [Concept Graph](./lessons/2-Symbolic/MSConceptGraph.ipynb). Takdang-aralin (opsyonal): [Bumuo ng Ontology](./lessons/2-Symbolic/assignment.md). | Wala | 2 hanggang 4 na oras para sa tatlong notebook |

**Pagsusuri.** Handa ka nang magpatuloy kapag kaya mong:

- Ipaliwanag ang pagkakaiba ng mahinang AI at malakas na AI, at ilarawan ang Turing Test.
- Ihambing ang top-down na pamamaraan at bottom-up na pamamaraan sa AI.
- Ipaliwanag ang pagkakaiba ng forward inference at backward inference sa isang expert system.
- Ilarawan kung ano ang ontology at magbigay ng isang payak na halimbawa.

### Yugto 2: Mga neural network (Mga Aralin 3 hanggang 5)

**Layunin:** Bumuo ng neural network nang mano-mano, saka alamin kung paano ito pinadadali ng mga framework. Matutong makapansin ng overfitting.

**Mga kailangan bago magsimula:** Gumagana dapat ang Python at Jupyter sa computer mo. Pumili na ngayon sa TensorFlow o PyTorch.

| Pagkakasunod-sunod | Aralin | Gawin ito | Mga framework | Tinatayang oras |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Mga pagsusulit, pagbabasa, [Perceptron notebook](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Lab: [pag-uuri sa maraming klase](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Isang notebook | 1 hanggang 2 oras, dagdag ang 1 hanggang 3 oras para sa lab |
| 4 | [Multi-Layered Perceptron at Pagbuo ng Sarili Nating Framework](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Mga pagsusulit, pagbabasa, [OwnFramework notebook](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Lab: [MNIST gamit ang sarili mong framework](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Isang notebook | 1 hanggang 2 oras, dagdag ang 1 hanggang 3 oras para sa lab |
| 5 | [Panimula sa mga Framework at Overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Mga pagsusulit, pagbabasa. Pumili ng isa: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow kasama ang Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), o [Keras (mataas na antas)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Lab: [pag-uuri gamit ang PyTorch o TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1.5 hanggang 3 oras, dagdag ang 1 hanggang 3 oras para sa lab |

Ipinapakilala ng [pangkalahatang-ideya ng seksyon](./lessons/3-NeuralNetworks/README.md) ang modelo ng neuron. Kung gusto mong magmadali, sinasabi sa Aralin 5 na maaari mong laktawan ang mga low-level na notebook at dumiretso sa high-level na notebook.

**Pagsusuri.** Handa ka nang magpatuloy kapag kaya mong:

- Ilarawan ang artipisyal na neuron bilang mga input, weight, at activation function.
- Ipaliwanag sa sarili mong pananalita ang ginagawa ng gradient descent at backpropagation.
- Magsanay ng modelo gamit ang mga digit ng MNIST at iulat ang katumpakan nito.
- Sabihin kung paano matutukoy ang overfitting at magbanggit ng isang paraan para mabawasan ito.

### Yugto 3: Computer vision (Mga Aralin 6 hanggang 12, kasama ang mga dagdag na materyal)

**Layunin:** Gumawa gamit ang mga larawan: iproseso, uriin, likhain, hanapin ang mga bagay sa mga ito, at lagyan ng label ang mga pixel.

**Mga kailangan bago magsimula:** Dapat ay komportable ka na sa mga pamantayan sa pagsusuri ng Yugto 2. May ilang notebook dito na nagda-download ng mga dataset o pre-trained na modelo.

| Pagkakasunod-sunod | Aralin | Gawin ito | Mga framework | Tinatayang oras |
| -- | -- | -- | -- | -- |
| 6 | [Panimula sa Computer Vision. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV notebook](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Lab: [tuklasin ang paggalaw gamit ang optical flow](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 hanggang 2 oras, dagdag ang 1 hanggang 3 oras para sa lab |
| 7 | [Convolutional Neural Networks](./lessons/4-ComputerVision/07-ConvNets/README.md) | Isang notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Babasahin: [Mga arkitektura ng CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Lab: [mga mukha ng alagang hayop](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 hanggang 2 oras, dagdag ang 1 hanggang 3 oras para sa lab |
| 8 | [Mga Pre-trained na Network at Transfer Learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Isang notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Babasahin: [Mga Trick sa Pagsasanay](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Dagdag: [Adversarial Cat](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Lab: [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1.5 hanggang 3 oras, dagdag ang 1 hanggang 3 oras para sa lab |
| 9 | [Mga Autoencoder at VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Isang notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Ang takdang-aralin ay ang gawaing nasa dulo ng TensorFlow notebook. | PyTorch, TensorFlow | 1 hanggang 2 oras |
| 10 | [Mga Generative Adversarial Network at Style Transfer](./lessons/4-ComputerVision/10-GANs/README.md) | Isang notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Opsyonal: [Style Transfer](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1.5 hanggang 3 oras |
| 11 | [Pagtukoy ng Bagay](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Magkakaibang bagay ang itinuturo ng dalawang notebook: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) at [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Lab: [pagtukoy ng ulo](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 hanggang 2 oras bawat notebook, dagdag ang 1 hanggang 3 oras para sa lab |
| 12 | [Semantic Segmentation. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Isang notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Lab: [paghahati ng katawan sa mga bahagi](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), na nangangailangan ng manu-manong pag-download ng dataset mula sa Kaggle. | PyTorch, TensorFlow | 1 hanggang 2 oras, dagdag ang 1 hanggang 3 oras para sa lab |
| Opsyonal | [Lumikha at mag-edit ng mga larawan gamit ang modelo ng larawan ng MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI notebook](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Naka-host ito, nangangailangan ng Azure account, may bayad sa bawat larawan, at hindi pa napatunayan nang live. Tingnan sa aralin kung ano ang kasalukuyang modelo. | Naka-host na modelo | 1 hanggang 2 oras, dagdag ang pag-setup ng Azure |
| Dagdag | [Mga Multi-Modal Network, CLIP at VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP notebook](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Tingnan ang aralin | 1 hanggang 2 oras |

Mga tala para sa yugtong ito:

- Iniaalok din sa Aralin 15 ang [pagsasanay ng Word2Vec at FastText gamit ang Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Sinasanay nito ang sarili mong mga vector at inihahambing ang mga ito sa isang classifier ng balita. Gamitin ang [hiwalay na mga requirement](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) nito sa Python 3.11 o 3.12.
- Sinasabi ng [README ng Aralin 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) na gumagamit ang seksiyon ng VAE sa TensorFlow notebook ng mga lumang API na hindi sinusuportahan ng Keras 3, at tumuturo ito sa halimbawang Keras sa halip.
- Itinuturing ng [README ng Aralin 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) na makasaysayan ang mga artikulo tungkol sa YOLO. Basahin ang mga ito para sa mga ideya.
- Lumilikha at nag-e-edit ng mga larawan ang MAI lab. Hindi ito nag-uuri o tumutukoy ng mga bagay, kaya hindi nito pinapalitan ang mga Aralin 7 hanggang 12.

**Pagsusuri.** Handa ka nang magpatuloy kapag kaya mong:

- Mag-load ng larawan gamit ang OpenCV at maglapat dito ng payak na filter o operasyon.
- Ipaliwanag ang ginagawa ng mga filter ng convolutional network at kung ano ang arkitekturang pyramid.
- Ilarawan ang transfer learning at gumamit ng pre-trained na network bilang feature extractor.
- Ipaliwanag kung paano nagsasanay laban sa isa't isa ang generator at discriminator.
- Bigyang-kahulugan ang IoU at non-maximum suppression, at sabihin kung ano ang idinaragdag ng segmentation sa pagtukoy ng bagay.

### Yugto 4: Pagproseso ng natural na wika (Mga Aralin 13 hanggang 20)

**Layunin:** Gawing mga numero ang teksto, matuto ng mga word embedding, at pagkatapos ay lumipat mula sa mga recurrent network tungo sa mga transformer at language model.

**Mga kailangan bago magsimula:** Basahin ang [README ng seksiyon ng NLP](./lessons/5-NLP/README.md) bago ka mag-install ng anuman. Ipinapaliwanag nito ang mga paalala tungkol sa mga library at mga tip sa memorya ng GPU. Sinasabi rin nitong luma na ang mga requirement file ng aralin at hindi dapat i-install nang walang pagbabago.

| Pagkakasunod-sunod | Aralin | Gawin ito | Mga framework | Tinatayang oras |
| -- | -- | -- | -- | -- |
| 13 | [Representasyon ng Teksto. BoW at TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Isang notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Takdang-aralin: [mga notebook](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 hanggang 2 oras |
| 14 | [Mga Embedding. Word2Vec at GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Isang notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Takdang-aralin: [mga notebook](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 hanggang 2 oras |
| 15 | [Pagmomodelo ng Wika](./lessons/5-NLP/15-LanguageModeling/README.md) | Isang CBoW notebook: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Lab: [magsanay ng skip-gram model](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 hanggang 2 oras, dagdag ang 1 hanggang 3 oras para sa lab |
| 16 | [Mga Recurrent Neural Network](./lessons/5-NLP/16-RNN/README.md) | Isang notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Takdang-aralin: [mga notebook](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 hanggang 2 oras |
| 17 | [Mga Generative Recurrent Network](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Isang notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Lab: [paglikha ng teksto sa antas ng salita](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 hanggang 2 oras, dagdag ang 1 hanggang 3 oras para sa lab |
| 18 | [Mga Transformer at BERT](./lessons/5-NLP/18-Transformers/README.md) | Isang notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Takdang-aralin: [tingnan ang aralin](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 hanggang 2 oras |
| 19 | [Pagkilala sa mga Pinangalanang Entidad](./lessons/5-NLP/19-NER/README.md) | [NER notebook](./lessons/5-NLP/19-NER/NER-TF.ipynb). Lab: [mga medikal na entidad](./lessons/5-NLP/19-NER/lab/README.md), na nangangailangan ng dataset na ida-download mo pagkatapos magparehistro. | TensorFlow lamang | 1 hanggang 2 oras, dagdag ang 1 hanggang 3 oras para sa lab |
| 20 | [Mga Pre-trained na Large Language Model](./lessons/5-NLP/20-LangModels/README.md) | [GPT notebook](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Pinapatakbo nito ang isang modelo nang lokal. Opsyonal ang naka-host na paraan sa aralin. | PyTorch lamang | 1 hanggang 2 oras |

Mga tala para sa yugtong ito:

- Binabanggit sa Aralin 20 ang ilang modelo bilang bahagi ng kasaysayan. Ipinakikita ng mga ito kung paano umunlad ang larangan. Para sa kasalukuyang naka-host na modelo, tingnan ang aralin at ang iskedyul ng pagreretiro na naka-link dito.
- Inirerekomenda ng README ng seksyong NLP ang GPU para sa malalaking modelo, at nagbibigay ito ng mga tip para sa mga problema sa memorya ng GPU.

**Checkpoint.** Handa ka nang magpatuloy kapag kaya mong:

- Gawing bag-of-words o TF-IDF vector ang isang pangungusap at ipaliwanag kung bakit pinabababa ng TF-IDF ang bigat ng mga karaniwang salita.
- Ipaliwanag kung ano ang word embedding at gumamit ng mga paunang sinanay na embedding.
- Ilarawan kung paano naaalala ng recurrent cell at LSTM ang mga naunang salita.
- Ipaliwanag sa pangkalahatan ang self-attention at sabihin kung paano naiiba ang BERT sa recurrent network.
- Sabihin kung ano ang sinusukat ng perplexity at ang pagkakaiba ng lokal at naka-host na modelo.

### Yugto 5: Iba pang teknik (Mga Aralin 21 hanggang 23)

**Layunin:** Tingnan ang mga paraang hindi karaniwang gumagamit ng neural network: ebolusyon, pagkatutong batay sa gantimpala, at mga pangkat ng ahente.

**Panimula:** Kaunti lang ang kailangang malaman mula sa mga naunang yugto para sa Mga Aralin 21 at 23. Nakabatay naman ang Aralin 22 sa mga aralin tungkol sa neural network.

| Pagkakasunod-sunod | Aralin | Gawin ito | Mga framework | Tinatayang oras |
| -- | -- | -- | -- | -- |
| 21 | [Mga Genetic Algorithm](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Notebook tungkol sa genetic algorithm](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Takdang-aralin: [Diophantine equation](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Isang notebook | 1 hanggang 2 oras |
| 22 | [Deep Reinforcement Learning](./lessons/6-Other/22-DeepRL/README.md) | Isang notebook tungkol sa CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) o [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Laboratoryo: [sanayin ang isang Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1.5 hanggang 3 oras, laboratoryo +1 hanggang 3 oras |
| 23 | [Mga Multi-Agent System](./lessons/6-Other/23-MultiagentSystems/README.md) | Pagbabasa at mga modelo sa NetLogo. Takdang-aralin: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Wala | 1 hanggang 2 oras |

Gumagamit ang Aralin 22 ng Gymnasium. Pagkatapos subukan ang notebook na gumagamit ng policy-gradient o actor-critic, ihambing ito sa [Deep Q-Networks sa PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), na natututo sa halaga ng bawat aksyon. Maglaan ng dagdag na oras para sa 400 episode ng pagsasanay nito. Nangangailangan ng mga karagdagang library at display ang pagguhit ng kapaligiran sa screen. Hindi sapat ang mga resulta mula sa isang run na may iisang seed upang matiyak ang pagiging maaasahan sa iba't ibang run.

**Checkpoint.** Handa ka nang magpatuloy kapag kaya mong:

- Ilarawan ang mga hakbang ng genetic algorithm: populasyon, pagpili, crossover, at mutation.
- Ipaliwanag sa sarili mong pananalita kung ano ang policy at reward sa reinforcement learning.
- Magpatakbo ng kapaligiran sa Gymnasium at ilarawan ang inoobserbahan at ginagawa ng ahente.
- Ilarawan kung ano ang ginagaya ng isang modelo sa NetLogo at kung ano ang mga limitasyon nito.

### Yugto 6: Etika (Aralin 24)

**Layunin:** Alamin ang mga prinsipyo ng responsableng AI at kung bakit mahalaga ang mga ito sa ginagawa mo.

**Panimula:** Sinasabi sa teksto ng aralin na malapit mo nang matapos ang kurso sa puntong ito, kaya pinakamainam itong gawin bilang huling aralin. Maaari mo rin itong basahin nang mas maaga kung gusto mo.

| Pagkakasunod-sunod | Aralin | Gawin ito | Mga framework | Tinatayang oras |
| -- | -- | -- | -- | -- |
| 24 | [Etika ng AI at Responsableng AI](./lessons/7-Ethics/README.md) | Mga pagsusulit, babasahin, at ang naka-link na Microsoft Learn learning path para sa sariling pag-aaral. | Wala | 20 hanggang 40 minuto |

**Checkpoint.** Handa ka nang tapusin ang kurso kapag kaya mong:

- Banggitin ang anim na prinsipyo ng responsableng AI sa aralin at magbigay ng halimbawa para sa bawat isa.
- Ipaliwanag kung bakit hindi ginagarantiyang magiging patas ang resulta sa pagbabalanse lang ng datos.
- Magbanggit ng dalawang tool mula sa Responsible AI Toolbox.

## Mga tip sa pag-aaral

1. **I-restart at patakbuhin ang lahat.** Bago ka magtiwala sa isang notebook, i-restart ang kernel at patakbuhin ang bawat cell mula sa simula. Inirerekomenda ito ng pahina tungkol sa pagpapatakbo, dahil hindi ipinapakita ng mga lumang output kung gumagana ang kasalukuyang code.
2. **Isang bagay lang ang baguhin sa bawat pagkakataon.** Maraming notebook ang may mga pagsasanay na humihiling sa iyong baguhin ang code. Baguhin ang isang setting, patakbuhin ito, at itala kung ano ang nagbago.
3. **Magtago ng tala sa pag-aaral.** Pagkatapos ng bawat aralin, sumulat ng tatlong linya: ano ang natutuhan mo, ano ang nakalito sa iyo, at ano ang gusto mong subukan sa susunod.
4. **Sagutan ang mga pagsusulit.** Sinasabi sa iyo ng unang pagsusulit kung ano ang dapat pagtuunan. Ipinapakita naman ng ikalawa kung ano ang natandaan mo.
5. **Pumili ng isang framework.** Sinasabi sa mga aralin na maaari kang pumili ng iisang framework. Mahirap gumawa ng paghahambing kapag nagpapalit-palit ka sa kalagitnaan.
6. **Gumamit ng mas maliit na opsyon kapag mabagal ang pagsasanay.** Iminumungkahi ng gabay sa pag-troubleshoot na gumamit ng sample na datos, at iminumungkahi naman ng README ng NLP ang mas maliit na minibatch kapag nauubusan ng memorya. Basahin ang mga naka-save na output sa notebook kung ayaw mong maghintay.
7. **Magbasa muna bago magpatakbo.** Suriin muna ang code bago ito patakbuhin, at huwag mag-load ng mga notebook o model file mula sa mga source na hindi mo pinagkakatiwalaan.
8. **Paghiwa-hiwalayin ang mga environment.** Kung nangangailangan ang isang aralin ng ibang bersyon ng library, gumawa ng bagong environment. Huwag i-upgrade ang lahat sa environment ng kurso mo.

## Patuloy na matuto

### Microsoft Learn

Naka-link sa README ng kurso ang mga module at koleksiyong ito:

- [Koleksiyon sa Microsoft Learn para sa kursong ito](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Panimula sa computer vision gamit ang TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Panimula sa natural language processing gamit ang TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Isabuhay ang mga prinsipyo at gawain ng responsableng AI](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Magsimula sa mga AI application at ahente sa Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Bumuo ng mga generative AI app sa Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Iba pang kurikulum

Nakalista sa README ng kurso ang mga kaugnay na kurso mula sa parehong pangkat. Magagandang susunod na hakbang ang mga ito:

| Kung gusto mong matuto tungkol sa... | Subukan ito |
| -- | -- |
| Klasikong machine learning | [ML para sa mga Baguhan](https://aka.ms/ml-beginners) |
| Paggamit ng datos | [Data Science para sa mga Baguhan](https://aka.ms/datascience-beginners) |
| Mga generative AI application | [Generative AI para sa mga Baguhan](https://github.com/microsoft/generative-ai-for-beginners) |
| Mga ahente | [AI Agents para sa mga Baguhan](https://github.com/microsoft/ai-agents-for-beginners) |
| Model Context Protocol | [MCP para sa mga Baguhan](https://github.com/microsoft/mcp-for-beginners) |

Tingnan ang seksyong "Iba pang kurikulum" sa [README ng kurso](./README.md) para sa buong listahan.

### Komunidad

- Sumali sa [server ng Microsoft Foundry sa Discord](https://discord.gg/nTYy5BXMWG) upang makilala ang iba pang nag-aaral.
- Magtanong tungkol sa produkto sa [Forum ng mga Developer ng Microsoft Foundry](https://aka.ms/foundry/forum).
- Sumali sa [mga talakayan tungkol sa kurso](https://github.com/microsoft/AI-For-Beginners/discussions) o [mag-ulat ng isyu](https://github.com/microsoft/AI-For-Beginners/issues) kung may makita kang pagkakamali.

## Mga karaniwang problema

Makikita ang mga entry na ito sa [gabay sa pag-troubleshoot](./troubleshoot.md). Magsimula roon para sa mga hakbang.

| Kung makita mo ang... | Basahin ang |
| -- | -- |
| `ModuleNotFoundError` mga error sa pag-import, o maling bersyon ng Python | Mga Problema sa Python Environment (aytem 2) |
| `jupyter: command not found` | Hindi Naka-install ang Jupyter (aytem 3) |
| Mga salungatan sa bersyon o babala tungkol sa mga package na hindi magkatugma | Mga Salungatan sa Bersyon ng Dependency (aytem 4) |
| Walang configuration o `KeyError` para sa isang setting | Hindi Naitakda ang mga Environment Variable (aytem 5) |
| Notebook na hindi mabuksan | Hindi Mabuksan o Mapatakbo ang Notebook (aytem 6) |
| Nagsasara o nagre-restart ang kernel, o nauubusan ka ng memorya | Nagka-crash o Nagye-yelo ang Kernel (aytem 7) |
| Mabagal na mga notebook | Mabagal Patakbuhin ang mga Notebook (aytem 8) |
| Nabibigo ang pag-clone | Hindi Maayos ang Pag-clone ng Repository (aytem 1) |

Hindi pa rin malutas? Hanapin muna sa [mga dati nang isyu](https://github.com/microsoft/AI-For-Beginners/issues) at pagkatapos ay magbukas ng bagong isyu kasama ang pangalan ng aralin at buong mensahe ng error.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->