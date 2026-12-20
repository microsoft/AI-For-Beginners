# Mitandao ya uzalishaji

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Mitandao ya neva inayojirudia (RNN) na vibadala vyake vya seli zenye milango, kama vile Long Short Term Memory Cells (LSTM) na Gated Recurrent Units (GRU) hutoa utaratibu wa kuunda miundo ya lugha kwa kuwa inaweza kujifunza mpangilio wa maneno na kutoa utabiri wa neno linalofuata katika mfuatano. Hii hutuwezesha kutumia RNN kwa **majukumu ya uzalishaji**, kama vile utengenezaji wa kawaida wa maandishi, tafsiri ya mashine, na hata uwekaji wa maelezo kwenye picha.

> ✅ Fikiria nyakati zote ambazo umenufaika na majukumu ya uzalishaji kama vile kukamilisha maandishi unapoandika. Chunguza programu unazopenda ili kuona kama zilitumia RNN.

Katika usanifu wa RNN tulioujadili katika kitengo kilichotangulia, kila kitengo cha RNN kilitoa hali fiche inayofuata kama matokeo. Hata hivyo, tunaweza pia kuongeza tokeo jingine kwa kila kitengo kinachojirudia, jambo litakalotuwezesha kutoa **mfuatano** (wenye urefu sawa na mfuatano wa awali). Zaidi ya hayo, tunaweza kutumia vitengo vya RNN ambavyo havipokei ingizo katika kila hatua, bali huchukua tu vekta ya hali ya awali, kisha kutoa mfuatano wa matokeo.

Hii huwezesha usanifu mbalimbali wa neva unaoonyeshwa kwenye picha hapa chini:

