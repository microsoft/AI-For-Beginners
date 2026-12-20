# Miundo ya CNN Inayojulikana Sana

### VGG-16

VGG-16 ni mtandao uliofikia usahihi wa 92.7% katika uainishaji wa ImageNet wa top-5 mwaka 2014. Una muundo ufuatao wa tabaka:

![Tabaka za ImageNet](../../../../../translated_images/sw/vgg-16-arch1.d901a5583b3a51ba.webp)

Kama unavyoona, VGG hufuata usanifu wa jadi wa piramidi, ambao ni mfululizo wa tabaka za convolution na pooling.

![Piramidi ya ImageNet](../../../../../translated_images/sw/vgg-16-arch.64ff2137f50dd49f.webp)

> Picha kutoka [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet ni familia ya miundo iliyopendekezwa na Microsoft Research mwaka 2015. Wazo kuu la ResNet ni kutumia **vizuizi vya mabaki**:

<img src="../../../../../translated_images/sw/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Picha kutoka [makala hii](https://arxiv.org/pdf/1512.03385.pdf)

Sababu ya kutumia upitishaji wa utambulisho ni kuifanya tabaka yetu itabiri **tofauti** kati ya matokeo ya tabaka lililotangulia na matokeo ya residual block - hivyo basi jina *mabaki*. Vizuizi hivi ni rahisi zaidi kufunza, na mtu anaweza kujenga mitandao yenye kina kikubwa sana kwa kuweka vingi vya vizuizi hivi mfululizo (aina zinazotumika zaidi ni ResNet-50, ResNet-101 na ResNet-152, ambapo nambari inaonyesha idadi ya tabaka).

Unaweza pia kufikiria mtandao huu kuwa na uwezo wa kurekebisha uchangamano wake kulingana na seti ya data. Mwanzoni, unapoanza kufunza mtandao, thamani za uzani huwa ndogo, na sehemu kubwa ya mawimbi hupitia kwenye tabaka za upitishaji wa utambulisho. Mafunzo yanapoendelea na uzani unapokuwa mkubwa, umuhimu wa vigezo vya mtandao huongezeka, na mitandao hujirekebisha ili kukidhi uwezo wa uwakilishi unaohitajika kwa ajili ya kuainisha kwa usahihi picha za mafunzo.

### Google Inception

Usanifu wa Google Inception unasonga hatua moja mbele na kujenga kila tabaka la mtandao kama mchanganyiko wa njia kadhaa tofauti:

<img src="../../../../../translated_images/sw/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Picha kutoka [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Hapa, tunahitaji kusisitiza jukumu la convolutions za 1x1, kwa sababu mwanzoni hazileti maana. Kwa nini tungehitaji kuchuja picha kwa kichujio cha 1x1? Hata hivyo, unahitaji kukumbuka kuwa vichujio vya convolution hufanya kazi pia na chaneli kadhaa za kina (awali - rangi za RGB, katika tabaka zinazofuata - chaneli za vichujio tofauti), na convolution ya 1x1 hutumika kuchanganya chaneli hizo za ingizo kwa kutumia uzani tofauti unaoweza kufunzwa. Inaweza pia kuonekana kama upunguzaji wa sampuli (pooling) kwenye kipimo cha chaneli.

Huu hapa [chapisho zuri la blogu](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) kuhusu mada hii, na [makala ya awali](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet ni familia ya miundo yenye ukubwa mdogo, inayofaa kwa vifaa vya mkononi. Itumie ikiwa una rasilimali chache na unaweza kukubali usahihi kupungua kidogo. Wazo kuu nyuma yake ni kile kinachoitwa **convolution inayotenganisha kina**, ambayo huruhusu kuwakilisha vichujio vya convolution kama mchanganyiko wa convolutions za anga na convolution ya 1x1 kwenye chaneli za kina. Hii hupunguza kwa kiasi kikubwa idadi ya vigezo, na kufanya mtandao kuwa mdogo na pia rahisi zaidi kufunzwa kwa data chache.

Huu hapa [chapisho zuri la blogu kuhusu MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Hitimisho

Katika kitengo hiki, umejifunza dhana kuu ya mitandao ya neva ya kuona kwa kompyuta - mitandao ya convolution. Miundo ya matumizi halisi inayotumika katika uainishaji wa picha, utambuzi wa vitu, na hata mitandao ya utengenezaji wa picha, yote inategemea CNN, ikiwa na tabaka nyingi zaidi na mbinu chache za ziada za mafunzo.

## 🚀 Changamoto

Katika madaftari yanayoambatana na kitengo hiki, kuna maelezo chini kabisa kuhusu jinsi ya kupata usahihi wa juu zaidi. Fanya majaribio ili kuona kama unaweza kufikia usahihi wa juu zaidi.

## [Jaribio baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Mapitio na Kujisomea

Ingawa CNN hutumika zaidi kwa kazi za kuona kwa kompyuta, kwa ujumla zinafaa kwa kutoa mifumo yenye ukubwa usiobadilika. Kwa mfano, tunaposhughulikia sauti, tunaweza pia kutaka kutumia CNN kutafuta mifumo fulani mahususi katika mawimbi ya sauti - ambapo vichujio vitakuwa vya mwelekeo mmoja (na CNN hii ingeitwa 1D-CNN). Pia, wakati mwingine 3D-CNN hutumika kutoa vipengele katika nafasi ya vipimo vingi, kama vile matukio fulani yanayotokea kwenye video - CNN inaweza kunasa mifumo fulani ya mabadiliko ya vipengele kadiri muda unavyopita. Fanya mapitio na kujisomea kuhusu kazi nyingine zinazoweza kufanywa kwa kutumia CNN.

## [Zoezi](lab/README.md)

Katika maabara hii, umepewa jukumu la kuainisha aina mbalimbali za paka na mbwa. Picha hizi ni changamano zaidi kuliko seti ya data ya MNIST na zina vipimo vikubwa zaidi, na kuna zaidi ya madarasa 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->