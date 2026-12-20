# Inleiding tot neurale netwerken: perceptron

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Een van de eerste pogingen om iets te implementeren dat vergelijkbaar is met een modern neuraal netwerk, werd in 1957 gedaan door Frank Rosenblatt van het Cornell Aeronautical Laboratory. Het was een hardware-implementatie genaamd "Mark-1", ontworpen om eenvoudige geometrische figuren, zoals driehoeken, vierkanten en cirkels, te herkennen.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/nl/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/nl/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Afbeeldingen [van Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

Een invoerafbeelding werd weergegeven door een fotocellenarray van 20x20, waardoor het neurale netwerk 400 invoerwaarden en één binaire uitvoer had. Een eenvoudig netwerk bevatte één neuron, ook wel een **drempellogica-eenheid**. De gewichten van het neurale netwerk werkten als potentiometers die tijdens de trainingsfase handmatig moesten worden afgesteld.

> ✅ Een potentiometer is een apparaat waarmee de gebruiker de weerstand van een circuit kan aanpassen.

> The New York Times schreef destijds over de perceptron: *het embryo van een elektronische computer die [the Navy] naar verwachting kan lopen, praten, zien, schrijven, zichzelf reproduceren en zich bewust zijn van zijn eigen bestaan.*

## Perceptronmodel

Stel dat ons model N kenmerken heeft; in dat geval is de invoervector een vector met grootte N. Een perceptron is een **binaire classificatie** model, d.w.z. het kan onderscheid maken tussen twee klassen invoergegevens. We gaan ervan uit dat de uitvoer van onze perceptron voor elke invoervector x, afhankelijk van de klasse, +1 of -1 is. De uitvoer wordt berekend met de formule:

y(x) = f(w<sup>T</sup>x)

waarbij f een stapactivatiefunctie is

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/nl/activation-func.b4924007c7ce7764.webp"/>

## De perceptron trainen

Om een perceptron te trainen, moeten we een gewichtsvector w vinden die de meeste waarden correct classificeert, d.w.z. resulteert in de kleinst mogelijke **fout**. Deze fout E wordt gedefinieerd door het **perceptroncriterium** als volgt:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

waarbij:

* de som wordt genomen over de trainingsgegevenspunten i die tot een onjuiste classificatie leiden
* x<sub>i</sub> is de invoerdata en t<sub>i</sub> is -1 of +1 voor respectievelijk negatieve en positieve voorbeelden.

Dit criterium wordt beschouwd als een functie van de gewichten w en moet worden geminimaliseerd. Vaak wordt een methode genaamd **gradiëntafdaling** gebruikt, waarbij we beginnen met enkele beginwaarden voor de gewichten w<sup>(0)</sup>, en vervolgens de gewichten bij elke stap bijwerken volgens de formule:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Hierbij geldt: &eta; is de zogenaamde **leersnelheid**, en &nabla;E(w) staat voor de **gradiënt** van E. Nadat we de gradiënt hebben berekend, krijgen we

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Het algoritme in Python ziet er als volgt uit:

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

## Conclusie

In deze les heb je kennisgemaakt met een perceptron, een model voor binaire classificatie, en geleerd hoe je het kunt trainen met behulp van een gewichtsvector.

## 🚀 Uitdaging

Als je zelf een perceptron wilt bouwen, bekijk dan de [referentie voor het onderdeel Two-Class Averaged Perceptron](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) in [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Herhaling en zelfstudie

Als je wilt zien hoe we een perceptron kunnen gebruiken om zowel een eenvoudig als een realistisch probleem op te lossen, en verder wilt leren, ga dan naar het [Perceptron](Perceptron.ipynb) notebook.

Hier is een interessant [artikel over perceptrons](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) ook.

## [Opdracht](lab/README.md)

In deze les hebben we een perceptron geïmplementeerd voor een binaire classificatietaak en gebruikt om twee handgeschreven cijfers van elkaar te onderscheiden. In dit practicum wordt je gevraagd het probleem van cijferherkenning volledig op te lossen, d.w.z. te bepalen welk cijfer waarschijnlijk bij een gegeven afbeelding hoort.

* [Instructies](lab/README.md)
* [Notebook](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->