# Mifumo ya Mawakala Wengi

Mojawapo ya njia zinazowezekana za kupata akili ni ile inayoitwa **ibuka** (au **ushirikiano**) mbinu, inayotegemea ukweli kwamba tabia ya pamoja ya mawakala wengi rahisi kiasi inaweza kusababisha tabia ya jumla iliyo changamano zaidi (au yenye akili) ya mfumo kwa ujumla. Kinadharia, hii inategemea kanuni za [Akili ya Pamoja](https://en.wikipedia.org/wiki/Collective_intelligence), [Nadharia ya Uibukaji](https://en.wikipedia.org/wiki/Emergentism) na [Sibernetiki ya Mageuzi](https://en.wikipedia.org/wiki/Global_brain), ambazo zinasema kuwa mifumo ya kiwango cha juu hupata thamani fulani ya ziada inapounganishwa ipasavyo kutoka kwa mifumo ya viwango vya chini (kinachoitwa *kanuni ya mpito wa metasystem*).

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Mwelekeo wa **Mifumo ya Mawakala Wengi** uliibuka katika AI katika miaka ya 1990 kama jibu kwa ukuaji wa Intaneti na mifumo iliyosambazwa. Mojawapo ya vitabu vya kiada vya AI vya awali, [Akili Bandia: Mbinu ya Kisasa](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), huzingatia mtazamo wa AI ya jadi kwa kuangalia Mifumo ya Mawakala Wengi.

Kiini cha mbinu ya Mawakala Wengi ni dhana ya **Wakala** —huluki inayoishi katika **mazingira**, ambayo inaweza kuyaona na kuyafanyia vitendo. Huu ni ufafanuzi mpana sana, na kunaweza kuwa na aina na uainishaji mbalimbali wa mawakala:

* Kulingana na uwezo wao wa kufikiri:
   - **Tendwa kwa kichocheo** mawakala kwa kawaida huwa na tabia rahisi ya ombi na jibu
   - **Tafakuri** mawakala hutumia aina fulani ya hoja za kimantiki na/au uwezo wa kupanga
* Kulingana na mahali ambapo wakala hutekeleza msimbo wake:
   - **Tuli** mawakala hufanya kazi kwenye nodi maalumu ya mtandao
   - **Hamishika** mawakala wanaweza kuhamisha msimbo wao kati ya nodi za mtandao
* Kulingana na tabia zao:
   - **Mawakala tulivu** hawana malengo mahususi. Mawakala hao wanaweza kuitikia vichocheo vya nje, lakini hawataanzisha vitendo vyovyote wenyewe. 
   - **Mawakala tendaji** wana malengo fulani wanayoyafuatilia
   - **Mawakala tambuzi** huhusisha upangaji na hoja changamano

Siku hizi mifumo ya mawakala wengi hutumika katika matumizi kadhaa:

* Katika michezo, wahusika wengi wasiodhibitiwa na wachezaji hutumia aina fulani ya AI, na wanaweza kuchukuliwa kuwa mawakala wenye akili
* Katika utayarishaji wa video, uundaji wa picha za mandhari changamano za 3D zenye makundi ya watu kwa kawaida hufanywa kwa kutumia uigaji wa mawakala wengi
* Katika uundaji wa mifano ya mifumo, mbinu ya mawakala wengi hutumiwa kuiga tabia ya modeli changamano. Kwa mfano, mbinu hii imetumika kwa mafanikio kutabiri kuenea kwa ugonjwa wa COVID-19 duniani kote. Mbinu kama hiyo inaweza kutumiwa kuunda modeli ya msongamano wa magari jijini na kuona jinsi unavyoathiriwa na mabadiliko ya kanuni za trafiki.
* Katika mifumo changamano ya uotomatiki, kila kifaa kinaweza kutenda kama wakala huru, jambo linaloufanya mfumo mzima usiwe wa muundo mmoja mkubwa na uwe imara zaidi.

Hatutatumia muda mwingi kuchunguza kwa kina mifumo ya mawakala wengi, lakini tutazingatia mfano mmoja wa **Uundaji wa Modeli za Mawakala Wengi**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) ni mazingira ya uundaji wa modeli za mawakala wengi yanayotegemea toleo lililorekebishwa la lugha ya programu ya [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) . Lugha hii ilitengenezwa kufundishia watoto dhana za upangaji programu, na hukuwezesha kumdhibiti wakala anayeitwa **turtle**, anayeweza kusogea na kuacha alama nyuma yake. Hii hufanya iwezekane kuunda maumbo changamano ya kijiometri, ambayo ni njia inayoonekana sana ya kuelewa tabia ya wakala.

