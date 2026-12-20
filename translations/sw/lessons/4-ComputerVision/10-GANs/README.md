# Mitandao Zalishi Pinzani

Katika sehemu iliyotangulia, tulijifunza kuhusu **miundo zalishi**: miundo inayoweza kutengeneza picha mpya zinazofanana na zile zilizo kwenye seti ya data ya mafunzo. VAE ilikuwa mfano mzuri wa modeli zalishi.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Hata hivyo, tukijaribu kutengeneza kitu chenye maana kweli, kama mchoro wa ubora unaokubalika, kwa kutumia VAE, tutaona kwamba mafunzo hayaungani vizuri. Kwa matumizi haya, tunapaswa kujifunza kuhusu usanifu mwingine ulioundwa mahususi kwa ajili ya miundo zalishi — **Mitandao Zalishi Pinzani**, au GAN.

Wazo kuu la GAN ni kuwa na mitandao miwili ya neva itakayofunzwa kwa kushindana:

<img src="../../../../../translated_images/sw/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Picha na [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Msamiati kidogo:
> * **Jenereta** ni mtandao unaopokea vekta fulani nasibu na kutoa picha kama matokeo
> * **Mtenganishaji** ni mtandao unaopokea picha na unapaswa kubaini kama picha hiyo ni halisi (kutoka kwenye seti ya data ya mafunzo), au imetengenezwa na jenereta. Kimsingi, ni kiainishaji cha picha.

### Mtenganishaji

Usanifu wa mtenganishaji hautofautiani na mtandao wa kawaida wa uainishaji wa picha. Katika hali rahisi zaidi, unaweza kuwa kiainishaji kilichounganishwa kikamilifu, lakini kuna uwezekano mkubwa zaidi ukawa [mtandao wa konvolusheni](../07-ConvNets/README.md).

