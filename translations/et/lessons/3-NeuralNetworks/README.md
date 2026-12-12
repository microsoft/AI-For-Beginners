# Sissejuhatus närvivõrkudesse

![Sissejuhatuse närvivõrkude sisu kokkuvõte vigurjoonisel](../../../../translated_images/et/ai-neuralnetworks.1c687ae40bc86e83.webp)

Nagu sissejuhatuses arutasime, on üks viis intelligentsuse saavutamiseks treenida **arvutimudelit** või **tehisaju**. Alates 20. sajandi keskpaigast proovisid teadlased erinevaid matemaatilisi mudeleid, kuni viimastel aastatel osutus see suund väga edukaks. Selliseid aju matemaatilisi mudeleid nimetatakse **närvivõrkudeks**.

> Mõnikord nimetatakse närvivõrke ka *tehisnärvivõrkudeks*, ehk ANN-ideks, et näidata, et räägime mudelitest, mitte päris neuronivõrkudest.

## Masinõpe

Närvivõrgud on osa suuremast distsipliinist, mida nimetatakse **masinõppeks**, mille eesmärk on kasutada andmeid arvutimudelite treenimiseks, et need suudaksid probleeme lahendada. Masinõpe moodustab suure osa tehisintellektist, kuid selles õppekavas me klassikalist masinõpet ei käsitle.

> Vaadake meie eraldi **[Masinõpe algajatele](http://github.com/microsoft/ml-for-beginners)** õppekava, et klassikalise masinõppe kohta rohkem teada saada.

Masinõppes eeldame, et meil on näidete andmestik **X**, ja neile vastavad väljundväärtused **Y**. Näited on sageli N-mõõtmelised vektorid, mis koosnevad **tunnustest**, ja väljundeid nimetatakse **siltideks**.

Käsitleme kahte kõige levinumat masinõppe probleemi:

* **Klassifitseerimine**, mille puhul tuleb sisendobjekt liigitada kahte või enamasse klassi.
* **Regressioon**, mille puhul tuleb iga sisendnäidise jaoks arvväärtus ennustada.

> Kui esitame sisendid ja väljundid tensoritena, on sisendandmestik M suurusega maatriks&times;N, kus M on näidiste arv ja N tunnuste arv. Väljundsildid Y moodustavad M suurusega vektori.

Selles õppekavas keskendume ainult närvivõrgumudelitele.

## Neuroni mudel

Bioloogiast teame, et meie aju koosneb närvirakkudest (neuronitest), millest igaühel on mitu „sisendit” (dendriiti) ja üks „väljund” (akson). Nii dendriidid kui ka aksonid juhivad elektrisignaale ning nendevahelistel ühendustel — mida nimetatakse sünapsiteks — võib olla erinev juhtivus, mida reguleerivad neurotransmitterid.

![Neuroni mudel](../../../../translated_images/et/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Neuroni mudel](../../../../translated_images/et/artneuron.1a5daa88d20ebe6f.webp)
----|----
Päris neuron *([Pilt](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) Vikipeediast)* | Tehisneuron *(Autori pilt)*

Seega sisaldab neuroni lihtsaim matemaatiline mudel mitut sisendit X<sub>1</sub>, ..., X<sub>N</sub> ja väljundit Y ning kaalude jada W<sub>1</sub>, ..., W<sub>N</sub>. Väljund arvutatakse järgmiselt:

<img src="../../../../translated_images/et/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

kus f on mingi mittelineaarne **aktivatsioonifunktsioon**.

> Varaseid neuronimudeleid kirjeldati klassikalises artiklis [Närvitegevuses sisalduvate ideede loogiline arvutus](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) mille kirjutasid 1943. aastal Warren McCullock ja Walter Pitts. Donald Hebb pakkus oma raamatus „[Käitumise korraldus: neuropsühholoogiline teooria](https://books.google.com/books?id=VNetYrB8EBoC)” välja viisi nende võrgustike treenimiseks.

## Selles jaotises

Selles jaotises õpime:
* [Pertseptron](03-Perceptron/README.md), üks varasemaid närvivõrgumudeleid kahe klassi klassifitseerimiseks
* [Mitmekihilised võrgud](04-OwnFramework/README.md) koos seotud märkmikuga [kuidas luua oma raamistik](04-OwnFramework/OwnFramework.ipynb)
* [Närvivõrkude raamistikud](05-Frameworks/README.md), koos nende märkmikega: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) ja [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Üleõppimine](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->