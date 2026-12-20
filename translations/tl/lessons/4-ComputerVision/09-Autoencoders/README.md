# Mga Autoencoder

Kapag nagsasanay ng mga CNN, isa sa mga problema ay kailangan natin ng maraming may-label na datos. Sa pag-uuri ng mga larawan, kailangan nating manu-manong paghiwa-hiwalayin ang mga larawan sa iba't ibang klase.

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Gayunman, maaari nating gustong gumamit ng hilaw na (walang-label na) datos para sanayin ang mga CNN feature extractor, na tinatawag na **pagkatutong self-supervised**. Sa halip na mga label, gagamitin natin ang mga larawan sa pagsasanay bilang parehong input at output ng network. Ang pangunahing ideya ng **autoencoder** ay magkakaroon tayo ng **encoder network** na nagko-convert ng input na larawan tungo sa isang **latent space** (na karaniwan ay vector lang na mas maliit ang dimensiyon), pagkatapos ay ang **decoder network**, na ang layunin ay buuing muli ang orihinal na larawan.

> ✅ Ang [autoencoder](https://wikipedia.org/wiki/Autoencoder) ay “isang uri ng artipisyal na neural network na ginagamit upang matutuhan ang mahusay na pag-encode ng datos na walang label.”

Dahil sinasanay natin ang isang autoencoder upang makuha ang pinakamaraming impormasyon hangga't maaari mula sa orihinal na larawan para tumpak itong mabuo muli, sinusubukan ng network na mahanap ang pinakamahusay na **embedding** ng mga input na larawan upang makuha ang kahulugan ng mga ito.

![Diagram ng AutoEncoder](../../../../../translated_images/tl/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Larawan mula sa [blog ng Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Mga sitwasyong kapaki-pakinabang ang mga Autoencoder

Bagaman tila walang gaanong silbi ang muling pagbuo sa orihinal na mga larawan, may ilang sitwasyon kung saan lalong kapaki-pakinabang ang mga autoencoder:

* **Pagbabawas ng dimensiyon ng mga larawan para sa biswalisasyon** o **pagsasanay ng mga embedding ng larawan**. Karaniwang mas mahusay ang resulta ng mga autoencoder kaysa sa PCA, dahil isinasaalang-alang ng mga ito ang spatial na katangian ng mga larawan at ang mga hierarchical feature.
* **Pag-aalis ng ingay**, ibig sabihin, pag-aalis ng ingay sa larawan. Dahil maraming walang-silbing impormasyon ang dala ng ingay, hindi kayang ilagay ng autoencoder ang lahat nito sa medyo maliit na latent space, kaya kinukuha lamang nito ang mahahalagang bahagi ng larawan. Kapag nagsasanay ng mga denoiser, nagsisimula tayo sa mga orihinal na larawan at gumagamit ng mga larawang dinagdagan ng artipisyal na ingay bilang input ng autoencoder.
* **Super-resolution**, pagpapataas ng resolusyon ng larawan. Nagsisimula tayo sa mga larawang may mataas na resolusyon at ginagamit ang larawang may mas mababang resolusyon bilang input ng autoencoder.
* **Mga generative model**. Kapag nasanay na natin ang autoencoder, magagamit ang bahagi nitong decoder upang lumikha ng mga bagong bagay mula sa mga random na latent vector.

## Mga Variational Autoencoder (VAE)

Sa paanuman, binabawasan ng mga tradisyonal na autoencoder ang dimensiyon ng input na datos upang matukoy ang mahahalagang katangian ng mga input na larawan. Gayunman, madalas na walang gaanong saysay ang mga latent vector. Sa madaling salita, kung gagamitin nating halimbawa ang MNIST dataset, hindi madaling matukoy kung aling mga digit ang tumutugma sa iba't ibang latent vector, dahil hindi nangangahulugang tumutugma sa magkaparehong digit ang magkakalapit na latent vector.

Sa kabilang banda, upang sanayin ang mga *generative* model, mas mainam na may kaunti tayong pag-unawa sa latent space. Dito nagmumula ang ideya ng **variational auto-encoder** (VAE).

Ang VAE ay isang autoencoder na natututong hulaan ang *estadistikal na distribusyon* ng mga latent parameter, na tinatawag na **latent distribution**. Halimbawa, maaaring gusto nating maipamahagi nang normal ang mga latent vector na may mean na z<sub>mean</sub> at standard deviation na z<sub>sigma</sub> (kapwa mga vector na may dimensiyong d ang mean at standard deviation). Natututong hulaan ng encoder sa VAE ang mga parameter na ito, at pagkatapos ay kumukuha ang decoder ng random na vector mula sa distribusyong ito upang buuing muli ang bagay.

Bilang buod:

 * Mula sa input vector, hinuhulaan natin ang `z_mean` at `z_log_sigma` (sa halip na hulaan ang mismong standard deviation, hinuhulaan natin ang logarithm nito)
 * Nagsa-sample tayo ng vector `sample` mula sa distribusyong N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * Sinusubukan ng decoder na i-decode ang orihinal na larawan gamit ang `sample` bilang input vector

 <img src="../../../../../translated_images/tl/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Larawan mula sa [blog post na ito](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) ni Isaak Dykeman

Gumagamit ang mga variational auto-encoder ng masalimuot na loss function na binubuo ng dalawang bahagi:

* **Reconstruction loss** ang loss function na nagpapakita kung gaano kalapit sa target ang muling binuong larawan (maaari itong Mean Squared Error, o MSE). Kapareho ito ng loss function na ginagamit sa mga karaniwang autoencoder.
* **KL loss**, na tumitiyak na nananatiling malapit sa normal distribution ang mga distribusyon ng latent variable. Nakabatay ito sa konsepto ng [Kullback-Leibler divergence](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) —isang panukat para tantiyahin kung gaano magkahawig ang dalawang estadistikal na distribusyon.

Isang mahalagang bentahe ng mga VAE ay madali tayong makakagawa ng mga bagong larawan, dahil alam natin kung saang distribusyon kukuha ng mga latent vector. Halimbawa, kung magsasanay tayo ng VAE na may 2D latent vector sa MNIST, maaari nating baguhin ang mga bahagi ng latent vector upang makakuha ng iba't ibang digit:

<img alt="vaemnist" src="../../../../../translated_images/tl/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Larawan ni [Dmitry Soshnikov](http://soshnikov.com)

Pansinin kung paano nagiging magkakahalo ang mga larawan habang kumukuha tayo ng mga latent vector mula sa iba't ibang bahagi ng latent parameter space. Maaari rin nating ipakita ang space na ito sa 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/tl/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Larawan ni [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Mga ehersisyo: Mga Autoencoder

Matuto pa tungkol sa mga autoencoder sa mga kaugnay na notebook na ito:

* [Mga Autoencoder sa TensorFlow](AutoencodersTF.ipynb)
* [Mga Autoencoder sa PyTorch](AutoEncodersPyTorch.ipynb)

Gumagamit ang seksiyong VAE ng TensorFlow notebook ng mga legacy na graph-mode API at hindi ito tugma sa Keras 3. Para sa kasalukuyang implementasyon, gamitin ang [halimbawa ng Keras VAE](https://keras.io/examples/generative/vae/).

## Mga katangian ng mga Autoencoder

* **Tiyak sa datos** —mahusay lamang silang gumagana sa uri ng mga larawang ginamit sa pagsasanay sa mga ito. Halimbawa, kung magsasanay tayo ng super-resolution network gamit ang mga bulaklak, hindi ito gagana nang maayos sa mga retrato. Ito ay dahil nakakagawa ang network ng larawang may mas mataas na resolusyon sa pamamagitan ng paggamit ng maiinam na detalye mula sa mga katangiang natutuhan nito sa training dataset.
* **May pagkawala ng impormasyon** —hindi kapareho ng orihinal na larawan ang larawang muling binuo. Tinutukoy ng katangian ng pagkawala ang *loss function* na ginamit sa pagsasanay
* Gumagana sa **datos na walang label**

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Konklusyon

Sa araling ito, natutuhan mo ang tungkol sa iba't ibang uri ng autoencoder na magagamit ng mga AI scientist. Natutuhan mo kung paano buuin ang mga ito at gamitin upang buuing muli ang mga larawan. Natutuhan mo rin ang tungkol sa VAE at kung paano ito gamitin upang lumikha ng mga bagong larawan.

## 🚀 Hamon

Sa araling ito, natutuhan mo ang paggamit ng mga autoencoder para sa mga larawan. Pero maaari rin itong gamitin para sa musika! Tingnan ang proyekto ng Magenta na [MusicVAE](https://magenta.tensorflow.org/music-vae) na gumagamit ng mga autoencoder upang matutong buuing muli ang musika. Magsagawa ng ilang [eksperimento](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) gamit ang library na ito upang makita kung ano ang magagawa mo.

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Pagbabalik-aral at sariling pag-aaral

Bilang sanggunian, magbasa pa tungkol sa mga autoencoder sa mga mapagkukunang ito:

* [Pagbuo ng mga Autoencoder sa Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Blog post sa NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Ipinaliwanag ang mga Variational Autoencoder](https://kvfrans.com/variational-autoencoders-explained/)
* [Mga Conditional Variational Autoencoder](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Takdang-aralin

Sa dulo ng [notebook na ito gamit ang TensorFlow](AutoencodersTF.ipynb), makikita mo ang isang “task” — gamitin ito bilang takdang-aralin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->