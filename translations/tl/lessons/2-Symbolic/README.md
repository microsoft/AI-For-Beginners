# Representasyon ng Kaalaman at mga Expert System

![Buod ng nilalaman tungkol sa Symbolic AI](../../../../translated_images/tl/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote ni [Tomomi Imura](https://twitter.com/girlie_mac)

Nakabatay ang paghahanap ng artificial intelligence sa paghahanap ng kaalaman upang maunawaan ang mundo gaya ng mga tao. Pero paano ito gagawin?

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Noong mga unang taon ng AI, popular ang top-down na pamamaraan sa paglikha ng mga intelligent system na (tinalakay sa nakaraang aralin) . Ang ideya ay kunin ang kaalaman mula sa mga tao at ilagay ito sa anyong nababasa ng makina, at pagkatapos ay gamitin ito para awtomatikong lumutas ng mga problema. Nakabatay ang paraang ito sa dalawang pangunahing ideya:

* Representasyon ng Kaalaman
* Pangangatwiran

## Representasyon ng Kaalaman

Isa sa mahahalagang konsepto sa Symbolic AI ang **kaalaman**. Mahalagang ibukod ang kaalaman sa *impormasyon* o *datos*. Halimbawa, masasabi nating naglalaman ng kaalaman ang mga aklat dahil maaaring pag-aralan ang mga ito upang maging eksperto. Gayunman, ang talagang laman ng mga aklat ay tinatawag na *datos*, at sa pagbabasa ng mga aklat at pagsasama ng datos na ito sa ating modelo ng mundo, ginagawa nating kaalaman ang datos.

> ✅ **Ang kaalaman** ay nasa isip natin at kumakatawan sa pagkaunawa natin sa mundo. Nakukuha ito sa pamamagitan ng aktibong proseso ng **pagkatuto** , na nagsasama ng mga impormasyong natatanggap natin sa aktibo nating modelo ng mundo.

Kadalasan, hindi natin mahigpit na binibigyang-kahulugan ang kaalaman, sa halip ay iniuugnay natin ito sa iba pang kaugnay na konsepto gamit ang [Piramideng DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Nilalaman nito ang mga sumusunod na konsepto:

* **Datos** ay impormasyong kinakatawan sa pisikal na midyum, gaya ng nakasulat na teksto o binigkas na mga salita. Umiiral ang datos nang hiwalay sa mga tao at maaaring ipasa sa iba.
* **Impormasyon** ang tawag sa paraan ng pagpapakahulugan natin sa datos sa ating isip. Halimbawa, kapag narinig natin ang salitang *computer*, may nauunawaan tayo tungkol dito.
* **Kaalaman** ang impormasyong naisama na sa modelo natin ng mundo. Halimbawa, kapag natutuhan na natin kung ano ang computer, nagsisimula tayong magkaroon ng mga ideya kung paano ito gumagana, magkano ang halaga nito, at para saan ito magagamit. Binubuo ng magkakaugnay na konseptong ito ang ating kaalaman.
* **Karunungan** ay isa pang antas ng pagkaunawa natin sa mundo, at kinakatawan nito ang *meta-kaalaman*, hal., ilang pagkaunawa kung paano at kailan dapat gamitin ang kaalaman.

<img src="../../../../translated_images/tl/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Larawan [mula sa Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), Ni Longlivetheux - Sariling gawa, CC BY-SA 4.0*

Samakatuwid, ang suliranin sa **representasyon ng kaalaman** ay ang paghahanap ng mabisang paraan upang katawanin ang kaalaman sa loob ng computer bilang datos para awtomatiko itong magamit. Maaari itong ilarawan bilang isang hanay:

![Saklaw ng mga paraan ng representasyon ng kaalaman](../../../../translated_images/tl/knowledge-spectrum.b60df631852c0217.webp)

> Larawan ni [Dmitry Soshnikov](http://soshnikov.com)

* Sa kaliwa, naroon ang mga payak na uri ng representasyon ng kaalaman na mabisang magagamit ng mga computer. Ang pinakapayak ay ang pamamaraang algoritmiko, kung saan kinakatawan ang kaalaman sa pamamagitan ng programang pangcomputer. Gayunman, hindi ito ang pinakamahusay na paraan ng pagkatawan sa kaalaman dahil hindi ito nababago-bago. Kadalasan, hindi algoritmiko ang kaalaman sa isip natin.
* Sa kanan, naroon ang mga representasyon gaya ng likas na teksto. Pinakamakapangyarihan ito, ngunit hindi magagamit sa awtomatikong pangangatwiran.

> ✅ Pag-isipan sandali kung paano mo kinakatawan sa isip ang kaalaman at ginagawa itong mga tala. May partikular bang format na nakatutulong sa iyo para mas matandaan ang mga ito?

## Pag-uuri sa mga Representasyon ng Kaalaman sa Computer

Maaaring uriin sa mga sumusunod na kategorya ang iba't ibang paraan ng pagkatawan sa kaalaman sa computer:

* **Mga representasyong network** ay nakabatay sa katotohanang may magkakaugnay na konsepto sa isip natin. Maaari nating subukang buuin muli ang gayong mga network bilang graph sa computer—ang tinatawag na **semantikong network**.

1. **Mga triplet na Bagay-Katangian-Halaga** o **mga pares na katangian-halaga**. Dahil maaaring katawanin ang graph sa computer bilang listahan ng mga node at edge, maaari nating katawanin ang semantikong network sa pamamagitan ng listahan ng mga triplet na naglalaman ng mga bagay, katangian, at halaga. Halimbawa, bubuo tayo ng mga sumusunod na triplet tungkol sa mga programming language:

Bagay | Katangian | Halaga
-------|-----------|------
Python | ay | Dynamically-Typed-Language
Python | nilikha ni | Guido van Rossum
Python | sintaks ng bloke | indentation
Dynamically-Typed-Language | iniuugnay ang | mga uri sa mga halaga sa runtime

> ✅ Pag-isipan kung paano magagamit ang mga triplet sa pagkatawan sa iba pang uri ng kaalaman.

2. **Mga herarkikal na representasyon** binibigyang-diin na madalas tayong bumubuo ng herarkiya ng mga bagay sa isip natin. Halimbawa, alam nating ibon ang kanaryo at may mga pakpak ang lahat ng ibon. May ideya rin tayo kung anong kulay karaniwan ang kanaryo at kung gaano ito kabilis lumipad.

   - **Representasyong frame** ay nakabatay sa pagkatawan sa bawat bagay o klase ng mga bagay bilang isang **frame** na naglalaman ng mga **slot**. Maaaring may mga posibleng default na halaga, paghihigpit sa halaga, o nakaimbak na prosedur ang mga slot na maaaring tawagin upang makuha ang halaga ng isang slot. Bumubuo ang lahat ng frame ng herarkiyang katulad ng herarkiya ng mga object sa mga object-oriented na programming language.
   - **Mga senaryo** ay mga espesyal na uri ng frame na kumakatawan sa masalimuot na sitwasyong maaaring maganap sa paglipas ng panahon.

**Python**

Slot | Halaga | Default na halaga | Saklaw |
-----|-------|---------------|----------|
Pangalan | Python | | |
Ay-isang | Dynamically-Typed-Language | | |
Malaki at maliit na titik ng variable | | CamelCase | |
Haba ng programa | | | 5-5000 linya |
Sintaks ng bloke | Indent | | |

3. **Mga prosedural na representasyon** ay nakabatay sa pagkatawan sa kaalaman bilang listahan ng mga aksiyong maaaring isagawa kapag may naganap na partikular na kondisyon.
   - Ang mga production rule ay mga pahayag na kung-pagkatapos na nagbibigay-daan sa atin na makabuo ng mga konklusyon. Halimbawa, maaaring ganito ang isang payak na tuntunin: **KUNG** may balahibo ang isang hayop **KUNG GAYON** uriin ito bilang ibon. Karaniwang may mga eksepsiyon ang mga tuntunin sa totoong mundo, kaya kailangang suriin ng mga eksperto ang mga ito bago umasa rito ang isang sistema.
   - Maaaring ituring na isa pang anyo ng prosedural na representasyon ang mga algorithm, bagaman halos hindi kailanman direktang ginagamit ang mga ito sa mga sistemang nakabatay sa kaalaman.

4. **Lohika** ay unang iminungkahi ni Aristotle bilang paraan ng pagkatawan sa pangkalahatang kaalaman ng tao.
   - Napakayaman ng Predicate Logic bilang teoryang matematika kaya hindi ito maisasagawa sa pamamagitan ng pagkukuwenta; samakatuwid, karaniwang ginagamit ang isang bahagi lamang nito, gaya ng mga Horn clause na ginagamit sa Prolog.
   - Ang Description Logic ay isang pamilya ng mga lohikal na sistema na ginagamit upang katawanin at mangatwiran tungkol sa mga herarkiya ng bagay at mga ipinamahaging representasyon ng kaalaman gaya ng *semantikong web*.

## Mga Expert System

Isa sa mga unang tagumpay ng symbolic AI ang tinatawag na **mga expert system** —mga sistemang pangcomputer na idinisenyong kumilos bilang eksperto sa isang limitadong larangan ng problema. Nakabatay ang mga ito sa **batayang kaalaman** na kinuha mula sa isa o higit pang eksperto, at naglalaman ang mga ito ng **makina ng panghihinuha** na nagsasagawa ng pangangatwiran batay rito.

![Arkitektura ng Tao](../../../../translated_images/tl/arch-human.5d4d35f1bba3ab1c.webp) | ![Sistemang Nakabatay sa Kaalaman](../../../../translated_images/tl/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Pinasimpleng estruktura ng sistemang neural ng tao | Arkitektura ng sistemang nakabatay sa kaalaman

Ginagaya sa pagkakabuo ng mga expert system ang sistema ng pangangatwiran ng tao, na naglalaman ng **panandaliang memorya** at **pangmatagalang memorya**. Gayundin, ibinubukod natin ang mga sumusunod na bahagi sa mga sistemang nakabatay sa kaalaman:

* **Memorya ng problema**: naglalaman ng kaalaman tungkol sa problemang kasalukuyang nilulutas, gaya ng temperatura o presyon ng dugo ng pasyente, kung may pamamaga siya o wala, at iba pa. Tinatawag din ang kaalamang ito na **estatikong kaalaman**, dahil naglalaman ito ng snapshot ng kasalukuyan nating nalalaman tungkol sa problema—ang tinatawag na *kalagayan ng problema*.
* **Batayang kaalaman**: kumakatawan sa pangmatagalang kaalaman tungkol sa isang larangan ng problema. Kinukuha ito nang manu-mano mula sa mga eksperto at hindi nagbabago sa bawat konsultasyon. Dahil nagbibigay-daan ito sa atin na lumipat mula sa isang kalagayan ng problema tungo sa iba, tinatawag din itong **dinamikong kaalaman**.
* **Makina ng panghihinuha**: ang nangangasiwa sa buong proseso ng paghahanap sa espasyo ng mga kalagayan ng problema at nagtatanong sa user kung kinakailangan. Responsable rin ito sa paghahanap ng mga angkop na tuntuning ilalapat sa bawat kalagayan.

Bilang halimbawa, tingnan natin ang sumusunod na expert system na tumutukoy sa isang hayop batay sa mga pisikal na katangian nito:

![Puno ng AND-OR](../../../../translated_images/tl/AND-OR-Tree.5592d2c70187f283.webp)

> Larawan ni [Dmitry Soshnikov](http://soshnikov.com)

Tinatawag ang diagram na ito na **puno ng AND-OR**, at isa itong grapikong representasyon ng hanay ng mga production rule. Kapaki-pakinabang ang pagguhit ng puno sa simula ng pagkuha ng kaalaman mula sa eksperto. Mas maginhawang gumamit ng mga tuntunin upang katawanin ang kaalaman sa loob ng computer:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Mapapansin mong ang bawat kondisyon sa kaliwang panig ng tuntunin at ang aksiyon ay mga triplet na bagay-katangian-halaga sa esensiya (OAV) na mga triplet. **Gumaganang memorya** naglalaman ng hanay ng mga triplet na OAV na tumutugma sa problemang kasalukuyang nilulutas. Ang **makina ng mga tuntunin** ay naghahanap ng mga tuntuning natutugunan ang kondisyon at inilalapat ang mga ito, habang nagdaragdag ng isa pang triplet sa gumaganang memorya.

> ✅ Gumuhit ng sarili mong puno ng AND-OR tungkol sa paksang gusto mo!

### Pasulong laban sa Paurong na Panghihinuha

Tinatawag na **pasulong na panghihinuha**. ang prosesong inilarawan sa itaas. Nagsisimula ito sa paunang datos tungkol sa problemang nasa gumaganang memorya, at pagkatapos ay isinasagawa ang sumusunod na siklo ng pangangatwiran:

1. Kung nasa gumaganang memorya ang target na katangian, huminto at ibigay ang resulta
2. Hanapin ang lahat ng tuntuning kasalukuyang natutugunan ang kondisyon—kunin ang **hanay ng salungatan** ng mga tuntunin.
3. Magsagawa ng **paglutas sa salungatan** —pumili ng isang tuntuning isasagawa sa hakbang na ito. May iba't ibang estratehiya sa paglutas ng salungatan:
   - Piliin ang unang naaangkop na tuntunin sa batayang kaalaman
   - Pumili ng tuntunin nang sapalaran
   - Pumili ng tuntuning *mas tiyak* ibig sabihin, ang tumutugon sa pinakamaraming kondisyon sa “kaliwang panig” (LHS)
4. Ilapat ang napiling tuntunin at magdagdag ng bagong piraso ng kaalaman sa kalagayan ng problema
5. Ulitin mula sa hakbang 1.

Gayunman, sa ilang pagkakataon, maaaring gusto nating magsimula nang walang anumang kaalaman tungkol sa problema at magtanong upang makarating sa konklusyon. Halimbawa, sa pagsusuring medikal, karaniwan ay hindi muna natin isinasagawa ang lahat ng pagsusuring medikal bago simulang suriin ang pasyente. Sa halip, nais nating magsagawa ng mga pagsusuri kapag kailangang magpasya.

Maaaring imodelo ang prosesong ito gamit ang **paurong na panghihinuha**. Ginagabayan ito ng **layunin** —ang halaga ng katangiang nais nating malaman:

1. Piliin ang lahat ng tuntuning makapagbibigay sa atin ng halaga ng isang layunin (ibig sabihin, yaong may layunin sa RHS (“kanang panig”)) —isang hanay ng salungatan
1. Kung walang tuntunin para sa katangiang ito, o may tuntuning nagsasabing dapat nating itanong ang halaga sa user, itanong ito; kung hindi, gawin ang sumusunod:
1. Gamitin ang estratehiya sa paglutas ng salungatan upang pumili ng isang tuntuning gagamitin bilang *haypotesis* —susubukan nating patunayan ito
1. Paulit-ulit na isagawa ang proseso para sa lahat ng katangian sa LHS ng tuntunin, at subukang patunayan ang mga ito bilang mga layunin
1. Kung mabigo ang proseso sa anumang punto, gumamit ng ibang tuntunin sa hakbang 3.

> ✅ Sa anong mga sitwasyon mas angkop ang pasulong na panghihinuha? Paano naman ang paurong na panghihinuha?

### Pagpapatupad ng mga Expert System

Maaaring ipatupad ang mga expert system gamit ang iba't ibang kasangkapan:

* Direktang iprograma ang mga ito gamit ang isang high-level na programming language. Hindi ito ang pinakamagandang ideya dahil ang pangunahing bentahe ng sistemang nakabatay sa kaalaman ay na hiwalay ang kaalaman sa panghihinuha, at dapat sana ay makapagsulat ng mga tuntunin ang eksperto sa larangan ng problema nang hindi nauunawaan ang mga detalye ng proseso ng panghihinuha
* Paggamit ng **shell para sa mga expert system**, ibig sabihin, sistemang sadyang idinisenyo upang lagyan ng kaalaman gamit ang isang wika para sa representasyon ng kaalaman.

## ✍️ Ehersisyo: Panghihinuha tungkol sa Hayop

Tingnan ang [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) para sa halimbawa ng pagpapatupad ng expert system na gumagamit ng pasulong at paurong na panghihinuha.

> **Paalala**: Payak lamang ang halimbawang ito at ipinakikita lang nito kung ano ang hitsura ng isang expert system. Kapag nagsimula ka nang gumawa ng gayong sistema, mapapansin mo lamang ang ilang *matalinong* pag-uugali nito kapag umabot na sa tiyak na dami ng mga tuntunin—mga 200 o higit pa. Sa kalaunan, nagiging masyadong masalimuot ang mga tuntunin upang matandaan ang lahat ng ito, at maaari ka nang magtanong kung bakit may mga partikular na desisyong ginagawa ang sistema. Gayunman, ang mahalagang katangian ng mga sistemang nakabatay sa kaalaman ay lagi mong *maipapaliwanag* nang eksakto kung paano ginawa ang alinman sa mga desisyon.

## Mga Ontolohiya at ang Semantikong Web

Sa pagtatapos ng ika-20 siglo, nagkaroon ng inisyatiba na gumamit ng representasyon ng kaalaman upang lagyan ng anotasyon ang mga mapagkukunan sa Internet, nang sa gayon ay mahanap ang mga mapagkukunang tumutugma sa napakatiyak na mga query. Tinawag ang hakbang na ito na **Semantikong Web**, at umasa ito sa ilang konsepto:

- Isang espesyal na representasyon ng kaalaman na nakabatay sa **[mga lohika ng paglalarawan](https://en.wikipedia.org/wiki/Description_logic)** (DL). Katulad ito ng representasyong kaalaman na gumagamit ng frame dahil bumubuo ito ng herarkiya ng mga bagay na may mga katangian, ngunit mayroon itong pormal na lohikal na semantika at panghihinuha. May buong pamilya ng mga DL na nagbabalanse sa pagitan ng lawak ng pagpapahayag at pagiging masalimuot ng panghihinuha sa aspektong algoritmiko.
- Ipinamahaging representasyon ng kaalaman, kung saan kinakatawan ang lahat ng konsepto ng isang pandaigdigang identifier na tinatawag na IRI, kaya nagiging posible ang paglikha ng mga herarkiya ng kaalamang sumasaklaw sa Internet.
- Isang pamilya ng mga pamantayan para sa paglalarawan ng kaalaman: RDF (Resource Description Framework), RDFS (RDF Schema), at OWL (Web Ontology Language). Maaaring isulat ang RDF sa ilang format ng teksto, gaya ng Turtle at RDF/XML, kaya hindi lamang ito para sa XML.

Isang pangunahing konsepto sa Semantic Web ang konsepto ng **Ontolohiya**. Tumutukoy ito sa isang tahasang espesipikasyon ng isang problemang saklaw gamit ang ilang pormal na representasyon ng kaalaman. Ang pinakasimpleng ontolohiya ay maaaring isang herarkiya lamang ng mga bagay sa isang problemang saklaw, ngunit maaaring maglaman ang mas masalimuot na mga ontolohiya ng mga tuntuning magagamit sa paghihinuha.

Iniimbak ng RDF ang bawat katotohanan bilang isang **triple**: paksa, panaguri, bagay. Karaniwang tinutukoy ang mga paksa at panaguri gamit ang mga IRI, na kahawig ng mga web address. Maaaring IRI o payak na halaga ang bagay, gaya ng petsa. Halimbawa, ipinapakita ng mga halimbawang triple na ito ang petsa ng paglikha at isang lumikha:

<img src="../../../../translated_images/tl/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Ang `example.com` identifier ng petsa ng paglikha ay halimbawa lamang, hindi isang estandardisadong termino. Ang identifier ng lumikha ay isang termino mula sa bokabularyong Dublin Core.

Kahawig ng mga triple ng RDF ang mga triplet na bagay-katangian-halaga sa naunang bahagi ng araling ito, ngunit iba ang mga katawagan. Katumbas ng naunang bagay ang paksa ng RDF, katumbas ng katangian ang panaguri, at katumbas ng halaga ang bagay ng RDF.

Sa mas masalimuot na sitwasyon, kung nais nating tumukoy ng listahan ng mga lumikha, maaari nating gamitin ang ilang istruktura ng datos na tinukoy sa RDF.

<img src="../../../../translated_images/tl/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Ang mga diagram sa itaas ay mula kay [Dmitry Soshnikov](http://soshnikov.com)

Medyo bumagal ang pag-usad ng pagbuo ng Semantic Web dahil sa tagumpay ng mga search engine at mga teknik sa pagproseso ng natural na wika, na nagbibigay-daan sa pagkuha ng nakaayos na datos mula sa teksto. Gayunman, sa ilang larangan ay may malalaking pagsisikap pa rin upang mapanatili ang mga ontolohiya at knowledge base. Narito ang ilang proyektong dapat bigyang-pansin:

* [WikiData](https://wikidata.org/) ay isang koleksiyon ng mga nababasang makina na knowledge base na kaugnay ng Wikipedia. Karamihan sa datos ay hinango mula sa Wikipedia *mga InfoBox*, na mga bahagi ng nakaayos na nilalaman sa loob ng mga pahina ng Wikipedia. Maaari mong [itanong sa](https://query.wikidata.org/) wikidata gamit ang SPARQL, isang espesyal na wika sa pagtatanong para sa Semantic Web. Narito ang halimbawang query na nagpapakita ng pinakakaraniwang kulay ng mata ng mga tao:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) ay isa pang katulad na pagsisikap sa WikiData.

> ✅ Kung nais mong mag-eksperimento sa pagbuo ng sarili mong mga ontolohiya o pagbubukas ng mga umiiral na, may mahusay na biswal na editor ng ontolohiya na tinatawag na [Protégé](https://protege.stanford.edu/). I-download ito o gamitin ito online.

<img src="../../../../translated_images/tl/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Bukas ang Web Protégé editor sa ontolohiya ng Pamilyang Romanov. Screenshot ni Dmitry Soshnikov*

## ✍️ Ehersisyo: Isang Ontolohiya ng Pamilya


Tingnan ang [notebook ng ontolohiya ng pamilya](FamilyOntology.ipynb) para sa isang halimbawa ng paggamit ng mga teknik ng Semantic Web upang mangatwiran tungkol sa mga ugnayang pampamilya. Gagamit tayo ng puno ng pamilya na kinakatawan sa karaniwang format na GEDCOM at ng ontolohiya ng mga ugnayang pampamilya, at bubuo tayo ng grap ng lahat ng ugnayang pampamilya para sa isang ibinigay na pangkat ng mga indibidwal.

## Microsoft Concept Graph

Sa karamihan ng mga kaso, maingat na binubuo ng mga tao ang mga ontolohiya. Gayunman, posible ring **magmina ng** mga ontolohiya mula sa di-nakaayos na datos, halimbawa, mula sa mga tekstong nasa natural na wika.

Isinagawa ng Microsoft Research ang isang gayong pagtatangka, na nagbunga ng [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (ang proyektong pananaliksik na Probase).

Isa itong malaking koleksiyon ng mga entidad na pinagsama-sama gamit ang `is-a` ugnayang pamana. Nagbibigay-daan ito sa pagsagot sa mga tanong gaya ng “Ano ang Microsoft?”—na ang sagot ay maaaring “isang kompanya na may posibilidad na 0.87, at isang tatak na may posibilidad na 0.75.”

Naglabas din ang orihinal na proyekto ng nada-download na tekstong file ng mga pares ng entidad. Sa ehersisyo sa ibaba, ConceptNet ang ginagamit sa halip na ang orihinal na Microsoft Concept Graph API.

## ✍️ Ehersisyo: Isang Grap ng mga Konsepto

Subukan ang [notebook ng Concept Graph](MSConceptGraph.ipynb) upang tuklasin kung paano makatutulong ang mga ugnayan ng ConceptNet sa pagpapangkat ng mga artikulo ng balita sa ilang kategorya.

## Konklusyon

Sa kasalukuyan, madalas ituring ang AI bilang kasingkahulugan ng *Machine Learning* o *Neural Networks*. Gayunman, nagpapakita rin ang tao ng tahasang pangangatwiran, na hindi pa kayang pangasiwaan ng mga neural network sa kasalukuyan. Sa mga totoong proyekto, ginagamit pa rin ang tahasang pangangatwiran upang isagawa ang mga gawaing nangangailangan ng mga paliwanag o ng kakayahang baguhin ang asal ng sistema sa kontroladong paraan.

## 🚀 Hamon

Sa notebook ng Family Ontology na kaugnay ng araling ito, may pagkakataong mag-eksperimento sa iba pang ugnayang pampamilya. Subukang tumuklas ng mga bagong ugnayan sa pagitan ng mga tao sa puno ng pamilya.

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Pagbabalik-aral at Sariling Pag-aaral

Magsaliksik sa internet upang matuklasan ang mga larangang sinikap ng mga tao na sukatin at gawing kodipikado ang kaalaman. Suriin ang Taksonomiya ni Bloom, at balikan ang kasaysayan upang malaman kung paano sinikap ng mga tao na unawain ang kanilang daigdig. Pag-aralan ang ginawa ni Linnaeus sa paglikha ng taksonomiya ng mga organismo, at tingnan kung paano gumawa si Dmitri Mendeleev ng paraan upang mailarawan at mapangkat ang mga elementong kemikal. Ano pang kawili-wiling mga halimbawa ang mahahanap mo?

**Takdang-aralin**: [Bumuo ng Ontolohiya](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->