# Mitandao ya Neva Inayojirudia

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Katika sehemu zilizotangulia, tumekuwa tukitumia uwakilishi wa kisemantiki wenye taarifa nyingi wa maandishi na kiainishaji rahisi cha mstari juu ya upachikaji. Usanifu huu hunasa maana iliyojumlishwa ya maneno katika sentensi, lakini hauzingatii **mpangilio** wa maneno, kwa sababu operesheni ya ujumlishaji juu ya upachikaji iliondoa taarifa hii kutoka kwa maandishi asilia. Kwa kuwa modeli hizi haziwezi kuiga mpangilio wa maneno, haziwezi kutatua kazi changamano au zenye utata zaidi kama vile uzalishaji wa maandishi au kujibu maswali.

Ili kunasa maana ya mfuatano wa maandishi, tunahitaji kutumia usanifu mwingine wa mtandao wa neva, unaoitwa **mtandao wa neva unaojirudia**, au RNN. Katika RNN, tunapitisha sentensi yetu kwenye mtandao alama moja kwa wakati, na mtandao hutoa **hali**, fulani ambayo kisha tunaipitisha tena kwenye mtandao pamoja na alama inayofuata.

![RNN](../../../../../translated_images/sw/rnn.27f5c29c53d727b5.webp)

> Picha na mwandishi

Kwa kuzingatia mfuatano wa tokeni za ingizo X<sub>0</sub>,...,X<sub>n</sub>, RNN huunda mfuatano wa vizuizi vya mtandao wa neva, na hufunza mfuatano huu mwanzo hadi mwisho kwa kutumia uenezaji wa nyuma. Kila kizuizi cha mtandao huchukua jozi (X<sub>i</sub>,S<sub>i</sub>) kama ingizo, na hutoa S<sub>i+1</sub> kama matokeo. Hali ya mwisho S<sub>n</sub> au (matokeo Y<sub>n</sub>) huingia kwenye kiainishaji cha mstari ili kutoa matokeo. Vizuizi vyote vya mtandao hushiriki uzani uleule, na hufunzwa mwanzo hadi mwisho kwa kutumia upitaji mmoja wa uenezaji wa nyuma.

Kwa kuwa vekta za hali S<sub>0</sub>,...,S<sub>n</sub> hupitishwa kwenye mtandao, unaweza kujifunza utegemezi wa mfuatano kati ya maneno. Kwa mfano, neno *si* linapotokea mahali fulani katika mfuatano, mtandao unaweza kujifunza kukanusha vipengele fulani ndani ya vekta ya hali, na kusababisha ukanushaji.

> ✅ Kwa kuwa uzani wa vizuizi vyote vya RNN kwenye picha iliyo hapo juu unashirikiwa, picha hiyo hiyo inaweza kuwakilishwa kama kizuizi kimoja (upande wa kulia) chenye kitanzi cha mrejesho kinachojirudia, ambacho hurudisha hali ya matokeo ya mtandao kwenye ingizo.

## Muundo wa Seli ya RNN

Hebu tuone jinsi seli rahisi ya RNN ilivyopangwa. Hupokea hali ya awali S<sub>i-1</sub> na alama ya sasa X<sub>i</sub> kama ingizo, na lazima itoe hali ya matokeo S<sub>i</sub> (na, wakati mwingine, pia tunavutiwa na matokeo mengine Y<sub>i</sub>, kama ilivyo kwa mitandao zalishi).

Seli rahisi ya RNN ina matriki mbili za uzani ndani yake: moja hubadilisha alama ya ingizo (tuiite W), na nyingine hubadilisha hali ya ingizo (H). Katika hali hii matokeo ya mtandao hukokotolewa kama &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), ambapo &sigma; ni chaguo za kuwezesha na b ni upendeleo wa ziada.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/sw/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Picha na mwandishi

Mara nyingi, tokeni za ingizo hupitishwa kwenye safu ya upachikaji kabla ya kuingia kwenye RNN ili kupunguza ukubwa wa vipimo. Katika hali hii, ikiwa kipimo cha vekta za ingizo ni *emb_size*, na vekta ya hali ni *hid_size* - ukubwa wa W ni *emb_size*&times;*hid_size*, na ukubwa wa H ni *hid_size*&times;*hid_size*.

## Kumbukumbu ya Muda Mfupi na Muda Mrefu (LSTM)

Mojawapo ya matatizo makuu ya RNN za kawaida ni tatizo linaloitwa **miteremko inayofifia** . Kwa kuwa RNN hufunzwa mwanzo hadi mwisho kwa upitaji mmoja wa uenezaji wa nyuma, huwa na ugumu wa kueneza kosa hadi kwenye tabaka za kwanza za mtandao, na hivyo mtandao hauwezi kujifunza uhusiano kati ya tokeni zilizo mbali. Mojawapo ya njia za kuepuka tatizo hili ni kuanzisha **udhibiti dhahiri wa hali** kwa kutumia kinachoitwa **milango**. Kuna usanifu mbili zinazojulikana za aina hii: **Kumbukumbu ya Muda Mfupi na Muda Mrefu** (LSTM) na **Kitengo cha Relay chenye Milango** (GRU).

