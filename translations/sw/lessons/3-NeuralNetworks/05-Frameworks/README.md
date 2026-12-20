# Mifumo ya Mitandao ya Neva

Kama tulivyojifunza tayari, ili kuweza kufundisha mitandao ya neva kwa ufanisi tunahitaji kufanya mambo mawili:

* Kufanya shughuli kwenye tensori, kwa mfano kuzidisha, kujumlisha na kukokotoa baadhi ya vipengele kama sigmoid au softmax
* Kukokotoa gradienti za semi zote, ili kutekeleza uboreshaji wa gradient descent

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Ingawa `numpy` maktaba inaweza kufanya sehemu ya kwanza, tunahitaji utaratibu fulani wa kukokotoa gradienti. Katika [mfumo wetu](../04-OwnFramework/OwnFramework.ipynb) tuliotengeneza katika sehemu iliyotangulia, tulilazimika kupanga kwa mikono vitendaji vyote vya viingizi ndani ya `backward` mbinu, ambayo hufanya uenezaji wa nyuma. Kwa hakika, mfumo unapaswa kutupa fursa ya kukokotoa gradienti za *semi yoyote* tunazoweza kufafanua.

Jambo jingine muhimu ni kuweza kufanya ukokotoaji kwenye GPU, au vitengo vingine maalumu vya ukokotoaji, kama vile [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Kufundisha mitandao ya neva yenye kina kunahitaji *ukokotoaji mwingi* , na kuweza kuendesha ukokotoaji huo kwa sambamba kwenye GPU ni muhimu sana.

> ✅ **Kuendesha kwa sambamba** ukokotoaji ni kufanya sehemu zinazojitegemea kwa wakati mmoja, kwa mfano kwenye vitengo vingi vya uchakataji ndani ya GPU au kwenye vifaa vingi.

Mifumo miwili ya mitandao ya neva inayotumiwa sana ni [TensorFlow](https://www.tensorflow.org/) na [PyTorch](https://pytorch.org/). Zote hutoa shughuli za tensori na utofautishaji wa kiotomatiki. [Keras](https://keras.io/keras_3/) hutoa API za kiwango cha juu zaidi za kujenga modeli na kuzifundisha; Keras 3 inaweza kutumia TensorFlow, PyTorch au JAX kama mfumo wake wa msingi. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) hutoa zana za kiwango cha juu zaidi za kufundishia PyTorch.

API ya Kiwango cha Chini | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API ya Kiwango cha Juu| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 inaweza pia kufanya kazi na PyTorch au JAX, kwa hivyo jedwali hili linaonyesha mchanganyiko unaotumiwa kwa kawaida, si chaguo pekee.

**API za kiwango cha chini** katika mifumo yote miwili hukuruhusu kujenga kile kinachoitwa **grafu za ukokotoaji**. Grafu hii hufafanua jinsi ya kukokotoa matokeo (kwa kawaida kazi ya upotevu) kwa kutumia vigezo vya ingizo vilivyotolewa, na inaweza kuendeshwa kwa ukokotoaji kwenye GPU, ikiwa inapatikana. Kuna vitendaji vya kutofautisha grafu hii ya ukokotoaji na kukokotoa gradienti, ambazo zinaweza kutumiwa kuboresha vigezo vya modeli.

**API za kiwango cha juu** hurahisisha ujenzi na ufundishaji wa mitandao ya neva. Modeli rahisi inaweza kuwa mfuatano wa tabaka, ilhali modeli changamano zaidi zinaweza kuwa na matawi au tabaka zinazoshirikiwa. Keras hutoa `fit` mbinu; maktaba nyingine zinaweza kupanga violesura vyake vya ufundishaji kwa njia tofauti.

API ya kiwango cha juu hukuruhusu kujenga mitandao ya kawaida ya neva kwa haraka sana bila kuhangaika na mambo mengi ya kina. Wakati huohuo, API ya kiwango cha chini hutoa udhibiti mkubwa zaidi wa mchakato wa mafunzo, na hivyo hutumiwa sana katika utafiti unaposhughulikia usanifu mpya wa mitandao ya neva.

Ni muhimu pia kuelewa kwamba unaweza kutumia API zote mbili pamoja. Kwa mfano, unaweza kutengeneza usanifu wako mwenyewe wa tabaka la mtandao kwa kutumia API ya kiwango cha chini, kisha ukautumia ndani ya mtandao mkubwa zaidi uliojengwa na kufundishwa kwa API ya kiwango cha juu. Au unaweza kufafanua mtandao kwa kutumia API ya kiwango cha juu kama mfuatano wa tabaka, kisha utumie mzunguko wako wa mafunzo wa kiwango cha chini kufanya uboreshaji. API zote mbili hutumia dhana zilezile za msingi, na zimeundwa kufanya kazi vizuri pamoja.

## Kujifunza

Katika kozi hii, tunatoa maudhui mengi kwa PyTorch na TensorFlow. Unaweza kuchagua mfumo unaoupendelea na kupitia madaftari yanayohusika pekee. Ikiwa huna uhakika wa kuchagua mfumo upi, soma mijadala fulani kwenye intaneti kuhusu **PyTorch dhidi ya TensorFlow**. Unaweza pia kuangalia mifumo yote miwili ili uielewe vizuri zaidi.

Panapowezekana, tutatumia API za Kiwango cha Juu ili kurahisisha mambo. Hata hivyo, tunaamini ni muhimu kuelewa jinsi mitandao ya neva inavyofanya kazi kuanzia misingi yake, kwa hiyo mwanzoni tunaanza kwa kutumia API ya kiwango cha chini na tensori. Hata hivyo, ikiwa unataka kuanza haraka na hutaki kutumia muda mwingi kujifunza mambo haya ya kina, unaweza kuruka sehemu hizo na kwenda moja kwa moja kwenye madaftari ya API ya kiwango cha juu.

## ✍️ Mazoezi: Mifumo ya kazi

Endelea na masomo yako kwa kutumia madaftari yafuatayo:

API ya Kiwango cha Chini | [Daftari la TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API ya Kiwango cha Juu| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Baada ya kuelewa mifumo hii, hebu tukumbuke dhana ya kujifunza kupita kiasi.

# Kujifunza kupita kiasi

Kujifunza kupita kiasi ni dhana muhimu sana katika ujifunzaji wa mashine, na ni muhimu sana kuielewa kwa usahihi!

Fikiria tatizo lifuatalo la kukadiria nukta 5 (zinazowakilishwa na `x` kwenye grafu zilizo hapa chini):

![mstari](../../../../../translated_images/sw/overfit1.f24b71c6f652e59e.webp) | ![kujifunza kupita kiasi](../../../../../translated_images/sw/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Modeli ya mstari, vigezo 2** | **Modeli isiyo ya mstari, vigezo 7**
Hitilafu ya mafunzo = 5.3 | Hitilafu ya mafunzo = 0
Hitilafu ya uthibitishaji = 5.1 | Hitilafu ya uthibitishaji = 20

* Upande wa kushoto, tunaona ukadiriaji mzuri wa mstari ulionyooka. Kwa kuwa idadi ya vigezo inafaa, modeli inaelewa vizuri mwelekeo wa usambazaji wa nukta.
* Upande wa kulia, modeli ina uwezo mkubwa mno. Kwa kuwa tuna nukta 5 pekee na modeli ina vigezo 7, inaweza kujirekebisha ili ipitie nukta zote, na kufanya hitilafu ya mafunzo kuwa 0. Hata hivyo, hili linaizuia modeli kuelewa muundo sahihi ulio nyuma ya data, hivyo hitilafu ya uthibitishaji huwa kubwa sana.

Ni muhimu sana kuweka uwiano sahihi kati ya utajiri wa modeli (idadi ya vigezo) na idadi ya sampuli za mafunzo.

## Kwa nini kujifunza kupita kiasi hutokea

  * Data ya mafunzo haitoshi
  * Modeli yenye uwezo mkubwa mno
  * Kelele nyingi mno kwenye data ya ingizo

## Jinsi ya kutambua kujifunza kupita kiasi

Kama unavyoona kwenye grafu iliyo hapo juu, kujifunza kupita kiasi kunaweza kutambuliwa kwa hitilafu ndogo sana ya mafunzo na hitilafu kubwa ya uthibitishaji. Kwa kawaida wakati wa mafunzo tutaona hitilafu za mafunzo na uthibitishaji zikianza kupungua, kisha wakati fulani hitilafu ya uthibitishaji inaweza kuacha kupungua na kuanza kuongezeka. Hii itakuwa ishara ya kujifunza kupita kiasi, na kiashirio kwamba huenda tunapaswa kusimamisha mafunzo wakati huo (au angalau kuhifadhi nakala ya modeli).

![kujifunza kupita kiasi](../../../../../translated_images/sw/Overfitting.408ad91cd90b4371.webp)

## Jinsi ya kuzuia kujifunza kupita kiasi

Ukiona kwamba kujifunza kupita kiasi kunatokea, unaweza kufanya mojawapo ya yafuatayo:

 * Kuongeza kiasi cha data ya mafunzo
 * Kupunguza utata wa modeli
 * Kutumia mbinu fulani ya [udhibiti wa modeli](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), kama vile [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), ambayo tutaichunguza baadaye.

## Kujifunza Kupita Kiasi na Mabadilishano ya Upendeleo na Tofauti

Kujifunza kupita kiasi kwa hakika ni mfano wa tatizo la jumla zaidi katika takwimu linaloitwa [Mabadilishano ya Upendeleo na Tofauti](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Tukizingatia vyanzo vinavyowezekana vya hitilafu katika modeli yetu, tunaweza kuona aina mbili za hitilafu:

* **Hitilafu za upendeleo** husababishwa na algoriti yetu kushindwa kunasa kwa usahihi uhusiano kati ya data ya mafunzo. Hili linaweza kusababishwa na modeli yetu kutokuwa na uwezo wa kutosha (**kujifunza pungufu**).
* **Hitilafu za tofauti**, ambazo husababishwa na modeli kukadiria kelele kwenye data ya ingizo badala ya uhusiano wenye maana (**kujifunza kupita kiasi**).

Kwa mtazamo wa upendeleo na tofauti, modeli yenye tofauti kubwa hulinganisha kelele katika data ya mafunzo, kwa hiyo hitilafu ya mafunzo inaweza kuendelea kupungua huku hitilafu ya uthibitishaji ikianza kuongezeka. **Kusimamisha mafunzo mapema** kunamaanisha kumaliza mafunzo wakati hitilafu ya uthibitishaji inapoacha kuboreka. Udhibiti wa modeli ni njia nyingine ya kupunguza kujifunza kupita kiasi. Hakuna mojawapo inayohakikisha kwamba modeli itafanya kazi vizuri kwa data mpya.

## Hitimisho

Katika somo hili, ulijifunza kuhusu tofauti kati ya API mbalimbali za mifumo miwili maarufu zaidi ya AI, TensorFlow na PyTorch. Aidha, ulijifunza kuhusu mada muhimu sana ya kujifunza kupita kiasi.

## 🚀 Changamoto

Katika madaftari yanayoandamana na somo hili, utapata 'majukumu' mwishoni; pitia madaftari hayo na ukamilishe majukumu.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Mapitio na Kujisomea

Fanya utafiti kuhusu mada zifuatazo:

- TensorFlow
- PyTorch
- Kujifunza kupita kiasi

Jiulize maswali yafuatayo:

- Kuna tofauti gani kati ya TensorFlow na PyTorch?
- Kuna tofauti gani kati ya kujifunza kupita kiasi na kujifunza pungufu?

## [Kazi ya kufanya](lab/README.md)

Katika zoezi hili la maabara, unatakiwa kutatua matatizo mawili ya uainishaji kwa kutumia mitandao iliyounganishwa kikamilifu yenye tabaka moja na tabaka nyingi, kwa kutumia PyTorch au TensorFlow.

* [Maelekezo](lab/README.md)
* [Daftari](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->