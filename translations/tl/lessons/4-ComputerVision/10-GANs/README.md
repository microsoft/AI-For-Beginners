# Mga Generative Adversarial Network

Sa nakaraang seksyon, natutuhan natin ang tungkol sa **mga generatibong modelo**: mga modelong nakakalikha ng mga bagong larawan na kahawig ng mga nasa training dataset. Magandang halimbawa ng generatibong modelo ang VAE.

## [Pagsusulit bago ang aralin](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Gayunman, kung susubukan nating bumuo ng isang bagay na talagang makahulugan, gaya ng isang painting na may makatwirang resolusyon, gamit ang VAE, makikita nating hindi maayos ang convergence ng training. Para sa ganitong gamit, dapat nating alamin ang tungkol sa isa pang arkitekturang partikular na ginawa para sa mga generatibong modelo — ang **Mga Generative Adversarial Network**, o mga GAN.

Ang pangunahing ideya ng GAN ay magkaroon ng dalawang neural network na sasanayin laban sa isa't isa:

<img src="../../../../../translated_images/tl/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Larawan ni [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Ilang termino:
> * **Generator** ay isang network na tumatanggap ng random na vector at bumubuo ng larawan bilang resulta
> * **Discriminator** ay isang network na tumatanggap ng larawan at dapat tukuyin kung tunay ang larawan (mula sa training dataset)o kung binuo ito ng isang generator. Sa esensya, isa itong classifier ng larawan.

### Discriminator

Hindi naiiba ang arkitektura ng discriminator sa karaniwang network para sa pag-uuri ng larawan. Sa pinakasimpleng kaso, maaari itong maging fully-connected na classifier, pero malamang na isa itong [convolutional network](../07-ConvNets/README.md).

