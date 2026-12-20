# Mitandao ya Neva ya Konvolusheni

Tumeona awali kwamba mitandao ya neva hushughulikia picha vizuri, na hata perceptron ya tabaka moja inaweza kutambua tarakimu zilizoandikwa kwa mkono kutoka kwenye mkusanyiko wa data wa MNIST kwa usahihi wa kuridhisha. Hata hivyo, mkusanyiko wa data wa MNIST ni wa kipekee sana, na tarakimu zote zimewekwa katikati ya picha, jambo linalorahisisha kazi.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Katika maisha halisi, tunataka kutambua vitu kwenye picha bila kujali mahali vilipo hasa ndani ya picha. Maono ya kompyuta ni tofauti na uainishaji wa jumla, kwa sababu tunapojaribu kupata kitu fulani kwenye picha, tunachanganua picha tukitafuta **mifumo** fulani na michanganyiko yake. Kwa mfano, tunapotafuta paka, huenda kwanza tukatafuta mistari ya mlalo inayoweza kuunda sharubu, kisha mchanganyiko fulani wa sharubu unaweza kutuambia kuwa kwa kweli hiyo ni picha ya paka. Mahali vitu vilipo kwa kulinganishana na uwepo wa mifumo fulani ni muhimu, wala si mahali pake hasa kwenye picha.

Ili kutoa mifumo, tutatumia dhana ya **vichujio vya konvolusheni**. Kama unavyojua, picha huwakilishwa kwa matriki ya 2D, au tenzori ya 3D yenye kina cha rangi. Kutumia kichujio kunamaanisha kwamba tunachukua matriki ndogo kiasi ya **kiini cha kichujio** na kwa kila pikseli katika picha asilia tunakokotoa wastani wenye uzani pamoja na nukta jirani. Tunaweza kufikiria hili kama dirisha dogo linaloteleza juu ya picha nzima, na kupata wastani wa pikseli zote kulingana na uzani katika matriki ya kiini cha kichujio.

![Kichujio cha Mipaka Wima](../../../../../translated_images/sw/filter-vert.b7148390ca0bc356.webp) | ![Kichujio cha Mipaka Mlalo](../../../../../translated_images/sw/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Picha na Dmitry Soshnikov

Kwa mfano, tukitumia vichujio vya mipaka wima na mlalo vya 3x3 kwenye tarakimu za MNIST, tunaweza kupata sehemu zilizoangaziwa (k.m. thamani za juu) mahali ambapo kuna mipaka wima na mlalo katika picha yetu asilia. Kwa hiyo, vichujio hivyo viwili vinaweza kutumika “kutafuta” mipaka. Vivyo hivyo, tunaweza kubuni vichujio tofauti vya kutafuta mifumo mingine ya kiwango cha chini:

<img src="../../../../../translated_images/sw/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Picha ya [Benki ya Vichujio vya Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Hata hivyo, ingawa tunaweza kubuni vichujio kwa mikono ili kutoa baadhi ya mifumo, tunaweza pia kubuni mtandao kwa namna ambayo utajifunza mifumo hiyo kiotomatiki. Hili ni mojawapo ya mawazo makuu yaliyo nyuma ya CNN.

## Mawazo makuu yaliyo nyuma ya CNN

Namna CNN zinavyofanya kazi inategemea mawazo muhimu yafuatayo:

* Vichujio vya konvolusheni vinaweza kutoa mifumo
* Tunaweza kubuni mtandao kwa namna ambayo vichujio hufunzwa kiotomatiki
* Tunaweza kutumia mbinu hiyo hiyo kupata mifumo katika vipengele vya kiwango cha juu, si kwenye picha asilia pekee. Kwa hiyo, utoaji wa vipengele kwa CNN hufanya kazi kwa mpangilio wa ngazi wa vipengele, kuanzia michanganyiko ya pikseli ya kiwango cha chini hadi michanganyiko ya kiwango cha juu ya sehemu za picha.

![Utoaji wa Vipengele kwa Mpangilio wa Ngazi](../../../../../translated_images/sw/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Picha kutoka [makala ya Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), kwa kuzingatia [utafiti wao](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Mazoezi: Mitandao ya Neva ya Konvolusheni

Tuendelee kuchunguza jinsi mitandao ya neva ya konvolusheni inavyofanya kazi, na jinsi tunavyoweza kupata vichujio vinavyoweza kufunzwa, kwa kupitia madaftari husika:

* [Mitandao ya Neva ya Konvolusheni - PyTorch](ConvNetsPyTorch.ipynb)
* [Mitandao ya Neva ya Konvolusheni - TensorFlow](ConvNetsTF.ipynb)

## Muundo wa Piramidi

Nyingi ya CNN zinazotumika kuchakata picha hufuata muundo unaoitwa wa piramidi. Tabaka la kwanza la konvolusheni linalotumika kwenye picha asilia kwa kawaida huwa na idadi ndogo kiasi ya vichujio (8-16), vinavyolingana na michanganyiko tofauti ya pikseli, kama vile mistari ya mlalo//mistari wima ya mipigo. Katika kiwango kinachofuata, tunapunguza vipimo vya anga vya mtandao na kuongeza idadi ya vichujio, vinavyolingana na michanganyiko mingi zaidi inayowezekana ya vipengele rahisi. Kwa kila tabaka, tunapokaribia kiainishaji cha mwisho, vipimo vya anga vya picha hupungua na idadi ya vichujio huongezeka.

Kwa mfano, tuangalie usanifu wa VGG-16, mtandao uliofikia usahihi wa 92.7% katika uainishaji wa top-5 wa ImageNet mwaka 2014:

![Tabaka za ImageNet](../../../../../translated_images/sw/vgg-16-arch1.d901a5583b3a51ba.webp)

![Piramidi ya ImageNet](../../../../../translated_images/sw/vgg-16-arch.64ff2137f50dd49f.webp)

> Picha kutoka [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Miundo ya CNN Inayojulikana Zaidi

[Endelea na masomo yako kuhusu miundo ya CNN inayojulikana zaidi](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->