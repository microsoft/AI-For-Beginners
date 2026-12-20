# Introduktion till neurala nätverk: perceptron

## [Quiz inför lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Ett av de första försöken att implementera något som liknade ett modernt neuralt nätverk gjordes av Frank Rosenblatt vid Cornell Aeronautical Laboratory 1957. Det var en hårdvaruimplementation som kallades ”Mark-1”, utformad för att känna igen enkla geometriska figurer, såsom trianglar, kvadrater och cirklar.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/sv/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/sv/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Bilder [från Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

En indatabild representerades av en fotocellsuppsättning på 20x20, så det neurala nätverket hade 400 indata och en binär utdata. Ett enkelt nätverk innehöll en neuron, även kallad en **tröskellogikenhet**. Vikterna i det neurala nätverket fungerade som potentiometrar som krävde manuell justering under träningsfasen.

> ✅ En potentiometer är en enhet som gör det möjligt för användaren att justera motståndet i en krets.

> The New York Times skrev om perceptronen vid den tiden: *embryot till en elektronisk dator som [the Navy] förväntas kunna gå, tala, se, skriva, reproducera sig själv och vara medveten om sin existens.*

## Perceptronmodell

Anta att vi har N egenskaper i vår modell. I så fall skulle indatavektorn vara en vektor av storlek N. En perceptron är en **binärklassificerings** modell, dvs. den kan skilja mellan två klasser av indata. Vi antar att utdata från vår perceptron för varje indatavektor x är antingen +1 eller -1, beroende på klassen. Utdata beräknas med formeln:

y(x) = f(w<sup>T</sup>x)

där f är en stegaktiveringsfunktion

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/sv/activation-func.b4924007c7ce7764.webp"/>

## Träning av perceptronen

För att träna en perceptron måste vi hitta en viktvektor w som klassificerar de flesta värden korrekt, dvs. ger det minsta **felet**. Detta fel E definieras av **perceptronkriteriet** på följande sätt:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

där:

* summan beräknas för de träningsdatapunkter i som klassificeras fel
* x<sub>i</sub> är indata, och t<sub>i</sub> är antingen -1 eller +1 för negativa respektive positiva exempel.

Detta kriterium betraktas som en funktion av vikterna w, och vi behöver minimera det. Ofta används en metod som kallas **gradientnedstigning** där vi börjar med några initiala vikter w<sup>(0)</sup>, och sedan uppdaterar vikterna vid varje steg enligt formeln:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Här &eta; är den så kallade **inlärningshastigheten**, och &nabla;E(w) betecknar **gradienten** för E. När vi har beräknat gradienten får vi

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmen i Python ser ut så här:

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

## Sammanfattning

I den här lektionen har du lärt dig om en perceptron, som är en binärklassificeringsmodell, och hur man tränar den med hjälp av en viktvektor.

## 🚀 Utmaning

Om du vill prova att bygga din egen perceptron kan du testa [referensen för komponenten Two-Class Averaged Perceptron](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) i [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Repetition och självstudier

Om du vill se hur vi kan använda perceptronen för att lösa ett enkelt problem såväl som problem från verkligheten, och fortsätta lära dig, gå till [Perceptron](Perceptron.ipynb) anteckningsboken.

Här är en intressant [artikel om perceptroner](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) också.

## [Uppgift](lab/README.md)

I den här lektionen har vi implementerat en perceptron för en binärklassificeringsuppgift och använt den för att skilja mellan två handskrivna siffror. I den här laborationen ska du lösa hela problemet med sifferklassificering, dvs. avgöra vilken siffra som sannolikast motsvarar en given bild.

* [Instruktioner](lab/README.md)
* [Anteckningsbok](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->