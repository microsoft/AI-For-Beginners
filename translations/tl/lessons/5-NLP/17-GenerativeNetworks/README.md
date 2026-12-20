# Mga generatibong network

## [Pagsusulit bago ang aralin](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Mga Recurrent Neural Network (mga RNN) at ang mga baryante ng gated cell ng mga ito, gaya ng Long Short-Term Memory Cells (mga LSTM) at mga Gated Recurrent Unit (mga GRU) ay nagbigay ng mekanismo para sa pagmomodelo ng wika dahil natututuhan ng mga ito ang pagkakasunod-sunod ng mga salita at nakahuhula sa susunod na salita sa isang pagkakasunod-sunod. Dahil dito, magagamit natin ang mga RNN para sa **mga generatibong gawain**, gaya ng karaniwang pagbuo ng teksto, pagsasalin ng makina, at maging paglalagay ng caption sa mga larawan.

> ✅ Isipin ang lahat ng pagkakataong nakinabang ka sa mga generatibong gawain, gaya ng pagkumpleto ng teksto habang nagta-type ka. Magsaliksik tungkol sa mga paborito mong application para malaman kung gumamit ang mga ito ng mga RNN.

Sa arkitektura ng RNN na tinalakay natin sa nakaraang yunit, inilalabas ng bawat yunit ng RNN ang susunod na nakatagong estado bilang output. Gayunman, maaari rin tayong magdagdag ng isa pang output sa bawat recurrent unit, na magbibigay-daan sa atin na maglabas ng isang **pagkakasunod-sunod** (na kapantay ng orihinal na pagkakasunod-sunod ang haba). Bukod dito, maaari tayong gumamit ng mga RNN unit na hindi tumatanggap ng input sa bawat hakbang, kundi kumukuha lamang ng paunang state vector at pagkatapos ay gumagawa ng pagkakasunod-sunod ng mga output.

Nagbibigay ito-daan sa iba't ibang arkitekturang neural na ipinapakita sa larawan sa ibaba:

