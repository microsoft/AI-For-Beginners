# Tähelepanumehhanismid ja Transformerid

## [Eelloengu viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/35)

NLP-valdkonna üks olulisemaid probleeme on **masintõlge**, oluline ülesanne, mis on aluseks sellistele tööriistadele nagu Google Translate. Selles jaotises keskendume masintõlkele või üldisemalt mis tahes *järjestusest järjestuseks* ülesandele (mida nimetatakse ka **lause teisenduseks**).

RNN-ide puhul rakendatakse järjestusest järjestuseks lahendust kahe korduvvõrgu abil, millest üks, **kodeerija**, tihendab sisendjada peidetud olekuks, samal ajal kui teine võrk, **dekooder**, rullib selle peidetud oleku tõlgitud tulemuseks lahti. Selle lähenemisviisiga kaasneb paar probleemi:

* Kodeerijavõrgu lõppolekul on raske lause algust meeles pidada, mistõttu mudeli kvaliteet pikkade lausete puhul langeb
* Jada kõigil sõnadel on tulemusele sama mõju. Tegelikkuses mõjutavad sisendjada teatud sõnad järjestikuseid väljundeid sageli rohkem kui teised.

**Tähelepanumehhanismid** võimaldavad kaaluda iga sisendvektori kontekstuaalset mõju RNN-i igale väljundprognoosile. Rakendus loob ühendusteed sisend-RNN-i ja väljund-RNN-i vaheolekute vahel. Nii võtame väljundsümboli y genereerimisel<sub>t</sub>arvesse kõiki sisendi peidetud olekuid h<sub>i</sub>erinevate kaalukoefitsientidega &alpha;<sub>t,i</sub>.

![Pilt kodeerija-/dekooderi mudelist, millel on aditiivne tähelepanukiht](../../../../../translated_images/et/encoder-decoder-attention.7a726296894fb567.webp)

