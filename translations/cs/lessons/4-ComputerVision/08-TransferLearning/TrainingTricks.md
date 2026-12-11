# Triky při trénování hlubokých neuronových sítí

S tím, jak se neuronové sítě prohlubují, je jejich trénování stále náročnější. Jedním z hlavních problémů jsou takzvané [mizející gradienty](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) nebo [explodující gradienty](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Tento příspěvek](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) tyto problémy dobře představuje.

Trénování hlubokých sítí lze zefektivnit pomocí několika technik.

## Udržování hodnot v rozumném rozmezí

Abychom numerické výpočty učinili stabilnějšími, chceme zajistit, aby všechny hodnoty v naší neuronové síti byly v rozumném měřítku, obvykle [-1..1] nebo [0..1]. Nejde o příliš přísný požadavek, ale při výpočtech s plovoucí desetinnou čárkou nelze přesně pracovat současně s hodnotami různých řádů. Pokud například sečteme 10<sup>-10</sup> a 10<sup>10</sup>, pravděpodobně dostaneme 10<sup>10</sup>, protože menší hodnota se „převede“ na stejný řád jako větší, a dojde tak ke ztrátě mantisy.

Většina aktivačních funkcí má nelineární části kolem hodnoty [-1..1], a proto dává smysl škálovat všechna vstupní data do rozmezí [-1..1] nebo [0..1] .

## Počáteční inicializace vah

V ideálním případě chceme, aby hodnoty zůstaly ve stejném rozmezí i po průchodu vrstvami sítě. Proto je důležité inicializovat váhy tak, aby se zachovalo rozdělení hodnot.

Normální rozdělení **N(0,1)** není dobrý nápad, protože pokud máme *n* vstupů, směrodatná odchylka výstupu bude *&radic;n*, a hodnoty pravděpodobně opustí rozmezí [0..1] .

Často se používají následující inicializace:

 * Rovnoměrné rozdělení -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** zaručuje, že pro vstupy se střední hodnotou 0 a směrodatnou odchylkou 1 zůstane stejná střední hodnota/i směrodatná odchylka
 * **N(0,&radic;2/(n_in+n_out))** -- takzvaná **Xavierova inicializace** (`glorot`), která pomáhá udržet signály v rozmezí při dopředném i zpětném šíření

## Dávková normalizace

I při správné inicializaci vah mohou váhy během trénování nabývat libovolně velkých či malých hodnot a dostávat signály mimo správné rozmezí. Signály můžeme vrátit do správného rozmezí pomocí jedné z **normalizačních** technik. Ačkoli jich existuje několik (normalizace vah, normalizace vrstev), nejčastěji se používá dávková normalizace.

Principem **dávkové normalizace** je zohlednit všechny hodnoty v rámci minidávky a provést normalizaci (tedy odečíst střední hodnotu a vydělit směrodatnou odchylkou) vypočtenými z těchto hodnot. Je implementována jako vrstva sítě, která normalizaci provede po aplikaci vah, ale před aktivační funkcí. Výsledkem může být vyšší konečná přesnost a rychlejší trénování.

