# Mga Framework ng Neural Network

Gaya ng natutuhan na natin, para mahusay na makapagsanay ng mga neural network, kailangan nating gawin ang dalawang bagay:

* Magsagawa ng mga operasyon sa mga tensor, hal. magparami, magdagdag, at magkalkula ng ilang function gaya ng sigmoid o softmax
* Kalkulahin ang mga gradient ng lahat ng expression upang maisagawa ang optimization gamit ang gradient descent

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Bagama't ang `numpy` library ay kayang gawin ang unang bahagi, kailangan natin ng mekanismo para magkalkula ng mga gradient. Sa [aming framework](../04-OwnFramework/OwnFramework.ipynb) na binuo natin sa nakaraang seksiyon, kinailangan nating manu-manong magprograma ng lahat ng derivative function sa loob ng `backward` method, na nagsasagawa ng backpropagation. Sa pinakamainam, dapat bigyan tayo ng framework ng pagkakataong magkalkula ng mga gradient ng *anumang expression* na maaari nating itakda.

Isa pang mahalagang bagay ang kakayahang magsagawa ng mga kalkulasyon sa GPU o sa iba pang espesyalisadong yunit ng pagkukuwenta, gaya ng [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Nangangailangan ang pagsasanay ng malalalim na neural network ng *maraming* kalkulasyon, at napakahalagang maisagawa ang mga ito nang magkakasabay sa mga GPU.

> ✅ Ang **pagsasagawa nang magkakasabay** ng isang kalkulasyon ay ang sabay-sabay na pagsasagawa ng mga bahaging magkakahiwalay ang gawain, halimbawa, sa maraming yunit ng pagproseso sa loob ng GPU o sa maraming device.

Dalawa sa malawakang ginagamit na framework ng neural network ay ang [TensorFlow](https://www.tensorflow.org/) at [PyTorch](https://pytorch.org/). Pareho silang nagbibigay ng mga operasyon sa tensor at awtomatikong differentiation. [Nagbibigay ang Keras](https://keras.io/keras_3/) ng mas mataas na antas na mga API para sa pagbuo ng modelo at pagsasanay; maaaring gamitin ng Keras 3 ang TensorFlow, PyTorch, o JAX bilang backend nito. [Nagbibigay ang PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) ng mas mataas na antas na mga tool sa pagsasanay para sa PyTorch.

API na Mababang Antas | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API na Mataas ang Antas| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Maaari ring gumana ang Keras 3 sa PyTorch o JAX, kaya ipinapakita ng talahanayang ito ang karaniwang pagtambal, hindi ang tanging opsiyon.

**Nagbibigay-daan ang mga API na mababang antas** sa parehong framework na bumuo ng tinatawag na **mga computational graph**. Itinatakda ng graph na ito kung paano kukuwentahin ang output (karaniwan ay ang loss function) gamit ang mga ibinigay na input parameter, at maaari itong patakbuhin sa GPU kung mayroon nito. May mga function para i-differentiate ang computational graph na ito at kalkulahin ang mga gradient, na magagamit naman sa pag-optimize ng mga parameter ng modelo.

**Pinadadali ng mga API na mataas ang antas** ang pagbuo at pagsasanay ng mga neural network. Maaaring binubuo ang isang simpleng modelo ng sunod-sunod na mga layer, samantalang maaaring may mga sangay o magkakaparehong layer ang mas masalimuot na modelo. Nagbibigay ang Keras ng `fit` method; maaaring magkakaiba ang pagsasaayos ng mga interface ng pagsasanay sa ibang library.

Nagbibigay-daan ang API na mataas ang antas na makabuo ka ng mga karaniwang neural network nang napakabilis, nang hindi inaalala ang maraming detalye. Samantala, higit na mas malawak ang kontrol sa proseso ng pagsasanay na ibinibigay ng API na mababang antas, kaya madalas itong ginagamit sa pananaliksik kapag gumagawa ka ng mga bagong arkitektura ng neural network.

Mahalaga ring maunawaan na maaari mong gamitin nang magkasama ang dalawang API. Halimbawa, maaari kang bumuo ng sarili mong arkitektura ng layer ng network gamit ang API na mababang antas, at pagkatapos ay gamitin ito sa loob ng mas malaking network na binuo at sinanay gamit ang API na mataas ang antas. O maaari kang magtakda ng network gamit ang API na mataas ang antas bilang sunod-sunod na mga layer, at pagkatapos ay gamitin ang sarili mong loop ng pagsasanay na mababang antas para isagawa ang optimization. Iisa ang mga pangunahing konseptong pinagbabatayan ng dalawang API, at idinisenyo ang mga ito upang gumana nang maayos nang magkasama.

## Pag-aaral

Sa kursong ito, ibinibigay namin ang karamihan sa nilalaman para sa PyTorch at TensorFlow. Maaari mong piliin ang framework na gusto mo at pag-aralan lamang ang mga notebook na para rito. Kung hindi ka sigurado kung aling framework ang pipiliin, magbasa ng ilang talakayan sa internet tungkol sa **PyTorch kumpara sa TensorFlow**. Maaari mo ring subukan ang parehong framework upang mas maunawaan ang mga ito.

Kung maaari, gagamit tayo ng mga API na mataas ang antas para sa pagiging simple. Gayunman, naniniwala kaming mahalagang maunawaan kung paano gumagana ang mga neural network mula sa pinakapundasyon, kaya magsisimula tayo sa paggamit ng API na mababang antas at mga tensor. Ngunit kung gusto mong makapagsimula agad at ayaw mong maglaan ng maraming oras sa pag-aaral ng mga detalyeng ito, maaari mong laktawan ang mga iyon at dumiretso sa mga notebook na gumagamit ng API na mataas ang antas.

## ✍️ Mga Ehersisyo: Mga Framework

Ipagpatuloy ang iyong pag-aaral sa mga sumusunod na notebook:

API na Mababang Antas | [Notebook ng TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API na Mataas ang Antas| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Ngayong bihasa na tayo sa mga framework, balikan natin ang konsepto ng overfitting.

# Overfitting

Napakahalagang konsepto sa machine learning ang overfitting, at napakahalagang maunawaan ito nang tama!

Isaalang-alang ang sumusunod na suliranin ng pagtatantiya sa 5 tuldok (na kinakatawan ng `x` sa mga graph sa ibaba):

![linear](../../../../../translated_images/tl/overfit1.f24b71c6f652e59e.webp) | ![overfit](../../../../../translated_images/tl/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Linear na modelo, 2 parameter** | **Di-linear na modelo, 7 parameter**
Error sa pagsasanay = 5.3 | Error sa pagsasanay = 0
Error sa validation = 5.1 | Error sa validation = 20

* Sa kaliwa, makikita natin ang mahusay na pagtatantiya gamit ang tuwid na linya. Sapat ang bilang ng mga parameter, kaya natutukoy nang tama ng modelo ang padron ng pagkakabahagi ng mga punto.
* Sa kanan, napakalakas ng modelo. Dahil 5 puntos lamang ang mayroon tayo at 7 parameter ang modelo, maaari itong mag-adjust upang dumaan sa lahat ng punto, kaya nagiging 0 ang error sa pagsasanay. Gayunman, dahil dito, hindi natututuhan ng modelo ang wastong padron sa datos, kaya napakataas ng error sa validation.

Napakahalagang makahanap ng wastong balanse sa pagitan ng pagiging masalimuot ng modelo (bilang ng mga parameter) at bilang ng mga sample sa pagsasanay.

## Mga sanhi ng overfitting

  * Kulang ang datos sa pagsasanay
  * Masyadong malakas ang modelo
  * Napakaraming ingay sa input data

## Paano matukoy ang overfitting

Gaya ng makikita sa graph sa itaas, matutukoy ang overfitting sa pamamagitan ng napakababang error sa pagsasanay at mataas na error sa validation. Karaniwan, sa pagsasanay ay makikita nating nagsisimulang bumaba ang parehong error sa pagsasanay at validation, at pagkaraan ng ilang panahon ay maaaring huminto sa pagbaba at magsimulang tumaas ang error sa validation. Palatandaan ito ng overfitting at indikasyon na marahil ay dapat na nating ihinto ang pagsasanay sa puntong ito (o kahit man lang gumawa ng snapshot ng modelo).

![overfitting](../../../../../translated_images/tl/Overfitting.408ad91cd90b4371.webp)

## Paano maiwasan ang overfitting

Kung makita mong nagaganap ang overfitting, maaari mong gawin ang isa sa mga sumusunod:

 * Dagdagan ang dami ng datos sa pagsasanay
 * Bawasan ang pagiging masalimuot ng modelo
 * Gumamit ng ilang [pamamaraan ng regularization](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), gaya ng [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), na tatalakayin natin sa susunod.

## Overfitting at Bias-Variance Tradeoff

Sa katunayan, halimbawa ang overfitting ng mas pangkalahatang suliranin sa estadistika na tinatawag na [Bias-Variance Tradeoff](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Kung isasaalang-alang natin ang mga posibleng pinagmumulan ng error sa ating modelo, makikita natin ang dalawang uri ng error:

* **Mga error dahil sa bias** na dulot ng kawalan ng kakayahan ng ating algorithm na wastong makuha ang ugnayan sa datos ng pagsasanay. Maaaring sanhi ito ng hindi sapat na lakas ng ating modelo (**underfitting**).
* **Mga error dahil sa variance**, na dulot ng pagtantiya ng modelo sa ingay sa input data sa halip na sa makabuluhang ugnayan (**overfitting**).

Sa pananaw ng bias-variance, naiaangkop ng modelong may mataas na variance ang ingay sa datos ng pagsasanay, kaya patuloy na maaaring bumaba ang error sa pagsasanay habang nagsisimulang tumaas ang error sa validation. **Maagang paghinto** ang ibig sabihin nito ay wakasan ang pagsasanay kapag hindi na bumubuti ang error sa validation. Isa pang paraan upang mabawasan ang overfitting ang regularization. Wala sa dalawang paraang ito ang garantiya na magiging mahusay ang paglalahat ng modelo.

## Konklusyon

Sa araling ito, natutuhan mo ang mga pagkakaiba ng iba't ibang API para sa dalawang pinakasikat na AI framework, ang TensorFlow at PyTorch. Bukod dito, natutuhan mo ang tungkol sa isang napakahalagang paksa: overfitting.

## 🚀 Hamon

Sa mga kasamang notebook, makikita mo ang mga “task” sa ibaba; gawin ang mga ito at kumpletuhin ang mga notebook.

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Pagbabalik-aral at Sariling Pag-aaral

Magsaliksik tungkol sa mga sumusunod na paksa:

- TensorFlow
- PyTorch
- Overfitting

Itanong sa iyong sarili ang mga sumusunod:

- Ano ang pagkakaiba ng TensorFlow at PyTorch?
- Ano ang pagkakaiba ng overfitting at underfitting?

## [Takdang-Aralin](lab/README.md)

Sa laboratoryong ito, kailangan mong lutasin ang dalawang suliranin sa klasipikasyon gamit ang mga fully-connected network na may iisa o maraming layer, sa pamamagitan ng PyTorch o TensorFlow.

* [Mga Tagubilin](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->