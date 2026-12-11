# Mga Teknik sa Pagsasanay ng Deep Learning

Habang nagiging mas malalim ang mga neural network, nagiging mas mahirap ang proseso ng pagsasanay sa mga ito. Isa sa mga pangunahing problema ang tinatawag na [vanishing gradients](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) o [exploding gradients](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Nagbibigay ang post na ito](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) ng magandang panimula sa mga problemang iyon.

Para maging mas episyente ang pagsasanay sa malalalim na network, may ilang teknik na maaaring gamitin.

## Pagpapanatili ng mga value sa makatwirang saklaw

Upang maging mas matatag ang mga numerikal na kalkulasyon, nais nating matiyak na nasa makatwirang saklaw ang lahat ng value sa loob ng ating neural network, karaniwan ay [-1..1] o [0..1]. Hindi ito mahigpit na rekisito, ngunit dahil sa katangian ng mga kalkulasyong floating point, hindi maaaring tumpak na pagsamahin ang mga value na may magkaibang laki. Halimbawa, kung pagsasamahin natin ang 10<sup>-10</sup> at 10<sup>10</sup>, malamang na 10<sup>10</sup>ang makuha natin, dahil “iko-convert” ang mas maliit na value sa kaparehong order ng mas malaking value, kaya mawawala ang mantissa.

Karamihan sa mga activation function ay may non-linearity sa paligid ng [-1..1], kaya makatuwirang i-scale ang lahat ng input data sa [-1..1] o [0..1] na saklaw.

## Paunang Pagtatakda ng mga Timbang

Sa isip, nais nating manatili sa parehong saklaw ang mga value matapos dumaan sa mga layer ng network. Kaya mahalagang itakda ang mga paunang timbang sa paraang napapanatili ang distribusyon ng mga value.

Normal distribution **N(0,1)** ay hindi magandang ideya, dahil kung mayroon tayong *n* na input, magiging *&radic;n*, ang standard deviation ng output at malamang na lumabas sa [0..1] na saklaw ang mga value.

Madalas gamitin ang mga sumusunod na paunang pagtatakda:

 * Uniform distribution -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** nagtitiyak na para sa mga input na may zero mean at standard deviation na 1, mananatiling pareho ang mean at/standard deviation
 * **N(0,&radic;2/(n_in+n_out))** -- ang tinatawag na **Xavier initialization** (`glorot`), nakatutulong ito na mapanatili sa saklaw ang mga signal habang nagpapasa pasulong at paatras

## Batch Normalization

Kahit wasto ang paunang pagtatakda ng mga timbang, maaari pa ring maging napakalaki o napakaliit ng mga ito habang nagsasanay, at mailalabas nila sa wastong saklaw ang mga signal. Maibabalik natin sa wastong saklaw ang mga signal sa pamamagitan ng paggamit ng isa sa mga **normalization** na teknik. May ilan sa mga ito (Weight normalization, Layer Normalization), ngunit ang pinakamadalas gamitin ay Batch Normalization.

Ang ideya ng **batch normalization** ay isaalang-alang ang lahat ng value sa minibatch at isagawa ang normalization (ibig sabihin, ibawas ang mean at hatiin sa standard deviation) batay sa mga value na iyon. Ipinatutupad ito bilang isang layer ng network na nagsasagawa ng normalization na ito matapos ilapat ang mga timbang, ngunit bago ang activation function. Dahil dito, malamang na makamit natin ang mas mataas na panghuling katumpakan at mas mabilis na pagsasanay.

