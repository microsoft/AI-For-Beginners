# Mitandao ya Data za Aina Nyingi

Baada ya mafanikio ya miundo ya transformer katika kutatua kazi za NLP, usanifu unaofanana umetumika katika maono ya kompyuta. Miundo ya multimodal huchanganya aina tofauti za data, kama vile picha na maandishi. Somo hili linatanguliza CLIP, inayolinganishia picha na maandishi, kisha jenereta zinazounda picha kutoka kwenye maandishi: DALL·E (ni modeli iliyositishwa, imehifadhiwa kama kumbukumbu) na modeli za maandishi-hadi-picha zinazopangishwa ambazo zimechukua nafasi yake.

## Mafunzo ya Awali ya Lugha-Picha ya Kulinganisha (CLIP)

Wazo kuu la CLIP ni kuweza kulinganisha vidokezo vya maandishi na picha na kubaini jinsi picha hiyo inavyolingana na kidokezo.

![CLIP hutumia visimbaji tofauti vya picha na maandishi kulinganisha uwakilishaji wa jozi](../../../../../translated_images/sw/clip-arch.b3dbf20b4e8ed8be.webp)

> *Picha kutoka [chapisho la blogu la CLIP la OpenAI](https://openai.com/index/clip/)*

Modeli hufunzwa kwa picha zilizopatikana kwenye Intaneti na maelezo yake mafupi. Kwa kila kundi, tunachukua jozi N za (picha, maandishi), na kuzibadilisha kuwa uwakilishaji wa vekta I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Kisha uwakilishaji huo hulinganishwa. Kazi ya upotevu hufafanuliwa ili kuongeza ufanano wa kosini kati ya vekta zinazolingana na jozi moja (kwa mfano I<sub>i</sub> na T<sub>i</sub>), na kupunguza ufanano wa kosini kati ya jozi nyingine zote. Hiyo ndiyo sababu mbinu hii inaitwa **ya kulinganisha**.

Modeli na maktaba ya CLIP zinapatikana kwenye [hazina ya GitHub ya OpenAI](https://github.com/openai/CLIP). Mbinu hii imeelezwa katika [chapisho la blogu la CLIP la OpenAI](https://openai.com/index/clip/), na kwa maelezo zaidi katika makala [Kujifunza Miundo ya Maono Inayoweza Kuhamishwa kutoka kwa Usimamizi wa Lugha Asilia](https://arxiv.org/pdf/2103.00020.pdf).

Baada ya modeli hii kufunzwa awali, tunaweza kuipa picha na vidokezo vya maandishi ili kupata alama za ufanano. Kutumia softmax kwenye alama hizo hutoa thamani linganishi za chaguo zilizotolewa, si uwezekano uliorekebishwa unaothibitisha kwamba maelezo ni sahihi. Alama na utabiri hutegemea vidokezo na chaguo mbadala zilizochaguliwa. CLIP inaweza kutumika kwa kazi kadhaa:

**Uainishaji wa Picha**

Tuseme tunahitaji kuainisha picha kuwa paka, mbwa na binadamu, kwa mfano. Katika hali hii, tunaweza kuipa modeli picha na mfululizo wa vidokezo vya maandishi: "*picha ya paka*", "*picha ya mbwa*", "*picha ya binadamu*". Chagua kidokezo chenye alama ya juu zaidi ya ufanano, huku ukikumbuka kwamba maelezo sahihi huenda yasiwe miongoni mwa chaguo.

![Mchoro uleule wa CLIP: kila picha hupimwa kulingana na kila kidokezo cha maandishi kwenye gridi; uainishaji huchagua alama ya juu zaidi katika safu ya picha moja](../../../../../translated_images/sw/clip-class.3af42ef0b2b19369.webp)

> *Picha kutoka [chapisho la blogu la CLIP la OpenAI](https://openai.com/index/clip/)*

**Utafutaji wa Picha kwa Kutumia Maandishi**

Tunaweza pia kufanya kinyume chake. Ikiwa tuna mkusanyiko wa picha, tunaweza kuupa modeli mkusanyiko huo na kidokezo cha maandishi — kisha tutapata picha inayofanana zaidi na kidokezo hicho.

## ✍️ Mfano: [Kutumia CLIP kwa Uainishaji wa Picha na Utafutaji wa Picha](Clip.ipynb)

Fungua [Clip.ipynb](Clip.ipynb) daftari ili kuona CLIP ikifanya kazi.

## Uzalishaji wa Picha kwa VQGAN+CLIP

CLIP pia inaweza kutumika kwa **uzalishaji wa picha** kutoka kwa kidokezo cha maandishi. Ili kufanya hivyo, tunahitaji **modeli ya jenereta** inayoweza kutengeneza picha kutokana na ingizo fulani la vekta. Mojawapo ya modeli hizo huitwa [VQGAN](https://compvis.github.io/taming-transformers/) (GAN Iliyokwantishwa kwa Vekta).

Mbinu ya VQGAN huchanganya kisimbaji na kisimbuaji cha picha cha konvolusheni na **kitabu cha misimbo**, —mkusanyiko wa vipande vya picha vinavyoweza kutumika tena. Wakati wa mafunzo, **mbaguzi** wa vipande husaidia kisimbuaji kutoa maelezo halisi. Mbaguzi ni mtandao unaohukumu kama kila kipande cha picha kinaonekana halisi. Kisha transformer ya autoregressive hujifunza kutabiri mfuatano wa maingizo ya kitabu cha misimbo; hivi ndivyo kazi ya awali inavyotengeneza picha mpya. Uboreshaji tofauti unaoongozwa na CLIP unaweza kutumia kisimbuaji bila kuchukua sampuli kutoka kwenye transformer hiyo.

Pata maelezo zaidi kuhusu VQGAN kwenye tovuti ya [Taming Transformers](https://compvis.github.io/taming-transformers/) .

VQGAN wala GAN ya kawaida haihakikishi picha yenye mshikamano kwa kila ingizo. Mwongozo wa CLIP hutoa njia ya kuelekeza uzalishaji kwenye maelezo ya maandishi, bila kuhakikisha kwamba matokeo yataendana nayo.

![Jenereta hutengeneza picha ambayo CLIP huilinganisha na kidokezo cha maandishi; ulinganisho huo huongoza uboreshaji](../../../../../translated_images/sw/vqgan.5027fe05051dfa31.webp)

Ili kutengeneza picha inayolingana na kidokezo cha maandishi, tunaanza na vekta ya usimbaji nasibu ambayo hupitishwa kupitia VQGAN ili kutoa picha. Kisha CLIP hutumika kutoa kazi ya upotevu inayoonyesha jinsi picha inavyolingana na kidokezo cha maandishi. Lengo ni kupunguza upotevu huu kwa kutumia uenezaji wa nyuma ili kurekebisha vigezo vya vekta ya ingizo.

Maktaba iliyotekeleza VQGAN+CLIP iliitwa [Pixray](https://github.com/pixray/pixray). Tawi lake kuu halijabadilika tangu 2022, kwa hiyo lichukulie kama mfano wa kihistoria badala ya zana ya kuanzia nayo.

![Picha iliyotengenezwa na Pixray](../../../../../translated_images/sw/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Picha iliyotengenezwa na Pixray](../../../../../translated_images/sw/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Picha iliyotengenezwa na Pixray](../../../../../translated_images/sw/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Picha iliyotengenezwa kwa kidokezo *picha ya karibu ya uso wa mwalimu kijana wa fasihi, mwanamume, iliyochorwa kwa rangi za maji na akiwa na kitabu* | Picha iliyotengenezwa kwa kidokezo *picha ya karibu ya uso wa mwalimu kijana wa sayansi ya kompyuta, mwanamke, iliyochorwa kwa rangi za mafuta na akiwa na kompyuta* | Picha iliyotengenezwa kwa kidokezo *picha ya karibu ya uso wa mwalimu mzee wa hisabati, mwanamume, mbele ya ubao, iliyochorwa kwa rangi za mafuta*

> Picha kutoka kwenye mkusanyiko wa **Walimu Bandia** uliokusanywa na [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (iliyositishwa) na kilichochukua nafasi yake

DALL·E ilikuwa familia ya kwanza ya OpenAI ya maandishi-hadi-picha iliyojulikana sana. Sasa **imesitishwa**, kwa hiyo huwezi kuiendesha leo. Bado inafaa kuijua kama historia, kwa sababu matoleo yake mawili yalitumia mawazo mawili tofauti.

* **DALL·E 1** ([tangazo lake](https://openai.com/index/dall-e/)) ilikuwa toleo la GPT-3 lenye vigezo bilioni 12. Ilisoma maandishi na picha kama mtiririko mmoja wa tokeni, hivyo ingeweza kuendeleza kidokezo cha maandishi kwa tokeni za picha.
* **DALL·E 2** ([tangazo lake](https://openai.com/index/dall-e-2/)) ilitumia **modeli ya usambazaji** iliyoongozwa na upachikaji wa picha wa CLIP badala ya mtiririko mmoja wa tokeni. Modeli ya usambazaji huanza na kelele nasibu na kuiondoa hatua kwa hatua. Tazama [maelezo ya utafiti ya waandishi](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

Ukurasa wa OpenAI kuhusu [miundo iliyositishwa](https://developers.openai.com/api/docs/deprecations) (uliotazamwa tarehe 2026-12-11) unataja `dall-e-2` na `dall-e-3` ikiwa na tarehe ya kuzimwa ya 12 Mei 2026, na kuelekeza kwenye mwongozo wake wa uzalishaji wa picha kama mbadala. Orodha ya modeli zinazouzwa moja kwa moja na Azure kwenye Microsoft Learn [orodha ya modeli zinazouzwa moja kwa moja na Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (iliyotazamwa tarehe 2026-12-11) haitaji tena modeli yoyote ya DALL·E. Hatukuweza kuthibitisha lini DALL·E 1 iliacha kupatikana.

### Modeli za sasa za maandishi-hadi-picha

Katika Microsoft Foundry, modeli za maandishi-hadi-picha sasa zinatoka hasa katika familia mbili: modeli za OpenAI za **gpt-image** na modeli za Microsoft za **MAI-Image** . Ukurasa wa Learn uliotajwa hapo juu unaorodhesha modeli za gpt-image, na maabara ya hiari ya [modeli za picha za MAI](../../4-ComputerVision/X1-MAIVision/README.md) hutumia API ya MAI-Image.

Zinatofautianaje na mbinu za 2021 na 2022? Usambazaji, wazo lililotumika katika DALL·E 2, sasa ni msingi wa kawaida wa jenereta za picha, na Microsoft inaeleza MAI-Image 2.7 kuwa inategemea usambazaji katika [kadi yake ya modeli](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (PDF tuliyoisoma ina tarehe ya Novemba 2026). Hatukuweza kupata maelezo yanayolingana ya usanifu wa modeli za gpt-image, kwa hiyo hatutoi dai kuhusu hilo. Tofauti mbili za kiutendaji ni rahisi zaidi kuthibitisha: modeli za sasa zinaweza pia **kuhariri** picha unayotoa, na unazitumia kama huduma inayopangishwa kupitia utumaji wako mwenyewe, badala ya kuendesha modeli mwenyewe.

Majina na tarehe za modeli hubadilika haraka, kwa hiyo jedwali hili ni muhtasari wa wakati huu, si pendekezo. Angalia [ratiba ya Microsoft Foundry ya kusitisha modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) kabla ya kutumia modeli yoyote.

**Modeli za picha kufikia Desemba 2026** (Microsoft Learn, imesomwa tarehe 2026-12-11)

| Modeli | Hali | Tarehe ya kusitishwa |
|---|---|---|
| gpt-image-1 | Toleo la majaribio | 2026-10-28 (tayari imesitishwa) |
| gpt-image-1-mini | Inapatikana kwa jumla | 2027-04-07 |
| gpt-image-1.5 | Inapatikana kwa jumla | 2027-06-16 |
| gpt-image-2 | Inapatikana kwa jumla | 2027-10-21 |
| gpt-image-2.5-flare | Inapatikana kwa jumla | 2027-09-09 |
| gpt-image-2.5-sunburst | Inapatikana kwa jumla | 2027-09-09 |
| MAI-Image-2.6 na 2.6-Flash | Inapatikana kwa jumla kwenye ratiba ya kusitisha modeli, Toleo la majaribio kwenye ukurasa wa modeli | 2027-05-01 |
| MAI-Image-2.7 na 2.7-Flash | Toleo la majaribio | haijaorodheshwa |

Tarehe za API ya OpenAI yenyewe zinaweza kutofautiana na tarehe za Azure. Kwa mfano, ukurasa wa OpenAI kuhusu miundo iliyositishwa unataja `gpt-image-2` ikiwa na tarehe ya kuzimwa ya 10 Februari 2027, iliyo mapema kuliko tarehe ya Azure iliyo hapo juu. Kila mara angalia jukwaa utakayotumia. Pia hatukuweza kuthibitisha kama kila modeli iko wazi kwa watumiaji wapya au inahitaji usajili; ukurasa wa Microsoft kuhusu [ufikiaji wenye masharti](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) unasema kwamba usajili unahitajika tu kwa modeli zilizoainishwa kuwa na ufikiaji wenye masharti.

### Maandishi-hadi-video

Modeli pia zinaweza kutengeneza video fupi kutoka kwenye maandishi. Sora ya OpenAI ndiyo inayojulikana zaidi. Makala ya usaidizi ya OpenAI [ya usaidizi](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (iliyosomwa tarehe 2026-12-11) inasema kwamba huduma za Sora kwenye wavuti na programu zilikomeshwa tarehe 26 Aprili 2026, na API ya Sora tarehe 24 Septemba 2026. Ukurasa huohuo wa miundo iliyositishwa unaorodhesha `sora-2` bila mbadala unaolingana moja kwa moja. Hata hivyo, ukurasa wa modeli wa Microsoft Learn bado uliieleza `sora-2` kama “inayojaribiwa” siku hiyo hiyo, na hatukuweza kuthibitisha tarehe yake ya kuzimwa kwenye Azure. Kwa kuwa vyanzo vinatofautiana, somo hili halitumii wala kupendekeza modeli ya video.

## Picha za mwaka 2023

Picha hizi tatu zilitengenezwa Juni 2023 kwa kutumia DALL·E 2, ambayo sasa imesitishwa. Zinaonyesha uwezo wa jenereta za picha wakati huo; tumia modeli ya sasa ikiwa ungependa kurudia jaribio hilo.

![Picha ya karibu ya uso wa mwalimu kijana wa fasihi, mwanamume, akiwa ameshika kitabu, iliyochorwa kwa rangi za maji](../../../../../translated_images/sw/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Picha ya karibu ya uso wa mwalimu kijana wa sayansi ya kompyuta, mwanamke, akiwa na kompyuta, iliyochorwa kwa rangi za mafuta](../../../../../translated_images/sw/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Picha ya mwalimu mzee wa hisabati, mwanamume, akiwa amesimama mbele ya ubao, iliyochorwa kwa rangi za mafuta](../../../../../translated_images/sw/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Juni 2023, DALL·E 2 (imesitishwa). Kidokezo: *picha ya karibu ya uso wa mwalimu kijana wa fasihi, mwanamume, iliyochorwa kwa rangi za maji na akiwa na kitabu* | Juni 2023, DALL·E 2 (imesitishwa). Kidokezo: *picha ya karibu ya uso wa mwalimu kijana wa sayansi ya kompyuta, mwanamke, iliyochorwa kwa rangi za mafuta na akiwa na kompyuta* | Juni 2023, DALL·E 2 (imesitishwa). Kidokezo: *picha ya karibu ya uso wa mwalimu mzee wa hisabati, mwanamume, mbele ya ubao, iliyochorwa kwa rangi za mafuta*

Picha zinazozalishwa zinaweza kuakisi upendeleo uliopo kwenye data ya mafunzo au kuwakilisha watu na maelezo yao vibaya. Tathmini matokeo kulingana na matumizi yaliyokusudiwa, wajulishe watu picha inapotengenezwa na AI, na usichukulie maudhui yaliyotengenezwa kama ushahidi.

## Kujaribu modeli inayopangishwa ya maandishi-hadi-picha

Ikiwa ungependa kutengeneza na kuhariri picha kwa kutumia modeli ya sasa inayopangishwa, angalia maabara ya hiari ya [modeli za picha za MAI](../../4-ComputerVision/X1-MAIVision/README.md). Inahitaji akaunti ya Azure, hugharimu pesa kwa kila picha, na ilijaribiwa moja kwa moja kwenye modeli moja tarehe 2026-12-11.

## Marejeo

* Makala ya VQGAN: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Makala ya CLIP: [Kujifunza Miundo ya Maono Inayoweza Kuhamishwa kutoka kwa Usimamizi wa Lugha Asilia](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->