> ✅ Ang GAN na nakabatay sa mga convolutional network ay tinatawag na [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Binubuo ang CNN discriminator ng mga sumusunod na layer: ilang convolution at pooling (na paliit nang paliit ang spatial na sukat) at isa o higit pang fully-connected na layer para makuha ang "feature vector", at isang panghuling binary classifier.

> ✅ Ang 'pooling' sa kontekstong ito ay isang teknik na nagpapaliit sa larawan. "Pinapaliit ng mga pooling layer ang mga dimensyon ng data sa pamamagitan ng pagsasama-sama ng mga output ng mga kumpol ng neuron sa isang layer bilang iisang neuron sa susunod na layer." — [pinagmulan](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generator

Medyo mas masalimuot ang Generator. Maaari mo itong isipin bilang baligtad na discriminator. Nagsisimula ito sa isang latent vector (sa halip na feature vector)at mayroon itong fully-connected na layer para i-convert ito sa kinakailangang laki/at hugis, na sinusundan ng mga deconvolution at pagpapalaki ng sukat. Kahawig ito ng bahagi ng *decoder* na nasa [autoencoder](../09-Autoencoders/README.md).

> ✅ Dahil ipinapatupad ang convolution layer bilang linear filter na dumaraan sa larawan, halos kapareho ng convolution ang deconvolution at maaari itong ipatupad gamit ang parehong lohika ng layer.

<img src="../../../../../translated_images/tl/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Larawan ni [Dmitry Soshnikov](http://soshnikov.com)

### Pagsasanay sa GAN

Tinatawag na **adversarial** ang mga GAN dahil palaging naglalaban ang generator at discriminator. Sa prosesong ito, parehong bumubuti ang generator at discriminator, kaya natututo ang network na gumawa ng mas magagandang larawan.

May dalawang yugto ang training:

* **Pagsasanay sa discriminator**. Medyo diretso ang gawaing ito: bumubuo tayo ng isang batch ng mga larawan gamit ang generator at nilalagyan ang mga ito ng label na 0, na nangangahulugang pekeng larawan; kumukuha rin tayo ng isang batch ng mga larawan mula sa input dataset (na may label na 1, ibig sabihin ay tunay na larawan). Nakakakuha tayo ng *discriminator loss*, at nagsasagawa ng backpropagation.
* **Pagsasanay sa generator**. Medyo mas masalimuot ito dahil hindi natin direktang alam ang inaasahang output para sa generator. Kinukuha natin ang buong GAN network na binubuo ng generator na sinusundan ng discriminator, pinapakain ito ng ilang random na vector, at inaasahang magiging 1 ang resulta (na tumutugma sa mga tunay na larawan). Pagkatapos, pinoproseso nating hindi magbago ang mga parameter ng discriminator (dahil ayaw nating sanayin ito sa hakbang na ito)at nagsasagawa tayo ng backpropagation.

Sa prosesong ito, hindi gaanong bumababa ang mga loss ng generator at discriminator. Sa perpektong sitwasyon, dapat mag-oscillate ang mga ito, na nagpapahiwatig na parehong bumubuti ang performance ng mga network.

## ✍️ Mga Pagsasanay: GAN

* [GAN Notebook sa TensorFlow/Keras](GANTF.ipynb)
* [GAN Notebook sa PyTorch](GANPyTorch.ipynb)

### Mga problema sa pagsasanay ng GAN

Kilala ang mga GAN na napakahirap sanayin. Narito ang ilang problema:

* **Pagbagsak ng mga Mode**. Kaunting uri lang ng mga larawan ang ginagawa ng generator—mga larawang kayang linlangin ang discriminator—sa halip na makuha ang pagkakaiba-iba ng training data.
* **Pagiging sensitibo sa mga hyperparameter**. Madalas mong makikita na hindi talaga nagko-converge ang GAN, at pagkatapos ay biglang bumababa ang learning rate, na nagdudulot ng convergence.
* Pagpapanatili ng **balanse** sa pagitan ng generator at discriminator. Sa maraming kaso, mabilis na maaaring bumaba sa zero ang discriminator loss, kaya hindi na makapagpatuloy sa training ang generator. Para malutas ito, maaari nating subukang magtakda ng magkakaibang learning rate para sa generator at discriminator, o laktawan ang training ng discriminator kung masyado nang mababa ang loss nito.
* Pagsasanay para sa **mataas na resolusyon**. Gaya rin ng kaparehong problema sa mga autoencoder, nangyayari ito dahil nagdudulot ng mga artifact ang muling pagbuo sa napakaraming layer ng convolutional network. Karaniwang nilulutas ang problemang ito sa tinatawag na **progresibong pagpapalaki**, kung saan ilang layer muna ang sinasanay gamit ang mga larawang mababa ang resolusyon, saka "ina-unblock" o idinaragdag ang mga layer. Isa pang solusyon ang pagdaragdag ng mga karagdagang koneksyon sa pagitan ng mga layer at pagsasanay sa ilang resolusyon nang sabay-sabay — tingnan ang papel na ito tungkol sa [Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) para sa mga detalye.

## Paglilipat ng Estilo

Magandang paraan ang mga GAN para bumuo ng mga artistikong larawan. Isa pang kawili-wiling teknik ang tinatawag na **paglilipat ng estilo**, na kumukuha ng isang **larawan ng nilalaman**, at muling iginuguhit ito sa ibang estilo, gamit ang mga filter mula sa **larawan ng estilo**. 

Ganito ito gumagana:
* Nagsisimula tayo sa isang larawang may random na ingay (o sa isang larawan ng nilalaman, pero mas madaling magsimula sa random na ingay para maintindihan ang proseso)
* Layunin nating lumikha ng larawang kahawig kapwa ng larawan ng nilalaman at ng larawan ng estilo. Tutukuyin ito ng dalawang loss function:
   - **Content loss** kinukuwenta batay sa mga feature na kinukuha ng CNN sa ilang layer mula sa kasalukuyang larawan at sa larawan ng nilalaman
   - **Style loss** kinukuwenta sa pagitan ng kasalukuyang larawan at ng larawan ng estilo sa isang malikhaing paraan gamit ang mga Gram matrix (may higit pang detalye sa [halimbawang notebook](StyleTransfer.ipynb))
* Para pakinisin ang larawan at alisin ang ingay, ipinapasok din natin ang **Variation loss**, na kumukuwenta sa average na distansya sa pagitan ng magkakatabing pixel
* Inaayos ng pangunahing optimization loop ang kasalukuyang larawan gamit ang gradient descent (o iba pang algorithm sa optimization) upang mabawasan ang kabuuang loss, na weighted sum ng tatlong loss. 

## ✍️ Halimbawa: [Paglilipat ng Estilo](StyleTransfer.ipynb)

## Makabagong opsyon: mga naka-host na modelo ng larawan

Sa kasalukuyan, maraming generator at editor ng larawan ang binuo gamit ang mga diffusion model sa halip na mga GAN. Nagsisimula ang diffusion model sa random na ingay at unti-unti itong inaalis, na ginagabayan ng text prompt. Kung gusto mong subukan ang naka-host na modelong ganito, ipinapakita ng opsyonal na [laboratoryo ng mga modelo ng larawan ng MAI](../X1-MAIVision/README.md) kung paano bumuo at mag-edit ng mga larawan. Nangangailangan ito ng Azure account, may bayad ang bawat larawan, at sinubukan ito nang live sa isang modelo noong 2026-12-11. Hindi nito pinapalitan ang araling ito: dito mo matututuhan kung paano nagsasanay laban sa isa't isa ang generator at discriminator.

## [Pagsusulit pagkatapos ng aralin](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Konklusyon

Sa araling ito, natutuhan mo ang tungkol sa mga GAN at kung paano sanayin ang mga ito. Natutuhan mo rin ang mga natatanging hamong maaaring kaharapin ng ganitong uri ng Neural Network, at ilang estratehiya para malampasan ang mga ito.

## 🚀 Hamon

Gawin ang [notebook para sa Paglilipat ng Estilo](StyleTransfer.ipynb) gamit ang sarili mong mga larawan.

## Pagbabalik-aral at Sariling Pag-aaral

Para sanggunian, magbasa pa tungkol sa mga GAN sa mga mapagkukunang ito:

* Marco Pasini, [10 Aral na Natutuhan Ko sa Isang Taong Pagsasanay ng mga GAN](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), isang *de facto* na arkitektura ng GAN na dapat isaalang-alang
* [Paglikha ng Generative Art gamit ang mga GAN sa Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Takdang-aralin

Balikan ang isa sa dalawang notebook na kaugnay ng araling ito at sanayin muli ang GAN gamit ang sarili mong mga larawan. Ano ang kaya mong likhain?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->