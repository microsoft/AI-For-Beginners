# Uainishaji wa Nyuso za Wanyama Vipenzi

Zoezi la maabara kutoka kwa [Mtaala wa AI kwa Wanaoanza](https://github.com/microsoft/ai-for-beginners).

## Kazi

Fikiria unahitaji kutengeneza programu ya kitalu cha wanyama vipenzi ili kuweka kumbukumbu za wanyama wote. Mojawapo ya vipengele muhimu vya programu hiyo itakuwa kugundua aina ya mnyama kiotomatiki kutokana na picha. Hili linaweza kufanywa kwa mafanikio kwa kutumia mitandao ya neva.

Unahitaji kufunza mtandao wa neva wa konvolusheni ili kuainisha aina mbalimbali za paka na mbwa ukitumia **Pet Faces** seti ya data.

## Seti ya Data

Tutatumia [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), ambayo ina picha za aina 37 tofauti za mbwa na paka.

![Seti ya data tutakayoshughulikia](../../../../../../translated_images/sw/data.50b2a9d5484bdbf0.webp)

Ili kupakua seti ya data, tumia kipande hiki cha msimbo:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Kumbuka:** Picha za Oxford-IIIT Pet Dataset zimepangwa kulingana na majina ya faili (k.m., `Abyssinian_1.jpg`, `Bengal_2.jpg`). Daftari lina msimbo wa kupanga picha hizi katika folda ndogo maalumu kwa kila aina ili kurahisisha uainishaji.

## Kuanzisha Daftari

Anza maabara kwa kufungua [PetFaces.ipynb](PetFaces.ipynb)

## Mambo Muhimu

Umetatua tatizo changamano kiasi la uainishaji wa picha kuanzia mwanzo! Kulikuwa na madarasa mengi kiasi, na bado uliweza kupata usahihi unaokubalika! Pia ina maana kupima usahihi wa top-k, kwa sababu ni rahisi kuchanganya baadhi ya madarasa ambayo hata kwa wanadamu hayaonekani kuwa tofauti wazi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->