# Etik ve Sorumlu Yapay Zekâ

Bu kursu neredeyse tamamladınız. Umarım artık yapay zekânın, verilerdeki ilişkileri bulmamıza ve modelleri insan davranışının bazı yönlerini taklit edecek şekilde eğitmemize olanak tanıyan çeşitli biçimsel matematiksel yöntemlere dayandığını açıkça görüyorsunuzdur. Tarihin bu noktasında yapay zekâyı, verilerden örüntüler çıkarmak ve bu örüntüleri yeni sorunları çözmek için uygulamak üzere çok güçlü bir araç olarak görüyoruz.

## [Ders öncesi kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Bununla birlikte, bilim kurguda yapay zekânın insanlık için tehlike oluşturduğu hikâyelerle sık sık karşılaşırız. Bu hikâyeler genellikle, yapay zekânın insanlarla karşı karşıya gelmeye karar verdiği bir tür yapay zekâ isyanı etrafında şekillenir. Bu da yapay zekânın bir tür duygusu olduğunu veya geliştiricilerinin öngöremediği kararlar alabildiğini ima eder.

Gerçek riskler daha sıradandır. Bu kurstaki birçok model örüntüleri öğrenmek için sayısal hesaplamalar kullanırken, diğer yapay zekâ sistemleri sembolik kurallardan yararlanır. Her iki tür de kötüye kullanım, hatalar veya tasarım tercihleri nedeniyle, kimse zarar vermek istemese bile zarar verebilir.

## Sorumlu Yapay Zekâ İlkeleri

Yapay zekânın kazara veya kasıtlı olarak kötüye kullanılmasını önlemek için Microsoft, önemli [Sorumlu Yapay Zekâ İlkeleri](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste)ilkelerini belirtir. Bu altı ilke şunlardır:

* **Adillik**: Yapay zekâ sistemleri herkese adil davranmalıdır. Geçmişteki işe alım kararlarıyla eğitilen bir işe alım modeli, geçmişteki ayrımcılığı tekrarlayabilir. Eğitim verilerini ve farklı insan grupları için elde edilen sonuçları kontrol edin ve bu durumdan etkilenen kişileri sürece dahil edin. Yalnızca verileri dengelemek bir sistemi adil kılmaz.
* **Güvenilirlik ve emniyet**: Yapay zekâ sistemleri güvenilir ve emniyetli biçimde çalışmalıdır. Modeller hata yapar ve test edildikleri verilerden farklı verilerle karşılaştıklarında farklı davranabilir. Modeli, kullanılacağı ortamda test edin. Nasıl başarısız olabileceğini düşünün ve olası zararla orantılı koruyucu önlemler ekleyin. Bir modelin puanı her zaman gerçek bir olasılık değildir: “%90 eminim” diyen bir model, zamanın %90'ından daha azında doğru olabilir.
* **Gizlilik ve güvenlik**: Yapay zekâ sistemleri güvenli olmalı ve gizliliğe saygı göstermelidir. Bir model, eğitim verilerinin bazı bölümlerini ezberleyip daha sonra açığa çıkarabilir. Yalnızca ihtiyaç duyduğunuz hassas verileri toplayın, bu verilere kimlerin erişebileceğini denetleyin ve sistemin tüm yaşam döngüsündeki riskleri gözden geçirin. Bir modeli verilerle eğitmek, o verileri özel hâle getirmez.
* **Kapsayıcılık**: Yapay zekâ sistemleri, geçmişleri ne olursa olsun herkesi güçlendirmeli ve tüm insanları sürece dahil etmelidir. Bir sistemi tasarlarken ve test ederken, engelli kişiler de dahil olmak üzere farklı ihtiyaçlara ve geçmişlere sahip kişileri sürece dahil edin. Sistemin erişilebilir olduğunu ve verilerde nadiren yer alan gruplar için iyi çalıştığını kontrol edin.
* **Şeffaflık**: Yapay zekâ sistemleri anlaşılır olmalıdır. İnsanlara yapay zekânın ne zaman kullanıldığını, ne amaçla kullanıldığını ve sınırlarının neler olduğunu bildirin. Yorumlanabilir model, insanların kararlarını açıklayabildiği modeldir. Bu yardımcı olur, ancak tek başına bir sistemin güvenli veya adil olduğunu göstermez.
* **Hesap verebilirlik**: Yapay zekâ sistemleri konusunda insanlar hesap verebilir olmalıdır. Kararlardan, izlemeden ve sorunları çözmekten hangi kişi ve kuruluşların sorumlu olduğunu belirleyin. İnsan gözetimi, ancak bu kişiler bir sonuca itiraz etme veya onu düzeltme yetkisine sahip olduğunda işe yarar. İş akışına bir kişi eklemek tek başına yeterli değildir.

## Sorumlu Yapay Zekâ Araçları

Microsoft, aşağıdaki araçları içeren [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) aracını geliştirmiştir:

* Interpretability Dashboard (InterpretML)
* Fairness Dashboard (FairLearn)
* Error Analysis Dashboard
* Şunları içeren Responsible AI Dashboard

   - EconML - ne olurdu türündeki sorulara odaklanan Nedensel Analiz aracı
   - DiCE - Karşıolgusal Analiz aracı, modelin kararını etkilemek için hangi özelliklerin değiştirilmesi gerektiğini görmenizi sağlar

Yapay Zekâ Etiği hakkında daha fazla bilgi için lütfen [bu derse](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) ödevler de içeren Makine Öğrenimi Müfredatı'ndaki göz atın.

## Gözden Geçirme ve Bireysel Çalışma

Sorumlu yapay zekâ hakkında daha fazla bilgi edinmek için bu [Learn modülünü](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) tamamlayın.

## [Ders sonrası kısa sınav](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->