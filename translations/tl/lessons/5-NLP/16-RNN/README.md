# Mga Paulit-ulit na Neural Network

## [Pagsusulit bago ang aralin](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Sa mga naunang seksyon, gumamit tayo ng mga mayamang semantikong representasyon ng teksto at isang simpleng linear classifier sa ibabaw ng mga embedding. Kinukuha ng arkitekturang ito ang pinagsama-samang kahulugan ng mga salita sa isang pangungusap, ngunit hindi nito isinasaalang-alang ang **pagkakasunod-sunod** ng mga salita, dahil inaalis ng operasyong pagsasama-sama sa ibabaw ng mga embedding ang impormasyong ito mula sa orihinal na teksto. Dahil hindi kayang imodelo ng mga modelong ito ang pagkakasunod-sunod ng mga salita, hindi nila malulutas ang mas masalimuot o malabong mga gawain gaya ng pagbuo ng teksto o pagsagot sa mga tanong.

Upang makuha ang kahulugan ng pagkakasunod-sunod ng teksto, kailangan nating gumamit ng ibang arkitektura ng neural network na tinatawag na **recurrent neural network**, o RNN. Sa RNN, ipinapasa natin ang pangungusap sa network nang paisa-isang simbolo, at gumagawa ang network ng isang **estado**, na muli nating ipinapasa sa network kasama ng susunod na simbolo.

![RNN](../../../../../translated_images/tl/rnn.27f5c29c53d727b5.webp)

> Larawan mula sa may-akda

Ibinigay ang input sequence ng mga token X<sub>0</sub>,...,X<sub>n</sub>, lumilikha ang RNN ng pagkakasunod-sunod ng mga bloke ng neural network, at sinasanay ang pagkakasunod-sunod na ito mula simula hanggang dulo gamit ang backpropagation. Tumatanggap ang bawat bloke ng network ng pares na (X<sub>i</sub>,S<sub>i</sub>) bilang input, at naglalabas ng S<sub>i+1</sub> bilang resulta. Ang huling estado na S<sub>n</sub> o (ang output na Y<sub>n</sub>) ay ipinapasok sa isang linear classifier upang makuha ang resulta. Iisa ang mga weight ng lahat ng bloke ng network, at sinasanay ang mga ito mula simula hanggang dulo gamit ang isang pagdaan ng backpropagation.

Dahil ipinapasa sa network ang mga vector ng estado na S<sub>0</sub>,...,S<sub>n</sub> natututuhan nito ang mga sunod-sunod na ugnayan sa pagitan ng mga salita. Halimbawa, kapag lumitaw sa pagkakasunod-sunod ang salitang *hindi* maaari nitong matutuhang baligtarin ang ilang elemento sa loob ng vector ng estado, na nagreresulta sa negasyon.

> ✅ Dahil magkakapareho ang mga weight ng lahat ng bloke ng RNN sa larawan sa itaas, maaari ring katawanin ang parehong larawan bilang iisang bloke (sa kanan) na may paulit-ulit na feedback loop, na nagpapasa pabalik sa input ng output state ng network.

## Anatomiya ng isang RNN Cell

Tingnan natin kung paano nakaayos ang isang simpleng RNN cell. Tinatanggap nito ang dating estado na S<sub>i-1</sub> at ang kasalukuyang simbolo na X<sub>i</sub> bilang mga input, at kailangang ilabas nito ang output state na S<sub>i</sub> (at kung minsan, interesado rin tayo sa ibang output na Y<sub>i</sub>, gaya ng sa mga generative network).

May dalawang weight matrix sa loob ng isang simpleng RNN cell: binabago ng isa ang isang input symbol (tawagin natin itong W), at binabago naman ng isa pang matrix ang isang input state (H). Sa ganitong kaso, kinakalkula ang output ng network bilang &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), kung saan &sigma; ang activation function at ang b ay karagdagang bias.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/tl/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Larawan mula sa may-akda

Sa maraming pagkakataon, ipinapadaan muna ang mga input token sa embedding layer bago pumasok sa RNN upang mapababa ang dimensionality. Sa ganitong kaso, kung ang dimensyon ng mga input vector ay *emb_size*, at ang dimensyon ng state vector ay *hid_size* — ang laki ng W ay *emb_size*&times;*hid_size*, at ang laki ng H ay *hid_size*&times;*hid_size*.

## Long Short Term Memory (LSTM)

Isa sa mga pangunahing problema ng mga klasikong RNN ay ang tinatawag na **paglalaho ng mga gradient** na problema. Dahil sinasanay ang mga RNN mula simula hanggang dulo sa iisang pagdaan ng backpropagation, nahihirapan itong ipasa ang error sa mga unang layer ng network, kaya hindi natututuhan ng network ang mga ugnayan sa pagitan ng magkakalayong token. Isang paraan upang maiwasan ang problemang ito ay ang pagpapakilala ng **tahasang pamamahala ng estado** sa pamamagitan ng tinatawag na **mga gate**. May dalawang kilalang arkitektura na ganito: **Long Short Term Memory** (LSTM) at **Gated Relay Unit** (GRU).

