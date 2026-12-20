# Kodu Çalıştırma

Bu müfredatta çalıştırmak isteyeceğiniz çok sayıda çalıştırılabilir örnek ve laboratuvar çalışması bulunuyor. Bunları çalıştırabilmek için müfredat kapsamında sunulan Jupyter Notebooks'ta Python kodu çalıştırmanız gerekir. Kodu çalıştırmak için birkaç seçeneğiniz var:

## Bilgisayarınızda yerel olarak çalıştırma

Kodu bilgisayarınızda yerel olarak çalıştırmak için Python'ın yüklü olması gerekir. Önerilerden biri, **[miniconda](https://conda.io/en/latest/miniconda.html)** yüklemektir; bu, `conda` paket yöneticisini destekleyen **sanal ortamlar**.

oldukça hafif bir kurulumdur. miniconda'yı yükledikten sonra depoyu klonlayın ve bu ders için kullanılacak bir sanal ortam oluşturun:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Ders, NumPy 1.26, SciPy 1.13 ve pandas 2.2.2 ile TensorFlow 2.21 kullanır. `environment.yml` dosyası Python 3.12'yi sabitler; Binder ortamı ise 3.11 kullanır. Bunun yerine kendi ortamınızı oluşturuyorsanız, sabitlenmiş tüm paketlerin birlikte yüklenebilmesi için Python 3.11 veya 3.12 kullanın.

Bazı dersler TensorFlow veya PyTorch'un başka sürümleri için yazılmıştır ve bunlardan bazılarının README dosyasında ya da not defterinde bu belirtilir. Ek paketleri yüklemeden önce bu tür notları okuyun. Bir ders farklı sürümler gerektiriyorsa, paketleri `ai4beg`.

> **Windows notu**: Ortam oluşturma işlemi `gdk-pixbuf` yüklenirken bir `UnicodeDecodeError` belirten `gbk` hatasıyla başarısız olursa, terminalinizde Python'ın UTF-8 modunu etkinleştirin ve yeniden deneyin. Kullandığınız terminale uygun sözdizimini kullanın:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Komut İstemi (`cmd.exe`) veya Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash (Git Bash dâhil):**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Başarısız bir denemeden sonra geride bir `ai4beg` ortamı kaldıysa, yeniden denemeden önce ortamı devre dışı bırakıp kaldırın. Etkin bir ortam varsa önce `conda deactivate` kullanın:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Python Uzantısıyla Visual Studio Code Kullanma