Zde je [původní článek](https://arxiv.org/pdf/1502.03167.pdf) o dávkové normalizaci, [vysvětlení na Wikipedii](https://en.wikipedia.org/wiki/Batch_normalization)a [dobrý úvodní příspěvek na blogu](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (a jeho verze [v ruštině](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** je zajímavá technika, která během trénování náhodně vyřazuje určité procento neuronů. Implementuje se také jako vrstva s jedním parametrem (procentem neuronů, které se mají vyřadit; obvykle jde o 10–50 %), a během trénování nastavuje náhodné prvky vstupního vektoru na nulu, než jej předá další vrstvě.

Ačkoli to může znít jako zvláštní nápad, účinek dropout na trénování klasifikátoru číslic MNIST můžete vidět v [`Dropout.ipynb`](Dropout.ipynb) notebooku. Urychluje trénování a umožňuje dosáhnout vyšší přesnosti při menším počtu epoch.

Tento účinek lze vysvětlit několika způsoby:

 * Lze jej považovat za náhodný otřes modelu, který pomáhá optimalizaci uniknout z lokálního minima
 * Lze jej považovat za *implicitní průměrování modelů*, protože při dropout trénujeme mírně odlišný model

> *Někteří lidé říkají, že když se opilý člověk snaží něco naučit, druhý den ráno si to zapamatuje lépe než střízlivý člověk, protože mozek s některými nefunkčními neurony se lépe přizpůsobí a pochopí smysl. Sami jsme neověřovali, zda je to pravda, nebo ne*

## Jak předcházet přeučení

Jedním z velmi důležitých aspektů hlubokého učení je umět předcházet [přeučení](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Ačkoli může být lákavé použít velmi výkonný model neuronové sítě, měli bychom vždy vyvažovat počet parametrů modelu počtem trénovacích vzorků.

> Ujistěte se, že rozumíte pojmu [přeučení](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) který jsme představili dříve!

Přeučení lze předcházet několika způsoby:

 * Předčasné zastavení -- průběžně sledovat chybu na validační množině a zastavit trénování, jakmile se validační chyba začne zvyšovat.
 * Explicitní útlum vah / Regularizace -- přidání dodatečné penalizace do ztrátové funkce za vysoké absolutní hodnoty vah, která brání tomu, aby model dosahoval velmi nestabilních výsledků
 * Průměrování modelů -- trénování několika modelů a následné zprůměrování výsledků. Pomáhá to minimalizovat rozptyl.
 * Dropout (Implicitní průměrování modelů)

## Optimalizátory / Trénovací algoritmy

Dalším důležitým aspektem trénování je zvolit dobrý trénovací algoritmus. Ačkoli klasický **gradientní sestup** je rozumnou volbou, někdy může být příliš pomalý nebo vést k dalším problémům.

V hlubokém učení používáme **stochastický gradientní sestup** (SGD), což je gradientní sestup aplikovaný na minidávky náhodně vybrané z trénovací množiny. Váhy se upravují podle tohoto vzorce:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Hybná síla

Při **SGD s hybnou silou**, uchováváme část gradientu z předchozích kroků. Je to podobné situaci, kdy se pohybujeme setrvačností a dostaneme ránu z jiného směru: naše trajektorie se nezmění okamžitě, ale zachová si část původního pohybu. Zavádíme zde další vektor v, který představuje *rychlost*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Zde parametr &gamma; určuje, do jaké míry zohledňujeme setrvačnost: &gamma;=0 odpovídá klasickému SGD; &gamma;=1 je rovnicí čistého pohybu.

### Adam, Adagrad atd.

Protože v každé vrstvě násobíme signály nějakou maticí W<sub>i</sub>, v závislosti na ||W<sub>i</sub>||může gradient buď klesat a blížit se k 0, nebo růst nade všechny meze. To je podstatou problému explodujících/a mizejících gradientů.

Jedním z řešení tohoto problému je v rovnici používat pouze směr gradientu a ignorovat jeho absolutní hodnotu, tedy

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), kde ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Tento algoritmus se nazývá **Adagrad**. Další algoritmy, které používají stejnou myšlenku: **RMSProp**, **Adam**

> **Adam** je považován za velmi účinný algoritmus pro mnoho aplikací, takže pokud si nejste jisti, který použít, použijte Adam.

### Ořezávání gradientu

Ořezávání gradientu rozšiřuje výše uvedenou myšlenku. Když platí ||&nabla;&lagran;|| &le; &theta;, použijeme při optimalizaci vah původní gradient, a když platí ||&nabla;&lagran;|| > &theta; - gradient vydělíme jeho normou. Zde &theta; je parametr; ve většině případů můžeme zvolit &theta;=1 nebo &theta;=10.

### Rozvrh snižování rychlosti učení

Úspěch trénování často závisí na parametru rychlosti učení &eta;. Je logické předpokládat, že vyšší hodnoty &eta; vedou k rychlejšímu trénování, což obvykle chceme na začátku trénování, zatímco nižší hodnota &eta; nám umožní síť doladit. Proto ve většině případů chceme během trénování hodnotu &eta; snižovat.

Toho lze dosáhnout násobením hodnoty &eta; nějakým číslem (například 0.98) po každé epoše trénování nebo použitím složitějšího **rozvrhu rychlosti učení**.

## Různé architektury neuronových sítí

Výběr správné architektury sítě pro váš problém může být složitý. Obvykle bychom zvolili architekturu, u níž se osvědčilo, že funguje pro naši konkrétní úlohu (nebo podobnou úlohu). Zde je [dobrý přehled](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) architektur neuronových sítí pro počítačové vidění.

> Je důležité vybrat architekturu, která bude dostatečně výkonná vzhledem k počtu trénovacích vzorků, které máme. Výběr příliš výkonného modelu může vést k [přeučení](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Další dobrou možností je použít architekturu, která se automaticky přizpůsobí požadované složitosti. Do jisté míry se **ResNet** architektura a **Inception** přizpůsobují. [Více o architekturách pro počítačové vidění](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->