![Picha inayoonyesha mfano wa seli ya kumbukumbu ya muda mfupi na muda mrefu](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Chanzo cha picha hakijabainishwa

Mtandao wa LSTM umepangwa kwa namna inayofanana na RNN, lakini kuna hali mbili zinazopitishwa kutoka tabaka moja hadi jingine: hali halisi C, na vekta iliyofichwa H. Katika kila kitengo, vekta iliyofichwa H<sub>i</sub> huunganishwa na ingizo X<sub>i</sub>, na hudhibiti kinachotokea kwa hali C kupitia **milango**. Kila lango ni mtandao wa neva wenye kuwezesha kwa sigmoid (unaotoa thamani katika masafa [0,1]), ambayo inaweza kuzingatiwa kama barakoa ya kila biti inapozidishwa na vekta ya hali. Kuna milango ifuatayo (kutoka kushoto kwenda kulia kwenye picha iliyo hapo juu):

* Lango la **kusahau** huchukua vekta iliyofichwa na kubainisha ni vipengele vipi vya vekta C tunavyopaswa kusahau, na vipi tupitishe.
* Lango la **ingizo** huchukua taarifa fulani kutoka kwa vekta za ingizo na zilizofichwa na kuiingiza katika hali.
* Lango la **matokeo** hubadilisha hali kupitia safu ya mstari yenye *tanh* uwezeshaji, kisha huchagua baadhi ya vipengele vyake kwa kutumia vekta iliyofichwa H<sub>i</sub> ili kutoa hali mpya C<sub>i+1</sub>.

Vipengele vya hali C vinaweza kuchukuliwa kama alama fulani zinazoweza kuwashwa na kuzimwa. Kwa mfano, tunapokutana na jina *Alice* katika mfuatano, tunaweza kudhani linarejelea mhusika wa kike, na kuinua alama katika hali inayoonyesha kuwa tuna nomino ya kike katika sentensi. Tunapokutana baadaye na vifungu *na Tom*, tutainua alama inayoonyesha kuwa tuna nomino ya wingi. Hivyo, kwa kuchezea hali tunaweza kudhaniwa kufuatilia sifa za kisarufi za sehemu za sentensi.

> ✅ Nyenzo bora ya kuelewa utendaji wa ndani wa LSTM ni makala hii nzuri [Kuelewa Mitandao ya LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) ya Christopher Olah.

## RNN za Mielekeo Miwili na Tabaka Nyingi

Tumejadili mitandao inayojirudia inayofanya kazi katika mwelekeo mmoja, kuanzia mwanzo wa mfuatano hadi mwisho. Hili linaonekana kuwa la kawaida, kwa sababu linafanana na jinsi tunavyosoma na kusikiliza usemi. Hata hivyo, kwa kuwa katika hali nyingi za vitendo tunaweza kufikia ingizo la mfuatano kwa mpangilio wowote, huenda ikawa na maana kuendesha ukokotoaji unaojirudia katika mielekeo yote miwili. Mitandao hiyo huitwa **ya pande mbili** RNN. Tunaposhughulika na mtandao wa mielekeo miwili, tunahitaji vekta mbili za hali zilizofichwa, moja kwa kila mwelekeo.

Mtandao unaojirudia, uwe wa mwelekeo mmoja au wa mielekeo miwili, hunasa mifumo fulani ndani ya mfuatano, na unaweza kuihifadhi kwenye vekta ya hali au kuipitisha kwenye matokeo. Kama ilivyo kwa mitandao ya konvolusheni, tunaweza kujenga safu nyingine inayojirudia juu ya ya kwanza ili kunasa mifumo ya kiwango cha juu na kuijenga juu ya mifumo ya kiwango cha chini iliyotolewa na safu ya kwanza. Hili linatupeleka kwenye dhana ya **RNN ya tabaka nyingi** ambayo ina mitandao miwili au zaidi inayojirudia, ambapo matokeo ya tabaka lililotangulia hupitishwa kwenye tabaka linalofuata kama ingizo.

![Picha inayoonyesha RNN ya kumbukumbu ya muda mfupi na muda mrefu yenye tabaka nyingi](../../../../../translated_images/sw/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Picha kutoka [chapisho hili zuri sana](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) la Fernando López*

## ✍️ Mazoezi: Upachikaji

Endelea na masomo yako katika daftari zifuatazo:

* [RNN zenye PyTorch](RNNPyTorch.ipynb)
* [RNN zenye TensorFlow](RNNTF.ipynb)

## Hitimisho

Katika kitengo hiki, tumeona kuwa RNN zinaweza kutumika kwa uainishaji wa mfuatano, lakini kwa kweli zinaweza kushughulikia kazi nyingi zaidi, kama vile uzalishaji wa maandishi, tafsiri ya mashine, na mengineyo. Tutazingatia kazi hizo katika kitengo kinachofuata.

## 🚀 Changamoto

Soma baadhi ya maandiko kuhusu LSTM na uzingatie matumizi yake:

- [Kumbukumbu ya Muda Mfupi na Muda Mrefu ya Gridi](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Onyesha, Elekeza Umakini na Simulia: Maelezo ya Picha ya Neva
Uzalishaji wenye Umakini wa Kuonekana](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Mapitio na Kujisomea

- [Kuelewa Mitandao ya LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) ya Christopher Olah.

## [Kazi ya Nyumbani: Daftari](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->