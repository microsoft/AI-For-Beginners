# Adlandırılmış Varlık Tanıma

Şimdiye kadar çoğunlukla tek bir NLP görevi olan sınıflandırmaya odaklandık. Ancak sinir ağlarıyla gerçekleştirilebilecek başka NLP görevleri de vardır. Bu görevlerden biri **[Adlandırılmış Varlık Tanıma](https://wikipedia.org/wiki/Named-entity_recognition)** (NER)metin içindeki yerler, kişi adları, tarih-saat aralıkları, kimyasal formüller ve benzeri belirli varlıkları tanımayla ilgilenir.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## NER Kullanımına Örnek

Amazon Alexa gibi bir sesli asistana benzer doğal dilde sohbet eden bir bot geliştirmek istediğinizi varsayalım. Akıllı sohbet botlarının çalışma şekli, *anlamaktır* girdi cümlesini metin sınıflandırmasıyla kullanıcının ne istediğini. Bu sınıflandırmanın sonucu, sözde **niyet**, olup sohbet botunun ne yapması gerektiğini belirler.

<img alt="Bot NER" src="../../../../../translated_images/tr/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Görsel yazar tarafından oluşturulmuştur

Ancak kullanıcı, ifadenin bir parçası olarak bazı parametreler de verebilir. Örneğin, hava durumunu sorarken bir konum veya tarih belirtebilir. Bir bot, eylemi gerçekleştirmeden önce bu varlıkları anlayabilmeli ve parametre alanlarını buna göre doldurmalıdır. NER tam da burada devreye girer.

> ✅ Bir başka örnek de [bilimsel tıp makalelerini incelemektir](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Aramamız gereken başlıca şeylerden biri, hastalıklar ve tıbbi maddeler gibi belirli tıbbi terimlerdir. Az sayıdaki hastalık alt dize araması kullanılarak muhtemelen çıkarılabilir; ancak kimyasal bileşikler ve ilaç adları gibi daha karmaşık varlıklar, daha gelişmiş bir yaklaşım gerektirir.

## Belirteç Sınıflandırması Olarak NER

NER modelleri esasen **belirteç sınıflandırma modelleridir**, çünkü girdi belirteçlerinin her biri için bir varlığa ait olup olmadığına ve aitse hangi varlık sınıfına girdiğine karar vermemiz gerekir.

Şu makale başlığını ele alalım:

**Triküspit kapak yetersizliği** ve **lityum karbonat** **toksisitesi** yenidoğan bir bebekte.

Buradaki varlıklar:

* Triküspit kapak yetersizliği bir hastalıktır (`DIS`)
* Lityum karbonat kimyasal bir maddedir (`CHEM`)
* Toksisite de bir hastalıktır (`DIS`)

Bir varlığın birkaç belirteç boyunca uzanabileceğine dikkat edin. Ayrıca bu örnekte olduğu gibi, art arda gelen iki varlığı birbirinden ayırmamız gerekir. Bu nedenle her varlık için iki sınıf kullanmak yaygındır: biri varlığın ilk belirtecini belirtir (genellikle `B-` ön eki kullanılır; **b**aşlangıç), diğeri ise varlığın devamını belirtir (`I-`yani **i**ç belirteci). Ayrıca `O` tüm diğer **o**belirteçleri temsil eden sınıf olarak kullanırız. Bu belirteç etiketleme yöntemine [BIO etiketleme](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (veya IOB)denir. Etiketlendiğinde başlığımız şöyle görünür:

Belirteç | Etiket
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### BIO etiketlerini okuyup yazma

Bu `B-` ön ek, yan yana bulunan aynı türden iki varlığı ayırmamızı sağlar; çünkü yeni bir `B-` etiket her zaman yeni bir varlık başlatır. Kişi (`PER`)kurum (`ORG`) ve konum (`LOC`) varlıklarını içeren genel amaçlı bir örneğe bakalım:

Belirteç | Etiket | Açıklama
------|-----|--------
Angela | B-PER | burada yeni bir kişi varlığı başlıyor
Merkel | I-PER | ...ve devam ediyor
visited | O | herhangi bir varlığın parçası değil
the | O |
United | B-ORG | burada yeni bir kurum başlıyor
Nations | I-ORG | ...ve devam ediyor
in | O |
New | B-LOC | burada yeni bir konum başlıyor
York | I-LOC | ...ve devam ediyor
. | O |

Etiketlerden varlıklara geri dönmek basit bir döngüdür: her `B-X`için yeni bir varlık başlatın, aynı türden her `I-X` üzerinde varlığı genişletin ve `O` (etiketinde veya bir sonraki varlıkta kapatın). Bir model, öncesinde aynı türden bir varlık olmayan iç etiket gibi, başıboş bir `I-X`üretebilir. Değerlendirme için varsayılan olarak kullanılan yaklaşımda olduğu gibi, varlık türü değiştiğinde bile bunu yeni bir varlığın başlangıcı olarak ele alırız: `seqeval`'in varsayılan değerlendirme yöntemi

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Yukarıdaki tabloda çalıştırıldığında şu sonucu verir `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Etiketler `["met", "Angela", "Merkel", "."]` için `O I-PER I-PER O`çözümleyici şunu döndürür `[("PER", "Angela Merkel")]`Altın etiketlerle karşılaştırıldığında `O B-PER I-PER O`, `seqeval` F1 = 1.0 verir: döndürülen varlık ile puanlanan varlık eşleşir. Eğer `I-ORG` gelirse `I-PER`, kişiyi devam ettirmek yerine bir kurum başlatır.

Yukarıda açıklanan şemaya bazen IOB2 denir. Ayrıca *IOB1* (şemasına da rastlayabilirsiniz; burada `B-` yalnızca aynı türden bitişik iki varlığı ayırmak için kullanılır) ve *BIOES* (şeması `E-` varlığın **e**ndini belirten bir etiket ile `S-` tek belirteçten oluşan varlıklar için **s**etiketini ekler). Temel fikir aynıdır; eğitim ve değerlendirmede aynı şemayı kullandığınızdan emin olun.

Belirteçler ile sınıflar arasında bire bir eşleşme oluşturmamız gerektiğinden, bu görseldeki en sağdaki **çoktan çoğa** sinir ağı modelini eğitebiliriz:

![Yaygın tekrarlayan sinir ağı örüntülerini gösteren görsel.](../../../../../translated_images/tr/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Görselin kaynağı: [bu blog yazısı](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) — [Andrej Karpathy](http://karpathy.github.io/). NER belirteç sınıflandırma modelleri, bu görseldeki en sağdaki ağ mimarisine karşılık gelir.*

## NER modellerini eğitme

NER modeli esasen bir belirteç sınıflandırma modeli olduğundan, bu görev için zaten aşina olduğumuz RNN'leri kullanabiliriz. Bu durumda, tekrarlayan ağın her bloğu bir etiket kimliği döndürür. Şu [TensorFlow not defteri](NER-TF.ipynb) belirteç sınıflandırması için bir LSTM'nin nasıl eğitileceğini gösterir.

### Önceden eğitilmiş bir dönüştürücüye ince ayar yapma

LSTM'ler iyi bir başlangıçtır; ancak uygulamada, modern NER sistemlerinin çoğunda önceden eğitilmiş bir dönüştürücüye (örneğin [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (—bkz. [önceki dersler](../18-Transformers/README.md))) ince ayar yapılır. Önceden eğitilmiş model dil hakkında zaten pek çok şeyi "bilir"; bu nedenle görece küçük bir etiketli veri kümesi ve sınırlı miktarda eğitim yeterlidir. İzlenecek yol şöyledir:

1. Önceden eğitilmiş bir model alın ve üstüne küçük bir sınıflandırma katmanı ekleyin **her** belirtecin çıktı vektörüne (; [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) kütüphanesinde buna `AutoModelForTokenClassification`)denir. Çıktı sınıfı sayısı `2 * (number of entity types) + 1`şöyledir: bir `B-` ve her varlık türü için bir `I-` sınıfı, ayrıca `O`.
2. Veri kümenizi BIO etiketli sözcüklere dönüştürün ve önceden eğitilmiş modelin belirteçleyicisiyle belirteçlere ayırın (bu konuyla ilgili ayrıntılar sonraki bölümde).
3. Her belirteç için hesaplanan olağan çapraz entropi kaybını kullanarak, küçük bir öğrenme oranıyla eğitin (yaklaşık `2e-5` ila `5e-5`) birkaç dönem boyunca.
4. Modeli varlık düzeyindeki ölçütlerle değerlendirin (aşağıya bakın) ayrılmış bir küme üzerinde ve kendi cümlelerinizde çalıştırın.

### Alt sözcük belirteçleri ve etiket hizalama

Uygulamada bir zorluk vardır. Dönüştürücü modeller tam sözcüklerle değil, **alt sözcük belirteçleriyle**: çalışır; nadir bir sözcük birkaç parçaya bölünür ve `[CLS]` ve `[SEP]` gibi özel belirteçler cümleye eklenir. Sonuç olarak belirteç sayısı artık sözcük düzeyindeki etiket sayısıyla eşleşmez! Örneğin, genel amaçlı bir BERT belirteçleyicisi `Tricuspid` sözcüğünü `Tri`, `##cus` ve `##pid` (önekini `##` bir sözcüğün devamını işaretler), bu nedenle o sözcüğe ait tek etiketle ne yapacağımıza karar vermemiz gerekir `B-DIS` .

Belirteçleyici bu konuda bize yardımcı olur: her belirtecin hangi özgün sözcükten geldiğini söyleyebilir (`word_ids()` Hugging Face tokenizers içinde). En yaygın strateji şudur:

* sözcüğün etiketini **ilk** alt sözcük belirtecine verin;
* diğer tüm belirteçlere `-100` özel değerini verin (özel belirteçlere ve devam parçalarına). Bu, PyTorch'un çapraz entropi kaybının varsayılan olarak yok saydığı değerdir; dolayısıyla bu konumlar eğitim kaybına katkıda bulunmaz ve değerlendirme sırasında atlanır.

Belirteç | Sözcük | Eğitimde kullanılan etiket
------|------|------------------------
[CLS] | *(özel)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(özel)* | -100

Başka bir seçenek, sözcüğün tüm parçalarını etiketlemek ve `B-DIS` değerini `I-DIS` devam parçaları için kullanmaktır. Hangisini seçerseniz seçin, tahmin sırasında ilk alt sözcüğün etiketini tüm sözcüğün etiketi olarak okursunuz. Şu [örnek not defteri](NER-PyTorch.ipynb) bu hizalamanın uygulamada nasıl gerçekleştirileceğini gösterir.

## NER modellerini değerlendirme

Bir NER modelinin ne kadar iyi olduğunu nasıl anlarız? İlk akla gelen fikir, **belirteç doğruluğunu**: ölçmektir: doğru etikete sahip belirteçlerin yüzdesi. Ne yazık ki bu sayı yanıltıcıdır; çünkü metinlerin çoğunda belirteçlerin çok büyük bir bölümü `O` (popüler CoNLL-2003 veri kümesinde bu oran %80'in üzerindedir). Her zaman `O` çıktısını veren bir "model", tek bir varlık bile bulamadan yüksek doğruluk elde eder!

Asıl önemsediğimiz, bütün **varlıkları**. bulup bulmadığımızdır. Varlık düzeyinde **değerlendirmede** tahmin edilen bir varlık, ancak hem sınırları *hem de* türü gerçek bir (altın) varlığınkiyle tam olarak eşleşirse doğru sayılır. Ardından şunları sayabiliriz:

* **Doğru pozitifler (TP)**: altın bir varlıkla tam olarak eşleşen tahmin edilmiş varlıklar;
* **Yanlış pozitifler (FP)**: hiçbir altın varlıkla eşleşmeyen tahmin edilmiş varlıklar;
* **Yanlış negatifler (FN)**: modelin gözden kaçırdığı altın varlıklar.

Bunlardan **kesinliği** = TP / (TP + FP) (bulunan varlıkların kaçının doğru olduğunu), **duyarlılığı** = TP / (TP + FN) (gerçek varlıkların kaçının bulunduğunu)hesaplarız; ayrıca **F1**, iki ölçütün harmonik ortalamasıdır: 2 * kesinlik × * duyarlılık / / (kesinlik + duyarlılık).

Bunun kısa bir cümlede nasıl işlediğine bakalım:

Belirteç | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Altın | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Tahmin edilen | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Model 9 belirtecin 7'sini doğru tahmin ediyor (%78 belirteç doğruluğu). Altın varlıklar `Barack Obama` (PER), `Honolulu` (LOC) ve `Hawaii` (LOC). Model `Obama` (PER), `Honolulu` ve `Hawaii`buldu. Yalnızca son ikisi tam olarak eşleşiyor; dolayısıyla TP = 2, FP = 1 (`Obama`, sınır yanlış), FN = 1 (`Barack Obama`), kesinlik = duyarlılık = F1 = 2/3 ≈ 0,67. Sınırı azıcık yanlış belirlemek bile tam bir kaçırma sayılır. Bu yüzden varlık düzeyindeki puanlar genellikle belirteç doğruluğundan daha düşüktür ve çok daha dürüst bir ölçüdür.

Bunu kendiniz uygulamanız gerekmez: [`seqeval`](https://github.com/chakki-works/seqeval) kütüphane, BIO etiket listelerinden her varlık türü için ayrı ayrı ve genel olarak varlık düzeyindeki kesinlik, duyarlılık ve F1 değerlerini hesaplar:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Birden fazla varlık türünüz varsa, tür başına puanların ortalamasını farklı yöntemlerle alabilirsiniz (*mikro* ortalama, tüm varlıkları birlikte sayar; *makro* ortalama ise her türe aynı ağırlığı verir). Uygulamanız için nadir görülen bir varlık türü özellikle önemliyse hangisini dikkate alırdınız?

## ✍️ Örnek Not Defterleri: NER

Öğrenmeye şu not defterleriyle devam edin:

* [TensorFlow ile NER](NER-TF.ipynb)
* [PyTorch ve Transformers ile NER](NER-PyTorch.ipynb) - önceden eğitilmiş küçük bir transformer'ın ince ayarlanması (DistilBERT) CoNLL-2003'ün bir alt kümesi üzerinde

PyTorch not defteri için TensorFlow derslerinden ayrı bir ortamda Python 3.11 veya 3.12 kullanın. Bu klasörden şu komutla bir ortam oluşturun: `python -m venv .venv` (önce kontrol edin `python --version` ilk). Ders paketlerini işletim sisteminize uygun komutla yükleyin:

| İşletim sistemi | Yükleme komutu |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS veya Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Not defterini VS Code'da veya mevcut Jupyter kurulumunuzda açın ve bu `.venv` ortamın çekirdeğini seçin. Not defterinin çalışma dizinini bu ders klasöründe tutun. Not defterinin ilk hücresi ayrıca `%pip install -r requirements.txt`komutunu çalıştırır; gizli veya sürümü sabitlenmemiş yüklemeler yoktur. İlk paket, veri kümesi ve model indirmeleri için internet erişimi gerekir. Varsayılan deneyde 3 dönem boyunca 2.000 eğitim cümlesi, doğrulama ve test içinse 500'er cümle kullanılır.

Bu derste NumPy 2 ve PyArrow birlikte sabitlenmiştir; çünkü mevcut PyArrow tekerlekleri NumPy 2 gerektirir. NumPy 1 gerektiren dersin Gensim ortamının üzerine bu yığını yüklemeyin.

**TAM YÜRÜTÜLDÜ, 2026-12-12:** 17 kod hücresinin tamamı varsayılan ayarlarla Linux Docker'da CPU üzerinde; Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 ve PyArrow 26.0.1 kullanılarak çalıştırıldı. Not defterinin çalışması 630,29 saniye sürdü (yaklaşık 10,5 dakika), iki hesaplama iş parçacığı ve dört CPU ile sınırlı bir kapsayıcı kullanılarak. Varlık doğrulama kesinliği/geri çağırma/F1 değeri 0,860'tı/0.868/0,864; test varlık F1 değeri 0,829'du. Doğrulama token doğruluğu %97,7 idi; her zaman `O`tahmininde bulunmanın aksine %83,6. Bunlar tek bir sabit tohumla yapılan çalıştırmanın sonuçlarıdır; garanti edilen puanlar veya donanım karşılaştırması değildir. Özel cümle örneği hâlâ `Eiffel Tower` bir kuruluş olarak yanlış sınıflandırdı.

Depo kök dizininden kod çözücü regresyon testlerini şu komutla çalıştırın: `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **TAM YÜRÜTÜLDÜ:** aynı ortamda dört testin tamamı geçti; bu dersin kod parçacığını ve not defterini de `seqeval`ile karşılaştırarak denetledi. Yürütülmüş bir kopya ve JSON raporuyla not defterinin tamamını yeniden çalıştırmak için [not defteri test aracını](../../../etc/notebook-tests/README.md)kullanın; aracın yürütme bağımlılıkları bu dersin gereksinimlerinden ayrıdır. Yerel Windows, macOS ve GPU eğitimi **ÇALIŞTIRILMADI**: bu denetimde yalnızca Linux Docker CPU kullanıldı. TensorFlow not defteri ve isteğe bağlı meydan okuma varyantları değiştirilmedi veya yeniden çalıştırılmadı.

**Açık ağırlıklı model denetimi, 2026-12-12.** Model ve tokenizer ikisi de yükleniyor `distilbert/distilbert-base-cased` revizyonunda `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, safetensors ağırlıkları kullanılarak. Model yayıncısının [sabitlediği model kartı](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) ve [güncel Transformers belgeleri](https://huggingface.co/docs/transformers/model_doc/distilbert) token sınıflandırma desteğini açıklamaktadır. Yayıncı, kullanımdan kaldırma veya sonlandırma tarihleri vermediğinden yaşam döngüsü tarihleri ve altı aylık kullanılabilirlik **DOĞRULANMADI**. Bu, barındırılan model yaşam döngüsü onayı değil, yerel bir alıştırmadır. Veri kümesi de şu revizyona sabitlenmiştir: `3a0c0677d3177b6122fceed3239dda7a5de6a514`; başka amaçlarla kullanmadan önce [veri kümesi kartını ve lisansını inceleyin](https://huggingface.co/datasets/tomaarsen/conll2003) .

> **Veri kümesi.** `NER-TF.ipynb` Kaggle'daki [Adlandırılmış Varlık Tanıma Açıklamalı Derlemi](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)üzerinde eğitilir. Dosya `ner_dataset.csv` bu depoda bulunmuyor: Kaggle'dan indirip çalıştırmadan önce not defterinin yanına yerleştirin.

## Sonuç

Bir NER modeli bir **token sınıflandırma modelidir**, ; bu da token sınıflandırması yapmak için kullanılabileceği anlamına gelir. Bu, NLP'de çok yaygın bir görevdir ve metin içindeki yerler, adlar, tarihler ve daha fazlası gibi belirli varlıkların tanınmasına yardımcı olur.

## 🚀 Meydan okuma

Adlandırılmış varlık tanıma modelini tıbbi terimler için eğitmek üzere aşağıda bağlantısı verilen ödevi tamamlayın, ardından modeli farklı bir veri kümesinde deneyin.

## [Ders sonrası sınav](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Gözden geçirme ve bireysel çalışma

Blog yazısını okuyun: [Yinelemeli Sinir Ağlarının Akıl Almaz Etkinliği](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) ve bilginizi derinleştirmek için makaledeki İleri Okuma bölümünü takip edin.

## [Ödev](lab/README.md)

Bu dersin ödevinde tıbbi varlık tanıma modeli eğitmeniz gerekecek. Bu derste açıklandığı gibi bir LSTM modeli eğiterek başlayabilir, ardından BERT transformer modelini kullanmaya geçebilirsiniz. Tüm ayrıntılar için [talimatları](lab/README.md) okuyun.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->