Katika NetLogo, tunaweza kuunda turtles wengi kwa kutumia amri ya `create-turtles` . Kisha tunaweza kuwaamuru turtles wote wafanye vitendo fulani (katika mfano ulio hapa chini, kila turtle husonga mbele hatua 10):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Bila shaka, haivutii turtles wote wanapofanya kitu kilekile, kwa hivyo tunaweza `ask` vikundi vya turtles, kwa mfano wale walio karibu na nukta fulani. Pia tunaweza kuunda turtles wa *breeds* mbalimbali kwa kutumia amri ya `breed [cats cat]` . Hapa `cat` ni jina la breed, na tunahitaji kubainisha maneno ya umoja na wingi, kwa sababu amri mbalimbali hutumia maumbo tofauti ili kuweka mambo wazi.

> ✅ Hatutajifunza lugha ya NetLogo yenyewe hapa — unaweza kutembelea nyenzo bora ya [Kamusi Ingiliani ya NetLogo kwa Wanaoanza](https://ccl.northwestern.edu/netlogo/bind/) ikiwa ungependa kujifunza zaidi.

Unaweza [kupakua](https://ccl.northwestern.edu/netlogo/download.shtml) na kusakinisha NetLogo ili kuijaribu.

### Maktaba ya Modeli

Jambo zuri kuhusu NetLogo ni kwamba ina maktaba ya modeli zinazofanya kazi ambazo unaweza kujaribu. Nenda kwenye **Faili &rightarrow; Maktaba ya Modeli**, na utapata kategoria nyingi za modeli za kuchagua.

<img alt="NetLogo Models Library" src="../../../../../translated_images/sw/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Picha ya skrini ya maktaba ya modeli, na Dmitry Soshnikov

Unaweza kufungua mojawapo ya modeli, kwa mfano **Biolojia &rightarrow; Mwendo wa kundi la ndege**.

### Kanuni Kuu

Baada ya kufungua modeli, utaonyeshwa skrini kuu ya NetLogo. Huu hapa ni mfano wa modeli inayoeleza idadi ya mbwa-mwitu na kondoo, kwa kuzingatia rasilimali chache (nyasi).

![Skrini Kuu ya NetLogo](../../../../../translated_images/sw/NetLogo-Main.32653711ec1a01b3.webp)

> Picha ya skrini na Dmitry Soshnikov

Kwenye skrini hii, unaweza kuona:

* Sehemu ya **Kiolesura** yenye:
  - Sehemu kuu ambamo mawakala wote huishi
  - Vidhibiti mbalimbali: vitufe, vitelezi, n.k.
  - Grafu unazoweza kutumia kuonyesha vigezo vya uigaji
* Kichupo cha **Msimbo** chenye kihariri ambamo unaweza kuandika programu ya NetLogo

Mara nyingi, kiolesura huwa na kitufe cha **Sanidi** , kinachoanzisha hali ya uigaji, na kitufe cha **Nenda** kinachoanzisha utekelezaji. Vitendo hivyo hushughulikiwa na vishughulikiaji vinavyolingana katika msimbo, vinavyoonekana hivi:

```netlogo
to go
...
end
```

Dunia ya NetLogo ina vitu vifuatavyo:

* **Mawakala** (turtles) wanaoweza kusogea kote kwenye eneo na kufanya jambo fulani. Unawaamuru mawakala kwa kutumia sintaksia ya `ask turtles [...]` , na msimbo ulio kwenye mabano hutekelezwa na mawakala wote katika *hali ya turtle*.
* **Patches** ni maeneo ya mraba ya eneo ambamo mawakala huishi. Unaweza kurejelea mawakala wote walio kwenye patch moja, au kubadilisha rangi za patch na baadhi ya sifa nyingine. Pia unaweza kutumia `ask patches` kufanya jambo fulani.
* **Observer** ni wakala wa kipekee anayedhibiti dunia. Vishughulikiaji vyote vya vitufe hutekelezwa katika *hali ya observer*.

> **Dokezo:** Katika NetLogo, `ask` hutuma amri kwa kila wakala katika kikundi (kama vile turtles wote) mmoja baada ya mwingine, kwa mpangilio nasibu, wala si wote kwa wakati mmoja. Mpangilio huo unaweza kuathiri matokeo (tazama [mwongozo wa upangaji programu wa NetLogo](https://docs.netlogo.org/programming.html#ask)). Hata hivyo, kuandika msimbo mfupi kwa ajili ya mawakala mmoja mmoja kunatosha kuunda tabia changamano katika uigaji mzima.

### Mwendo wa kundi la ndege

Kama mfano wa tabia ya mawakala wengi, tuzingatie **[mwendo wa kundi la ndege](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Mwendo wa kundi la ndege ni muundo changamano unaofanana sana na jinsi makundi ya ndege yanavyoruka. Unapowatazama wakiruka, unaweza kufikiri kwamba wanafuata aina fulani ya algoriti ya pamoja, au kwamba wana aina fulani ya *akili ya pamoja*. Hata hivyo, tabia hii changamano hujitokeza wakati kila wakala mmoja mmoja (ambaye katika mfano huu ni *ndege*) anaangalia tu baadhi ya mawakala wengine walio umbali mfupi kutoka kwake, na kufuata kanuni tatu rahisi:

* **Kuelekeana** — huelekeza mwendo wake kuelekea wastani wa mwelekeo wa mawakala jirani
* **Kushikamana** — hujaribu kuelekeza mwendo wake kuelekea nafasi ya wastani ya majirani (*mvuto wa masafa marefu*)
* **Kutengana** — anapokaribia sana ndege wengine, hujaribu kusogea mbali nao (*msukumo wa masafa mafupi*)

Unaweza kuendesha mfano wa mwendo wa kundi na kuchunguza tabia hiyo. Unaweza pia kurekebisha vigezo, kama vile *kiwango cha kutengana*, au *masafa ya kuona*, kinachobainisha umbali ambao kila ndege anaweza kuona. Kumbuka kwamba ukipunguza masafa ya kuona hadi 0, ndege wote huwa vipofu na mwendo wa kundi hukoma. Ukipunguza utengano hadi 0, ndege wote hukusanyika katika mstari ulionyooka.

> ✅ Nenda kwenye kichupo cha **Msimbo** na uone mahali ambapo kanuni tatu za mwendo wa kundi la ndege (kuelekeana, kushikamana na kutengana) zimetekelezwa kwenye msimbo. Angalia jinsi tunavyorejelea mawakala walio ndani ya uwanja wa kuona pekee.

### Modeli Nyingine za Kuangalia

Kuna modeli nyingine chache za kuvutia unazoweza kujaribu:

* **Sanaa &rightarrow; Fataki** huonyesha jinsi fataki zinavyoweza kuchukuliwa kuwa tabia ya pamoja ya vijitiririko vya fataki vya kila kimoja
* **Sayansi ya Jamii &rightarrow; Trafiki ya Msingi** na **Sayansi ya Jamii &rightarrow; Trafiki ya Gridi** huonyesha modeli ya trafiki ya jiji kwenye gridi ya 1D na 2D, ikiwa na au bila taa za trafiki. Kila gari katika uigaji hufuata kanuni hizi:
   - Ikiwa nafasi iliyo mbele yake iko wazi — ongeza kasi (hadi kufikia kasi ya juu iliyowekwa)
   - Ikiona kizuizi mbele yake — punguza kasi (na unaweza kurekebisha umbali ambao dereva anaweza kuona)
* **Sayansi ya Jamii &rightarrow; Sherehe** huonyesha jinsi watu wanavyounda makundi wakati wa sherehe ya kokteli. Unaweza kupata mchanganyiko wa vigezo unaosababisha furaha ya kundi kuongezeka kwa kasi zaidi.

Kama unavyoona kutokana na mifano hii, uigaji wa mawakala wengi unaweza kuwa njia muhimu sana ya kuelewa tabia ya mfumo changamano unaoundwa na watu binafsi wanaofuata mantiki ileile au inayofanana. Pia unaweza kutumiwa kudhibiti mawakala pepe, kama vile [NPCs](https://en.wikipedia.org/wiki/NPC) katika michezo ya kompyuta, au mawakala katika ulimwengu wa uhuishaji wa 3D.

## Mawakala wa Tafakuri

Mawakala walioelezwa hapo juu ni rahisi sana; huitikia mabadiliko ya mazingira kwa kutumia aina fulani ya algoriti. Kwa hiyo, wao ni **mawakala tendwa kwa kichocheo**. Hata hivyo, wakati mwingine mawakala wanaweza kufikiri na kupanga vitendo vyao; katika hali hiyo huitwa **mawakala wa tafakuri**.

Mfano wa kubuniwa ni wakala binafsi anayeombwa kupanga safari. Anaweza kuwasiliana na mawakala wengine anaoruhusiwa kuwatumia, kama vile mawakala wa mashirika ya ndege na hoteli, ili kupata safari za ndege na bei za hoteli zinazopatikana, na kujaribu kujadiliana kuhusu bei nzuri. Kabla ya kuweka nafasi au kulipia chochote, anapaswa kumwonyesha mmiliki wake mpango huo na kusubiri idhini ya wazi. Ufikiaji na vitendo vyake vinapaswa kuzuiwa kwa yale yanayohitajika kwa kazi hiyo.

Ili kufanya hivyo, mawakala wanahitaji **kuwasiliana**. Ili mawasiliano yafanikiwe, wanahitaji:

* Baadhi ya **lugha sanifu za kubadilishana maarifa**, kama vile [Muundo wa Kubadilishana Maarifa](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) na [Lugha ya Kuuliza na Kudhibiti Maarifa](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Lugha hizo zimeundwa kwa msingi wa [nadharia ya Vitendo vya Usemi](https://en.wikipedia.org/wiki/Speech_act).
* Lugha hizo zinapaswa pia kujumuisha **itifaki za mazungumzo ya majadiliano**, zinazotegemea aina mbalimbali za **mnada**.
* Ontolojia **ya pamoja** ya kutumia, ili warejelee dhana zilezile huku wakijua maana zake
* Njia ya **kutambua** uwezo wa mawakala mbalimbali, pia kwa kutegemea aina fulani ya ontolojia

Mawakala wa tafakuri ni changamano zaidi kuliko mawakala tendwa kwa kichocheo, kwa sababu hawaitikii tu mabadiliko ya mazingira; wanapaswa pia kuwa na uwezo wa *kuanzisha* vitendo. Mojawapo ya usanifu uliopendekezwa kwa mawakala wa tafakuri ni ule unaoitwa Imani-Tamaa-Nia (BDI) wa wakala:

* **Imani** huunda seti ya maarifa kuhusu mazingira ya wakala. Inaweza kupangwa kama hifadhidata ya maarifa au seti ya kanuni ambazo wakala anaweza kutumia katika hali mahususi ya mazingira.
* **Tamaa** hufafanua kile ambacho wakala anataka kufanya, yaani, malengo yake. Kwa mfano, lengo la wakala msaidizi binafsi aliyetajwa hapo juu ni kupanga safari ambayo mmiliki wake ataidhinisha, na lengo la wakala wa hoteli ni kuongeza faida.
* **Nia** ni vitendo mahususi ambavyo wakala hupanga kutekeleza ili kufikia malengo yake. Kwa kawaida vitendo hubadilisha mazingira na kusababisha mawasiliano na mawakala wengine.

Kuna majukwaa yanayopatikana ya kujenga mifumo ya mawakala wengi, kama vile [JADE](https://jade.tilab.com/). [Makala hii](https://arxiv.org/pdf/2007.08961) ina mapitio ya majukwaa ya mawakala wengi, pamoja na historia fupi ya mifumo ya mawakala wengi na hali zake mbalimbali za matumizi.

## Hitimisho

Mifumo ya Mawakala Wengi inaweza kuwa na maumbo tofauti sana na kutumiwa katika matumizi mengi mbalimbali. 
Mifumo hiyo yote kwa kawaida hulenga tabia rahisi zaidi ya wakala mmoja mmoja, na kufanikisha tabia changamano zaidi ya mfumo kwa ujumla kutokana na **athari ya ushirikiano**.

## 🚀 Changamoto

Tumia somo hili katika ulimwengu halisi na ujaribu kubuni kwa dhana mfumo wa mawakala wengi unaoweza kutatua tatizo. Kwa mfano, mfumo wa mawakala wengi ungehitaji kufanya nini ili kuboresha njia ya basi la shule? Ungewezaje kufanya kazi katika duka la mikate?

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Marudio na Kujisomea

Pitia matumizi ya aina hii ya mfumo katika sekta. Chagua eneo kama vile utengenezaji au tasnia ya michezo ya video, kisha ugundue jinsi mifumo ya mawakala wengi inavyoweza kutumiwa kutatua matatizo ya kipekee.

## [Kazi ya NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->