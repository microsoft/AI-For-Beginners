# Kuwakilisha Maandishi kama Tensori

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Uainishaji wa Maandishi

Katika sehemu ya kwanza ya sehemu hii, tutazingatia **jukumu la uainishaji wa maandishi** . Tutatumia seti ya data ya [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) , ambayo ina makala za habari kama ifuatavyo:

* Kategoria: Sayansi/Teknolojia
* Kichwa: Kampuni ya Ky. Yapata Ruzuku ya Kuchunguza Peptidi (AP)
* Maandishi: AP - Kampuni iliyoanzishwa na mtafiti wa kemia katika Chuo Kikuu cha Louisville ilipata ruzuku ya kuendeleza...

Lengo letu litakuwa kuainisha habari katika mojawapo ya kategoria kulingana na maandishi.

## Kuwakilisha maandishi

Ikiwa tunataka kutatua kazi za Uchakataji wa Lugha Asilia (NLP) kwa kutumia mitandao ya neva, tunahitaji njia fulani ya kuwakilisha maandishi kama tensori. Kompyuta tayari zinawakilisha herufi za maandishi kama nambari zinazolingana na fonti kwenye skrini yako, kwa kutumia usimbaji kama ASCII au UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/sw/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Chanzo cha picha](https://www.seobility.net/en/wiki/ASCII)

Kama binadamu, tunaelewa kila herufi **inawakilisha nini**, na jinsi herufi zote zinavyoungana kuunda maneno ya sentensi. Hata hivyo, kompyuta zenyewe hazina uelewa huo, na mtandao wa neva hulazimika kujifunza maana wakati wa mafunzo.

Kwa hiyo, tunaweza kutumia mbinu tofauti tunapowakilisha maandishi:

* **Uwakilishaji wa kiwango cha herufi**, tunapowakilisha maandishi kwa kuchukulia kila herufi kama nambari. Kwa kuwa tuna *C* herufi tofauti katika korpasi yetu ya maandishi, neno *Hello* lingewakilishwa na tenzori ya 5x*C* Kila herufi lingelingana na safu wima ya tenzori katika usimbaji wa one-hot.
* **Uwakilishaji wa kiwango cha neno**, ambapo tunaunda **msamiati** wa maneno yote katika maandishi yetu, kisha tunawakilisha maneno kwa kutumia usimbaji wa one-hot. Mbinu hii ni bora kwa kiasi fulani, kwa sababu kila herufi peke yake haina maana kubwa; hivyo, kwa kutumia dhana za kisemantiki za kiwango cha juu zaidi—maneno—tunarahisisha kazi ya mtandao wa neva. Hata hivyo, kwa kuwa kamusi ni kubwa, tunahitaji kushughulikia tensori zenye vipimo vingi na thamani chache zisizo sifuri.

Bila kujali uwakilishi, kwanza tunahitaji kubadilisha maandishi kuwa mfuatano wa **tokeni**, ambapo tokeni moja inaweza kuwa herufi, neno, au wakati mwingine hata sehemu ya neno. Kisha, tunabadilisha tokeni kuwa nambari, kwa kawaida kwa kutumia **msamiati**, na nambari hii inaweza kuingizwa kwenye mtandao wa neva kwa kutumia usimbaji wa one-hot.

## N-Gramu

Katika lugha asilia, maana sahihi ya maneno inaweza kubainishwa tu kwa kuzingatia muktadha. Kwa mfano, maana za *mtandao wa neva* na *mtandao wa uvuvi* ni tofauti kabisa. Njia mojawapo ya kuzingatia hili ni kujenga modeli yetu kwa kutumia jozi za maneno, na kuchukulia jozi hizo kama tokeni tofauti za msamiati. Kwa njia hii, sentensi *Ninapenda kwenda kuvua samaki* itawakilishwa na mfuatano ufuatao wa tokeni: *Ninapenda*, *napenda kwenda*, *kwenda kuvua*, *kuvua samaki*. Tatizo la mbinu hii ni kwamba ukubwa wa kamusi huongezeka sana, na michanganyiko kama vile *kwenda kuvua samaki* na *kwenda kufanya manunuzi* huwakilishwa na tokeni tofauti, ambazo hazina ufanano wowote wa kisemantiki licha ya kuwa na kitenzi kilekile.  

Katika baadhi ya hali, tunaweza pia kufikiria kutumia tri-gramu—michanganyiko ya maneno matatu. Kwa hiyo, mbinu hii mara nyingi huitwa **n-gramu**. Pia, ina maana kutumia n-gramu pamoja na uwakilishi wa kiwango cha herufi; katika hali hiyo, n-gramu zitakaribiana na silabi tofauti.

## Mfuko wa Maneno na TF/IDF

Tunapotatua kazi kama vile uainishaji wa maandishi, tunahitaji kuweza kuwakilisha maandishi kwa vekta moja yenye ukubwa usiobadilika, ambayo tutaitumia kama ingizo la kiainishaji cha mwisho chenye tabaka mnene. Mojawapo ya njia rahisi zaidi za kufanya hivyo ni kuunganisha uwakilishi wa kila neno, kwa mfano kwa kujumlisha. Tukijumlisha usimbaji wa one-hot wa kila neno, tutapata vekta ya marudio inayoonyesha ni mara ngapi kila neno linatokea ndani ya maandishi. Uwakilishi huu wa maandishi huitwa **mfuko wa maneno** (BoW).

<img src="../../../../../translated_images/sw/bow.3811869cff59368d.webp" width="90%"/>

> Picha imechorwa na mwandishi

BoW huwakilisha hasa maneno yanayotokea kwenye maandishi na idadi ya mara yanapotokea, jambo ambalo kwa hakika linaweza kuonyesha vizuri mada ya maandishi. Kwa mfano, makala ya habari kuhusu siasa huenda ikawa na maneno kama vile *rais* na *nchi*, ilhali chapisho la kisayansi lingeweza kuwa na maneno kama vile *kigonga chembe*, *kilichogunduliwa*, n.k. Kwa hiyo, marudio ya maneno mara nyingi yanaweza kuonyesha vizuri maudhui ya maandishi.

Tatizo la BoW ni kwamba baadhi ya maneno ya kawaida, kama vile *na*, *ni*, n.k., hutokea katika maandishi mengi na huwa na marudio ya juu zaidi, hivyo kuficha maneno ambayo ni muhimu hasa. Tunaweza kupunguza umuhimu wa maneno hayo kwa kuzingatia mara ambazo maneno hutokea katika mkusanyiko mzima wa nyaraka. Hili ndilo wazo kuu la mbinu ya TF/IDF, ambayo imefafanuliwa kwa undani zaidi katika daftari zilizoambatishwa kwenye somo hili.

Hata hivyo, hakuna mojawapo ya mbinu hizo inayoweza kuzingatia kikamilifu **semantiki** za maandishi. Tunahitaji modeli za mitandao ya neva zenye uwezo zaidi kufanya hivyo; tutazijadili baadaye katika sehemu hii.

## ✍️ Mazoezi: Uwakilishaji wa Maandishi

Endelea na masomo yako katika daftari zifuatazo:

* [Uwakilishaji wa Maandishi kwa PyTorch](TextRepresentationPyTorch.ipynb)
* [Uwakilishaji wa Maandishi kwa TensorFlow](TextRepresentationTF.ipynb)

## Hitimisho

Kufikia sasa, tumejifunza mbinu zinazoweza kuongeza uzito wa marudio kwa maneno tofauti. Hata hivyo, haziwezi kuwakilisha maana au mpangilio. Kama alivyosema mwanaisimu maarufu J. R. Firth mwaka wa 1935, "Maana kamili ya neno daima hutegemea muktadha, na hakuna uchunguzi wa maana unaoweza kuchukuliwa kwa uzito ukiitenga na muktadha." Baadaye katika kozi hii tutajifunza jinsi ya kunasa taarifa za muktadha kutoka kwenye maandishi kwa kutumia uundaji wa modeli za lugha.

## 🚀 Changamoto

Jaribu mazoezi mengine kwa kutumia mfuko wa maneno na modeli tofauti za data. Unaweza kupata msukumo kutoka kwenye [shindano kwenye Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Mapitio na Kujisomea

Jizoeze ujuzi wako wa upachikaji wa maandishi na mbinu za mfuko wa maneno kwenye [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Kazi: Daftari](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->