Narito ang [orihinal na papel](https://arxiv.org/pdf/1502.03167.pdf) tungkol sa batch normalization, ang [paliwanag sa Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization), at [isang magandang panimulang blog post](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (at ang isa [sa wikang Ruso](https://habrahabr.ru/post/309302/)).

## Dropout

**Ang Dropout** ay isang kawili-wiling teknik na nag-aalis ng takdang porsiyento ng mga random na neuron habang nagsasanay. Ipinatutupad din ito bilang isang layer na may isang parameter (na nagsasaad ng porsiyento ng mga neuron na aalisin, karaniwang 10%-50%), at habang nagsasanay, ginagawa nitong zero ang mga random na elemento ng input vector bago ito ipasa sa susunod na layer.

Bagama't maaaring kakaiba itong pakinggan, makikita mo ang epekto ng dropout sa pagsasanay ng MNIST digit classifier sa [`Dropout.ipynb`](Dropout.ipynb) notebook. Pinabibilis nito ang pagsasanay at nagbibigay-daan sa atin na makamit ang mas mataas na katumpakan sa mas kaunting epoch ng pagsasanay.

Maipapaliwanag ang epektong ito sa ilang paraan:

 * Maaaring ituring ito bilang isang random na panggulat sa modelo, na nag-aalis sa optimization sa lokal na minimum
 * Maaari rin itong ituring na *implicit model averaging*, dahil masasabi nating nagsasanay tayo ng bahagyang naiibang modelo habang ginagamit ang dropout

> *May nagsasabi na kapag may lasing na taong sumusubok matuto ng isang bagay, mas maaalala niya ito kinabukasan kaysa sa taong hindi lasing, dahil mas mahusay umangkop ang utak na may ilang neuron na hindi gumagana upang maunawaan ang kahulugan. Hindi pa natin sinubukan kung totoo ito o hindi*

## Pag-iwas sa overfitting

Isa sa mga napakahalagang aspekto ng deep learning ang kakayahang maiwasan ang [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Bagama't maaaring nakatutuksong gumamit ng napakalakas na neural network model, dapat nating laging balansehin ang bilang ng mga parameter ng modelo at ang bilang ng mga sample sa pagsasanay.

> Tiyaking nauunawaan mo ang konsepto ng [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) na tinalakay natin kanina!

May ilang paraan para maiwasan ang overfitting:

 * Early stopping -- patuloy na subaybayan ang error sa validation set at ihinto ang pagsasanay kapag nagsimulang tumaas ang validation error.
 * Explicit Weight Decay / Regularization -- magdagdag ng karagdagang parusa sa loss function para sa malalaking absolute value ng mga timbang, upang hindi makagawa ang modelo ng mga resultang lubhang hindi matatag
 * Model Averaging -- magsanay ng ilang modelo at kunin ang average ng mga resulta. Nakababawas ito sa variance.
 * Dropout (Implicit Model Averaging)

## Mga Optimizer / / Mga Algorithm sa Pagsasanay

Isa pang mahalagang aspekto ng pagsasanay ang pagpili ng mahusay na algorithm sa pagsasanay. Bagama't makatuwirang piliin ang klasikong **gradient descent** , kung minsan ay maaari itong maging napakabagal o magdulot ng iba pang problema.

Sa deep learning, ginagamit natin ang **Stochastic Gradient Descent** (SGD), na gradient descent na inilalapat sa mga minibatch na random na pinili mula sa training set. Inaayos ang mga timbang gamit ang pormulang ito:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Sa **momentum SGD**, pinananatili natin ang bahagi ng gradient mula sa mga naunang hakbang. Katulad ito ng paggalaw natin nang may inertia: kapag may puwersang tumama sa atin mula sa ibang direksiyon, hindi agad nagbabago ang ating galaw, bagkus ay napapanatili ang bahagi ng orihinal na direksiyon. Dito, nagpapakilala tayo ng isa pang vector na v upang katawanin ang *bilis*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Dito, ipinahihiwatig ng parameter &gamma; kung gaano kalaki ang pagsasaalang-alang natin sa inertia: &gamma;=0 ay katumbas ng klasikong SGD; &gamma;=1 ay isang purong ekwasyon ng galaw.

### Adam, Adagrad, atbp.

Dahil sa bawat layer ay minumultiply natin ang mga signal sa isang matrix na W<sub>i</sub>, depende sa ||W<sub>i</sub>||, maaaring lumiit ang gradient at maging malapit sa 0, o patuloy na lumaki nang walang hanggan. Ito ang diwa ng problemang Exploding/at Vanishing Gradients.

Isa sa mga solusyon sa problemang ito ang gamitin lamang ang direksiyon ng gradient sa ekwasyon at balewalain ang absolutong halaga, ibig sabihin,

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), kung saan ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Ang algorithm na ito ay tinatawag na **Adagrad**. Iba pang algorithm na gumagamit ng parehong ideya: **RMSProp**, **Adam**

> **Ang Adam** ay itinuturing na napakahusay na algorithm para sa maraming aplikasyon, kaya kung hindi ka sigurado kung alin ang gagamitin, piliin ang Adam.

### Paglilimita sa gradient

Karugtong ng ideya sa itaas ang gradient clipping. Kapag ||&nabla;&lagran;|| &le; &theta;, ginagamit natin ang orihinal na gradient sa pag-optimize ng mga timbang; at kapag ||&nabla;&lagran;|| > &theta; - hinahati natin ang gradient sa norm nito. Dito, &theta; ay isang parameter; sa karamihan ng mga kaso, maaari nating piliin ang &theta;=1 o &theta;=10.

### Pagpapaliit ng learning rate

Madalas nakadepende ang tagumpay ng pagsasanay sa parameter na learning rate &eta;. Lohikal na ipalagay na ang mas malalaking value ng &eta; ay magpapabilis sa pagsasanay, na karaniwang nais natin sa simula ng pagsasanay; samantalang ang mas maliit na value ng &eta; ay magbibigay-daan sa atin na pinuhin ang network. Kaya sa karamihan ng mga kaso, nais nating pababain ang &eta; habang nagpapatuloy ang pagsasanay.

Magagawa ito sa pamamagitan ng pagpaparami sa &eta; sa isang partikular na numero (hal. 0.98) pagkatapos ng bawat epoch ng pagsasanay, o sa paggamit ng mas masalimuot na **iskedyul ng learning rate**.

## Iba't Ibang Arkitektura ng Network

Maaaring maging mahirap ang pagpili ng tamang arkitektura ng network para sa iyong problema. Karaniwan, pipili tayo ng arkitekturang napatunayang epektibo para sa partikular nating gawain (o sa kahalintulad na gawain). Narito ang isang [magandang pangkalahatang-ideya](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) ng mga arkitektura ng neural network para sa computer vision.

> Mahalagang pumili ng arkitekturang may sapat na kakayahan para sa bilang ng mga sample sa pagsasanay na mayroon tayo. Maaaring magresulta sa [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

ang pagpili ng modelong napakalakas. Ang isa pang magandang paraan ay gumamit ng arkitekturang awtomatikong umaangkop sa kinakailangang pagiging masalimuot. Sa ilang antas, **ResNet** na arkitektura at ang **Inception** ay kusang umaangkop. [Higit pa tungkol sa mga arkitektura ng computer vision](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->