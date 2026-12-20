# Utangulizi wa Mitandao ya Neva

![Muhtasari wa maudhui ya Utangulizi wa Mitandao ya Neva katika mchoro](../../../../translated_images/sw/ai-neuralnetworks.1c687ae40bc86e83.webp)

Kama tulivyojadili katika utangulizi, mojawapo ya njia za kupata akili ni kufunza **muundo wa kompyuta** au **ubongo bandia**. Tangu katikati ya karne ya 20, watafiti walijaribu miundo mbalimbali ya kihisabati, hadi katika miaka ya hivi karibuni mwelekeo huu ulipothibitika kuwa na mafanikio makubwa sana. Miundo hiyo ya kihisabati ya ubongo huitwa **mitandao ya neva**.

> Wakati mwingine mitandao ya neva huitwa *Mitandao Bandia ya Neva*, ANN, ili kuonyesha kwamba tunazungumzia modeli, wala si mitandao halisi ya nyuroni.

## Kujifunza kwa Mashine

Mitandao ya Neva ni sehemu ya taaluma pana zaidi inayoitwa **Kujifunza kwa Mashine**, ambayo lengo lake ni kutumia data kufunza modeli za kompyuta zinazoweza kutatua matatizo. Kujifunza kwa Mashine ni sehemu kubwa ya Akili Bandia; hata hivyo, hatutashughulikia ML ya kawaida katika mtaala huu.

> Tembelea mtaala wetu tofauti wa **[Kujifunza kwa Mashine kwa Wanaoanza](http://github.com/microsoft/ml-for-beginners)** ili ujifunze zaidi kuhusu Kujifunza kwa Mashine kwa kawaida.

Katika Kujifunza kwa Mashine, tunadhania kuwa tuna seti fulani ya data ya mifano **X**, na thamani zake za matokeo zinazolingana **Y**. Mifano mara nyingi ni vekta za vipimo N zinazojumuisha **vipengele**, na matokeo huitwa **lebo**.

Tutazingatia matatizo mawili ya kawaida zaidi ya kujifunza kwa mashine:

* **Uainishaji**, ambapo tunahitaji kuainisha kitu cha ingizo katika kundi moja kati ya makundi mawili au zaidi.
* **Urejeshaji**, ambapo tunahitaji kutabiri thamani ya nambari kwa kila sampuli ya ingizo.

> Tunapowakilisha ingizo na matokeo kama tensori, seti ya data ya ingizo ni matriksi yenye ukubwa wa M&times;N, ambapo M ni idadi ya sampuli na N ni idadi ya vipengele. Lebo za matokeo Y ni vekta yenye ukubwa wa M.

Katika mtaala huu, tutazingatia tu modeli za mitandao ya neva.

## Modeli ya Neuroni

Kutokana na biolojia, tunajua kuwa ubongo wetu una seli za neva (neuroni), kila moja ikiwa na “ingizo” nyingi (dendriti) na “tokeo” moja (aksoni). Dendriti na aksoni zote mbili zinaweza kupitisha ishara za umeme, na miunganisho kati yao — inayojulikana kama sinepsi — inaweza kuwa na viwango tofauti vya upitishaji, ambavyo hudhibitiwa na nyurotransmita.

![Modeli ya Neuroni](../../../../translated_images/sw/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modeli ya Neuroni](../../../../translated_images/sw/artneuron.1a5daa88d20ebe6f.webp)
----|----
Neuroni Halisi *([Picha](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) kutoka Wikipedia)* | Neuroni Bandia *(Picha ya Mwandishi)*

Kwa hiyo, modeli rahisi zaidi ya kihisabati ya neuroni ina ingizo kadhaa X<sub>1</sub>, ..., X<sub>N</sub> na tokeo Y, pamoja na mfululizo wa uzani W<sub>1</sub>, ..., W<sub>N</sub>. Tokeo hukokotolewa kama ifuatavyo:

<img src="../../../../translated_images/sw/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

ambapo f ni **kitendaji cha uamilishaji**.

> Modeli za awali za neuroni zilielezwa katika makala ya kimsingi [Hesabu ya kimantiki ya mawazo yaliyomo katika shughuli za neva](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) iliyoandikwa na Warren McCullock na Walter Pitts mwaka 1943. Donald Hebb alipendekeza namna ya kufunza mitandao hiyo katika kitabu chake “[Mpangilio wa Tabia: Nadharia ya Kineurosaikolojia](https://books.google.com/books?id=VNetYrB8EBoC)” cha mwaka 1949.

## Katika Sehemu Hii

Katika sehemu hii tutajifunza kuhusu:
* [Perceptron](03-Perceptron/README.md), mojawapo ya modeli za awali zaidi za mitandao ya neva kwa uainishaji wa madarasa mawili
* [Mitandao ya tabaka nyingi](04-OwnFramework/README.md) pamoja na daftari shirikishi [jinsi ya kujenga mfumo wetu wenyewe](04-OwnFramework/OwnFramework.ipynb)
* [Miundo ya Mitandao ya Neva](05-Frameworks/README.md), pamoja na madaftari haya: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) na [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Kufitisha kupita kiasi](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->