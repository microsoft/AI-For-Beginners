# Pag-uuri ng mga Mukha ng Alagang Hayop

Gawain sa Laboratoryo mula sa [Kurikulum ng AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Gawain

Ipagpalagay na kailangan mong bumuo ng isang application para sa nursery ng mga alagang hayop upang maitala ang lahat ng alaga. Isa sa magagandang katangian ng application na ito ay ang awtomatikong pagtukoy sa lahi batay sa isang litrato. Matagumpay itong magagawa gamit ang mga neural network.

Kailangan mong sanayin ang isang convolutional neural network upang uriin ang iba't ibang lahi ng pusa at aso gamit ang **Pet Faces** na dataset.

## Ang Dataset

Gagamitin natin ang [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), na naglalaman ng mga larawan ng 37 iba't ibang lahi ng aso at pusa.

![Ang dataset na gagamitin natin](../../../../../../translated_images/tl/data.50b2a9d5484bdbf0.webp)

Upang i-download ang dataset, gamitin ang code snippet na ito:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Tandaan:** Nakaayos ayon sa pangalan ng file ang mga larawan sa Oxford-IIIT Pet Dataset (hal. `Abyssinian_1.jpg`, `Bengal_2.jpg`). May code sa notebook na nag-aayos sa mga larawang ito sa mga subdirectory ayon sa lahi upang mapadali ang pag-uuri.

## Pagsisimula ng Notebook

Simulan ang laboratoryo sa pamamagitan ng pagbukas sa [PetFaces.ipynb](PetFaces.ipynb)

## Mga Natutuhan

Nalutas mo mula sa simula ang isang medyo masalimuot na problema sa pag-uuri ng larawan! Marami ang mga klase, at nagawa mo pa ring makakuha ng katanggap-tanggap na katumpakan! Makatuwiran ding sukatin ang katumpakan sa top-k, dahil madaling mapagkamalan ang ilang klase na hindi malinaw na naiiba kahit sa mga tao.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->