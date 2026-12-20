# Triky při trénování hlubokých neuronových sítí

S tím, jak se neuronové sítě prohlubují, je jejich trénování stále náročnější. Jedním z hlavních problémů jsou takzvané [mizející gradienty](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) nebo [explodující gradienty](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Tento příspěvek](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) tyto problémy dobře představuje.

Aby bylo trénování hlubokých sítí efektivnější, lze použít několik technik.

## Udržování hodnot v rozumném rozsahu

Aby byly numerické výpočty stabilnější, chceme zajistit, aby všechny hodnoty v naší neuronové síti byly v rozumném rozsahu, obvykle [-1..1] nebo [0..1]. Nejde o příliš přísný požadavek, ale vlastnosti výpočtů s plovoucí desetinnou čárkou jsou takové, že hodnoty různých řádů nelze přesně zpracovávat společně. Například když sečteme 10<sup>-10</sup> a 10<sup>10</sup>, pravděpodobně dostaneme 10<sup>10</sup>, protože menší hodnota se „převede“ na stejný řád jako větší, a tím se ztratí mantisa.

Většina aktivačních funkcí má nelinearity v okolí hodnoty [-1..1], proto má smysl škálovat všechna vstupní data do intervalu [-1..1] nebo [0..1] .

## Počáteční inicializace vah

V ideálním případě chceme, aby hodnoty zůstaly ve stejném rozsahu i po průchodu vrstvami sítě. Proto je důležité inicializovat váhy tak, aby se zachovalo rozložení hodnot.

Normální rozdělení **N(0,1)** není dobrý nápad, protože pokud máme *n* vstupů, směrodatná odchylka výstupu bude *&radic;n*, a hodnoty pravděpodobně překročí [0..1] rozsah.

Často se používají následující inicializace:

 * Rovnoměrné rozdělení -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** zaručuje, že u vstupů s nulovým průměrem a směrodatnou odchylkou 1 zůstane stejný průměr/i směrodatná odchylka
 * **N(0,&radic;2/(n_in+n_out))** -- takzvaná inicializace **Xavier** (`glorot`), která pomáhá udržet signály v rozsahu při dopředném i zpětném šíření

## Dávková normalizace

I při správné inicializaci vah mohou být váhy během trénování libovolně velké nebo malé a způsobit, že signály opustí správný rozsah. Signály můžeme vrátit zpět pomocí jedné z technik **normalizace** . Existuje jich několik (normalizace vah a normalizace vrstev), ale nejčastěji se používá dávková normalizace.

Principem **dávkové normalizace** je zohlednit všechny hodnoty v rámci minibatch a normalizovat je (tedy odečíst průměr a vydělit směrodatnou odchylkou) vypočtenou z těchto hodnot. Je implementována jako vrstva sítě, která normalizaci provádí po aplikaci vah, ale před aktivační funkcí. Výsledkem bývá vyšší konečná přesnost a rychlejší trénování.

