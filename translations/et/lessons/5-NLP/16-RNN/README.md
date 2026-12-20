# Korduvad närvivõrgud

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Eelmistes osades kasutasime teksti rikkalikke semantilisi esitusi ja manustuste peal lihtsat lineaarset klassifikaatorit. See arhitektuur koondab lauses olevate sõnade tähenduse, kuid ei võta arvesse sõnade **järjekorda** , sest manustuste peal olev koondamistehe eemaldab selle teabe algtekstist. Kuna need mudelid ei suuda sõnade järjekorda modelleerida, ei saa nad lahendada keerukamaid ega mitmetähenduslikke ülesandeid, näiteks teksti genereerimist või küsimustele vastamist.

Tekstijada tähenduse tabamiseks peame kasutama teistsugust närvivõrgu arhitektuuri, mida nimetatakse **korduvaks närvivõrguks**, või RNN-iks. RNN-is söödame lause võrku sümbolhaaval ning võrk väljastab mingi **oleku**, mille anname koos järgmise sümboliga uuesti võrku.

![RNN](../../../../../translated_images/et/rnn.27f5c29c53d727b5.webp)

> Pildi autor on artikli autor

Arvestades sisendtokenite jada X<sub>0</sub>,...,X<sub>n</sub>, loob RNN närvivõrguplokkide jada ja treenib seda jada otsast lõpuni tagasilevi abil. Iga võrguplokk võtab sisendiks paari (X<sub>i</sub>,S<sub>i</sub>) ning väljastab tulemuseks S<sub>i+1</sub> Lõplik olek S<sub>n</sub> või (väljund Y<sub>n</sub>) suunatakse lineaarsesse klassifikaatorisse, et saada tulemus. Kõik võrguplokid jagavad samu kaale ja neid treenitakse otsast lõpuni ühe tagasilevisammuga.

Kuna olekuvektorid S<sub>0</sub>,...,S<sub>n</sub> suunatakse läbi võrgu, suudab see õppida sõnadevahelisi järjestussõltuvusi. Näiteks kui sõna *mitte* esineb kusagil jadas, saab võrk õppida olekuvektori teatud elemente eitatuks muutma, mille tulemuseks on eitus.

> ✅ Kuna kõik ülaloleval pildil olevate RNN-plokkide kaalud on jagatud, saab sama pilti kujutada ühe plokina (paremal) koos korduva tagasisideahelaga, mis suunab võrgu väljundoleku tagasi sisendisse.

## RNN-raku ehitus

Vaatame, kuidas on korraldatud lihtne RNN-rakk. See võtab vastu eelmise oleku S<sub>i-1</sub> ja praeguse sümboli X<sub>i</sub> sisendina ning peab väljastama väljundoleku S<sub>i</sub> (ja mõnikord huvitab meid ka mõni muu väljund Y<sub>i</sub>, nagu generatiivsete võrkude puhul).

Lihtsa RNN-raku sees on kaks kaalumaatriksit: üks teisendab sisendsümboli (nimetame seda W-ks)ja teine teisendab sisendoleku (H). Sel juhul arvutatakse võrgu väljund järgmiselt &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), kus &sigma; on aktiveerimisfunktsioon ja b on täiendav nihe.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/et/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Pildi autor on artikli autor

Paljudel juhtudel suunatakse sisendtokenid enne RNN-i jõudmist mõõtmete vähendamiseks läbi manustuskihi. Sel juhul, kui sisendvektorite mõõde on *emb_size*, ja olekuvektori mõõde on *hid_size* – W mõõtmed on *emb_size*&times;*hid_size*, ja H mõõtmed on *hid_size*&times;*hid_size*.

## Pika lühiajalise mäluga võrk (LSTM)

Üks klassikaliste RNN-ide peamisi probleeme on nn **kaduvad gradiendid** probleem. Kuna RNN-e treenitakse otsast lõpuni ühe tagasilevisammuga, on vea edastamine võrgu esimestesse kihtidesse keeruline ning seetõttu ei suuda võrk õppida kaugel üksteisest asuvate tokenite vahelisi seoseid. Üks viis selle probleemi vältimiseks on tuua sisse **oleku selgesõnaline haldamine** kasutades nn **väravaid**. Seda tüüpi arhitektuure on kaks tuntud: **pika lühiajalise mäluga võrk** (LSTM) ja **väravatega rekurrentne üksus** (GRU).

