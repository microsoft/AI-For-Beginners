# Úvod do neuronových sítí: perceptron

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Jeden z prvních pokusů o implementaci něčeho podobného moderní neuronové síti uskutečnil Frank Rosenblatt z Cornell Aeronautical Laboratory v roce 1957. Šlo o hardwarovou implementaci nazvanou „Mark-1“, navrženou k rozpoznávání jednoduchých geometrických útvarů, jako jsou trojúhelníky, čtverce a kruhy.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/cs/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/cs/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Obrázky [z Wikipedie](https://en.wikipedia.org/wiki/Perceptron)

Vstupní obraz byl reprezentován soustavou 20×20 fotobuněk, takže neuronová síť měla 400 vstupů a jeden binární výstup. Jednoduchá síť obsahovala jeden neuron, nazývaný také **prahová logická jednotka**. Váhy neuronové sítě fungovaly jako potenciometry, které bylo během trénování nutné nastavovat ručně.

> ✅ Potenciometr je zařízení, které uživateli umožňuje nastavit odpor v obvodu.

> The New York Times tehdy o perceptronu napsal: *zárodek elektronického počítače, který [the Navy] se podle očekávání bude umět pohybovat, mluvit, vidět, psát, reprodukovat, být si vědom své existence.*

## Model perceptronu

Předpokládejme, že náš model má N příznaků; vstupní vektor by tedy měl velikost N. Perceptron je model **binární klasifikace** , tj. dokáže rozlišovat mezi dvěma třídami vstupních dat. Budeme předpokládat, že pro každý vstupní vektor x bude výstupem našeho perceptronu buď +1, nebo -1, podle příslušné třídy. Výstup se vypočítá podle vzorce:

y(x) = f(w<sup>T</sup>x)

kde f je skoková aktivační funkce

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/cs/activation-func.b4924007c7ce7764.webp"/>

## Trénování perceptronu

K natrénování perceptronu potřebujeme najít vektor vah w, který správně klasifikuje co nejvíce hodnot, tj. vede k nejmenší **chybě**. Tato chyba E je definována **kritériem perceptronu** následujícím způsobem:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

kde:

* součet se počítá přes ty trénovací datové body i, které jsou klasifikovány nesprávně
* x<sub>i</sub> jsou vstupní data a t<sub>i</sub> je buď -1, nebo +1 pro záporné, respektive kladné příklady.

Toto kritérium považujeme za funkci vah w a potřebujeme je minimalizovat. Často se používá metoda zvaná **gradientní sestup** , při níž začneme s počátečními vahami w<sup>(0)</sup>a v každém kroku pak váhy aktualizujeme podle vzorce:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Zde &eta; je takzvaná **rychlost učení**, a &nabla;E(w) označuje **gradient** funkce E. Po výpočtu gradientu dostaneme

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmus v Pythonu vypadá takto:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Závěr

V této lekci jste se seznámili s perceptronem, modelem binární klasifikace, a naučili jste se jej trénovat pomocí vektoru vah.

## 🚀 Výzva

Pokud si chcete zkusit vytvořit vlastní perceptron, vyzkoušejte [referenci komponenty Two-Class Averaged Perceptron](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) v [návrháři Azure ML](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Opakování a samostudium

Chcete-li zjistit, jak můžeme perceptron použít k řešení jednoduchých i reálných problémů a pokračovat v učení, přejděte na [Perceptron](Perceptron.ipynb) sešit.

Zde je zajímavý [článek o perceptronech](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) také.

## [Zadání](lab/README.md)

V této lekci jsme implementovali perceptron pro úlohu binární klasifikace a použili jsme jej k rozlišení dvou ručně psaných číslic. V tomto cvičení máte vyřešit celý problém klasifikace číslic, tedy určit, která číslice nejspíš odpovídá danému obrázku.

* [Pokyny](lab/README.md)
* [Sešit](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->