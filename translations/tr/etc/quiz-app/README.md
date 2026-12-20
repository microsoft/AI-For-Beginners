# Sınavlar

Bu sınavlar, yapay zekâ müfredatındaki ders öncesi ve ders sonrası sınavlarıdır: https://aka.ms/ai-beginners

## Çevrilmiş bir sınav kümesi ekleme

Eşleşen sınav yapılarını `assets/translations` klasörlerinde oluşturarak bir sınav çevirisi ekleyin. Kanonik sınavlar şu konumdadır: `assets/translations/en`. Sınavlar, derslere göre birkaç gruba ayrılmıştır. Numaralandırmayı doğru sınav bölümüyle eşleştirdiğinizden emin olun. Bu müfredatta 48 sınav vardır: 24 dersin her biri için bir ders öncesi ve bir ders sonrası sınav.

Çevirileri düzenledikten sonra, tüm dosyaları şu kurallara uygun şekilde içe aktarmak için çeviri klasöründeki index.js dosyasını düzenleyin: `en`.

Yeni çevrilmiş dosyaları içe aktarmak için `index.js` dosyasını `assets/translations` konumunda düzenleyin.

Ardından, bu uygulamada dilinizi eklemek için `App.vue` içindeki açılır menüyü düzenleyin. Yerelleştirilmiş kısaltmayı dilinizin klasör adıyla eşleştirin.

Son olarak, varsa çevrilmiş derslerdeki tüm sınav bağlantılarını, bu yerelleştirmeyi bir sorgu parametresi olarak içerecek şekilde düzenleyin: `?loc=fr` örneğin.

## Proje kurulumu

Node.js 24 LTS kullanın. Uygulama Vue 3 ve Vite kullanır. Sınav metinleri
mevcut çeviri dosyalarında tutulur; bu dosyaları seçmek için Vue I18n gerekmez.

```
npm ci
```

### Geliştirme için derler ve canlı yeniden yükleme yapar

```
npm run serve
```

### Üretim için derler ve küçültür

```
npm run build
```

### Kodu denetler

```
npm run lint
```

Kullanılabilir düzeltmeleri uygulamak için şunu çalıştırın: `npm run lint -- --fix`.

### Üretim uygulamasını test eder

```
npx playwright install chromium
npm run build
npm test
```

Tarayıcı testleri sınavlarda gezinmeyi, puanlamayı, dil seçimini ve
desteklenmeyen dil parametrelerini kapsar. Şunu çalıştırın: `npm audit --audit-level=low` kontrol etmek için
hem çalışma zamanı hem de geliştirme bağımlılıklarını bilinen güvenlik açıklarına karşı denetler.

### Yapılandırmayı özelleştirme

Şuraya bakın: [Vite yapılandırma başvurusu](https://vite.dev/config/).

Teşekkür: Bu sınav uygulamasının özgün sürümüne teşekkür ederiz: https://github.com/arpan45/simple-quiz-vue

## Azure'da dağıtım

Başlamanıza yardımcı olacak adım adım bir kılavuz:

1. Bir GitHub deposunu çatallayın
Statik web uygulamanızın kodunun GitHub deponuzda olduğundan emin olun. Bu depoyu çatallayın.

2. Azure Static Web App oluşturun
- Bir Azure hesabı [oluşturun ve](http://azure.microsoft.com)
- şuraya gidin: [Azure portalı](https://portal.azure.com) 
- “Kaynak oluştur”a tıklayın ve “Static Web App” araması yapın.
- “Oluştur”a tıklayın.

3. Static Web App'i yapılandırın
- Temel bilgiler: Abonelik: Azure aboneliğinizi seçin.
- Kaynak Grubu: Yeni bir kaynak grubu oluşturun veya mevcut bir grubu kullanın.
- Ad: Statik web uygulamanız için bir ad girin.
- Bölge: Kullanıcılarınıza en yakın bölgeyi seçin.

- #### Dağıtım ayrıntıları:
- Kaynak: “GitHub”ı seçin.
- GitHub hesabı: Azure'a GitHub hesabınıza erişme yetkisi verin.
- Kuruluş: GitHub kuruluşunuzu seçin.
- Depo: Statik web uygulamanızı içeren depoyu seçin.
- Dal: Dağıtım yapmak istediğiniz dalı seçin.

- #### Derleme ayrıntıları:
- Derleme ön ayarları: Uygulamanızın oluşturulduğu çerçeveyi seçin (ör. React, Angular, Vue vb.).
- Uygulama konumu: Uygulama kodunuzu içeren klasörü belirtin (ör. / kök dizindeyse).
- API konumu: Bir API'niz varsa konumunu belirtin (isteğe bağlı).
- Çıktı konumu: Derleme çıktısının oluşturulduğu klasörü belirtin (ör. build veya dist).

4. Gözden geçirin ve oluşturun
Ayarlarınızı gözden geçirin ve “Oluştur”a tıklayın. Azure gerekli kaynakları ayarlayacak ve deponuzda bir GitHub Actions iş akışı oluşturacaktır.

5. GitHub Actions iş akışı
Azure, deponuzda otomatik olarak bir GitHub Actions iş akışı dosyası oluşturacaktır: (.github/workflows/azure-static-web-apps-<name>.yml). Bu iş akışı derleme ve dağıtım sürecini yönetecektir.

6. Dağıtımı izleyin
GitHub deponuzdaki “Actions” sekmesine gidin.
Çalışan bir iş akışı görmelisiniz. Bu iş akışı statik web uygulamanızı derleyip Azure'a dağıtacaktır.
İş akışı tamamlandığında uygulamanız sağlanan Azure URL'sinde yayında olacaktır.

### Örnek iş akışı dosyası

GitHub Actions iş akışı dosyasının nasıl görünebileceğine dair bir örnek:
ad: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "etc/quiz-app # App source code path"
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Ek kaynaklar
- [Azure Static Web Apps belgeleri](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions belgeleri](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->