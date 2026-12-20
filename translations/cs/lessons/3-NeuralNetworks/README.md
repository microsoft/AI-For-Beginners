# Úvod do neuronových sítí

![Shrnutí obsahu o úvodu do neuronových sítí ve formě čmáranice](../../../../translated_images/cs/ai-neuralnetworks.1c687ae40bc86e83.webp)

Jak jsme si řekli v úvodu, jedním ze způsobů, jak dosáhnout inteligence, je natrénovat **počítačový model** nebo **umělý mozek**. Od poloviny 20. století výzkumníci zkoušeli různé matematické modely, až se v posledních letech tento přístup ukázal jako mimořádně úspěšný. Takovým matematickým modelům mozku se říká **neuronové sítě**.

> Neuronovým sítím se někdy říká také *umělé neuronové sítě*, ANNs, aby bylo jasné, že mluvíme o modelech, nikoli o skutečných sítích neuronů.

## Strojové učení

Neuronové sítě jsou součástí širšího oboru zvaného **strojové učení**, jehož cílem je využívat data k trénování počítačových modelů schopných řešit problémy. Strojové učení tvoří velkou část umělé inteligence, klasickému strojovému učení se však v tomto kurikulu nevěnujeme.

> Navštivte naše samostatné kurikulum **[Strojové učení pro začátečníky](http://github.com/microsoft/ml-for-beginners)** a dozvíte se více o klasickém strojovém učení.

Ve strojovém učení předpokládáme, že máme nějakou datovou sadu příkladů **X**, a odpovídajících výstupních hodnot **Y**. Příklady jsou často N-rozměrné vektory, které se skládají z **příznaků**, a výstupům se říká **štítky**.

Budeme se věnovat dvěma nejběžnějším problémům strojového učení:

* **Klasifikace**, kdy musíme vstupní objekt zařadit do jedné ze dvou či více tříd.
* **Regrese**, kdy pro každý vstupní vzorek musíme předpovědět číselnou hodnotu.

> Když vstupy a výstupy reprezentujeme jako tenzory, vstupní datová sada je matice o rozměrech M&times;N, kde M je počet vzorků a N je počet příznaků. Výstupní štítky Y tvoří vektor o velikosti M.

V tomto kurikulu se zaměříme pouze na modely neuronových sítí.

## Model neuronu

Z biologie víme, že náš mozek se skládá z nervových buněk (neuronů), z nichž každá má několik „vstupů“ (dendritů) a jediný „výstup“ (axon). Dendrity i axony mohou vést elektrické signály a jejich spojení — známá jako synapse — mohou vykazovat různé stupně vodivosti, které regulují neurotransmitery.

![Model neuronu](../../../../translated_images/cs/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Model neuronu](../../../../translated_images/cs/artneuron.1a5daa88d20ebe6f.webp)
----|----
Skutečný neuron *([Obrázek](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) z Wikipedie)* | Umělý neuron *(Obrázek od autora)*

Nejjednodušší matematický model neuronu tedy obsahuje několik vstupů X<sub>1</sub>, ..., X<sub>N</sub> a výstup Y a řadu vah W<sub>1</sub>, ..., W<sub>N</sub>. Výstup se vypočítá takto:

<img src="../../../../translated_images/cs/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

kde f je nějaká nelineární **aktivační funkce**.

> První modely neuronu byly popsány v klasickém článku [Logický kalkul idejí obsažených v nervové činnosti](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) od Warrena McCullocka a Waltera Pittse z roku 1943. Donald Hebb ve své knize „[Organizace chování: neuropsychologická teorie](https://books.google.com/books?id=VNetYrB8EBoC)“ navrhl způsob, jak lze tyto sítě trénovat.

## V této části

V této části se dozvíme o:
* [perceptronu](03-Perceptron/README.md), jednom z prvních modelů neuronových sítí pro klasifikaci do dvou tříd
* [vícevrstvých sítích](04-OwnFramework/README.md) s doprovodným notebookem [jak vytvořit vlastní framework](04-OwnFramework/OwnFramework.ipynb)
* [frameworkách pro neuronové sítě](05-Frameworks/README.md), s těmito notebooky: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) a [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Přeučení](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->