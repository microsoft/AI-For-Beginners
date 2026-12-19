# Úvod do neurónových sietí

![Prehľad obsahu Úvodu do neurónových sietí vo forme čmáranice](../../../../translated_images/sk/ai-neuralnetworks.1c687ae40bc86e83.webp)

Ako sme si vysvetlili v úvode, jedným zo spôsobov, ako dosiahnuť inteligenciu, je natrénovať **počítačový model** alebo **umelý mozog**. Od polovice 20. storočia skúšali výskumníci rôzne matematické modely, až kým sa v posledných rokoch tento prístup neukázal ako mimoriadne úspešný. Takéto matematické modely mozgu sa nazývajú **neurónové siete**.

> Neurónové siete sa niekedy nazývajú aj *umelé neurónové siete*, skratkou ANNs, aby bolo jasné, že hovoríme o modeloch, nie o skutočných sieťach neurónov.

## Strojové učenie

Neurónové siete sú súčasťou širšej oblasti nazývanej **strojové učenie**, ktorého cieľom je pomocou údajov trénovať počítačové modely schopné riešiť problémy. Strojové učenie tvorí veľkú časť umelej inteligencie, klasickému strojovému učeniu sa však v tomto učebnom programe nevenujeme.

> Pozrite si náš samostatný kurz **[Strojové učenie pre začiatočníkov](http://github.com/microsoft/ml-for-beginners)** a dozviete sa viac o klasickom strojovom učení.

Pri strojovom učení predpokladáme, že máme množinu príkladov **X**, a zodpovedajúcich výstupných hodnôt **Y**. Príklady sú často N-rozmerné vektory, ktoré pozostávajú z **príznakov**, a výstupy sa nazývajú **štítky**.

Budeme sa venovať dvom najbežnejším problémom strojového učenia:

* **Klasifikácia**, pri ktorej musíme zaradiť vstupný objekt do jednej z dvoch alebo viacerých tried.
* **Regresia**, pri ktorej musíme pre každú vstupnú vzorku predpovedať číselnú hodnotu.

> Ak vstupy a výstupy znázorníme ako tenzory, vstupná množina údajov je matica s rozmermi M&times;N, kde M je počet vzoriek a N počet príznakov. Výstupné štítky Y tvoria vektor s rozmerom M.

V tomto učebnom programe sa zameriame iba na modely neurónových sietí.

## Model neurónu

Z biológie vieme, že náš mozog pozostáva z nervových buniek (neurónov), z ktorých každá má viacero „vstupov“ (dendritov) a jeden „výstup“ (axón). Dendrity aj axóny vedú elektrické signály a spojenia medzi nimi — známe ako synapsie — môžu mať rôzny stupeň vodivosti, ktorý regulujú neurotransmitery.

![Model neurónu](../../../../translated_images/sk/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Model neurónu](../../../../translated_images/sk/artneuron.1a5daa88d20ebe6f.webp)
----|----
Skutočný neurón *([Obrázok](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) z Wikipédie)* | Umelý neurón *(Obrázok od autora)*

Najjednoduchší matematický model neurónu teda obsahuje niekoľko vstupov X<sub>1</sub>, ..., X<sub>N</sub> a výstup Y, ako aj sústavu váh W<sub>1</sub>, ..., W<sub>N</sub>. Výstup sa vypočíta takto:

<img src="../../../../translated_images/sk/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

kde f je nejaká nelineárna **aktivačná funkcia**.

> Prvé modely neurónov boli opísané v klasickom článku [Logický kalkul myšlienok vlastných nervovej činnosti](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) Warrena McCullocka a Waltera Pittsa z roku 1943. Donald Hebb vo svojej knihe „[Organizácia správania: neuropsychologická teória](https://books.google.com/books?id=VNetYrB8EBoC)“ navrhol spôsob, akým možno tieto siete trénovať.

## V tejto časti

V tejto časti sa dozvieme o:
* [Perceptróne](03-Perceptron/README.md), jednom z najstarších modelov neurónových sietí na klasifikáciu do dvoch tried
* [viacvrstvových sieťach](04-OwnFramework/README.md) a súvisiacom zápisníku [ako vytvoriť vlastný framework](04-OwnFramework/OwnFramework.ipynb)
* [frameworkoch neurónových sietí](05-Frameworks/README.md), s týmito zápisníkmi: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) a [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Preučení](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->