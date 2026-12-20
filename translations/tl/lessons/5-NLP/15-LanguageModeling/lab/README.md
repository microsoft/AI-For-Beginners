# Pagsasanay ng Skip-Gram Model

Takdang-Aralin sa Laboratoryo mula sa [Kurikulum ng AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Gawain

Sa lab na ito, hinahamon ka naming magsanay ng Word2Vec model gamit ang paraang Skip-Gram. Magsanay ng network na may embedding upang mahulaan ang mga katabing salita sa isang window na may lapad na $N$-token gamit ang Skip-Gram. Maaari mong gamitin ang [code mula sa araling ito](../CBoW-TF.ipynb), at bahagyang baguhin ito.

## Ang Dataset

Maaari kang gumamit ng anumang aklat. Marami kang makikitang libreng teksto sa [Project Gutenberg](https://www.gutenberg.org/), halimbawa, narito ang direktang link sa [Alice's Adventures in Wonderland](https://www.gutenberg.org/files/11/11-0.txt)) ni Lewis Carroll. O maaari mong gamitin ang mga dula ni Shakespeare, na makukuha mo gamit ang sumusunod na code:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Magsiyasat!

Kung may oras ka at gusto mong mas malalim na pag-aralan ang paksa, subukang siyasatin ang ilang bagay:

* Paano naaapektuhan ng laki ng embedding ang mga resulta?
* Paano naaapektuhan ng iba't ibang estilo ng teksto ang resulta?
* Pumili ng ilang uri ng salitang lubhang magkakaiba at ang mga kasingkahulugan ng mga ito, kunin ang mga representasyong vector ng mga ito, gamitin ang PCA upang bawasan ang mga dimensyon sa 2, at iguhit ang mga ito sa 2D na espasyo. May nakikita ka bang mga pattern?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->