# Pag-uuri sa Maraming Klase Gamit ang Perceptron

Takdang-aralin sa laboratoryo mula sa [Kurikulum ng AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Gawain

Gamit ang code na ginawa natin sa araling ito para sa binary classification ng mga sulat-kamay na digit ng MNIST, gumawa ng classifier na kayang kumilala ng anumang digit. Kalkulahin ang katumpakan ng pag-uuri sa training at test dataset, at i-print ang confusion matrix.

## Mga Pahiwatig

1. Para sa bawat digit, gumawa ng dataset para sa binary classifier ng “digit na ito laban sa lahat ng iba pang digit”
1. Magsanay ng 10 magkakaibang perceptron para sa binary classification (tig-iisa para sa bawat digit)
1. Magtakda ng function na mag-uuri sa isang input na digit

> **Pahiwatig**: Kung pagsasamahin natin ang mga weight ng lahat ng 10 perceptron sa iisang matrix, mailalapat natin ang lahat ng 10 perceptron sa mga input na digit sa pamamagitan ng iisang matrix multiplication. Matutukoy ang pinakamalamang na digit sa pamamagitan lamang ng paglalapat ng `argmax` operasyon sa output.

## Pagsisimula ng Notebook

Simulan ang laboratoryo sa pamamagitan ng pagbukas ng [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->