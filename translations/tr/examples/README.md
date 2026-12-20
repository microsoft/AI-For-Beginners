# Başlangıç Seviyesine Uygun Yapay Zeka Örnekleri

Hoş geldiniz! Bu dizin, yapay zeka ve makine öğrenimine başlamanıza yardımcı olacak basit, bağımsız örnekler içerir. Her örnek, ayrıntılı açıklamalar ve adım adım anlatımlarla başlangıç seviyesine uygun olacak şekilde tasarlanmıştır.

## 📚 Örneklere Genel Bakış

| Örnek | Açıklama | Zorluk | Ön koşullar |
|---------|-------------|------------|---------------|
| [Merhaba Yapay Zeka Dünyası](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | İlk yapay zeka programınız: basit örüntü tanıma | ⭐ Başlangıç | Python temelleri |
| [Basit Sinir Ağı](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Sıfırdan bir sinir ağı oluşturun | ⭐⭐ Başlangıç+ | Python, temel matematik |
| [Görüntü Sınıflandırıcı](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Önceden eğitilmiş bir modelle görüntüleri sınıflandırın | ⭐⭐ Başlangıç+ | Python, numpy |
| [Metin Duygu Analizi](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Metnin duygusunu analiz edin (olumlu/olumsuz) | ⭐⭐ Başlangıç+ | Python |

## 🚀 Başlarken

### Ön koşullar

Python'ın yüklü olduğundan emin olun (3.8 veya üzeri önerilir). Gerekli paketleri yükleyin:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Ya da ana müfredattaki conda ortamını kullanın:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Örnekleri Çalıştırma

**Python betikleri için (.py dosyaları):**
```bash
python 01-hello-ai-world.py
```

**Jupyter not defterleri için (.ipynb dosyaları):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Öğrenme Yolu

Örnekleri sırayla incelemenizi öneririz:

1. **"Merhaba Yapay Zeka Dünyası"** - Örüntü tanımanın temellerini öğrenin
2. **Basit Bir Sinir Ağı Oluşturun** - Sinir ağlarının nasıl çalıştığını anlayın
3. **Görüntü Sınıflandırıcıyı Deneyin** - Gerçek görüntülerle yapay zekayı iş başında görün
4. **Metin Duygu Analizi Yapın** - Doğal dil işlemeyi keşfedin

## 💡 Yeni Başlayanlara İpuçları

- **Kod açıklamalarını dikkatlice okuyun** - Her satırın ne yaptığını açıklarlar
- **Denemeler yapın!** - Değerleri değiştirmeyi deneyin ve neler olduğunu görün
- **Her şeyi anlamak konusunda endişelenmeyin** - Öğrenmek zaman alır
- **Sorular sorun** - Şu kaynağı kullanın: [Tartışma panosu](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Sonraki Adımlar

Bu örnekleri tamamladıktan sonra tüm müfredatı keşfedin:
- [Yapay Zekaya Giriş](../lessons/1-Intro/README.md)
- [Sinir Ağları](../lessons/3-NeuralNetworks/README.md)
- [Bilgisayarlı Görü](../lessons/4-ComputerVision/README.md)
- [Doğal Dil İşleme](../lessons/5-NLP/README.md)

## 🤝 Katkıda Bulunma

Bu örnekleri faydalı buldunuz mu? Geliştirmemize yardımcı olun:
- Sorunları bildirin veya iyileştirme önerilerinde bulunun
- Yeni başlayanlar için daha fazla örnek ekleyin
- Belgeleri ve açıklamaları iyileştirin

---

*Unutmayın: Her uzman bir zamanlar yeni başlayandı. Keyifli öğrenmeler!! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->