![Picha inayoonyesha miundo ya kawaida ya mtandao wa neva unaojirudia.](../../../../../translated_images/sw/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Picha kutoka kwenye chapisho la blogu [Ufanisi wa Ajabu wa Mitandao ya Neva Inayojirudia](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) na [Andrej Karpaty](http://karpathy.github.io/)

* **Ingizo moja kwa tokeo moja** ni mtandao wa kawaida wa neva wenye ingizo moja na tokeo moja
* **Ingizo moja kwa matokeo mengi** ni usanifu wa uzalishaji unaopokea thamani moja ya ingizo, na kutoa mfuatano wa thamani za matokeo. Kwa mfano, tukitaka kufundisha mtandao wa **uwekaji wa maelezo kwenye picha** ambao utatoa maelezo ya maandishi ya picha, tunaweza kutumia picha kama ingizo, kuipitisha kwenye CNN ili kupata hali yake fiche, kisha kutumia mnyororo unaojirudia kuzalisha maneno ya maelezo moja baada ya jingine
* **Ingizo nyingi kwa tokeo moja** inalingana na usanifu wa RNN tulioeleza katika kitengo kilichotangulia, kama vile uainishaji wa maandishi
* **Ingizo nyingi kwa matokeo mengi**, au **mfuatano-kwa-mfuatano** inalingana na kazi kama vile **tafsiri ya mashine**, ambapo RNN ya kwanza hukusanya taarifa zote kutoka kwenye mfuatano wa ingizo na kuziweka katika hali fiche, na mnyororo mwingine wa RNN hufungua hali hiyo hatua kwa hatua ili kuunda mfuatano wa matokeo.

Katika kitengo hiki, tutazingatia miundo rahisi ya uzalishaji inayotusaidia kuzalisha maandishi. Ili kurahisisha, tutatumia ugawaji wa tokeni katika kiwango cha herufi.

Tutaifundisha RNN hii kuzalisha maandishi hatua kwa hatua. Katika kila hatua, tutachukua mfuatano wa herufi wenye urefu wa `nchars`, kisha kuiomba mtandao kuzalisha herufi inayofuata kama tokeo kwa kila herufi ya ingizo:

![Picha inayoonyesha mfano wa RNN inayozalisha neno 'HELLO'.](../../../../../translated_images/sw/rnn-generate.56c54afb52f9781d.webp)

Wakati wa kuzalisha maandishi (wakati wa utabiri), tunaanza na **kidokezo**, ambacho hupitishwa kwenye seli za RNN ili kuzalisha hali yake ya kati, kisha uzalishaji huanza kutoka kwenye hali hiyo. Tunazalisha herufi moja kwa wakati mmoja, na kupitisha hali pamoja na herufi iliyozalishwa kwenye seli nyingine ya RNN ili kuzalisha herufi inayofuata, hadi tutakapozalisha herufi za kutosha.

<img src="../../../../../translated_images/sw/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Picha na mwandishi

## ✍️ Mazoezi: Mitandao ya Uzalishaji

Endelea kujifunza kwenye daftari hizi:

* [Mitandao ya Uzalishaji kwa kutumia PyTorch](GenerativePyTorch.ipynb)
* [Mitandao ya Uzalishaji kwa kutumia TensorFlow](GenerativeTF.ipynb)

## Uzalishaji laini wa maandishi na halijoto

Tokeo la kila seli ya RNN ni mgawanyo wa uwezekano wa herufi. Tukichagua kila mara herufi yenye uwezekano mkubwa zaidi kuwa herufi inayofuata katika maandishi yanayozalishwa, mara nyingi maandishi yanaweza kuanza kujirudia kwa mizunguko kati ya mfuatano uleule wa herufi tena na tena, kama katika mfano huu:

```
today of the second the company and a second the company ...
```

Hata hivyo, tukiangalia mgawanyo wa uwezekano wa herufi inayofuata, huenda tofauti kati ya uwezekano michache iliyo juu zaidi isiwe kubwa, kwa mfano herufi moja inaweza kuwa na uwezekano wa 0.2, na nyingine wa 0.19, n.k. Kwa mfano, tunapotafuta herufi inayofuata katika mfuatano '*play*', herufi inayofuata inaweza kuwa nafasi au **e** (kama ilivyo katika neno *player*).

Hii inatupeleka kwenye hitimisho kwamba si mara zote ni "haki" kuchagua herufi yenye uwezekano mkubwa zaidi, kwa sababu kuchagua herufi yenye uwezekano wa pili kwa ukubwa bado kunaweza kutupatia maandishi yenye maana. Ni busara zaidi **kuchagua kwa nasibu** herufi kutoka kwenye mgawanyo wa uwezekano unaotolewa na matokeo ya mtandao. Tunaweza pia kutumia kigezo kinachoitwa **halijoto**, kitakachosawazisha mgawanyo wa uwezekano ikiwa tunataka kuongeza ubahatishaji, au kuufanya uwe na mwinuko zaidi ikiwa tunataka kushikamana zaidi na herufi zenye uwezekano mkubwa zaidi.

Chunguza jinsi uzalishaji huu laini wa maandishi unavyotekelezwa kwenye madaftari yaliyounganishwa hapo juu.

## Hitimisho

Ingawa uzalishaji wa maandishi unaweza kuwa na manufaa wenyewe, faida kuu hutokana na uwezo wa kuzalisha maandishi kwa kutumia RNN kuanzia kwenye vekta fulani ya vipengele vya awali. Kwa mfano, uzalishaji wa maandishi hutumika kama sehemu ya tafsiri ya mashine (ya mfuatano-kwa-mfuatano; katika hali hii, vekta ya hali kutoka kwa *kisimbaji* hutumika kuzalisha au *kusimbua* ujumbe uliotafsiriwa), au kuzalisha maelezo ya maandishi ya picha (ambapo vekta ya vipengele ingetokana na kichimbaji cha CNN).

## 🚀 Changamoto

Jifunze zaidi kuhusu mada hii kupitia Microsoft Learn

* Uzalishaji wa Maandishi kwa kutumia [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Marudio na Kujisomea

Haya hapa baadhi ya makala za kupanua maarifa yako

* Mbinu mbalimbali za uzalishaji wa maandishi kwa kutumia Markov Chain, LSTM na GPT-2: [chapisho la blogu](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Sampuli ya uzalishaji wa maandishi katika [nyaraka za Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Zoezi la vitendo](lab/README.md)

Tumeona jinsi ya kuzalisha maandishi herufi baada ya herufi. Katika maabara, utachunguza uzalishaji wa maandishi katika kiwango cha maneno.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->