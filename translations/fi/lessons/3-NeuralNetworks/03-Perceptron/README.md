# Johdatus neuroverkkoihin: perseptroni

## [Ennakkotietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Yksi ensimmäisistä yrityksistä toteuttaa jotakin nykyisen neuroverkon kaltaista tehtiin Cornell Aeronautical Laboratoryssa vuonna 1957. Frank Rosenblatt kehitti laitteistototeutuksen nimeltä ”Mark-1”, joka oli suunniteltu tunnistamaan yksinkertaisia geometrisia kuvioita, kuten kolmioita, neliöitä ja ympyröitä.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/fi/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/fi/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Kuvat [Wikipediasta](https://en.wikipedia.org/wiki/Perceptron)

Syötekuva esitettiin 20 × 20 -valokennoryhmällä, joten neuroverkossa oli 400 syötettä ja yksi binäärinen tuloste. Yksinkertainen verkko sisälsi yhden neuronin, jota kutsuttiin myös **kynnyslogiikkayksiköksi**. Neuroverkon painot toimivat potentiometrien tavoin, ja niitä piti säätää manuaalisesti koulutusvaiheen aikana.

> ✅ Potentiometri on laite, jonka avulla käyttäjä voi säätää virtapiirin resistanssia.

> The New York Times kirjoitti tuolloin perseptronista: *elektronisen tietokoneen alkio, jonka [the Navy] odotetaan pystyvän kävelemään, puhumaan, näkemään, kirjoittamaan, lisääntymään ja olevan tietoinen olemassaolostaan.*

## Perseptronimalli

Oletetaan, että mallissamme on N piirrettä, jolloin syötevektori on kooltaan N. Perseptroni on **binääriluokitteluun** perustuva malli, eli se voi erottaa toisistaan kaksi syötedataluokkaa. Oletamme, että jokaisen syötevektorin x kohdalla perseptronin tuloste on joko +1 tai -1 luokasta riippuen. Tuloste lasketaan kaavalla:

y(x) = f(w<sup>T</sup>x)

jossa f on askelmainen aktivointifunktio

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/fi/activation-func.b4924007c7ce7764.webp"/>

## Perseptronin kouluttaminen

Perseptronin kouluttamiseksi meidän on löydettävä painovektori w, joka luokittelee suurimman osan arvoista oikein eli johtaa pienimpään **virheeseen**. Tämä virhe E määritellään **perseptronikriteerin mukaisesti** seuraavasti:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

jossa:

* summa lasketaan niistä koulutusdatan pisteistä i, jotka luokitellaan väärin
* x<sub>i</sub> on syötedata ja t<sub>i</sub> on joko -1 tai +1 negatiivisille ja positiivisille esimerkeille vastaavasti.

Tätä kriteeriä käsitellään painojen w funktiona, ja se on minimoitava. Usein käytetään menetelmää nimeltä **gradienttilaskeutuminen** jossa aloitetaan joillakin alkuarvoilla w<sup>(0)</sup>, ja sen jälkeen painot päivitetään jokaisella askeleella seuraavan kaavan mukaisesti:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Tässä &eta; on niin sanottu **oppimisnopeus**, ja &nabla;E(w) tarkoittaa **gradienttia** arvosta E. Gradientin laskemisen jälkeen saadaan

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmi näyttää Pythonilla tältä:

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

## Yhteenveto

Tässä oppitunnissa tutustuit perseptroniin eli binääriluokittelumalliin ja opit kouluttamaan sitä painovektorin avulla.

## 🚀 Haaste

Jos haluat kokeilla oman perseptronin rakentamista, tutustu [kahden luokan keskiarvoistetun perseptronin komponenttiviitteeseen](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) palvelussa [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Oppitunnin jälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Kertaus ja itsenäinen opiskelu

Jos haluat nähdä, miten perseptronia voidaan käyttää sekä yksinkertaisten että tosielämän ongelmien ratkaisemiseen, ja jatkaa opiskelua, siirry [Perseptroni](Perceptron.ipynb) -muistikirjaan.

Tässä on kiinnostava [perseptroneja käsittelevä artikkeli](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) myös.

## [Tehtävä](lab/README.md)

Tässä oppitunnissa toteutimme perseptronin binääriluokittelutehtävää varten ja käytimme sitä kahden käsinkirjoitetun numeron erottamiseen toisistaan. Tässä harjoituksessa sinun tulee ratkaista numeronluokittelu kokonaan eli määrittää, mikä numero vastaa todennäköisimmin annettua kuvaa.

* [Ohjeet](lab/README.md)
* [Muistikirja](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->