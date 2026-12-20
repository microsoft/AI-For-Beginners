# Mbinu za Mafunzo ya Kujifunza kwa Kina

Kadiri mitandao ya neva inavyozidi kuwa na tabaka nyingi, mchakato wa kuifundisha unazidi kuwa mgumu. Tatizo moja kubwa ni [gradients zinazopotea](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) au [gradients zinazolipuka](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Makala hii](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) inaeleza vizuri matatizo hayo.

Ili kufanya mafunzo ya mitandao yenye tabaka nyingi yawe na ufanisi zaidi, kuna mbinu chache zinazoweza kutumiwa.

## Kuweka thamani ndani ya kiwango kinachofaa

Ili kufanya hesabu za namba ziwe thabiti zaidi, tunataka kuhakikisha kwamba thamani zote ndani ya mtandao wetu wa neva ziko katika kiwango kinachofaa, kwa kawaida [-1..1] au [0..1]. Hili si sharti kali sana, lakini sifa ya hesabu za namba za nukta inayoelea ni kwamba thamani zenye ukubwa tofauti haziwezi kufanyiwa hesabu pamoja kwa usahihi. Kwa mfano, tukijumlisha 10<sup>-10</sup> na 10<sup>10</sup>, huenda tukapata 10<sup>10</sup>, kwa sababu thamani ndogo "itabadilishwa" ili iwe katika mpangilio sawa na thamani kubwa, na hivyo sehemu ya mantisa itapotea.

Chaguo nyingi za kukokotoa za uanzishaji zina sifa zisizo za mstari karibu na [-1..1], kwa hiyo inaleta maana kuweka data yote ya ingizo katika kiwango cha [-1..1] au [0..1] .

## Uanzishaji wa Awali wa Uzani

Kwa kweli, tunataka thamani ziwe katika kiwango kilekile baada ya kupita kwenye tabaka za mtandao. Kwa hiyo ni muhimu kuanzisha uzani kwa namna inayohifadhi usambazaji wa thamani.

Usambazaji wa kawaida **N(0,1)** si wazo zuri, kwa sababu tukiwa na *n* ingizo, mkengeuko sanifu wa matokeo utakuwa *&radic;n*, na kuna uwezekano thamani zikatoka nje ya kiwango cha [0..1] .

Uanzishaji ufuatao hutumiwa mara nyingi:

 * Usambazaji sawia -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** unahakikisha kwamba kwa ingizo zenye wastani wa sifuri na mkengeuko sanifu wa 1, wastani huohuo/na mkengeuko sanifu vitadumishwa
 * **N(0,&radic;2/(n_in+n_out))** -- kinachoitwa **uanzishaji wa Xavier** (`glorot`), husaidia kuweka ishara ndani ya kiwango kinachofaa wakati wa uenezaji wa mbele na wa nyuma

## Urekebishaji wa Kawaida wa Kundi

Hata uzani ukiwa umeanzishwa ipasavyo, unaweza kuwa mkubwa au mdogo kiholela wakati wa mafunzo, na kusababisha ishara kutoka nje ya kiwango kinachofaa. Tunaweza kurudisha ishara kwenye kiwango hicho kwa kutumia mojawapo ya mbinu za **urekebishaji wa kawaida** . Kuna kadhaa kati ya hizo (urekebishaji wa uzani, urekebishaji wa tabaka), lakini unaotumiwa mara nyingi zaidi ni Urekebishaji wa Kawaida wa Kundi.

Wazo la **urekebishaji wa kawaida wa kundi** ni kuzingatia thamani zote katika kundi dogo, kisha kufanya urekebishaji wa kawaida (yaani, kutoa wastani na kugawa kwa mkengeuko sanifu) kwa kutumia thamani hizo. Hutekelezwa kama tabaka la mtandao linalofanya urekebishaji huu baada ya kutumia uzani, lakini kabla ya chaguo la kukokotoa la uanzishaji. Kwa hiyo, kuna uwezekano wa kupata usahihi wa mwisho wa juu zaidi na mafunzo ya haraka zaidi.

