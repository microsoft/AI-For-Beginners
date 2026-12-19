[![GitHub-lisenssi](https://img.shields.io/github/license/microsoft/AI-For-Beginners.svg)](https://github.com/microsoft/AI-For-Beginners/blob/main/LICENSE)
[![GitHub-avustajat](https://img.shields.io/github/contributors/microsoft/AI-For-Beginners.svg)](https://GitHub.com/microsoft/AI-For-Beginners/graphs/contributors/)
[![GitHub-ongelmat](https://img.shields.io/github/issues/microsoft/AI-For-Beginners.svg)](https://GitHub.com/microsoft/AI-For-Beginners/issues/)
[![GitHubin pull-pyynnöt](https://img.shields.io/github/issues-pr/microsoft/AI-For-Beginners.svg)](https://GitHub.com/microsoft/AI-For-Beginners/pulls/)
[![Pull-pyynnöt tervetulleita](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub-seuraajat](https://img.shields.io/github/watchers/microsoft/AI-For-Beginners.svg?style=social&label=Watch)](https://GitHub.com/microsoft/AI-For-Beginners/watchers/)
[![GitHub-haarat](https://img.shields.io/github/forks/microsoft/AI-For-Beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/AI-For-Beginners/network/)
[![GitHub-tähdet](https://img.shields.io/github/stars/microsoft/AI-For-Beginners.svg?style=social&label=Star)](https://GitHub.com/microsoft/AI-For-Beginners/stargazers/)
[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)
[![Gitter](https://badges.gitter.im/Microsoft/ai-for-beginners.svg)](https://gitter.im/Microsoft/ai-for-beginners?utm_source=badge&utm_medium=badge&utm_campaign=pr-badge)

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

# Tekoälyn perusteet – opetussuunnitelma

|![Sketchnote: @girlie_mac https://twitter.com/girlie_mac](https://github.com/microsoft/AI-For-Beginners/raw/main/lessons/sketchnotes/ai-overview.png)|
|:---:|
| Tekoälyn perusteet – _Sketchnote: [@girlie_mac](https://twitter.com/girlie_mac)_ |

Tutustu **tekoälyn** (tekoälyyn) 12 viikon ja 24 oppitunnin opetussuunnitelmamme avulla!  Se sisältää käytännön oppitunteja, tietokilpailuja ja laboratorioharjoituksia. Opetussuunnitelma sopii aloittelijoille ja käsittelee työkaluja, kuten TensorFlow’ta ja PyTorchia, sekä tekoälyn etiikkaa

Etkö tiedä, mistä aloittaa? [opas opiskeluun](./study_guide.md) auttaa valitsemaan sopivan polun (olet uusi tekoälyn parissa, haluat edetä nopeasti tai opiskella ilman näytönohjainta taikka TensorFlow’lla tai PyTorchilla), näyttää kunkin vaiheen suunnitteluun tarvittavan ajan ja luettelee yleisiä ongelmia.


### 🌐 Monikielinen tuki

#### Käännöksiä ylläpitää [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabia](../ar/README.md) | [bengali](../bn/README.md) | [bulgaria](../bg/README.md) | [burma (Myanmar)](../my/README.md) | [kiina (yksinkertaistettu)](../zh-CN/README.md) | [kiina (perinteinen, Hongkong)](../zh-HK/README.md) | [kiina (perinteinen, Macao)](../zh-MO/README.md) | [kiina (perinteinen, Taiwan)](../zh-TW/README.md) | [kroatia](../hr/README.md) | [tšekki](../cs/README.md) | [tanska](../da/README.md) | [hollanti](../nl/README.md) | [viro](../et/README.md) | [suomi](./README.md) | [ranska](../fr/README.md) | [saksa](../de/README.md) | [kreikka](../el/README.md) | [heprea](../he/README.md) | [hindi](../hi/README.md) | [unkari](../hu/README.md) | [indonesia](../id/README.md) | [italia](../it/README.md) | [japani](../ja/README.md) | [kannada](../kn/README.md) | [khmer](../km/README.md) | [korea](../ko/README.md) | [liettua](../lt/README.md) | [malaiji](../ms/README.md) | [malajalam](../ml/README.md) | [marathi](../mr/README.md) | [nepali](../ne/README.md) | [nigerianpidgin](../pcm/README.md) | [norja](../no/README.md) | [persia (farsi)](../fa/README.md) | [puola](../pl/README.md) | [portugali (Brasilia)](../pt-BR/README.md) | [portugali (Portugali)](../pt-PT/README.md) | [punjabi (gurmukhi)](../pa/README.md) | [romania](../ro/README.md) | [venäjä](../ru/README.md) | [serbia (kyrillinen)](../sr/README.md) | [slovakki](../sk/README.md) | [sloveeni](../sl/README.md) | [espanja](../es/README.md) | [swahili](../sw/README.md) | [ruotsi](../sv/README.md) | [tagalog (filipino)](../tl/README.md) | [tamil](../ta/README.md) | [telugu](../te/README.md) | [thai](../th/README.md) | [turkki](../tr/README.md) | [ukraina](../uk/README.md) | [urdu](../ur/README.md) | [vietnam](../vi/README.md)

> **Kloonaa mieluummin paikallisesti?**
>
> Tässä repositoriossa on käännöksiä yli 50 kielelle, mikä kasvattaa latauksen kokoa huomattavasti. Jos haluat kloonata repositorion ilman käännöksiä, käytä sparse checkout -toimintoa:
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
> Näin saat kaiken kurssin suorittamiseen tarvittavan huomattavasti nopeammalla latauksella.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Jos haluat lisätä tuettuja käännöskieliä, ne on lueteltu [täällä](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**

Käännökset tehdään automaattisesti Microsoft Co-op Translatorilla, joten älä muokkaa niitä käsin. Jos huomaat ongelman jossakin kielessä, [ilmoita ongelmasta Azuressa/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose). Jos virhe on englanninkielisessä tekstissä, korjaa se täällä, niin käännökset päivitetään sen mukaisesti.

## Liity yhteisöön
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

## 🤝 Osallistu

Otamme mielellämme vastaan yhteisön panoksen! Olitpa sitten korjaamassa kirjoitusvirheitä, parantamassa dokumentaatiota tai lisäämässä uusia esimerkkejä, apusi tekee tästä opetussuunnitelmasta paremman kaikille. Tutustu [CONTRIBUTING.md](CONTRIBUTING.md) oppaaseen, josta pääset alkuun.

## Mitä opit

**[Kurssin miellekartta](http://soshnikov.com/courses/ai-for-beginners/mindmap.html)**

Tällä opetussuunnitelmalla opit:

* Tekoälyn erilaisia lähestymistapoja, kuten "vanhan kunnon" symbolisen lähestymistavan, johon kuuluvat **tiedon esittäminen** ja päättely ([GOFAI](https://en.wikipedia.org/wiki/Symbolic_artificial_intelligence)).
* **neuroverkot** ja **syväoppiminen**, jotka ovat nykytekoälyn ytimessä. Havainnollistamme näiden tärkeiden aiheiden taustalla olevia käsitteitä koodin avulla kahdessa suosituimmassa viitekehyksessä: [TensorFlow](http://Tensorflow.org) ja [PyTorch](http://pytorch.org).
* **Neuraaliarkkitehtuureja** kuvien ja tekstin käsittelyyn. Käsittelemme viimeaikaisia malleja, mutta uusimpien mallien käsittely saattaa jäädä hieman vajaaksi.
* Vähemmän suosittuja tekoälyn lähestymistapoja, kuten **geneettisiä algoritmeja** ja **moniagenttijärjestelmiä**.

Mitä emme käsittele tällä opetussuunnitelmalla:

> [Löydät kaikki kurssin lisäresurssit Microsoft Learn -kokoelmastamme](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0?WT.mc_id=academic-77998-bethanycheum)

* liiketoimintatapauksia, joissa hyödynnetään **tekoälyä liiketoiminnassa**. Kannattaa tutustua [Tekoälyn perusteet yrityskäyttäjille](https://docs.microsoft.com/learn/paths/introduction-ai-for-business-users/?WT.mc_id=academic-77998-bethanycheum) -oppimispolkuun Microsoft Learnissa tai [AI Business Schooliin](https://www.microsoft.com/en-us/ai/ai-business-school/?WT.mc_id=academic-77998-bethanycheum), joka on kehitetty yhteistyössä [INSEADin kanssa](https://www.insead.edu/).
* **klassista koneoppimista**, jota käsitellään hyvin [koneoppimisen perusteiden opetussuunnitelmassamme](http://github.com/Microsoft/ML-for-Beginners).
* käytännön tekoälysovelluksia, jotka on rakennettu **[Foundry Tools -työkaluilla](https://azure.microsoft.com/en-us/products/ai-foundry/tools?WT.mc_id=academic-77998-bethanycheum)** (aiemmin nimellä Azure Cognitive Services). Tätä varten suosittelemme aloittamaan Microsoft Learnin moduuleista, jotka käsittelevät aiheita [näkö](https://learn.microsoft.com/en-us/training/paths/insight-visual-data/?WT.mc_id=academic-77998-bethanycheum), [luonnollisen kielen käsittely](https://learn.microsoft.com/en-us/training/paths/develop-language-solutions-azure-ai/?WT.mc_id=academic-77998-bethanycheum), **[generatiivisen tekoälyn sovellukset Microsoft Foundryssa](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/?WT.mc_id=academic-77998-bethanycheum)** ja muita aiheita.
* Tiettyjä koneoppimisen **pilvikehyksiä**, kuten [Azure Machine Learningia](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-bethanycheum), [Microsoft Fabricia](https://learn.microsoft.com/en-us/training/paths/get-started-fabric/?WT.mc_id=academic-77998-bethanycheum), tai [Azure Databricksia](https://docs.microsoft.com/learn/paths/data-engineer-azure-databricks?WT.mc_id=academic-77998-bethanycheum). Tutustu myös oppimispolkuihin [Koneoppimisratkaisujen rakentaminen ja käyttö Azure Machine Learningilla](https://docs.microsoft.com/learn/paths/build-ai-solutions-with-azure-ml-service/?WT.mc_id=academic-77998-bethanycheum) ja [Koneoppimisratkaisujen rakentaminen ja käyttö Azure Databricksilla](https://docs.microsoft.com/learn/paths/build-operate-machine-learning-solutions-azure-databricks/?WT.mc_id=academic-77998-bethanycheum) .
* **Keskusteleva tekoäly** ja **chatbotit**. Aiheesta on erillinen [Keskustelevan tekoälyn ratkaisujen luominen](https://docs.microsoft.com/learn/paths/create-conversational-ai-solutions/?WT.mc_id=academic-77998-bethanycheum) -oppimispolku, ja voit tutustua myös [tähän blogikirjoitukseen](https://soshnikov.com/azure/hello-bot-conversational-ai-on-microsoft-platform/) saadaksesi lisätietoja.
* **Syvällistä matematiikkaa** syväoppimisen taustalla. Suosittelemme tutustumaan teokseen [Deep Learning](https://www.amazon.com/Deep-Learning-Adaptive-Computation-Machine/dp/0262035618) jonka ovat kirjoittaneet Ian Goodfellow, Yoshua Bengio ja Aaron Courville ja joka on saatavilla myös verkossa osoitteessa [https://www.deeplearningbook.org/](https://www.deeplearningbook.org/).

Lempeänä johdatuksena _pilven tekoälyyn_ liittyviin aiheisiin voit suorittaa [Tekoälysovellusten ja -agenttien käytön aloittaminen Azuressa](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/?WT.mc_id=academic-77998-bethanycheum) -oppimispolun.

### Valitse reittisi: paikalliset vai isännöidyt tekoälymallit

Oppitunnit on suunniteltu suoritettaviksi omalla tietokoneellasi käyttämällä maksuttomia työkaluja kohdassa [Koodin suorittaminen](./lessons/0-course-setup/how-to-run.md). **Tämä reitti ei vaadi Azure-tiliä, tilausta eikä mallin API-avainta.** Jos haluat kokeilla oppituntien ohessa myös kielimallia, voit valita kahdesta valinnaisesta reitistä:

| Erot | Paikallinen reitti (aloita tästä) | Isännöity reitti (valinnainen) |
| -- | -- | -- |
| Missä malli suoritetaan | Omalla tietokoneellasi | Omassa Microsoft Foundry -projektissasi, *käyttöönottona* (nimettynä mallin päätepisteenä, jonka luot ja jota kutsut nimellä) |
| Mitä tarvitset | Ei Azure-tiliä, tilausta eikä API-avainta | Azure-tilauksen ja Microsoft Entra ID -kirjautumisen (Azuren identiteettipalvelu); käytöstä voidaan veloittaa |
| Kuka ylläpitää mallia | Sinä | Palvelu ylläpitää mallia ja poistaa sen käytöstä [julkaistun käytöstäpoistoaikataulun mukaisesti](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| Mistä aloittaa | [Foundry Local -lisäosa](./lessons/X-Extras/X2-FoundryLocal/README.md) | [Microsoft Foundry -lisäosa](./lessons/X-Extras/X3-Foundry/README.md) |

Ero yhdellä lauseella: paikallinen malli suoritetaan hallitsemallasi laitteistolla, kun taas isännöity malli suoritetaan pilvipalvelussa, joka hallinnoi laitteistoa ja mallin elinkaarta ja voi veloittaa Azure-tilaustasi. Oppitunnit eivät edellytä kumpaakaan lisäosaa. Oppitunneilla mainitut vanhemmat mallit ovat historiallisia esimerkkejä alan kehityksestä, eivät suosituksia nykyisin käytettävästä mallista.

# Sisältö

|     |                                                                 Oppitunnin linkki                                                                  |                                           PyTorch/Keras/TensorFlow                                          | Laboratorio                                                            |
| :-: | :------------------------------------------------------------------------------------------------------------------------------------------: | :---------------------------------------------------------------------------------------------: | ------------------------------------------------------------------------------ |
| 0  |                                 [Kurssin käyttöönotto](./lessons/0-course-setup/setup.md)                                 |                      [Kehitysympäristön käyttöönotto](./lessons/0-course-setup/how-to-run.md)                       |   |
| I  |               [**Johdatus tekoälyyn**](./lessons/1-Intro/README.md)      | | |
| 01  |       [Tekoälyn esittely ja historia](./lessons/1-Intro/README.md)       |           -                            | -  |
| II |              **Symbolinen tekoäly**              | | |
| 02  |       [Tiedon esittäminen ja asiantuntijajärjestelmät](./lessons/2-Symbolic/README.md)       |            [Asiantuntijajärjestelmät](./lessons/2-Symbolic/Animals.ipynb) /  [Ontologia](./lessons/2-Symbolic/FamilyOntology.ipynb) /[Käsitegraafi](./lessons/2-Symbolic/MSConceptGraph.ipynb)                             |  |
| III |                        [**Johdatus neuroverkkoihin**](./lessons/3-NeuralNetworks/README.md) |||
| 03  |                [Perseptroni](./lessons/3-NeuralNetworks/03-Perceptron/README.md)                 |                       [Muistikirja](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb)                      | [Laboratorio](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md) |
| 04  |                   [Monikerroksinen perceptroni ja oman kehyksen luominen](./lessons/3-NeuralNetworks/04-OwnFramework/README.md)                   |        [Muistikirja](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb)        | [Harjoitus](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md) |
| 05  |            [Johdatus kehyksiin (PyTorch/TensorFlow) ja ylisovittaminen](./lessons/3-NeuralNetworks/05-Frameworks/README.md)             |           [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb) / [Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb) / [TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb)             | [Harjoitus](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md) |
| IV  |            [**Tietokonenäkö**](./lessons/4-ComputerVision/README.md)             | [TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/?WT.mc_id=academic-77998-cacaste) | [Tutustu tietokonenäköön Microsoft Azuressa](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0?WT.mc_id=academic-77998-bethanycheum) |
| 06  |            [Johdatus tietokonenäköön. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md)             |           [Muistikirja](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb)         | [Harjoitus](./lessons/4-ComputerVision/06-IntroCV/lab/README.md) |
| 07  |            [Konvoluutioneuroverkot](./lessons/4-ComputerVision/07-ConvNets/README.md) &  [CNN-arkkitehtuurit](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)             |           [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) /[TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb)             | [Harjoitus](./lessons/4-ComputerVision/07-ConvNets/lab/README.md) |
| 08  |            [Esikoulutetut verkot ja siirto-oppiminen](./lessons/4-ComputerVision/08-TransferLearning/README.md) ja [Koulutustemput](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md)             |           [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) / [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb)             | [Harjoitus](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md) |
| 09  |            [Autoenkooderit ja VAE:t](./lessons/4-ComputerVision/09-Autoencoders/README.md)             |           [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) / [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb)             |  |
| 10  |            [Generatiiviset kilpailevat verkot ja taiteellinen tyylinsiirto](./lessons/4-ComputerVision/10-GANs/README.md)             |           [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) / [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb)             |  |
| 11  |            [Kohteentunnistus](./lessons/4-ComputerVision/11-ObjectDetection/README.md)             |         [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) / [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb)             | [Harjoitus](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md) |
| 12  |            [Semanttinen segmentointi. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md)             |           [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) / [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb)             | [Harjoitus](./lessons/4-ComputerVision/12-Segmentation/lab/README.md) |
| 12a |            [Valinnainen: luo ja muokkaa kuvia MAI-kuvamallilla (isännöity, maksullinen)](./lessons/4-ComputerVision/X1-MAIVision/README.md)             |           [Muistikirja](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb)    | |
| V  |            [**Luonnollisen kielen käsittely**](./lessons/5-NLP/README.md)             | [TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste) | [Tutustu luonnollisen kielen käsittelyyn Microsoft Azuressa](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0?WT.mc_id=academic-77998-bethanycheum)|
| 13  |            [Tekstin esittäminen. Bag of Words/TF-IDF](./lessons/5-NLP/13-TextRep/README.md)             |           [PyTorch](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) / [TensorFlow](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb)             | |
| 14  |            [Sanojen semanttiset upotukset. Word2Vec ja GloVe](./lessons/5-NLP/14-Embeddings/README.md)             |           [PyTorch](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) / [TensorFlow](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb)             |  |
| 15  |            [Kielimallinnus. Omien upotusten kouluttaminen](./lessons/5-NLP/15-LanguageModeling/README.md)             |           [PyTorch](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) / [TensorFlow](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb)             | [Harjoitus](./lessons/5-NLP/15-LanguageModeling/lab/README.md) |
| 16  |            [Rekurrentit neuroverkot](./lessons/5-NLP/16-RNN/README.md)             |           [PyTorch](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) / [TensorFlow](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/16-RNN/RNNTF.ipynb)             |  |
| 17  |            [Generatiiviset rekurrentit verkot](./lessons/5-NLP/17-GenerativeNetworks/README.md)             |           [PyTorch](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) / [TensorFlow](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb)             | [Harjoitus](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md) |
| 18  |            [Transformerit. BERT.](./lessons/5-NLP/18-Transformers/README.md)             |           [PyTorch](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) /[TensorFlow](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/5-NLP/18-Transformers/TransformersTF.ipynb)             |  |
| 19  |            [Nimettyjen entiteettien tunnistus](./lessons/5-NLP/19-NER/README.md)             |           [TensorFlow](https://microsoft.github.io/AI-For-Beginners/lessons/5-NLP/19-NER/NER-TF.ipynb)             | [Harjoitus](./lessons/5-NLP/19-NER/lab/README.md) |
| 20  |            [Suuret kielimallit, kehotesuunnittelu ja few-shot-tehtävät](./lessons/5-NLP/20-LangModels/README.md)             |           [PyTorch](https://microsoft.github.io/AI-For-Beginners/lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb) | |
| VI |            **Muita tekoälytekniikoita** || |
| 21  |            [Geneettiset algoritmit](./lessons/6-Other/21-GeneticAlgorithms/README.md)             |           [Muistikirja](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb) | |
| 22  |            [Syvävahvistusoppiminen](./lessons/6-Other/22-DeepRL/README.md)             |           [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) /[TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb)             | [Harjoitus](./lessons/6-Other/22-DeepRL/lab/README.md) |
| 23  |            [Multiagenttijärjestelmät](./lessons/6-Other/23-MultiagentSystems/README.md)             |  | |
| VII |            **Tekoälyn etiikka** | | |
| 24  |            [Tekoälyn etiikka ja vastuullinen tekoäly](./lessons/7-Ethics/README.md)             |           [Microsoft Learn: Ota vastuullisen tekoälyn periaatteet ja käytännöt käyttöön](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) | |
| VIII |            **Lisämateriaalia** | | |
| 25  |            [Multimodaaliset verkot, CLIP ja VQGAN](./lessons/X-Extras/X1-MultiModal/README.md)             |           [Muistikirja](./lessons/X-Extras/X1-MultiModal/Clip.ipynb)    | |

## Jokainen oppitunti sisältää

* Ennakkolukemista
* Suoritettavia Jupyter-muistikirjoja, jotka ovat usein kehyskohtaisia (**PyTorch** tai **TensorFlow**). Suoritettava muistikirja sisältää myös paljon teoriaa, joten aiheen ymmärtämiseksi sinun on käytävä läpi vähintään yksi muistikirjan versio (joko PyTorch tai TensorFlow).
* **Harjoituksia** on saatavilla joistakin aiheista. Niissä voit kokeilla oppimasi soveltamista tiettyyn ongelmaan.
* Joissakin osioissa on linkkejä [**MS Learn**](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0?WT.mc_id=academic-77998-bethanycheum) -moduuleihin, jotka käsittelevät aiheeseen liittyviä teemoja.

## Aloittaminen

### 🎯 Uusi tekoälyn parissa? Aloita tästä!

Jos olet aivan uusi tekoälyn parissa ja haluat nopeasti kokeilla käytännön esimerkkejä, tutustu [**aloittelijaystävällisiin esimerkkeihin**](./examples/README.md)! Niihin sisältyy:

- 🌟 **Hei, tekoälymaailma** – ensimmäinen tekoälyohjelmasi (hahmontunnistus)
- 🧠 **Yksinkertainen neuroverkko** – Rakenna neuroverkko alusta alkaen  
- 🖼️ **Kuvien luokitin** – Luokittele kuvia yksityiskohtaisten kommenttien avulla
- 💬 **Tekstin tunnelma** – Analysoi myönteisiä/ja kielteisiä tekstejä

Nämä esimerkit auttavat sinua ymmärtämään tekoälyn käsitteitä ennen koko opetussuunnitelmaan syventymistä.

### 📚 Koko opetussuunnitelman käyttöönotto

- Olemme laatineet [käyttöönotto-oppitunnin](./lessons/0-course-setup/setup.md) auttamaan kehitysympäristön käyttöönotossa. – Opettajille olemme laatineet myös [opetussuunnitelman käyttöönotto-oppitunnin](./lessons/0-course-setup/for-teachers.md) sinua varten!
- Näin [suoritat koodin VSCode- tai Codespace-ympäristössä](./lessons/0-course-setup/how-to-run.md)

Toimi seuraavasti:

Haarauta tietovarasto: napsauta tämän sivun oikeassa yläkulmassa olevaa ”Fork”-painiketta.

Kloonaa tietovarasto: `git clone https://github.com/microsoft/AI-For-Beginners.git`

Muista antaa tähden (🌟) tälle tietovarastolle, jotta löydät sen myöhemmin helpommin.

## Tutustu muihin oppijoihin

Liity [viralliselle Microsoft Foundry Discord -palvelimelle](https://discord.gg/nTYy5BXMWG) tutustuaksesi muihin kurssia suorittaviin oppijoihin, verkostoituaksesi heidän kanssaan ja saadaksesi tukea.

Jos sinulla on palautetta tuotteesta tai kysymyksiä rakentamisen aikana, käy [Microsoft Foundry Developer Forumissa](https://aka.ms/foundry/forum)

## Tietovisat 

> **Huomautus tietovisoista**: Kaikki tietovisat sijaitsevat Quiz-app-kansiossa kohteessa `etc/quiz-app`, tai [verkossa täällä](https://ff-quizzes.netlify.app/). Niihin on linkit oppitunneilla. Tietovisat-sovellusta voi käyttää paikallisesti tai sen voi ottaa käyttöön Azuressa; noudata `quiz-app` kansiossa olevia ohjeita. Tietovisoja lokalisoidaan vähitellen.

## Auta meitä

Onko sinulla ehdotuksia tai löysitkö kirjoitus- tai koodivirheitä? Tee ilmoitus tai luo pull request.

## Erityiskiitokset

* **✍️ Pääkirjoittaja:** [Dmitry Soshnikov](http://soshnikov.com), tohtori
* **🔥 Toimittaja:** [Jen Looper](https://twitter.com/jenlooper), tohtori
* **🎨 Muistiinpanojen kuvittaja:** [Tomomi Imura](https://twitter.com/girlie_mac)
* **✅ Tietovisojen laatija:** [Lateefah Bello](https://github.com/CinnamonXI), [MLSA](https://studentambassadors.microsoft.com/)
* **🙏 Keskeiset avustajat:** [Evgenii Pishchik](https://github.com/epishchik)

## Muut opetussuunnitelmat

Tiimimme tuottaa muitakin opetussuunnitelmia! Tutustu niihin:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j aloittelijoille](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js aloittelijoille](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain aloittelijoille](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentit
[![AZD aloittelijoille](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge-tekoäly aloittelijoille](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP aloittelijoille](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Tekoälyagentit aloittelijoille](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatiivisen tekoälyn sarja
[![Generatiivinen tekoäly aloittelijoille](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Oppimisen perusteet
[![Koneoppiminen aloittelijoille](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datatiede aloittelijoille](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Tekoäly aloittelijoille](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kyberturvallisuus aloittelijoille](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Verkkokehitys aloittelijoille](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Esineiden internet aloittelijoille](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-kehitys aloittelijoille](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-sarja
[![Copilot tekoälyn tukemaan pariohjelmointiin](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-seikkailu](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Ohjeiden saaminen

Jos jäät jumiin tai sinulla on kysyttävää tekoälysovellusten rakentamisesta, liity muiden oppijoiden ja kokeneiden kehittäjien keskusteluihin MCP:stä. Kyseessä on kannustava yhteisö, jossa kysymykset ovat tervetulleita ja tietoa jaetaan avoimesti.

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Jos haluat antaa palautetta tuotteesta tai kohtaat virheitä rakentaessasi, käy osoitteessa:

[![Microsoft Foundryn kehittäjäfoorumi](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->