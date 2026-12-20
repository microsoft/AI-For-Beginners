# Mga Teknik sa Pagsasanay ng Deep Learning

Habang lumalalim ang mga neural network, nagiging mas mahirap ang proseso ng pagsasanay sa mga ito. Isang malaking problema ang tinatawag na [vanishing gradients](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) o [exploding gradients](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Nagbibigay ang post na ito](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) ng magandang panimula sa mga problemang ito.

Para maging mas episyente ang pagsasanay sa malalalim na network, may ilang teknik na magagamit.

## Pagpapanatili ng mga value sa makatwirang saklaw

Para maging mas matatag ang mga numerikal na kalkulasyon, gusto nating tiyakin na nasa makatwirang saklaw ang lahat ng value sa loob ng ating neural network, karaniwang [-1..1] o [0..1]. Hindi ito mahigpit na rekisito, pero dahil sa katangian ng mga kalkulasyong floating point, hindi maaaring tumpak na gamitin nang magkasama ang mga value na may magkakaibang laki. Halimbawa, kung idaragdag natin ang 10<sup>-10</sup> at 10<sup>10</sup>, malamang na makuha natin ang 10<sup>10</sup>, dahil ang mas maliit na value ay “iko-convert” sa kaparehong antas ng mas malaking value, kaya mawawala ang mantissa.

Karamihan sa mga activation function ay may mga non-linearity sa paligid ng [-1..1], kaya makatuwirang i-scale ang lahat ng input data sa [-1..1] o [0..1] na saklaw.

## Paunang Pagsisimula ng mga Timbang

Sa pinakamainam na kalagayan, gusto nating manatili sa parehong saklaw ang mga value pagkatapos dumaan sa mga layer ng network. Kaya mahalagang simulan ang mga timbang sa paraang napapanatili ang distribusyon ng mga value.

Normal distribution **N(0,1)** ay hindi magandang ideya, dahil kung mayroon tayong *n* na input, magiging *&radic;n*, ang standard deviation ng output at malamang na lumabas sa [0..1] na saklaw ang mga value.

Madalas gamitin ang mga sumusunod na paunang pagsisimula:

 * Uniform distribution -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** ginagarantiyang para sa mga input na may mean na zero at standard deviation na 1, mananatiling pareho ang mean/at
 * **N(0,&radic;2/(n_in+n_out))** -- ang tinatawag na **Xavier initialization** (`glorot`), na tumutulong na panatilihin sa saklaw ang mga signal habang nagpapasa pasulong at paatras

## Batch Normalization

Kahit wasto ang paunang pagsisimula ng mga timbang, maaari silang maging napakalaki o napakaliit habang nagsasanay, at mailalabas nila sa wastong saklaw ang mga signal. Maaari nating ibalik sa wastong saklaw ang mga signal gamit ang isa sa mga **pamamaraan ng normalization** . May ilang ganitong pamamaraan (Weight normalization, Layer Normalization), pero ang pinakamadalas gamitin ay Batch Normalization.

Ang ideya ng **batch normalization** ay isaalang-alang ang lahat ng value sa minibatch at magsagawa ng normalization (ibig sabihin, ibawas ang mean at hatiin sa standard deviation) batay sa mga value na ito. Ipinapatupad ito bilang layer ng network na nagsasagawa ng normalization pagkatapos ilapat ang mga timbang, pero bago ang activation function. Dahil dito, malamang na makamit natin ang mas mataas na huling accuracy at mas mabilis na pagsasanay.