> Kodeerija-dekooderi mudel aditiivse tähelepanumehhanismiga, teosest [Bahdanau jt, 2015](https://arxiv.org/pdf/1409.0473.pdf), viidatud [selles blogipostituses](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Tähelepanumaatriks {&alpha;<sub>i,j</sub>} näitaks, mil määral osalevad teatud sisendsõnad väljundjada kindla sõna genereerimisel. Allpool on sellise maatriksi näide:

![Pilt RNNsearch-50 abil leitud näidisjoondusest, pärit Bahdanault – arviz.org](../../../../../translated_images/et/bahdanau-fig3.09ba2d37f202a6af.webp)

> Joonis teosest [Bahdanau jt, 2015](https://arxiv.org/pdf/1409.0473.pdf) (Joonis 3)

Tähelepanumehhanismid on suuresti vastutavad NLP praeguse tipptaseme eest. Tähelepanu lisamine suurendab aga oluliselt mudeli parameetrite arvu, mis põhjustas RNN-ide skaleerimisprobleeme. RNN-ide skaleerimise peamine takistus on mudelite korduv olemus, mis raskendab treeningu rühmitamist ja paralleelimist. RNN-is tuleb jada iga elementi töödelda järjest, mistõttu pole seda lihtne paralleelida.

![Hiina tähemärke lugev kodeerija, samal ajal kui dekooder väljastab ingliskeelse fraasi „Knowledge is power”.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Joonis pärit [Google'i blogist](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Tähelepanumehhanismide kasutuselevõtt koos selle piiranguga viis Transformer-mudelite loomiseni, mida tänapäeval tunneme ja kasutame, alates BERT-ist (2018) kuni suurte keelemudelite GPT-perekonnani.

## Transformeri mudelid

Transformerite üks peamisi ideid on vältida RNN-ide järjestikust olemust ja luua mudel, mille treenimist saab paralleelida. See saavutatakse kahe idee rakendamisega:

* positsiooniline kodeering
* enesetähelepanumehhanismi kasutamine mustrite tabamiseks RNN-ide asemel (või CNN-ide) (seepärast kannab transformerid tutvustav artikkel pealkirja *[Attention Is All You Need](https://arxiv.org/abs/1706.03762)*

### Positsiooniline kodeering/Manustamine

Positsioonilise kodeeringu idee on järgmine. 
1. RNN-ide kasutamisel esitatakse tokenite suhtelist asukohta sammude arvuga, mistõttu pole seda vaja eraldi kodeerida. 
2. Kui aga läheme üle tähelepanule, peame teadma tokenite suhtelisi asukohti jadas. 
3. Positsioonilise kodeeringu saamiseks täiendame tokenite jada tokenite positsioonide jadaga (st arvujadaga 0, 1, 2, ...; alloleval joonisel alustatakse loendamist 1-st, mis toimib samamoodi).
4. Seejärel ühendame tokeni positsiooni tokeni manusvektoriga. Positsiooni teisendamiseks (täisarvu) vektoriks saame kasutada eri lähenemisviise:

* Treenitav manus, sarnaselt tokeni manusega. Seda lähenemisviisi käsitleme siin. Rakendame manustuskihte nii tokenitele kui ka nende positsioonidele, saades sama mõõtmega manusvektorid, mille seejärel liidame.
* Fikseeritud positsioonilise kodeerimise funktsioon, nagu on pakutud algses artiklis.

<img src="../../../../../translated_images/et/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Pilt autorilt

Positsioonilise manuse abil saadud tulemus esitab nii algse tokeni kui ka selle asukoha jadas.

### Mitme peaga enesetähelepanu

Järgmisena peame tabama jada mustreid. Selleks kasutavad transformerid **enesetähelepanu** mehhanismi, mis on sisuliselt tähelepanu rakendamine samale jadale nii sisendi kui ka väljundina. Enesetähelepanu rakendamine võimaldab arvestada **konteksti** lauses ja vaadata, millised sõnad on omavahel seotud. Näiteks võimaldab see näha, millistele sõnadele viitavad koreferentsid, näiteks *see*, ning arvestada ka konteksti:

![Lauses „The animal didn't cross the street because it was too tired” on tähelepanu sõnalt „it” kõige tugevam sõnal „animal”. Kui sõna „tired” asendada sõnaga „wide”, on tähelepanu kõige tugevam sõnal „street”.](../../../../../translated_images/et/CoreferenceResolution.861924d6d384a7d6.webp)

> Pilt pärineb [Google'i blogist](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Transformerites kasutame **mitme peaga tähelepanu** et anda võrgule võimalus tabada mitut eri tüüpi sõltuvust, nt pika- ja lühiajalisi sõnaseoseid, koreferentsi või midagi muud jne.

[TensorFlow märkmik](TransformersTF.ipynb) sisaldab lisateavet transformeri kihtide rakendamise kohta.

### Kodeerija-dekooderi tähelepanu

Transformerites kasutatakse tähelepanu kahes kohas:

* Sisendteksti mustrite tabamiseks enesetähelepanu abil
* Jada tõlkimiseks – see on kodeerija ja dekooderi vaheline tähelepanukiht.

Kodeerija-dekooderi tähelepanu sarnaneb väga RNN-ides kasutatava tähelepanumehhanismiga, mida kirjeldati selle jaotise alguses. See animeeritud diagramm selgitab kodeerija-dekooderi tähelepanu rolli.

![Animeeritud GIF, mis näitab, kuidas transformer-mudelites hinnanguid arvutatakse.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Kuna iga sisendpositsioon seostatakse iga väljundpositsiooniga sõltumatult, saavad transformerid tööd paremini paralleelida kui RNN-id, mis võimaldab luua palju suuremaid ja väljendusvõimelisemaid keelemudeleid. Iga tähelepanupead saab kasutada sõnadevaheliste eri seoste õppimiseks, mis parandab järgnevaid loomuliku keele töötlemise ülesandeid.

## BERT

**BERT** (Transformeritel põhinevad kahesuunalised kodeerijaesitused) on väga suur mitmekihiline transformervõrk, millel on *BERT-base*, ja *BERT-large*. Mudel eeltreenitakse esmalt suurel tekstikorpusel (Wikipedia + raamatud) kasutades juhendamata treeningut (lauses maskeeritud sõnade ennustamiseks). Eeltreeningu ajal omandab mudel märkimisväärse keelelise arusaamise, mida saab seejärel teiste andmekogumitega peenhäälestuse abil rakendada. Seda protsessi nimetatakse **ülekandeõppeks**.

![BERT saab maskeeritud sõnaga lause ja ennustab sõna maskeeritud positsiooni väljundi põhjal.](../../../../../translated_images/et/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Pilt [allikas](http://jalammar.github.io/illustrated-bert/)

## ✍️ Harjutused: Transformerid

Jätka õppimist järgmistes märkmikes:

* [Transformerid PyTorchis](TransformersPyTorch.ipynb)
* [Transformerid TensorFlow's](TransformersTF.ipynb)

## Kokkuvõte

Selles õppetunnis õppisite Transformerite ja tähelepanumehhanismide kohta, mis on kõik NLP tööriistakasti olulised vahendid. Transformeri arhitektuure on palju, sealhulgas BERT, DistilBERT, BigBird, GPT ja teised, mida saab peenhäälestada. Pakett [HuggingFace](https://github.com/huggingface/) pakub hoidlat paljude nende arhitektuuride PyTorchiga treenimiseks. Transformers v5 ei toeta enam TensorFlow'd, seega [TensorFlow märkmik](TransformersTF.ipynb) rakendab Kerasiga transformeri plokki ega kasuta Hugging Face'i mudeleid.

## 🚀 Väljakutse

## [Järelloengu viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Kordamine ja iseseisev õppimine

* [Blogipostitus](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), mis selgitab klassikalist [Attention Is All You Need](https://arxiv.org/abs/1706.03762) artiklit transformerite kohta.
* [Blogipostituste sari](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) transformeritest, mis selgitab arhitektuuri üksikasjalikult.

## [Ülesanne](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->