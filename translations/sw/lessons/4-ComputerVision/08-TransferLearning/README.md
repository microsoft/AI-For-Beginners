# Mitandao Iliyofunzwa Awali na Ujifunzaji wa Uhamishaji

Kufunza CNN kunaweza kuchukua muda mwingi, na kazi hiyo huhitaji data nyingi. Hata hivyo, muda mwingi hutumika kujifunza vichujio bora vya kiwango cha chini ambavyo mtandao unaweza kutumia kutoa ruwaza kutoka kwenye picha. Swali la kawaida huzuka: je, tunaweza kutumia mtandao wa neva uliofunzwa kwenye seti moja ya data na kuubadilisha ili uainishe picha tofauti bila kuhitaji mchakato kamili wa mafunzo?

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Mbinu hii huitwa **ujifunzaji wa uhamishaji**, kwa sababu tunahamisha maarifa fulani kutoka kwa modeli moja ya mtandao wa neva hadi nyingine. Katika ujifunzaji wa uhamishaji, kwa kawaida huanza na modeli iliyofunzwa awali, ambayo imefunzwa kwa seti kubwa ya data ya picha, kama vile **ImageNet**. Modeli hizo tayari zinaweza kutoa vipengele mbalimbali kutoka kwenye picha za jumla kwa ufanisi, na mara nyingi, kujenga tu kiainishaji juu ya vipengele hivyo vilivyotolewa kunaweza kutoa matokeo mazuri.

> ✅ Ujifunzaji wa Uhamishaji ni istilahi inayopatikana katika nyanja nyingine za kitaaluma, kama vile Elimu. Inarejelea mchakato wa kuchukua maarifa kutoka katika eneo moja na kuyatumia katika eneo jingine.

## Modeli Zilizofunzwa Awali kama Vitoa Vipengele

Mitandao ya konvolusheni tuliyozungumzia katika sehemu iliyotangulia ilikuwa na tabaka kadhaa, na kila moja linapaswa kutoa baadhi ya vipengele kutoka kwenye picha, kuanzia michanganyiko ya pikseli ya kiwango cha chini (kama vile mstari wa mlalo/mstari au kistari cha wima), hadi michanganyiko ya vipengele vya kiwango cha juu zaidi, inayolingana na vitu kama jicho au mwali wa moto. Tukifunza CNN kwa kutumia seti kubwa ya kutosha ya data ya picha za jumla na anuwai, mtandao unapaswa kujifunza kutoa vipengele hivyo vya kawaida.

Keras na PyTorch zina vitendaji vinavyorahisisha kupakia uzani wa mitandao ya neva iliyofunzwa awali kwa baadhi ya usanifu wa kawaida, ambao mwingi ulifunzwa kwa picha za ImageNet. Zinazotumiwa mara nyingi zaidi zimeelezwa kwenye ukurasa wa [Usanifu wa CNN](../07-ConvNets/CNN_Architectures.md) kutoka katika somo lililopita. Hasa, unaweza kufikiria kutumia mojawapo ya zifuatazo:

* **VGG-16/VGG-19** ni modeli rahisi kiasi ambazo bado hutoa usahihi mzuri, hivyo ni chaguo zuri la kwanza kuona jinsi ujifunzaji wa uhamishaji unavyofanya kazi. Hata hivyo, ni kubwa (uzani wa VGG-16 ni takribani MB 500), kwa hiyo katika miradi halisi mara nyingi utapata usahihi bora zaidi kulingana na ukubwa ukitumia modeli mpya zaidi kama ResNet.
* **ResNet** ni familia ya modeli zilizopendekezwa na Microsoft Research mwaka wa 2015. Zina tabaka nyingi zaidi kuliko VGG, lakini kwa kawaida zina usahihi zaidi na zinahitaji vigezo vichache.
* **MobileNet** ni familia ya modeli zenye ukubwa uliopunguzwa, zinazofaa kwa vifaa vya mkononi. Zitumie ikiwa una rasilimali chache na unaweza kukubali kupungua kidogo kwa usahihi.

Hapa kuna vipengele vya mfano vilivyotolewa kutoka kwenye picha ya paka na mtandao wa VGG-16:

![Vipengele vilivyotolewa na VGG-16](../../../../../translated_images/sw/features.6291f9c7ba3a0b95.webp)

## Seti ya Data ya Paka dhidi ya Mbwa

Katika mfano huu, tutatumia seti ya data ya [Paka na Mbwa](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), ambayo inafanana sana na hali halisi ya uainishaji wa picha.

## ✍️ Zoezi: Ujifunzaji wa Uhamishaji

Hebu tuone ujifunzaji wa uhamishaji ukifanya kazi katika daftari husika:

* [Ujifunzaji wa Uhamishaji - PyTorch](TransferLearningPyTorch.ipynb)
* [Ujifunzaji wa Uhamishaji - TensorFlow](TransferLearningTF.ipynb)

## Kuona Paka Mpinzani

