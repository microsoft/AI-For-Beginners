# Mga Embedding

## [Pagsusulit bago ang lektura](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Noong nagsasanay tayo ng mga classifier batay sa BoW o TF/IDF, gumamit tayo ng mga high-dimensional na bag-of-words vector na may habang `vocab_size`, at tahasan tayong nagko-convert mula sa mga low-dimensional na positional representation vector tungo sa sparse na one-hot representation. Gayunman, hindi matipid sa memory ang one-hot na representasyong ito. Bukod dito, itinuturing na magkakahiwalay ang bawat salita; ibig sabihin, hindi naipapakita ng mga one-hot encoded vector ang pagkakahawig ng kahulugan ng mga salita.

Ang ideya ng **embedding** ay katawanin ang mga salita gamit ang mas mababang-dimensional at dense na mga vector na kahit paano ay nagpapakita ng kahulugan ng isang salita. Tatalakayin natin sa susunod kung paano bumuo ng mga makabuluhang word embedding, pero sa ngayon, isipin na lang ang mga embedding bilang paraan para bawasan ang dimensionality ng vector ng isang salita.

Kaya, tatanggap ang embedding layer ng isang salita bilang input at maglalabas ng output vector na may tinukoy na sukat `embedding_size`. Sa isang banda, kahawig na kahawig ito ng isang `Linear` layer, pero sa halip na tumanggap ng one-hot encoded vector, maaari itong tumanggap ng numero ng salita bilang input, kaya naiiwasan nating gumawa ng malalaking one-hot-encoded vector.

Sa paggamit ng embedding layer bilang unang layer sa classifier network natin, maaari tayong lumipat mula sa bag-of-words tungo sa **embedding bag** na modelo, kung saan iko-convert muna natin ang bawat salita sa teksto natin tungo sa katumbas nitong embedding, at pagkatapos ay kakalkulahin ang pinagsama-samang halaga ng lahat ng embedding na iyon, gaya ng `sum`, `average` o `max`.  

![Larawan ng isang embedding classifier para sa limang salita sa isang sequence.](../../../../../translated_images/tl/embedding-classifier-example.b77f021a7ee67eee.webp)

> Larawan ng may-akda

## ✍️ Mga Ehersisyo: Mga Embedding

Ipagpatuloy ang pag-aaral mo sa mga sumusunod na notebook:
* [Mga Embedding gamit ang PyTorch](EmbeddingsPyTorch.ipynb)
* [Mga Embedding gamit ang TensorFlow](EmbeddingsTF.ipynb)

## Mga Semantic Embedding: Word2Vec

Bagaman natutunan ng embedding layer na imapa ang mga salita sa representasyong vector, hindi naman nangangahulugang may gaanong semantikong kahulugan ang representasyong ito. Mainam sanang matuto ng representasyong vector kung saan magkalapit ang mga vector ng magkakatulad na salita o kasingkahulugan batay sa ilang distansya ng vector (hal., distansyang Euclidean).