![Larawang nagpapakita ng mga karaniwang pattern ng recurrent neural network.](../../../../../translated_images/tl/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Larawan mula sa blog post na [Di-makatwirang Bisa ng mga Recurrent Neural Network](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) ni [Andrej Karpaty](http://karpathy.github.io/)

* **Isa-sa-isa** ay isang tradisyonal na neural network na may isang input at isang output
* **Isa-sa-marami** ay isang generatibong arkitektura na tumatanggap ng isang input value at gumagawa ng pagkakasunod-sunod ng mga output value. Halimbawa, kung gusto nating sanayin ang isang network para sa **paglalagay ng caption sa larawan** na gagawa ng tekstuwal na paglalarawan ng isang larawan, maaari nating ipasok ang larawan bilang input, ipadaan ito sa isang CNN upang makuha ang nakatagong estado nito, at pagkatapos ay hayaang bumuo ng caption nang paisa-isang salita ang isang recurrent chain
* **Marami-sa-isa** tumutukoy sa mga arkitektura ng RNN na inilarawan natin sa nakaraang yunit, gaya ng pag-uuri ng teksto
* **Marami-sa-marami**, o **pagkakasunod-sunod-sa-pagkakasunod-sunod** ay tumutukoy sa mga gawaing gaya ng **pagsasalin ng makina**, kung saan tinitipon muna ng unang RNN ang lahat ng impormasyon mula sa input sequence sa nakatagong estado, at inilalatag naman ng isa pang RNN chain ang estadong ito bilang output sequence.

Sa yunit na ito, pagtutuunan natin ng pansin ang mga payak na generatibong modelo na tutulong sa atin na bumuo ng teksto. Para pasimplehin ito, gagamit tayo ng character-level tokenization.

Sasanayin natin ang RNN na ito na bumuo ng teksto nang paisa-isang hakbang. Sa bawat hakbang, kukuha tayo ng pagkakasunod-sunod ng mga character na may habang `nchars`, at hihilingin sa network na buuin ang susunod na output character para sa bawat input character:

![Larawang nagpapakita ng halimbawa ng pagbuo ng salitang 'HELLO' gamit ang RNN.](../../../../../translated_images/tl/rnn-generate.56c54afb52f9781d.webp)

Kapag bumubuo ng teksto (habang nagsasagawa ng inference), magsisimula tayo sa isang **prompt**, na ipapadaan sa mga RNN cell upang mabuo ang intermediate state nito, at magsisimula ang pagbuo mula sa estadong ito. Paisa-isang character ang bubuuin natin, at ipapasa ang estado at ang nabuong character sa isa pang RNN cell upang mabuo ang kasunod nito, hanggang sa makabuo tayo ng sapat na dami ng character.

<img src="../../../../../translated_images/tl/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Larawan ng may-akda

## ✍️ Mga pagsasanay: Mga Generatibong Network

Ipagpatuloy ang pag-aaral mo sa mga sumusunod na notebook:

* [Mga Generatibong Network gamit ang PyTorch](GenerativePyTorch.ipynb)
* [Mga Generatibong Network gamit ang TensorFlow](GenerativeTF.ipynb)

## Malambot na pagbuo ng teksto at temperatura

Ang output ng bawat RNN cell ay isang probability distribution ng mga character. Kung palagi nating pipiliin bilang susunod na character sa nabuong teksto ang character na may pinakamataas na probability, madalas na nauulit-ulit ang teksto sa iisang mga pagkakasunod-sunod ng character, gaya ng halimbawang ito:

```
today of the second the company and a second the company ...
```

Gayunman, kung titingnan natin ang probability distribution para sa susunod na character, maaaring hindi malaki ang pagkakaiba ng ilan sa mga pinakamataas na probability; halimbawa, maaaring 0.2 ang probability ng isang character, samantalang 0.19 naman sa isa pa. Halimbawa, kapag hinahanap ang susunod na character sa pagkakasunod-sunod na '*play*', maaari ring maging susunod na character ang alinman sa space o **e** (gaya ng nasa salitang *player*).

Dahil dito, masasabi nating hindi palaging “makatarungang” piliin ang character na may mas mataas na probability, dahil maaari pa ring humantong sa makabuluhang teksto ang pagpili sa pangalawa sa pinakamataas. Mas mainam na **mag-sample ng** mga character mula sa probability distribution na ibinibigay ng output ng network. Maaari rin tayong gumamit ng parameter na tinatawag na **temperatura**, na magpapalapad sa probability distribution kung gusto nating magdagdag ng higit na randomness, o magpapakitid dito kung gusto nating mas piliin ang mga character na may pinakamataas na probability.

Tuklasin kung paano ipinatutupad ang malambot na pagbuo ng teksto sa mga notebook na naka-link sa itaas.

## Konklusyon

Bagaman kapaki-pakinabang na ang pagbuo ng teksto sa sarili nito, nagmumula ang mga pangunahing benepisyo sa kakayahang bumuo ng teksto gamit ang mga RNN mula sa isang paunang feature vector. Halimbawa, ginagamit ang pagbuo ng teksto bilang bahagi ng pagsasalin ng makina (na pagkakasunod-sunod-sa-pagkakasunod-sunod; sa kasong ito, ginagamit ang state vector mula sa *encoder* upang bumuo o *mag-decode ng* isinaling mensahe), o upang bumuo ng tekstuwal na paglalarawan ng isang larawan (kung saan nagmumula ang feature vector sa CNN extractor).

## 🚀 Hamon

Sundin ang ilang aralin sa Microsoft Learn tungkol sa paksang ito

* Pagbuo ng Teksto gamit ang [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Pagsusulit pagkatapos ng aralin](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Pagbabalik-aral at Sariling Pag-aaral

Narito ang ilang artikulong magpapalawak sa iyong kaalaman

* Iba't ibang paraan ng pagbuo ng teksto gamit ang Markov Chain, LSTM at GPT-2: [blog post](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Halimbawa ng pagbuo ng teksto sa [dokumentasyon ng Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Takdang-aralin](lab/README.md)

Nakita na natin kung paano bumuo ng teksto nang paisa-isang character. Sa laboratoryo, susubukan mo ang pagbuo ng teksto sa antas ng salita.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->