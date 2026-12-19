# Introducere în rețelele neuronale: Perceptronul

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Una dintre primele încercări de a implementa ceva asemănător unei rețele neuronale moderne a fost făcută de Frank Rosenblatt, de la Cornell Aeronautical Laboratory, în 1957. A fost o implementare hardware numită „Mark-1”, concepută pentru a recunoaște forme geometrice simple, precum triunghiuri, pătrate și cercuri.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/ro/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/ro/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Imagini [din Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

O imagine de intrare era reprezentată de o matrice de fotocelule de 20x20, astfel că rețeaua neuronală avea 400 de intrări și o singură ieșire binară. O rețea simplă conținea un neuron, numit și o **unitate logică cu prag**. Ponderile rețelei neuronale funcționau ca niște potențiometre care necesitau reglare manuală în timpul etapei de antrenare.

> ✅ Un potențiometru este un dispozitiv care permite utilizatorului să regleze rezistența unui circuit.

> The New York Times scria despre perceptron la acea vreme: *embrionul unui computer electronic despre care [the Navy] se așteaptă că va putea să meargă, să vorbească, să vadă, să scrie, să se reproducă și să fie conștient de propria existență.*

## Modelul perceptronului

Să presupunem că avem N caracteristici în modelul nostru, caz în care vectorul de intrare ar fi un vector de dimensiune N. Un perceptron este un **model de clasificare binară** adică poate distinge între două clase de date de intrare. Vom presupune că pentru fiecare vector de intrare x, ieșirea perceptronului nostru va fi fie +1, fie -1, în funcție de clasă. Ieșirea se calculează folosind formula:

y(x) = f(w<sup>T</sup>x)

unde f este o funcție de activare treaptă

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/ro/activation-func.b4924007c7ce7764.webp"/>

## Antrenarea perceptronului

Pentru a antrena un perceptron, trebuie să găsim un vector de ponderi w care să clasifice corect majoritatea valorilor, adică să obțină cea mai mică **eroare**. Această eroare E este definită de **criteriul perceptronului** în felul următor:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

unde:

* suma se calculează pentru acele puncte de date de antrenare i care sunt clasificate greșit
* x<sub>i</sub> reprezintă datele de intrare, iar t<sub>i</sub> este fie -1, fie +1 pentru exemplele negative și, respectiv, pozitive.

Acest criteriu este considerat o funcție de ponderile w și trebuie să-l minimizăm. Adesea, se folosește o metodă numită **coborârea gradientului** în care începem cu niște ponderi inițiale w<sup>(0)</sup>și apoi, la fiecare pas, actualizăm ponderile conform formulei:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Aici &eta; este așa-numita **rată de învățare**, iar &nabla;E(w) reprezintă **gradientul** lui E. După ce calculăm gradientul, obținem

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmul în Python arată astfel:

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

## Concluzie

În această lecție, ați învățat despre perceptron, un model de clasificare binară, și despre cum să-l antrenați folosind un vector de ponderi.

## 🚀 Provocare

Dacă doriți să încercați să vă construiți propriul perceptron, încercați [referința componentei Perceptron cu mediere pentru două clase](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) din [designerul Azure ML](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Recapitulare și studiu individual

Pentru a vedea cum putem folosi perceptronul pentru a rezolva atât o problemă simplă, cât și probleme din viața reală, și pentru a continua să învățați, accesați [Perceptron](Perceptron.ipynb) notebookul.

Iată un [articol interesant despre perceptroni](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) de asemenea.

## [Temă](lab/README.md)

În această lecție, am implementat un perceptron pentru o sarcină de clasificare binară și l-am folosit pentru a distinge între două cifre scrise de mână. În acest laborator, vi se cere să rezolvați complet problema clasificării cifrelor, adică să determinați ce cifră corespunde cel mai probabil unei imagini date.

* [Instrucțiuni](lab/README.md)
* [Notebook](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->