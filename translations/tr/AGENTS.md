# AGENTS.md

## Projeye Genel Bakış

AI for Beginners, yapay zekânın temellerini kapsayan 12 haftalık, 24 derslik kapsamlı bir müfredattır. Bu eğitim deposunda Jupyter Notebooks kullanılarak hazırlanan uygulamalı dersler, sınavlar ve pratik laboratuvar çalışmaları bulunur. Müfredat şunları kapsar:

- Bilgi Temsili ve Uzman Sistemlerle Sembolik Yapay Zekâ
- TensorFlow ve PyTorch ile Sinir Ağları ve Derin Öğrenme
- Bilgisayarla Görme teknikleri ve mimarileri
- Doğal Dil İşleme (NLP) transformer'lar ve BERT dâhil
- Uzmanlık konuları: Genetik Algoritmalar, Pekiştirmeli Öğrenme, Çok Etmenli Sistemler
- Yapay Zekâ Etiği ve Sorumlu Yapay Zekâ ilkeleri

**Temel Teknolojiler:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (sınav uygulaması için)

**Mimari:** Konu alanlarına göre düzenlenmiş Jupyter Notebooks içeren, Vue.js tabanlı bir sınav uygulaması ve kapsamlı çok dilli destekle tamamlanan eğitim içeriği deposu.

## Kurulum Komutları

### Birincil Geliştirme Ortamı (Python/Jupyter)

Müfredat, Python ve Jupyter Notebooks ile çalışacak şekilde tasarlanmıştır. Önerilen yöntem miniconda kullanmaktır:

```bash
# Clone the repository
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners

# Create and activate conda environment
conda env create --name ai4beg --file environment.yml
conda activate ai4beg

# Start Jupyter Notebook
jupyter notebook
# OR
jupyter lab
```

### Alternatif: devcontainer kullanımı

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Sınav Uygulamasını Kurma

Sınav uygulaması, burada bulunan ayrı bir Vue.js uygulamasıdır `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Geliştirme İş Akışı

### Jupyter Notebooks ile Çalışma

1. **Yerel Geliştirme:**
   - conda ortamını etkinleştirin: `conda activate ai4beg`
   - Jupyter'ı başlatın: `jupyter notebook` veya `jupyter lab`
   - ders klasörlerine gidip dosyaları açın `.ipynb` dosyaları
   - dersleri takip etmek için hücreleri etkileşimli olarak çalıştırın

2. **Python Eklentisiyle VS Code:**
   - Depoyu VS Code'da açın
   - Python eklentisini yükleyin
   - VS Code, conda ortamını otomatik olarak algılar ve kullanır
   - dosyaları açın `.ipynb` doğrudan VS Code'da

3. **Bulut Üzerinde Geliştirme:**
   - **GitHub Codespaces:** "Code" → "Codespaces" → "Create codespace on main" seçeneklerine tıklayın
   - **Binder:** Tarayıcıda başlatmak için README'deki Binder rozetini kullanın
   - Not: Binder'ın kaynakları sınırlıdır ve web erişimiyle ilgili bazı kısıtlamaları vardır

### İleri Düzey Dersler için GPU Desteği

İlerleyen dersler GPU hızlandırmasından önemli ölçüde yararlanır:

- **Azure Data Science VM:** GPU desteği olan NC serisi VM'leri kullanın
- **Azure Machine Learning:** GPU işlem gücüne sahip not defteri özelliklerini kullanın
- **Google Colab:** Notebooks dosyalarını tek tek yükleyin (ücretsiz GPU desteği sunar)

### Sınav Uygulaması Geliştirme

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Test Talimatları

Bu depo, yazılım testlerinden ziyade eğitim içeriğine odaklanır. Geleneksel bir test paketi yoktur.

### Doğrulama Yöntemleri:

1. **Jupyter Notebooks:** Kod örneklerinin çalıştığını doğrulamak için hücreleri sırayla çalıştırın
2. **Sınav Uygulaması Testi:** Geliştirme sunucusu üzerinden elle test etme
3. **Çeviri Doğrulaması:** çevrilmiş içeriği denetleyin `translations/` klasöründe
4. **Sınav Uygulaması Lint Denetimi:** `npm run lint` içinde `etc/quiz-app/`

### Kod Örneklerini Çalıştırma:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Kod Stili

### Python Kod Stili

- Eğitim amaçlı kodlarda standart Python kuralları
- Optimizasyondan çok öğrenmeye öncelik veren, açık ve okunaklı kod
- Temel kavramları açıklayan yorumlar
- Jupyter Notebook uyumlu: hücreler mümkün olduğunca kendi içinde bağımsız olmalıdır
- Ders içeriği için katı lint kuralları yoktur

### JavaScript/Vue.js (Sınav Uygulaması)

- ESLint yapılandırması şurada `etc/quiz-app/eslint.config.js`
- Çalıştırın `npm run lint` sorunları denetlemek için veya `npm run lint -- --fix` düzeltmeleri uygulamak için
- Vite ve Node.js 24 LTS ile Vue 3 Options API kuralları
- Bileşen tabanlı mimari

### Dosya Düzeni

```
lessons/
  ├── 0-course-setup/          # Setup instructions
  ├── 1-Intro/                 # Introduction to AI
  ├── 2-Symbolic/              # Symbolic AI
  ├── 3-NeuralNetworks/        # Neural Networks basics
  ├── 4-ComputerVision/        # Computer Vision
  ├── 5-NLP/                   # Natural Language Processing
  ├── 6-Other/                 # Other AI techniques
  ├── 7-Ethics/                # AI Ethics
  └── X-Extras/                # Additional content

