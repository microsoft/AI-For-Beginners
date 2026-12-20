# Ugawaji wa Picha

Tumejifunza hapo awali kuhusu Utambuzi wa Vitu, unaotuwezesha kupata vitu kwenye picha kwa kutabiri *visanduku vyake vya mipaka*. Hata hivyo, kwa baadhi ya kazi hatuhitaji tu visanduku vya mipaka, bali pia tunahitaji mahali halisi zaidi pa vitu. Kazi hii huitwa  **ugawaji**.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Ugawaji unaweza kutazamwa kama **uainishaji wa pikseli**, ilhali kwa **kila** pikseli ya picha tunapaswa kutabiri darasa lake (*mandharinyuma* ikiwa mojawapo ya madarasa). Kuna algoriti kuu mbili za ugawaji:

* **Ugawaji wa Kisemantiki** huonyesha tu darasa la pikseli, na hautofautishi vitu mbalimbali vya darasa moja
* **Ugawaji wa Matukio** hugawa madarasa katika matukio mbalimbali.

Kwa mfano, katika ugawaji wa matukio, kondoo hawa ni vitu tofauti, lakini katika ugawaji wa kisemantiki kondoo wote huwakilishwa na darasa moja.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/sw/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Picha kutoka [chapisho hili la blogu](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Kuna usanifu mbalimbali wa neva kwa ajili ya ugawaji, lakini wote wana muundo sawa. Kwa namna fulani, unafanana na kisimbuaji kiotomatiki ulichojifunza hapo awali, lakini badala ya kubomoa picha asili, lengo letu ni kubomoa **maski**. Kwa hivyo, mtandao wa ugawaji una sehemu zifuatazo:

* **Kisimbaji** huchota vipengele kutoka kwenye picha ya ingizo
* **Kisimbuaji** hubadilisha vipengele hivyo kuwa **picha ya maski**, yenye ukubwa sawa na idadi ya chaneli inayolingana na idadi ya madarasa.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/sw/segm.92442f2cb42ff4fa.webp" width="80%">

> Picha kutoka [chapisho hili](https://arxiv.org/pdf/2001.05566.pdf)

Tunapaswa kutaja hasa kitendakazi cha hasara kinachotumika kwa ugawaji. Tunapotumia visimbuaji otomatiki vya kawaida, tunahitaji kupima ufanano kati ya picha mbili, na tunaweza kutumia wastani wa kosa la mraba (MSE) kwa kufanya hivyo. Katika ugawaji, kila pikseli kwenye picha ya maski lengwa huwakilisha nambari ya darasa (iliyowekwa usimbaji wa one-hot kwenye mwelekeo wa tatu), kwa hiyo tunapaswa kutumia vitendakazi vya hasara mahususi kwa uainishaji—hasara ya entropia mtambuka, inayokokotolewa kwa wastani wa pikseli zote. Ikiwa maski ni ya mfumo wa jozi— **hasara ya entropia mtambuka ya mfumo wa jozi** (BCE) hutumika.

> ✅ Usimbaji wa one-hot ni njia ya kusimba lebo ya darasa katika vekta yenye urefu unaolingana na idadi ya madarasa. Tazama [makala haya](https://datagy.io/sklearn-one-hot-encode/) kuhusu mbinu hii.

## Ugawaji kwa Picha za Kimatibabu

Katika somo hili, tutaona ugawaji ukitekelezwa kwa kufunza mtandao kutambua nevi za binadamu (zinazojulikana pia kama fuko) kwenye picha za kimatibabu. Chanzo cha picha ni hifadhidata ya picha za dermatoskopi ya PH², iliyoelezwa katika [makala ya Mendonça na wenzake ya mwaka 2013](https://doi.org/10.1109/EMBC.2013.6610779). Kiungo cha awali cha kumbukumbu ya faili hakipatikani, na upakuaji wa sasa ulioidhinishwa pamoja na masharti yake havijathibitishwa. Kabla ya kuendelea, angalia dokezo la usanidi wa hifadhidata katika mojawapo ya daftari. Hifadhidata hii ina picha 200 za madarasa matatu: nevusi ya kawaida, nevusi isiyo ya kawaida, na melanoma. Picha zote pia zina maski inayolingana **ya** kuonyesha mipaka ya nevusi.

> ✅ Mbinu hii inafaa hasa kwa aina hii ya picha za kimatibabu, lakini unaweza kufikiria matumizi gani mengine katika ulimwengu halisi?

<img alt="navi" src="../../../../../translated_images/sw/navi.2f20b727910110ea.webp"/>

> Picha kutoka kwenye hifadhidata ya PH<sup>2</sup> Hifadhidata

Tutafunza modeli ili kutenganisha nevusi yoyote na mandharinyuma yake.

## ✍️ Mazoezi: Ugawaji wa Kisemantiki

Fungua daftari hapa chini ili ujifunze zaidi kuhusu usanifu mbalimbali wa ugawaji wa kisemantiki, ujizoeze kuzitumia, na uzione zikitekelezwa.

* [Ugawaji wa Kisemantiki wa Pytorch](SemanticSegmentationPytorch.ipynb)
* [Ugawaji wa Kisemantiki wa TensorFlow](SemanticSegmentationTF.ipynb)

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Hitimisho

Ugawaji ni mbinu yenye nguvu sana ya uainishaji wa picha, inayovuka visanduku vya mipaka na kufikia uainishaji wa kiwango cha pikseli. Ni mbinu inayotumika katika picha za kimatibabu, miongoni mwa matumizi mengine.

## 🚀 Changamoto

Ugawaji wa mwili ni mojawapo tu ya kazi za kawaida tunazoweza kufanya kwa picha za watu. Kazi nyingine muhimu ni pamoja na **utambuzi wa mifupa** na **utambuzi wa mkao**. Jaribu [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) ili kuona jinsi maktaba inavyoweza kutumika katika utambuzi wa mkao.

## Mapitio na Kujisomea

Hii [makala ya Wikipedia](https://wikipedia.org/wiki/Image_segmentation) inatoa muhtasari mzuri wa matumizi mbalimbali ya mbinu hii. Jifunze zaidi mwenyewe kuhusu matawi madogo ya ugawaji wa matukio na ugawaji wa panoptiki katika uwanja huu wa utafiti.

## [Zoezi la Nyumbani](lab/README.md)

Katika maabara hii, jaribu **ugawaji wa mwili wa binadamu** ukitumia [Seti ya Data ya Segmentation Full Body MADS](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) kutoka Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->