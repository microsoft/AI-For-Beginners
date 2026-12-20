# Come eseguire il codice

Questo programma contiene molti esempi eseguibili ed esercitazioni che probabilmente vorrai provare. Per farlo, devi poter eseguire codice Python nei notebook Jupyter inclusi nel programma. Hai diverse opzioni per eseguire il codice:

## Esecuzione in locale sul computer

Per eseguire il codice in locale sul computer, è necessario installare Python. Un'opzione consigliata è installare **[miniconda](https://conda.io/en/latest/miniconda.html)** : è un'installazione piuttosto leggera che include il `conda` gestore di pacchetti per diversi ambienti virtuali **Python**.

Dopo aver installato miniconda, clona il repository e crea un ambiente virtuale da usare per questo corso:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Il `environment.yml` file blocca Python 3.12, mentre l'ambiente Binder usa la versione 3.11. Se invece crei un ambiente personalizzato, usa Python 3.11 o 3.12, così sarà possibile installare insieme tutti i pacchetti specificati.

Alcune lezioni sono state scritte per altre versioni di TensorFlow o PyTorch e alcune lo indicano nel file README o nel notebook. Leggi queste note prima di installare pacchetti aggiuntivi. Se una lezione richiede versioni diverse, crea un ambiente separato invece di aggiornare i pacchetti in `ai4beg`.

> **Nota per Windows**: Se la creazione dell'ambiente non riesce durante l'installazione di `gdk-pixbuf` con un `UnicodeDecodeError` che menziona il codec `gbk` , abilita la modalità UTF-8 di Python nel terminale e riprova. Usa la sintassi corrispondente al terminale che stai usando:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Prompt dei comandi (`cmd.exe`) o Prompt di Anaconda:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, incluso Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Se un tentativo non riuscito ha lasciato l'ambiente `ai4beg` dietro, disattivalo e rimuovilo prima di riprovare. Se un ambiente è attivo, usa prima `conda deactivate` :
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Usare Visual Studio Code con l'estensione Python

Apri il programma in [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) con l'estensione [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) e l'estensione [Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Apri un notebook e usa **Seleziona kernel** nell'angolo in alto a destra per scegliere il
tuo `ai4beg` ambiente. Un kernel è il processo Python che esegue le celle del notebook
; selezionando quello corretto, potrai usare i pacchetti installati.
Consulta la [guida ai notebook di VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) se l'ambiente non compare.

> **Nota**: Se VS Code ti suggerisce di riaprire il repository in un contenitore, rifiuta per usare l'installazione locale di Python. 

### Usare Jupyter nel browser

Puoi anche usare Jupyter Notebook o JupyterLab nel browser sul tuo computer.
Entrambi offrono un ambiente interattivo per modificare ed eseguire le celle dei notebook.

Per avviare Jupyter in locale, attiva il tuo ambiente con `conda activate ai4beg`, vai alla cartella del corso ed esegui:

```bash
jupyter notebook
```
oppure
```bash
jupyter lab
```
Potrai quindi spostarti tra i vari file `.ipynb` , aprirli e iniziare a lavorarci.

Quando verifichi un esempio, esegui le celle dall'alto verso il basso in un kernel appena avviato. I risultati precedenti non indicano se il codice attuale funziona. Esamina il codice prima di eseguirlo e non aprire notebook o modelli scaricati da fonti di cui non ti fidi.

> **Per chi contribuisce**: Per verificare i notebook e registrare i risultati, consulta la [guida all'esecuzione dei notebook](../../etc/notebook-tests/README.md).

### Esecuzione in un contenitore

Un'alternativa all'installazione di Python è eseguire il codice in un contenitore. Poiché il nostro repository include una cartella speciale `.devcontainer` che contiene le istruzioni per creare un contenitore per questo repository, VS Code offre la possibilità di riaprire il codice in un contenitore. Questa opzione richiede l'installazione di Docker ed è anche più complessa, quindi la consigliamo agli utenti più esperti.

## Esecuzione nel cloud

Se non vuoi installare Python in locale e hai accesso a risorse cloud, una buona alternativa è eseguire il codice nel cloud. Puoi farlo in diversi modi:

* Usare **[GitHub Codespaces](https://github.com/features/codespaces)**, , un ambiente virtuale creato per te su GitHub, accessibile tramite l'interfaccia browser di VS Code. Se hai accesso a Codespaces, ti basta fare clic sul pulsante **Codice** nel repository, avviare un codespace e iniziare subito a lavorare.
* Usare **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) offre gratuitamente risorse di calcolo nel cloud, che puoi usare per provare del codice su GitHub. Nella pagina iniziale è presente un pulsante per aprire il repository in Binder: ti porterà rapidamente al sito di Binder, che creerà un contenitore e avvierà per te un'interfaccia web di Jupyter.

> **Nota**: Binder blocca l'accesso ad alcune risorse web, quindi i notebook che scaricano modelli o set di dati potrebbero non funzionare. Invece di cercare di aggirare le restrizioni, usa un ambiente locale compatibile o un servizio cloud a cui hai accesso. Binder dispone inoltre di risorse di calcolo limitate, quindi nelle lezioni successive l'addestramento potrebbe essere lento.

## Esecuzione nel cloud con GPU

Alcune lezioni successive di questo programma trarrebbero grande beneficio dal supporto GPU. Per esempio, senza GPU l'addestramento dei modelli può essere molto lento. Ci sono alcune opzioni disponibili, soprattutto se hai accesso al cloud tramite [Azure per studenti](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)o tramite il tuo istituto:

* Crea una [macchina virtuale per la scienza dei dati](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) e connettiti tramite Jupyter. Potrai quindi clonare il repository direttamente sulla macchina e iniziare a imparare. Le macchine virtuali della serie NC supportano le GPU.

> **Nota**: Alcuni abbonamenti, incluso Azure per studenti, non supportano le GPU per impostazione predefinita. Potrebbe essere necessario richiedere core GPU aggiuntivi tramite una richiesta all'assistenza tecnica.

* Crea un [workspace di Azure Machine Learning](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) e usa la funzionalità Notebook. [Questo video](https://azure-for-academics.github.io/quickstart/azureml-papers/) mostra come clonare un repository in un notebook di Azure ML e iniziare a usarlo.

Puoi anche usare Google Colab, che offre una certa disponibilità gratuita di GPU, e caricarvi i notebook Jupyter per eseguirli uno alla volta.

**Prima di affidarti a una GPU**

* La disponibilità delle GPU dipende dall'hardware, dalle quote del servizio e dall'abbonamento. Controlla i prezzi e interrompi le risorse di calcolo cloud quando hai finito.
* TensorFlow 2.11 e versioni successive non possono usare una GPU CUDA su Windows nativo. Usa WSL2 o Linux oppure esegui i calcoli sulla CPU.
* Segui la [guida all'installazione di TensorFlow](https://www.tensorflow.org/install/pip) o il [selettore di installazione di PyTorch](https://pytorch.org/get-started/locally/) per la tua piattaforma. Non mescolare versioni di pacchetti CUDA.

## Opzionale: modelli linguistici

Il luogo in cui viene eseguito Jupyter e quello in cui viene eseguito un modello linguistico sono scelte separate. Puoi seguire il corso principale sul tuo computer senza un account Azure, un abbonamento o una chiave API per i modelli. Se vuoi provare un modello linguistico insieme alle lezioni, sono disponibili due opzioni aggiuntive facoltative: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) esegue un modello sul tuo computer, mentre [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) usa una distribuzione di modelli nel tuo abbonamento Azure, che potrebbe comportare dei costi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->