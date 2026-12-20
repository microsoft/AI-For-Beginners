# Oxford Pets'i Transfer Öğrenimiyle Sınıflandırma

Laboratuvar Ödevi: [Yapay Zekâya Başlangıç Müfredatı](https://github.com/microsoft/ai-for-beginners).

## Görev

Evcil hayvanlar için bir bakım evi uygulaması geliştirip tüm evcil hayvanları kataloglamanız gerektiğini düşünün. Böyle bir uygulamanın harika özelliklerinden biri, fotoğraflardan cinsi otomatik olarak belirlemek olurdu. Bu ödevde, gerçek yaşamdan evcil hayvan görüntülerini sınıflandırmak için transfer öğrenimini kullanacağız: [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) evcil hayvan veri kümesinden.

## Veri Kümesi

Orijinal [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) evcil hayvan veri kümesini kullanacağız; bu veri kümesi 37 farklı köpek ve kedi ırkını içerir.

Veri kümesini indirmek için şu kod parçacığını kullanın:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Başlangıç Not Defteri

Laboratuvara başlamak için şu dosyayı açın: [OxfordPets.ipynb](OxfordPets.ipynb)

## Özet

Transfer öğrenimi ve önceden eğitilmiş ağlar, gerçek dünyadaki görüntü sınıflandırma problemlerini nispeten kolayca çözmemizi sağlar. Ancak önceden eğitilmiş ağlar benzer türdeki görüntülerde iyi sonuç verir ve çok farklı görüntüleri sınıflandırmaya başlarsak (ör. tıbbi görüntüler), muhtemelen çok daha kötü sonuçlar alırız.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->