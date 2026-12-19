# Ako spustiť kód

Tento študijný program obsahuje množstvo spustiteľných príkladov a praktických cvičení, ktoré budete chcieť spustiť. Na to potrebujete možnosť spúšťať kód Pythonu v notebookoch Jupyter, ktoré sú súčasťou tohto programu. Kód môžete spúšťať niekoľkými spôsobmi:

## Spustenie lokálne na počítači

Ak chcete spustiť kód lokálne na počítači, potrebujete nainštalovať Python. Jedným z odporúčaných riešení je nainštalovať **[miniconda](https://conda.io/en/latest/miniconda.html)** – ide o pomerne odľahčenú inštaláciu, ktorá podporuje `conda` správcu balíkov pre rôzne prostredia Pythonu **virtuálne prostredia**.

Po nainštalovaní miniconda naklonujte repozitár a vytvorte virtuálne prostredie, ktoré budete používať v tomto kurze:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Kurz používa TensorFlow 2.21 s NumPy 1.26, SciPy 1.13 a pandas 2.2.2. Súbor `environment.yml` určuje Python 3.12 a prostredie Binder používa verziu 3.11. Ak si namiesto toho vytvoríte vlastné prostredie, použite Python 3.11 alebo 3.12, aby sa dali spoločne nainštalovať všetky pripnuté balíky.

Niektoré lekcie boli vytvorené pre iné verzie TensorFlow alebo PyTorch a niekoľko z nich to uvádza v súbore README alebo v notebooku. Pred inštaláciou ďalších balíkov si prečítajte príslušnú poznámku. Ak lekcia vyžaduje iné verzie, vytvorte pre ňu samostatné prostredie namiesto aktualizácie balíkov v `ai4beg`.

> **Poznámka pre Windows**: Ak vytváranie prostredia zlyhá počas inštalácie `gdk-pixbuf` s chybou `UnicodeDecodeError` v ktorej sa spomína `gbk` kodek, povoľte v termináli režim UTF-8 pre Python a skúste to znova. Použite syntax pre terminál, ktorý používate:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Príkazový riadok (`cmd.exe`) alebo Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash vrátane Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Ak po neúspešnom pokuse zostalo prostredie `ai4beg` vytvorené, pred ďalším pokusom ho deaktivujte a odstráňte. Ak je prostredie aktívne, najskôr použite `conda deactivate` príkaz:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Používanie Visual Studio Code s rozšírením Python

Otvorte študijný program v [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) s rozšírením [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) a rozšírením [Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Otvorte notebook a kliknite na možnosť **Vybrať jadro** v pravom hornom rohu, aby ste vybrali
svoje `ai4beg` prostredie. Jadro je proces Pythonu, ktorý spúšťa bunky
notebooku; výberom správneho jadra sprístupníte nainštalované balíky.
Ak sa prostredie nezobrazuje, pozrite si [príručku k notebookom vo VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) .

> **Poznámka**: Ak vám VS Code navrhne opätovné otvorenie repozitára v kontajneri, odmietnite to, aby ste mohli používať lokálnu inštaláciu Pythonu. 

### Používanie Jupyteru v prehliadači

Jupyter Notebook alebo JupyterLab môžete používať aj v prehliadači na vlastnom počítači.
Obe možnosti poskytujú interaktívne prostredie na úpravu a spúšťanie buniek notebooku.

Ak chcete spustiť Jupyter lokálne, aktivujte svoje prostredie pomocou `conda activate ai4beg`, prejdite do adresára kurzu a spustite:

```bash
jupyter notebook
```
alebo
```bash
jupyter lab
```
Potom môžete prejsť na ľubovoľný z `.ipynb` súborov, otvoriť ho a začať pracovať.

Pri kontrole príkladu spúšťajte bunky zhora nadol v novom jadre. Staré výstupy neukazujú, či aktuálny kód funguje. Pred spustením si kód prezrite a neotvárajte notebooky ani stiahnuté modely z nedôveryhodných zdrojov.

> **Pre prispievateľov**: Pokyny na testovanie notebookov a zaznamenávanie výsledkov nájdete v [príručke na spúšťanie notebookov](../../etc/notebook-tests/README.md).

### Spustenie v kontajneri

Ďalšou možnosťou namiesto inštalácie Pythonu je spustiť kód v kontajneri. Keďže náš repozitár obsahuje špeciálny `.devcontainer` priečinok s pokynmi na vytvorenie kontajnera pre tento repozitár, VS Code ponúka možnosť znova otvoriť kód v kontajneri. Vyžaduje si to inštaláciu Dockeru a je to zložitejšie, preto túto možnosť odporúčame skúsenejším používateľom.

## Spustenie v cloude

Ak nechcete inštalovať Python lokálne a máte prístup k cloudovým zdrojom, dobrou alternatívou je spustiť kód v cloude. Môžete to urobiť niekoľkými spôsobmi:

* Použite **[GitHub Codespaces](https://github.com/features/codespaces)**, je virtuálne prostredie vytvorené pre vás na GitHube, ku ktorému sa pristupuje cez rozhranie VS Code v prehliadači. Ak máte prístup k Codespaces, stačí kliknúť na tlačidlo **Kód** v repozitári, spustiť codespace a zakrátko môžete začať pracovať.
* Použite **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) ponúka bezplatné výpočtové zdroje v cloude, aby ste si mohli vyskúšať spustiť kód na GitHube. Na úvodnej stránke sa nachádza tlačidlo na otvorenie repozitára v Binderi. To vás rýchlo presmeruje na stránku Binder, kde sa vytvorí kontajner a spustí webové rozhranie Jupyter.

> **Poznámka**: Binder blokuje prístup k niektorým webovým zdrojom, preto notebooky, ktoré sťahujú modely alebo súbory údajov, nemusia fungovať. Namiesto obchádzania obmedzení použite kompatibilné lokálne prostredie alebo cloudovú službu, ku ktorej máte prístup. Binder má tiež obmedzené výpočtové zdroje, takže trénovanie môže byť v neskorších lekciách pomalé.

## Spustenie v cloude s GPU

Niektoré z neskorších lekcií tohto programu môžu výrazne profitovať z podpory GPU. Napríklad trénovanie modelov môže byť bez nej veľmi pomalé. Existuje niekoľko možností, ktoré môžete využiť, najmä ak máte prístup ku cloudu cez [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)alebo prostredníctvom svojej inštitúcie:

* Vytvorte [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) a pripojte sa k nej cez Jupyter. Potom môžete naklonovať repozitár priamo do počítača a začať sa učiť. Virtuálne počítače radu NC podporujú GPU.

> **Poznámka**: Niektoré predplatné vrátane Azure for Students štandardne nepodporujú GPU. Možno budete musieť požiadať o ďalšie jadrá GPU prostredníctvom žiadosti o technickú podporu.

* Vytvorte [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) a potom tam použite funkciu Notebook. [Toto video](https://azure-for-academics.github.io/quickstart/azureml-papers/) ukazuje, ako naklonovať repozitár do notebooku Azure ML a začať ho používať.

Môžete použiť aj Google Colab, ktorý ponúka určitú bezplatnú podporu GPU, a nahrať doň notebooky Jupyter, aby ste ich spúšťali jeden po druhom.

**Predtým, ako sa spoľahnete na GPU**

* Dostupnosť GPU závisí od vášho hardvéru, limitov služieb a predplatného. Skontrolujte ceny a po dokončení zastavte cloudové výpočty.
* TensorFlow 2.11 a novšie verzie nedokážu používať GPU CUDA v natívnom systéme Windows. Použite WSL2 alebo Linux, prípadne spúšťajte výpočty na CPU.
* Postupujte podľa [príručky na inštaláciu TensorFlow](https://www.tensorflow.org/install/pip) alebo použite [výber možností inštalácie PyTorch](https://pytorch.org/get-started/locally/) pre svoju platformu. Nemiešajte verzie balíkov CUDA.

## Voliteľné doplnky pre jazykové modely

Miesto, kde sa spúšťa Jupyter, a miesto, kde sa spúšťa jazykový model, sú dve samostatné voľby. Základný kurz môžete absolvovať na vlastnom počítači bez účtu Azure, predplatného či kľúča API modelu. Ak chcete popri lekciách vyskúšať jazykový model, máte k dispozícii dva voliteľné doplnky: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) spúšťa model na vašom počítači a [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) používa nasadený model vo vašom vlastnom predplatnom Azure, čo môže byť spoplatnené.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->