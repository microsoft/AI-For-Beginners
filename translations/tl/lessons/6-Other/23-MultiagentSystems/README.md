# Mga Sistemang Multi-Ahente

Isa sa mga posibleng paraan upang makamit ang intelihensiya ay ang tinatawag na **emergent** (o **synergetic**) na lapit, na nakabatay sa katotohanang maaaring magbunga ang pinagsamang kilos ng maraming payak na ahente ng mas masalimuot na (o matalinong) kilos ng sistema sa kabuuan. Sa teorya, nakabatay ito sa mga prinsipyo ng [Kolektibong Intelihensiya](https://en.wikipedia.org/wiki/Collective_intelligence), [Emergentism](https://en.wikipedia.org/wiki/Emergentism) at [Evolutionary Cybernetics](https://en.wikipedia.org/wiki/Global_brain), na nagsasaad na nagkakaroon ng dagdag na halaga ang mga sistemang nasa mas mataas na antas kapag pinagsama nang wasto mula sa mga sistemang nasa mas mababang antas (tinatawag na *prinsipyo ng transisyon ng metasistema*).

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Ang direksiyon ng **Mga Sistemang Multi-Ahente** ay lumitaw sa AI noong dekada 1990 bilang tugon sa paglaganap ng Internet at mga distributed system. Tinatalakay ng isa sa mga klasikong aklat-aralin sa AI, ang [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), ang pananaw ng klasikong AI mula sa perspektiba ng mga sistemang multi-ahente.

Sentral sa lapit na multi-ahente ang konsepto ng **Ahente** —isang entidad na umiiral sa isang **kapaligiran**, na maaari nitong damhin at galawan. Napakalawak ng depinisyong ito, at maraming iba't ibang uri at klasipikasyon ng mga ahente:

* Ayon sa kakayahan nilang mangatwiran:
   - **Reaktibo** karaniwang may payak na kilos na uri ng kahilingan at tugon ang mga ahente
   - **Mapagnilay** gumagamit ang mga ahente ng ilang uri ng lohikal na pangangatwiran at/o kakayahan sa pagpaplano
* Ayon sa lokasyon kung saan isinasagawa ng ahente ang code nito:
   - **Estatiko** gumagana ang mga ahente sa isang nakatalagang node ng network
   - **Mobil** naipalilipat ng mga ahente ang kanilang code sa pagitan ng mga node ng network
* Ayon sa kanilang kilos:
   - **Mga pasibong ahente** ay walang partikular na layunin. Maaari silang tumugon sa mga panlabas na pampasigla, ngunit hindi sila kusang magsisimula ng anumang kilos. 
   - **Mga aktibong ahente** ay may mga layuning pinagsisikapan nilang makamit
   - **Mga kognitibong ahente** ay may kasamang masalimuot na pagpaplano at pangangatwiran

Sa kasalukuyan, ginagamit ang mga sistemang multi-ahente sa iba't ibang aplikasyon:

* Sa mga laro, gumagamit ng ilang uri ng AI ang maraming karakter na hindi kontrolado ng manlalaro, at maituturing silang matatalinong ahente
* Sa produksiyon ng video, karaniwang gumagamit ng simulasyong multi-ahente upang i-render ang masasalimuot na 3D na eksenang may maraming tao
* Sa pagmomodelo ng mga sistema, ginagamit ang lapit na multi-ahente upang gayahin ang kilos ng isang masalimuot na modelo. Halimbawa, matagumpay itong nagamit upang hulaan ang pagkalat ng sakit na COVID-19 sa buong mundo. Maaari ring gamitin ang kaparehong lapit upang imodelo ang trapiko sa lungsod at makita kung paano ito tutugon sa mga pagbabago sa mga patakaran sa trapiko.
* Sa masasalimuot na sistema ng awtomasyon, maaaring kumilos ang bawat aparato bilang isang nagsasariling ahente, kaya hindi gaanong monolitiko at mas matatag ang buong sistema.

Hindi tayo maglalaan ng maraming oras sa mas malalim na pagtalakay sa mga sistemang multi-ahente, ngunit isaalang-alang natin ang isang halimbawa ng **Pagmomodelong Multi-Ahente**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) ay isang kapaligiran para sa pagmomodelong multi-ahente na nakabatay sa binagong bersiyon ng [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) na wika sa programming. Binuo ang wikang ito upang ituro sa mga bata ang mga konsepto ng programming, at nagbibigay-daan ito sa pagkontrol ng isang ahenteng tinatawag na **pagong**, na nakagagalaw at nag-iiwan ng bakas. Dahil dito, makalilikha ng masalimuot na mga hugis na heometriko, isang biswal na paraan upang maunawaan ang kilos ng isang ahente.

