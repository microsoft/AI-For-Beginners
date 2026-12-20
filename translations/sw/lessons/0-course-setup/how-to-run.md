# Jinsi ya Kuendesha Msimbo

Mtaala huu una mifano mingi inayoweza kutekelezwa na mazoezi ya vitendo ambayo huenda ukataka kuyaendesha. Ili kufanya hivyo, unahitaji kuwa na uwezo wa kutekeleza msimbo wa Python katika Jupyter Notebooks zinazotolewa kama sehemu ya mtaala huu. Una chaguo kadhaa za kuendesha msimbo:

## Kuendesha kwenye kompyuta yako

Ili kuendesha msimbo kwenye kompyuta yako, unahitaji kusakinisha Python. Pendekezo moja ni kusakinisha **[miniconda](https://conda.io/en/latest/miniconda.html)** — ni usakinishaji mwepesi kiasi unaotumia `conda` kidhibiti vifurushi kwa ajili ya mazingira tofauti ya **Python**.

Baada ya kusakinisha miniconda, nakili hazina na uunde mazingira pepe ya kutumia katika kozi hii:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Kozi hii hutumia TensorFlow 2.21 pamoja na NumPy 1.26, SciPy 1.13 na pandas 2.2.2. Faili ya `environment.yml` hufunga Python 3.12, huku mazingira ya Binder yakitumia 3.11. Ukiamua kuunda mazingira yako mwenyewe, tumia Python 3.11 au 3.12 ili seti nzima ya vifurushi vilivyofungwa iweze kusakinishwa pamoja.

Baadhi ya masomo yaliandikwa kwa matoleo mengine ya TensorFlow au PyTorch, na machache yanaeleza hivyo kwenye README au daftari lake. Soma maelezo yoyote kama hayo kabla ya kusakinisha vifurushi vya ziada. Ikiwa somo linahitaji matoleo tofauti, liundie mazingira tofauti badala ya kuboresha vifurushi katika `ai4beg`.

> **Dokezo kuhusu Windows**: Ikiwa uundaji wa mazingira utashindwa wakati wa kusakinisha `gdk-pixbuf` kwa kutumia `UnicodeDecodeError` inayotaja `gbk` kodeki, washa hali ya UTF-8 ya Python kwenye terminal yako kisha ujaribu tena. Tumia sintaksia ya terminal unayotumia:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Command Prompt (`cmd.exe`) au Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, ikijumuisha Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Ikiwa jaribio lililoshindwa liliacha mazingira ya `ai4beg` yakiwa bado yapo, yatoe kwenye matumizi kisha ufute mazingira hayo kabla ya kujaribu tena. Tumia `conda deactivate` kwanza wakati mazingira yanatumika:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Kutumia Visual Studio Code pamoja na Kiendelezi cha Python

Fungua mtaala katika [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) pamoja na [kiendelezi cha Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) na [kiendelezi cha Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Fungua daftari kisha utumie **Chagua Kernel** kwenye kona yake ya juu kulia ili kuchagua
mazingira yako ya `ai4beg` Python. Kernel ni mchakato wa Python unaoendesha
visanduku vya msimbo; kuchagua kernel sahihi hufanya vifurushi ulivyosakinisha vipatikane.
Tazama [mwongozo wa daftari wa VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) ikiwa mazingira hayaonekani.

> **Dokezo**: Ikiwa VS Code itakupendekezea kufungua tena hazina ndani ya kontena, kataa ili utumie usakinishaji wa Python wa kompyuta yako. 

### Kutumia Jupyter kwenye Kivinjari

Unaweza pia kutumia Jupyter Notebook au JupyterLab kwenye kivinjari kwenye kompyuta yako mwenyewe.
Vyote viwili vinatoa mazingira shirikishi ya kuhariri na kuendesha visanduku vya msimbo vya daftari.

Ili kuanzisha Jupyter kwenye kompyuta yako, washa mazingira yako kwa kutumia `conda activate ai4beg`, nenda kwenye saraka ya kozi, kisha endesha:

```bash
jupyter notebook
```
au
```bash
jupyter lab
```
Kisha unaweza kwenda kwenye faili zozote za `.ipynb` , kuzifungua na kuanza kufanya kazi.

Unapokagua mfano, endesha visanduku vya msimbo kuanzia juu hadi chini kwenye kernel mpya. Matokeo ya zamani hayaonyeshi kama msimbo wa sasa unafanya kazi. Kagua msimbo kabla ya kuuendesha, na usifungue madaftari au modeli zilizopakuliwa kutoka kwenye vyanzo usivyoviamini.

> **Kwa wachangiaji**: Ili kujaribu madaftari na kurekodi matokeo, tazama [mwongozo wa kutekeleza madaftari](../../etc/notebook-tests/README.md).

### Kuendesha kwenye kontena

Njia nyingine badala ya kusakinisha Python ni kuendesha msimbo kwenye kontena. Kwa kuwa hazina yetu ina folda maalum ya `.devcontainer` inayoelekeza jinsi ya kuunda kontena la hazina hii, VS Code inatoa fursa ya kufungua tena msimbo ndani ya kontena. Hili linahitaji usakinishaji wa Docker, na pia ni changamano zaidi, kwa hivyo tunapendekeza njia hii kwa watumiaji wenye uzoefu zaidi.

## Kuendesha kwenye Wingu

Ikiwa hutaki kusakinisha Python kwenye kompyuta yako, na unaweza kutumia baadhi ya rasilimali za wingu, njia mbadala nzuri ni kuendesha msimbo kwenye wingu. Kuna njia kadhaa za kufanya hivyo:

* Kutumia **[GitHub Codespaces](https://github.com/features/codespaces)**, ambayo ni mazingira pepe unayoundiwa kwenye GitHub, yanayopatikana kupitia kiolesura cha kivinjari cha VS Code. Ikiwa unaweza kutumia Codespaces, bofya tu kitufe cha **Msimbo** kwenye hazina, anzisha codespace, kisha uanze kutumia mara moja.
* Kutumia **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) hutoa rasilimali za kompyuta za bure kwenye wingu ili watu kama wewe wajaribu baadhi ya msimbo kwenye GitHub. Kuna kitufe kwenye ukurasa wa mwanzo cha kufungua hazina katika Binder — kitakupeleka haraka kwenye tovuti ya Binder, ambayo itaunda kontena la msingi na kukuanzishia kiolesura cha wavuti cha Jupyter bila usumbufu.

> **Dokezo**: Binder huzuia ufikiaji wa baadhi ya rasilimali za wavuti, kwa hivyo madaftari yanayopakua modeli au seti za data huenda yasifanye kazi humo. Tumia mazingira ya ndani yanayooana au huduma ya wingu unayoweza kufikia badala ya kujaribu kukwepa vizuizi. Binder pia ina rasilimali chache za kompyuta, kwa hivyo mafunzo ya modeli yanaweza kuwa ya polepole katika masomo ya baadaye.

## Kuendesha kwenye Wingu kwa kutumia GPU

Baadhi ya masomo ya baadaye katika mtaala huu yatanufaika sana na usaidizi wa GPU. Kwa mfano, mafunzo ya modeli yanaweza kuwa ya polepole sana bila GPU. Kuna chaguo kadhaa unazoweza kutumia, hasa ikiwa unaweza kufikia wingu kupitia [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), au kupitia taasisi yako:

* Unda [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) kisha uunganishe nayo kupitia Jupyter. Kisha unaweza kunakili hazina moja kwa moja kwenye mashine hiyo na kuanza kujifunza. VM za mfululizo wa NC zina usaidizi wa GPU.

> **Dokezo**: Baadhi ya usajili, ikiwemo Azure for Students, hautoi usaidizi wa GPU moja kwa moja. Huenda ukahitaji kuomba viini vya ziada vya GPU kupitia ombi la usaidizi wa kiufundi.

* Unda [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) kisha utumie kipengele cha Notebook humo. [Video hii](https://azure-for-academics.github.io/quickstart/azureml-papers/) inaonyesha jinsi ya kunakili hazina kwenye daftari la Azure ML na kuanza kulitumia.

Unaweza pia kutumia Google Colab, ambayo hutoa usaidizi wa GPU bila malipo kwa kiasi fulani, na kupakia Jupyter Notebooks humo ili kuzitekeleza moja baada ya jingine.

**Kabla ya kutegemea GPU**

* Upatikanaji wa GPU hutegemea maunzi yako, viwango vya matumizi ya huduma na usajili wako. Kagua bei, na usitishe matumizi ya rasilimali za kompyuta za wingu ukimaliza.
* TensorFlow 2.11 na matoleo ya baadaye hayawezi kutumia GPU ya CUDA kwenye Windows ya kawaida. Tumia WSL2 au Linux, au endesha kwenye CPU.
* Fuata [mwongozo wa usakinishaji wa TensorFlow](https://www.tensorflow.org/install/pip) au [kichagua usakinishaji wa PyTorch](https://pytorch.org/get-started/locally/) kwa ajili ya mfumo wako. Usichanganye matoleo ya vifurushi vya CUDA.

## Hiari: Vifurushi vya ziada vya modeli za lugha

Mahali Jupyter inapoendeshwa na mahali modeli ya lugha inapoendeshwa ni chaguo tofauti. Unaweza kufuata kozi kuu kwenye kompyuta yako bila akaunti ya Azure, usajili au ufunguo wa API wa modeli. Ikiwa ungependa kujaribu modeli ya lugha sambamba na masomo, kuna vifurushi viwili vya ziada vya hiari: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) huendesha modeli kwenye kompyuta yako, na [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) hutumia uwekaji wa modeli katika usajili wako wa Azure, ambao unaweza kugharimu pesa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->