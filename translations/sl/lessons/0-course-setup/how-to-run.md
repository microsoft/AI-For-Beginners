# Kako zagnati kodo

Ta učni načrt vsebuje veliko primerov in vaj z izvedljivo kodo, ki jih boste verjetno želeli zagnati. Za to morate imeti možnost izvajanja kode Python v zvezkih Jupyter, ki so del tega učnega načrta. Kodo lahko zaženete na več načinov:

## Lokalni zagon v računalniku

Za lokalni zagon kode v računalniku potrebujete nameščen Python. Priporočamo namestitev **[miniconda](https://conda.io/en/latest/miniconda.html)** – gre za razmeroma lahko namestitev, ki podpira `conda` upravitelja paketov za različna okolja Python **virtualna okolja**.

Ko namestite miniconda, klonirajte repozitorij in ustvarite virtualno okolje za ta tečaj:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Tečaj uporablja TensorFlow 2.21 z NumPy 1.26, SciPy 1.13 in pandas 2.2.2. Datoteka `environment.yml` določa Python 3.12, okolje Binder pa uporablja različico 3.11. Če namesto tega ustvarite svoje okolje, uporabite Python 3.11 ali 3.12, da boste lahko skupaj namestili celoten nabor zaklenjenih paketov.

Nekaj lekcij je bilo napisanih za druge različice TensorFlowa ali PyTorcha, kar je v nekaj primerih navedeno v datoteki README ali zvezku. Pred namestitvijo dodatnih paketov preberite morebitno takšno opombo. Če lekcija zahteva druge različice, zanjo ustvarite ločeno okolje namesto nadgrajevanja paketov v `ai4beg`.

> **Opomba za Windows**: Če ustvarjanje okolja ne uspe med nameščanjem `gdk-pixbuf` z `UnicodeDecodeError` ki omenja `gbk` kodek, v terminalu omogočite način UTF-8 za Python in poskusite znova. Uporabite sintakso za terminal, ki ga uporabljate:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Ukazni poziv (`cmd.exe`) ali Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, vključno z Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Če je po neuspelem poskusu ostalo `ai4beg` okolje, ga pred ponovnim poskusom deaktivirajte in odstranite. Če je okolje aktivno, najprej uporabite `conda deactivate` :
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Uporaba Visual Studio Code z razširitvijo Python

Odprite učni načrt v [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) z [razširitvijo Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) in [razširitvijo Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Odprite zvezek in v zgornjem desnem kotu kliknite **Izberi jedro** , da izberete
svoje `ai4beg` okolje. Jedro je proces Python, ki izvaja celice zvezka
; z izbiro pravilnega jedra omogočite uporabo nameščenih paketov.
Če okolje ni prikazano, si oglejte [vodnik za zvezke v VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) .

> **Opomba**: Če vam VS Code predlaga, da znova odprete repozitorij v vsebniku, to zavrnite, če želite uporabljati lokalno namestitev Pythona. 

### Uporaba Jupyterja v brskalniku

Jupyter Notebook ali JupyterLab lahko uporabljate tudi v brskalniku v svojem računalniku.
Oba ponujata interaktivno okolje za urejanje in izvajanje celic zvezka.

Če želite Jupyter zagnati lokalno, aktivirajte okolje z `conda activate ai4beg`, pojdite v imenik tečaja in zaženite:

```bash
jupyter notebook
```
ali
```bash
jupyter lab
```
Nato se lahko pomaknete do katere koli od `.ipynb` datotek, jih odprete in začnete delati.

Pri preverjanju primera zaženite celice od zgoraj navzdol v novem jedru. Stari izpisi ne pokažejo, ali se trenutna koda izvaja. Pred zagonom preglejte kodo in ne odpirajte zvezkov ali prenesenih modelov iz virov, ki jim ne zaupate.

> **Za sodelavce**: za preizkušanje zvezkov in beleženje rezultatov si oglejte [vodnik za izvajanje zvezkov](../../etc/notebook-tests/README.md).

### Zagon v vsebniku

Druga možnost namestitvi Pythona je zagon kode v vsebniku. Ker naš repozitorij vsebuje posebno `.devcontainer` mapo z navodili za izdelavo vsebnika za ta repozitorij, VS Code ponuja možnost, da kodo znova odprete v vsebniku. Za to je treba namestiti Docker, poleg tega pa je postopek bolj zapleten, zato to možnost priporočamo izkušenejšim uporabnikom.

## Zagon v oblaku

Če Pythona ne želite namestiti lokalno in imate dostop do nekaterih virov v oblaku, je dobra alternativa zagon kode v oblaku. To lahko storite na več načinov:

* Uporaba **[GitHub Codespaces](https://github.com/features/codespaces)**, ki je navidezno okolje, ustvarjeno za vas v GitHubu in dostopno prek brskalniškega vmesnika VS Code. Če imate dostop do Codespaces, preprosto kliknite gumb **Code** v repozitoriju, zaženite codespace in lahko boste takoj začeli.
* Uporaba **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) ponuja brezplačne računalniške vire v oblaku, s katerimi lahko preizkušate kodo v GitHubu. Na naslovni strani je gumb za odpiranje repozitorija v Binderju – ta vas bo hitro preusmeril na spletno mesto Binder, kjer se bo v ozadju zgradil vsebnik in za vas nemoteno zagnal spletni vmesnik Jupyter.

> **Opomba**: Binder blokira dostop do nekaterih spletnih virov, zato zvezki, ki prenašajo modele ali nabore podatkov, tam morda ne bodo delovali. Namesto obhajanja omejitev uporabite združljivo lokalno okolje ali storitev v oblaku, do katere imate dostop. Binder ima tudi omejene računalniške vire, zato je lahko učenje v poznejših lekcijah počasno.

## Zagon v oblaku z grafičnim procesorjem

Nekaterim poznejšim lekcijam v tem učnem načrtu bi zelo koristila podpora grafičnemu procesorju. Učenje modelov je lahko brez nje na primer izjemno počasno. Na voljo je nekaj možnosti, zlasti če imate dostop do oblaka prek [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), ali prek svoje ustanove:

* Ustvarite [navidezni računalnik za podatkovno znanost](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) in se povežite z njim prek Jupyterja. Nato lahko klonirate repozitorij neposredno v računalnik in začnete z učenjem. Navidezni računalniki serije NC podpirajo GPU.

> **Opomba**: Nekatere naročnine, vključno z Azure for Students, privzeto ne podpirajo GPU. Morda boste morali z zahtevo za tehnično podporo zaprositi za dodatna jedra GPU.

* Ustvarite [delovni prostor Azure Machine Learning](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) in tam uporabite funkcijo zvezkov. [Ta videoposnetek](https://azure-for-academics.github.io/quickstart/azureml-papers/) prikazuje, kako klonirati repozitorij v zvezek Azure ML in ga začeti uporabljati.

Uporabite lahko tudi Google Colab, ki ponuja nekaj brezplačne podpore za GPU, in vanj naložite zvezke Jupyter ter jih izvajate enega za drugim.

**Preden se zanesete na GPU**

* Razpoložljivost GPU je odvisna od vaše strojne opreme, omejitev storitve in naročnine. Preverite cene in po končanem delu ustavite računalniške vire v oblaku.
* TensorFlow 2.11 in novejše različice ne morejo uporabljati GPU CUDA v izvornem okolju Windows. Uporabite WSL2 ali Linux oziroma izvajajte na CPU.
* Upoštevajte [vodnik za namestitev TensorFlowa](https://www.tensorflow.org/install/pip) ali [izbirnik namestitve PyTorcha](https://pytorch.org/get-started/locally/) za svojo platformo. Ne mešajte različic paketov CUDA.

## Izbirno: dodatki za jezikovne modele

Kje se izvaja Jupyter in kje se izvaja jezikovni model, sta ločeni izbiri. Osnovni tečaj lahko opravite v svojem računalniku, ne da bi potrebovali račun Azure, naročnino ali ključ API za model. Če želite poleg lekcij preizkusiti še jezikovni model, sta na voljo dve izbirni možnosti: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) izvaja model v vašem računalniku, medtem ko [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) uporablja namestitev modela v vaši naročnini Azure, kar je lahko plačljivo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->