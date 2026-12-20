# NER

Takdang-aralin sa laboratoryo mula sa [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Gawain

Sa laboratoryong ito, kailangan mong magsanay ng modelo ng pagkilala sa pinangalanang entidad para sa mga terminong medikal.

## Ang Dataset

Para sanayin ang modelo ng NER, kailangan natin ng dataset na wastong nilagyan ng mga label para sa mga medikal na entidad. [BC5CDR dataset](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) naglalaman ng mga may-label na entidad ng mga sakit at kemikal mula sa mahigit 1500 papel. Maaari mong i-download ang dataset pagkatapos magparehistro sa kanilang website.

Ganito ang hitsura ng BC5CDR Dataset:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Sa dataset na ito, nasa unang dalawang linya ang pamagat at abstrak ng papel, at kasunod nito ang mga indibidwal na entidad, kasama ang mga panimulang posisyon at pangwakas na posisyon ng mga ito sa loob ng bloke ng pamagat at abstrak. Bukod sa uri ng entidad, makukuha mo rin ang ontology ID ng entidad na ito sa loob ng isang medikal na ontology.

Kakailanganin mong magsulat ng ilang Python code para i-convert ito sa BIO encoding.

## Ang Network

Maaaring gawin ang unang pagtatangka sa NER gamit ang LSTM network, gaya ng halimbawang nakita mo sa aralin. Gayunman, sa mga gawaing NLP, [arkitekturang transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), at partikular ang [mga modelong pangwika ng BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) ay nagbibigay ng mas mahusay na resulta. Nauunawaan ng mga paunang sinanay na modelong BERT ang pangkalahatang estruktura ng isang wika, at maaaring i-fine-tune para sa mga partikular na gawain gamit ang relatibong maliliit na dataset at mas mababang gastos sa pagkukuwenta.

Dahil planong gamitin ang NER sa larangang medikal, makatuwirang gumamit ng modelong BERT na sinanay sa mga tekstong medikal. Naglabas ang Microsoft Research ng isang paunang sinanay na modelong tinatawag na [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (na dating pinangalanang *PubMedBERT*; tingnan ang [publikasyon](https://arxiv.org/abs/2007.15779)). Sinanay ito mula sa simula gamit ang mga abstrak mula sa [PubMed](https://pubmed.ncbi.nlm.nih.gov/) repositoryo.

Ang *de facto* pamantayan sa pagsasanay ng mga transformer model ay ang [Hugging Face Transformers](https://huggingface.co/) library. Naglalaman din ito ng repositoryo ng mga paunang sinanay na modelong pinananatili ng komunidad, kabilang ang BiomedBERT. Para i-load at gamitin ang modelong ito, ilang linya lang ng code ang kailangan natin:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Nagbibigay ito sa atin ng `model` mismo, na binuo para sa gawaing pag-uuri ng token gamit ang `classes` bilang ng mga klase, pati na rin ang `tokenizer` object na maaaring maghati ng input text sa mga token. Kakailanganin mong i-convert ang dataset sa BIO format, habang isinasaalang-alang ang tokenization ng BiomedBERT. Maaari mong gamitin ang [kaunting Python code na ito](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) bilang inspirasyon.

## Pangunahing punto

Malapit na malapit ang gawaing ito sa aktuwal na gawaing malamang na kakailanganin mong gawin kung nais mong makakuha ng higit pang kaalaman mula sa malalaking koleksiyon ng mga tekstong natural na wika. Sa ating kaso, maaari nating ilapat ang sinanay nating modelo sa [dataset ng mga papel na may kaugnayan sa COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) at tingnan kung anong mga kaalaman ang makukuha natin. [Ang post sa blog na ito](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) at [papel na ito](https://www.mdpi.com/2504-2289/6/1/4) ay naglalarawan ng pananaliksik na maaaring gawin sa korpus na ito ng mga papel gamit ang NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->