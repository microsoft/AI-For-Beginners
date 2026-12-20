# Segmentavimas

Anksčiau sužinojome apie objektų aptikimą, kuris leidžia nustatyti objektų vietą vaizde, nuspėjant jų *ribojimo langelius*. Tačiau kai kurioms užduotims reikia ne tik ribojimo langelių, bet ir tikslesnio objektų vietos nustatymo. Ši užduotis vadinama  **segmentavimu**.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentavimą galima laikyti **pikselių klasifikavimu**, tuo tarpu **kiekvienam** vaizdo pikseliui turime nuspėti jo klasę (*fonui* esant vienai iš klasių). Yra du pagrindiniai segmentavimo algoritmai:

* **Semantinis segmentavimas** nurodo tik pikselio klasę ir neskiria tos pačios klasės objektų vieno nuo kito
* **Egzempliorių segmentavimas** suskirsto klases į atskirus egzempliorius.

Pavyzdžiui, šios avys yra skirtingi objektai, tačiau atliekant semantinį segmentavimą visos avys priskiriamos vienai klasei.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/lt/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Vaizdas iš [šio tinklaraščio įrašo](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Segmentavimui galima naudoti įvairias neuroninių tinklų architektūras, tačiau jų struktūra vienoda. Tam tikra prasme ji panaši į anksčiau aptartą automatinį koduotoją, bet užuot atkūrę pradinį vaizdą, siekiame atkurti **kaukę**. Taigi segmentavimo tinklą sudaro šios dalys:

* **Koduotuvas** iš įvesties vaizdo išskiria požymius
* **Dekoduotuvas** paverčia šiuos požymius į **kaukės vaizdą**, kurio dydis ir kanalų skaičius atitinka pradinį vaizdą ir klasių skaičių.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/lt/segm.92442f2cb42ff4fa.webp" width="80%">

> Vaizdas iš [šio leidinio](https://arxiv.org/pdf/2001.05566.pdf)

Ypač verta paminėti segmentavimui naudojamą nuostolių funkciją. Naudojant klasikinius automatinius koduotojus, reikia išmatuoti dviejų vaizdų panašumą, todėl galima naudoti vidutinę kvadratinę paklaidą (MSE) tam. Segmentuojant kiekvienas tikslinės kaukės vaizdo pikselis žymi klasės numerį (užkoduotą vienu iš trečiosios dimensijos vienetinių vektorių), todėl reikia naudoti klasifikacijai skirtas nuostolių funkcijas – kryžminę entropiją, apskaičiuotą kaip visų pikselių vidurkį. Jei kaukė dvejetainė, naudojama **dvejetainės kryžminės entropijos nuostolių funkcija** (BCE) .

> ✅ Vienetiniais vektoriais galima užkoduoti klasės žymą vektoriumi, kurio ilgis lygus klasių skaičiui. Peržiūrėkite [šį straipsnį](https://datagy.io/sklearn-one-hot-encode/) apie šį metodą.

## Segmentavimas medicininiuose vaizduose

Šioje pamokoje praktiškai išbandysime segmentavimą: išmokysime tinklą atpažinti žmogaus nevi (dar vadinamus apgamais) medicininiuose vaizduose. Vaizdai paimti iš PH² dermoskopinių vaizdų duomenų bazės, aprašytos [2013 m. Mendonça ir bendraautorių straipsnyje](https://doi.org/10.1109/EMBC.2013.6610779). Ankstesnė archyvo nuoroda nebeveikia, o dabartinio patvirtinto atsisiuntimo ir jo sąlygų patikimumas nebuvo patikrintas. Prieš tęsdami peržiūrėkite duomenų rinkinio parengimo pastabą viename iš užrašinių. Šiame duomenų rinkinyje yra 200 trijų klasių vaizdų: įprastų apgamų, atipinių apgamų ir melanomos. Visuose vaizduose taip pat yra atitinkama **kaukė** kuria apibrėžiamos apgamo ribos.

> ✅ Šis metodas ypač tinka tokio tipo medicininiams vaizdams apdoroti, tačiau kokias kitas realaus pasaulio taikymo sritis galėtumėte įsivaizduoti?

<img alt="navi" src="../../../../../translated_images/lt/navi.2f20b727910110ea.webp"/>

> Vaizdas iš PH<sup>2</sup> duomenų bazės

Išmokysime modelį segmentuoti bet kokį apgamą ir atskirti jį nuo fono.

## ✍️ Pratimai: semantinis segmentavimas

Atverkite toliau pateiktus užrašinius, kad sužinotumėte daugiau apie skirtingas semantinio segmentavimo architektūras, išbandytumėte jas praktiškai ir pamatytumėte, kaip jos veikia.

* [Semantinis segmentavimas naudojant Pytorch](SemanticSegmentationPytorch.ipynb)
* [Semantinis segmentavimas naudojant TensorFlow](SemanticSegmentationTF.ipynb)

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Išvada

Segmentavimas – labai galingas vaizdų klasifikavimo metodas, leidžiantis pereiti nuo ribojimo langelių prie pikselių lygmens klasifikavimo. Šis metodas naudojamas, be kita ko, medicininiams vaizdams apdoroti.

## 🚀 Iššūkis

Kūno segmentavimas – viena iš įprastų užduočių, kurias galima atlikti su žmonių vaizdais. Kitos svarbios užduotys apima **skeleto aptikimą** ir **pozos aptikimą**. Išbandykite [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) biblioteką ir sužinokite, kaip galima panaudoti pozos aptikimą.

## Apžvalga ir savarankiškas mokymasis

Šis [Vikipedijos straipsnis](https://wikipedia.org/wiki/Image_segmentation) pateikia gerą įvairių šio metodo taikymo sričių apžvalgą. Savarankiškai sužinokite daugiau apie šios srities egzempliorių segmentavimą ir panoraminį segmentavimą.

## [Užduotis](lab/README.md)

Šiame laboratoriniame darbe išbandykite **žmogaus kūno segmentavimą** naudodami [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) iš Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->