Para magawa iyon, kailangan nating paunang sanayin ang embedding model natin sa isang malaking koleksiyon ng teksto sa isang partikular na paraan. Ang isang paraan ng pagsasanay ng mga semantic embedding ay tinatawag na [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Nakabatay ito sa dalawang pangunahing arkitektura na ginagamit upang makagawa ng distributed na representasyon ng mga salita:

 - **Continuous bag-of-words** (CBoW) — sa arkitekturang ito, sinasanay natin ang modelo na hulaan ang isang salita batay sa kontekstong nakapaligid dito. Kung ibinigay ang ngram $(W_{-2},W_{-1},W_0,W_1,W_2)$, layunin ng modelo na hulaan ang $W_0$ mula sa $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** binabaligtad ang gawain ng CBoW: ginagamit nito ang kasalukuyang salita upang hulaan ang mga salitang nasa nakapaligid na konteksto nito.

Mas mabilis ang CBoW, samantalang mas mabagal ang skip-gram, pero mas mahusay itong kumatawan sa mga salitang hindi madalas gamitin.

![Larawan ng mga algorithm na CBoW at Skip-Gram na nagko-convert ng mga salita tungo sa mga vector.](../../../../../translated_images/tl/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Larawan mula sa [artikulong ito](https://arxiv.org/pdf/1301.3781.pdf)

Maaari ring gamitin ang mga paunang sinanay na embedding ng Word2Vec (kasama ng iba pang katulad na modelo, gaya ng GloVe,) bilang pamalit sa embedding layer sa mga neural network. Gayunman, kailangan nating asikasuhin ang mga bokabularyo, dahil malamang na iba ang bokabularyong ginamit sa paunang pagsasanay ng Word2Vec/at GloVe sa bokabularyo ng corpus ng teksto natin. Tingnan ang mga Notebook sa itaas para malaman kung paano malulutas ang problemang ito.

## Mga Contextual Embedding

Isang pangunahing limitasyon ng mga tradisyonal na paunang sinanay na embedding representation gaya ng Word2Vec ay ang problema sa pagtukoy sa kahulugan ng salita batay sa konteksto. Bagaman nakakakuha ng ilang kahulugan ng mga salita sa konteksto ang mga paunang sinanay na embedding, isinasama sa iisang embedding ang lahat ng posibleng kahulugan ng isang salita. Maaari itong magdulot ng mga problema sa mga susunod na modelo, dahil maraming salita, gaya ng 'play', ang may iba't ibang kahulugan depende sa kontekstong pinaggagamitan ng mga ito.

Halimbawa, magkaiba ang kahulugan ng salitang 'play' sa dalawang pangungusap na ito:

- Nanood ako ng isang **dula** sa teatro.
- Gustong **makipaglaro** ni John sa mga kaibigan niya.

Kinakatawan ng mga paunang sinanay na embedding sa itaas ang dalawang kahulugang ito ng salitang 'play' gamit ang iisang embedding. Para malampasan ang limitasyong ito, kailangan nating bumuo ng mga embedding batay sa **language model**, na sinanay sa malaking corpus ng teksto at *nakaaalam* kung paano pagsamahin ang mga salita sa iba't ibang konteksto. Hindi saklaw ng tutorial na ito ang pagtalakay sa mga contextual embedding, pero babalikan natin ang mga ito kapag pinag-uusapan na natin ang mga language model sa bandang huli ng kurso.

## Konklusyon

Sa araling ito, natuklasan mo kung paano bumuo at gumamit ng mga embedding layer sa TensorFlow at Pytorch upang mas maipakita ang mga kahulugang semantiko ng mga salita.

## 🚀 Hamon

Ginamit ang Word2Vec sa ilang kawili-wiling aplikasyon, kabilang ang pagbuo ng mga liriko ng kanta at tula. Tingnan ang [artikulong ito](https://www.politetype.com/blog/word2vec-color-poems) na nagpapaliwanag kung paano ginamit ng may-akda ang Word2Vec upang bumuo ng tula. Panoorin din ang [video na ito ni Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) para malaman ang ibang paliwanag sa paraang ito. Pagkatapos, subukang gamitin ang mga paraang ito sa sarili mong corpus ng teksto, marahil mula sa Kaggle.

## Opsyonal na Karagdagang Gawain: Ihambing ang mga Embedding sa Sarili Mong Computer

Kung gusto mong makita ang isang modernong embedding model na katabi ng karaniwang bag of words, subukan ang opsyonal na [Paghahambing ng mga Embedding gamit ang Lokal na Modelo](../../X-Extras/X4-Embeddings/README.md) lab. Nagpapatakbo ito ng maliit na modelo gamit ang Foundry Local sa sarili mong computer, hindi nangangailangan ng account o key, at nagda-download ng humigit-kumulang 495 MB kung sasang-ayon ka. Walang ibang bahagi ng kurso ang nakadepende rito.

## [Pagsusulit pagkatapos ng lektura](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Pagbabalik-aral at Sariling Pag-aaral

Basahin ang artikulong ito tungkol sa Word2Vec: [Mahusay na Pagtatantiya ng mga Representasyon ng Salita sa Vector Space](https://arxiv.org/pdf/1301.3781.pdf)

## [Takdang-aralin: Mga Notebook](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->