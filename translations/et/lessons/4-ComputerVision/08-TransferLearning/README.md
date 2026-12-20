# Eeltreenitud võrgud ja ülekandeõpe

CNN-ide treenimine võib võtta palju aega ning selleks on vaja palju andmeid. Suur osa sellest ajast kulub aga parimate madala taseme filtrite õppimisele, mida võrk saab kasutada piltidelt mustrite eraldamiseks. Tekib loomulik küsimus: kas saame kasutada ühel andmestikul treenitud närvivõrku ja kohandada selle teistsuguste piltide klassifitseerimiseks, ilma et peaksime kogu treeningprotsessi uuesti läbima?

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Seda lähenemist nimetatakse **ülekandeõppeks**, , sest kanname osa teadmistest ühest närvivõrgu mudelist teise. Ülekandeõppes alustame tavaliselt eeltreenitud mudeliga, mida on treenitud mõnel suurel pildiandmestikul, näiteks **ImageNet**. Need mudelid suudavad juba hästi eraldada üldistest piltidest erinevaid tunnuseid ning paljudel juhtudel annab hea tulemuse lihtsalt nende eraldatud tunnuste põhjal klassifikaatori ehitamine.

> ✅ Ülekandeõpe on termin, mida kasutatakse ka teistes akadeemilistes valdkondades, näiteks hariduses. See tähistab protsessi, mille käigus võetakse teadmisi ühest valdkonnast ja rakendatakse neid teises.

## Eeltreenitud mudelid tunnuste eraldajatena

Eelmises jaotises käsitletud konvolutsioonvõrgud koosnesid mitmest kihist, millest igaüks peaks pildilt eraldama teatud tunnuseid, alustades madala taseme pikslikombinatsioonidest, (näiteks horisontaalseid/vertikaalseid jooni või pintslitõmbeid), kuni kõrgema taseme tunnuste kombinatsioonideni, mis vastavad näiteks silmale või leegile. Kui treenime CNN-i piisavalt suurel üldiste ja mitmekesiste piltide andmestikul, peaks võrk õppima neid ühiseid tunnuseid eraldama.

Nii Keras kui ka PyTorch sisaldavad funktsioone, millega saab hõlpsasti laadida mõnede levinud arhitektuuride eeltreenitud närvivõrgu kaale; enamik neist on treenitud ImageNeti piltidel. Kõige sagedamini kasutatuid kirjeldatakse [CNN-i arhitektuuride](../07-ConvNets/CNN_Architectures.md) lehel eelmises õppetunnis. Eelkõige võiksite kaaluda järgmiste kasutamist:

* **VGG-16/VGG-19** on suhteliselt lihtsad mudelid, mis annavad siiski hea täpsuse, seega sobivad need hästi esimeseks katseks näha, kuidas ülekandeõpe toimib. Need on aga suured (VGG-16 kaalud on umbes 500 MB), seega saavutate päris projektides sageli uuemate mudelitega, näiteks ResNetiga, sama suuruse juures parema täpsuse.
* **ResNet** on mudeliperekond, mille pakkus 2015. aastal välja Microsoft Research. Neis on rohkem kihte kui VGG-s, kuid need on tavaliselt täpsemad ja vajavad vähem parameetreid.
* **MobileNet** on väiksema suurusega mudeliperekond, mis sobib mobiilseadmetele. Kasutage neid, kui ressursse napib ja võite veidi täpsuses järele anda.

Siin on näide VGG-16 võrgu kassi pildilt eraldatud tunnustest:

![VGG-16 eraldatud tunnused](../../../../../translated_images/et/features.6291f9c7ba3a0b95.webp)

## Kasside ja koerte andmestik

Selles näites kasutame andmestikku [Kassid ja koerad](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), mis on väga sarnane päriselulise piltide klassifitseerimise olukorraga.

## ✍️ Harjutus: ülekandeõpe

Vaatame ülekandeõpet praktikas vastavates märkmikes:

* [Ülekandeõpe – PyTorch](TransferLearningPyTorch.ipynb)
* [Ülekandeõpe – TensorFlow](TransferLearningTF.ipynb)

## Vastandliku kassi visualiseerimine