Narito ang [orihinal na papel](https://arxiv.org/pdf/1502.03167.pdf) tungkol sa batch normalization, ang [paliwanag sa Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization), at [isang magandang panimulang blog post](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (at ang [nasa wikang Ruso](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** ay isang kawili-wiling teknik na nag-aalis ng partikular na porsiyento ng mga neuron na pinili nang random habang nagsasanay. Ipinapatupad din ito bilang layer na may isang parameter (ang porsiyento ng mga neuron na aalisin, karaniwang 10%-50%), at habang nagsasanay, itinatakda nito sa zero ang mga random na elemento ng input vector bago ito ipasa sa susunod na layer.

Bagama't maaaring kakaiba itong pakinggan, makikita mo ang epekto ng dropout sa pagsasanay ng classifier ng mga digit na MNIST sa [`Dropout.ipynb`](Dropout.ipynb) notebook. Pinabibilis nito ang pagsasanay at nagbibigay-daan sa atin na makamit ang mas mataas na accuracy sa mas kaunting epoch ng pagsasanay.

Maipaliliwanag ang epektong ito sa ilang paraan:

 * Maituturing ito bilang salik na random na gumigising sa modelo, na nag-aalis sa optimization mula sa lokal na minimum
 * Maituturing din ito bilang *implicit model averaging*, dahil masasabi nating nagsasanay tayo ng bahagyang naiibang modelo habang ginagamit ang dropout

> *May ilang nagsasabi na kapag may lasing na taong nagsikap matuto ng isang bagay, mas maaalala niya ito kinabukasan kumpara sa taong hindi lasing, dahil mas nagsisikap umangkop ang utak na may ilang neuron na hindi gumagana upang maunawaan ang kahulugan. Hindi pa natin sinubukan sa sarili natin kung totoo ito o hindi*

## Pag-iwas sa overfitting

Isa sa pinakamahalagang aspeto ng deep learning ay ang kakayahang maiwasan ang [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Bagama't nakatutuksong gumamit ng napakalakas na modelo ng neural network, dapat nating laging balansehin ang bilang ng mga parameter ng modelo at ang bilang ng mga sample sa pagsasanay.

> Tiyaking nauunawaan mo ang konsepto ng [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) na tinalakay natin kanina!

May ilang paraan para maiwasan ang overfitting:

 * Early stopping -- patuloy na subaybayan ang error sa validation set at ihinto ang pagsasanay kapag nagsimulang tumaas ang validation error.
 * Explicit Weight Decay / Regularization -- magdagdag ng karagdagang parusa sa loss function para sa malalaking absolute value ng mga timbang, upang hindi maging lubhang hindi matatag ang mga resulta ng modelo
 * Model Averaging -- magsanay ng ilang modelo at kunin ang average ng mga resulta. Nakakatulong ito na mabawasan ang variance.
 * Dropout (Implicit Model Averaging)

## Mga Optimizer / Mga Algorithm sa Pagsasanay

Isa pang mahalagang aspeto ng pagsasanay ang pagpili ng mahusay na algorithm sa pagsasanay. Bagama't makatuwirang piliin ang klasikong **gradient descent** , kung minsan ay masyado itong mabagal o nagdudulot ng iba pang problema.

Sa deep learning, ginagamit natin ang **Stochastic Gradient Descent** (SGD), isang gradient descent na inilalapat sa mga minibatch na random na pinili mula sa training set. Inaayos ang mga timbang gamit ang pormulang ito:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Sa **momentum SGD**, pinananatili natin ang bahagi ng gradient mula sa mga naunang hakbang. Kahawig ito ng paggalaw natin sa isang direksiyon dahil sa inertia, tapos ay may puwersang tumulak sa atin sa ibang direksiyon: hindi agad nagbabago ang landas natin, kundi pinananatili ang bahagi ng dating galaw. Dito, nagpapakilala tayo ng isa pang vector na v upang katawanin ang *bilis*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Dito, ipinapakita ng parameter &gamma; kung gaano natin isinasaalang-alang ang inertia: &gamma;=0 ay tumutugma sa klasikong SGD; &gamma;=1 ay isang purong ekwasyon ng galaw.

### Adam, Adagrad, atbp.

Dahil sa bawat layer ay minumultiply natin ang mga signal sa isang matrix na W<sub>i</sub>, depende sa ||W<sub>i</sub>||, maaaring lumiit at maging malapit sa 0 ang gradient, o patuloy itong lumaki. Ito ang diwa ng problemang Exploding/Vanishing Gradients.

Isa sa mga solusyon sa problemang ito ay gamitin lamang ang direksiyon ng gradient sa ekwasyon at balewalain ang ganap na halaga nito, ibig sabihin,

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), kung saan ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Ang algorithm na ito ay tinatawag na **Adagrad**. Iba pang algorithm na gumagamit ng kaparehong ideya: **RMSProp**, **Adam**

> **Adam** ay itinuturing na napakahusay na algorithm para sa maraming aplikasyon, kaya kung hindi ka sigurado kung alin ang gagamitin, gamitin ang Adam.

### Gradient clipping

Karugtong ng ideya sa itaas ang gradient clipping. Kapag ||&nabla;&lagran;|| &le; &theta;, ginagamit natin ang orihinal na gradient sa pag-optimize ng mga timbang; kapag ||&nabla;&lagran;|| > &theta; — hinahati natin ang gradient sa norm nito. Dito, ang &theta; ay isang parameter; sa karamihan ng mga kaso, maaari nating piliin ang &theta;=1 o &theta;=10.

### Pagpapababa ng learning rate

Madalas nakadepende sa parameter ng learning rate ang tagumpay ng pagsasanay &eta;. Lohikal na ipagpalagay na mas mabilis ang pagsasanay kapag mas malaki ang value ng &eta; , at karaniwan ay gusto natin ito sa simula ng pagsasanay; samantalang ang mas maliit na value ng &eta; ay nagbibigay-daan sa atin na i-fine-tune ang network. Kaya, sa karamihan ng mga kaso, gusto nating pababain ang &eta; habang nagpapatuloy ang pagsasanay.

Magagawa ito sa pamamagitan ng pagpaparami sa &eta; sa isang numero (hal. 0.98) pagkatapos ng bawat epoch ng pagsasanay, o sa paggamit ng mas masalimuot na **iskedyul ng learning rate**.

## Iba't Ibang Arkitektura ng Network

Maaaring maging mahirap ang pagpili ng tamang arkitektura ng network para sa iyong problema. Karaniwan, pipili tayo ng arkitekturang napatunayang gumagana para sa partikular nating gawain (o sa kahalintulad na gawain). Narito ang [magandang pangkalahatang-ideya](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) tungkol sa mga arkitektura ng neural network para sa computer vision.

> Mahalagang pumili ng arkitekturang sapat ang kakayahan para sa bilang ng mga sample ng pagsasanay na mayroon tayo. Maaaring magresulta sa [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

ang pagpili ng modelong napakalakas. Ang isa pang magandang paraan ay gumamit ng arkitekturang awtomatikong umaangkop sa kinakailangang antas ng pagiging masalimuot. Sa ilang antas, **arkitekturang ResNet** at **Inception** ay kusang umaangkop. [Higit pa tungkol sa mga arkitektura para sa computer vision](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->