# Evcil Hayvan Yüzlerinin Sınıflandırılması

Şu kaynaktan laboratuvar ödevi: [Yapay Zekâya Giriş Müfredatı](https://github.com/microsoft/ai-for-beginners).

## Görev

Bir evcil hayvan barınağındaki tüm hayvanları kataloglamak için bir uygulama geliştirmeniz gerektiğini düşünün. Böyle bir uygulamanın harika özelliklerinden biri, fotoğraflardan ırkı otomatik olarak belirlemek olurdu. Bu, sinir ağları kullanılarak başarıyla yapılabilir.

Farklı kedi ve köpek ırklarını sınıflandırmak için evrişimli bir sinir ağını eğitmeniz gerekiyor; bunun için **Pet Faces** veri kümesini kullanabilirsiniz.

## Veri Kümesi

Şunu kullanacağız: [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), bu veri kümesi 37 farklı kedi ve köpek ırkının görüntülerini içerir.

![Üzerinde çalışacağımız veri kümesi](../../../../../../translated_images/tr/data.50b2a9d5484bdbf0.webp)

Veri kümesini indirmek için şu kod parçacığını kullanın:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Not:** Oxford-IIIT Pet Dataset görüntüleri dosya adına göre düzenlenmiştir (örneğin, `Abyssinian_1.jpg`, `Bengal_2.jpg`). Not defteri, daha kolay sınıflandırma için bu görüntüleri ırklara özgü alt dizinlerde düzenleyen kodu içerir.

## Not Defterini Başlatma

Laboratuvar çalışmasına şunu açarak başlayın: [PetFaces.ipynb](PetFaces.ipynb)

## Özet

Sıfırdan başlayarak görece karmaşık bir görüntü sınıflandırma problemini çözdünüz! Oldukça fazla sınıf vardı ve yine de makul bir doğruluk elde etmeyi başardınız! Top-k doğruluğunu ölçmek de mantıklıdır; çünkü insanlar için bile net biçimde farklı olmayan bazı sınıfları karıştırmak kolaydır.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->