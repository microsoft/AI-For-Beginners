# Mbinu za Umakini na Transfoma

## [Jaribio kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Mojawapo ya matatizo muhimu zaidi katika nyanja ya NLP ni **tafsiri ya mashine**, ni kazi muhimu inayotegemeza zana kama vile Google Translate. Katika sehemu hii, tutazingatia tafsiri ya mashine, au, kwa ujumla zaidi, kazi yoyote ya *mfuatano-hadi-mfuatano* ya (ambayo pia huitwa **ugeuzaji wa sentensi**).

Kwa kutumia RNN, mfuatano-hadi-mfuatano hutekelezwa kwa mitandao miwili rejeshi, ambapo mtandao mmoja, **kisimbaji**, hubana mfuatano wa ingizo kuwa hali fiche, huku mtandao mwingine, **kisimbuaji**, ukifungua hali hii fiche na kutoa matokeo yaliyotafsiriwa. Kuna matatizo kadhaa katika mbinu hii:

* Hali ya mwisho ya mtandao wa kisimbaji hushindwa kukumbuka mwanzo wa sentensi, hivyo kusababisha ubora duni wa modeli kwa sentensi ndefu
* Maneno yote katika mfuatano yana athari sawa kwenye matokeo. Hata hivyo, kwa uhalisia, maneno mahususi katika mfuatano wa ingizo mara nyingi huwa na athari kubwa zaidi kuliko mengine kwenye matokeo ya mfuatano.

**Mbinu za umakini** hutoa njia ya kupima athari ya kimuktadha ya kila vekta ya ingizo kwenye kila ubashiri wa matokeo wa RNN. Utekelezaji wake hufanywa kwa kuunda miunganisho ya mkato kati ya hali za kati za RNN ya ingizo na RNN ya matokeo. Kwa njia hii, tunapozalisha alama ya matokeo y<sub>t</sub>, tunazingatia hali zote fiche za ingizo h<sub>i</sub>, zikiwa na vigawo tofauti vya uzani &alpha;<sub>t,i</sub>.

![Picha inayoonyesha kisimbaji/na modeli ya kisimbuaji yenye safu ya umakini ya kujumlisha](../../../../../translated_images/sw/encoder-decoder-attention.7a726296894fb567.webp)