Hapa kuna [makala ya awali](https://arxiv.org/pdf/1502.03167.pdf) kuhusu urekebishaji wa kawaida wa kundi, [maelezo kwenye Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization), na [makala nzuri ya utangulizi kwenye blogu](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (na ile [ya Kirusi](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** ni mbinu ya kuvutia inayoondoa asilimia fulani ya neuroni zilizochaguliwa bila mpangilio wakati wa mafunzo. Pia hutekelezwa kama tabaka lenye kigezo kimoja (asilimia ya neuroni zitakazoondolewa, kwa kawaida 10%-50%), na wakati wa mafunzo huweka elementi za vekta ya ingizo zilizochaguliwa bila mpangilio kuwa sifuri kabla ya kuipeleka kwenye tabaka linalofuata.

Ingawa huenda wazo hili likasikika geni, unaweza kuona athari ya dropout kwenye mafunzo ya kiainishi cha tarakimu za MNIST katika [`Dropout.ipynb`](Dropout.ipynb) daftari. Huharakisha mafunzo na kutuwezesha kupata usahihi wa juu zaidi kwa kutumia epoki chache za mafunzo.

Athari hii inaweza kuelezwa kwa njia kadhaa:

 * Inaweza kuchukuliwa kama mshtuko wa nasibu kwa modeli, unaoitoa kwenye kiwango cha chini cha eneo husika wakati wa uboreshaji
 * Inaweza kuchukuliwa kama *wastani usio dhahiri wa modeli*, kwa sababu tunaweza kusema kwamba wakati wa dropout tunafundisha modeli tofauti kidogo

> *Baadhi ya watu husema kwamba mtu mlevi anapojaribu kujifunza jambo fulani, atalikumbuka vizuri zaidi asubuhi inayofuata kuliko mtu asiyelewa, kwa sababu ubongo wenye baadhi ya neuroni zisizofanya kazi vizuri hujaribu kujirekebisha ili kufahamu maana. Hatujawahi kujijaribia wenyewe kama hili ni kweli au la*

## Kuzuia ulinganifu kupita kiasi

Mojawapo ya vipengele muhimu sana vya kujifunza kwa kina ni kuweza kuzuia [ulinganifu kupita kiasi](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Ingawa huenda ikavutia kutumia modeli yenye nguvu sana ya mtandao wa neva, tunapaswa kila wakati kusawazisha idadi ya vigezo vya modeli na idadi ya sampuli za mafunzo.

> Hakikisha unaelewa dhana ya [ulinganifu kupita kiasi](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) tuliyoitambulisha hapo awali!

Kuna njia kadhaa za kuzuia ulinganifu kupita kiasi:

 * Kusimamisha mapema -- fuatilia hitilafu kwenye seti ya uthibitishaji kila mara, na usimamishe mafunzo hitilafu hiyo inapoanza kuongezeka.
 * Upunguzaji wa Uzani wa Wazi / Urekebishaji -- kuongeza adhabu ya ziada kwenye chaguo la kukokotoa la hasara kwa thamani kamili kubwa za uzani, jambo linalozuia modeli kutoa matokeo yasiyotulia sana
 * Kukadiria Wastani wa Modeli -- kufundisha modeli kadhaa na kisha kukadiria wastani wa matokeo yake. Hii husaidia kupunguza tofauti.
 * Dropout (Kukadiria Wastani wa Modeli Usio Dhahiri)

## Viboreshaji / Algoriti za Mafunzo

Kipengele kingine muhimu cha mafunzo ni kuchagua algoriti nzuri ya mafunzo. Ingawa **mteremko wa gradient** ni chaguo linalofaa, wakati mwingine inaweza kuwa ya polepole sana au kusababisha matatizo mengine.

Katika kujifunza kwa kina, tunatumia **Mteremko wa Gradient wa Kinasibu** (SGD), yaani mteremko wa gradient unaotumika kwa makundi madogo yaliyochaguliwa bila mpangilio kutoka kwenye seti ya mafunzo. Uzani hurekebishwa kwa kutumia fomula hii:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Msukumo

Katika **SGD yenye msukumo**, tunabakiza sehemu ya gradient kutoka hatua zilizopita. Hii ni sawa na tunaposonga mahali fulani kwa sababu ya kasi tuliyonayo, kisha tunasukumwa kuelekea upande tofauti: mwelekeo wetu haubadiliki mara moja, bali sehemu ya mwendo wa awali hubaki. Hapa tunaanzisha vekta nyingine v ili kuwakilisha *kasi*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Hapa kigezo &gamma; kinaonyesha kiwango ambacho tunazingatia msukumo: &gamma;=0 inalingana na SGD ya kawaida; &gamma;=1 ni mlinganyo halisi wa mwendo.

### Adam, Adagrad, n.k.

Kwa kuwa katika kila tabaka tunazidisha ishara kwa matriki fulani W<sub>i</sub>, kutegemea na ||W<sub>i</sub>||, gradient inaweza kupungua na kukaribia 0, au kuongezeka bila kikomo. Hii ndiyo kiini cha tatizo la Gradients Zinazolipuka/na Gradients Zinazopotea.

Mojawapo ya suluhisho za tatizo hili ni kutumia mwelekeo wa gradient pekee katika mlinganyo, na kupuuza ukubwa wake halisi, yaani

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), ambapo ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Algoriti hii huitwa **Adagrad**. Algoriti nyingine zinazotumia wazo hilohilo: **RMSProp**, **Adam**

> **Adam** huchukuliwa kuwa algoriti yenye ufanisi mkubwa kwa matumizi mengi, kwa hiyo ikiwa huna uhakika utumie ipi, tumia Adam.

### Kukata gradient

Kukata gradient ni upanuzi wa wazo lililo hapo juu. Wakati ||&nabla;&lagran;|| &le; &theta;, tunazingatia gradient asilia katika uboreshaji wa uzani, na wakati ||&nabla;&lagran;|| > &theta; - tunagawanya gradient kwa norm yake. Hapa &theta; ni kigezo; mara nyingi tunaweza kuchagua &theta;=1 au &theta;=10.

### Kupunguza kiwango cha ujifunzaji

Mafanikio ya mafunzo mara nyingi hutegemea kigezo cha kiwango cha ujifunzaji &eta;. Ni jambo la kimantiki kudhani kwamba thamani kubwa za &eta; husababisha mafunzo ya haraka zaidi, jambo ambalo kwa kawaida tunataka mwanzoni mwa mafunzo; kisha thamani ndogo za &eta; hutuwezesha kurekebisha mtandao kwa usahihi zaidi. Kwa hiyo, katika hali nyingi tunataka kupunguza &eta; wakati wa mafunzo.

Hili linaweza kufanywa kwa kuzidisha &eta; kwa namba fulani (kwa mfano 0.98) baada ya kila epoki ya mafunzo, au kwa kutumia ratiba changamano zaidi ya **kiwango cha ujifunzaji**.

## Miundo Tofauti ya Mitandao

Kuchagua muundo sahihi wa mtandao kwa tatizo lako kunaweza kuwa kugumu. Kwa kawaida, tungechagua muundo ambao umethibitishwa kufanya kazi kwa kazi yetu mahususi (au kazi inayofanana). Huu hapa [muhtasari mzuri](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) wa miundo ya mitandao ya neva kwa uono wa kompyuta.

> Ni muhimu kuchagua muundo wenye uwezo wa kutosha kwa idadi ya sampuli za mafunzo tulizo nazo. Kuchagua modeli yenye uwezo mkubwa kupita kiasi kunaweza kusababisha [ulinganifu kupita kiasi](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Njia nyingine nzuri ni kutumia muundo unaoweza kurekebisha kiotomatiki kiwango cha ugumu kinachohitajika. Kwa kiasi fulani, **ResNet** na muundo wa **Inception** hujirekebisha wenyewe. [Maelezo zaidi kuhusu miundo ya uono wa kompyuta](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->