Zde je [původní článek](https://arxiv.org/pdf/1502.03167.pdf) o dávkové normalizaci, [vysvětlení na Wikipedii](https://en.wikipedia.org/wiki/Batch_normalization)a také [dobrý úvodní příspěvek na blogu](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (a jeden [v ruštině](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** je zajímavá technika, která během trénování náhodně vyřazuje určité procento neuronů. Je implementována také jako vrstva s jedním parametrem (procentem neuronů, které se mají vyřadit, obvykle 10–50 %), a během trénování vynuluje náhodné prvky vstupního vektoru, než jej předá další vrstvě.

Ačkoli to může znít jako zvláštní nápad, účinek dropout na trénování klasifikátoru číslic MNIST můžete vidět v [`Dropout.ipynb`](Dropout.ipynb) notebooku. Urychluje trénování a umožňuje dosáhnout vyšší přesnosti při menším počtu epoch.

Tento účinek lze vysvětlit několika způsoby:

 * Lze jej považovat za náhodný rušivý faktor modelu, který pomáhá optimalizaci uniknout z lokálního minima
 * Lze jej považovat za *implicitní průměrování modelů*, protože během dropout trénujeme mírně odlišný model

> *Někteří lidé říkají, že když se opilý člověk snaží něco naučit, druhý den ráno si to zapamatuje lépe než střízlivý člověk, protože mozek s některými nefunkčními neurony se lépe přizpůsobí pochopení významu. Sami jsme nezkoušeli, zda je to pravda, nebo ne*

## Předcházení přeučení

Jedním z velmi důležitých aspektů hlubokého učení je umět předcházet [přeučení](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). I když může být lákavé použít velmi výkonný model neuronové sítě, vždy bychom měli vyvažovat počet parametrů modelu počtem trénovacích vzorků.

> Ujistěte se, že rozumíte pojmu [přeučení](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) který jsme už dříve představili!

Přeučení lze předcházet několika způsoby:

 * Předčasné zastavení -- průběžně sledujte chybu na validační množině a zastavte trénování, když se validační chyba začne zvyšovat.
 * Explicitní útlum vah / Regularizace -- přidání další penalizace do ztrátové funkce za vysoké absolutní hodnoty vah, která modelu brání v dosahování velmi nestabilních výsledků
 * Průměrování modelů -- natrénování několika modelů a následné zprůměrování výsledků. Pomáhá to minimalizovat rozptyl.
 * Dropout (Implicitní průměrování modelů)

## Optimalizátory / Trénovací algoritmy

Dalším důležitým aspektem trénování je zvolit vhodný trénovací algoritmus. Klasický **gradientní sestup** je rozumnou volbou, někdy však může být příliš pomalý nebo vést k jiným problémům.

V hlubokém učení používáme **stochastický gradientní sestup** (SGD), což je gradientní sestup aplikovaný na minibatche náhodně vybrané z trénovací množiny. Váhy se upravují podle tohoto vzorce:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Hybná síla

Při použití **SGD s hybnou silou**, zachováváme část gradientu z předchozích kroků. Je to podobné, jako když se někam pohybujeme setrvačností a dostaneme ránu z jiného směru: naše trajektorie se okamžitě nezmění, ale zachová si část původního pohybu. Zde zavedeme další vektor v, který představuje *rychlost*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Parametr &gamma; udává, do jaké míry zohledňujeme setrvačnost: &gamma;=0 odpovídá klasickému SGD; &gamma;=1 představuje čistou pohybovou rovnici.

### Adam, Adagrad atd.

Protože v každé vrstvě násobíme signály nějakou maticí W<sub>i</sub>, v závislosti na ||W<sub>i</sub>||, může se gradient buď zmenšovat a blížit k 0, nebo neomezeně růst. To je podstatou problému explodujících a/mizejících gradientů.

Jedním z řešení tohoto problému je v rovnici použít pouze směr gradientu a ignorovat jeho absolutní velikost, tedy

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), kde ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Tento algoritmus se nazývá **Adagrad**. Další algoritmy, které používají stejnou myšlenku: **RMSProp**, **Adam**

> **Adam** je považován za velmi efektivní algoritmus pro mnoho aplikací, takže pokud si nejste jisti, který použít, zvolte Adam.

### Ořezávání gradientu

Ořezávání gradientu rozšiřuje výše uvedenou myšlenku. Když platí ||&nabla;&lagran;|| &le; &theta;, při optimalizaci vah použijeme původní gradient, a když ||&nabla;&lagran;|| > &theta; – vydělíme gradient jeho normou. Zde &theta; je parametr; ve většině případů můžeme zvolit &theta;=1 nebo &theta;=10.

### Útlum rychlosti učení

Úspěšnost trénování často závisí na parametru rychlosti učení &eta;. Je logické předpokládat, že vyšší hodnoty &eta; vedou k rychlejšímu trénování, což obvykle chceme na začátku trénování, zatímco nižší hodnota &eta; nám umožní síť doladit. Ve většině případů tedy chceme hodnotu &eta; během trénování snižovat.

Lze to provést násobením &eta; nějakým číslem (například 0.98) po každé epoše trénování nebo použitím složitějšího **plánu rychlosti učení**.

## Různé architektury sítí

Výběr správné architektury sítě pro váš problém může být složitý. Obvykle bychom zvolili architekturu, u níž se ověřilo, že funguje pro konkrétní úlohu (nebo podobnou úlohu). Zde je [dobrý přehled](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) architektur neuronových sítí pro počítačové vidění.

> Je důležité vybrat architekturu, která bude dostatečně výkonná pro počet trénovacích vzorků, které máme. Výběr příliš výkonného modelu může vést k [přeučení](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Další dobrou možností je použít architekturu, která se automaticky přizpůsobí požadované složitosti. Do jisté míry se tak chovají architektury **ResNet** a **Inception** , které se samy přizpůsobují. [Více o architekturách pro počítačové vidění](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->