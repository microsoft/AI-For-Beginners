# NER

Kazi ya maabara kutoka [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Kazi

Katika zoezi hili la maabara, unahitaji kufunza modeli ya utambuzi wa huluki zilizotajwa kwa istilahi za matibabu.

## Seti ya Data

Ili kufunza modeli ya NER, tunahitaji seti ya data iliyo na lebo sahihi za huluki za matibabu. [seti ya data ya BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) ina huluki za magonjwa na kemikali zilizo na lebo kutoka kwa zaidi ya makala 1,500. Unaweza kupakua seti ya data baada ya kujisajili kwenye tovuti yao.

Seti ya data ya BC5CDR inaonekana hivi:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Katika seti hii ya data, mistari miwili ya kwanza ina kichwa na muhtasari wa makala, kisha kuna huluki mahususi zenye nafasi za mwanzo na mwisho ndani ya sehemu ya kichwa+muhtasari. Mbali na aina ya huluki, unapata kitambulisho cha ontolojia ya huluki hii ndani ya ontolojia fulani ya matibabu.

Utahitaji kuandika msimbo wa Python ili kubadilisha hii kuwa usimbaji wa BIO.

## Mtandao

Jaribio la kwanza la NER linaweza kufanywa kwa kutumia mtandao wa LSTM, kama katika mfano uliouona wakati wa somo. Hata hivyo, katika kazi za NLP, [usanifu wa transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), na hasa [modeli za lugha za BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) hutoa matokeo bora zaidi. Modeli za BERT zilizofunzwa awali huelewa muundo wa jumla wa lugha, na zinaweza kurekebishwa kwa kazi mahususi kwa kutumia seti ndogo za data na gharama ndogo za ukokotoaji.

Kwa kuwa tunapanga kutumia NER katika mazingira ya matibabu, ni jambo la busara kutumia modeli ya BERT iliyofunzwa kwa maandishi ya matibabu. Microsoft Research imetoa modeli iliyofunzwa awali inayoitwa [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (ambayo hapo awali iliitwa *PubMedBERT*; tazama [chapisho](https://arxiv.org/abs/2007.15779)). Ilifundishwa awali kuanzia mwanzo kwa kutumia mihtasari kutoka kwenye [PubMed](https://pubmed.ncbi.nlm.nih.gov/) hazina.

Kiwango *kilichozoeleka* cha kufunza modeli za transformer ni maktaba ya [Hugging Face Transformers](https://huggingface.co/) . Pia ina hazina ya modeli zilizofunzwa awali zinazodumishwa na jumuiya, ikiwemo BiomedBERT. Ili kupakia na kutumia modeli hii, tunahitaji tu mistari michache ya msimbo:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Hii inatupatia `model` yenyewe, iliyoundwa kwa ajili ya kazi ya uainishaji wa tokeni kwa kutumia `classes` idadi ya madarasa, pamoja na `tokenizer` objekti inayoweza kugawa maandishi ya ingizo kuwa tokeni. Utahitaji kubadilisha seti ya data kuwa umbizo la BIO, ukizingatia uwekaji tokeni wa BiomedBERT. Unaweza kutumia [kipande hiki cha msimbo wa Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) kama mwongozo.

## Jambo la Kukumbuka

Kazi hii inafanana sana na kazi halisi ambayo huenda ukahitaji kufanya ikiwa unataka kupata maarifa zaidi kutoka kwa wingi mkubwa wa maandishi ya lugha asilia. Katika hali yetu, tunaweza kutumia modeli yetu iliyofunzwa kwenye [seti ya data ya makala yanayohusiana na COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) na kuona ni maarifa gani tutakayoweza kupata. [Makala haya ya blogu](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) na [makala hii ya utafiti](https://www.mdpi.com/2504-2289/6/1/4) yanaeleza utafiti unaoweza kufanywa kuhusu mkusanyiko huu wa makala kwa kutumia NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->