Eeltreenitud närvivõrk sisaldab oma *ajus*, erinevaid mustreid, sealhulgas arusaamu **ideaalsest kassist** (samuti ideaalsest koerast, sebrast jne.). Oleks huvitav kuidagi **seda pilti visualiseerida**. See pole aga lihtne, sest mustrid on jaotunud üle kogu võrgu kaalude ning paiknevad ka hierarhilises struktuuris.

Üks võimalus on alustada juhuslikust pildist ja seejärel kasutada **gradientlaskumise optimeerimise** meetodit pildi muutmiseks nii, et võrk hakkaks arvama, et see kujutab kassi. 

![Pildi optimeerimise tsükkel](../../../../../translated_images/et/ideal-cat-loop.999fbb8ff306e044.webp)

Kui me seda aga teeme, saame midagi väga sarnast juhusliku müraga. Põhjus on selles, et *võrgu sisendpildi kassina nägema panemiseks on palju võimalusi*, , sealhulgas selliseid, mis pole visuaalselt mõttekad. Kuigi need pildid sisaldavad palju kassile tüüpilisi mustreid, ei piira miski neid nii, et need oleksid visuaalselt selgelt äratuntavad.

Tulemuse parandamiseks võime lisada kadufunktsiooni veel ühe liikme, mida nimetatakse **variatsioonikaoks**. See on mõõdik, mis näitab, kui sarnased on pildi kõrvutised pikslid. Variatsioonikao minimeerimine muudab pildi sujuvamaks ja eemaldab müra, tuues nii esile visuaalselt köitvamad mustrid. Siin on näide sellistest „ideaalsetest” piltidest, mis klassifitseeritakse suure tõenäosusega kassiks ja sebraks:

![Ideaalne kass](../../../../../translated_images/et/ideal-cat.203dd4597643d6b0.webp) | ![Ideaalne sebra](../../../../../translated_images/et/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Ideaalne kass* | *Ideaalne sebra*

Sarnast lähenemist saab kasutada niinimetatud **adversariaalsete rünnete** tegemiseks närvivõrgu vastu. Oletame, et tahame närvivõrku petta ja panna koera kassi moodi paistma. Kui võtame koera pildi, mille võrk tunneb ära koerana, saame seda gradientlaskumise optimeerimise abil veidi muuta, kuni võrk hakkab seda kassiks klassifitseerima:

![Koera pilt](../../../../../translated_images/et/original-dog.8f68a67d2fe0911f.webp) | ![Pilt koerast, mis on klassifitseeritud kassiks](../../../../../translated_images/et/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Koera algne pilt* | *Pilt koerast, mis on klassifitseeritud kassiks*

Eespool toodud tulemuste taastootmiseks vaadake järgmise märkmiku koodi:

* [Ideaalne ja vastandlik kass – TensorFlow](AdversarialCat_TF.ipynb)
## Kokkuvõte

Ülekandeõppe abil saate kiiresti kokku panna klassifikaatori kohandatud objektide klassifitseerimise ülesande jaoks ning saavutada suure täpsuse. Näete, et keerukamad ülesanded, mida nüüd lahendame, nõuavad suuremat arvutusvõimsust ja neid ei saa protsessoril hõlpsasti lahendada. Järgmises üksuses proovime kasutada kergemat teostust, et treenida sama mudelit väiksemate arvutusressurssidega, saavutades vaid veidi väiksema täpsuse.

## 🚀 Väljakutse

Kaasnevate märkmike allosas on märkused selle kohta, kuidas teadmiste ülekanne toimib kõige paremini mõnevõrra sarnaste treeningandmetega (uut tüüpi loom, võib-olla). Katsetage täiesti uut tüüpi piltidega, et näha, kui hästi või halvasti teie ülekandeteadmiste mudelid toimivad.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Kordamine ja iseseisev õpe

Lugege läbi [TrainingTricks.md](TrainingTricks.md) , et süvendada teadmisi mõnest muust mudelite treenimise viisist.

## [Ülesanne](lab/README.md)

Selles praktikumis kasutame päriselulist [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) lemmikloomade andmestikku, kus on 37 kassi- ja koeratõugu, ning ehitame ülekandeõppel põhineva klassifikaatori.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->