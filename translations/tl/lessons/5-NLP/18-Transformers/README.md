# Mga Mekanismo ng Atensyon at mga Transformer

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Isa sa pinakamahahalagang problema sa larangan ng NLP ay **pagsasalin ng makina**, isang mahalagang gawaing pinagbabatayan ng mga tool gaya ng Google Translate. Sa bahaging ito, pagtutuunan natin ng pansin ang pagsasalin ng makina o, sa mas pangkalahatan, ang anumang *sequence-to-sequence* gawain (na tinatawag ding **sentence transduction**).

Sa mga RNN, ipinapatupad ang sequence-to-sequence gamit ang dalawang recurrent network, kung saan ang isang network, ang **encoder**, ay nagko-compress ng input sequence bilang isang hidden state, samantalang ang isa pang network, ang **decoder**, ay naglaladlad sa hidden state na ito upang maging isinaling resulta. May ilang problema sa paraang ito:

* Nahihirapang tandaan ng huling state ng encoder network ang simula ng pangungusap, kaya hindi maganda ang kalidad ng modelo para sa mahahabang pangungusap
* Pare-pareho ang epekto ng lahat ng salita sa isang sequence sa resulta. Gayunman, sa aktuwal, kadalasang mas malaki ang epekto ng ilang partikular na salita sa input sequence sa mga sunod-sunod na output kaysa sa iba.

**Nagbibigay ang mga mekanismo ng atensyon** ng paraan para timbangin ang kontekstuwal na epekto ng bawat input vector sa bawat hula ng output ng RNN. Ipinapatupad ito sa pamamagitan ng paggawa ng mga shortcut sa pagitan ng mga intermediate state ng input RNN at output RNN. Sa ganitong paraan, kapag bumubuo ng output symbol na y<sub>t</sub>, isasaalang-alang natin ang lahat ng input hidden state na h<sub>i</sub>, na may magkakaibang weight coefficient &alpha;<sub>t,i</sub>.

![Larawang nagpapakita ng encoder/decoder model na may additive attention layer](../../../../../translated_images/tl/encoder-decoder-attention.7a726296894fb567.webp)

