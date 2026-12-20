# Introduktion til neurale netværk: Perceptron

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Et af de første forsøg på at implementere noget, der lignede et moderne neuralt netværk, blev gjort af Frank Rosenblatt fra Cornell Aeronautical Laboratory i 1957. Det var en hardwareimplementering kaldet "Mark-1", der var designet til at genkende primitive geometriske figurer såsom trekanter, firkanter og cirkler.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/da/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/da/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Billeder [fra Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

Et inputbillede blev repræsenteret af et array med 20 x 20 fotoceller, så det neurale netværk havde 400 input og ét binært output. Et simpelt netværk indeholdt én neuron, også kaldet en **tærskellogikenhed**. Vægtene i det neurale netværk fungerede som potentiometre, der skulle justeres manuelt under træningsfasen.

> ✅ Et potentiometer er en enhed, der gør det muligt for brugeren at justere et kredsløbs modstand.

> The New York Times skrev dengang om perceptronen: *embryoet til en elektronisk computer, som [the Navy] forventer vil kunne gå, tale, se, skrive, reproducere sig selv og være bevidst om sin egen eksistens.*

## Perceptronmodellen

Antag, at vi har N features i vores model. I så fald vil inputvektoren være en vektor af størrelse N. En perceptron er en **binær** klassifikationsmodel, dvs. den kan skelne mellem to klasser af inputdata. Vi antager, at outputtet for hver inputvektor x enten er +1 eller -1, afhængigt af klassen. Outputtet beregnes med formlen:

y(x) = f(w<sup>T</sup>x)

hvor f er en trinformet aktiveringsfunktion

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/da/activation-func.b4924007c7ce7764.webp"/>

## Træning af perceptronen

For at træne en perceptron skal vi finde en vægtvektor w, der klassificerer de fleste værdier korrekt, dvs. giver den mindste **fejl**. Denne fejl E er defineret af **perceptronkriteriet** på følgende måde:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

hvor:

* summen beregnes over de træningsdatapunkter i, der klassificeres forkert
* x<sub>i</sub> er inputdataene, og t<sub>i</sub> er enten -1 eller +1 for henholdsvis negative og positive eksempler.

Dette kriterium betragtes som en funktion af vægtene w, og vi skal minimere det. Ofte bruges en metode kaldet **gradientnedstigning** bruges, hvor vi starter med nogle indledende vægte w<sup>(0)</sup>, hvorefter vi ved hvert trin opdaterer vægtene efter formlen:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Her &eta; er den såkaldte **indlæringsrate**, og &nabla;E(w) betegner **gradienten** af E. Når vi har beregnet gradienten, får vi

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmen i Python ser sådan ud:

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

## Konklusion

I denne lektion har du lært om en perceptron, som er en binær klassifikationsmodel, og hvordan den trænes ved hjælp af en vægtvektor.

## 🚀 Udfordring

Hvis du vil prøve at bygge din egen perceptron, kan du prøve [komponentreferencen for Two-Class Averaged Perceptron](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) i [Azure ML-designeren](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Gennemgang og selvstudium

Hvis du vil se, hvordan vi kan bruge perceptronen til at løse et prøveproblem såvel som problemer fra virkeligheden, og fortsætte med at lære, skal du gå til [Perceptron](Perceptron.ipynb) notesbogen.

Her er en interessant [artikel om perceptroner](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) også.

## [Opgave](lab/README.md)

I denne lektion har vi implementeret en perceptron til en binær klassifikationsopgave og brugt den til at skelne mellem to håndskrevne cifre. I denne øvelse skal du løse hele problemet med cifferklassifikation, dvs. bestemme, hvilket ciffer der mest sandsynligt svarer til et givet billede.

* [Instruktioner](lab/README.md)
* [Notesbog](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->