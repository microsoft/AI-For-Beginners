# Mitmemodaalsed võrgud

Pärast transformer-mudelite edu NLP-ülesannete lahendamisel on sarnaseid arhitektuure rakendatud arvutinägemises. Multimodaalsed mudelid ühendavad eri tüüpi andmeid, näiteks pilte ja teksti. Selles õppetükis tutvustatakse CLIP-i, mis seostab pilte tekstiga, ning seejärel tekstist pilte loovaid generaatoreid: DALL·E (kasutuselt kõrvaldatud mudel, säilitatud ajaloolise näitena) ja seda asendanud majutatud teksti-pildiks mudelid.

## Kontrastne keele-pildi eeltreening (CLIP)

CLIP-i põhiidee on võimaldada võrrelda tekstiviipasid pildiga ja määrata, kui hästi pilt viibale vastab.

![CLIP kasutab paaris esituste võrdlemiseks eraldi pildi- ja tekstikodeerijaid](../../../../../translated_images/et/clip-arch.b3dbf20b4e8ed8be.webp)

> *Pilt pärineb allikast [OpenAI CLIP-i blogipostitus](https://openai.com/index/clip/)*

Mudel treenitakse Internetist saadud piltide ja nende pealkirjade põhjal. Iga partii korral võtame N paari (pilt, tekst)ning teisendame need vektoriesitusteks I<sub>1</sub>, ..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Seejärel sobitatakse need esitused omavahel. Kadufunktsioon on määratletud nii, et see maksimeeriks ühe paari vektorite koosinussarnasuse (nt I<sub>i</sub> ja T<sub>i</sub>)ning minimeeriks kõigi teiste paaride koosinussarnasuse. Seetõttu nimetatakse seda lähenemist **kontrastseks**.

CLIP-i mudel ja teek on saadaval [OpenAI GitHubi hoidlas](https://github.com/openai/CLIP). Lähenemist kirjeldatakse [OpenAI CLIP-i blogipostituses](https://openai.com/index/clip/)ning üksikasjalikumalt artiklis [Ülekantavate visuaalsete mudelite õppimine loomuliku keele juhendamise abil](https://arxiv.org/pdf/2103.00020.pdf).

Kui mudel on eeltreenitud, saame anda sellele pilte ja tekstiviipasid, et saada sarnasusskoorid. Skooride softmax-teisendamine annab esitatud valikute suhtelised väärtused, mitte kalibreeritud tõenäosused selle kohta, kas kirjeldus vastab tõele. Skoorid ja ennustused sõltuvad valitud viipadest ja alternatiividest. CLIP-i saab kasutada mitme ülesande jaoks:

**Piltide klassifitseerimine**

Oletame, et peame klassifitseerima pildid näiteks kassideks, koerteks ja inimesteks. Sel juhul saame anda mudelile pildi ja rea tekstiviipasid: "*pilt kassist*", "*pilt koerast*", "*pilt inimesest*". Valige suurima sarnasusskooriga viip, pidades meeles, et õige kirjeldus ei pruugi valikute seas olla.

![Sama CLIP-i diagramm: iga pilti hinnatakse ruudustikus kõigi tekstiviipade suhtes; klassifitseerimisel valitakse ühe pildirea suurim skoor](../../../../../translated_images/et/clip-class.3af42ef0b2b19369.webp)

> *Pilt pärineb allikast [OpenAI CLIP-i blogipostitus](https://openai.com/index/clip/)*

**Tekstipõhine pildiotsing**

Võime teha ka vastupidist. Kui meil on piltide kogu, saame anda selle mudelile koos tekstiviibaga — nii saame pildi, mis vastab antud viibale kõige paremini.

## ✍️ Näide: [CLIP-i kasutamine piltide klassifitseerimiseks ja pildiotsinguks](Clip.ipynb)

Avage [Clip.ipynb](Clip.ipynb) märkmik, et näha CLIP-i töös.

## Piltide genereerimine VQGAN+CLIP-iga

CLIP-i saab kasutada ka **piltide genereerimiseks** tekstiviiba põhjal. Selleks vajame **generaatorimudelit** , mis suudab genereerida pilte vektorsisendi põhjal. Ühte sellist mudelit nimetatakse [VQGAN-iks](https://compvis.github.io/taming-transformers/) (vektor-kvanteeritud GAN-iks).

VQGAN-i lähenemine ühendab konvolutsioonilise pildikodeerija ja dekooderi õpitud **koodiraamatuga**, , mis koosneb korduvkasutatavatest pildiosadest. Treenimise ajal aitab paigapõhine **diskriminaator** dekooderil luua realistlikke detaile. Diskriminaator on võrk, mis hindab, kas pildi iga paiga välimus on realistlik. Seejärel õpib autoregressiivne transformer ennustama koodiraamatu kirjete jadasid — nii genereerib algne töö uusi pilte. Eraldi CLIP-i juhitav optimeerimine saab kasutada dekooderit ilma sellest transformerist valimeid võtmata.

Lisateavet VQGAN-i kohta leiate veebisaidilt [Taming Transformers](https://compvis.github.io/taming-transformers/) .

VQGAN ega tavapärane GAN ei taga iga sisendi korral sidusat pilti. CLIP-i juhendamine võimaldab suunata genereerimist tekstikirjelduse poole, kuid ei taga, et tulemus sellele vastab.

![Generaator loob pildi, mida CLIP tekstiviibaga võrdleb; see võrdlus suunab optimeerimist](../../../../../translated_images/et/vqgan.5027fe05051dfa31.webp)

Tekstiviibale vastava pildi genereerimiseks alustame juhuslikust kodeerimisvektorist, mis suunatakse VQGAN-i pildi loomiseks. Seejärel kasutatakse CLIP-i kadufunktsiooni arvutamiseks, mis näitab, kui hästi pilt tekstiviibale vastab. Eesmärk on kadufunktsiooni minimeerida, kohandades sisendvektori parameetreid tagasilevi abil.

Teek, millega rakendati VQGAN+CLIP-i, oli [Pixray](https://github.com/pixray/pixray). Selle põhiharus pole pärast 2022. aastat muudatusi tehtud, seega käsitlege seda pigem ajaloolise näitena kui tööriistana, millega alustada.

![Pixray loodud pilt](../../../../../translated_images/et/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Pixray loodud pilt](../../../../../translated_images/et/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Pixray loodud pilt](../../../../../translated_images/et/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Viiba põhjal genereeritud pilt *lähivaates akvarellportree noorest mees-kirjandusõpetajast raamatuga* | Viiba põhjal genereeritud pilt *lähivaates õlimaal noorest naisest arvutiteaduse õpetajana arvutiga* | Viiba põhjal genereeritud pilt *lähivaates õlimaal vanast mees-matemaatikaõpetajast tahvli ees*

> Pildid pärinevad kogust **Tehisõpetajad** koostanud [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (kasutuselt kõrvaldatud) ja mis selle asendas

DALL·E oli OpenAI esimene laialt tuntud teksti-pildiks mudelite perekond. See on **kasutuselt kõrvaldatud**, seega ei saa seda enam käitada. Seda tasub siiski ajaloolise näitena tunda, sest kahes versioonis kasutati kaht erinevat ideed.

* **DALL·E 1** ([teadaanne](https://openai.com/index/dall-e/)) oli GPT-3 versioon 12 miljardi parameetriga. See käsitles teksti ja pilti ühe märgijadana, nii et sai tekstiviipa jätkata pildi märkidega.
* **DALL·E 2** ([teadaanne](https://openai.com/index/dall-e-2/)) kasutas **difusioonimudelit** mida juhtisid CLIP-i pildiembeddinguvektorid, mitte üks märgijada. Difusioonimudel alustab juhuslikust mürast ja eemaldab seda sammhaaval. Vaadake [autorite uurimuse kirjeldust](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI [kasutuselt kõrvaldamiste lehel](https://developers.openai.com/api/docs/deprecations) (vaadatud 2026-12-11) on loetletud `dall-e-2` ja `dall-e-3` mille kasutus lõpetati 12. mail 2026; asendusena osutab leht piltide genereerimise juhendile. Microsoft Learni [Azure'i kaudu otse müüdavate mudelite loend](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (vaadatud 2026-12-11) ei sisalda enam ühtegi DALL·E mudelit. Me ei suutnud kinnitada, millal DALL·E 1 kasutus lõpetati.

### Tänapäevased teksti-pildiks mudelid

Microsoft Foundrys pärinevad teksti-pildiks mudelid nüüd peamiselt kahest perekonnast: OpenAI **gpt-image'i** mudelid ja Microsofti **MAI-Image'i** mudelid. Eespool viidatud Learni lehel on loetletud gpt-image'i mudelid ning valikuline [MAI pildimudelite labor](../../4-ComputerVision/X1-MAIVision/README.md) kasutab MAI-Image'i API-t.

Mille poolest need erinevad 2021. ja 2022. aasta lähenemistest? DALL·E 2 aluseks olevast difusioonist on saanud pildigeneraatorite levinud alus ning Microsoft kirjeldab MAI-Image 2.7-t difusioonipõhisena selle [mudelikaardil](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (loetud PDF on dateeritud 2026. aasta novembriga). Me ei leidnud gpt-image'i mudelite kohta võrreldavat arhitektuurikirjeldust, seega ei väida me midagi nende arhitektuuri kohta. Kahte praktilist erinevust on lihtsam kontrollida: praegused mudelid suudavad ka **redigeerida** teie antud pilti ning neid kasutatakse majutatud teenusena teie enda juurutuse kaudu, mitte mudelit ise käitades.

Mudelite nimed ja kuupäevad muutuvad kiiresti, seega on see tabel hetkeseisu ülevaade, mitte soovitus. Enne mudeli kasutamist vaadake [Foundry mudelite kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) .

**Pildimudelid 2026. aasta detsembri seisuga** (Microsoft Learn, vaadatud 2026-12-11)

| Mudel | Etapp | Kasutuselt kõrvaldamise kuupäev |
|---|---|---|
| gpt-image-1 | Eelvaade | 2026-10-28 (juba kasutuselt kõrvaldatud) |
| gpt-image-1-mini | Üldiselt saadaval | 2027-04-07 |
| gpt-image-1.5 | Üldiselt saadaval | 2027-06-16 |
| gpt-image-2 | Üldiselt saadaval | 2027-10-21 |
| gpt-image-2.5-flare | Üldiselt saadaval | 2027-09-09 |
| gpt-image-2.5-sunburst | Üldiselt saadaval | 2027-09-09 |
| MAI-Image-2.6 ja 2.6-Flash | kasutuselt kõrvaldamise ajakavas üldiselt saadaval, mudelite lehel eelvaates | 2027-05-01 |
| MAI-Image-2.7 ja 2.7-Flash | Eelvaade | loendis puudub |

OpenAI enda API kuupäevad võivad Azure'i kuupäevadest erineda. Näiteks on OpenAI kasutuselt kõrvaldamise lehel loetletud `gpt-image-2` mille kasutus lõpetatakse 10. veebruaril 2027, varem kui eespool toodud Azure'i kuupäeval. Kontrollige alati platvormi, mida kavatsete kasutada. Samuti ei suutnud me kinnitada, kas kõik mudelid on uutele kasutajatele saadaval või vajavad registreerumist; Microsofti [piiratud juurdepääsuga mudelite lehel](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) on kirjas, et registreeruda tuleb ainult piiratud juurdepääsuga mudelite puhul.

### Tekstist videoks

Mudelid suudavad tekstist luua ka lühikesi videoid. Tuntuim on OpenAI Sora. OpenAI [abiteabes](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (vaadatud 2026-12-11) öeldakse, et Sora veebi- ja rakenduskeskkond lõpetati 26. aprillil 2026 ning Sora API 24. septembril 2026. Samal kasutuselt kõrvaldamise lehel on loetletud `sora-2` ilma otsese asenduseta. Microsoft Learni mudelite lehel kirjeldati seda aga samal päeval endiselt `sora-2` „eelvaates olevana“ ning me ei suutnud kontrollida selle Azure'i kasutuselt kõrvaldamise kuupäeva. Kuna allikad on vastuolus, ei kasuta ega soovita see õppetükk videomudelit.

## Pildid aastast 2023

Need kolm pilti tehti 2023. aasta juunis DALL·E 2 abil, mis on nüüdseks kasutuselt kõrvaldatud. Need näitavad, mida pildigeneraatorid tollal suutsid; kui soovite katset korrata, kasutage praegust mudelit.

![Lähivaates akvarellportree noorest mees-kirjandusõpetajast raamatuga](../../../../../translated_images/et/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Lähivaates õlimaal noorest naisest arvutiteaduse õpetajana arvutiga](../../../../../translated_images/et/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Õlimaal vanemast mees-matemaatikaõpetajast tahvli ees](../../../../../translated_images/et/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Juuni 2023, DALL·E 2 (kasutuselt kõrvaldatud). Viip: *lähivaates akvarellportree noorest mees-kirjandusõpetajast raamatuga* | Juuni 2023, DALL·E 2 (kasutuselt kõrvaldatud). Viip: *lähivaates õlimaal noorest naisest arvutiteaduse õpetajana arvutiga* | Juuni 2023, DALL·E 2 (kasutuselt kõrvaldatud). Viip: *lähivaates õlimaal vanast mees-matemaatikaõpetajast tahvli ees*

Genereeritud pildid võivad kajastada treeningandmete kallutatust või kujutada inimesi ja detaile eksitavalt. Hinnake väljundeid nende kavandatud kasutuse seisukohalt, teavitage inimesi, kui pilt on tehisintellekti loodud, ning ärge käsitlege genereeritud sisu tõendusmaterjalina.

## Majutatud teksti-pildiks mudeli proovimine

Kui soovite praeguse majutatud mudeliga pilte genereerida ja redigeerida, vaadake valikulist [MAI pildimudelite laborit](../../4-ComputerVision/X1-MAIVision/README.md). See vajab Azure'i kontot, iga pilt maksab ning seda katsetati 2026-12-11 ühe mudeliga reaalajas.

## Viited

* VQGAN-i artikkel: [Transformerite taltsutamine kõrglahutusega piltide sünteesiks](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP-i artikkel: [Ülekantavate visuaalsete mudelite õppimine loomuliku keele juhendamise abil](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->