![Pildil on pika lühiajalise mäluga raku näide](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Pildi allikas selgumisel

LSTM-võrk on korraldatud sarnaselt RNN-iga, kuid kihist kihti edastatakse kaks olekut: tegelik olek C ja peidetud vektor H. Igas üksuses liidetakse peidetud vektor H<sub>i</sub> sisendiga X<sub>i</sub>ning need juhivad väravate kaudu seda, mis juhtub olekuga C **väravaid**. Iga värav on sigmoidi aktiveerimisfunktsiooniga närvivõrk, mille (väljund jääb vahemikku [0,1]); olekuvektoriga korrutades saab seda käsitada bitimaskina. Järgnevad väravad (ülaloleval pildil vasakult paremale):

* Esimene **unustamisvärav** võtab peidetud vektori ning määrab, millised oleku C komponendid tuleb unustada ja millised läbi lasta.
* Teine **sisendvärav** võtab sisend- ja peidetud vektoritest teavet ning lisab selle olekusse.
* Kolmas **väljundvärav** teisendab olekut lineaarse kihi abil, kasutades *tanh* aktiveerimist, ning valib seejärel peidetud vektori H abil mõned selle komponendid<sub>i</sub> uue oleku C saamiseks<sub>i+1</sub>.

Olekut C moodustavaid komponente võib käsitada lippudena, mida saab sisse ja välja lülitada. Näiteks kui kohtame jadas nime *Alice* , võime eeldada, et see viitab naissoost tegelasele, ning tõsta olekus lipu, mis näitab, et lauses on naissoost nimisõna. Kui kohtame hiljem fraasi *ja Tom*, , tõstame lipu, mis näitab, et nimisõna on mitmuses. Seega saame olekut muutes väidetavalt jälgida lauseosade grammatilisi omadusi.

> ✅ Suurepärane allikas LSTM-i sisemuse mõistmiseks on see hea artikkel [LSTM-võrkude mõistmine](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) autor Christopher Olah.

## Kahesuunalised ja mitmekihilised RNN-id

Oleme käsitlenud korduvvõrke, mis töötavad ühes suunas, jada algusest lõpuni. See tundub loomulik, sest meenutab seda, kuidas me loeme ja kõnet kuulame. Kuna aga paljudel praktilistel juhtudel on meil sisendjadale juhuslik juurdepääs, võib olla mõistlik teha kordusarvutusi mõlemas suunas. Selliseid võrke nimetatakse **kahesuunalisteks** RNN-ideks. Kahesuunalise võrguga töötamisel vajame kahte peidetud olekuvektorit, ühte kummagi suuna jaoks.

Korduvvõrk, olgu see ühe- või kahesuunaline, tabab jadas teatud mustreid ning saab need salvestada olekuvektorisse või edastada väljundisse. Nagu konvolutsioonvõrkude puhul, saame esimese korduskihi peale lisada veel ühe korduskihi, et tabada kõrgema taseme mustreid ja lähtuda esimese kihi eraldatud madalama taseme mustritest. Nii jõuame mõisteni **mitmekihiline RNN** , mis koosneb kahest või enamast korduvvõrgust ning milles eelmise kihi väljund edastatakse järgmisele kihile sisendina.

![Pildil on mitmekihiline pika lühiajalise mäluga RNN](../../../../../translated_images/et/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Pilt pärineb [sellest suurepärasest postitusest](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) autor Fernando López*

## ✍️ Harjutused: manustused

Jätka õppimist järgmistes märkmikes:

* [RNN-id PyTorchiga](RNNPyTorch.ipynb)
* [RNN-id TensorFlow'ga](RNNTF.ipynb)

## Kokkuvõte

Selles üksuses nägime, et RNN-e saab kasutada jadade klassifitseerimiseks, kuid tegelikult saavad need lahendada palju rohkem ülesandeid, näiteks teksti genereerimist, masintõlget ja muud. Vaatleme neid ülesandeid järgmises üksuses.

## 🚀 Väljakutse

Loe LSTM-ide kohta kirjandust ja mõtle nende rakendustele:

- [Võrgustatud pika lühiajalise mäluga võrk](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Näita, pööra tähelepanu ja kirjelda: närvivõrk piltide pealkirjastamiseks
visuaalse tähelepanuga genereerimine](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Kordamine ja iseseisev õpe

- [LSTM-võrkude mõistmine](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) autor Christopher Olah.

## [Ülesanne: märkmikud](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->