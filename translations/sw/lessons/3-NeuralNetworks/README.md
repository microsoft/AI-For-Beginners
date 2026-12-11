# Utangulizi wa Mitandao ya Neva

![Muhtasari wa maudhui ya Utangulizi wa Mitandao ya Neva katika mchoro](../../../../translated_images/sw/ai-neuralnetworks.1c687ae40bc86e83.webp)

Kama tulivyojadili katika utangulizi, mojawapo ya njia za kufikia akili ni kufundisha **modeli ya kompyuta** au **ubongo bandia**. Tangu katikati ya karne ya 20, watafiti walijaribu modeli mbalimbali za hisabati, hadi katika miaka ya hivi karibuni mwelekeo huu ulipothibitika kuwa na mafanikio makubwa sana. Modeli hizo za hisabati za ubongo huitwa **mitandao ya neva**.

> Wakati mwingine mitandao ya neva huitwa *Mitandao Bandia ya Neva*, ANN, ili kuonyesha kuwa tunazungumzia modeli, si mitandao halisi ya nyuroni.

## Kujifunza kwa Mashine

Mitandao ya Neva ni sehemu ya taaluma pana zaidi inayoitwa **Kujifunza kwa Mashine**, ambayo lengo lake ni kutumia data kufundisha modeli za kompyuta zinazoweza kutatua matatizo. Kujifunza kwa Mashine ni sehemu kubwa ya Akili Bandia, hata hivyo, hatutajumuisha ujifunzaji wa mashine wa jadi katika mtaala huu.

> Tembelea mtaala wetu tofauti wa **[Kujifunza kwa Mashine kwa Wanaoanza](http://github.com/microsoft/ml-for-beginners)** ili kujifunza zaidi kuhusu Kujifunza kwa Mashine kwa jadi.

Katika Kujifunza kwa Mashine, tunadhania kuwa tuna seti fulani ya data ya mifano **X**, na thamani za matokeo zinazolingana **Y**. Mifano mara nyingi ni vekta za N-dimensheni zinazojumuisha **vipengele**, na matokeo huitwa **lebo**.

Tutazingatia matatizo mawili ya kawaida zaidi ya kujifunza kwa mashine:

* **Uainishaji**, ambapo tunahitaji kuainisha kitu kilichoingizwa katika mojawapo ya makundi mawili au zaidi.
* **Urejeshi**, ambapo tunahitaji kutabiri nambari ya thamani ya kila sampuli ya ingizo.

> Tunapowakilisha ingizo na matokeo kama tenzori, seti ya data ya ingizo ni matriksi yenye ukubwa wa M&times;N, ambapo M ni idadi ya sampuli na N ni idadi ya vipengele. Lebo za matokeo Y ni vekta yenye ukubwa wa M.

Katika mtaala huu, tutazingatia modeli za mitandao ya neva pekee.

## Modeli ya Neuroni

Kutokana na biolojia, tunajua kuwa ubongo wetu una seli za neva (nyuroni), kila moja ikiwa na "ingizo" nyingi (dendriti) na "tokeo" moja (aksoni). Dendriti na aksoni zote zinaweza kupitisha ishara za umeme, na miunganisho kati yake — inayojulikana kama sinepsi — inaweza kuwa na viwango tofauti vya upitishaji, ambavyo hudhibitiwa na visafirishaji vya neva.

![Modeli ya Neuroni](../../../../translated_images/sw/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modeli ya Neuroni](../../../../translated_images/sw/artneuron.1a5daa88d20ebe6f.webp)
----|----
Neuroni Halisi *([Picha](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) kutoka Wikipedia)* | Neuroni Bandia *(Picha na Mwandishi)*

Kwa hivyo, modeli rahisi zaidi ya hisabati ya neuroni huwa na ingizo kadhaa X<sub>1</sub>, ..., X<sub>N</sub> na tokeo Y, pamoja na mfululizo wa uzani W<sub>1</sub>, ..., W<sub>N</sub>. Tokeo huhesabiwa hivi:

<img src="../../../../translated_images/sw/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

ambapo f ni **kazi ya uamilishaji**.

> Modeli za awali za neuroni zilielezwa katika makala ya kawaida [A logical calculus of the ideas immanent in nervous activity](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) iliyoandikwa na Warren McCullock na Walter Pitts mwaka 1943. Donald Hebb, katika kitabu chake "[The Organization of Behavior: A Neuropsychological Theory](https://books.google.com/books?id=VNetYrB8EBoC)" alipendekeza namna mitandao hiyo inavyoweza kufundishwa.

## Katika Sehemu Hii

Katika sehemu hii tutajifunza kuhusu:
* [Perceptron](03-Perceptron/README.md), mojawapo ya modeli za awali zaidi za mitandao ya neva kwa uainishaji wa makundi mawili
* [Mitandao ya tabaka nyingi](04-OwnFramework/README.md) pamoja na daftari la mazoezi linaloandamana nayo [jinsi ya kujenga mfumo wetu wenyewe](04-OwnFramework/OwnFramework.ipynb)
* [Mifumo ya Mitandao ya Neva](05-Frameworks/README.md), pamoja na madaftari haya: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) na [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Ufitishaji wa kupita kiasi](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->