> Ang encoder-decoder model na may additive attention mechanism mula sa [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), na sinipi mula sa [blog post na ito](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Ang attention matrix {&alpha;<sub>i,j</sub>} ay kakatawan sa antas ng papel ng ilang input na salita sa pagbuo ng isang partikular na salita sa output sequence. Narito sa ibaba ang isang halimbawa ng ganitong matrix:

![Larawan ng halimbawang alignment na natagpuan ng RNNsearch-50, mula sa Bahdanau - arviz.org](../../../../../translated_images/tl/bahdanau-fig3.09ba2d37f202a6af.webp)

> Larawan mula sa [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Fig.3)

Malaki ang naging ambag ng mga mekanismo ng atensyon sa kasalukuyan o halos kasalukuyang state of the art sa NLP. Gayunman, lubhang pinapataas ng pagdaragdag ng atensyon ang bilang ng mga parameter ng modelo, na nagdulot ng mga problema sa pag-scale ng mga RNN. Isang pangunahing limitasyon sa pag-scale ng mga RNN ay dahil sa recurrent na katangian ng mga modelo, mahirap i-batch at i-parallelize ang pagsasanay. Sa isang RNN, kailangang iproseso nang sunod-sunod ang bawat elemento ng sequence, kaya hindi ito madaling ma-parallelize.

![Binabasa ng encoder ang mga karakter na Tsino habang inilalabas ng decoder ang pariralang Ingles na “Knowledge is power.”](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Larawan mula sa [Blog ng Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Ang pagsasama ng mga mekanismo ng atensyon sa limitasyong ito ang humantong sa paglikha ng mga Transformer model na alam at ginagamit natin ngayon, mula sa BERT (2018) hanggang sa pamilya ng malalaking language model na GPT.

## Mga Transformer model

Isa sa mga pangunahing ideya sa likod ng mga transformer ay iwasan ang sunod-sunod na katangian ng mga RNN at gumawa ng modelong maaaring i-parallelize habang sinasanay. Nakakamit ito sa pamamagitan ng pagpapatupad ng dalawang ideya:

* positional encoding
* paggamit ng self-attention mechanism para makuha ang mga pattern sa halip na mga RNN (o mga CNN) (kaya pinamagatan ang papel na nagpapakilala sa mga transformer na *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Positional Encoding/Embedding

Ganito ang ideya ng positional encoding. 
1. Kapag gumagamit ng mga RNN, kinakatawan ang relatibong posisyon ng mga token sa bilang ng mga hakbang, kaya hindi na kailangang katawanin ito nang tahasan. 
2. Gayunman, kapag lumipat tayo sa atensyon, kailangan nating malaman ang relatibong posisyon ng mga token sa loob ng isang sequence. 
3. Para makuha ang positional encoding, dinaragdagan natin ang sequence ng mga token ng sequence ng mga posisyon ng mga token sa sequence (ibig sabihin, isang sequence ng mga numerong 0, 1, 2, ...; nagsisimulang magbilang sa 1 ang larawan sa ibaba, at pareho lang ang bisa nito).
4. Pagkatapos, pinagsasama natin ang posisyon ng token at ang vector embedding ng token. Para gawing vector ang posisyon (integer) , maaari tayong gumamit ng iba't ibang paraan:

* Trainable embedding, na katulad ng token embedding. Ito ang paraang isasaalang-alang natin dito. Naglalapat tayo ng mga embedding layer sa mga token at sa mga posisyon ng mga ito, na nagreresulta sa mga embedding vector na magkakapareho ang dimensyon at saka natin pinagsasama sa pamamagitan ng pagdaragdag.
* Fixed position encoding function, gaya ng iminungkahi sa orihinal na papel.

<img src="../../../../../translated_images/tl/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Larawan ng may-akda

Sa pamamagitan ng positional embedding, parehong na-e-embed ang orihinal na token at ang posisyon nito sa loob ng sequence.

### Multi-Head Self-Attention

Sunod, kailangan nating makuha ang ilang pattern sa loob ng ating sequence. Para magawa ito, gumagamit ang mga transformer ng **self-attention** mechanism, na sa esensiya ay atensyong inilalapat sa parehong sequence bilang input at output. Sa paggamit ng self-attention, naisasama natin sa pagsasaalang-alang ang **konteksto** sa loob ng pangungusap, at nakikita natin kung aling mga salita ang magkakaugnay. Halimbawa, nakikita nito kung aling mga salita ang tinutukoy ng mga coreference, gaya ng *it*, at naisasama rin sa pagsasaalang-alang ang konteksto:

![Sa “The animal didn't cross the street because it was too tired,” pinakamalakas ang atensyon mula sa “it” sa “animal.” Kapag pinalitan ang “tired” ng “wide,” pinakamalakas naman ito sa “street.”](../../../../../translated_images/tl/CoreferenceResolution.861924d6d384a7d6.webp)

> Larawan mula sa [Google Blog](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Sa mga transformer, ginagamit natin ang **Multi-Head Attention** para mabigyan ang network ng kakayahang makakuha ng ilang magkakaibang uri ng dependency, halimbawa, ugnayan ng mga salita sa maikli at mahabang panahon, co-reference o iba pa, atbp.

[TensorFlow Notebook](TransformersTF.ipynb) ay naglalaman ng mas marami pang detalye tungkol sa pagpapatupad ng mga transformer layer.

### Encoder-Decoder Attention

Sa mga transformer, ginagamit ang atensyon sa dalawang lugar:

* Para makuha ang mga pattern sa loob ng input text gamit ang self-attention
* Para magsagawa ng pagsasalin ng sequence—ito ang attention layer sa pagitan ng encoder at decoder.

Halos kapareho ng attention mechanism na ginagamit sa mga RNN ang encoder-decoder attention, gaya ng inilarawan sa simula ng bahaging ito. Ipinapaliwanag ng animated na diagram na ito ang papel ng encoder-decoder attention.

![Animated GIF na nagpapakita kung paano isinasagawa ang mga pagsusuri sa mga transformer model.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Dahil hiwalay na minamapa ang bawat posisyon ng input sa bawat posisyon ng output, mas mahusay mag-parallelize ang mga transformer kaysa sa mga RNN, kaya nakakagawa ng mas malalaki at mas malawak ang kakayahang mga language model. Magagamit ang bawat attention head para matutuhan ang iba't ibang ugnayan ng mga salita na nagpapahusay sa mga kasunod na gawain sa Natural Language Processing.

## BERT

**Ang BERT** (Bidirectional Encoder Representations from Transformers) ay isang napakalaking multi-layer transformer network na may 12 layer para sa *BERT-base*, at 24 para sa *BERT-large*. Paunang sinasanay ang modelo gamit ang malaking korpus ng tekstong datos (WikiPedia + mga aklat) sa pamamagitan ng unsupervised training (sa paghula sa mga nakamaskarang salita sa isang pangungusap). Sa paunang pagsasanay, nakakakuha ang modelo ng malawak na pag-unawa sa wika, na maaari nang gamitin sa iba pang dataset sa pamamagitan ng fine-tuning. Tinatawag ang prosesong ito na **transfer learning**.

![Tumatanggap ang BERT ng pangungusap na may nakamaskarang salita at hinuhulaan ang salita mula sa output sa nakamaskarang posisyon.](../../../../../translated_images/tl/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Larawan [pinagmulan](http://jalammar.github.io/illustrated-bert/)

## ✍️ Mga ehersisyo: Transformers

Ipagpatuloy ang pag-aaral gamit ang mga sumusunod na notebook:

* [Transformers sa PyTorch](TransformersPyTorch.ipynb)
* [Transformers sa TensorFlow](TransformersTF.ipynb)

## Konklusyon

Sa araling ito, natutuhan mo ang tungkol sa mga Transformer at mekanismo ng atensyon, na pawang mahahalagang tool sa toolbox ng NLP. Maraming baryasyon ng mga arkitektura ng Transformer, kabilang ang BERT, DistilBERT, BigBird, GPT at iba pa, na maaaring i-fine-tune. Ang [HuggingFace package](https://github.com/huggingface/) ay nagbibigay ng repository para sa pagsasanay ng marami sa mga arkitekturang ito gamit ang PyTorch. Hindi na sinusuportahan ng Transformers v5 ang TensorFlow, kaya ang [TensorFlow notebook](TransformersTF.ipynb) ay nagpapatupad ng transformer block gamit ang Keras at hindi gumagamit ng mga modelo ng Hugging Face.

## 🚀 Hamon

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Pagbabalik-aral at Sariling Pag-aaral

* [Blog post](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), na nagpapaliwanag sa klasikong papel na [Attention is all you need](https://arxiv.org/abs/1706.03762) tungkol sa mga transformer.
* [Serye ng mga blog post](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) tungkol sa mga transformer, na nagpapaliwanag nang detalyado sa arkitektura.

## [Takdang-aralin](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->