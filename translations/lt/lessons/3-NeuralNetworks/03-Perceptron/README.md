# Įvadas į neuroninius tinklus: perceptronas

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Vieną pirmųjų bandymų įgyvendinti tai, kas panašu į šiuolaikinį neuroninį tinklą, 1957 m. atliko Frankas Rosenblattas iš Kornelio aeronautikos laboratorijos. Tai buvo aparatinė įranga, pavadinta „Mark-1“, skirta atpažinti paprastas geometrines figūras, pavyzdžiui, trikampius, kvadratus ir apskritimus.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/lt/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/lt/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Vaizdai [iš Vikipedijos](https://en.wikipedia.org/wiki/Perceptron)

Įvesties vaizdas buvo vaizduojamas 20x20 fotoelementų matrica, todėl neuroninis tinklas turėjo 400 įvesčių ir vieną dvejetainę išvestį. Paprastą tinklą sudarė vienas neuronas, dar vadinamas **slenkstinės logikos elementu**. Neuroninio tinklo svoriai veikė kaip potenciometrai, kuriuos mokymo etape reikėjo reguliuoti rankiniu būdu.

> ✅ Potenciometras yra prietaisas, kuriuo naudotojas gali reguliuoti grandinės varžą.

> Tuo metu „The New York Times“ apie perceptroną rašė: *elektroninio kompiuterio užuomazga, kurią, kaip [the Navy] tikisi, jis galės išmokti vaikščioti, kalbėti, matyti, rašyti, daugintis ir suvokti savo egzistavimą.*

## Perceptrono modelis

Tarkime, kad mūsų modelyje yra N požymių. Tokiu atveju įvesties vektorius būtų N dydžio vektorius. Perceptronas yra **dvejetainio klasifikavimo** modelis, t. y. jis gali atskirti dvi įvesties duomenų klases. Tarkime, kad kiekvieno įvesties vektoriaus x atveju perceptrono išvestis bus arba +1, arba -1, priklausomai nuo klasės. Išvestis apskaičiuojama pagal formulę:

y(x) = f(w<sup>T</sup>x)

čia f yra laiptinė aktyvavimo funkcija

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/lt/activation-func.b4924007c7ce7764.webp"/>

## Perceptrono mokymas

Norėdami išmokyti perceptroną, turime rasti svorių vektorių w, kuris teisingai klasifikuotų kuo daugiau reikšmių, t. y. kurio rezultatas būtų mažiausia **paklaida**. Ši paklaida E apibrėžiama pagal **perceptrono kriterijų** taip:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

čia:

* suma imama pagal tuos mokymo duomenų taškus i, kurie klasifikuojami neteisingai
* x<sub>i</sub> yra įvesties duomenys, o t<sub>i</sub> gali būti -1 arba +1, atitinkamai neigiamiems ir teigiamiems pavyzdžiams.

Šis kriterijus laikomas svorių w funkcija, todėl turime jį minimizuoti. Dažnai naudojamas metodas, vadinamas **gradientiniu nusileidimu** taikomas pradedant nuo pradinių svorių w<sup>(0)</sup>, o tada kiekviename žingsnyje svoriai atnaujinami pagal formulę:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Čia &eta; yra **mokymosi greitis**, o &nabla;E(w) žymi **gradientą** E. Apskaičiavę gradientą, gauname

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmas Python kalba atrodo taip:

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

## Išvada

Šioje pamokoje sužinojote apie perceptroną – dvejetainio klasifikavimo modelį – ir kaip jį mokyti naudojant svorių vektorių.

## 🚀 Iššūkis

Jei norite pabandyti sukurti savo perceptroną, išbandykite [dviejų klasių vidurkinamo perceptrono komponento nuorodą](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) programoje [Azure ML dizaineryje](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Apžvalga ir savarankiškas mokymasis

Norėdami pamatyti, kaip perceptroną galima naudoti tiek paprastai, tiek realaus pasaulio problemai spręsti, ir tęsti mokymąsi, eikite į [Perceptroną](Perceptron.ipynb) užrašinę.

Štai įdomus [straipsnis apie perceptronus](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) taip pat.

## [Užduotis](lab/README.md)

Šioje pamokoje įgyvendinome perceptroną dvejetainei klasifikavimo užduočiai spręsti ir panaudojome jį dviem ranka rašytiems skaitmenims atskirti. Šioje laboratorinėje užduotyje reikia išspręsti visą skaitmenų klasifikavimo problemą, t. y. nustatyti, kurį skaitmenį greičiausiai vaizduoja pateiktas vaizdas.

* [Instrukcijos](lab/README.md)
* [Užrašinė](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->