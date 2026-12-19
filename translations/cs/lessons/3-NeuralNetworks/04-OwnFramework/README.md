# Úvod do neuronových sítí. Vícevrstvý perceptron

V předchozí části jste se seznámili s nejjednodušším modelem neuronové sítě – jednovrstvým perceptronem, lineárním modelem klasifikace do dvou tříd.

V této části tento model rozšíříme na flexibilnější rámec, který nám umožní:

* provádět **klasifikaci do více tříd** kromě klasifikace do dvou tříd
* řešit **regresní úlohy** kromě klasifikace
* oddělovat třídy, které nejsou lineárně separovatelné

Vyvineme také vlastní modulární rámec v Pythonu, který nám umožní vytvářet různé architektury neuronových sítí.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalizace strojového učení

Začněme formalizací problému strojového učení. Předpokládejme, že máme trénovací datovou sadu **X** se štítky **Y**, a potřebujeme vytvořit model *f* který bude vytvářet co nejpřesnější predikce. Kvalita predikcí se měří pomocí **ztrátové funkce** &lagran;. Často se používají následující ztrátové funkce:

* U regresní úlohy, kdy potřebujeme předpovídat číslo, můžeme použít **absolutní chybu** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, nebo **kvadratickou chybu** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* U klasifikace můžeme měřit **ztrátu 0-1**, podíl nesprávných predikcí. U běžné klasifikace s jedním štítkem se rovná jedné minus přesnost. K trénování pomocí sestupu po gradientu se místo ní běžně používá diferencovatelná ztrátová funkce, například **logistická ztráta** .

U jednovrstvého perceptronu byla funkce *f* definována jako lineární funkce *f(x)=wx+b* (kde *w* je matice vah, *x* je vektor vstupních příznaků a *b* je vektor biasů). U různých architektur neuronových sítí může mít tato funkce složitější podobu.

> V případě klasifikace je často žádoucí, aby výstupem sítě byly pravděpodobnosti příslušnosti k jednotlivým třídám. K převodu libovolných čísel na pravděpodobnosti (například k normalizaci výstupu)často používáme funkci **softmax** a funkce &sigma;f *f* se změní na *f(x)=&sigma;(wx+b)*

V definici funkce *f* výše *w* a *b* se nazývají **parametry** &theta;=⟨*w,b*⟩. Máme-li datovou sadu ⟨**X**,**Y**⟩, můžeme vypočítat celkovou chybu na celé datové sadě jako funkci parametrů &theta;.

> ✅ **Cílem trénování neuronové sítě je minimalizovat chybu změnou parametrů &theta;**

## Optimalizace sestupem po gradientu

Existuje známá metoda optimalizace funkcí nazývaná **sestup po gradientu**. Princip spočívá v tom, že můžeme vypočítat derivaci (v případě více dimenzí nazývanou **gradient**) ztrátové funkce vzhledem k parametrům a měnit parametry tak, aby se chyba zmenšovala. Lze to formalizovat následovně:

* Inicializujte parametry náhodnými hodnotami w<sup>(0)</sup>, b<sup>(0)</sup>
* Mnohokrát opakujte následující krok:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Při trénování se optimalizační kroky mají počítat s ohledem na celou datovou sadu (pamatujte, že ztráta se počítá jako součet přes všechny trénovací vzorky). Ve skutečnosti však používáme malé části datové sady zvané **minidávky**, a gradienty počítáme na základě podmnožiny dat. Protože se podmnožina pokaždé vybírá náhodně, nazývá se tato metoda **stochastický sestup po gradientu** (SGD).

## Vícevrstvé perceptrony a zpětné šíření

Jak jsme viděli výše, jednovrstvá síť dokáže klasifikovat lineárně separovatelné třídy. Chceme-li vytvořit bohatší model, můžeme zkombinovat několik vrstev sítě. Matematicky to znamená, že funkce *f* bude mít složitější podobu a bude se počítat v několika krocích:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Zde je &alpha; funkce **nelineární aktivační funkce**, &sigma; je funkce softmax a parametry &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritmus sestupu po gradientu zůstane stejný, ale výpočet gradientů bude obtížnější. S využitím řetězového pravidla pro derivování můžeme derivace vypočítat takto:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Řetězové pravidlo pro derivování se používá k výpočtu derivací ztrátové funkce vzhledem k parametrům.

Všimněte si, že nejlevější část všech těchto výrazů je stejná, takže derivace můžeme efektivně počítat od ztrátové funkce a postupovat „pozpátku“ výpočetním grafem. Tento výpočet gradientu se nazývá **zpětné šíření**, neboli „backprop“; optimalizátor, jako je například sestup po gradientu, pak pomocí gradientů aktualizuje parametry.

<img alt="compute graph" src="../../../../../translated_images/cs/ComputeGraphGrad.4626252c0de03507.webp"/>

> Obrázek: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Zpětné šíření podrobněji probereme v příkladu v našem notebooku.  

## Závěr

V této lekci jsme vytvořili vlastní knihovnu neuronových sítí a použili ji k jednoduché úloze klasifikace ve dvou dimenzích.

## 🚀 Výzva

V doprovodném notebooku vytvoříte vlastní rámec pro sestavování a trénování vícevrstvých perceptronů. Budete si moci podrobně prohlédnout, jak fungují moderní neuronové sítě.

Přejděte k [OwnFramework](OwnFramework.ipynb) notebooku a postupujte podle něj.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Opakování a samostudium

Zpětné šíření je běžný algoritmus používaný v AI a ML, který stojí za prostudování [podrobněji](https://wikipedia.org/wiki/Backpropagation)

## [Úkol](lab/README.md)

V tomto laboratorním cvičení máte pomocí rámce vytvořeného v této lekci vyřešit úlohu klasifikace ručně psaných číslic MNIST.

* [Pokyny](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->