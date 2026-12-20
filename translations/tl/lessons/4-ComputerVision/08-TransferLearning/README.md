# Mga Paunang Sinanay na Network at Paglilipat ng Pagkatuto

Maaaring tumagal nang husto ang pagsasanay sa mga CNN, at kailangan ng maraming datos para sa gawaing ito. Gayunman, malaking bahagi ng oras ay ginugugol sa pagkatuto ng pinakamahusay na mga filter na mababa ang antas na magagamit ng network upang kumuha ng mga pattern mula sa mga larawan. Natural na lumilitaw ang tanong: magagamit ba natin ang neural network na sinanay sa isang dataset at iaangkop ito upang mag-uri ng ibang mga larawan nang hindi kailangang magsagawa ng buong proseso ng pagsasanay?

## [Pagsusulit bago ang aralin](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Tinatawag ang paraang ito na **paglilipat ng pagkatuto**, dahil naglilipat tayo ng ilang kaalaman mula sa isang modelo ng neural network patungo sa isa pa. Sa paglilipat ng pagkatuto, karaniwan tayong nagsisimula sa isang paunang sinanay na modelo, na sinanay sa isang malaking dataset ng larawan gaya ng **ImageNet**. Mahusay na silang nakakakuha ng iba't ibang katangian mula sa mga pangkalahatang larawan, at sa maraming pagkakataon, makakakuha ng magandang resulta sa pamamagitan lamang ng pagbuo ng classifier sa ibabaw ng mga nakuhang katangiang iyon.

> ✅ Terminong makikita rin ang Paglilipat ng Pagkatuto sa iba pang larangang akademiko, gaya ng Edukasyon. Tumutukoy ito sa proseso ng pagkuha ng kaalaman mula sa isang larangan at paggamit nito sa ibang larangan.

## Mga Paunang Sinanay na Modelo bilang mga Tagakuha ng Katangian

Ang mga convolutional network na tinalakay natin sa nakaraang seksyon ay naglalaman ng ilang layer, na bawat isa ay nilalayong kumuha ng ilang katangian mula sa larawan, simula sa mga kombinasyon ng pixel na mababa ang antas (gaya ng pahalang na/patayong linya o guhit), hanggang sa mga kombinasyon ng katangian na mas mataas ang antas, na tumutugma sa mga bagay gaya ng mata o apoy. Kung sasanayin natin ang CNN gamit ang sapat na malaking dataset ng pangkalahatan at sari-saring larawan, dapat matutuhan ng network na kunin ang mga karaniwang katangiang iyon.

May mga function ang Keras at PyTorch na madaling mag-load ng mga timbang ng paunang sinanay na neural network para sa ilang karaniwang arkitektura; karamihan sa mga ito ay sinanay gamit ang mga larawan mula sa ImageNet. Inilalarawan ang mga pinakamadalas gamitin sa [Mga Arkitektura ng CNN](../07-ConvNets/CNN_Architectures.md) na pahina mula sa nakaraang aralin. Lalo na, maaari mong isaalang-alang ang paggamit sa isa sa mga sumusunod:

* **VGG-16/VGG-19** ay mga modelong medyo simple ngunit nagbibigay pa rin ng mahusay na katumpakan, kaya magandang unang subukan ang mga ito upang makita kung paano gumagana ang paglilipat ng pagkatuto. Gayunman, malalaki ang mga ito (humigit-kumulang 500 MB ang mga timbang ng VGG-16), kaya sa mga aktuwal na proyekto, madalas na mas mahusay ang katumpakang makukuha sa bawat laki gamit ang mas bagong mga modelo gaya ng ResNet.
* **ResNet** ay isang pamilya ng mga modelong iminungkahi ng Microsoft Research noong 2015. Mas marami itong layer kaysa sa VGG, ngunit karaniwan itong mas tumpak at nangangailangan ng mas kaunting parameter.
* **MobileNet** ay isang pamilya ng mga modelong mas maliit ang laki at angkop para sa mga mobile device. Gamitin ang mga ito kung kapos ka sa mga mapagkukunan at kaya mong isakripisyo ang kaunting katumpakan.

Narito ang mga halimbawang katangiang kinuha ng VGG-16 network mula sa larawan ng pusa:

![Mga katangiang kinuha ng VGG-16](../../../../../translated_images/tl/features.6291f9c7ba3a0b95.webp)

## Dataset ng mga Pusa laban sa mga Aso

Sa halimbawang ito, gagamit tayo ng dataset ng [mga Pusa at Aso](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), na halos katulad ng isang tunay na sitwasyon ng pag-uuri ng larawan.

## ✍️ Pagsasanay: Paglilipat ng Pagkatuto

Tingnan natin kung paano gumagana ang paglilipat ng pagkatuto sa mga kaugnay na notebook:

* [Paglilipat ng Pagkatuto - PyTorch](TransferLearningPyTorch.ipynb)
* [Paglilipat ng Pagkatuto - TensorFlow](TransferLearningTF.ipynb)

