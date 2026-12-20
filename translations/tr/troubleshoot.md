# AI-For-Beginners Sorun Giderme Kılavuzu

Bu kılavuz, aşağıdaki depoyu kullanırken veya katkıda bulunurken karşılaşılan yaygın sorunları çözmenize yardımcı olur: [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) Her sorun; arka plan bilgileri, belirtiler, açıklamalar ve adım adım çözümler içerir.

---

## İçindekiler

- [Genel Sorunlar](#general-issues)
- [Kurulum Sorunları](#installation-issues)
- [Yapılandırma Sorunları](#configuration-issues)
- [Not Defterlerini Çalıştırma](#running-notebooks)
- [Performans Sorunları](#performance-problems)
- [Ders Kitabı Web Sitesi Sorunları](#textbook-website-problems)
- [Katkıda Bulunma Sorunları](#contributing-issues)
- [SSS](#faq)
- [Yardım Alma](#getting-help)

---

## Genel Sorunlar

### 1. Depo Düzgün Klonlanmıyor

**Arka Plan:** Klonlama, depoyu bilgisayarınıza kopyalamanızı sağlar.

**Belirtiler:**
- Hata: `fatal: repository not found`
- Hata: `Permission denied (publickey)`

**Olası Nedenler:**
- Depo URL'si yanlış
- Yeterli izin yok
- SSH anahtarları yapılandırılmamış

**Çözümler:**
1. **Depo URL'sini kontrol edin.**  
   HTTPS URL'sini kullanın:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **SSH başarısız olursa HTTPS'ye geçin.**  
   Şunu görürseniz `Permission denied (publickey)`, SSH yerine yukarıdaki HTTPS bağlantısını kullanın.
3. **SSH anahtarlarını yapılandırın (isteğe bağlı).**  
   SSH kullanmak istiyorsanız şu kılavuzu izleyin: [GitHub'ın SSH kılavuzu](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Kurulum Sorunları

### 2. Python Ortamı Sorunları

**Arka Plan:** Depo, Python'a ve çeşitli kütüphanelere dayanır.

**Belirtiler:**
- Hata: `ModuleNotFoundError: No module named '<package>'`
- Komut dosyalarını veya not defterlerini çalıştırırken içe aktarma hataları

**Olası Nedenler:**
- Bağımlılıklar yüklenmemiş
- Yanlış Python sürümü

**Çözümler:**
1. **Bir sanal ortam oluşturun.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Bağımlılıkları yükleyin.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Python sürümünü kontrol edin.**  
   Python 3.11 veya 3.12 kullanın. Keras 3.15 ve Transformers 5.27, Python 3.11 veya daha yeni bir sürüm gerektirir. TensorFlow'un daha yeni sürümleri desteklemesine rağmen, kursta sabitlenen NumPy 1.26, SciPy 1.13 ve pandas 2.2.2 sürümleri Python 3.13 veya daha yenisi için kullanıma hazır paketler sunmaz.
   ```bash
   python --version
   ```

### 3. Jupyter Yüklü Değil

**Arka Plan:** Not defterleri, öğrenme kaynaklarının temel bir parçasıdır.

**Belirtiler:**
- Hata: `jupyter: command not found`
- Not defterleri başlatılamıyor

**Olası Nedenler:**
- Jupyter yüklü değil

**Çözümler:**
1. **Jupyter Notebook'u yükleyin.**  
   ```bash
   pip install notebook
   ```
   veya Anaconda kullanıyorsanız:
   ```bash
   conda install notebook
   ```
2. **Jupyter Notebook'u başlatın.**  
   ```bash
   jupyter notebook
   ```

### 4. Bağımlılık Sürümü Çakışmaları

**Arka Plan:** Paket sürümleri uyuşmuyorsa projeler bozulabilir.

**Belirtiler:**
- Uyumsuz sürümlerle ilgili hatalar veya uyarılar

**Olası Nedenler:**
- Eski veya çakışan Python paketleri

**Çözümler:**
1. **Temiz bir ortama yükleyin.**  
   Eski venv ortamını silin/conda ortamını silip yenisini oluşturun.
2. **Kesin sürümleri kullanın.**  
   Her zaman şunu çalıştırın:
   ```bash
   pip install -r requirements.txt
   ```
   Bu işe yaramazsa, README'de açıklandığı gibi eksik paketleri elle yükleyin.
3. **`No module named 'importlib_resources'` bir not defteri şu modülü çağırdığında `tfds.load`.**
   `tensorflow-datasets` bu paket içe aktarılır ancak yalnızca Python 3.9'dan eski sürümler için tanımlanmıştır. Güncellenmiş kurs ve NLP TensorFlow gereksinimlerinde bu paket yer alır. Bu gereksinimleri yeniden yükleyin veya şunu çalıştırın:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` şunu içe aktardığınızda `tensorflow_datasets`.**
   Eski kurs ortamlarında TensorFlow 2.17 kullanılıyordu; bu sürüm protobuf'u 5'in altında tutuyor ve daha yeni TensorFlow Datasets meta verileriyle çakışıyordu. Yalnızca protobuf'u yükseltmek yerine güncellenmiş `requirements.txt`ile yeni bir ortam oluşturun. TensorFlow artık Binder'ın `tensorflow-text==2.21.1`sürümüyle eşleşmesi için 2.21'de sabit kalıyor; ayrı NLP gereksinimleri de `tf-keras` sürümünü 2.21'de tutuyor. Bunlardan birini tek başına 2.22'ye güncellemeyin.
5. **`ValueError: NoneType copy mode not allowed` bir Keras modelini kaydederken.**
   Keras 3.16, ağırlıkları kaydederken `copy=None` değerini NumPy'ye iletiyor ancak kurstaki NumPy 1.26 bu bağımsız değişken değerini desteklemiyor. Gereksinimlerde, NumPy 1.26 ile modelleri kaydedip yeniden yükleyebilen Keras 3.15 sürümü sabitlenmiştir. Mevcut kurs ortamında NumPy'yi değiştirmek yerine güncellenmiş gereksinimleri yeniden yükleyin.

---

## Yapılandırma Sorunları

### 5. Ortam Değişkenleri Ayarlanmamış

**Arka Plan:** Bazı modüller anahtar, belirteç veya yapılandırma ayarları gerektirebilir.

**Belirtiler:**
- Hata: `KeyError` veya eksik yapılandırmayla ilgili uyarılar

**Olası Nedenler:**
- Gerekli ortam değişkenleri ayarlanmamış

**Çözümler:**
1. **Şu tür dosyaları kontrol edin: `.env.example` veya benzer dosyalar.**
2. **Bir `.env` dosyası oluşturun ve gerekli değerleri doldurun.**
3. **Ortam değişkenlerini ayarladıktan sonra terminalinizi veya IDE'nizi yeniden yükleyin.**

---

## Not Defterlerini Çalıştırma

### 6. Not Defteri Açılmıyor veya Çalışmıyor

**Arka Plan:** Jupyter not defterlerinin düzgün yapılandırılması gerekir.

**Belirtiler:**
- Not defteri başlatılamıyor
- Tarayıcı otomatik olarak açılmıyor

**Olası Nedenler:**
- Jupyter yüklü değil
- Tarayıcı yapılandırma sorunları

**Çözümler:**
1. **Jupyter'ı yükleyin (Yukarıdaki Kurulum Sorunları bölümüne bakın).**
2. **Not defterlerini elle açın.**
   - URL'yi terminalden kopyalayın (ör. `http://localhost:8888/?token=...`) ve tarayıcınıza yapıştırın.

### 7. Çekirdek Çöküyor veya Donuyor

**Arka Plan:** Not defteri çekirdekleri kaynak kısıtlamaları veya kod hataları nedeniyle çökebilir.

**Belirtiler:**
- Çekirdek kapanıyor veya tekrar tekrar yeniden başlıyor
- Bellek yetersiz hataları

**Olası Nedenler:**
- Büyük veri kümeleri
- Uyumsuz kod veya paketler

**Çözümler:**
1. **Çekirdeği yeniden başlatın.**  
   Jupyter'daki “Çekirdeği Yeniden Başlat” düğmesini kullanın.
2. **Bellek kullanımını kontrol edin.**  
   Kullanmadığınız uygulamaları kapatın.
3. **Not defterlerini bulut platformlarında çalıştırın.**  
   Şunu kullanın: [Google Colab](https://colab.research.google.com/) veya [Azure Machine Learning not defterlerini kullanın](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Performans Sorunları

### 8. Not Defterleri Yavaş Çalışıyor

**Arka Plan:** Bazı yapay zekâ görevleri önemli miktarda bellek ve CPU gücü gerektirir.

**Belirtiler:**
- Yavaş yürütme
- Dizüstü bilgisayar fanının yüksek sesle çalışması

**Olası Nedenler:**
- Büyük veri kümeleri veya modeller
- Sınırlı sistem kaynakları

**Çözümler:**
1. **Bir bulut platformu kullanın.**
   - Not defterini Colab'a yükleyin veya Azure Machine Learning not defterlerinde çalıştırın.
2. **Veri kümesinin boyutunu küçültün.**
   - Alıştırma için örnek verileri kullanın.
3. **Gereksiz programları kapatın.**
   - Sistem RAM'ini boşaltın.

### 9. TensorFlow Not Defteri Bir Evrişim İşleminde Takılmış Görünüyor

**Arka Plan:** TensorFlow, CPU'daki bazı işlemleri hızlandırmak için Intel'in oneDNN kitaplığını kullanabilir. Bu özellik varsayılan olarak açıktır ve TensorFlow başlatıldığında şu ifadeyle başlayan bir satır yazdırır: `oneDNN custom operations are on` başlarken.

**Belirtiler:**
- CPU'da evrişimli bir ağ çalıştıran bir hücre (örneğin, aktarım öğrenimi dersindeki `AdversarialCat_TF` not defterinde VGG16 ile yapılan ilk tahmin) bir veya iki CPU çekirdeği meşgulken dakikalarca çalışır
- Aynı hücre başka bir bilgisayarda saniyeler içinde tamamlanır

**Olası Nedenler:**
- Bunu ölçtüğümüz tek Windows bilgisayarında TensorFlow 2.22.0, varsayılan ayarla ilk VGG16 tahmini için 281 saniye, oneDNN kapalıyken ise 0,5 saniye gerektirdi. Hangi işlemcilerin ve TensorFlow sürümlerinin etkilendiğini bilmiyoruz; bu nedenle bunu kesin bir kural olarak değil, deneyebileceğiniz bir çözüm olarak değerlendirin.
- İlk içe aktarma işleminin yavaş olması veya modelin hâlâ indiriliyor olması. Bu farklı bir sorundur: önce indirme işleminin tamamlanmasını bekleyin.

**Çözümler:**
1. **Not defterini durdurun ve çekirdeği yeniden başlatın.**
2. **TensorFlow içe aktarılmadan önce oneDNN'i kapatın.** Bu satırları ilk hücreye, ilk ifadeden önce ekleyin `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   TensorFlow bu çekirdekte zaten içe aktarıldıysa, ayar yalnızca bir kez okunduğundan önce çekirdeği yeniden başlatın.
3. **Not defterleriniz normal hızda çalışıyorsa bu ayara dokunmayın.** Bu iki ayar hesaplamaları farklı sırayla yürütür; bu nedenle gördüğünüz sayılar biraz farklı olabilir.

---

## Ders Kitabı Web Sitesi Sorunları

### 10. Bölüm Yüklenmiyor

**Arka Plan:** Çevrimiçi ders kitabı dersleri ve bölümleri görüntüler.

**Belirtiler:**
- Bir bölüm (ör. Transformers/BERT) eksik veya açılmıyor

**Bilinen Sorun:**  
- [Sorun #303](https://github.com/microsoft/AI-For-Beginners/issues/303): “18 Transformers. BERT. ders kitabı web sitesinde açılamıyor.” Dosya adı hatasından kaynaklanıyor (`READMEtransformers.md` yerine `README.md`).

**Çözümler:**
1. **Dosya yeniden adlandırma hatalarını kontrol edin.**  
   Katkıda bulunuyorsanız bölüm dosyalarının şu şekilde adlandırıldığından emin olun: `README.md`.
2. **Eksik dosyaları bildirin.**  
   Bölüm adını ve hata ayrıntılarını içeren bir GitHub sorunu açın.

---

## Katkıda Bulunma Sorunları

### 11. PR Kabul Edilmiyor veya Derlemeler Başarısız Oluyor

**Arka Plan:** Katkıların testlerden geçmesi ve yönergeleri izlemesi gerekir.

**Belirtiler:**
- Çekme isteği reddedildi
- CI/CD işlem hattı hataları

**Olası Nedenler:**
- Testlerin başarısız olması
- Kodlama standartlarına uyulmaması

**Çözümler:**
1. **Katkıda bulunma yönergelerini okuyun.**
   - Deponun [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **deposuna özgü yönergelerine uyun.**
3. **Göndermeden önce testleri yerel olarak çalıştırın.**

---

## SSS

### Belirli modüllerle ilgili yardımı nerede bulabilirim?
- Her modülün genellikle kendi README dosyası vardır. Kurulum ve kullanım ipuçları için önce oraya bakın.

### Bir hatayı nasıl bildirebilir veya özellik isteğinde bulunabilirim?
- [Bir GitHub sorunu açın](https://github.com/microsoft/AI-For-Beginners/issues/new) ve sorunu, yeniden oluşturma adımlarıyla birlikte açıkça açıklayın.

### Sorunum listede yoksa yardım isteyebilir miyim?
- Evet! Önce mevcut sorunları arayın; sorununuzu bulamazsanız yeni bir sorun oluşturun.

---

## Yardım Alma

- **Sorunları Kontrol Edin:** [GitHub Sorunları](https://github.com/microsoft/AI-For-Beginners/issues)
- **Soru Sorun:** GitHub Discussions'ı kullanın veya bir sorun açın.
- **Topluluk:** Sohbet bağlantıları için depo bağlantılarına bakın/forum seçenekleri.

---

_Son güncelleme: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->