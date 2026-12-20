# Introduzione alle reti neurali: perceptrone

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Uno dei primi tentativi di implementare qualcosa di simile a una moderna rete neurale fu realizzato da Frank Rosenblatt, del Cornell Aeronautical Laboratory, nel 1957. Si trattava di un’implementazione hardware chiamata «Mark-1», progettata per riconoscere figure geometriche primitive, come triangoli, quadrati e cerchi.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/it/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/it/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Immagini [da Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

Un’immagine in ingresso era rappresentata da una matrice di fotocellule 20x20, quindi la rete neurale aveva 400 ingressi e un’uscita binaria. Una rete semplice conteneva un neurone, chiamato anche **unità logica a soglia**. I pesi della rete neurale funzionavano come potenziometri, che richiedevano una regolazione manuale durante la fase di addestramento.

> ✅ Un potenziometro è un dispositivo che consente all’utente di regolare la resistenza di un circuito.

> A quel tempo, il New York Times scrisse del perceptrone: *l’embrione di un computer elettronico che [the Navy] si aspetta sarà in grado di camminare, parlare, vedere, scrivere, riprodursi ed essere consapevole della propria esistenza.*

## Modello del perceptrone

Supponiamo di avere N caratteristiche nel nostro modello; in tal caso, il vettore di input avrebbe dimensione N. Un perceptrone è un modello di **classificazione binaria** , cioè può distinguere tra due classi di dati in ingresso. Supporremo che, per ogni vettore di input x, l’uscita del nostro perceptrone sia +1 oppure -1, a seconda della classe. L’uscita verrà calcolata con la formula:

y(x) = f(w<sup>T</sup>x)

dove f è una funzione di attivazione a gradino

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/it/activation-func.b4924007c7ce7764.webp"/>

## Addestramento del perceptrone

Per addestrare un perceptrone dobbiamo trovare un vettore di pesi w che classifichi correttamente la maggior parte dei valori, ovvero che produca il minimo **errore**. Questo errore E è definito dal **criterio del perceptrone** nel modo seguente:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

dove:

* la somma è calcolata sui punti dati di addestramento i classificati in modo errato
* x<sub>i</sub> è il dato di input, mentre t<sub>i</sub> è -1 oppure +1 rispettivamente per gli esempi negativi e positivi.

Questo criterio è considerato una funzione dei pesi w e dobbiamo minimizzarlo. Spesso si usa un metodo chiamato **discesa del gradiente** , in cui si parte da alcuni pesi iniziali w<sup>(0)</sup>, quindi a ogni passaggio si aggiornano i pesi secondo la formula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Qui &eta; è il cosiddetto **tasso di apprendimento**, e &nabla;E(w) indica il **gradiente** di E. Dopo aver calcolato il gradiente, otteniamo

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

L’algoritmo in Python è il seguente:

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

## Conclusione

In questa lezione hai imparato cos’è un perceptrone, un modello di classificazione binaria, e come addestrarlo usando un vettore di pesi.

## 🚀 Sfida

Se vuoi provare a creare il tuo perceptrone, prova il [riferimento al componente Two-Class Averaged Perceptron](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) in [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Ripasso e studio autonomo

Per vedere come possiamo usare il perceptrone per risolvere un problema semplice e problemi reali, e per continuare a imparare, vai al [perceptrone](Perceptron.ipynb) notebook.

Ecco un interessante [articolo sui perceptroni](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) anche.

## [Compito](lab/README.md)

In questa lezione abbiamo implementato un perceptrone per un’attività di classificazione binaria e lo abbiamo usato per classificare due cifre scritte a mano. In questo laboratorio ti viene chiesto di risolvere completamente il problema della classificazione delle cifre, ovvero determinare quale cifra corrisponde con maggiore probabilità a una data immagine.

* [Istruzioni](lab/README.md)
* [Notebook](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->