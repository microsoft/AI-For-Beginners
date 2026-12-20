# Pagproseso ng Natural na Wika

![Buod ng mga gawain sa NLP sa isang doodle](../../../../translated_images/tl/ai-nlp.b22dcb8ca4707cea.webp)

Sa seksiyong ito, pagtutuunan natin ng pansin ang paggamit ng mga Neural Network para asikasuhin ang mga gawaing may kaugnayan sa **Pagproseso ng Natural na Wika (NLP)**. Maraming problemang NLP ang nais nating malutas gamit ang mga computer:

* **Pag-uuri ng teksto** ay karaniwang problema sa pag-uuri na may kinalaman sa mga pagkakasunod-sunod ng teksto. Kabilang sa mga halimbawa ang pag-uuri ng mga mensaheng email bilang spam o hindi spam, at pagkakategorya ng mga artikulo bilang palakasan, negosyo, politika, atbp. Gayundin, kapag gumagawa ng mga chatbot, madalas nating kailangang unawain kung ano ang gustong sabihin ng user—sa kasong ito, ang tinatalakay natin ay **pag-uuri ng intensiyon**. Kadalasan, kailangan nating harapin ang maraming kategorya sa pag-uuri ng intensiyon.
* **Pagsusuri ng damdamin** tumutukoy sa damdaming ipinahahayag sa isang teksto. Maaari itong maging isang gawain sa pag-uuri (halimbawa, positibo o negatibo) o gawain sa regresyon (paghula sa tuloy-tuloy na iskor). Sa **pagsusuri ng damdamin batay sa aspeto** (ABSA), iniuugnay natin ang damdamin sa iba’t ibang aspeto, halimbawa: *Sa restaurant na ito, nagustuhan ko ang lutuin, pero napakasama ng kapaligiran*.
* **Pagkilala sa mga Pinangalanang Entidad** (NER) ay tumutukoy sa problemang pagkuha ng ilang partikular na entidad mula sa teksto. Halimbawa, maaaring kailanganin nating maunawaan na sa pariralang *Kailangan kong lumipad papuntang Paris bukas* ang salitang *bukas* ay tumutukoy sa PETSA, at *Paris* ay isang LOKASYON.  
* **Pagkuha ng mga keyword** ay kahawig ng NER, pero kailangan nating awtomatikong kunin ang mahahalagang salita sa kahulugan ng pangungusap, nang hindi paunang nagsasanay para sa mga partikular na uri ng entidad.
* **Pagkumpol-kumpol ng teksto** ay kapaki-pakinabang kapag nais nating pagsama-samahin ang magkakatulad na pangungusap, halimbawa, magkakatulad na kahilingan sa mga usapang pang-teknikal na suporta.
* **Pagsagot sa mga tanong** ay tumutukoy sa kakayahan ng isang modelo na sagutin ang isang partikular na tanong. Tumatanggap ang modelo ng isang sipi ng teksto at isang tanong bilang input, at kailangan nitong tukuyin ang bahagi ng teksto kung saan matatagpuan ang sagot sa tanong (o kung minsan, buuin ang mismong sagot bilang teksto).
* **Pagbuo ng Teksto** ay kakayahan ng isang modelo na bumuo ng bagong teksto. Maaari itong ituring na gawain sa pag-uuri na humuhula sa susunod na titik/salita batay sa ilang *prompt ng teksto*. Ang mga mas advanced na modelo sa pagbuo ng teksto, na kilala bilang malalaking modelo ng wika (isang halimbawa ang pamilya ng GPT; tingnan ang [aralin 20](./20-LangModels/README.md)), ay nakalulutas ng iba pang gawain sa NLP gaya ng pag-uuri gamit ang pamamaraang tinatawag na [programming gamit ang prompt](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) o [pagdidisenyo ng prompt](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Pagbubuod ng teksto** ay paraang ginagamit kapag nais nating “basahin” ng computer ang mahabang teksto at ibuod ito sa ilang pangungusap.
* **Pagsasalin ng makina** ay maaaring ituring na kombinasyon ng pag-unawa sa teksto sa isang wika at pagbuo ng teksto sa ibang wika.

Sa simula, karamihan sa mga gawain sa NLP ay nilulutas gamit ang mga tradisyonal na pamamaraan gaya ng mga gramatika. Halimbawa, sa pagsasalin ng makina, ginagamit ang mga parser para gawing syntax tree ang orihinal na pangungusap; pagkatapos, kinukuha ang mas mataas na antas ng mga estrukturang semantiko upang katawanin ang kahulugan ng pangungusap, at batay sa kahulugang ito at sa gramatika ng target na wika, binubuo ang resulta. Sa kasalukuyan, mas epektibong nalulutas ang maraming gawain sa NLP gamit ang mga neural network.

> Ipinatupad ang maraming klasikal na pamamaraan sa NLP sa [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) na library ng Python. May mahusay na [Aklat ng NLTK](https://www.nltk.org/book/) na mababasa online at tumatalakay sa kung paano malulutas ang iba’t ibang gawain sa NLP gamit ang NLTK.

Sa kursong ito, pangunahing pagtutuunan natin ng pansin ang paggamit ng mga Neural Network para sa NLP, at gagamit tayo ng NLTK kung kinakailangan.

Natuto na tayo kung paano gumamit ng mga neural network para sa datos na nasa anyong talahanayan at mga larawan. Ang pangunahing pagkakaiba ng mga uri ng datos na iyon at ng teksto ay may pabagu-bagong haba ang pagkakasunod-sunod ng teksto, samantalang alam na agad ang laki ng input para sa mga larawan. Bagaman nakakakuha ng mga pattern mula sa input na datos ang mga convolutional network, mas kumplikado ang mga pattern sa teksto. Halimbawa, maaaring mapaghiwalay ang pagtanggi at ang paksa ng di-makatwirang dami ng mga salita (hal. *Ayaw ko sa mga dalandan*, kumpara sa *Ayaw ko sa malalaki, makukulay, at masasarap na dalandan na iyon*), at dapat pa rin itong bigyang-kahulugan bilang iisang pattern. Kaya para maproseso ang wika, kailangan nating magpakilala ng mga bagong uri ng neural network, gaya ng *mga recurrent network* at *mga transformer*.

## Mag-install ng mga Library

Na-update ang mga kinakailangan ng PyTorch (`requirements-pytorch.txt`) at ang mga kinakailangan ng TensorFlow (`requirements-tf.txt`) para sa kasalukuyang mga notebook. Partikular na:

* Hindi na ginagamit ng mga PyTorch notebook ang `torchtext`, na ang [pag-develop ay itinigil na](https://docs.pytorch.org/text/stable/). Naglo-load ang mga ito ng datos at gumagawa ng mga bokabularyo gamit ang maliit na `nlpdata.py` pantulong na script sa folder ng bawat aralin, at nagmumula sa `gensim.downloader`.
* Gumagamit ang mga TensorFlow notebook ng Keras 3 at ng mga bersiyong naka-pin sa [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Hindi nakalista sa file ang Hugging Face Transformers: [Inaalis ng Transformers v5 ang TensorFlow backend](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), kaya gumagawa ang TensorFlow transformer notebook ng sarili nitong transformer block at hindi ito nagfi-fine-tune ng mga modelo ng Hugging Face BERT; gamitin ang PyTorch notebook para roon.
* `tensorflow_text` walang Windows wheel, kaya sa Linux at macOS lang ito ini-install. Hindi ito kailangan ng alinman sa mga TensorFlow notebook.
* `tensorflow-datasets` ini-import `importlib_resources` pero idinedeklara lang ito para sa Python na mas mababa sa 3.9, kaya nakalista ito sa file na ito at sa mga kinakailangan ng kurso. Naka-pin din ang PyArrow 25.0.0 upang mapanatili ang pagiging tugma sa kapaligiran ng kurso na gumagamit ng NumPy 1.26. Gumagamit na ngayon ang mga kinakailangan sa root folder ng kaparehong pamilya ng TensorFlow 2.21; maaaring magkaroon ng salungatan sa protobuf ang mga mas lumang kapaligiran ng TensorFlow 2.17 (tingnan ang [troubleshoot.md](../../troubleshoot.md)).
* Kailangan ng TensorFlow notebook para sa pagkilala sa mga pinangalanang entidad ang `ner_dataset.csv` file mula sa [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), na dapat mong i-download papunta sa folder ng notebook.

Gumamit ng hiwalay na kapaligiran at tingnan ang mga dependency para sa notebook na pipiliin mo. Magkakahiwalay ang mga kinakailangan ng dalawang framework.

**GANAP NA NASUBUKAN:** Na-install ang kasalukuyang mga kinakailangan ng TensorFlow kasabay ng mga kinakailangan ng kurso at Binder sa Linux Docker gamit ang Python 3.11.18 at 3.12.16, NumPy 1.26.4, at SciPy 1.13.1. Mula sa root folder ng repository, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` naipasa ang lahat ng walong offline na pagsusuri, kabilang ang paghahanda ng dataset, tokenization, pagsasanay, at pag-save ng modelo.

**BAHAGYANG NASUBUKAN:** Na-install ang mga naunang bersiyon ng mga kinakailangang ito sa Python 3.13; doon, tumakbo ang anim na TensorFlow Datasets notebook at pitong PyTorch notebook hanggang sa unang anim na cell ng code.

**HINDI PINATAKBO:** Hindi muling pinatakbo nang buo ang mga NLP notebook sa na-update na stack. May ilan na nagda-download ng mga dataset o pretrained na modelo (nagda-download ang notebook para sa mga embedding ng humigit-kumulang 1.7 GB), kaya maaaring mangailangan ito ng malaking espasyo sa disk at koneksiyon sa network.

> Maaari mong subukan ang NLP gamit ang TensorFlow sa [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Mga tala tungkol sa helper code ng PyTorch

Nakalaan ang index 0 para sa padding at ang index 1 para sa mga hindi kilalang salita sa bokabularyo ng dataset ng mga PyTorch helper. Kapag gumagamit ng panlabas na bokabularyo nang walang `<unk>`, magbigay ng `unk` index para sa `encode` at tiyaking may katumbas itong embedding row sa modelo. Ang iniulat na epoch loss ay weighted average ng mga scalar batch loss batay sa bilang ng sample; hinahati sa dami ng halimbawa ang mga loss na pinagsama gamit ang sum reduction.

## Babala tungkol sa GPU

Sa seksiyong ito, magsasanay tayo ng medyo malalaking modelo sa ilan sa mga halimbawa.
* **Gumamit ng Computer na may GPU**: Iminumungkahing patakbuhin ang mga notebook mo sa computer na may GPU upang mabawasan ang oras ng paghihintay habang gumagamit ng malalaking modelo.
* **Mga Limitasyon sa Memorya ng GPU**: Maaaring maubusan ka ng memorya ng GPU kapag ginagamit ito, lalo na habang nagsasanay ng malalaking modelo.
* **Paggamit ng Memorya ng GPU**: Nakadepende sa iba’t ibang salik ang dami ng memorya ng GPU na nagagamit habang nagsasanay, kabilang ang laki ng minibatch.
* **Bawasan ang Laki ng Minibatch**: Kung magkaroon ka ng problema sa memorya ng GPU, subukang bawasan ang laki ng minibatch sa iyong code.
* **Pagpapalaya ng Memorya ng GPU sa TensorFlow**: Maaaring hindi maayos na mapalaya ng mga lumang bersiyon ng TensorFlow ang memorya ng GPU kapag nagsasanay ng maraming modelo sa iisang Python kernel. Para mabisang mapamahalaan ang paggamit ng memorya ng GPU, maaari mong i-configure ang TensorFlow na maglaan lamang ng memorya ng GPU kung kinakailangan.
* **Pagsasama ng Code**: Para itakda ang TensorFlow na palawakin lamang ang inilaan nitong memorya ng GPU kapag kinakailangan, idagdag ang sumusunod na code sa iyong mga notebook:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Kung interesado kang matuto tungkol sa NLP mula sa pananaw ng klasikal na ML, bisitahin ang [hanay ng mga araling ito](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Sa Seksiyong Ito
Sa seksiyong ito, matututuhan natin ang tungkol sa:

* [Pagrepresenta sa teksto bilang mga tensor](13-TextRep/README.md)
* [Mga Word Embedding](14-Embeddings/README.md)
* [Pagmomodelo ng Wika](15-LanguageModeling/README.md)
* [Mga Recurrent Neural Network](16-RNN/README.md)
* [Mga Generative Network](17-GenerativeNetworks/README.md)
* [Mga Transformer](18-Transformers/README.md)
* [Pagkilala sa mga Pinangalanang Entidad](19-NER/README.md)
* [Mga Paunang Sinanay na Malalaking Modelo ng Wika](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->