Mtandao wa neva uliofunzwa awali una ruwaza mbalimbali ndani ya *ubongo wake*, ikiwemo dhana za **paka bora** (pamoja na mbwa bora, pundamilia bora, n.k.). Ingekuwa jambo la kuvutia kwa namna fulani **kuona picha hii**. Hata hivyo, si rahisi, kwa sababu ruwaza zimetawanyika katika uzani wote wa mtandao, na pia zimepangwa katika muundo wa ngazi mbalimbali.

Mbinu moja tunayoweza kutumia ni kuanza na picha ya nasibu, kisha kujaribu kutumia **mbinu ya uboreshaji kwa kushuka kwa gradient** ili kurekebisha picha hiyo kwa namna ambayo mtandao utaanza kufikiri kuwa ni paka. 

![Mzunguko wa Uboreshaji wa Picha](../../../../../translated_images/sw/ideal-cat-loop.999fbb8ff306e044.webp)

Hata hivyo, tukifanya hivi, tutapata kitu kinachofanana sana na kelele ya nasibu. Hii ni kwa sababu *kuna njia nyingi za kuufanya mtandao ufikiri kwamba picha ya ingizo ni ya paka*, ikiwemo baadhi zisizo na maana kwa kuangalia picha. Ingawa picha hizo zina ruwaza nyingi za kawaida kwa paka, hakuna kinachozifanya ziwe na mwonekano wa kipekee.

Ili kuboresha matokeo, tunaweza kuongeza kipengele kingine kwenye kitendakazi cha upotevu, kinachoitwa **upotevu wa tofauti**. Ni kipimo kinachoonyesha jinsi pikseli jirani za picha zinavyofanana. Kupunguza upotevu wa tofauti hulainisha picha na kuondoa kelele, hivyo kufichua ruwaza zinazovutia zaidi kwa mwonekano. Huu hapa mfano wa picha kama hizo “bora”, zinazoainishwa kuwa paka na pundamilia kwa uwezekano mkubwa:

![Paka Bora](../../../../../translated_images/sw/ideal-cat.203dd4597643d6b0.webp) | ![Pundamilia Bora](../../../../../translated_images/sw/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Paka Bora* | *Pundamilia Bora*

Mbinu inayofanana inaweza kutumika kufanya kile kinachoitwa **mashambulizi ya kupotosha** kwenye mtandao wa neva. Tuseme tunataka kuudanganya mtandao wa neva na kumfanya mbwa aonekane kama paka. Tukichukua picha ya mbwa, ambayo mtandao huitambua kuwa ni ya mbwa, tunaweza kuibadilisha kidogo kwa kutumia uboreshaji wa kushuka kwa gradient, hadi mtandao uanze kuiainisha kama picha ya paka:

![Picha ya Mbwa](../../../../../translated_images/sw/original-dog.8f68a67d2fe0911f.webp) | ![Picha ya mbwa iliyoainishwa kama paka](../../../../../translated_images/sw/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Picha asilia ya mbwa* | *Picha ya mbwa iliyoainishwa kama paka*

Tazama msimbo wa kurudia matokeo yaliyo hapo juu katika daftari lifuatalo:

* [Paka Bora na Paka Mpinzani - TensorFlow](AdversarialCat_TF.ipynb)
## Hitimisho

Kwa kutumia ujifunzaji wa uhamishaji, unaweza kuunda kwa haraka kiainishaji kwa kazi maalum ya uainishaji wa vitu na kupata usahihi wa juu. Unaweza kuona kwamba kazi changamano zaidi tunazoshughulikia sasa zinahitaji nguvu zaidi za kihesabu, na haziwezi kutatuliwa kwa urahisi kwenye CPU. Katika kitengo kijacho, tutajaribu kutumia utekelezaji mwepesi zaidi kufunza modeli hiyo hiyo kwa kutumia rasilimali chache za kompyuta, jambo litakalosababisha usahihi kuwa chini kidogo tu.

## 🚀 Changamoto

Katika madaftari yanayoambatana na somo hili, kuna maelezo mwishoni kuhusu jinsi uhamishaji wa maarifa unavyofanya kazi vizuri zaidi kwa kutumia data ya mafunzo inayofanana kwa kiasi (aina mpya ya mnyama, labda). Fanya majaribio kwa kutumia picha za aina mpya kabisa ili kuona jinsi modeli zako za uhamishaji wa maarifa zinavyofanya vizuri au vibaya.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Mapitio na Kujisomea

Soma [TrainingTricks.md](TrainingTricks.md) ili kuongeza maarifa yako kuhusu baadhi ya njia nyingine za kufunza modeli zako.

## [Kazi ya kufanya](lab/README.md)

Katika zoezi hili, tutatumia seti halisi ya data ya [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) wanyama vipenzi iliyo na aina 37 za paka na mbwa, na tutajenga kiainishaji kwa kutumia ujifunzaji wa uhamishaji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->