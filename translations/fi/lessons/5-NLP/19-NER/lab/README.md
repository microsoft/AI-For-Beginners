# NER

Laboratoriotehtävä kurssilta [Tekoälyä aloittelijoille -opetussuunnitelma](https://github.com/microsoft/ai-for-beginners).

## Tehtävä

Tässä laboratoriossa sinun tulee kouluttaa lääketieteellisiä termejä tunnistava nimettyjen entiteettien tunnistusmalli.

## Aineisto

NER-mallin kouluttamiseen tarvitsemme asianmukaisesti merkityn aineiston, jossa on lääketieteellisiä entiteettejä. [BC5CDR-aineisto](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) sisältää merkittyjä sairauksia ja kemiallisia entiteettejä yli 1 500 artikkelista. Voit ladata aineiston rekisteröitymällä sen verkkosivustolla.

BC5CDR-aineisto näyttää tältä:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Tässä aineistossa kaksi ensimmäistä riviä sisältävät artikkelin otsikon ja tiivistelmän, minkä jälkeen luetellaan yksittäiset entiteetit sekä niiden alku- ja loppukohdat otsikon ja tiivistelmän sisältävässä tekstilohkossa. Entiteettityypin lisäksi saat entiteetin ontologiatunnisteen jossakin lääketieteellisessä ontologiassa.

Sinun on kirjoitettava Python-koodia tämän muuntamiseksi BIO-koodaukseksi.

## Verkko

Ensimmäisen NER-yrityksen voi tehdä käyttämällä LSTM-verkkoa, kuten oppitunnilla näkemässämme esimerkissä. NLP-tehtävissä kuitenkin [muuntaja-arkkitehtuuri](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), ja erityisesti [BERT-kielimallit](https://en.wikipedia.org/wiki/BERT_(language_model)) tuottavat paljon parempia tuloksia. Esikoulutetut BERT-mallit ymmärtävät kielen yleisen rakenteen, ja niitä voidaan hienosäätää tiettyihin tehtäviin suhteellisen pienillä aineistoilla ja laskennallisilla kustannuksilla.

Koska aiomme soveltaa NER:iä lääketieteelliseen käyttötapaukseen, on järkevää käyttää lääketieteellisillä teksteillä koulutettua BERT-mallia. Microsoft Research on julkaissut esikoulutetun mallin nimeltä [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (aiemmin nimeltään *PubMedBERT*; katso [julkaisu](https://arxiv.org/abs/2007.15779)). Se esikoulutettiin alusta alkaen [PubMed](https://pubmed.ncbi.nlm.nih.gov/) tietovaraston tiivistelmillä.

Käytännössä *vakiintunut* standardi muuntajamallien kouluttamiseen on [Hugging Face Transformers](https://huggingface.co/) kirjasto. Se sisältää myös yhteisön ylläpitämien esikoulutettujen mallien tietovaraston, mukaan lukien BiomedBERTin. Tämän mallin lataamiseen ja käyttämiseen tarvitaan vain muutama rivi koodia:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Tämä antaa meille `model` itse, joka on rakennettu tokenien luokittelutehtävää varten käyttäen `classes` luokkien määrää sekä `tokenizer` oliota, joka voi jakaa syötetyn tekstin tokeneiksi. Sinun on muunnettava aineisto BIO-muotoon BiomedBERTin tokenisointi huomioiden. Voit käyttää [tätä Python-koodiesimerkkiä](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) esimerkkinä.

## Yhteenveto

Tämä tehtävä on hyvin lähellä todellista tehtävää, johon todennäköisesti törmäät, jos haluat saada lisää tietoa suurista määristä luonnollisen kielen tekstejä. Meidän tapauksessamme voimme soveltaa kouluttamaamme mallia [COVID-aiheisten artikkelien aineistoon](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) ja katsoa, millaisia havaintoja voimme tehdä. [Tässä blogikirjoituksessa](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) ja [tässä artikkelissa](https://www.mdpi.com/2504-2289/6/1/4) kuvataan tutkimusta, jota tässä artikkeliaineistossa voidaan tehdä NER:n avulla.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->