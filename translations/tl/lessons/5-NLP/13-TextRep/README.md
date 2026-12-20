# Paglalarawan sa Teksto bilang mga Tensor

## [Pagsusulit bago ang aralin](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Pag-uuri ng Teksto

Sa buong unang bahagi ng seksiyong ito, pagtutuunan natin ng pansin ang **pag-uuri ng teksto** na gawain. Gagamitin natin ang [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) Dataset, na naglalaman ng mga artikulo ng balita tulad ng sumusunod:

* Kategorya: Sci/Tech
* Pamagat: Nanalo ng Grant ang Kumpanya sa Ky. para Pag-aralan ang mga Peptide (AP)
* Nilalaman: AP - Nanalo ng grant ang isang kumpanyang itinatag ng isang mananaliksik sa kimika sa University of Louisville upang bumuo...

Layunin nating uriin ang balita sa isa sa mga kategorya batay sa teksto.

## Paglalarawan sa teksto

Kung nais nating lutasin ang mga gawaing may kinalaman sa Natural Language Processing (NLP) gamit ang mga neural network, kailangan natin ng paraan upang ilarawan ang teksto bilang mga tensor. Kinakatawan na ng mga computer ang mga karakter ng teksto bilang mga numerong tumutugma sa mga font sa iyong screen, gamit ang mga encoding gaya ng ASCII o UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/tl/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Pinagmulan ng larawan](https://www.seobility.net/en/wiki/ASCII)

Bilang mga tao, nauunawaan natin kung ano ang bawat titik **kinakatawan**, at kung paano nagsasama-sama ang lahat ng karakter upang mabuo ang mga salita sa isang pangungusap. Gayunman, walang ganitong pag-unawa ang mga computer sa ganang sarili, kaya kailangang matutuhan ng neural network ang kahulugan habang sinasanay ito.

Samakatuwid, maaari tayong gumamit ng iba't ibang paraan sa paglalarawan ng teksto:

* **Paglalarawan sa antas ng karakter**, kapag inilalarawan natin ang teksto sa pamamagitan ng pagturing sa bawat karakter bilang isang numero. Kung mayroon tayong *C* iba't ibang karakter sa korpus ng teksto natin, ang salitang *Hello* ay ilalarawan bilang isang tensor na 5x*C* ang sukat. Katumbas ng isang kolum ng tensor ang bawat titik sa one-hot encoding.
* **Paglalarawan sa antas ng salita**, kung saan bubuo tayo ng **bokabularyo** ng lahat ng salita sa teksto natin, at pagkatapos ay ilalarawan ang mga salita gamit ang one-hot encoding. Medyo mas mainam ang paraang ito dahil walang gaanong kahulugan ang bawat titik sa sarili nito, kaya pinapasimple natin ang gawain ng neural network sa pamamagitan ng paggamit ng mga konseptong semantiko sa mas mataas na antas—mga salita. Gayunman, dahil malaki ang diksyunaryo, kailangan nating harapin ang mga kalat-kalat na tensor na may napakaraming dimensiyon.

Anuman ang paraan ng paglalarawan, kailangan muna nating gawing sunod-sunod na **token**, ang teksto; maaaring karakter, salita, o kung minsan ay bahagi pa nga ng salita ang bawat token. Pagkatapos, iko-convert natin ang token sa isang numero, karaniwan sa pamamagitan ng paggamit ng **bokabularyo**, at maipapasok ang numerong ito sa isang neural network gamit ang one-hot encoding.

## Mga N-Gram

Sa natural na wika, sa konteksto lamang matutukoy ang eksaktong kahulugan ng mga salita. Halimbawa, lubhang magkaiba ang kahulugan ng *neural network* at *fishing network* Isa sa mga paraan upang maisaalang-alang ito ay buuin ang ating modelo batay sa mga pares ng salita, at ituring ang bawat pares bilang hiwalay na token sa bokabularyo. Sa ganitong paraan, ang pangungusap na *Gusto kong mangisda* ay ilalarawan bilang sumusunod na pagkakasunod-sunod ng mga token: *Gusto ko*, *ko mangisda*, *mangisda sa*, *sa lawa*. Ang problema sa paraang ito ay lumalaki nang husto ang laki ng diksyunaryo, at ang mga kombinasyong gaya ng *mangisda sa lawa* at *mamili sa tindahan* ay kinakatawan ng magkakaibang token na walang pagkakatulad sa semantika, kahit pareho ang pandiwa.  

Sa ilang pagkakataon, maaari rin nating isaalang-alang ang paggamit ng mga tri-gram—mga kombinasyon ng tatlong salita. Kaya madalas tawaging **n-gram**. ang paraang ito. Makabuluhan ding gumamit ng mga n-gram sa paglalarawan sa antas ng karakter; sa ganitong kaso, halos katumbas ng iba't ibang pantig ang mga n-gram.

## Bag-of-Words at TF/IDF

Sa paglutas ng mga gawaing gaya ng pag-uuri ng teksto, kailangan nating mailarawan ang teksto bilang isang vector na may nakapirming laki, na gagamitin natin bilang input sa panghuling dense classifier. Isa sa mga pinakasimpleng paraan para gawin ito ay pagsamahin ang mga indibidwal na paglalarawan ng salita, halimbawa, sa pamamagitan ng pagdaragdag sa mga ito. Kung pagsasamahin natin sa pamamagitan ng pagdaragdag ang mga one-hot encoding ng bawat salita, makakakuha tayo ng vector ng mga frequency na nagpapakita kung ilang beses lumilitaw ang bawat salita sa teksto. Tinatawag na **bag of words** (BoW).

<img src="../../../../../translated_images/tl/bow.3811869cff59368d.webp" width="90%"/>

> Larawan ng may-akda

Sa diwa nito, ipinapakita ng BoW kung aling mga salita ang lumilitaw sa teksto at kung gaano kadalas lumilitaw ang mga ito, na maaaring magpahiwatig nang mabuti kung tungkol saan ang teksto. Halimbawa, malamang na may mga salitang gaya ng *presidente* at *bansa*, sa isang artikulo ng balita tungkol sa politika, samantalang maaaring may mga salitang gaya ng *collider*, *natuklasan*, sa isang publikasyong pang-agham, at iba pa. Kaya sa maraming pagkakataon, mahusay na panukat ng nilalaman ng teksto ang mga frequency ng salita.

Ang problema sa BoW ay may ilang karaniwang salita, gaya ng *at*, *ay*, at iba pa, na lumilitaw sa karamihan ng mga teksto at may pinakamataas na frequency, kaya natatabunan ang mga salitang talagang mahalaga. Maaari nating bawasan ang halaga ng mga salitang ito sa pamamagitan ng pagsasaalang-alang sa dalas ng paglitaw ng mga salita sa buong koleksiyon ng dokumento. Ito ang pangunahing ideya sa likod ng paraang TF/IDF, na tinatalakay nang mas detalyado sa mga notebook na kasama sa araling ito.

Gayunman, hindi lubos na maisasaalang-alang ng mga pamamaraang ito ang **semantika** ng teksto. Kailangan natin ng mas mahuhusay na modelo ng neural network para magawa ito, at tatalakayin natin ang mga ito sa susunod na bahagi ng seksiyong ito.

## ✍️ Mga Pagsasanay: Paglalarawan sa Teksto

Ipagpatuloy ang pag-aaral mo gamit ang mga sumusunod na notebook:

* [Paglalarawan sa Teksto gamit ang PyTorch](TextRepresentationPyTorch.ipynb)
* [Paglalarawan sa Teksto gamit ang TensorFlow](TextRepresentationTF.ipynb)

## Konklusyon

Sa ngayon, pinag-aralan na natin ang mga teknik na nagbibigay ng bigat batay sa dalas ng paglitaw ng iba't ibang salita. Gayunman, hindi nila nailalarawan ang kahulugan o pagkakasunod-sunod. Gaya ng sinabi ng tanyag na dalubwika na si J. R. Firth noong 1935, "Ang buong kahulugan ng isang salita ay laging nakabatay sa konteksto, at hindi dapat seryosohin ang anumang pag-aaral sa kahulugan na hiwalay sa konteksto." Sa bandang huli ng kurso, matututuhan natin kung paano kunin mula sa teksto ang impormasyong nakabatay sa konteksto gamit ang pagmomodelo ng wika.

## 🚀 Hamon

Subukan ang ilan pang pagsasanay gamit ang bag-of-words at iba't ibang modelo ng datos. Baka makakuha ka ng inspirasyon mula sa [paligsahan sa Kaggle na ito](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Pagsusulit pagkatapos ng aralin](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Pagbabalik-aral at Sariling Pag-aaral

Sanayin ang mga kasanayan mo sa text embedding at mga teknik na bag-of-words sa [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Takdang-Aralin: Mga Notebook](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->