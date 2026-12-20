# Koodi käivitamine

See õppekava sisaldab palju käivitatavaid näiteid ja praktilisi ülesandeid, mida soovite tõenäoliselt ise proovida. Selleks peab teil olema võimalik käivitada Pythoni koodi Jupyter Notebooksi keskkonnas, mis on selle õppekava osana saadaval. Koodi käivitamiseks on mitu võimalust:

## Käivitamine kohalikus arvutis

Koodi kohalikuks käivitamiseks peab arvutisse olema installitud Python. Soovitame installida **[miniconda](https://conda.io/en/latest/miniconda.html)** – see on üsna kerge install, mis toetab `conda` paketihaldurit eri Pythoni **virtuaalkeskkondade jaoks**.

Pärast miniconda installimist kloonige hoidla ja looge selle kursuse jaoks virtuaalkeskkond:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Kursusel kasutatakse TensorFlow 2.21, NumPy 1.26, SciPy 1.13 ja pandas 2.2.2. `environment.yml` fail määrab Pythoni versiooniks 3.12, Binderi keskkond aga kasutab versiooni 3.11. Kui loote selle asemel oma keskkonna, kasutage Pythonit 3.11 või 3.12, et saaks installida kõik fikseeritud versioonidega paketid.

Mõned tunnid on koostatud TensorFlow või PyTorchi teiste versioonide jaoks ning mõne tunni README-failis või märkmikus on see eraldi ära märgitud. Enne lisapakettide installimist lugege neid märkusi. Kui tund vajab teistsuguseid versioone, looge selle jaoks eraldi keskkond, selle asemel et pakette keskkonnas uuendada `ai4beg`.

> **Märkus Windowsi kasutajatele**: Kui keskkonna loomine nurjub installimise ajal `gdk-pixbuf` koos `UnicodeDecodeError` milles on mainitud `gbk` kodekit, lubage terminalis Pythoni UTF-8 režiim ja proovige uuesti. Kasutage oma terminalile sobivat süntaksit:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Käsuviip (`cmd.exe`) või Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, sealhulgas Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Kui nurjunud katse jättis `ai4beg` keskkonna alles, lülitage see välja ja kustutage enne uuesti proovimist. Kui keskkond on aktiivne, kasutage kõigepealt `conda deactivate` :
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Visual Studio Code'i kasutamine Pythoni laiendusega

Avage õppekava rakenduses [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) koos laiendusega [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) ja laiendusega [Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Avage märkmik ja klõpsake selle paremas ülanurgas nuppu **Vali kernel** , et valida
oma `ai4beg` keskkond. Kernel on Pythoni protsess, mis käivitab märkmiku
lahtrid; õige kerneli valimisel saate kasutada installitud pakette.
Vaadake [VS Code'i märkmike juhendit](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) , kui keskkonda loendis ei kuvata.

> **Märkus**: Kui VS Code soovitab hoidla konteineris uuesti avada, keelduge sellest, et kasutada kohalikku Pythoni installi. 

### Jupyteri kasutamine brauseris

Jupyter Notebooksi või JupyterLabi saate kasutada ka oma arvuti brauseris.
Mõlemad pakuvad interaktiivset keskkonda märkmiku lahtrite muutmiseks ja käivitamiseks.

Jupyteri kohalikuks käivitamiseks aktiveerige oma keskkond käsuga `conda activate ai4beg`, minge kursuse kataloogi ja käivitage:

```bash
jupyter notebook
```
või
```bash
jupyter lab
```
Seejärel saate liikuda mis tahes `.ipynb` faili juurde, selle avada ja tööle asuda.

Näite kontrollimisel käivitage lahtrid värskes kernelis ülalt alla. Vanad väljundid ei näita, kas praegune kood töötab. Vaadake kood enne käivitamist üle ning ärge avage märkmikke ega allalaaditud mudeleid allikatest, mida te ei usalda.

> **Kaasautoritele**: märkmike testimiseks ja tulemuste salvestamiseks vaadake [märkmike käivitamise juhendit](../../etc/notebook-tests/README.md).

### Käivitamine konteineris

Üks alternatiiv Pythoni installimisele on koodi käivitamine konteineris. Kuna meie hoidlas on spetsiaalne `.devcontainer` kaust, mis kirjeldab selle hoidla jaoks konteineri loomist, pakub VS Code võimalust avada kood konteineris. Selleks tuleb installida Docker ning lahendus on ka keerukam, seega soovitame seda kogenumatele kasutajatele.

## Käivitamine pilves

Kui te ei soovi Pythonit kohalikku arvutisse installida ja teil on ligipääs pilveressurssidele, on hea alternatiiv käivitada kood pilves. Selleks on mitu võimalust:

* Kasutage **[GitHub Codespacesi](https://github.com/features/codespaces)**, , mis on GitHubis teile loodud virtuaalne arenduskeskkond, millele pääseb ligi VS Code'i brauseriliidese kaudu. Kui teil on Codespacesi kasutamise võimalus, klõpsake lihtsalt hoidlas nuppu **Kood** , käivitage codespace ja saate kohe tööle asuda.
* Kasutage **[Binderit](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) pakub teile tasuta pilvandmetöötluse ressursse, et saaksite GitHubis koodi proovida. Avalehel on nupp hoidla Binderis avamiseks – see viib teid kiiresti Binderi saidile, mis loob taustal konteineri ja käivitab teie eest Jupyteri veebiliidese.

> **Märkus**: Binder piirab ligipääsu mõnele veebiteenusele, mistõttu ei pruugi seal töötada märkmikud, mis laadivad alla mudeleid või andmestikke. Piirangutest möödahiilimise asemel kasutage ühilduvat kohalikku keskkonda või pilveteenust, millele teil on ligipääs. Binderi arvutusressursid on samuti piiratud, mistõttu võib hilisemate tundide mudelite treenimine olla aeglane.

## GPU kasutamine pilves

Mõne selle õppekava hilisema tunni puhul oleks GPU tugi suureks abiks. Näiteks mudelite treenimine võib ilma selleta olla väga aeglane. Võimalusi on mitu, eriti kui teil on pilveteenusele ligipääs kas [Azure for Studentsi](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)või oma asutuse kaudu:

* Looge [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) ja looge sellega ühendus Jupyteri kaudu. Seejärel saate hoidla masinasse kloonida ja õppimisega alustada. NC-seeria virtuaalmasinad toetavad GPU-d.

> **Märkus**: Mõned tellimused, sealhulgas Azure for Students, ei paku vaikimisi GPU tuge. Teil võib olla vaja tehnilise toe päringu kaudu taotleda täiendavaid GPU tuumasid.

* Looge [Azure Machine Learningu tööruum](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) ja kasutage seal märkmike funktsiooni. [See video](https://azure-for-academics.github.io/quickstart/azureml-papers/) näitab, kuidas kloonida hoidla Azure ML-i märkmikku ja seda kasutama hakata.

Võite kasutada ka Google Colabi, mis pakub piiratud ulatuses tasuta GPU tuge, ning laadida sinna Jupyteri märkmikud, et neid ükshaaval käivitada.

**Enne GPU-le lootma jäämist**

* sõltub GPU kättesaadavus teie riistvarast, teenuse kvootidest ja tellimusest. Kontrollige hindu ning peatage pilvearvutusressursid, kui olete lõpetanud.
* TensorFlow 2.11 ja uuemad versioonid ei saa kasutada CUDA GPU-d Windowsi algkeskkonnas. Kasutage WSL2-t või Linuxit või käivitage kood protsessoril.
* Järgige [TensorFlow installimisjuhendit](https://www.tensorflow.org/install/pip) või [PyTorchi installimisvalikut](https://pytorch.org/get-started/locally/) oma platvormi jaoks. Ärge kasutage korraga erinevaid CUDA pakettide versioone.

## Valikuline: lisad keelemudelite kasutamiseks

Jupyteri ja keelemudeli käituskohad on eraldi valikud. Põhikursuse läbimiseks saate kasutada oma arvutit ilma Azure'i konto, tellimuse või mudeli API-võtmeta. Kui soovite tundide kõrvalt keelemudelit proovida, on saadaval kaks valikulist võimalust: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) käivitab mudeli teie arvutis ja [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) kasutab mudeli juurutust teie Azure'i tellimuses, mis võib olla tasuline.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->