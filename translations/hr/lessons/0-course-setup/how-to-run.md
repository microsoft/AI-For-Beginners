# Kako pokrenuti kod

Ovaj nastavni program sadrži mnogo izvršivih primjera i praktičnih vježbi koje ćete možda htjeti pokrenuti. Da biste to učinili, morate moći izvršavati Python kod u bilježnicama Jupyter koje su dio ovog nastavnog programa. Kod možete pokretati na nekoliko načina:

## Pokretanje na vlastitom računalu

Za lokalno pokretanje koda na računalu potrebna je instalacija Pythona. Preporučujemo instalaciju **[miniconda](https://conda.io/en/latest/miniconda.html)** — riječ je o prilično laganoj instalaciji koja podržava `conda` upravitelj paketa za različita Python **virtualna okruženja**.

Nakon instalacije miniconda, klonirajte repozitorij i izradite virtualno okruženje za ovaj tečaj:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Tečaj koristi TensorFlow 2.21 s NumPyjem 1.26, SciPyjem 1.13 i pandasom 2.2.2. Datoteka `environment.yml` određuje Python 3.12, a okruženje Binder koristi verziju 3.11. Ako umjesto toga izradite vlastito okruženje, upotrijebite Python 3.11 ili 3.12 kako bi se svi navedeni paketi mogli instalirati zajedno.

Neke su lekcije napisane za druge verzije TensorFlowa ili PyTorcha, a u nekoliko njih to je navedeno u datoteci README ili bilježnici. Prije instalacije dodatnih paketa pročitajte takvu napomenu. Ako su za neku lekciju potrebne drukčije verzije, izradite zasebno okruženje umjesto da nadograđujete pakete u `ai4beg`.

> **Napomena za Windows**: Ako izrada okruženja ne uspije tijekom instalacije `gdk-pixbuf` uz `UnicodeDecodeError` u kojem se spominje `gbk` kodek, omogućite Pythonov način rada UTF-8 u terminalu i pokušajte ponovno. Upotrijebite sintaksu za terminal koji koristite:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Naredbeni redak (`cmd.exe`) ili Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, uključujući Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Ako je neuspjeli pokušaj ostavio `ai4beg` okruženje, deaktivirajte ga i uklonite prije ponovnog pokušaja. Najprije upotrijebite `conda deactivate` ako je neko okruženje aktivno:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Korištenje Visual Studio Codea s proširenjem Python

Otvorite nastavni program u [Visual Studio Codeu](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) s proširenjem [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) i proširenjem [Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Otvorite bilježnicu i kliknite **Odaberi kernel** u njezinu gornjem desnom kutu da biste odabrali
svoje `ai4beg` okruženje. Kernel je Pythonov proces koji izvršava ćelije
bilježnice; odabirom ispravnog kernela dostupni su instalirani paketi.
Pogledajte [vodič za bilježnice u VS Codeu](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) ako se okruženje ne prikazuje.

> **Napomena**: Ako vam VS Code predloži ponovno otvaranje repozitorija u spremniku, odbijte prijedlog kako biste koristili lokalnu instalaciju Pythona. 

### Korištenje Jupytera u pregledniku

Jupyter Notebook ili JupyterLab možete koristiti i u pregledniku na vlastitom računalu.
Oba alata pružaju interaktivno okruženje za uređivanje i pokretanje ćelija bilježnice.

Za lokalno pokretanje Jupytera aktivirajte svoje okruženje pomoću `conda activate ai4beg`, otvorite direktorij tečaja i pokrenite:

```bash
jupyter notebook
```
ili
```bash
jupyter lab
```
Zatim možete pronaći bilo koju od `.ipynb` datoteka, otvoriti ih i početi raditi.

Pri provjeri primjera pokrećite ćelije redom, od vrha prema dnu, u novom kernelu. Stari rezultati ne pokazuju izvršava li se trenutačni kod. Pregledajte kod prije pokretanja i nemojte otvarati bilježnice ni preuzete modele iz izvora kojima ne vjerujete.

> **Za suradnike**: koji žele testirati bilježnice i zabilježiti rezultate pogledajte [vodič za izvršavanje bilježnica](../../etc/notebook-tests/README.md).

### Pokretanje u spremniku

Druga je mogućnost pokretanje koda u spremniku umjesto instalacije Pythona. Budući da naš repozitorij sadrži posebnu `.devcontainer` mapu s uputama za izradu spremnika za ovaj repozitorij, VS Code nudi mogućnost ponovnog otvaranja koda u spremniku. Za to je potrebna instalacija Dockera, a postupak je i složeniji, pa ga preporučujemo iskusnijim korisnicima.

## Pokretanje u oblaku

Ako ne želite lokalno instalirati Python, a imate pristup računalnim resursima u oblaku, dobra je alternativa pokretanje koda u oblaku. To možete učiniti na nekoliko načina:

* Korištenje **[GitHub Codespaces](https://github.com/features/codespaces)**, koji je virtualno okruženje izrađeno za vas na GitHubu i dostupno putem sučelja preglednika za VS Code. Ako imate pristup usluzi Codespaces, samo kliknite gumb **Code** u repozitoriju, pokrenite Codespace i odmah počnite raditi.
* Korištenje **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) nudi besplatne računalne resurse u oblaku kako biste mogli isprobati kod na GitHubu. Na početnoj stranici nalazi se gumb za otvaranje repozitorija u Binderu — on će vas brzo odvesti na stranicu Bindera, gdje će se automatski izraditi spremnik i pokrenuti Jupyterovo web-sučelje.

> **Napomena**: Binder blokira pristup nekim web-resursima pa bilježnice koje preuzimaju modele ili skupove podataka možda ondje neće raditi. Umjesto pokušaja zaobilaženja ograničenja upotrijebite kompatibilno lokalno okruženje ili uslugu u oblaku kojoj imate pristup. Binder ima i ograničene računalne resurse, pa u kasnijim lekcijama treniranje može biti sporo.

## Pokretanje u oblaku uz GPU

Neke kasnije lekcije ovog nastavnog programa znatno bi imale koristi od podrške za GPU. Primjerice, treniranje modela inače može biti iznimno sporo. Možete odabrati nekoliko mogućnosti, osobito ako imate pristup oblaku putem usluge [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), ili putem svoje ustanove:

* Izradite [virtualni stroj za znanost o podacima](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) i povežite se s njim putem Jupytera. Zatim možete klonirati repozitorij izravno na stroj i početi učiti. Virtualni strojevi serije NC podržavaju GPU.

> **Napomena**: Neke pretplate, uključujući Azure for Students, prema zadanim postavkama ne podržavaju GPU. Možda ćete morati zatražiti dodatne GPU jezgre putem zahtjeva za tehničku podršku.

* Izradite [radni prostor Azure Machine Learning](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) i zatim ondje upotrijebite značajku Notebook. [Ovaj videozapis](https://azure-for-academics.github.io/quickstart/azureml-papers/) pokazuje kako klonirati repozitorij u bilježnicu Azure ML-a i početi je koristiti.

Možete koristiti i Google Colab, koji nudi određenu besplatnu podršku za GPU, te ondje prenijeti Jupyterove bilježnice i izvršavati ih jednu po jednu.

**Prije nego što se oslonite na GPU**

* Dostupnost GPU-a ovisi o vašem hardveru, kvotama usluge i pretplati. Provjerite cijene i zaustavite računalne resurse u oblaku kad završite.
* TensorFlow 2.11 i novije verzije ne mogu koristiti CUDA GPU na izvornom sustavu Windows. Upotrijebite WSL2 ili Linux, odnosno pokrenite kod na CPU-u.
* Slijedite [vodič za instalaciju TensorFlowa](https://www.tensorflow.org/install/pip) ili [alat za odabir instalacije PyTorcha](https://pytorch.org/get-started/locally/) za svoju platformu. Nemojte kombinirati različite verzije paketa CUDA.

## Neobavezni dodatci za jezične modele

Mjesto na kojem se izvršava Jupyter i mjesto na kojem se izvršava jezični model odvojeni su odabiri. Osnovni tečaj možete pratiti na vlastitom računalu bez Azure računa, pretplate ili API ključa za model. Ako uz lekcije želite isprobati jezični model, dostupna su dva neobavezna dodatka: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) pokreće model na vašem računalu, a [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) koristi implementaciju modela u vašoj vlastitoj pretplati na Azure, što može biti naplaćeno.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->