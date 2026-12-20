# Panimula sa mga Neural Network: Multi-Layer Perceptron

Sa nakaraang seksyon, natutuhan mo ang tungkol sa pinakasimpleng modelo ng neural network—ang one-layer perceptron, isang linear na modelo ng pag-uuri sa dalawang klase.

Sa seksyong ito, palalawakin natin ang modelong ito tungo sa isang mas nababagong balangkas, na magbibigay-daan sa atin na:

* magsagawa ng **pag-uuri sa maraming klase** bukod pa sa pag-uuri sa dalawang klase
* lutasin ang **mga problema sa regression** bukod pa sa pag-uuri
* paghiwalayin ang mga klaseng hindi linearly separable

Bubuo rin tayo ng sarili nating modular na balangkas sa Python na magbibigay-daan sa atin na bumuo ng iba’t ibang arkitektura ng neural network.

## [Pagsusulit bago ang lektura](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Pormalisasyon ng Machine Learning

Magsimula tayo sa pormalisasyon ng problema sa Machine Learning. Ipagpalagay na mayroon tayong dataset ng pagsasanay na **X** na may mga label na **Y**, at kailangan nating bumuo ng isang modelo *f* na gagawa ng pinakatumpak na mga prediksyon. Sinusukat ang kalidad ng mga prediksyon sa pamamagitan ng **function ng loss** &lagran;. Kadalasang ginagamit ang mga sumusunod na function ng loss:

* Para sa problema sa regression, kung saan kailangan nating manghula ng isang numero, maaari nating gamitin ang **absolute error** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, o ang **squared error** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Para sa pag-uuri, maaari nating sukatin ang **0-1 loss**, bilang bahagi ng mga prediksyong mali. Sa karaniwang pag-uuri na may iisang label, katumbas ito ng 1 bawas sa accuracy. Para makapagsanay gamit ang gradient descent, karaniwang ginagamit sa halip ang isang naidi-differential na function ng loss gaya ng **logistic loss** .

Para sa one-layer perceptron, tinukoy ang function *f* bilang isang linear na function *f(x)=wx+b* (kung saan *w* ang weight matrix, *x* ang vector ng mga input feature, at *b* ang bias vector). Para sa iba’t ibang arkitektura ng neural network, maaaring maging mas kumplikado ang anyo ng function na ito.

> Sa pag-uuri, kadalasang kanais-nais na makuha bilang output ng network ang mga probabilidad ng mga kaukulang klase. Para gawing mga probabilidad ang mga arbitraryong numero (hal., para i-normalize ang output), madalas nating gamitin ang **softmax** function &sigma;, at nagiging *f* ang function *f(x)=&sigma;(wx+b)*

Sa depinisyon ng *f* sa itaas, *w* at *b* ay tinatawag na **mga parameter** &theta;=⟨*w,b*⟩. Batay sa dataset na ⟨**X**,**Y**⟩, maaari nating kwentahin ang kabuuang error sa buong dataset bilang function ng mga parameter &theta;.

> ✅ **Layunin ng pagsasanay sa neural network na paliitin ang error sa pamamagitan ng pagbabago sa mga parameter &theta;**

## Pag-optimize gamit ang Gradient Descent

May kilalang paraan ng pag-optimize ng function na tinatawag na **gradient descent**. Ang ideya ay maaari nating kwentahin ang isang derivative (na sa maraming dimensyon ay tinatawag na **gradient**) ng function ng loss kaugnay ng mga parameter, at baguhin ang mga parameter sa paraang magpapababa sa error. Maaari itong ipormalisa sa ganitong paraan:

* Inisyalisa ang mga parameter gamit ang ilang random na halaga ng w<sup>(0)</sup>, b<sup>(0)</sup>
* Ulitin nang maraming beses ang sumusunod na hakbang:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Habang nagsasanay, dapat kwentahin ang mga hakbang sa pag-optimize batay sa buong dataset (tandaan na kinukwenta ang loss bilang suma ng lahat ng sample sa pagsasanay). Gayunman, sa aktuwal na paggamit, kumukuha tayo ng maliliit na bahagi ng dataset na tinatawag na **mga mini-batch**, at kinukwenta ang mga gradient batay sa isang subset ng datos. Dahil random na kinukuha ang subset sa bawat pagkakataon, tinatawag ang paraang ito na **stochastic gradient descent** (SGD).

## Mga Multi-Layer Perceptron at Backpropagation

Gaya ng nakita natin sa itaas, kayang pag-uri-uriin ng one-layer network ang mga klaseng linearly separable. Para makabuo ng mas masaklaw na modelo, maaari nating pagsamahin ang ilang layer ng network. Sa matematika, mangangahulugan ito na magiging mas kumplikado ang anyo ng function *f* at kakalkulahin ito sa ilang hakbang:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Dito, &alpha; ay isang **nonlinear na activation function**, &sigma; ay isang softmax function, at ang mga parameter ay &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Mananatiling pareho ang algorithm ng gradient descent, ngunit magiging mas mahirap kwentahin ang mga gradient. Gamit ang panuntunan ng chain differentiation, maaari nating kwentahin ang mga derivative gaya ng sumusunod:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Ginagamit ang panuntunan ng chain differentiation upang kwentahin ang mga derivative ng function ng loss kaugnay ng mga parameter.

Tandaan na pare-pareho ang pinakakaliwang bahagi ng lahat ng ekspresyong ito, kaya mahusay nating makukwenta ang mga derivative simula sa function ng loss at susundan ito nang “pabalik” sa computational graph. Tinatawag ang pagkukuwenta ng gradient na ito na **backpropagation**, o “backprop”; pagkatapos, ginagamit ng isang optimizer gaya ng gradient descent ang mga gradient upang i-update ang mga parameter.

<img alt="compute graph" src="../../../../../translated_images/tl/ComputeGraphGrad.4626252c0de03507.webp"/>

> Larawan ni [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Tatalakayin natin nang mas detalyado ang backprop sa halimbawa ng notebook natin.  

## Konklusyon

Sa araling ito, bumuo tayo ng sarili nating library para sa neural network, at ginamit natin ito sa isang simpleng gawain ng pag-uuri sa dalawang dimensyon.

## 🚀 Hamon

Sa kasamang notebook, ipatutupad mo ang sarili mong balangkas para bumuo at magsanay ng mga multi-layer perceptron. Makikita mo nang detalyado kung paano gumagana ang mga makabagong neural network.

Pumunta sa [OwnFramework](OwnFramework.ipynb) notebook at gawin ang mga hakbang dito.

## [Pagsusulit pagkatapos ng lektura](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Pagbabalik-aral at Sariling Pag-aaral

Karaniwang algorithm sa AI at ML ang backpropagation, at sulit itong pag-aralan [nang mas detalyado](https://wikipedia.org/wiki/Backpropagation)

## [Takdang-aralin](lab/README.md)

Sa lab na ito, gagamitin mo ang balangkas na binuo mo sa araling ito upang lutasin ang problema ng pag-uuri ng mga sulat-kamay na digit sa MNIST.

* [Mga Tagubilin](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->