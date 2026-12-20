# Introduksjon til nevrale nettverk: Perseptron

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Et av de første forsøkene på å implementere noe som ligner et moderne nevralt nettverk, ble gjort av Frank Rosenblatt ved Cornell Aeronautical Laboratory i 1957. Det var en maskinvareimplementasjon kalt «Mark-1», utviklet for å gjenkjenne enkle geometriske figurer, som trekanter, kvadrater og sirkler.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/no/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/no/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Bilder [fra Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

Et inngangsbilde ble representert av et fotocellearray på 20x20, slik at det nevrale nettverket hadde 400 innganger og én binær utgang. Et enkelt nettverk inneholdt én nevron, også kalt en **terskellogikkenhet**. Vektene i det nevrale nettverket fungerte som potensiometre som måtte justeres manuelt under treningsfasen.

> ✅ Et potensiometer er en enhet som lar brukeren justere motstanden i en krets.

> The New York Times skrev om perseptronen på den tiden: *fosteret til en elektronisk datamaskin som [the Navy] forventes å kunne gå, snakke, se, skrive, reprodusere seg selv og være bevisst på sin egen eksistens.*

## Perseptronmodellen

Anta at vi har N egenskaper i modellen vår. Da vil inngangsvektoren være en vektor med størrelse N. En perseptron er en **binær klassifiserings** modell, det vil si at den kan skille mellom to klasser av inndata. Vi antar at utdataene fra perseptronen for hver inngangsvektor x enten vil være +1 eller -1, avhengig av klassen. Utdataene beregnes ved hjelp av formelen:

y(x) = f(w<sup>T</sup>x)

der f er en trinnaktiveringsfunksjon

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/no/activation-func.b4924007c7ce7764.webp"/>

## Trening av perseptronen

For å trene en perseptron må vi finne en vektor med vekter w som klassifiserer de fleste verdiene riktig, det vil si gir minst mulig **feil**. Denne feilen E defineres av **perseptronkriteriet** på følgende måte:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

der:

* summen tas over treningsdatapunktene i som klassifiseres feil
* x<sub>i</sub> er inndataene, og t<sub>i</sub> er enten -1 eller +1 for henholdsvis negative og positive eksempler.

Dette kriteriet betraktes som en funksjon av vektene w, og vi må minimere det. Ofte brukes en metode kalt **gradientnedstigning** , der vi starter med noen startvekter w<sup>(0)</sup>, og deretter oppdaterer vi vektene ved hvert trinn i henhold til formelen:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Her &eta; er den såkalte **læringsraten**, og &nabla;E(w) betegner **gradienten** til E. Når vi har beregnet gradienten, ender vi opp med

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmen i Python ser slik ut:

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

## Konklusjon

I denne leksjonen lærte du om en perseptron, som er en binær klassifiseringsmodell, og hvordan du trener den ved hjelp av en vektor med vekter.

## 🚀 Utfordring

Hvis du vil prøve å bygge din egen perseptron, kan du prøve [komponentreferansen for Two-Class Averaged Perceptron](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) i [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Repetisjon og selvstudium

Hvis du vil se hvordan vi kan bruke en perseptron til å løse et eksempelproblem så vel som problemer fra virkeligheten, og fortsette læringen, kan du gå til [Perseptron](Perceptron.ipynb) notatboken.

Her er en interessant [artikkel om perseptroner](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) også.

## [Oppgave](lab/README.md)

I denne leksjonen har vi implementert en perseptron for en binær klassifiseringsoppgave og brukt den til å skille mellom to håndskrevne sifre. I denne øvingen skal du løse hele problemet med sifferklassifisering, det vil si avgjøre hvilket siffer som mest sannsynlig svarer til et gitt bilde.

* [Instruksjoner](lab/README.md)
* [Notatbok](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->