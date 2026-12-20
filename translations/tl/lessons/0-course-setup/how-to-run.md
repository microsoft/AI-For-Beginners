# Paano Patakbuhin ang Code

Maraming executable na halimbawa at laboratoryo ang kurikulum na ito na maaaring gusto mong patakbuhin. Para magawa ito, kailangan mong makapagpatakbo ng Python code sa mga Jupyter Notebook na kasama sa kurikulum na ito. May ilang opsyon ka para patakbuhin ang code:

## Patakbuhin nang lokal sa iyong computer

Para patakbuhin nang lokal ang code sa iyong computer, kailangan mong mag-install ng Python. Isang mungkahi ang pag-install ng **[miniconda](https://conda.io/en/latest/miniconda.html)** —medyo magaan itong installation na sumusuporta sa `conda` package manager para sa iba't ibang **virtual environment**.

Pagkatapos mong mag-install ng miniconda, i-clone ang repository at gumawa ng virtual environment na gagamitin para sa kursong ito:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Gumagamit ang kurso ng TensorFlow 2.21 kasama ang NumPy 1.26, SciPy 1.13 at pandas 2.2.2. Itinatakda ng `environment.yml` file ang Python 3.12, at gumagamit ang Binder environment ng 3.11. Kung gagawa ka naman ng sarili mong environment, gumamit ng Python 3.11 o 3.12 para mai-install nang magkakasama ang lahat ng package na nakatakda rito.

Isinulat ang ilang aralin para sa ibang bersyon ng TensorFlow o PyTorch, at nakasaad iyon sa README o notebook ng ilan sa mga ito. Basahin ang anumang ganitong paalala bago ka mag-install ng mga karagdagang package. Kung kailangan ng aralin ng ibang mga bersyon, gumawa na lang ng hiwalay na environment para rito sa halip na mag-upgrade ng mga package sa `ai4beg`.

> **Paalala para sa Windows**: Kung mabigo ang paggawa ng environment habang ini-install ang `gdk-pixbuf` kasama ang `UnicodeDecodeError` na bumabanggit sa `gbk` codec, paganahin ang UTF-8 mode ng Python sa iyong terminal at subukang muli. Gamitin ang syntax para sa terminal na ginagamit mo:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Command Prompt (`cmd.exe`) o Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, kasama ang Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Kung naiwan ng nabigong pagsubok ang `ai4beg` environment, i-deactivate ito at alisin bago subukang muli. Gamitin muna ang `conda deactivate` kapag aktibo ang isang environment:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Paggamit ng Visual Studio Code kasama ang Python Extension

Buksan ang kurikulum sa [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) kasama ang [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) at [Jupyter extension](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Magbukas ng notebook at gamitin ang **Pumili ng Kernel** sa kanang sulok sa itaas nito para piliin ang
iyong `ai4beg` environment. Ang kernel ay proseso ng Python na nagpapatakbo sa mga
cell ng notebook; kapag pinili ang tama, magagamit mo ang mga naka-install mong package.
Tingnan ang [gabay sa notebook ng VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) kung hindi lumilitaw ang environment.

> **Paalala**: Kung imungkahi ng VS Code na buksan mong muli ang repository sa isang container, tanggihan ito para magamit ang lokal na Python installation. 

### Paggamit ng Jupyter sa Browser

Maaari mo ring gamitin ang Jupyter Notebook o JupyterLab sa browser ng sarili mong computer.
Pareho silang nagbibigay ng interactive na environment para mag-edit at magpatakbo ng mga cell ng notebook.

Para simulan nang lokal ang Jupyter, i-activate ang environment mo gamit ang `conda activate ai4beg`, pumunta sa direktoryo ng kurso, at patakbuhin ang:

```bash
jupyter notebook
```
o
```bash
jupyter lab
```
Pagkatapos, maaari kang magpunta sa alinman sa mga `.ipynb` file, buksan ang mga ito at magsimulang gumawa.

Patakbuhin ang mga cell mula umpisa hanggang dulo sa isang bagong kernel kapag sinusuri ang isang halimbawa. Hindi ipinapakita ng mga lumang output kung tumatakbo ang kasalukuyang code. Suriin muna ang code bago ito patakbuhin, at huwag magbukas ng mga notebook o na-download na modelo mula sa mga source na hindi mo pinagkakatiwalaan.

> **Para sa mga contributor**: na sumusubok ng mga notebook at nagtatala ng mga resulta, tingnan ang [gabay sa pagpapatakbo ng notebook](../../etc/notebook-tests/README.md).

### Pagpapatakbo sa container

Isa pang alternatibo sa pag-install ng Python ang pagpapatakbo ng code sa isang container. Dahil may espesyal na `.devcontainer` folder ang aming repository na naglalaman ng mga tagubilin sa paggawa ng container para sa repository na ito, nag-aalok ang VS Code ng opsyong buksan muli ang code sa isang container. Kailangan dito ang pag-install ng Docker, at mas komplikado rin ito, kaya inirerekomenda namin ito para sa mas bihasang mga user.

## Pagpapatakbo sa Cloud

Kung ayaw mong mag-install ng Python nang lokal at may access ka sa ilang cloud resource, magandang alternatibo ang patakbuhin ang code sa cloud. May ilang paraan para gawin ito:

* Paggamit ng **[GitHub Codespaces](https://github.com/features/codespaces)**, na isang virtual environment na ginawa para sa iyo sa GitHub at maa-access sa pamamagitan ng interface ng VS Code sa browser. Kung may access ka sa Codespaces, i-click lang ang **Code** button sa repository, magsimula ng codespace, at makapagsimula ka agad.
* Paggamit ng **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Nagbibigay ang Binder](https://mybinder.org) ng libreng computing resource sa cloud para masubukan ng mga katulad mo ang ilang code sa GitHub. May button sa homepage para buksan ang repository sa Binder—dadalhin ka nito agad sa site ng Binder, kung saan gagawa ito ng container at walang kahirap-hirap na magbubukas ng Jupyter web interface para sa iyo.

> **Paalala**: Hinaharangan ng Binder ang access sa ilang web resource, kaya maaaring hindi gumana roon ang mga notebook na nagda-download ng mga modelo o dataset. Gumamit na lang ng katugmang lokal na environment o cloud service na maa-access mo, sa halip na subukang lampasan ang mga paghihigpit. Limitado rin ang computing resource ng Binder, kaya maaaring mabagal ang pagsasanay sa mga susunod na aralin.

## Pagpapatakbo sa Cloud gamit ang GPU

Malaking pakinabang sa ilang susunod na aralin sa kurikulum na ito ang suporta sa GPU. Halimbawa, kung wala nito, napakabagal ng pagsasanay ng modelo. May ilang opsyong maaari mong subukan, lalo na kung may access ka sa cloud sa pamamagitan ng [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), o sa pamamagitan ng institusyon mo:

* Gumawa ng [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) at kumonekta rito sa pamamagitan ng Jupyter. Pagkatapos, maaari mong i-clone ang repository direkta sa machine at simulan ang pag-aaral. May suporta sa GPU ang mga VM na NC-series.

> **Paalala**: Hindi nagbibigay bilang default ng suporta sa GPU ang ilang subscription, kabilang ang Azure for Students. Maaaring kailanganin mong humiling ng karagdagang GPU core sa pamamagitan ng teknikal na kahilingan sa suporta.

* Gumawa ng [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) at gamitin doon ang feature na Notebook. [Ipinapakita ng video na ito](https://azure-for-academics.github.io/quickstart/azureml-papers/) kung paano mag-clone ng repository sa Azure ML notebook at simulang gamitin ito.

Maaari mo ring gamitin ang Google Colab, na may kasamang libreng suporta sa GPU, at i-upload doon ang mga Jupyter Notebook para patakbuhin nang paisa-isa.

**Bago umasa sa GPU**

* Nakadepende ang availability ng GPU sa hardware mo, mga quota ng serbisyo at subscription. Suriin ang pagpepresyo, at ihinto ang cloud compute kapag tapos ka na.
* Hindi magagamit ng TensorFlow 2.11 at mas bago ang CUDA GPU sa native na Windows. Gumamit ng WSL2 o Linux, o patakbuhin sa CPU.
* Sundin ang [gabay sa pag-install ng TensorFlow](https://www.tensorflow.org/install/pip) o ang [tagapili ng pag-install ng PyTorch](https://pytorch.org/get-started/locally/) para sa platform mo. Huwag paghaluin ang mga bersyon ng CUDA package.

## Opsyonal: mga dagdag para sa language model

Magkahiwalay na pagpili ang lugar kung saan tumatakbo ang Jupyter at ang lugar kung saan tumatakbo ang language model. Maaari mong sundan ang pangunahing kurso sa sarili mong computer nang walang Azure account, subscription o model API key. Kung gusto mong sumubok ng language model kasabay ng mga aralin, may dalawang opsyonal na dagdag: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) na nagpapatakbo ng modelo sa computer mo, at [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) na gumagamit ng model deployment sa sarili mong Azure subscription, na maaaring may bayad.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->