Müfredatı [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) ve [Python uzantısı](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) ile [Jupyter uzantısı](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

bir not defteri açın ve **Çekirdeği Seç** seçeneğini kullanarak sağ üst köşeden
kendi `ai4beg` ortamınızı seçin. Çekirdek, not defteri
hücrelerini çalıştıran Python işlemidir; doğru çekirdeği seçmek, yüklediğiniz paketleri kullanıma açar.
Ortam görünmüyorsa [VS Code not defteri kılavuzuna](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) bakın.

> **Not**: VS Code, depoyu bir kapsayıcıda yeniden açmanızı önerirse yerel Python kurulumunu kullanmak için bu öneriyi reddedin. 

### Tarayıcıda Jupyter Kullanma

Jupyter Notebook veya JupyterLab'ı kendi bilgisayarınızdaki bir tarayıcıda da kullanabilirsiniz.
Her ikisi de not defteri hücrelerini düzenlemek ve çalıştırmak için etkileşimli bir ortam sunar.

Jupyter'ı yerel olarak başlatmak için ortamınızı `conda activate ai4beg`etkinleştirin, dersin dizinine gidin ve şu komutu çalıştırın:

```bash
jupyter notebook
```
veya
```bash
jupyter lab
```
Daha sonra istediğiniz `.ipynb` dosyasına gidip dosyayı açabilir ve çalışmaya başlayabilirsiniz.

Bir örneği denetlerken hücreleri yeni bir çekirdekte yukarıdan aşağıya çalıştırın. Eski çıktılar, mevcut kodun çalışıp çalışmadığını göstermez. Çalıştırmadan önce kodu inceleyin ve güvenmediğiniz kaynaklardan gelen not defterlerini veya indirilen modelleri açmayın.

> **Katkıda bulunanlar için**: not defterlerini test etme ve sonuçları kaydetme konusunda bilgi almak için [not defteri çalıştırma kılavuzuna](../../etc/notebook-tests/README.md).

### bakın.

Kapsayıcıda Çalıştırma `.devcontainer` Python yüklemeye bir alternatif, kodu bir kapsayıcıda çalıştırmaktır. Depomuzda bu depo için bir kapsayıcının nasıl oluşturulacağını belirten özel bir

## klasörü bulunduğundan VS Code, kodu bir kapsayıcıda yeniden açma seçeneği sunar. Bunun için Docker'ın yüklenmesi gerekir ve süreç daha karmaşıktır; bu nedenle bu seçeneği daha deneyimli kullanıcılara öneriyoruz.

Bulutta Çalıştırma

* Python'ı yerel olarak yüklemek istemiyorsanız ve bazı bulut kaynaklarına erişiminiz varsa, kodu bulutta çalıştırmak iyi bir alternatif olabilir. Bunu yapmanın birkaç yolu var: **[GitHub Codespaces](https://github.com/features/codespaces)**, kullanabilirsiniz. Bu, GitHub'da sizin için oluşturulan ve VS Code'un tarayıcı arayüzü üzerinden erişilebilen bir sanal ortamdır. Codespaces erişiminiz varsa depodaki **Kod** düğmesine tıklayıp bir codespace başlatmanız yeterlidir; hemen çalışmaya başlayabilirsiniz.
* Binder **[kullanabilirsiniz.](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) GitHub'daki kodları denemeniz için bulutta ücretsiz bilgi işlem kaynakları sunar. Ön sayfada depoyu Binder'da açan bir düğme bulunur; bu düğme sizi hızla Binder sitesine götürür. Site, temel bir kapsayıcı oluşturur ve sizin için sorunsuz bir şekilde Jupyter web arayüzünü başlatır.

> **Not**: Binder bazı web kaynaklarına erişimi engeller; bu nedenle modelleri veya veri kümelerini indiren not defterleri burada çalışmayabilir. Kısıtlamaları aşmaya çalışmak yerine uyumlu bir yerel ortam veya erişiminiz olan bir bulut hizmeti kullanın. Binder'ın bilgi işlem kaynakları da sınırlıdır, bu nedenle sonraki derslerde eğitim yavaş olabilir.

## Bulutta GPU ile Çalıştırma

Bu müfredatın sonraki derslerinden bazıları GPU desteğinden büyük ölçüde yararlanabilir. Örneğin model eğitimi, GPU desteği olmadığında dayanılmaz derecede yavaş olabilir. Özellikle buluta şu yollarla erişiminiz varsa kullanabileceğiniz birkaç seçenek bulunuyor: [Öğrenciler için Azure](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)veya kurumunuz aracılığıyla:

* Bir [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) oluşturun ve Jupyter üzerinden bu makineye bağlanın. Ardından depoyu doğrudan makineye klonlayıp öğrenmeye başlayabilirsiniz. NC serisi sanal makineler GPU desteği sunar.

> **Not**: Öğrenciler için Azure dâhil bazı aboneliklerde GPU desteği varsayılan olarak sunulmaz. Teknik destek talebi oluşturarak ek GPU çekirdekleri istemeniz gerekebilir.

* Bir [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) oluşturun ve oradaki Not Defteri özelliğini kullanın. [Bu video](https://azure-for-academics.github.io/quickstart/azureml-papers/) Azure ML not defterine bir deponun nasıl klonlanacağını ve kullanılmaya nasıl başlanacağını gösteriyor.

Ücretsiz GPU desteği sunan Google Colab'ı da kullanabilir ve Jupyter Notebooks dosyalarını oraya yükleyerek tek tek çalıştırabilirsiniz.

**GPU'ya güvenmeden önce**

* GPU kullanılabilirliği donanımınıza, hizmet kotalarınıza ve aboneliğinize bağlıdır. Fiyatları kontrol edin ve işiniz bittiğinde bulut bilişimini durdurun.
* TensorFlow 2.11 ve sonraki sürümler, yerel Windows üzerinde CUDA GPU kullanamaz. WSL2 veya Linux kullanın ya da CPU'da çalıştırın.
* Platformunuza uygun [TensorFlow yükleme kılavuzunu](https://www.tensorflow.org/install/pip) veya [PyTorch yükleme seçicisini](https://pytorch.org/get-started/locally/) izleyin. CUDA paket sürümlerini karıştırmayın.

## İsteğe bağlı: dil modeli ek özellikleri

Jupyter'ın nerede çalıştığı ile dil modelinin nerede çalıştığı birbirinden bağımsız seçimlerdir. Temel dersi Azure hesabı, aboneliği veya model API anahtarı olmadan kendi bilgisayarınızda takip edebilirsiniz. Derslerin yanında bir dil modelini denemek isterseniz, isteğe bağlı iki ek seçenek mevcuttur: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) bilgisayarınızda bir model çalıştırır; [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) ise kendi Azure aboneliğinizdeki bir model dağıtımını kullanır ve bu ücretli olabilir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->