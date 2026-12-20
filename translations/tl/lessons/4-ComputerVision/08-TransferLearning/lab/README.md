# Pag-uuri ng mga Alagang Hayop ng Oxford gamit ang Transfer Learning

Takdang-aralin sa laboratoryo mula sa [Kurikulum ng AI para sa mga Baguhan](https://github.com/microsoft/ai-for-beginners).

## Gawain

Isipin na kailangan mong bumuo ng isang application para sa isang pet nursery upang itala ang lahat ng alagang hayop. Isa sa magagandang tampok ng application na ito ay ang awtomatikong pagtukoy sa lahi ng alagang hayop mula sa isang litrato. Sa takdang-araling ito, gagamit tayo ng transfer learning upang uriin ang mga larawan ng mga totoong alagang hayop mula sa [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) na dataset ng mga alagang hayop.

## Ang Dataset

Gagamitin natin ang orihinal na [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) na dataset ng mga alagang hayop, na naglalaman ng 37 magkakaibang lahi ng aso at pusa.

Para i-download ang dataset, gamitin ang snippet ng code na ito:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Pagsisimula ng Notebook

Simulan ang laboratoryo sa pamamagitan ng pagbukas ng [OxfordPets.ipynb](OxfordPets.ipynb)

## Pangunahing Aral

Dahil sa transfer learning at mga paunang sinanay na network, medyo madali nating malulutas ang mga problema sa pag-uuri ng mga larawan sa totoong mundo. Gayunpaman, mahusay ang mga paunang sinanay na network sa mga larawang magkakahawig, at kung magsisimula tayong uriin ang mga larawang ibang-iba ang uri (hal., mga medikal na larawan), malamang na mas mahihina ang makuha nating resulta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->