> Modeli ya kisimbaji-kisimbuaji yenye utaratibu wa umakini wa kujumlisha katika [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), imenukuliwa kutoka [chapisho hili la blogu](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Matriki ya umakini {&alpha;<sub>i,j</sub>} huonyesha kiwango ambacho maneno fulani ya ingizo huchangia katika kuzalisha neno fulani katika mfuatano wa matokeo. Hapa chini kuna mfano wa matriki kama hiyo:

![Picha inayoonyesha mpangilio wa ulinganifu uliopatikana na RNNsearch-50, kutoka Bahdanau - arviz.org](../../../../../translated_images/sw/bahdanau-fig3.09ba2d37f202a6af.webp)

> Kielelezo kutoka [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Kielelezo cha 3)

Mbinu za umakini zinachangia kwa kiasi kikubwa mafanikio ya sasa au yanayokaribia kuwa ya sasa katika NLP. Hata hivyo, kuongeza umakini huongeza sana idadi ya vigezo vya modeli, jambo lililosababisha matatizo ya upanuzi kwa RNN. Kizuizi kikuu cha kupanua RNN ni kwamba hali rejeshi ya modeli hufanya iwe vigumu kupanga mafunzo katika makundi na kuyatekeleza sambamba. Katika RNN, kila kipengele cha mfuatano lazima kichakatwe kwa mpangilio, kumaanisha kwamba hakiwezi kutekelezwa sambamba kwa urahisi.

![Kisimbaji husoma herufi za Kichina huku kisimbuaji kikitoa kauli ya Kiingereza “Maarifa ni nguvu.”](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Kielelezo kutoka [Blogu ya Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Kupitishwa kwa mbinu za umakini pamoja na kizuizi hiki kulisababisha kuundwa kwa modeli za Transformer tunazozijua na kuzitumia leo, kuanzia BERT (2018) hadi familia ya GPT ya modeli kubwa za lugha.

## Modeli za Transformer

Mojawapo ya mawazo makuu ya transfoma ni kuepuka hali ya mfuatano ya RNN na kuunda modeli inayoweza kutekelezwa sambamba wakati wa mafunzo. Hili hufanikishwa kwa kutumia mawazo mawili:

* usimbaji wa nafasi
* kutumia utaratibu wa umakini binafsi ili kunasa ruwaza badala ya RNN (au CNN) (ndiyo maana makala inayoanzisha transfoma inaitwa *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Usimbaji wa Nafasi/Uwakilishaji wa vekta

Wazo la usimbaji wa nafasi ni kama ifuatavyo. 
1. Tunapotumia RNN, nafasi linganishi ya tokeni huwakilishwa na idadi ya hatua, kwa hivyo haihitaji kuwakilishwa waziwazi. 
2. Hata hivyo, tunapohamia kwenye umakini, tunahitaji kujua nafasi linganishi za tokeni ndani ya mfuatano. 
3. Ili kupata usimbaji wa nafasi, tunaongeza mfuatano wa nafasi za tokeni ndani ya mfuatano kwenye mfuatano wetu wa tokeni (yaani, mfuatano wa nambari 0, 1, 2, ...; kielelezo hapa chini huanza kuhesabu kuanzia 1, na hufanya kazi vivyo hivyo).
4. Kisha tunachanganya nafasi ya tokeni na vekta ya uwakilishaji wa tokeni. Ili kubadilisha nafasi (kamili) kuwa vekta, tunaweza kutumia mbinu tofauti:

* Uwakilishaji wa nafasi unaoweza kufunzwa, sawa na uwakilishaji wa tokeni. Hii ndiyo mbinu tunayozingatia hapa. Tunaweka safu za uwakilishaji juu ya tokeni na nafasi zake, na hivyo kupata vekta za uwakilishaji zenye vipimo sawa, ambazo kisha tunazijumlisha.
* Utendaji usiobadilika wa usimbaji wa nafasi, kama ulivyopendekezwa katika makala ya awali.

<img src="../../../../../translated_images/sw/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Picha na mwandishi

Matokeo tunayopata kwa kutumia uwakilishaji wa nafasi hujumuisha tokeni ya awali pamoja na nafasi yake ndani ya mfuatano.

### Umakini Binafsi wa Vichwa Vingi

Kisha, tunahitaji kunasa baadhi ya ruwaza ndani ya mfuatano wetu. Ili kufanya hivyo, transfoma hutumia utaratibu wa **umakini binafsi** ambao kimsingi ni umakini unaotumika kwa mfuatano uleule kama ingizo na matokeo. Kutumia umakini binafsi hutuwezesha kuzingatia **muktadha** ndani ya sentensi na kuona ni maneno gani yanahusiana. Kwa mfano, hutuwezesha kuona maneno yanayorejelewa na viwakilishi virejeshi, kama vile *it*, na pia kuzingatia muktadha:

![Katika “Mnyama hakuvuka barabara kwa sababu alikuwa amechoka sana”, umakini kutoka kwa “it” unaelekezwa zaidi kwenye “mnyama”. Neno “tired” likibadilishwa kuwa “wide”, umakini unaelekezwa zaidi kwenye “barabara”.](../../../../../translated_images/sw/CoreferenceResolution.861924d6d384a7d6.webp)

> Picha kutoka kwenye [Blogu ya Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Katika transfoma, tunatumia **Umakini wa Vichwa Vingi** ili kuipa mtandao uwezo wa kunasa aina kadhaa tofauti za utegemezi, k.m. mahusiano ya maneno ya muda mrefu dhidi ya muda mfupi, virejelezi dhidi ya mambo mengine, n.k.

[Daftari la TensorFlow](TransformersTF.ipynb) lina maelezo zaidi kuhusu utekelezaji wa safu za transfoma.

### Umakini wa Kisimbaji-Kisimbuaji

Katika transfoma, umakini hutumika katika sehemu mbili:

* Kunasa ruwaza ndani ya matini ya ingizo kwa kutumia umakini binafsi
* Kufanya tafsiri ya mfuatano — hii ndiyo safu ya umakini kati ya kisimbaji na kisimbuaji.

Umakini wa kisimbaji-kisimbuaji unafanana sana na utaratibu wa umakini unaotumiwa katika RNN, kama ilivyoelezwa mwanzoni mwa sehemu hii. Mchoro huu uliohuishwa unaeleza jukumu la umakini wa kisimbaji-kisimbuaji.

![GIF iliyohuishwa inayoonyesha jinsi tathmini zinavyofanywa katika modeli za transfoma.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Kwa kuwa kila nafasi ya ingizo hupangwa kivyake kwa kila nafasi ya matokeo, transfoma zinaweza kutekelezwa sambamba vizuri zaidi kuliko RNN, na hivyo kuwezesha modeli kubwa zaidi na zenye uwezo mpana zaidi wa lugha. Kila kichwa cha umakini kinaweza kutumiwa kujifunza mahusiano tofauti kati ya maneno, yanayoboresha kazi za uchakataji wa lugha asilia zinazofuata.

## BERT

**BERT** (Uwakilishi wa Kisimbaji Pacha kutoka kwa Transfoma) ni mtandao mkubwa sana wa transfoma wenye tabaka nyingi, wenye tabaka 12 kwa *BERT-base*, na 24 kwa *BERT-large*. Kwanza, modeli hufunzwa awali kwa mkusanyiko mkubwa wa data za matini (Wikipedia + vitabu) kwa kutumia mafunzo yasiyosimamiwa (kutabiri maneno yaliyofichwa katika sentensi). Wakati wa mafunzo ya awali, modeli hupata uelewa mkubwa wa lugha, ambao baadaye unaweza kutumiwa pamoja na seti nyingine za data kwa kutumia urekebishaji mzuri. Mchakato huu huitwa **ujifunzaji wa uhamishaji**.

![BERT hupokea sentensi yenye neno lililofichwa na kutabiri neno hilo kutokana na matokeo katika nafasi ya neno lililofichwa.](../../../../../translated_images/sw/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Picha [chanzo](http://jalammar.github.io/illustrated-bert/)

## ✍️ Mazoezi: Transfoma

Endelea kujifunza katika daftari zifuatazo:

* [Transfoma katika PyTorch](TransformersPyTorch.ipynb)
* [Transfoma katika TensorFlow](TransformersTF.ipynb)

## Hitimisho

Katika somo hili umejifunza kuhusu Transfoma na Mbinu za Umakini, ambazo zote ni zana muhimu katika seti ya zana za NLP. Kuna aina nyingi za usanifu wa Transformer, zikiwemo BERT, DistilBERT, BigBird, GPT na nyinginezo, zinazoweza kurekebishwa vizuri. Kifurushi cha [HuggingFace](https://github.com/huggingface/) hutoa hazina ya kufundishia nyingi ya usanifu huu kwa kutumia PyTorch. Transformers v5 haitumii tena TensorFlow, kwa hivyo [daftari la TensorFlow](TransformersTF.ipynb) hutekeleza kizuizi cha transfoma kwa kutumia Keras na halitumii modeli za Hugging Face.

## 🚀 Changamoto

## [Jaribio baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Mapitio na Kujisomea

* [Chapisho la blogu](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), linaloeleza makala ya zamani ya [Attention is all you need](https://arxiv.org/abs/1706.03762) kuhusu transfoma.
* [Mfululizo wa machapisho ya blogu](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) kuhusu transfoma, yanayoeleza usanifu wake kwa kina.

## [Kazi ya nyumbani](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->