Sa NetLogo, makakalikha tayo ng maraming pagong gamit ang `create-turtles` utos. Pagkatapos, maaari nating utusan ang lahat ng pagong na magsagawa ng ilang kilos (sa halimbawa sa ibaba, uusad nang 10 hakbang ang bawat pagong):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Siyempre, hindi kawili-wili kung iisa ang ginagawa ng lahat ng pagong, kaya maaari nating `ask` pangkatin ang mga pagong, halimbawa, yaong nasa paligid ng isang partikular na punto. Maaari rin tayong lumikha ng mga pagong na may iba't ibang *lahi* gamit ang `breed [cats cat]` utos. Dito, `cat` ang pangalan ng isang lahi, at kailangan nating tukuyin ang anyong isahan at maramihan dahil gumagamit ang iba't ibang utos ng magkakaibang anyo para luminaw ang mga ito.

> ✅ Hindi natin tatalakayin ang mismong pag-aaral sa wikang NetLogo—maaari mong bisitahin ang mahusay na sangguniang [Interactive NetLogo Dictionary para sa mga Nagsisimula](https://ccl.northwestern.edu/netlogo/bind/) kung nais mong matuto pa.

Maaari mong [i-download](https://ccl.northwestern.edu/netlogo/download.shtml) at i-install ang NetLogo upang subukan ito.

### Aklatan ng mga Modelo

Maganda sa NetLogo ang pagkakaroon nito ng aklatan ng mga gumaganang modelong maaari mong subukan. Pumunta sa **File &rightarrow; Models Library**, at marami kang mapagpipiliang kategorya ng mga modelo.

<img alt="NetLogo Models Library" src="../../../../../translated_images/tl/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Screenshot ng aklatan ng mga modelo, kuha ni Dmitry Soshnikov

Maaari kang magbukas ng isa sa mga modelo, halimbawa, **Biology &rightarrow; Flocking**.

### Mga Pangunahing Prinsipyo

Pagkabukas ng modelo, dadalhin ka sa pangunahing screen ng NetLogo. Narito ang halimbawang modelong naglalarawan sa populasyon ng mga lobo at tupa kapag limitado ang mga mapagkukunan (damo).

![Pangunahing Screen ng NetLogo](../../../../../translated_images/tl/NetLogo-Main.32653711ec1a01b3.webp)

> Screenshot ni Dmitry Soshnikov

Makikita sa screen na ito ang:

* ang seksiyong **Interface** na naglalaman ng:
  - Pangunahing lugar kung saan nakatira ang lahat ng ahente
  - Iba't ibang kontrol: mga button, slider, atbp.
  - Mga grap na magagamit mo upang ipakita ang mga parameter ng simulasyon
* ang tab na **Code** na naglalaman ng editor kung saan maaari kang mag-type ng programang NetLogo

Sa karamihan ng mga kaso, magkakaroon ang interface ng button na **Setup** na nagpapasimula sa estado ng simulasyon, at ng button na **Go** na nagpapasimula sa pagpapatakbo. Hinahawakan ang mga ito ng kaukulang mga handler sa code na ganito ang hitsura:

```netlogo
to go
...
end
```

Binubuo ang mundo ng NetLogo ng mga sumusunod na bagay:

* **Mga Ahente** (mga pagong) na nakagagalaw sa lugar at may nagagawa. Kinokontrol ang mga ahente gamit ang `ask turtles [...]` sintaks, at isinasagawa ng lahat ng ahente ang code na nasa mga panaklong sa *mode ng pagong*.
* **Mga Patch** ay mga parisukat na bahagi ng lugar kung saan nakatira ang mga ahente. Maaari mong tukuyin ang lahat ng ahente sa iisang patch, o baguhin ang mga kulay ng patch at ilang iba pang katangian nito. Maaari mo ring `ask patches` upang gumawa ng isang bagay.
* **Tagamasid** ay isang natatanging ahente na kumokontrol sa mundo. Isinasagawa ang lahat ng handler ng button sa *mode ng tagamasid*.

> **Paalala:** Sa NetLogo, `ask` nagbibigay ng mga utos sa bawat ahente sa isang pangkat (gaya ng lahat ng pagong) nang paisa-isa at sa random na pagkakasunod-sunod, hindi nang sabay-sabay. Maaaring makaapekto sa mga resulta ang pagkakasunod-sunod (tingnan ang [gabay sa programming ng NetLogo](https://docs.netlogo.org/programming.html#ask)). Gayunpaman, sapat na ang pagsulat ng kaunting code para sa mga indibidwal na ahente upang makalikha ng masalimuot na kilos sa buong simulasyon.

### Flocking

Bilang halimbawa ng kilos ng mga multi-ahente, talakayin natin ang **[Flocking](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Ang Flocking ay isang masalimuot na padron na kahawig na kahawig ng paglipad ng mga kawan ng ibon. Kapag pinanood mo silang lumipad, maiisip mong sumusunod sila sa isang uri ng kolektibong algoritmo o nagtataglay sila ng anyo ng *kolektibong intelihensiya*. Gayunman, nabubuo ang masalimuot na kilos na ito kapag ang bawat indibidwal na ahente (sa kasong ito, isang *ibon*) ay nagmamasid lamang sa ilang kalapit na ahente at sumusunod sa tatlong payak na tuntunin:

* **Alignment** — lumiliko ito patungo sa karaniwang direksiyon ng mga kalapit na ahente
* **Cohesion** — sinusubukan nitong lumiko patungo sa karaniwang posisyon ng mga kalapit na ahente (*pang-akit sa malayong distansiya*)
* **Separation** — kapag napakalapit na nito sa ibang mga ibon, sinusubukan nitong lumayo (*pagtulak sa malapit na distansiya*)

Maaari mong patakbuhin ang halimbawa ng flocking at obserbahan ang kilos nito. Maaari mo ring baguhin ang mga parameter, gaya ng *antas ng paghihiwalay*, o ang *lawak ng tanaw*, na tumutukoy kung gaano kalayo ang nakikita ng bawat ibon. Tandaan na kung babawasan mo sa 0 ang lawak ng tanaw, mabubulag ang lahat ng ibon at hihinto ang flocking. Kung babawasan mo sa 0 ang paghihiwalay, magsisiksikan ang lahat ng ibon sa iisang tuwid na hanay.

> ✅ Lumipat sa tab na **Code** at tingnan kung saan ipinapatupad sa code ang tatlong tuntunin ng flocking: (alignment, cohesion at separation) . Pansinin na ang mga ahenteng nakikita lamang ang tinutukoy natin.

### Iba Pang Modelong Susubukan

May ilan pang kawili-wiling modelong maaari mong subukan:

* **Art &rightarrow; Fireworks** ay nagpapakita kung paanong maituturing na kolektibong kilos ng mga indibidwal na daloy ng apoy ang isang paputok
* **Social Science &rightarrow; Traffic Basic** at **Social Science &rightarrow; Traffic Grid** ay nagpapakita ng mga modelo ng trapiko sa lungsod sa 1D at 2D Grid, mayroon man o walang ilaw-trapiko. Sinusunod ng bawat kotse sa simulasyon ang mga tuntuning ito:
   - Kung bakante ang espasyo sa unahan nito, bilisan (hanggang sa itinakdang pinakamataas na bilis)
   - Kung may makita itong sagabal sa unahan, magpreno (at maaari mong baguhin kung gaano kalayo ang nakikita ng drayber)
* **Social Science &rightarrow; Party** ay nagpapakita kung paano nagsasama-sama ang mga tao sa isang salu-salo. Mahahanap mo ang kombinasyon ng mga parameter na pinakamabilis magpapataas sa kaligayahan ng grupo.

Gaya ng ipinakikita ng mga halimbawang ito, kapaki-pakinabang na paraan ang mga simulasyong multi-ahente upang maunawaan ang kilos ng isang masalimuot na sistemang binubuo ng mga indibidwal na sumusunod sa pareho o magkakatulad na lohika. Maaari rin itong gamitin upang kontrolin ang mga birtuwal na ahente, gaya ng [NPC](https://en.wikipedia.org/wiki/NPC) sa mga laro sa computer, o mga ahente sa mga mundong 3D na animado.

## Mga Mapagnilay na Ahente

Napakapayak ng mga ahenteng inilarawan sa itaas; tumutugon sila sa mga pagbabago sa kapaligiran gamit ang isang uri ng algoritmo. Dahil dito, mga **reaktibong ahente**. sila. Gayunman, may mga pagkakataong nakapangangatwiran at nakapagpaplano ng kanilang kilos ang mga ahente; sa ganitong kaso, tinatawag silang mga ahenteng **mapagnilay**.

Isang hipotetikal na halimbawa nito ang personal na ahenteng inutusang magplano ng biyahe. Maaari itong makipag-ugnayan sa iba pang mga ahenteng pinahihintulutan nitong gamitin, gaya ng mga ahente ng airline at hotel, upang maghanap ng mga bakanteng flight at presyo ng hotel at subukang makipagtawaran para sa magandang presyo. Bago ito mag-book o magbayad ng anuman, dapat nitong ipakita ang plano sa may-ari nito at maghintay ng tahasang pag-apruba. Dapat limitahan ang pag-access at mga kilos nito sa mga kailangan para sa gawain.

Upang magawa ito, kailangang **makipag-ugnayan**. ang mga ahente. Para maging matagumpay ang pakikipag-ugnayan, kailangan nila ng:

* ilang **pamantayang wika para sa pagpapalitan ng kaalaman**, gaya ng [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) at [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Dinisenyo ang mga wikang ito batay sa [teorya ng Speech Act](https://en.wikipedia.org/wiki/Speech_act).
* Dapat ding magkaroon ang mga wikang ito ng ilang **protokol para sa negosasyon**, na nakabatay sa iba't ibang **uri ng subasta**.
* isang **karaniwang ontolohiya** na gagamitin upang tumukoy sila sa magkakaparehong konsepto at maunawaan ang semantika ng mga ito
* paraan upang **matuklasan** kung ano ang kayang gawin ng iba't ibang ahente, na nakabatay rin sa ilang uri ng ontolohiya

Mas masalimuot ang mga mapagnilay na ahente kaysa sa mga reaktibo dahil hindi lamang sila tumutugon sa mga pagbabago sa kapaligiran; dapat din silang makapagsimula ng *mga* kilos. Ang isa sa mga iminungkahing arkitektura para sa mga mapagnilay na ahente ay ang tinatawag na Belief-Desire-Intention (BDI) na ahente:

* **Mga Paniniwala** ang bumubuo sa kaalaman ng ahente tungkol sa kapaligiran nito. Maaari itong isaayos bilang base ng kaalaman o hanay ng mga tuntuning mailalapat ng ahente sa isang partikular na sitwasyon sa kapaligiran.
* **Mga Hangarin** ang tumutukoy sa nais gawin ng ahente, ibig sabihin, sa mga layunin nito. Halimbawa, layunin ng personal assistant agent sa itaas na magplano ng biyaheng aaprubahan ng may-ari nito, samantalang layunin ng ahente ng hotel na mapalaki ang tubo.
* **Mga Intensiyon** ang mga partikular na kilos na planong gawin ng ahente upang makamit ang mga layunin nito. Karaniwang binabago ng mga kilos ang kapaligiran at nagdudulot ng pakikipag-ugnayan sa ibang mga ahente.

May ilang platapormang magagamit sa pagbuo ng mga sistemang multi-ahente, gaya ng [JADE](https://jade.tilab.com/). [Ang papel na ito](https://arxiv.org/pdf/2007.08961) ay naglalaman ng pagsusuri sa mga platapormang multi-ahente, pati na ng maikling kasaysayan ng mga sistemang multi-ahente at ng iba't ibang sitwasyon ng paggamit sa mga ito.

## Konklusyon

Maaaring magkaroon ng sari-saring anyo ang mga sistemang multi-ahente at magamit sa maraming iba't ibang aplikasyon. 
Karaniwang nakatuon ang lahat ng ito sa mas payak na kilos ng indibidwal na ahente, at nakakamit ang mas masalimuot na kilos ng buong sistema dahil sa **epektong sinerhetiko**.

## 🚀 Hamon

Dalhin ang araling ito sa totoong mundo at subukang bumuo ng konsepto ng isang sistemang multi-ahente na makalulutas ng problema. Halimbawa, ano ang kailangang gawin ng ganitong sistema upang mapahusay ang ruta ng school bus? Paano ito gagana sa isang panaderya?

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Pagbabalik-aral at Sariling Pag-aaral

Pag-aralan ang paggamit ng ganitong uri ng sistema sa industriya. Pumili ng larangan gaya ng pagmamanupaktura o industriya ng video game at tuklasin kung paano magagamit ang mga sistemang multi-ahente upang lutasin ang mga natatanging problema.

## [Takdang-Aralin sa NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->