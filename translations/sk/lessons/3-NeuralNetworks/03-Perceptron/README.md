# Úvod do neurónových sietí: perceptrón

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Jeden z prvých pokusov o implementáciu niečoho podobného modernej neurónovej sieti uskutočnil Frank Rosenblatt z Cornell Aeronautical Laboratory v roku 1957. Išlo o hardvérovú implementáciu s názvom „Mark-1“, navrhnutú na rozpoznávanie jednoduchých geometrických útvarov, ako sú trojuholníky, štvorce a kruhy.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/sk/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/sk/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Obrázky [z Wikipédie](https://en.wikipedia.org/wiki/Perceptron)

Vstupný obrázok predstavovalo pole 20 × 20 fotobuniek, takže neurónová sieť mala 400 vstupov a jeden binárny výstup. Jednoduchá sieť obsahovala jeden neurón, nazývaný aj **prahová logická jednotka**. Váhy neurónovej siete fungovali ako potenciometre, ktoré bolo potrebné počas fázy trénovania nastavovať manuálne.

> ✅ Potenciometer je zariadenie, ktoré používateľovi umožňuje nastavovať odpor obvodu.

> The New York Times v tom čase napísal o perceptróne: *zárodok elektronického počítača, od ktorého sa [the Navy] očakáva, že bude schopný chodiť, rozprávať, vidieť, písať, rozmnožovať sa a uvedomovať si svoju existenciu.*

## Model perceptrónu

Predpokladajme, že náš model má N príznakov; vstupný vektor by v takom prípade mal veľkosť N. Perceptrón je model **binárnej klasifikácie** , t. j. dokáže rozlišovať medzi dvoma triedami vstupných údajov. Budeme predpokladať, že výstup perceptrónu bude pre každý vstupný vektor x buď +1, alebo -1, v závislosti od triedy. Výstup vypočítame podľa vzorca:

y(x) = f(w<sup>T</sup>x)

kde f je skoková aktivačná funkcia

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/sk/activation-func.b4924007c7ce7764.webp"/>

## Trénovanie perceptrónu

Pri trénovaní perceptrónu potrebujeme nájsť vektor váh w, ktorý správne klasifikuje čo najviac hodnôt, t. j. vedie k najmenšej **chybe**. Táto chyba E je definovaná podľa **perceptrónového kritéria** nasledujúcim spôsobom:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

kde:

* súčet sa počíta z tých trénovacích dátových bodov i, ktoré vedú k nesprávnej klasifikácii
* x<sub>i</sub> sú vstupné údaje a t<sub>i</sub> je buď -1, alebo +1 pre záporné, respektíve kladné príklady.

Toto kritérium považujeme za funkciu váh w a potrebujeme ho minimalizovať. Často sa používa metóda nazývaná **gradientový zostup** ; začneme s počiatočnými váhami w<sup>(0)</sup>, a potom pri každom kroku aktualizujeme váhy podľa vzorca:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Tu &eta; je takzvaná **rýchlosť učenia**, a &nabla;E(w) označuje **gradient** funkcie E. Po výpočte gradientu dostaneme

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmus v jazyku Python vyzerá takto:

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

## Záver

V tejto lekcii ste sa dozvedeli o perceptróne, modeli binárnej klasifikácie, a o tom, ako ho trénovať pomocou vektora váh.

## 🚀 Výzva

Ak si chcete skúsiť vytvoriť vlastný perceptrón, pozrite si referenciu komponentu [Two-Class Averaged Perceptron](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) v nástroji [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Opakovanie a samoštúdium

Ak chcete zistiť, ako môžeme pomocou perceptrónu riešiť jednoduchý aj reálny problém, a pokračovať v učení, prejdite na [perceptrónový](Perceptron.ipynb) notebook.

Tu je zaujímavý [článok o perceptrónoch](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) .

## [Zadanie](lab/README.md)

V tejto lekcii sme implementovali perceptrón na úlohu binárnej klasifikácie a použili sme ho na rozlišovanie dvoch ručne písaných číslic. V tomto laboratórnom cvičení máte vyriešiť problém klasifikácie číslic v plnom rozsahu, t. j. určiť, ktorej číslici daný obrázok najpravdepodobnejšie zodpovedá.

* [Pokyny](lab/README.md)
* [Notebook](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->