# Jak spustit kód

Tyto studijní materiály obsahují mnoho spustitelných příkladů a praktických úloh, které si budete chtít vyzkoušet. K tomu potřebujete možnost spouštět kód Pythonu v poznámkových blocích Jupyter, které jsou součástí těchto materiálů. Kód můžete spouštět několika způsoby:

## Spuštění lokálně na počítači

Chcete-li spouštět kód lokálně na počítači, potřebujete instalaci Pythonu. Doporučujeme nainstalovat **[miniconda](https://conda.io/en/latest/miniconda.html)** – jde o poměrně odlehčenou instalaci, která podporuje `conda` správce balíčků pro různá **virtuální prostředí**.

Po instalaci minicondy naklonujte úložiště a vytvořte virtuální prostředí, které budete používat v tomto kurzu:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Kurz používá TensorFlow 2.21 s NumPy 1.26, SciPy 1.13 a pandas 2.2.2. Soubor `environment.yml` určuje Python 3.12, zatímco prostředí Binder používá verzi 3.11. Pokud si místo toho vytvoříte vlastní prostředí, použijte Python 3.11 nebo 3.12, aby bylo možné nainstalovat všechny určené balíčky společně.

Některé lekce byly vytvořeny pro jiné verze TensorFlow nebo PyTorch a několik z nich to uvádí v souboru README nebo v poznámkovém bloku. Než nainstalujete další balíčky, přečtěte si případné upozornění. Pokud lekce vyžaduje jiné verze, vytvořte pro ni samostatné prostředí místo aktualizace balíčků v `ai4beg`.

> **Poznámka pro Windows**: Pokud se vytváření prostředí nezdaří při instalaci `gdk-pixbuf` pomocí `UnicodeDecodeError` s oznámením, které zmiňuje `gbk` kodek, zapněte v terminálu režim UTF-8 pro Python a zkuste to znovu. Použijte syntaxi odpovídající terminálu, který používáte:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Příkazový řádek (`cmd.exe`) nebo Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash včetně Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Pokud po neúspěšném pokusu zůstalo `ai4beg` prostředí zachováno, před dalším pokusem ho deaktivujte a odstraňte. Pokud je prostředí aktivní, nejprve použijte `conda deactivate` :
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Použití Visual Studio Code s rozšířením Python

Otevřete studijní materiály v [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) s rozšířením [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) a [Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Otevřete poznámkový blok a v pravém horním rohu vyberte možnost **Vybrat jádro** a zvolte
své `ai4beg` prostředí. Jádro je proces Pythonu, který spouští buňky
poznámkového bloku; výběrem správného jádra zpřístupníte nainstalované balíčky.
Pokud se prostředí nezobrazí, podívejte se na [návod k poznámkovým blokům ve VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) .

> **Poznámka**: Pokud vám VS Code navrhne znovu otevřít úložiště v kontejneru, odmítněte tuto možnost, chcete-li používat lokální instalaci Pythonu. 

### Použití Jupyteru v prohlížeči

Jupyter Notebook nebo JupyterLab můžete používat také v prohlížeči na vlastním počítači.
Obě prostředí umožňují interaktivně upravovat a spouštět buňky poznámkových bloků.

Chcete-li Jupyter spustit lokálně, aktivujte své prostředí příkazem `conda activate ai4beg`, přejděte do adresáře kurzu a spusťte:

```bash
jupyter notebook
```
nebo
```bash
jupyter lab
```
Poté můžete přejít k libovolným `.ipynb` souborům, otevřít je a začít pracovat.

Při ověřování příkladu spouštějte buňky postupně shora dolů v novém jádře. Staré výstupy neukazují, zda aktuální kód funguje. Před spuštěním kód zkontrolujte a neotvírejte poznámkové bloky ani stažené modely z nedůvěryhodných zdrojů.

> **Pro přispěvatele**: pokyny k testování poznámkových bloků a zaznamenávání výsledků najdete v [návodu ke spouštění poznámkových bloků](../../etc/notebook-tests/README.md).

### Spuštění v kontejneru

Alternativou k instalaci Pythonu je spouštění kódu v kontejneru. Protože naše úložiště obsahuje speciální `.devcontainer` složku s pokyny k sestavení kontejneru pro toto úložiště, nabízí VS Code možnost znovu otevřít kód v kontejneru. K tomu je potřeba nainstalovat Docker a celý postup je také složitější, proto jej doporučujeme zkušenějším uživatelům.

## Spuštění v cloudu

Pokud nechcete instalovat Python lokálně a máte přístup ke cloudovým prostředkům, dobrou alternativou je spouštět kód v cloudu. Můžete to udělat několika způsoby:

* Pomocí **[GitHub Codespaces](https://github.com/features/codespaces)**, což je virtuální prostředí, které vám GitHub vytvoří a ke kterému lze přistupovat prostřednictvím rozhraní VS Code v prohlížeči. Pokud máte přístup ke Codespaces, stačí kliknout na tlačítko **Kód** v úložišti, spustit codespace a můžete začít pracovat.
* Pomocí **[Binderu](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) nabízí bezplatné výpočetní prostředky v cloudu, abyste si mohli vyzkoušet kód na GitHubu. Na úvodní stránce je tlačítko, kterým otevřete úložiště v Binderu – tím se rychle dostanete na stránku Binderu, kde se automaticky vytvoří kontejner a spustí webové rozhraní Jupyteru.

> **Poznámka**: Binder blokuje přístup k některým webovým zdrojům, takže poznámkové bloky, které stahují modely nebo datové sady, tam nemusí fungovat. Místo obcházení omezení použijte kompatibilní lokální prostředí nebo cloudovou službu, ke které máte přístup. Binder má také omezené výpočetní prostředky, takže trénování může být v pozdějších lekcích pomalé.

## Spuštění v cloudu s GPU

Některé pozdější lekce těchto studijních materiálů mohou výrazně těžit z podpory GPU. Například trénování modelů by jinak mohlo být velmi pomalé. Máte několik možností, zejména pokud máte přístup ke cloudu prostřednictvím [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)nebo prostřednictvím své instituce:

* Vytvořte [virtuální počítač Data Science](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) a připojte se k němu přes Jupyter. Poté můžete naklonovat úložiště přímo do počítače a začít se učit. Virtuální počítače řady NC podporují GPU.

> **Poznámka**: Některá předplatná, včetně Azure for Students, ve výchozím nastavení podporu GPU neposkytují. Možná budete muset prostřednictvím žádosti na technickou podporu požádat o další jádra GPU.

* Vytvořte [pracovní prostor Azure Machine Learning](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) a poté v něm použijte funkci Poznámkový blok. [Toto video](https://azure-for-academics.github.io/quickstart/azureml-papers/) ukazuje, jak naklonovat úložiště do poznámkového bloku Azure ML a začít ho používat.

Můžete také použít Google Colab, který nabízí určitou bezplatnou podporu GPU, a nahrát do něj poznámkové bloky Jupyter, které pak můžete spouštět jeden po druhém.

**Než se začnete spoléhat na GPU**

* Dostupnost GPU závisí na vašem hardwaru, kvótách služby a předplatném. Zkontrolujte ceny a po dokončení cloudové výpočty zastavte.
* TensorFlow 2.11 a novější verze nemohou používat GPU CUDA v nativním systému Windows. Použijte WSL2 nebo Linux, případně spusťte úlohu na CPU.
* Postupujte podle [návodu k instalaci TensorFlow](https://www.tensorflow.org/install/pip) nebo podle [průvodce výběrem instalace PyTorch](https://pytorch.org/get-started/locally/) pro svou platformu. Nekombinujte různé verze balíčků CUDA.

## Volitelné doplňky pro jazykové modely

Místo, kde běží Jupyter, a místo, kde běží jazykový model, jsou dvě samostatná rozhodnutí. Základní kurz můžete absolvovat na vlastním počítači bez účtu Azure, předplatného nebo klíče API modelu. Pokud si chcete vyzkoušet jazykový model souběžně s lekcemi, jsou k dispozici dva volitelné doplňky: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) spouští model na vašem počítači a [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) používá nasazení modelu ve vašem vlastním předplatném Azure, které může být zpoplatněno.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->