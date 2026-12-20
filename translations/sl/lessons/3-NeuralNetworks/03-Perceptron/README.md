# Uvod v nevronske mreže: perceptron

## [Preverjanje znanja pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Eden prvih poskusov izdelave nečesa, podobnega sodobni nevronski mreži, je leta 1957 izvedel Frank Rosenblatt iz letalskega laboratorija Cornell. Šlo je za strojno izvedbo z imenom »Mark-1«, zasnovano za prepoznavanje preprostih geometrijskih likov, kot so trikotniki, kvadrati in krogi.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/sl/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/sl/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Slike [iz Wikipedije](https://en.wikipedia.org/wiki/Perceptron)

Vhodno sliko je predstavljal niz 20 × 20 fotočlenov, zato je imela nevronska mreža 400 vhodov in en binarni izhod. Preprosto omrežje je vsebovalo en nevron, imenovan tudi **pragovna logična enota**. Uteži nevronske mreže so delovale kot potenciometri, ki jih je bilo treba med fazo učenja nastavljati ročno.

> ✅ Potenciometer je naprava, s katero lahko uporabnik nastavlja upor vezja.

> The New York Times je takrat o perceptronu zapisal: *zarodek elektronskega računalnika, ki [the Navy] naj bi bil sposoben hoditi, govoriti, videti, pisati, se razmnoževati in se zavedati svojega obstoja.*

## Model perceptrona

Predpostavimo, da imamo v modelu N značilk; v tem primeru je vhodni vektor vektor velikosti N. Perceptron je **binarni klasifikacijski** model, tj. razlikuje lahko med dvema razredoma vhodnih podatkov. Predpostavili bomo, da bo za vsak vhodni vektor x izhod našega perceptrona bodisi +1 bodisi -1, odvisno od razreda. Izhod bomo izračunali po formuli:

y(x) = f(w<sup>T</sup>x)

kjer je f stopničasta aktivacijska funkcija

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/sl/activation-func.b4924007c7ce7764.webp"/>

## Učenje perceptrona

Za učenje perceptrona moramo poiskati vektor uteži w, ki pravilno razvrsti čim več vrednosti, tj. doseže najmanjšo **napako**. Ta napaka E je določena s **perceptronskim kriterijem** na naslednji način:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

kjer:

* vsota se izračuna za tiste učne podatkovne točke i, ki so napačno razvrščene
* x<sub>i</sub> je vhodni podatek, t<sub>i</sub> pa je za negativne oziroma pozitivne primere enak -1 oziroma +1.

To merilo obravnavamo kot funkcijo uteži w in ga moramo minimizirati. Pogosto se uporablja metoda, imenovana **gradientni spust** pri kateri začnemo z začetnimi utežmi w<sup>(0)</sup>, nato pa v vsakem koraku uteži posodobimo po formuli:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Tukaj &eta; je tako imenovana **stopnja učenja**, in &nabla;E(w) označuje **gradient** funkcije E. Ko izračunamo gradient, dobimo

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritem v Pythonu je videti takole:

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

## Zaključek

V tej lekciji ste spoznali perceptron, model za binarno klasifikacijo, in se naučili, kako ga učiti z uporabo vektorja uteži.

## 🚀 Izziv

Če želite poskusiti izdelati svoj perceptron, preizkusite referenco komponente [Two-Class Averaged Perceptron](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) v okolju [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Preverjanje znanja po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Ponovitev in samostojno učenje

Če želite videti, kako lahko perceptron uporabimo za reševanje preprostega in tudi resničnega problema ter nadaljevati učenje, obiščite [Perceptron](Perceptron.ipynb) zvezek.

Tukaj je zanimiv [članek o perceptronih](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) prav tako.

## [Naloga](lab/README.md)

V tej lekciji smo implementirali perceptron za nalogo binarne klasifikacije in ga uporabili za razlikovanje med dvema ročno napisanima števkama. V tej laboratorijski vaji morate v celoti rešiti problem razvrščanja števk, tj. določiti, katera števka najverjetneje ustreza dani sliki.

* [Navodila](lab/README.md)
* [Zvezek](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->