![Larawan na nagpapakita ng halimbawa ng long short term memory cell](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Hindi pa matukoy ang pinagmulan ng larawan

Nakaayos ang LSTM Network sa paraang kahalintulad ng RNN, ngunit may dalawang estado na ipinapasa mula sa isang layer papunta sa susunod: ang aktuwal na estado na C, at ang nakatagong vector na H. Sa bawat unit, pinagsasama ang nakatagong vector na H<sub>i</sub> at ang input na X<sub>i</sub>, at kinokontrol ng mga ito ang mangyayari sa estado na C sa pamamagitan ng mga **gate**. Bawat gate ay isang neural network na may sigmoid activation (na may output sa saklaw na [0,1]), na maaaring ituring na bitwise mask kapag pinarami sa vector ng estado. Ang mga sumusunod na gate ay naroon (mula kaliwa pakanan sa larawan sa itaas):

* Ang **forget gate** ay tumatanggap ng nakatagong vector at nagpapasya kung aling mga bahagi ng vector C ang dapat nating kalimutan at alin ang dapat panatilihin.
* Ang **input gate** ay kumukuha ng ilang impormasyon mula sa mga input at nakatagong vector at ipinapasok ito sa estado.
* Ang **output gate** ay nagbabago sa estado sa pamamagitan ng linear layer na may *tanh* activation, pagkatapos ay pumipili ng ilan sa mga bahagi nito gamit ang nakatagong vector na H<sub>i</sub> upang makabuo ng bagong estado na C<sub>i+1</sub>.

Maaaring ituring ang mga bahagi ng estado na C bilang mga flag na maaaring i-on o i-off. Halimbawa, kapag nakatagpo tayo ng pangalang *Alice* sa pagkakasunod-sunod, maaari nating ipalagay na tumutukoy ito sa isang babaeng tauhan, at itaas ang flag sa estado na nagpapahiwatig na may pangngalang pambabae sa pangungusap. Kapag nakatagpo pa tayo ng mga pariralang *at Tom*, itataas naman natin ang flag na nagsasaad na may pangngalang maramihan. Kaya, sa pamamagitan ng pagmamanipula sa estado, maaari nating masubaybayan ang mga katangiang panggramatika ng mga bahagi ng pangungusap.

> ✅ Napakagandang sanggunian ang artikulong ito upang maunawaan ang mga panloob na mekanismo ng LSTM [Pag-unawa sa mga LSTM Network](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) ni Christopher Olah.

## Bidirectional at Multilayer na mga RNN

Tinalakay natin ang mga recurrent network na gumagana sa iisang direksyon, mula sa simula ng isang sequence hanggang sa dulo. Mukha itong natural dahil kahawig ito ng paraan ng pagbasa at pakikinig natin sa pananalita. Gayunman, dahil sa maraming praktikal na kaso ay may random access tayo sa input sequence, maaaring makabuluhang patakbuhin ang recurrent computation sa parehong direksyon. Ang tawag sa mga network na ito ay **bidirectional** na mga RNN. Kapag gumagamit ng bidirectional network, kailangan natin ng dalawang nakatagong vector ng estado, tig-isa para sa bawat direksyon.

May ilang padron na nakukuha sa loob ng isang sequence ang isang recurrent network, direksyunal man ito o bidirectional, at naitatago ang mga ito sa isang vector ng estado o ipinapasa sa output. Gaya ng mga convolutional network, maaari tayong bumuo ng isa pang recurrent layer sa ibabaw ng unang layer upang makuha ang mas mataas na antas ng mga padron at buuin ang mga ito mula sa mga padron sa mababang antas na nakuha ng unang layer. Dito nagmumula ang konsepto ng **multi-layer RNN** na binubuo ng dalawa o higit pang recurrent network, kung saan ipinapasa sa susunod na layer bilang input ang output ng naunang layer.

![Larawan ng isang Multilayer long-short-term-memory RNN](../../../../../translated_images/tl/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Larawan mula sa [napakagandang post na ito](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) ni Fernando López*

## ✍️ Mga Ehersisyo: Embeddings

Ipagpatuloy ang pag-aaral mo sa mga sumusunod na notebook:

* [Mga RNN gamit ang PyTorch](RNNPyTorch.ipynb)
* [Mga RNN gamit ang TensorFlow](RNNTF.ipynb)

## Konklusyon

Sa yunit na ito, nakita natin na magagamit ang mga RNN para sa pag-uuri ng sequence, ngunit marami pa talaga silang kayang gawin, gaya ng pagbuo ng teksto, pagsasalin ng makina, at iba pa. Tatalakayin natin ang mga gawaing iyon sa susunod na yunit.

## 🚀 Hamon

Magbasa ng ilang babasahin tungkol sa mga LSTM at pag-isipan ang mga aplikasyon ng mga ito:

- [Grid Long Short-Term Memory](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Ipakita, Ituon, at Isalaysay: Paglalagay ng Caption sa Larawang Neural
Pagbuo gamit ang Visual Attention](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Pagsusulit pagkatapos ng aralin](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Pagrepaso at Sariling Pag-aaral

- [Pag-unawa sa mga LSTM Network](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) ni Christopher Olah.

## [Takdang-Aralin: Mga Notebook](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->