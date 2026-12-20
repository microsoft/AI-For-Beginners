# Sissejuhatus närvivõrkudesse: perceptron

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Ühe esimese katse teha midagi tänapäevase närvivõrguga sarnast viis 1957. aastal läbi Frank Rosenblatt Cornelli lennunduslaborist. See oli riistvaraline teostus nimega „Mark-1“, mis oli loodud lihtsate geomeetriliste kujundite, näiteks kolmnurkade, ruutude ja ringide äratundmiseks.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/et/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/et/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Pildid [Wikipediast](https://en.wikipedia.org/wiki/Perceptron)

Sisendpilti kujutas 20 × 20 fotoelemendist koosnev maatriks, seega oli närvivõrgul 400 sisendit ja üks binaarne väljund. Lihtne võrk koosnes ühest neuronist, mida nimetatakse ka **läviloogikaüksuseks**. Närvivõrgu kaalud toimisid potentsiomeetritena, mida tuli treeningfaasis käsitsi reguleerida.

> ✅ Potentsiomeeter on seade, mis võimaldab kasutajal vooluahela takistust reguleerida.

> New York Times kirjutas tollal perceptronist: *elektroonilise arvuti embrüo, mis [the Navy] suudab loodetavasti kõndida, rääkida, näha, kirjutada, end paljundada ja olla teadlik oma olemasolust.*

## Perceptroni mudel

Oletame, et meie mudelis on N tunnust, mille korral sisendvektori suurus on N. Perceptron on **binaarse klassifitseerimise** mudel, st see suudab eristada kahte sisendandmete klassi. Eeldame, et iga sisendvektori x korral on perceptroni väljund kas +1 või -1, olenevalt klassist. Väljund arvutatakse järgmise valemi abil:

y(x) = f(w<sup>T</sup>x)

kus f on astmeline aktivatsioonifunktsioon

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/et/activation-func.b4924007c7ce7764.webp"/>

## Perceptroni treenimine

Perceptroni treenimiseks peame leidma kaalude vektori w, mis klassifitseerib võimalikult palju väärtusi õigesti, st annab võimalikult väikese **vea**. See viga E on määratletud **perceptroni kriteeriumi** järgmiselt:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

kus:

* summa võetakse nende treeningandmete punktide i järgi, mille korral klassifitseerimine on vale
* x<sub>i</sub> on sisendandmed ja t<sub>i</sub> on negatiivsete ja positiivsete näidete korral vastavalt kas -1 või +1.

Seda kriteeriumi käsitletakse kaalude w funktsioonina ja me peame selle minimeerima. Sageli kasutatakse meetodit nimega **gradientlaskumine** mille puhul alustame algsete kaaludega w<sup>(0)</sup>, seejärel uuendame igal sammul kaale järgmise valemi järgi:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Siin &eta; on niinimetatud **õppimiskiirus**, ja &nabla;E(w) tähistab **gradienti** E. Pärast gradiendi arvutamist saame tulemuseks

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritm näeb Pythonis välja selline:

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

## Kokkuvõte

Selles õppetükis õppisite tundma perceptroni, mis on binaarse klassifitseerimise mudel, ning seda, kuidas seda kaalude vektori abil treenida.

## 🚀 Väljakutse

Kui soovite proovida ise perceptroni luua, proovige [kahe klassi keskmistatud perceptroni komponendi viidet](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) jaotises [Azure ML-i kujundaja](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Kordamine ja iseseisev õpe

Et näha, kuidas saame perceptroni abil lahendada nii lihtsa näidisülesande kui ka päriseluprobleeme, ning jätkata õppimist, avage [Perceptroni](Perceptron.ipynb) märkmik.

Siin on huvitav [artikkel perceptronide kohta](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) samuti.

## [Ülesanne](lab/README.md)

Selles õppetükis rakendasime perceptroni binaarse klassifitseerimise ülesande jaoks ja kasutasime seda kahe käsitsi kirjutatud numbri eristamiseks. Selles laboris tuleb teil numbrite klassifitseerimise probleem tervikuna lahendada, st määrata, milline number vastab antud pildile kõige tõenäolisemalt.

* [Juhised](lab/README.md)
* [Märkmik](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->