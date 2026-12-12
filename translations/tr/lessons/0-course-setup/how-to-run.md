# Kodu Çalıştırma

Bu müfredatta çalıştırmak isteyeceğiniz çok sayıda çalıştırılabilir örnek ve laboratuvar çalışması bulunuyor. Bunun için müfredatın parçası olarak sunulan Jupyter Notebooks’ta Python kodunu çalıştırabilmeniz gerekir. Kodu çalıştırmak için birkaç seçeneğiniz var:

## Bilgisayarınızda yerel olarak çalıştırma

Kodu bilgisayarınızda yerel olarak çalıştırmak için Python’ın yüklü olması gerekir. Önerilerden biri **[miniconda](https://conda.io/en/latest/miniconda.html)** yüklemektir; farklı Python `conda` sanal ortamları için paket yöneticisini destekleyen, oldukça hafif bir kurulumdur. **sanal ortamlar**.

miniconda’yı yükledikten sonra depoyu klonlayın ve bu ders için kullanılacak bir sanal ortam oluşturun:

```bash
git clone http://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

> **Windows notu**: Ortam oluşturma işlemi yükleme sırasında başarısız olursa `gdk-pixbuf` ve içinde `UnicodeDecodeError` öğesinden söz eden bir `gbk` codec varsa terminalinizde Python’ın UTF-8 modunu etkinleştirip yeniden deneyin. Kullandığınız terminalin söz dizimini kullanın:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Komut İstemi (`cmd.exe`) veya Anaconda İstemi:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Git Bash dâhil Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Başarısız bir deneme geride `ai4beg` ortamını bıraktıysa, etkin durumdaysa önce devre dışı bırakın ve yeniden denemeden önce bu ortamı kaldırın. Etkin bir ortam varsa önce `conda deactivate` komutunu kullanın:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Python Eklentisiyle Visual Studio Code Kullanma

Bu müfredat en iyi, şu uygulamada açıldığında kullanılır: [Visual Studio Code](http://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) ve [Python Eklentisi](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste).

> **Not**: Depoyu klonlayıp dizini VS Code’da açtığınızda, Python eklentilerini yüklemenizi otomatik olarak önerir. Ayrıca yukarıda açıklandığı şekilde miniconda’yı da yüklemeniz gerekir.

> **Not**: VS Code depoyu bir kapsayıcıda yeniden açmanızı önerirse yerel Python kurulumunu kullanmak için bu öneriyi reddetmelisiniz. 

### Tarayıcıda Jupyter Kullanma

Kendi bilgisayarınızda tarayıcı üzerinden bir Jupyter ortamı da kullanabilirsiniz. Hem klasik Jupyter hem de JupyterHub; otomatik tamamlama, kod vurgulama vb. özelliklere sahip kullanışlı bir geliştirme ortamı sunar.

Jupyter’ı yerel olarak başlatmak için dersin dizinine gidip şu komutu çalıştırın:

```bash
jupyter notebook
```
veya
```bash
jupyterhub
```
Ardından istediğiniz `.ipynb` dosyaya gidip dosyayı açabilir ve çalışmaya başlayabilirsiniz.

### Kapsayıcıda çalıştırma

Python’ı yüklemek yerine kodu bir kapsayıcıda çalıştırabilirsiniz. Depomuz, bu depo için kapsayıcı oluşturma talimatlarını içeren özel bir `.devcontainer` klasör sağladığından, VS Code kodu bir kapsayıcıda yeniden açma seçeneği sunar. Bunun için Docker’ı yüklemeniz gerekir ve süreç daha karmaşık olabilir; bu nedenle bu seçeneği daha deneyimli kullanıcılara öneriyoruz.

## Bulutta çalıştırma

Python’ı yerel olarak yüklemek istemiyorsanız ve bazı bulut kaynaklarına erişiminiz varsa, kodu bulutta çalıştırmak iyi bir alternatif olabilir. Bunu yapmanın birkaç yolu var:

* Kullanma: **[GitHub Codespaces](https://github.com/features/codespaces)**, GitHub’da sizin için oluşturulan ve tarayıcı tabanlı bir VS Code arayüzüyle erişilebilen sanal bir ortam. Codespaces’e erişiminiz varsa depodaki **Kod** düğmesine tıklayıp bir codespace başlatabilir ve hemen çalışmaya başlayabilirsiniz.
* Kullanma: **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) sizin gibi kişilerin GitHub’daki kodları denemesi için bulutta ücretsiz bilgi işlem kaynakları sunar. Ana sayfada depoyu Binder’da açmaya yarayan bir düğme bulunur. Bu düğme sizi hızla Binder sitesine götürür; site, arka planda bir kapsayıcı oluşturup sizin için sorunsuz biçimde bir Jupyter web arayüzü başlatır.

> **Not**: Kötüye kullanımı önlemek için Binder bazı web kaynaklarına erişimi engeller. Bu durum, modelleri ve/veya veri kümelerini genel İnternet’ten alan kodların bazılarının çalışmasını engelleyebilir. Bazı geçici çözümler bulmanız gerekebilir. Ayrıca Binder’ın sağladığı bilgi işlem kaynakları oldukça sınırlıdır; bu nedenle özellikle daha sonraki ve daha karmaşık derslerde eğitim yavaş olacaktır.

## GPU ile Bulutta Çalıştırma

Bu müfredatın sonraki derslerinden bazıları GPU desteğinden büyük ölçüde yararlanır. Örneğin model eğitimi, aksi durumda son derece yavaş olabilir. Özellikle buluta şu yollarla erişiminiz varsa değerlendirebileceğiniz birkaç seçenek var: [Öğrenciler için Azure](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)veya kurumunuz aracılığıyla:

* Oluşturun: [Data Science Virtual Machine](https://docs.microsoft.com/learn/modules/intro-to-azure-data-science-virtual-machine/?WT.mc_id=academic-77998-cacaste) ve Jupyter üzerinden bağlanın. Ardından depoyu doğrudan makineye klonlayıp öğrenmeye başlayabilirsiniz. NC serisi VM’ler GPU desteğine sahiptir.

> **Not**: Öğrenciler için Azure dâhil bazı aboneliklerde GPU desteği varsayılan olarak sunulmaz. Teknik destek talebi oluşturarak ek GPU çekirdekleri istemeniz gerekebilir.

* Oluşturun: [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) ve ardından buradaki Notebook özelliğini kullanın. [Bu video](https://azure-for-academics.github.io/quickstart/azureml-papers/) Azure ML not defterine bir deponun nasıl klonlanacağını ve kullanmaya nasıl başlanacağını gösterir.

Ücretsiz GPU desteği sunan Google Colab’ı da kullanabilir ve Jupyter Notebooks dosyalarını oraya yükleyerek teker teker çalıştırabilirsiniz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->