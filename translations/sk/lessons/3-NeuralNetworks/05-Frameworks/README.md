# Frameworky neurónových sietí

Ako sme sa už naučili, aby sme mohli neurónové siete efektívne trénovať, musíme robiť dve veci:

* Pracovať s tenzormi, napríklad ich násobiť, sčítavať a počítať funkcie, ako sú sigmoid alebo softmax
* Počítať gradienty všetkých výrazov, aby sme mohli optimalizovať pomocou gradientného zostupu

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Hoci `numpy` knižnica dokáže vykonať prvú časť, na výpočet gradientov potrebujeme nejaký mechanizmus. V [našom frameworku](../04-OwnFramework/OwnFramework.ipynb) ktorý sme vyvinuli v predchádzajúcej časti, sme museli všetky derivačné funkcie naprogramovať ručne v `backward` metóde, ktorá vykonáva spätnú propagáciu. V ideálnom prípade by nám framework mal umožňovať počítať gradienty *ľubovoľného výrazu* ktorý dokážeme definovať.

Ďalšou dôležitou vecou je možnosť vykonávať výpočty na GPU alebo na iných špecializovaných výpočtových jednotkách, ako je napríklad [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Tréning hlbokých neurónových sietí si vyžaduje *veľa* výpočtov a možnosť paralelizovať ich na GPU je veľmi dôležitá.

> ✅ **Paralelizovať** výpočet znamená vykonávať nezávislé časti súčasne, napríklad na mnohých výpočtových jednotkách v rámci GPU alebo na viacerých zariadeniach.

Dva široko používané frameworky neurónových sietí sú [TensorFlow](https://www.tensorflow.org/) a [PyTorch](https://pytorch.org/). Oba poskytujú operácie s tenzormi a automatické derivovanie. [Keras](https://keras.io/keras_3/) ponúka rozhrania vyššej úrovne na tvorbu a trénovanie modelov; Keras 3 môže používať TensorFlow, PyTorch alebo JAX ako svoj backend. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) poskytuje nástroje vyššej úrovne na trénovanie v PyTorch.

Rozhranie nízkej úrovne | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
Rozhranie vysokej úrovne| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 môže fungovať aj s PyTorch alebo JAX, takže táto tabuľka uvádza bežné kombinácie, nie jediné možné.

**Rozhrania nízkej úrovne** v oboch frameworkoch umožňujú vytvárať takzvané **výpočtové grafy**. Tento graf určuje, ako vypočítať výstup (zvyčajne stratovú funkciu) pre zadané vstupné parametre; výpočet možno presunúť na GPU, ak je k dispozícii. Existujú funkcie na derivovanie tohto výpočtového grafu a výpočet gradientov, ktoré potom možno použiť na optimalizáciu parametrov modelu.

**Rozhrania vysokej úrovne** uľahčujú zostavovanie a trénovanie neurónových sietí. Jednoduchý model môže byť postupnosťou vrstiev, zatiaľ čo zložitejšie modely môžu obsahovať vetvenia alebo zdieľané vrstvy. Keras poskytuje `fit` metódu; iné knižnice môžu svoje rozhrania na trénovanie organizovať odlišne.

Rozhranie vysokej úrovne umožňuje veľmi rýchlo zostaviť bežné neurónové siete bez toho, aby ste sa museli zaoberať množstvom podrobností. Rozhranie nízkej úrovne zároveň ponúka oveľa väčšiu kontrolu nad procesom trénovania, preto sa často používa vo výskume pri práci s novými architektúrami neurónových sietí.

Dôležité je tiež uvedomiť si, že obe rozhrania môžete používať spoločne. Napríklad môžete pomocou rozhrania nízkej úrovne vyvinúť vlastnú architektúru vrstvy siete a potom ju použiť vo väčšej sieti zostavenej a natrénovanej pomocou rozhrania vysokej úrovne. Alebo môžete pomocou rozhrania vysokej úrovne definovať sieť ako postupnosť vrstiev a potom na optimalizáciu použiť vlastnú tréningovú slučku nízkej úrovne. Obe rozhrania využívajú rovnaké základné koncepty a sú navrhnuté tak, aby spolu dobre fungovali.

## Učenie

V tomto kurze ponúkame väčšinu obsahu pre PyTorch aj TensorFlow. Môžete si vybrať preferovaný framework a prejsť si iba príslušné notebooky. Ak si nie ste istí, ktorý framework si vybrať, prečítajte si na internete diskusie o **PyTorch verzus TensorFlow**. Pre lepšie pochopenie sa môžete pozrieť aj na oba frameworky.

Všade, kde je to možné, budeme kvôli jednoduchosti používať rozhrania vysokej úrovne. Veríme však, že je dôležité pochopiť, ako neurónové siete fungujú od základov, preto na začiatku pracujeme s rozhraním nízkej úrovne a tenzormi. Ak však chcete rýchlo začať a nechcete venovať veľa času učeniu sa týchto podrobností, môžete ich preskočiť a prejsť rovno k notebookom s rozhraním vysokej úrovne.

## ✍️ Cvičenia: Frameworky

Pokračujte v učení v nasledujúcich notebookoch:

Rozhranie nízkej úrovne | [Notebook TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
Rozhranie vysokej úrovne| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Keď zvládneme frameworky, zopakujme si pojem preučenia.

# Preučenie

Preučenie je v strojovom učení mimoriadne dôležitý koncept a je veľmi dôležité mu správne porozumieť!

Uvažujme nasledujúci problém aproximácie 5 bodov (znázornených pomocou `x` na grafoch nižšie):

![lineárny](../../../../../translated_images/sk/overfit1.f24b71c6f652e59e.webp) | ![preučený](../../../../../translated_images/sk/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Lineárny model, 2 parametre** | **Nelineárny model, 7 parametrov**
Chyba pri trénovaní = 5,3 | Chyba pri trénovaní = 0
Chyba pri validácii = 5,1 | Chyba pri validácii = 20

* Vľavo vidíme dobrú aproximáciu priamkou. Počet parametrov je primeraný, takže model správne zachytáva rozloženie bodov.
* Vpravo je model príliš výkonný. Keďže máme iba 5 bodov a model má 7 parametrov, dokáže sa prispôsobiť tak, aby prechádzal všetkými bodmi, čím dosiahne nulovú chybu pri trénovaní. Modelu to však bráni pochopiť správny vzor v dátach, a preto je chyba pri validácii veľmi vysoká.

Je veľmi dôležité nájsť správnu rovnováhu medzi zložitosťou modelu (počtom parametrov) a počtom tréningových vzoriek.

## Prečo dochádza k preučeniu

  * Nedostatok tréningových dát
  * Príliš výkonný model
  * Príliš veľa šumu vo vstupných dátach

## Ako rozpoznať preučenie

Ako vidno na grafe vyššie, preučenie možno rozpoznať podľa veľmi nízkej chyby pri trénovaní a vysokej chyby pri validácii. Počas trénovania zvyčajne vidíme, že chyby pri trénovaní aj validácii najprv klesajú. Potom sa v určitom okamihu môže chyba pri validácii prestať znižovať a začať rásť. To bude známkou preučenia a indikáciou, že by sme v tomto bode mali tréning pravdepodobne zastaviť (alebo aspoň uložiť snímku modelu).

![preučenie](../../../../../translated_images/sk/Overfitting.408ad91cd90b4371.webp)

## Ako predchádzať preučeniu

Ak zistíte, že dochádza k preučeniu, môžete urobiť jednu z nasledujúcich vecí:

 * Zvýšiť množstvo tréningových dát
 * Znížiť zložitosť modelu
 * Použiť nejakú [regularizačnú techniku](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), napríklad [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), ktorému sa budeme venovať neskôr.

## Preučenie a kompromis medzi vychýlením a rozptylom

Preučenie je vlastne prípadom všeobecnejšieho štatistického problému, ktorý sa nazýva [kompromis medzi vychýlením a rozptylom](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Ak zvážime možné zdroje chyby v našom modeli, môžeme rozlíšiť dva typy chýb:

* **Chyby spôsobené vychýlením** vznikajú, keď náš algoritmus nedokáže správne zachytiť vzťah v tréningových dátach. Môžu byť dôsledkom toho, že náš model nie je dostatočne výkonný (**nedotrénovanie**).
* **Chyby spôsobené rozptylom**, vznikajú, keď model namiesto zmysluplného vzťahu aproximuje šum vo vstupných dátach (**preučenie**).

Z hľadiska vychýlenia a rozptylu platí, že model s vysokým rozptylom sa prispôsobuje šumu v tréningových dátach. Chyba pri trénovaní preto môže naďalej klesať, zatiaľ čo chyba pri validácii začne rásť. **Včasné zastavenie** znamená ukončiť trénovanie, keď sa chyba pri validácii prestane zlepšovať. Ďalším spôsobom, ako obmedziť preučenie, je regularizácia. Ani jeden z týchto postupov nezaručuje, že model bude dobre generalizovať.

## Záver

V tejto lekcii ste sa dozvedeli o rozdieloch medzi rôznymi rozhraniami dvoch najpopulárnejších frameworkov umelej inteligencie, TensorFlow a PyTorch. Okrem toho ste sa oboznámili s veľmi dôležitou témou – preučením.

## 🚀 Výzva

V sprievodných notebookoch nájdete v spodnej časti „úlohy“; prejdite si notebooky a vypracujte ich.

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Opakovanie a samoštúdium

Preskúmajte nasledujúce témy:

- TensorFlow
- PyTorch
- Preučenie

Položte si nasledujúce otázky:

- Aký je rozdiel medzi TensorFlow a PyTorch?
- Aký je rozdiel medzi preučením a nedotrénovaním?

## [Zadanie](lab/README.md)

V tomto laboratórnom cvičení máte pomocou PyTorch alebo TensorFlow vyriešiť dva klasifikačné problémy s použitím plne prepojených sietí s jednou alebo viacerými vrstvami.

* [Pokyny](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->