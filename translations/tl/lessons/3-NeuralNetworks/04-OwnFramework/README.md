# Panimula sa mga Neural Network: Multi-Layer Perceptron

Sa nakaraang seksyon, natutuhan mo ang pinakasimpleng modelo ng neural network — ang one-layer perceptron, isang linear na modelo para sa pag-uuri sa dalawang klase.

Sa seksyong ito, palalawakin natin ang modelong ito tungo sa isang mas nababagong balangkas, na magbibigay-daan sa atin na:

* magsagawa ng **pag-uuri sa maraming klase** bukod pa sa pag-uuri sa dalawang klase
* lutasin ang **mga problema sa regression** bukod pa sa pag-uuri
* paghiwalayin ang mga klaseng hindi maihihiwalay nang linear

Bubuo rin tayo ng sarili nating modular na balangkas sa Python na magbibigay-daan sa atin na gumawa ng iba't ibang arkitektura ng neural network.

## [Pagsusulit bago ang lektura](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Pormalisasyon ng Machine Learning

Magsimula tayo sa pormalisasyon ng problema sa Machine Learning. Ipagpalagay na mayroon tayong training dataset na **X** na may mga label na **Y**, at kailangan nating bumuo ng modelong *f* na gagawa ng mga pinakatumpak na prediksyon. Sinusukat ang kalidad ng mga prediksyon sa pamamagitan ng **loss function** &lagran;. Madalas gamitin ang mga sumusunod na loss function:

* Para sa problema sa regression, kung saan kailangan nating manghula ng isang numero, maaari nating gamitin ang **absolute error** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, o **squared error** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Para sa pag-uuri, ginagamit natin ang **0-1 loss** (na halos katumbas ng **accuracy** ng modelo), o **logistic loss**.

Para sa one-layer perceptron, tinukoy ang function na *f* bilang isang linear na function *f(x)=wx+b* (kung saan *w* ang weight matrix, *x* ang vector ng mga input feature, at *b* ang bias vector). Para sa iba't ibang arkitektura ng neural network, maaaring magkaroon ng mas masalimuot na anyo ang function na ito.

> Sa pag-uuri, madalas na kanais-nais na makuha ang mga probabilidad ng mga katumbas na klase bilang output ng network. Upang gawing mga probabilidad ang mga arbitraryong numero (hal., para i-normalize ang output), madalas nating gamitin ang **softmax** function &sigma;, at nagiging *f* ang function na *f(x)=&sigma;(wx+b)*

Sa depinisyon ng *f* sa itaas, ang *w* at *b* ay tinatawag na **mga parameter** &theta;=⟨*w,b*⟩. Kung ibinigay ang dataset na ⟨**X**,**Y**⟩, maaari nating kalkulahin ang kabuuang error sa buong dataset bilang function ng mga parameter &theta;.

> ✅ **Layunin ng pagsasanay sa neural network na bawasan ang error sa pamamagitan ng pagbabago sa mga parameter &theta;**

## Gradient Descent Optimization

May kilalang paraan ng pag-optimize ng function na tinatawag na **gradient descent**. Ang ideya ay maaari nating kalkulahin ang derivative (na tinatawag na **gradient**) sa maraming dimensyon, ng loss function kaugnay ng mga parameter, at baguhin ang mga parameter sa paraang bababa ang error. Maaari itong pormalisahin gaya ng sumusunod:

* Simulan ang mga parameter sa ilang random na halagang w<sup>(0)</sup>, b<sup>(0)</sup>
* Ulitin nang maraming beses ang sumusunod na hakbang:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Sa pagsasanay, dapat kalkulahin ang mga hakbang sa pag-optimize batay sa buong dataset (tandaan na kinakalkula ang loss bilang kabuuan ng lahat ng training sample). Gayunman, sa totoong buhay, kumukuha tayo ng maliliit na bahagi ng dataset na tinatawag na **minibatch**, at kinakalkula ang mga gradient batay sa isang subset ng datos. Dahil random na kinukuha ang subset sa bawat pagkakataon, tinatawag ang paraang ito na **stochastic gradient descent** (SGD).

## Mga Multi-Layer Perceptron at Backpropagation

Gaya ng nakita natin sa itaas, kayang pag-uri-uriin ng one-layer network ang mga klaseng maihihiwalay nang linear. Para makabuo ng mas mayamang modelo, maaari nating pagsamahin ang ilang layer ng network. Sa matematika, nangangahulugan ito na magkakaroon ng mas masalimuot na anyo ang function na *f* at kakalkulahin ito sa ilang hakbang:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Dito, &alpha; ay isang **non-linear activation function**, &sigma; ay isang softmax function, at ang mga parameter ay &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Mananatiling pareho ang algorithm ng gradient descent, ngunit magiging mas mahirap kalkulahin ang mga gradient. Gamit ang tuntunin ng chain rule sa differentiation, maaari nating kalkulahin ang mga derivative gaya ng sumusunod:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Ginagamit ang chain rule sa differentiation upang kalkulahin ang mga derivative ng loss function kaugnay ng mga parameter.

Pansinin na pare-pareho ang pinakakaliwang bahagi ng lahat ng ekspresyong ito, kaya mahusay nating makakalkula ang mga derivative simula sa loss function at pabalik sa computational graph. Kaya tinatawag na **backpropagation**, o 'backprop' ang paraan ng pagsasanay sa multi-layer perceptron.

<img alt="compute graph" src="../../../../../translated_images/tl/ComputeGraphGrad.4626252c0de03507.webp"/>

> Larawan ni [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Tatalakayin natin nang mas detalyado ang backprop sa halimbawa sa ating notebook.  

## Konklusyon

Sa araling ito, bumuo tayo ng sarili nating library para sa mga neural network at ginamit natin ito para sa isang simpleng gawaing pag-uuri sa dalawang dimensyon.

## 🚀 Hamon

Sa kalakip na notebook, ipatutupad mo ang sarili mong balangkas para sa pagbuo at pagsasanay ng mga multi-layer perceptron. Makikita mo nang detalyado kung paano gumagana ang mga modernong neural network.

Pumunta sa [OwnFramework](OwnFramework.ipynb) notebook at sundan ang mga hakbang dito.

## [Pagsusulit pagkatapos ng lektura](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Pagbabalik-aral at Sariling Pag-aaral

Karaniwang algorithm sa AI at ML ang backpropagation, at mahalagang pag-aralan ito [nang mas detalyado](https://wikipedia.org/wiki/Backpropagation)

## [Takdang-aralin](lab/README.md)

Sa lab na ito, hihilingin sa iyong gamitin ang balangkas na binuo mo sa araling ito upang lutasin ang pag-uuri ng mga sulat-kamay na digit sa MNIST.

* [Mga Tagubilin](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->