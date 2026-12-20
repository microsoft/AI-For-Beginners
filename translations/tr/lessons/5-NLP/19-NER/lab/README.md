# NER

Laboratuvar Ödevi: [Yapay Zekâya Giriş Müfredatı](https://github.com/microsoft/ai-for-beginners).

## Görev

Bu laboratuvar çalışmasında, tıbbi terimler için bir varlık adı tanıma modeli eğitmeniz gerekiyor.

## Veri Kümesi

NER modelini eğitmek için, tıbbi varlıkları uygun şekilde etiketlenmiş bir veri kümesine ihtiyacımız var. [BC5CDR veri kümesi](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) 1500'den fazla makaleden alınmış etiketli hastalık ve kimyasal varlıkları içerir. Web sitelerine kaydolduktan sonra veri kümesini indirebilirsiniz.

BC5CDR veri kümesi şu şekildedir:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Bu veri kümesinde, ilk iki satırda makalenin başlığı ve özeti, ardından da başlık+özet bloğundaki başlangıç ve bitiş konumlarıyla birlikte tek tek varlıklar bulunur. Varlık türüne ek olarak, bu varlığın bazı tıbbi ontolojilerdeki ontoloji kimliğini de edinirsiniz.

Bunu BIO kodlamasına dönüştürmek için Python kodu yazmanız gerekecek.

## Ağ

NER'ye yönelik ilk deneme, derste gördüğünüz örneğimizde olduğu gibi bir LSTM ağı kullanılarak yapılabilir. Ancak NLP görevlerinde, [dönüştürücü mimarisi](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), özellikle [BERT dil modelleri](https://en.wikipedia.org/wiki/BERT_(language_model)) çok daha iyi sonuçlar verir. Önceden eğitilmiş BERT modelleri bir dilin genel yapısını anlar ve görece küçük veri kümeleri ve hesaplama maliyetleriyle belirli görevlere göre ince ayar yapılabilir.

NER'yi tıbbi bir senaryoda uygulamayı planladığımız için, tıbbi metinlerle eğitilmiş bir BERT modeli kullanmak mantıklıdır. Microsoft Research, adı [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (önceden *PubMedBERT*; yayına bakın: [yayını](https://arxiv.org/abs/2007.15779)). Sıfırdan, [PubMed](https://pubmed.ncbi.nlm.nih.gov/) deposundaki özetler üzerinde önceden eğitilmiştir.

Dönüştürücü modellerini eğitmenin *fiilî* standardı ise [Hugging Face Transformers](https://huggingface.co/) kitaplığıdır. Ayrıca BiomedBERT de dahil olmak üzere topluluk tarafından sürdürülen önceden eğitilmiş modellerin yer aldığı bir depo da içerir. Bu modeli yükleyip kullanmak için yalnızca birkaç satır kod yazmamız yeterlidir:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Bu bize `model` kendisiyle birlikte, belirteç sınıflandırma görevi için `classes` sınıf sayısı kullanılarak oluşturulmuş olanı ve ayrıca `tokenizer` girdi metnini belirteçlere ayırabilen nesneyi verir. BiomedBERT belirteçlemesini dikkate alarak veri kümesini BIO biçimine dönüştürmeniz gerekecek. İlham almak için [bu Python kodu parçasını](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) kullanabilirsiniz.

## Özet

Bu görev, büyük miktardaki doğal dil metinlerinden daha fazla içgörü edinmek istediğinizde muhtemelen karşılaşacağınız gerçek göreve çok yakındır. Bizim durumumuzda, eğittiğimiz modeli [COVID ile ilgili makalelerden oluşan veri kümesine](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) uygulayabilir ve hangi içgörüleri elde edebileceğimizi görebiliriz. [Bu blog yazısı](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) ve [bu makale](https://www.mdpi.com/2504-2289/6/1/4) bu makale külliyatı üzerinde NER kullanılarak yapılabilecek araştırmayı açıklıyor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->