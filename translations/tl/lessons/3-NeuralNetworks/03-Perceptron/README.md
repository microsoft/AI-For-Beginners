# Panimula sa mga Neural Network: Perceptron

## [Pagsusulit bago ang lektura](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Isa sa mga unang pagtatangkang magpatupad ng isang bagay na katulad ng modernong neural network ay ginawa ni Frank Rosenblatt mula sa Cornell Aeronautical Laboratory noong 1957. Isa itong implementasyong hardware na tinawag na "Mark-1", na idinisenyo upang kumilala ng mga payak na heometrikong hugis, gaya ng mga tatsulok, parisukat, at bilog.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/tl/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/tl/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Mga larawan [mula sa Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

Kinakatawan ang isang input na larawan gamit ang hanay ng 20x20 na photocell, kaya 400 ang input ng neural network at mayroon itong isang binary output. Binubuo ang isang payak na network ng isang neuron, na tinatawag ding **threshold logic unit**. Gumagana ang mga weight ng neural network na parang mga potentiometer na kailangang manu-manong isaayos habang nagsasanay.

> ✅ Ang potentiometer ay isang aparatong nagbibigay-daan sa gumagamit na isaayos ang resistance ng isang circuit.

> Isinulat ng The New York Times noon ang tungkol sa perceptron: *ang embryo ng isang elektronikong computer na [the Navy] inaasahang makalalakad, makapagsasalita, makakakita, makasusulat, makapagpaparami, at magkakaroon ng kamalayan sa sarili nitong pag-iral.*

## Modelo ng Perceptron

Ipagpalagay nating mayroon tayong N feature sa ating modelo; kung gayon, magiging vector na may sukat na N ang input vector. Ang perceptron ay isang **binary classification** na modelo, ibig sabihin, kaya nitong pag-ibahin ang dalawang klase ng input data. Ipagpapalagay natin na para sa bawat input vector na x, magiging +1 o -1 ang output ng ating perceptron, depende sa klase. Kakalkulahin ang output gamit ang pormulang:

y(x) = f(w<sup>T</sup>x)

kung saan ang f ay isang step activation function

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/tl/activation-func.b4924007c7ce7764.webp"/>

## Pagsasanay sa Perceptron

Upang sanayin ang isang perceptron, kailangan nating maghanap ng weight vector na w na wastong nag-uuri sa pinakamaraming value, ibig sabihin, nagreresulta sa pinakamaliit na **error**. Itinatakda ang error na E na ito ayon sa **pamantayan ng perceptron** sa sumusunod na paraan:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

kung saan:

* kinukuha ang kabuuan para sa mga punto ng training data na i na nagresulta sa maling pag-uuri
* x<sub>i</sub> ang input data, at ang t<sub>i</sub> ay alinman sa -1 o +1 para sa mga negatibo at positibong halimbawa, ayon sa pagkakasunod.

Itinuturing na function ng mga weight na w ang pamantayang ito, at kailangan natin itong i-minimize. Kadalasang ginagamit ang paraang tinatawag na **gradient descent** na sinisimulan sa ilang panimulang weight na w<sup>(0)</sup>, at pagkatapos ay ina-update ang mga weight sa bawat hakbang ayon sa pormula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Dito, &eta; ang tinatawag na **learning rate**, at &nabla;E(w) ay tumutukoy sa **gradient** ng E. Pagkatapos nating kalkulahin ang gradient, makukuha natin ang

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Ganito ang hitsura ng algorithm sa Python:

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

## Konklusyon

Sa araling ito, natutuhan mo ang tungkol sa perceptron, isang modelo ng binary classification, at kung paano ito sanayin gamit ang weight vector.

## 🚀 Hamon

Kung gusto mong subukang bumuo ng sarili mong perceptron, subukan ang [sanggunian ng Two-Class Averaged Perceptron component](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) sa [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Pagsusulit pagkatapos ng lektura](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Pagbabalik-aral at Sariling Pag-aaral

Para makita kung paano natin magagamit ang perceptron sa paglutas ng isang payak na problema pati na rin ng mga problema sa tunay na buhay, at upang magpatuloy sa pag-aaral, pumunta sa [Perceptron](Perceptron.ipynb) notebook.

Narito ang isang kawili-wiling [artikulo tungkol sa mga perceptron](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) rin.

## [Takdang-aralin](lab/README.md)

Sa araling ito, nagpatupad tayo ng perceptron para sa binary classification task, at ginamit natin ito upang pag-ibahin ang dalawang sulat-kamay na digit. Sa lab na ito, hinihiling sa iyo na lutasin nang buo ang problema ng pag-uuri ng digit, ibig sabihin, tukuyin kung aling digit ang pinakamalamang na kinakatawan ng isang ibinigay na larawan.

* [Mga tagubilin](lab/README.md)
* [Notebook](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->