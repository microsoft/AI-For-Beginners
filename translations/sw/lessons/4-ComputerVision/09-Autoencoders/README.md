# Visimbuaji otomatiki

Tunapofunza CNN, mojawapo ya changamoto ni kwamba tunahitaji data nyingi zilizo na lebo. Katika uainishaji wa picha, tunahitaji kupanga picha katika madarasa tofauti, jambo linalohitaji kazi ya mikono.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Hata hivyo, tunaweza kutaka kutumia data ghafi (isiyo na lebo) kwa ajili ya kufunza vichimbaji vya vipengele vya CNN, jambo linaloitwa **ujifunzaji wa kujisimamia**. Badala ya lebo, tutatumia picha za mafunzo kama ingizo na tokeo la mtandao. Wazo kuu la **kisimbuaji-otomatiki** ni kwamba tutakuwa na mtandao wa **kisimbaji** unaobadilisha picha ya ingizo kuwa **nafasi fiche** (ambayo kwa kawaida huwa vekta tu yenye ukubwa mdogo kiasi), kisha **mtandao wa dekoda**, ambao lengo lake litakuwa kujenga upya picha asilia.

> ✅ [Kisimbuaji-otomatiki](https://wikipedia.org/wiki/Autoencoder) ni “aina ya mtandao bandia wa neva unaotumiwa kujifunza misimbo bora ya data isiyo na lebo.”

Kwa kuwa tunafunza kisimbuaji-otomatiki ili kihifadhi taarifa nyingi iwezekanavyo kutoka kwenye picha asilia kwa ajili ya kuijenga upya kwa usahihi, mtandao hujaribu kupata **uwakilishaji** bora zaidi wa picha za ingizo ili kuhifadhi maana yake.

![Mchoro wa Kisimbuaji Otomatiki](../../../../../translated_images/sw/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Picha kutoka [blogu ya Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Matukio ya matumizi ya visimbuaji otomatiki

Ingawa kujenga upya picha asilia huenda kusionekane kuwa na manufaa yenyewe, kuna matukio kadhaa ambapo visimbuaji otomatiki huwa na manufaa hasa:

* **Kupunguza vipimo vya picha kwa ajili ya kuzionyesha** au **kufunza uwakilishaji wa picha**. Kwa kawaida visimbuaji otomatiki hutoa matokeo bora kuliko PCA, kwa sababu huzingatia asili ya anga ya picha na vipengele vya ngazi mbalimbali.
* **Kuondoa kelele**, yaani, kuondoa kelele kwenye picha. Kwa kuwa kelele hubeba taarifa nyingi zisizo na manufaa, kisimbuaji-otomatiki hakiwezi kuzitosheleza zote katika nafasi fiche ndogo kiasi, hivyo huhifadhi sehemu muhimu tu ya picha. Tunapofunza modeli za kuondoa kelele, tunaanza na picha asilia, kisha tunatumia picha zilizoongezwa kelele bandia kama ingizo la kisimbuaji-otomatiki.
* **Ubora wa juu zaidi**, kuongeza mwonekano wa picha. Tunaanza na picha zenye mwonekano wa juu, kisha tunatumia picha yenye mwonekano wa chini kama ingizo la kisimbuaji-otomatiki.
* **Miundo zalishi**. Baada ya kufunza kisimbuaji-otomatiki, sehemu ya dekoda inaweza kutumiwa kuunda vitu vipya kuanzia na vekta fiche za nasibu.

## Visimbuaji Otomatiki vya Variational (VAE)

Visimbuaji otomatiki vya kawaida hupunguza vipimo vya data ya ingizo kwa namna fulani, na kubaini vipengele muhimu vya picha za ingizo. Hata hivyo, vekta fiche mara nyingi hazina maana dhahiri. Kwa maneno mengine, tukitumia seti ya data ya MNIST kama mfano, si rahisi kubaini ni tarakimu zipi zinazolingana na vekta fiche tofauti, kwa sababu vekta fiche zilizo karibu si lazima zilingane na tarakimu zilezile.

Kwa upande mwingine, ili kufunza miundo *zalishi* ni bora kuelewa nafasi fiche kwa kiasi fulani. Wazo hili hutupeleka kwenye **kisimbuaji-otomatiki cha variational** (VAE).

VAE ni kisimbuaji-otomatiki kinachojifunza kutabiri *mgawanyo wa kitakwimu* wa vigezo fiche, unaoitwa **mgawanyo fiche**. Kwa mfano, tunaweza kutaka vekta fiche zisambazwe kwa kawaida zikiwa na wastani fulani z<sub>wastani</sub> na mkengeuko sanifu z<sub>sigma</sub> (wastani na mkengeuko sanifu vyote ni vekta zenye vipimo d). Kisimbaji katika VAE hujifunza kutabiri vigezo hivyo, kisha dekoda huchukua vekta nasibu kutoka kwenye mgawanyo huu ili kujenga upya kitu.

Kwa muhtasari:

 * Kutoka kwenye vekta ya ingizo, tunatabiri `z_mean` na `z_log_sigma` (badala ya kutabiri mkengeuko sanifu wenyewe, tunatabiri logariti yake)
 * Tunachukua sampuli ya vekta `sample` kutoka kwenye mgawanyo N(z<sub>wastani</sub>,exp(z<sub>log\_sigma</sub>))
 * Dekoda hujaribu kusimbua picha asilia kwa kutumia `sample` kama vekta ya ingizo

 <img src="../../../../../translated_images/sw/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Picha kutoka [chapisho hili la blogu](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) la Isaak Dykeman

Visimbuaji otomatiki vya variational hutumia chaguo changamano la upotezaji lenye sehemu mbili:

* **Upotezaji wa ujenzi upya** ni chaguo la upotezaji linaloonyesha jinsi picha iliyojengwa upya ilivyo karibu na lengwa (unaweza kuwa Hitilafu ya Wastani wa Mraba, au MSE). Ni chaguo lilelile la upotezaji linalotumika katika visimbuaji otomatiki vya kawaida.
* **Upotezaji wa KL**, unaohakikisha kwamba migawanyo ya vigezo fiche inabaki karibu na mgawanyo wa kawaida. Unategemea dhana ya [utengano wa Kullback-Leibler](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) - kipimo cha kukadiria jinsi migawanyo miwili ya kitakwimu inavyofanana.

Faida moja muhimu ya VAE ni kwamba hutuwezesha kuunda picha mpya kwa urahisi kiasi, kwa sababu tunajua mgawanyo wa kuchukua sampuli za vekta fiche kutoka kwake. Kwa mfano, tukifunza VAE yenye vekta fiche ya vipimo 2 kwa kutumia MNIST, tunaweza kubadilisha vipengele vya vekta fiche ili kupata tarakimu tofauti:

<img alt="vaemnist" src="../../../../../translated_images/sw/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Picha ya [Dmitry Soshnikov](http://soshnikov.com)

Ona jinsi picha zinavyoungana taratibu tunapoanza kuchukua vekta fiche kutoka sehemu tofauti za nafasi ya vigezo fiche. Tunaweza pia kuonyesha nafasi hii katika vipimo 2:

<img alt="vaemnist cluster" src="../../../../../translated_images/sw/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Picha ya [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Mazoezi: Visimbuaji otomatiki

Jifunze zaidi kuhusu visimbuaji otomatiki katika daftari hizi zinazohusiana:

* [Visimbuaji otomatiki katika TensorFlow](AutoencodersTF.ipynb)
* [Visimbuaji otomatiki katika PyTorch](AutoEncodersPyTorch.ipynb)

Sehemu ya VAE katika daftari la TensorFlow hutumia API za zamani za hali ya grafu na haiendani na Keras 3. Kwa utekelezaji wa sasa, tumia [mfano wa VAE wa Keras](https://keras.io/examples/generative/vae/).

## Sifa za visimbuaji otomatiki

* **Hutegemea aina ya data** - hufanya kazi vizuri tu na aina ya picha ambazo zilifundishwa kwa kutumia picha hizo. Kwa mfano, tukifunza mtandao wa kuongeza mwonekano kwa picha za maua, hautafanya kazi vizuri kwenye picha za nyuso. Hii ni kwa sababu mtandao unaweza kutoa picha yenye mwonekano wa juu zaidi kwa kuchukua maelezo madogo kutoka kwenye vipengele vilivyojifunzwa kutoka kwenye seti ya data ya mafunzo.
* **Hupoteza taarifa** - picha iliyojengwa upya si sawa na picha asilia. Asili ya upotezaji hubainishwa na *chaguo la upotezaji* lililotumika wakati wa mafunzo
* Hufanya kazi kwa kutumia data **isiyo na lebo**

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Hitimisho

Katika somo hili, ulijifunza kuhusu aina mbalimbali za visimbuaji otomatiki zinazopatikana kwa wanasayansi wa AI. Ulijifunza jinsi ya kuviunda na kuvitumia kujenga upya picha. Pia ulijifunza kuhusu VAE na jinsi ya kuitumia kuunda picha mpya.

## 🚀 Changamoto

Katika somo hili, ulijifunza kuhusu matumizi ya visimbuaji otomatiki kwenye picha. Lakini vinaweza pia kutumiwa kwa muziki! Tazama mradi wa Magenta wa [MusicVAE](https://magenta.tensorflow.org/music-vae) unaotumia visimbuaji otomatiki kujifunza kujenga upya muziki. Fanya [majaribio](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) kwa kutumia maktaba hii ili kuona unachoweza kuunda.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Mapitio na kujisomea

Kwa rejea, soma zaidi kuhusu visimbuaji otomatiki katika nyenzo hizi:

* [Kujenga visimbuaji otomatiki katika Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Chapisho la blogu kwenye NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Visimbuaji Otomatiki vya Variational Vimefafanuliwa](https://kvfrans.com/variational-autoencoders-explained/)
* [Visimbuaji Otomatiki vya Variational vya Masharti](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Kazi ya nyumbani

Mwishoni mwa [daftari hili linalotumia TensorFlow](AutoencodersTF.ipynb), utapata “task” — itumie kama kazi yako ya nyumbani.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->