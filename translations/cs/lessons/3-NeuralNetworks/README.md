# Úvod do neuronových sítí

![Shrnutí obsahu o úvodu do neuronových sítí ve formě čmáranice](../../../../translated_images/cs/ai-neuralnetworks.1c687ae40bc86e83.webp)

Jak jsme probrali v úvodu, jedním ze způsobů, jak dosáhnout inteligence, je natrénovat **počítačový model** nebo **umělý mozek**. Od poloviny 20. století se výzkumníci pokoušeli o různé matematické modely, až se tento směr v posledních letech ukázal jako mimořádně úspěšný. Takové matematické modely mozku se nazývají **neuronové sítě**.

> Neuronovým sítím se někdy říká *umělé neuronové sítě*, (ANN), abychom naznačili, že mluvíme o modelech, nikoli o skutečných sítích neuronů.

## Strojové učení

Neuronové sítě jsou součástí širšího oboru zvaného **strojové učení**, jehož cílem je využívat data k trénování počítačových modelů, které dokážou řešit problémy. Strojové učení tvoří velkou část umělé inteligence, klasickému strojovému učení se však v tomto studijním programu nevěnujeme.

> Navštivte náš samostatný studijní program **[Strojové učení pro začátečníky](http://github.com/microsoft/ml-for-beginners)** a dozvíte se více o klasickém strojovém učení.

Ve strojovém učení předpokládáme, že máme nějakou datovou sadu příkladů **X**, a odpovídajících výstupních hodnot **Y**. Příklady jsou často N-rozměrné vektory, které se skládají z **příznaků**, a výstupům se říká **štítky**.

Budeme se zabývat dvěma nejběžnějšími úlohami strojového učení:

* **Klasifikace**, při níž musíme vstupní objekt zařadit do jedné ze dvou či více tříd.
* **Regrese**, při níž musíme pro každý vstupní vzorek předpovědět číselnou hodnotu.

> Při reprezentaci vstupů a výstupů jako tenzorů je vstupní datová sada matice o velikosti M&times;N, kde M je počet vzorků a N je počet příznaků. Výstupní štítky Y tvoří vektor o velikosti M.

V tomto studijním programu se zaměříme pouze na modely neuronových sítí.

## Model neuronu

Z biologie víme, že náš mozek se skládá z nervových buněk (neuronů), z nichž každý má několik „vstupů“ (dendritů) a jediný „výstup“ (axon). Dendrity i axony mohou vést elektrické signály a jejich spojení — známá jako synapse — mohou mít různou vodivost, kterou regulují neurotransmitery.

![Model neuronu](../../../../translated_images/cs/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Model neuronu](../../../../translated_images/cs/artneuron.1a5daa88d20ebe6f.webp)
----|----
Skutečný neuron *([Obrázek](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) z Wikipedie)* | Umělý neuron *(Obrázek od autora)*

Nejjednodušší matematický model neuronu tedy obsahuje několik vstupů X<sub>1</sub>, ..., X<sub>N</sub> a výstup Y a řadu vah W<sub>1</sub>, ..., W<sub>N</sub>. Výstup se vypočítá takto:

<img src="../../../../translated_images/cs/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

kde f je nějaká nelineární **aktivační funkce**.

> První modely neuronu byly popsány v klasickém článku [Logický kalkul idejí obsažených v nervové aktivitě](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) Warrena McCullocka a Waltera Pittse z roku 1943. Donald Hebb ve své knize „[Organizace chování: neuropsychologická teorie](https://books.google.com/books?id=VNetYrB8EBoC)“ navrhl způsob, jak lze tyto sítě trénovat.

## V této části

V této části se naučíme o:
* [Perceptronu](03-Perceptron/README.md), jednom z prvních modelů neuronových sítí pro klasifikaci do dvou tříd
* [Vícevrstvých sítích](04-OwnFramework/README.md) s doprovodným notebookem [jak vytvořit vlastní framework](04-OwnFramework/OwnFramework.ipynb)
* [Frameworky pro neuronové sítě](05-Frameworks/README.md), a to s těmito notebooky: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) a [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Přeučení](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->