## Pagpapakita sa Kalabang Pusa

May iba't ibang pattern sa loob ng paunang sinanay na neural network *na utak*, kabilang ang mga ideya tungkol sa **perpektong pusa** (gayundin ang perpektong aso, perpektong zebra, atbp.). Magiging kawili-wiling kahit paano **ipakita ang larawang ito**. Gayunman, hindi ito simple, dahil nakakalat ang mga pattern sa mga timbang ng buong network at nakaayos din ang mga ito sa isang herarkikong estruktura.

Ang isang paraang maaari nating gawin ay magsimula sa isang random na larawan, at pagkatapos ay subukang gamitin ang **pag-optimize gamit ang gradient descent** na pamamaraan upang isaayos ang larawang iyon sa paraang magsimulang isipin ng network na pusa ito. 

![Siklo ng Pag-optimize ng Larawan](../../../../../translated_images/tl/ideal-cat-loop.999fbb8ff306e044.webp)

Gayunman, kung gagawin natin ito, makakakuha tayo ng larawang halos kapareho ng random na ingay. Ito ay dahil *maraming paraan para mapaniwala ang network na pusa ang input na larawan*, kabilang ang ilan na walang biswal na saysay. Bagaman naglalaman ang mga larawang iyon ng maraming pattern na karaniwan sa pusa, walang pumipigil sa mga ito na maging biswal na naiiba.

Upang mapahusay ang resulta, maaari tayong magdagdag ng isa pang termino sa loss function, na tinatawag na **variation loss**. Sukatan ito kung gaano magkahawig ang magkatabing pixel ng larawan. Pinapakinis ng pag-minimize sa variation loss ang larawan at inaalis ang ingay—kaya lumilitaw ang mga pattern na mas kaaya-aya sa paningin. Narito ang halimbawa ng mga ganitong "perpektong" larawan, na inuuri bilang pusa at zebra nang may mataas na posibilidad:

![Perpektong Pusa](../../../../../translated_images/tl/ideal-cat.203dd4597643d6b0.webp) | ![Perpektong Zebra](../../../../../translated_images/tl/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Perpektong Pusa* | *Perpektong Zebra*

Magagamit din ang katulad na paraan upang magsagawa ng tinatawag na **mga adversarial attack** sa isang neural network. Ipagpalagay na gusto nating linlangin ang isang neural network at palabasing pusa ang isang aso. Kung kukunin natin ang larawan ng aso na kinikilala ng network bilang aso, maaari natin itong bahagyang baguhin gamit ang pag-optimize sa pamamagitan ng gradient descent hanggang sa magsimulang uriin ito ng network bilang pusa:

![Larawan ng Aso](../../../../../translated_images/tl/original-dog.8f68a67d2fe0911f.webp) | ![Larawan ng asong inuri bilang pusa](../../../../../translated_images/tl/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Orihinal na larawan ng aso* | *Larawan ng asong inuri bilang pusa*

Tingnan ang code para muling magawa ang mga resulta sa itaas sa sumusunod na notebook:

* [Perpekto at Adversarial na Pusa - TensorFlow](AdversarialCat_TF.ipynb)
## Konklusyon

Sa pamamagitan ng paglilipat ng pagkatuto, mabilis kang makakabuo ng classifier para sa pasadyang gawain ng pag-uuri ng mga bagay at makakamit ang mataas na katumpakan. Makikita mong nangangailangan ng mas mataas na lakas-pagkuwenta ang mas masalimuot na mga gawaing nilulutas natin ngayon, at hindi madaling lutasin ang mga ito gamit ang CPU. Sa susunod na yunit, susubukan nating gumamit ng mas magaan na implementasyon upang sanayin ang parehong modelo gamit ang mas kaunting mapagkukunan sa pagkuwenta, na magreresulta lamang sa bahagyang mas mababang katumpakan.

## 🚀 Hamon

Sa mga kasamang notebook, may mga tala sa ibaba tungkol sa kung paano pinakamahusay gumagana ang paglilipat ng kaalaman kapag medyo magkahawig ang datos ng pagsasanay (isang bagong uri ng hayop, marahil). Magsagawa ng ilang pagsubok gamit ang mga larawan ng mga ganap na bagong uri upang makita kung gaano kahusay o kahina ang pagganap ng mga modelo mo sa paglilipat ng kaalaman.

## [Pagsusulit pagkatapos ng aralin](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Pagrepaso at Sariling Pag-aaral

Basahin ang [TrainingTricks.md](TrainingTricks.md) upang mapalalim ang iyong kaalaman tungkol sa iba pang paraan ng pagsasanay sa mga modelo mo.

## [Takdang-Aralin](lab/README.md)

Sa lab na ito, gagamit tayo ng tunay na [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) dataset ng mga alagang hayop na may 37 lahi ng pusa at aso, at bubuo tayo ng classifier na gumagamit ng paglilipat ng pagkatuto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->