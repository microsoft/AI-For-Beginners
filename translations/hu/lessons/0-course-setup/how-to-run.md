# A kód futtatása

Ez a tananyag számos futtatható példát és laborgyakorlatot tartalmaz, amelyeket érdemes kipróbálnod. Ehhez lehetőséged kell legyen a tananyag részeként biztosított Jupyter Notebookokban lévő Python-kód futtatására. Több lehetőséged is van a kód futtatására:

## Futtatás helyben, a számítógépeden

A kód helyi futtatásához Python-telepítésre van szükség. Az egyik lehetőség a **[miniconda](https://conda.io/en/latest/miniconda.html)** telepítése – ez egy viszonylag kis méretű telepítés, amely támogatja a `conda` különböző Python- **virtuális környezetekhez használható csomagkezelőt**.

A miniconda telepítése után klónozd a tárolót, és hozz létre egy virtuális környezetet a kurzushoz:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

A kurzus TensorFlow 2.21-et használ NumPy 1.26-tal, SciPy 1.13-mal és pandas 2.2.2-vel. A `environment.yml` fájl a Python 3.12-t rögzíti, a Binder-környezet pedig a 3.11-es verziót használja. Ha inkább saját környezetet hozol létre, Python 3.11-et vagy 3.12-t használj, hogy a rögzített csomagok teljes készlete együtt telepíthető legyen.

Néhány leckét a TensorFlow vagy a PyTorch más verzióihoz készítettek, és ezt néhányuk README-fájlja vagy jegyzetfüzete is jelzi. Olvass el minden ilyen megjegyzést, mielőtt további csomagokat telepítesz. Ha egy leckéhez más verziók szükségesek, frissítés helyett hozz létre hozzá külön környezetet a `ai4beg`.

> **Megjegyzés Windows-felhasználóknak**: Ha a környezet létrehozása meghiúsul a(z) `gdk-pixbuf` telepítésekor egy `UnicodeDecodeError` hibával, amely a következőt említi: `gbk` codec, engedélyezd a Python UTF-8 módját a terminálban, majd próbáld újra. A használt terminálnak megfelelő szintaxist alkalmazd:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Parancssor (`cmd.exe`) vagy Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, beleértve a Git Bash-t is:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Ha egy sikertelen próbálkozás hátrahagyta a `ai4beg` környezetet, deaktiváld, majd távolítsd el azt, mielőtt újra próbálkoznál. Aktív környezet esetén először a `conda deactivate` parancsot használd:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### A Visual Studio Code használata a Python-bővítménnyel

Nyisd meg a tananyagot a [Visual Studio Code-ban](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) a [Python-bővítménnyel](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) és a [Jupyter-bővítménnyel](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Nyiss meg egy jegyzetfüzetet, majd a jobb felső sarokban válaszd ki a **Kernel kiválasztása** lehetőséget, és válaszd ki
a `ai4beg` környezetedet. A kernel az a Python-folyamat, amely futtatja a jegyzetfüzet
celláit; a megfelelő kernel kiválasztásával elérhetővé válnak a telepített csomagok.
Lásd a [VS Code jegyzetfüzet-útmutatóját](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) , ha a környezet nem jelenik meg.

> **Megjegyzés**: Ha a VS Code azt javasolja, hogy nyisd meg újra a tárolót egy konténerben, utasítsd el a javaslatot, hogy a helyi Python-telepítést használhasd. 

### A Jupyter használata böngészőben

A Jupyter Notebookot vagy a JupyterLabet a saját számítógépeden, böngészőben is használhatod.
Mindkettő interaktív környezetet biztosít a jegyzetfüzetek celláinak szerkesztéséhez és futtatásához.

A Jupyter helyi indításához aktiváld a környezetedet a `conda activate ai4beg`paranccsal, lépj a kurzus könyvtárába, és futtasd a következőt:

```bash
jupyter notebook
```
vagy
```bash
jupyter lab
```
Ezután megnyithatod bármelyik `.ipynb` fájlt, és elkezdhetsz dolgozni vele.

Példa ellenőrzésekor futtasd a cellákat felülről lefelé, egy friss kernelben. A korábbi kimenetek nem mutatják meg, hogy a jelenlegi kód fut-e. Futtatás előtt nézd át a kódot, és ne nyiss meg olyan jegyzetfüzeteket vagy letöltött modelleket, amelyek forrásában nem bízol.

> **Közreműködőknek**: a jegyzetfüzetek teszteléséhez és az eredmények rögzítéséhez lásd a [jegyzetfüzetek futtatásáról szóló útmutatót](../../etc/notebook-tests/README.md).

### Futtatás konténerben

A Python telepítésének egyik alternatívája, ha a kódot konténerben futtatod. Mivel a tárolónk egy speciális `.devcontainer` mappát tartalmaz, amely leírja, hogyan kell konténert készíteni ehhez a tárolóhoz, a VS Code lehetőséget kínál arra, hogy a kódot konténerben nyisd meg újra. Ehhez Docker-telepítés szükséges, és a megoldás összetettebb is, ezért inkább tapasztaltabb felhasználóknak ajánljuk.

## Futtatás a felhőben

Ha nem szeretnéd helyben telepíteni a Pythont, de hozzáférsz felhő-erőforrásokhoz, jó alternatíva lehet a kód felhőben történő futtatása. Erre több lehetőség is van:

* A **[GitHub Codespaces](https://github.com/features/codespaces)**, használata, amely egy számodra a GitHubon létrehozott virtuális környezet, és a VS Code böngészős felületén keresztül érhető el. Ha hozzáférsz a Codespaceshez, egyszerűen kattints a tároló **Kód** gombjára, indíts el egy codespace-t, és máris munkához láthatsz.
* A **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [használata. A](https://mybinder.org) Binder ingyenes, felhőben biztosított számítási erőforrásokat kínál, hogy hozzád hasonló felhasználók kipróbálhassanak némi GitHub-kódot. A kezdőlapon található egy gomb, amellyel megnyithatod a tárolót a Binderben. Ez gyorsan a Binder webhelyére irányít, ahol létrejön a háttérben egy konténer, és automatikusan elindul számodra egy Jupyter webes felület.

> **Megjegyzés**: A Binder korlátozza egyes webes erőforrások elérését, ezért előfordulhat, hogy az ott modelleket vagy adatkészleteket letöltő jegyzetfüzetek nem működnek. A korlátozások megkerülése helyett használj kompatibilis helyi környezetet vagy olyan felhőszolgáltatást, amelyhez hozzáférsz. A Binder számítási erőforrásai is korlátozottak, ezért a későbbi leckékben a tanítás lassú lehet.

## Futtatás a felhőben GPU-val

A tananyag későbbi leckéi közül néhánynak nagy hasznára válik a GPU-támogatás. Például a modell tanítása enélkül rendkívül lassú lehet. Több lehetőség közül választhatsz, különösen, ha a felhőhöz az alábbiakon keresztül férsz hozzá: [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), vagy az intézményeden keresztül:

* Hozz létre egy [Data Science Virtual Machine-et](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) és csatlakozz hozzá Jupyter segítségével. Ezután közvetlenül a gépre klónozhatod a tárolót, és elkezdhetsz tanulni. Az NC-sorozatú virtuális gépek GPU-támogatással rendelkeznek.

> **Megjegyzés**: Egyes előfizetések, köztük az Azure for Students, alapértelmezés szerint nem biztosítanak GPU-támogatást. Előfordulhat, hogy műszaki támogatási kérelemmel további GPU-magokat kell igényelned.

* Hozz létre egy [Azure Machine Learning-munkaterületet](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) majd használd ott a Jegyzetfüzet funkciót. [Ez a videó](https://azure-for-academics.github.io/quickstart/azureml-papers/) bemutatja, hogyan klónozhatsz egy tárolót egy Azure ML-jegyzetfüzetbe, és hogyan kezdheted el használni.

Használhatod a Google Colabot is, amely némi ingyenes GPU-támogatást biztosít; töltsd fel oda a Jupyter Notebookokat, és futtasd őket egyenként.

**Mielőtt GPU-ra támaszkodnál**

* A GPU elérhetősége a hardveredtől, a szolgáltatási kvótáktól és az előfizetésedtől függ. Ellenőrizd az árakat, és állítsd le a felhőbeli számítási erőforrásokat, amikor végeztél.
* A TensorFlow 2.11-es és újabb verziói nem tudnak CUDA GPU-t használni natív Windows rendszeren. Használj WSL2-t vagy Linuxot, illetve futtasd CPU-n.
* Kövesd a [TensorFlow telepítési útmutatóját](https://www.tensorflow.org/install/pip) vagy a [PyTorch telepítési lehetőségválasztóját](https://pytorch.org/get-started/locally/) a platformodhoz. Ne keverj egymással CUDA-csomagverziókat.

## Opcionális: nyelvimodell-kiegészítők

Az, hogy hol fut a Jupyter, és hogy hol fut egy nyelvi modell, két külön döntés. Az alaptanfolyamot a saját számítógépeden is elvégezheted Azure-fiók, előfizetés vagy modell-API-kulcs nélkül. Ha szeretnél kipróbálni egy nyelvi modellt a leckék mellett, két opcionális kiegészítő áll rendelkezésre: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) modellt futtat a számítógépeden, míg a [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) a saját Azure-előfizetésedben üzembe helyezett modellt használ, ami költségekkel járhat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->