etc/
  ├── quiz-app/                # Vue.js quiz application
  └── quiz-src/                # Quiz source files

translations/                  # Multi-language translations
```

## Derleme ve Dağıtım

### Jupyter İçeriği

Derleme süreci gerekmez; Jupyter Notebooks doğrudan çalıştırılır.

### Sınav Uygulaması

```bash
cd etc/quiz-app

# Development
npm run serve

# Production build
npm run build  # Outputs to etc/quiz-app/dist/

# Deploy to Azure Static Web Apps
# Azure automatically creates GitHub Actions workflow
# See etc/quiz-app/README.md for detailed deployment instructions
```

### Dokümantasyon Sitesi

Depo, dokümantasyon için Docsify kullanır:
- `index.html` giriş noktası olarak kullanılır
- Derleme gerekmez; doğrudan GitHub Pages üzerinden sunulur
- Şuradan erişin: https://microsoft.github.io/AI-For-Beginners/

## Katkıda Bulunma Kuralları

### Pull Request Süreci

1. **Başlık Biçimi:** Değişikliği açıklayan açık ve bilgilendirici başlıklar
2. **CLA Gerekliliği:** Microsoft CLA imzalanmış olmalıdır (otomatik denetim)
3. **İçerik Kuralları:**
   - Eğitim odağını ve başlangıç seviyesine uygun yaklaşımı koruyun
   - Notebooks dosyalarındaki tüm kod örneklerini test edin
   - Notebooks dosyalarının baştan sona çalıştığından emin olun
   - İngilizce içeriği değiştiriyorsanız çevirileri güncelleyin
4. **Sınav Uygulaması Değişiklikleri:** Çalıştırın `npm run lint` değişiklikleri kaydetmeden önce

### Çeviri Katkıları

- Çeviriler, co-op-translator kullanılarak GitHub Actions üzerinden otomatikleştirilir
- Elle yapılan çeviriler şuraya eklenir `translations/<language-code>/`
- Sınav uygulaması çevirileri şurada bulunur `etc/quiz-app/src/assets/translations/`
- Desteklenen diller: 40'tan fazla dil (Tam liste için README'ye bakın)

### Aktif Katkı Alanları

Güncel ihtiyaçlar için bkz. `etc/CONTRIBUTING.md` :
- Derin Pekiştirmeli Öğrenme bölümleri
- Nesne Algılama iyileştirmeleri
- Adlandırılmış Varlık Tanıma örnekleri
- Özel gömme eğitimi örnekleri

## Ortam Yapılandırması

### Gerekli Bağımlılıklar

```bash
# Core Python packages (from requirements.txt)
tensorflow==2.17.0
torch (via conda)
torchvision (via conda)
keras==3.5.0
opencv (via conda)
scikit-learn
numpy==1.26
pandas==2.2.2
matplotlib==3.9
jupyter
```

### Ortam Değişkenleri

Temel kullanım için özel ortam değişkenleri gerekmez.

Azure dağıtımları için (sınav uygulaması):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure tarafından otomatik olarak ayarlanır)

## Hata Ayıklama ve Sorun Giderme

### Sık Karşılaşılan Sorunlar

**Sorun:** Conda ortamı oluşturulamıyor
- **Çözüm:** Önce conda'yı güncelleyin: `conda update conda -y`
- Yeterli disk alanı olduğundan emin olun (50 GB önerilir)

**Sorun:** Jupyter kernel'ı bulunamadı
- **Çözüm:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Sorun:** Notebooks dosyalarında GPU algılanmıyor
- **Çözüm:** 
  - CUDA kurulumunu doğrulayın: `nvidia-smi`
  - PyTorch GPU desteğini denetleyin: `python -c "import torch; print(torch.cuda.is_available())"`
  - TensorFlow GPU desteğini denetleyin: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Sorun:** Sınav uygulaması başlamıyor
- **Çözüm:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Sorun:** Binder zaman aşımına uğruyor veya indirmeleri engelliyor
- **Çözüm:** Kaynaklara daha iyi erişim için GitHub Codespaces'i veya yerel kurulumu kullanın

### Bellek Sorunları

Bazı dersler önemli miktarda RAM gerektirir (8 GB veya üzeri önerilir):
- Kaynak yoğun dersler için bulut VM'leri kullanın
- Modelleri eğitirken diğer uygulamaları kapatın
- Bellek yetersiz kalırsa Notebooks dosyalarındaki toplu işlem boyutlarını küçültün

## Ek Notlar

### Ders Eğitmenleri için

- Öğretim kılavuzu için bkz. `lessons/0-course-setup/for-teachers.md` dersleri kendi içinde bağımsızdır ve sırayla ya da tek tek işlenebilir
- Tahmini süre: haftada 2 ders olacak şekilde 12 hafta
- Bulut Kaynakları

### Öğrenciler için Azure

- **Öğrenciler için ücretsiz krediler:** Microsoft Learn
- **İlgili öğrenme yollarına içerik boyunca bağlantı verilmiştir:** Binder
- **Ücretsizdir ancak kaynakları sınırlıdır ve bazı ağ kısıtlamaları vardır:** Kod Çalıştırma Seçenekleri

### Yerel

1. **Önerilen (Tam kontrol, en iyi performans, GPU desteği):** GitHub Codespaces
2. **Bulut tabanlı VS Code; hızlı erişim için uygun:** Binder
3. **Tarayıcı tabanlı Jupyter; ücretsiz ancak sınırlı:** Azure ML Notebooks
4. **GPU desteği sunan kurumsal seçenek:** Google Colab
5. **Notebooks dosyalarını tek tek yükleyin; ücretsiz GPU katmanı kullanılabilir:** Notebooks ile Çalışma

### Notebooks, öğrenme amacıyla hücre hücre çalıştırılacak şekilde tasarlanmıştır

- Birçok notebook, veri kümelerini ilk çalıştırmada indirir
- zaman alabilir (Bazı modellerin makul eğitim süreleri için GPU gerekir)
- İşlem gereksinimlerini azaltmak amacıyla mümkün olduğunda önceden eğitilmiş modeller kullanılır
- Performansla İlgili Hususlar

### İlerleyen bilgisayarla görme dersleri

- CNN'ler, GAN'lar (GPU'dan yararlanır) NLP transformer dersleri önemli miktarda RAM gerektirebilir
- Sıfırdan eğitim öğretici olsa da zaman alır
- Transfer öğrenimi örnekleri eğitim süresini en aza indirir
- AI for Beginners

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->