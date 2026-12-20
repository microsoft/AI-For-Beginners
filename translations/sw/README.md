[![Leseni ya GitHub](https://img.shields.io/github/license/microsoft/AI-For-Beginners.svg)](https://github.com/microsoft/AI-For-Beginners/blob/main/LICENSE)
[![Wachangiaji wa GitHub](https://img.shields.io/github/contributors/microsoft/AI-For-Beginners.svg)](https://GitHub.com/microsoft/AI-For-Beginners/graphs/contributors/)
[![Masuala ya GitHub](https://img.shields.io/github/issues/microsoft/AI-For-Beginners.svg)](https://GitHub.com/microsoft/AI-For-Beginners/issues/)
[![Maombi ya kuvuta ya GitHub](https://img.shields.io/github/issues-pr/microsoft/AI-For-Beginners.svg)](https://GitHub.com/microsoft/AI-For-Beginners/pulls/)
[![Tunakaribisha maombi ya kuvuta](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Watazamaji wa GitHub](https://img.shields.io/github/watchers/microsoft/AI-For-Beginners.svg?style=social&label=Watch)](https://GitHub.com/microsoft/AI-For-Beginners/watchers/)
[![Fork za GitHub](https://img.shields.io/github/forks/microsoft/AI-For-Beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/AI-For-Beginners/network/)
[![Nyota za GitHub](https://img.shields.io/github/stars/microsoft/AI-For-Beginners.svg?style=social&label=Star)](https://GitHub.com/microsoft/AI-For-Beginners/stargazers/)
[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)
[![Gitter](https://badges.gitter.im/Microsoft/ai-for-beginners.svg)](https://gitter.im/Microsoft/ai-for-beginners?utm_source=badge&utm_medium=badge&utm_campaign=pr-badge)

[![Discord ya Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

# Akili Bandia kwa Wanaoanza - Mtaala

|![Mchoro wa kumbukumbu wagirlie_mac https://twitter.com/girlie_mac](https://github.com/microsoft/AI-For-Beginners/raw/main/lessons/sketchnotes/ai-overview.png)|
|:---:|
| Akili Bandia kwa Wanaoanza - _Mchoro wa kumbukumbu wa [@girlie_mac](https://twitter.com/girlie_mac)_ |

Chunguza ulimwengu wa **Akili Bandia** (AI) kwa mtaala wetu wa wiki 12, masomo 24!  Unajumuisha masomo ya vitendo, maswali ya kujipima na maabara. Mtaala huu ni rafiki kwa wanaoanza na unashughulikia zana kama TensorFlow na PyTorch, pamoja na maadili katika AI

Hujui pa kuanzia? [Mwongozo wa masomo](./study_guide.md) unakusaidia kuchagua njia (mgeni katika AI, njia ya haraka, bila GPU, TensorFlow au PyTorch), unaonyesha muda wa kupanga kwa kila hatua na kuorodhesha matatizo ya kawaida.


### 🌐 Usaidizi wa Lugha Nyingi

#### Tafsiri zinazodumishwa kwa kutumia [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Kiarabu](../ar/README.md) | [Kibengali](../bn/README.md) | [Kibulgaria](../bg/README.md) | [Kiburma (Myanmar)](../my/README.md) | [Kichina (Rahisi)](../zh-CN/README.md) | [Kichina (Jadi, Hong Kong)](../zh-HK/README.md) | [Kichina (Jadi, Macau)](../zh-MO/README.md) | [Kichina (Jadi, Taiwan)](../zh-TW/README.md) | [Kikroatia](../hr/README.md) | [Kicheki](../cs/README.md) | [Kidenmaki](../da/README.md) | [Kiholanzi](../nl/README.md) | [Kiestonia](../et/README.md) | [Kifini](../fi/README.md) | [Kifaransa](../fr/README.md) | [Kijerumani](../de/README.md) | [Kigiriki](../el/README.md) | [Kiebrania](../he/README.md) | [Kihindi](../hi/README.md) | [Kihungaria](../hu/README.md) | [Kiindonesia](../id/README.md) | [Kiitalia](../it/README.md) | [Kijapani](../ja/README.md) | [Kikannada](../kn/README.md) | [Kikambodia](../km/README.md) | [Kikorea](../ko/README.md) | [Kilithuania](../lt/README.md) | [Kimalesia](../ms/README.md) | [Kimalayalam](../ml/README.md) | [Kimarathi](../mr/README.md) | [Kinepali](../ne/README.md) | [Pidgin ya Nigeria](../pcm/README.md) | [Kinorwe](../no/README.md) | [Kiajemi (Kiajemi)](../fa/README.md) | [Kipolandi](../pl/README.md) | [Kireno (Brazili)](../pt-BR/README.md) | [Kireno (Ureno)](../pt-PT/README.md) | [Kipunjabi (Gurmukhi)](../pa/README.md) | [Kiromania](../ro/README.md) | [Kirusi](../ru/README.md) | [Kiserbia (Kiriliki)](../sr/README.md) | [Kislovakia](../sk/README.md) | [Kislovenia](../sl/README.md) | [Kihispania](../es/README.md) | [Kiswahili](./README.md) | [Kiswidi](../sv/README.md) | [Kitagalogi (Kifilipino)](../tl/README.md) | [Kitamil](../ta/README.md) | [Kitelugu](../te/README.md) | [Kithai](../th/README.md) | [Kituruki](../tr/README.md) | [Kiukreni](../uk/README.md) | [Kiurdu](../ur/README.md) | [Kivietinamu](../vi/README.md)

> **Pendelea Kusanidi Nakala Kwenye Kompyuta Yako?**
>
> Hazina hii ina tafsiri za lugha zaidi ya 50, ambazo huongeza kwa kiasi kikubwa ukubwa wa upakuaji. Ili kunakili bila tafsiri, tumia uchukuaji fiche:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AI-For-Beginners.git
> cd AI-For-Beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AI-For-Beginners.git
> cd AI-For-Beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Hii inakupa kila kitu unachohitaji ili kukamilisha kozi kwa upakuaji wa haraka zaidi.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Ikiwa ungependa kuungwa mkono kwa tafsiri za lugha za ziada, zimeorodheshwa [hapa](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**

Tafsiri zinakamilishwa kiotomatiki na Microsoft Co-op Translator, kwa hivyo tafadhali usizihariri wewe mwenyewe. Ukipata tatizo katika lugha fulani, [fungua suala katika Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose). Ikiwa kosa liko kwenye maandishi ya Kiingereza, lirekebishe hapa na tafsiri zitafuatia.

## Jiunge na Jumuiya
[![Discord ya Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

## 🤝 Kuchangia

Tunakaribisha michango kutoka kwa jumuiya! Iwe unarekebisha makosa ya uchapaji, unaboresha nyaraka au unaongeza mifano mipya, msaada wako unaufanya mtaala huu uwe bora kwa kila mtu. Tazama [CONTRIBUTING.md](CONTRIBUTING.md) mwongozo wa kuanza.

## Utajifunza nini

**[Ramani ya Akili ya Kozi](http://soshnikov.com/courses/ai-for-beginners/mindmap.html)**

Katika mtaala huu, utajifunza:

* Mbinu mbalimbali za Akili Bandia, ikiwemo mbinu ya kawaida ya alama za kimantiki yenye **Uwakilishaji wa Maarifa** na hoja za kimantiki ([GOFAI](https://en.wikipedia.org/wiki/Symbolic_artificial_intelligence)).
* **Mitandao ya Neuroni** na **Kujifunza kwa Kina**, ambavyo viko kiini cha AI ya kisasa. Tutaonyesha dhana zilizo nyuma ya mada hizi muhimu kwa kutumia msimbo katika mifumo miwili maarufu zaidi - [TensorFlow](http://Tensorflow.org) na [PyTorch](http://pytorch.org).
* **Miundo ya Mitandao ya Neuroni** ya kufanya kazi na picha na maandishi. Tutashughulikia miundo ya hivi karibuni, lakini huenda tusiwe na maelezo ya kutosha kuhusu teknolojia za kisasa zaidi.
* Mbinu zisizo maarufu sana za AI, kama vile **Algoriti za Kijenetiki** na **Mifumo ya Mawakala Wengi**.

Mambo ambayo hatutashughulikia katika mtaala huu:

> [Pata nyenzo zote za ziada za kozi hii katika mkusanyiko wetu wa Microsoft Learn](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0?WT.mc_id=academic-77998-bethanycheum)

* Matumizi ya **AI katika Biashara**. Fikiria kuchukua [Utangulizi wa AI kwa watumiaji wa biashara](https://docs.microsoft.com/learn/paths/introduction-ai-for-business-users/?WT.mc_id=academic-77998-bethanycheum) njia ya kujifunza kwenye Microsoft Learn, au [Shule ya Biashara ya AI](https://www.microsoft.com/en-us/ai/ai-business-school/?WT.mc_id=academic-77998-bethanycheum), iliyotengenezwa kwa ushirikiano na [INSEAD](https://www.insead.edu/).
* **Kujifunza kwa Mashine kwa Kawaida**, ambako kumeelezwa vizuri katika [Mtaala wetu wa Kujifunza kwa Mashine kwa Wanaoanza](http://github.com/Microsoft/ML-for-Beginners).
* Matumizi ya AI ya vitendo yaliyoundwa kwa kutumia **[Zana za Foundry](https://azure.microsoft.com/en-us/products/ai-foundry/tools?WT.mc_id=academic-77998-bethanycheum)** (zamani ziliitwa Azure Cognitive Services). Kwa hili, tunapendekeza uanze na moduli za Microsoft Learn kuhusu [uoni wa kompyuta](https://learn.microsoft.com/en-us/training/paths/insight-visual-data/?WT.mc_id=academic-77998-bethanycheum), [uchakataji wa lugha asilia](https://learn.microsoft.com/en-us/training/paths/develop-language-solutions-azure-ai/?WT.mc_id=academic-77998-bethanycheum), **[programu za AI zalishi katika Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/?WT.mc_id=academic-77998-bethanycheum)** na nyinginezo.
* Mifumo Mahususi ya ML ya **Wingu**, kama vile [Azure Machine Learning](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-bethanycheum), [Microsoft Fabric](https://learn.microsoft.com/en-us/training/paths/get-started-fabric/?WT.mc_id=academic-77998-bethanycheum), au [Azure Databricks](https://docs.microsoft.com/learn/paths/data-engineer-azure-databricks?WT.mc_id=academic-77998-bethanycheum). Fikiria kutumia [Jenga na uendeshe suluhisho za kujifunza kwa mashine kwa kutumia Azure Machine Learning](https://docs.microsoft.com/learn/paths/build-ai-solutions-with-azure-ml-service/?WT.mc_id=academic-77998-bethanycheum) na [Jenga na Uendeshe Suluhisho za Kujifunza kwa Mashine kwa Kutumia Azure Databricks](https://docs.microsoft.com/learn/paths/build-operate-machine-learning-solutions-azure-databricks/?WT.mc_id=academic-77998-bethanycheum) njia za kujifunza.
* **AI ya Mazungumzo** na **Roboti za Mazungumzo**. Kuna njia tofauti ya kujifunza ya [Unda suluhisho za AI ya mazungumzo](https://docs.microsoft.com/learn/paths/create-conversational-ai-solutions/?WT.mc_id=academic-77998-bethanycheum) , na pia unaweza kurejelea [makala hii ya blogu](https://soshnikov.com/azure/hello-bot-conversational-ai-on-microsoft-platform/) kwa maelezo zaidi.
* **Hisabati ya Kina** inayohusu kujifunza kwa kina. Kwa hili, tunapendekeza [Deep Learning](https://www.amazon.com/Deep-Learning-Adaptive-Computation-Machine/dp/0262035618) kilichoandikwa na Ian Goodfellow, Yoshua Bengio na Aaron Courville, ambacho pia kinapatikana mtandaoni katika [https://www.deeplearningbook.org/](https://www.deeplearningbook.org/).

Kwa utangulizi rahisi wa _AI katika Wingu_ mada, unaweza kufuata [Anza kutumia programu na mawakala wa AI kwenye Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/?WT.mc_id=academic-77998-bethanycheum) Njia ya Kujifunza.

### Chagua njia yako: miundo ya AI ya ndani au inayopangishwa

Masomo yameundwa ili yaendeshwe kwenye kompyuta yako mwenyewe kwa kutumia zana zisizolipishwa zilizo katika [Jinsi ya kuendesha msimbo](./lessons/0-course-setup/how-to-run.md). **Njia hiyo haihitaji akaunti ya Azure, usajili au ufunguo wa API wa modeli.** Ikiwa ungependa pia kujaribu modeli ya lugha sambamba na masomo, kuna njia mbili za hiari:

| Tofauti ni zipi | Njia ya ndani (anza hapa) | Njia inayopangishwa (hiari) |
| -- | -- | -- |
| Mahali modeli inapoendeshwa | Kwenye kompyuta yako mwenyewe | Katika mradi wako wa Microsoft Foundry, kama *usambazaji* (mwishopeo wa modeli wenye jina unaouunda na kuuita kwa jina) |
| Unachohitaji | Hakuna akaunti ya Azure, usajili au ufunguo wa API | Usajili wa Azure na kuingia kwa kutumia Microsoft Entra ID (Huduma ya utambulisho ya Azure); matumizi yanaweza kugharimu pesa |
| Nani anayetunza modeli | Wewe | Huduma ndiyo huitunza, na huondoa modeli kulingana na [ratiba iliyochapishwa ya kuondoa modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| Mahali pa kuanzia | [Nyongeza ya Foundry Local](./lessons/X-Extras/X2-FoundryLocal/README.md) | [Nyongeza ya Microsoft Foundry](./lessons/X-Extras/X3-Foundry/README.md) |

Tofauti kwa sentensi moja: modeli ya ndani huendeshwa kwenye maunzi unayodhibiti, ilhali modeli inayopangishwa huendeshwa kwenye huduma ya wingu inayosimamia maunzi na mzunguko wa maisha wa modeli na inaweza kutoza usajili wako. Masomo hayategemei nyongeza zozote kati ya hizo. Modeli za zamani zinazotajwa kwenye masomo ni mifano ya kihistoria inayoonyesha jinsi nyanja hii ilivyokua, wala si mapendekezo ya modeli ya kutumia leo.

# Yaliyomo

|     |                                                                 Kiungo cha Somo                                                                  |                                           PyTorch/Keras/TensorFlow                                          | Maabara                                                            |
| :-: | :------------------------------------------------------------------------------------------------------------------------------------------: | :---------------------------------------------------------------------------------------------: | ------------------------------------------------------------------------------ |
| 0  |                                 [Usanidi wa Kozi](./lessons/0-course-setup/setup.md)                                 |                      [Sanidi Mazingira Yako ya Uendelezaji](./lessons/0-course-setup/how-to-run.md)                       |   |
| I  |               [**Utangulizi wa AI**](./lessons/1-Intro/README.md)      | | |
| 01  |       [Utangulizi na Historia ya AI](./lessons/1-Intro/README.md)       |           -                            | -  |
| II |              **AI ya Alama za Kimantiki**              | | |
| 02  |       [Uwakilishaji wa Maarifa na Mifumo ya Kitaalamu](./lessons/2-Symbolic/README.md)       |            [Mifumo ya Kitaalamu](./lessons/2-Symbolic/Animals.ipynb) /  [Ontolojia](./lessons/2-Symbolic/FamilyOntology.ipynb) /[Grafu ya Dhana](./lessons/2-Symbolic/MSConceptGraph.ipynb)                             |  |
| III |                        [**Utangulizi wa Mitandao ya Neuroni**](./lessons/3-NeuralNetworks/README.md) |||
| 03  |                [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md)                 |                       [Daftari](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb)                      | [Maabara](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md) |
| 04  |                   [Perceptron ya Tabaka Nyingi na Kuunda Mfumo Wetu Wenyewe](./lessons/3-NeuralNetworks/04-OwnFramework/README.md)                   |        [Daftari](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb)        | [Zoezi la vitendo](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md) |
| 05  |            [Utangulizi wa Mifumo ya Uundaji (PyTorch/TensorFlow) na Kujifunza Kupita Kiasi](./lessons/3-NeuralNetworks/05-Frameworks/README.md)             |           [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb) / [Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb) / [TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb)             | [Zoezi la vitendo](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md) |
| IV  |            [**Maono ya Kompyuta**](./lessons/4-ComputerVision/README.md)             | [TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/?WT.mc_id=academic-77998-cacaste) | [Gundua Maono ya Kompyuta kwenye Microsoft Azure](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0?WT.mc_id=academic-77998-bethanycheum) |
| 06  |            [Utangulizi wa Maono ya Kompyuta. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md)             |           [Daftari](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb)         | [Zoezi la vitendo](./lessons/4-ComputerVision/06-IntroCV/lab/README.md) |
| 07  |            [Mitandao ya Neva ya Usambazaji](./lessons/4-ComputerVision/07-ConvNets/README.md) &  [Miundo ya CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)             |           [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) /[TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb)             | [Zoezi la vitendo](./lessons/4-ComputerVision/07-ConvNets/lab/README.md) |
| 08  |            [Mitandao Iliyofunzwa Awali na Uhamishaji wa Mafunzo](./lessons/4-ComputerVision/08-TransferLearning/README.md) na [Mbinu za Mafunzo](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md)             |           [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) / [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb)             | [Zoezi la vitendo](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md) |
| 09  |            [Visimbuaji Otomatiki na VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md)             |           [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) / [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb)             |  |
| 10  |            [Mitandao Zalishi ya Kikinzani na Uhamishaji wa Mtindo wa Kisanaa](./lessons/4-ComputerVision/10-GANs/README.md)             |           [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) / [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb)             |  |
| 11  |            [Utambuzi wa Vitu](./lessons/4-ComputerVision/11-ObjectDetection/README.md)             |         [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) / [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb)             | [Zoezi la vitendo](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md) |
| 12  |            [Ugawaji wa Kisemantiki. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md)             |           [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) / [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb)             | [Zoezi la vitendo](./lessons/4-ComputerVision/12-Segmentation/lab/README.md) |
| 12a |            [Hiari: zalisha na uhariri picha kwa kutumia modeli ya picha ya MAI (inayopangishwa, inagharimu pesa)](./lessons/4-ComputerVision/X1-MAIVision/README.md)             |           [Daftari](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb)    | |
| V  |            [**Uchakataji wa Lugha Asilia**](./lessons/5-NLP/README.md)             | [TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste) | [Gundua Uchakataji wa Lugha Asilia kwenye Microsoft Azure](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0?WT.mc_id=academic-77998-bethanycheum)|
| 13  |            [Uwakilishaji wa Maandishi. Bow/TF-IDF](./lessons/5-NLP/13-TextRep/README.md)             |           [PyTorch](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) / [TensorFlow](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb)             | |
| 14  |            [Uwakilishaji wa Kisemantiki wa Maneno. Word2Vec na GloVe](./lessons/5-NLP/14-Embeddings/README.md)             |           [PyTorch](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) / [TensorFlow](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb)             |  |
| 15  |            [Uundaji wa Lugha. Kufunza uwakilishaji wako mwenyewe](./lessons/5-NLP/15-LanguageModeling/README.md)             |           [PyTorch](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) / [TensorFlow](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb)             | [Zoezi la vitendo](./lessons/5-NLP/15-LanguageModeling/lab/README.md) |
| 16  |            [Mitandao ya Neva Rejeshi](./lessons/5-NLP/16-RNN/README.md)             |           [PyTorch](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) / [TensorFlow](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/16-RNN/RNNTF.ipynb)             |  |
| 17  |            [Mitandao Rejeshi Zalishi](./lessons/5-NLP/17-GenerativeNetworks/README.md)             |           [PyTorch](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) / [TensorFlow](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb)             | [Zoezi la vitendo](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md) |
| 18  |            [Transformers. BERT.](./lessons/5-NLP/18-Transformers/README.md)             |           [PyTorch](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) /[TensorFlow](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/18-Transformers/TransformersTF.ipynb)             |  |
| 19  |            [Utambuzi wa Huluki Zenye Majina](./lessons/5-NLP/19-NER/README.md)             |           [TensorFlow](https://microsoft.github.io/AI-For-Beginners/lessons/5-NLP/19-NER/NER-TF.ipynb)             | [Zoezi la vitendo](./lessons/5-NLP/19-NER/lab/README.md) |
| 20  |            [Miundo Mikubwa ya Lugha, Upangaji wa Maagizo na Kazi za Mifano Michache](./lessons/5-NLP/20-LangModels/README.md)             |           [PyTorch](https://microsoft.github.io/AI-For-Beginners/lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb) | |
| VI |            **Mbinu Nyingine za AI** || |
| 21  |            [Algoriti za Kijenetiki](./lessons/6-Other/21-GeneticAlgorithms/README.md)             |           [Daftari](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb) | |
| 22  |            [Mafunzo ya Kina ya Uimarishaji](./lessons/6-Other/22-DeepRL/README.md)             |           [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) /[TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb)             | [Zoezi la vitendo](./lessons/6-Other/22-DeepRL/lab/README.md) |
| 23  |            [Mifumo ya Mawakala Wengi](./lessons/6-Other/23-MultiagentSystems/README.md)             |  | |
| VII |            **Maadili ya AI** | | |
| 24  |            [Maadili ya AI na AI Inayowajibika](./lessons/7-Ethics/README.md)             |           [Microsoft Learn: Zingatia kanuni na mazoea ya AI inayowajibika](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) | |
| VIII |            **Ziada** | | |
| 25  |            [Mitandao ya Aina Nyingi, CLIP na VQGAN](./lessons/X-Extras/X1-MultiModal/README.md)             |           [Daftari](./lessons/X-Extras/X1-MultiModal/Clip.ipynb)    | |

## Kila somo lina

* Nyenzo za kusoma kabla ya somo
* Daftari za Jupyter zinazoweza kutekelezwa, ambazo mara nyingi hulenga mfumo mahususi (**PyTorch** au **TensorFlow**). Daftari linaloweza kutekelezwa pia lina nyenzo nyingi za kinadharia, kwa hivyo ili kuelewa mada unahitaji kupitia angalau toleo moja la daftari (la PyTorch au TensorFlow).
* **Mazoezi ya vitendo** yanapatikana kwa baadhi ya mada, na hukupa fursa ya kujaribu kutumia ulichojifunza kutatua tatizo mahususi.
* Baadhi ya sehemu zina viungo vya [**MS Learn**](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0?WT.mc_id=academic-77998-bethanycheum) moduli zinazohusu mada zinazohusiana.

## Kuanza

### 🎯 Hujui AI? Anzia hapa!

Ikiwa ndio kwanza unaanza kujifunza AI na ungependa mifano ya haraka na ya vitendo, angalia [**Mifano Rahisi kwa Wanaoanza**](./examples/README.md)! Mifano hii inajumuisha:

- 🌟 **Hujambo, Ulimwengu wa AI** - Programu yako ya kwanza ya AI (utambuzi wa ruwaza)
- 🧠 **Mtandao Rahisi wa Neva** - Unda mtandao wa neva kuanzia mwanzo  
- 🖼️ **Kiainishaji cha Picha** - Ainisha picha kwa maoni ya kina
- 💬 **Hisia za Maandishi** - Changanua maandishi chanya/na hasi

Mifano hii imeundwa kukusaidia kuelewa dhana za AI kabla ya kuanza mtaala mzima.

### Usanidi wa Mtaala Kamili

- Tumeunda [somo la usanidi](./lessons/0-course-setup/setup.md) ili kukusaidia kusanidi mazingira yako ya usanidi. - Kwa waelimishaji, tumeunda [somo la usanidi wa mitaala](./lessons/0-course-setup/for-teachers.md) kwa ajili yenu pia!
- Jinsi ya [Kuendesha msimbo katika VSCode au Codespace](./lessons/0-course-setup/how-to-run.md)

Fuata hatua hizi:

Fanya Fork ya Hifadhi: Bofya kitufe cha "Fork" kilicho kwenye kona ya juu kulia ya ukurasa huu.

Nakili Hifadhi: `git clone https://github.com/microsoft/AI-For-Beginners.git`

Usisahau kuweka nyota kwenye (🌟) hifadhi hii ili iwe rahisi kuipata baadaye.

## Kutana na Wanafunzi Wengine

Jiunge na [seva rasmi ya Microsoft Foundry kwenye Discord](https://discord.gg/nTYy5BXMWG) ili kukutana na kuwasiliana na wanafunzi wengine wanaosoma kozi hii na kupata usaidizi.

Ikiwa una maoni kuhusu bidhaa au maswali unapojenga, tembelea [Jukwaa la Wasanidi Programu la Microsoft Foundry](https://aka.ms/foundry/forum)

## Maswali ya Kujipima 

> **Maelezo kuhusu maswali ya kujipima**: Maswali yote ya kujipima yako kwenye folda ya Quiz-app katika `etc/quiz-app`, au [mtandaoni hapa](https://ff-quizzes.netlify.app/). Yameunganishwa ndani ya masomo. Programu ya maswali inaweza kuendeshwa kwenye kompyuta yako au kutumwa Azure; fuata maelekezo kwenye `quiz-app` folda. Yanatafsiriwa hatua kwa hatua.

## Tunahitaji Msaada

Una mapendekezo au umepata makosa ya tahajia au ya msimbo? Ripoti tatizo au unda ombi la kuvuta mabadiliko.

## Shukrani za Pekee

* **✍️ Mwandishi Mkuu:** [Dmitry Soshnikov](http://soshnikov.com), PhD
* **🔥 Mhariri:** [Jen Looper](https://twitter.com/jenlooper), PhD
* **🎨 Mchoraji wa sketchnote:** [Tomomi Imura](https://twitter.com/girlie_mac)
* **✅ Mtayarishaji wa Maswali ya Kujipima:** [Lateefah Bello](https://github.com/CinnamonXI), [MLSA](https://studentambassadors.microsoft.com/)
* **🙏 Wachangiaji Wakuu:** [Evgenii Pishchik](https://github.com/epishchik)

## Mitaala Mingine

Timu yetu hutengeneza mitaala mingine! Angalia:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j kwa Wanaoanza](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js kwa Wanaoanza](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain kwa Wanaoanza](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Mawakala
[![AZD kwa Wanaoanza](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI ya Edge kwa Wanaoanza](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP kwa Wanaoanza](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Mawakala wa AI kwa Wanaoanza](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Mfululizo wa AI Zalishi
[![AI Zalishi kwa Wanaoanza](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Zalishi (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![AI Zalishi (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![AI Zalishi (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Mafunzo ya Msingi
[![ML kwa Wanaoanza](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Sayansi ya Data kwa Wanaoanza](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI kwa Wanaoanza](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Usalama wa Mtandao kwa Wanaoanza](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Utengenezaji wa Wavuti kwa Wanaoanza](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT kwa Wanaoanza](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Uendelezaji wa XR kwa Wanaoanza](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Mfululizo wa Copilot
[![Copilot kwa Upangaji Programu Shirikishi na AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot kwa C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Safari ya Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Kupata Usaidizi

Ukikwama au una maswali yoyote kuhusu kutengeneza programu za AI, jiunge na wanafunzi wenzako na wasanidi programu wenye uzoefu katika majadiliano kuhusu MCP. Hili ni jumuiya inayosaidiana ambapo maswali yanakaribishwa na maarifa hushirikishwa kwa uhuru.

[![Discord ya Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ikiwa una maoni kuhusu bidhaa au ukikumbana na hitilafu unapoitengeneza, tembelea:

[![Jukwaa la Wasanidi Programu la Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->