> ✅ GAN inayotegemea mitandao ya konvolusheni huitwa [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Mtenganishaji wa CNN huwa na tabaka zifuatazo: konvolusheni kadhaa pamoja na pooling (zinazopunguza ukubwa wa kieneo) na, tabaka moja au zaidi zilizounganishwa kikamilifu ili kupata “vekta ya vipengele”, kisha kiainishaji cha mwisho cha jozi.

> ✅ “Pooling” katika muktadha huu ni mbinu ya kupunguza ukubwa wa picha. “Tabaka za pooling hupunguza vipimo vya data kwa kuunganisha matokeo ya makundi ya nyuroni katika tabaka moja na kuyafanya nyuroni moja katika tabaka linalofuata.” — [chanzo](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Jenereta

Jenereta ina ugumu kidogo zaidi. Unaweza kuichukulia kama mtenganishaji uliogeuzwa. Ikianzia kwenye vekta fiche (badala ya vekta ya vipengele), ina tabaka lililounganishwa kikamilifu ili kulibadilisha kuwa ukubwa unaohitajika/umbo, kisha konvolusheni za kinyume pamoja na ukuzaji. Hii inafanana na sehemu ya *dekoda* ya [kisimbuaji-otomatiki](../09-Autoencoders/README.md).

> ✅ Kwa kuwa tabaka la konvolusheni hutekelezwa kama kichujio cha mstari kinachopita kwenye picha, konvolusheni ya kinyume kimsingi inafanana na konvolusheni, na inaweza kutekelezwa kwa kutumia mantiki ileile ya tabaka.

<img src="../../../../../translated_images/sw/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Picha na [Dmitry Soshnikov](http://soshnikov.com)

### Kufunza GAN

GAN huitwa **pinzani** kwa sababu kuna ushindani wa mara kwa mara kati ya jenereta na mtenganishaji. Wakati wa ushindani huu, jenereta na mtenganishaji wote huboreka, hivyo mtandao hujifunza kutengeneza picha bora zaidi hatua kwa hatua.

Mafunzo hufanyika katika hatua mbili:

* **Kufunza mtenganishaji**. Kazi hii ni rahisi kiasi: jenereta hutengeneza kundi la picha, tunaziwekea lebo 0, ikimaanisha picha bandia, kisha tunachukua kundi la picha kutoka kwenye seti ya data ya ingizo (zenye lebo 1, picha halisi). Tunapata *hasara ya mtenganishaji*, na kufanya uenezaji wa nyuma.
* **Kufunza jenereta**. Hili lina ugumu kidogo zaidi, kwa sababu hatujui moja kwa moja matokeo yanayotarajiwa kutoka kwa jenereta. Tunachukua mtandao mzima wa GAN, unaojumuisha jenereta ikifuatiwa na mtenganishaji, tunaupa vekta kadhaa nasibu, na tunatarajia matokeo yawe 1 (inayolingana na picha halisi). Kisha tunasitisha masasisho ya vigezo vya mtenganishaji (hatutaki ufundishwe katika hatua hii), na kufanya uenezaji wa nyuma.

Wakati wa mchakato huu, hasara za jenereta na mtenganishaji hazipungui kwa kiasi kikubwa. Katika hali bora, zinapaswa kuyumba, kuonyesha kwamba mitandao yote miwili inaboresha utendaji wake.

## ✍️ Mazoezi: GAN

* [Daftari la GAN katika TensorFlow/Keras](GANTF.ipynb)
* [Daftari la GAN katika PyTorch](GANPyTorch.ipynb)

### Matatizo ya kufunza GAN

GAN zinajulikana kuwa ngumu hasa kufunza. Haya hapa ni baadhi ya matatizo:

* **Kuporomoka kwa Modi**. Jenereta hutengeneza aina chache tu za picha zinazoweza kumdanganya mtenganishaji, badala ya kuwakilisha utofauti wa data ya mafunzo.
* **Uathirikaji kwa vigezo vya uboreshaji**. Mara nyingi unaweza kuona kwamba GAN haiungani kabisa, kisha kupunguza ghafla kiwango cha ujifunzaji kunasababisha muunganiko.
* Kudumisha **usawa** kati ya jenereta na mtenganishaji. Katika hali nyingi, hasara ya mtenganishaji inaweza kushuka hadi sifuri haraka kiasi, na hivyo kuzuia jenereta isiendelee kufunzwa. Ili kukabiliana na hili, tunaweza kujaribu kuweka viwango tofauti vya ujifunzaji kwa jenereta na mtenganishaji, au kuruka mafunzo ya mtenganishaji ikiwa hasara tayari iko chini sana.
* Kufunza picha za **ubora wa juu**. Kama ilivyo kwa visimbuaji-otomatiki, tatizo hili husababishwa na ukweli kwamba kuunda upya tabaka nyingi mno za mtandao wa konvolusheni husababisha hitilafu za picha. Tatizo hili hutatuliwa kwa kawaida kwa kutumia mbinu inayoitwa **ukuaji wa hatua kwa hatua**, ambapo mwanzoni tabaka chache hufunzwa kwa picha za ubora wa chini, kisha tabaka “hufunguliwa” au kuongezwa. Suluhisho jingine ni kuongeza miunganisho ya ziada kati ya tabaka na kufunza maazimio kadhaa kwa wakati mmoja — angalia makala hii ya [Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) kwa maelezo zaidi.

## Uhamishaji wa Mtindo

GAN ni njia bora ya kutengeneza picha za kisanii. Mbinu nyingine ya kuvutia huitwa **uhamishaji wa mtindo**, ambayo huchukua picha moja ya **maudhui**, na kuichora upya kwa mtindo tofauti, kwa kutumia vichujio kutoka kwenye picha ya **mtindo**. 

Hivi ndivyo inavyofanya kazi:
* Tunaanza na picha ya kelele nasibu (au picha ya maudhui, lakini kwa urahisi wa kuelewa ni rahisi zaidi kuanza na kelele nasibu)
* Lengo letu ni kuunda picha inayofanana kwa karibu na picha ya maudhui na picha ya mtindo. Hili hupimwa kwa kutumia vitendaji viwili vya hasara:
   - **Hasara ya maudhui** hukokotolewa kutokana na vipengele vinavyotolewa na CNN katika baadhi ya tabaka, kutoka kwenye picha ya sasa na picha ya maudhui
   - **Hasara ya mtindo** hukokotolewa kati ya picha ya sasa na picha ya mtindo kwa mbinu ya werevu inayotumia matriki za Gram (maelezo zaidi katika [daftari la mfano](StyleTransfer.ipynb))
* Ili kulainisha picha na kuondoa kelele, pia tunajumuisha **Hasara ya Utofauti**, ambayo hukokotoa wastani wa umbali kati ya pikseli jirani
* Mzunguko mkuu wa uboreshaji hurekebisha picha ya sasa kwa kutumia mteremko wa gradient (au algoriti nyingine ya uboreshaji) ili kupunguza hasara ya jumla, ambayo ni jumla yenye uzani ya hasara zote tatu. 

## ✍️ Mfano: [Uhamishaji wa Mtindo](StyleTransfer.ipynb)

## Njia ya kisasa: miundo ya picha inayopangishwa

Leo, jenereta nyingi za picha na vihariri hujengwa kwa kutumia miundo ya usambazaji badala ya GAN. Modeli ya usambazaji huanza na kelele nasibu na kuiondoa hatua kwa hatua, ikiongozwa na agizo la maandishi. Ukitaka kujaribu modeli ya aina hii inayopangishwa, [maabara ya miundo ya picha ya MAI](../X1-MAIVision/README.md) ya hiari inaonyesha jinsi ya kutengeneza na kuhariri picha. Inahitaji akaunti ya Azure, hugharimu pesa kwa kila picha, na ilijaribiwa moja kwa moja kwa modeli moja tarehe 2026-12-11. Haichukui nafasi ya somo hili: hapa utajifunza jinsi jenereta na mtenganishaji zinavyofunzwa kwa kushindana.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Hitimisho

Katika somo hili, umejifunza kuhusu GAN na jinsi ya kuzifunza. Pia umejifunza kuhusu changamoto maalumu ambazo aina hii ya mtandao wa neva inaweza kukumbana nazo, na baadhi ya mikakati ya kuzitatua.

## 🚀 Changamoto

Fanya mazoezi katika [daftari la Uhamishaji wa Mtindo](StyleTransfer.ipynb) kwa kutumia picha zako mwenyewe.

## Mapitio na Kujisomea

Kwa marejeo, soma zaidi kuhusu GAN katika nyenzo hizi:

* Marco Pasini, [Mambo 10 Niliyojifunza Nilipokuwa Nikifunza GAN kwa Mwaka Mmoja](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), usanifu wa *kiwango halisi* wa GAN unaopaswa kuzingatiwa
* [Kutengeneza Sanaa Zalishi kwa kutumia GAN kwenye Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Kazi ya Nyumbani

Rudia mojawapo ya madaftari mawili yanayohusiana na somo hili na ufundishe upya GAN kwa kutumia picha zako mwenyewe. Unaweza kutengeneza nini?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->