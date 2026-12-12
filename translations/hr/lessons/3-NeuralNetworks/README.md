# Uvod u neuronske mreže

![Sažetak sadržaja o uvodu u neuronske mreže u obliku crteža](../../../../translated_images/hr/ai-neuralnetworks.1c687ae40bc86e83.webp)

Kao što smo raspravljali u uvodu, jedan od načina postizanja inteligencije jest trenirati **računalni model** ili **umjetni mozak**. Od sredine 20. stoljeća istraživači su isprobavali različite matematičke modele, sve dok se posljednjih godina ovaj pristup nije pokazao iznimno uspješnim. Takvi matematički modeli mozga nazivaju se **neuronske mreže**.

> Ponekad se neuronske mreže nazivaju *umjetne neuronske mreže*, ANN-ovi, kako bi se naznačilo da govorimo o modelima, a ne o stvarnim mrežama neurona.

## Strojno učenje

Neuronske mreže dio su šire discipline koja se naziva **strojno učenje**, čiji je cilj upotreba podataka za treniranje računalnih modela koji mogu rješavati probleme. Strojno učenje čini velik dio umjetne inteligencije, no klasično strojno učenje ne obrađujemo u ovom kurikulumu.

> Posjetite naš zasebni **[Strojno učenje za početnike](http://github.com/microsoft/ml-for-beginners)** kurikulum kako biste saznali više o klasičnom strojnom učenju.

U strojnom učenju pretpostavljamo da imamo skup podataka s primjerima **X**, i odgovarajućim izlaznim vrijednostima **Y**. Primjeri su često N-dimenzionalni vektori koji se sastoje od **značajki**, a izlazi se nazivaju **oznake**.

Razmotrit ćemo dva najčešća problema strojnog učenja:

* **Klasifikacija**, pri kojoj ulazni objekt moramo svrstati u jednu od dvije ili više klasa.
* **Regresija**, pri kojoj za svaki ulazni uzorak moramo predvidjeti brojčanu vrijednost.

> Kad ulaze i izlaze prikazujemo kao tenzore, ulazni skup podataka matrica je veličine M&times;N, gdje je M broj uzoraka, a N broj značajki. Izlazne oznake Y vektor su veličine M.

U ovom ćemo se kurikulumu usredotočiti samo na modele neuronskih mreža.

## Model neurona

Iz biologije znamo da se naš mozak sastoji od živčanih stanica (neurona), od kojih svaki ima više „ulaza” (dendrita) i jedan „izlaz” (akson). I dendriti i aksoni mogu provoditi električne signale, a veze između njih — poznate kao sinapse — mogu imati različite stupnjeve vodljivosti, koje reguliraju neurotransmiteri.

![Model neurona](../../../../translated_images/hr/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Model neurona](../../../../translated_images/hr/artneuron.1a5daa88d20ebe6f.webp)
----|----
Pravi neuron *([Slika](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) s Wikipedije)* | Umjetni neuron *(Slika autora)*

Dakle, najjednostavniji matematički model neurona sadrži nekoliko ulaza X<sub>1</sub>, ..., X<sub>N</sub> i izlaz Y te niz težina W<sub>1</sub>, ..., W<sub>N</sub>. Izlaz se izračunava ovako:

<img src="../../../../translated_images/hr/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

gdje je f neka nelinearna **aktivacijska funkcija**.

> Rani modeli neurona opisani su u klasičnom radu [Logički račun ideja svojstvenih živčanoj aktivnosti](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) Warren McCullock i Walter Pitts 1943. godine. Donald Hebb u svojoj knjizi „[Organizacija ponašanja: neuropsihološka teorija](https://books.google.com/books?id=VNetYrB8EBoC)” predložio je način na koji se te mreže mogu trenirati.

## U ovom odjeljku

U ovom ćemo odjeljku učiti o:
* [Perceptron](03-Perceptron/README.md), jednom od najranijih modela neuronskih mreža za klasifikaciju u dvije klase
* [Višeslojne mreže](04-OwnFramework/README.md) s pripadajućom bilježnicom [kako izraditi vlastiti okvir](04-OwnFramework/OwnFramework.ipynb)
* [Okviri neuronskih mreža](05-Frameworks/README.md), uz ove bilježnice: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) i [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Prenaučenost](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->