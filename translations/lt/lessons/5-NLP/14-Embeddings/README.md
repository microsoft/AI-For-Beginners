# Įterptiniai vektoriai

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Kai mokėme klasifikatorius, pagrįstus BoW arba TF/IDF, dirbome su didelės dimensijos žodžių krepšio vektoriais, kurių ilgis `vocab_size`, ir aiškiai konvertavome mažos dimensijos pozicinės reprezentacijos vektorius į retą vienetinį reprezentacijos kodavimą. Tačiau šis vienetinis kodavimas nėra efektyvus atminties naudojimo požiūriu. Be to, kiekvienas žodis laikomas nepriklausomu nuo kitų, t. y. vienetiniu kodavimu pateikti vektoriai neperteikia semantinio žodžių panašumo.

Idėja **įterpinio** — žodžius pateikti mažesnės dimensijos tankiaisiais vektoriais, kurie tam tikru būdu atspindi semantinę žodžio reikšmę. Vėliau aptarsime, kaip sukurti prasmingus žodžių įterpinius, o kol kas įterpinius laikykime būdu sumažinti žodžio vektoriaus dimensiją.

Taigi įterpinių sluoksnis priimtų žodį kaip įvestį ir pateiktų nurodyto dydžio išvesties vektorių `embedding_size`. Tam tikra prasme jis labai panašus į `Linear` sluoksnį, bet užuot priėmęs vienetiniu kodavimu pateiktą vektorių, jis gali priimti žodžio numerį kaip įvestį, todėl nereikia kurti didelių vienetiniu kodavimu pateiktų vektorių.

Naudodami įterpinių sluoksnį kaip pirmąjį klasifikatoriaus tinklo sluoksnį, galime pereiti nuo žodžių krepšio prie **įterpinių krepšio** modelio: pirmiausia kiekvieną teksto žodį paverčiame atitinkamu įterpiniu, tada apskaičiuojame tam tikrą agregavimo funkciją visiems šiems įterpiniams, pavyzdžiui, `sum`, `average` arba `max`.  

![Paveikslėlyje parodytas įterpiniais pagrįstas klasifikatorius penkiems sekos žodžiams.](../../../../../translated_images/lt/embedding-classifier-example.b77f021a7ee67eee.webp)

> Paveikslėlio autorius

## ✍️ Pratimai: įterpiniai

Tęskite mokymąsi naudodami šiuos bloknotus:
* [Įterpiniai su PyTorch](EmbeddingsPyTorch.ipynb)
* [Įterpiniai su TensorFlow](EmbeddingsTF.ipynb)

## Semantiniai įterpiniai: Word2Vec

Nors įterpinių sluoksnis išmoko susieti žodžius su vektorinėmis reprezentacijomis, ši reprezentacija nebūtinai turėjo daug semantinės prasmės. Būtų naudinga išmokti tokią vektorinę reprezentaciją, kurioje panašūs žodžiai arba sinonimai atitiktų vienas kitam artimus vektorius pagal tam tikrą vektorinį atstumą (pvz., Euklido atstumą).

Tam reikia iš anksto išmokyti įterpinių modelį, tam tikru būdu naudojant didelį tekstų rinkinį. Vienas iš semantinių įterpinių mokymo būdų vadinamas [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Jis pagrįstas dviem pagrindinėmis architektūromis, naudojamomis paskirstytajai žodžių reprezentacijai sukurti:

 - **Nepertraukiamas žodžių krepšys** (CBoW) — šioje architektūroje modelis mokomas nuspėti žodį pagal aplinkinį kontekstą. Turint n-gramą $(W_{-2},W_{-1},W_0,W_1,W_2)$, modelio tikslas yra nuspėti $W_0$ iš $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** apverčia CBoW užduotį: dabartinis žodis naudojamas nuspėti aplinkinio konteksto žodžius.

CBoW veikia greičiau, o Skip-gram yra lėtesnis, tačiau geriau reprezentuoja retai pasitaikančius žodžius.

![Paveikslėlyje parodyti CBoW ir Skip-gram algoritmai, paverčiantys žodžius vektoriais.](../../../../../translated_images/lt/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Paveikslėlis iš [šio straipsnio](https://arxiv.org/pdf/1301.3781.pdf)

Iš anksto išmokyti Word2Vec įterpiniai (taip pat kiti panašūs modeliai, pavyzdžiui, GloVe,) neuroniniuose tinkluose taip pat gali būti naudojami vietoj įterpinių sluoksnio. Tačiau reikia atsižvelgti į žodynus, nes iš anksto mokant Word2Vec naudotas žodynas/GloVe žodynas gali skirtis nuo mūsų tekstyno žodyno. Ankstesniuose bloknotuose rasite, kaip išspręsti šią problemą.

## Kontekstiniai įterpiniai

Vienas svarbus tradicinių iš anksto išmoktų įterpinių reprezentacijų, pavyzdžiui, Word2Vec, trūkumas – žodžio reikšmės parinkimo problema. Nors iš anksto išmokti įterpiniai gali perteikti tam tikrą žodžių reikšmę kontekste, visos galimos žodžio reikšmės užkoduojamos tame pačiame įterpinyje. Tai gali kelti problemų tolesniuose modeliuose, nes daugelio žodžių, pavyzdžiui, žodžio „play“, reikšmė priklauso nuo konteksto, kuriame jie vartojami.

Pavyzdžiui, žodis „play“ šiuose dviejuose sakiniuose turi visai skirtingas reikšmes:

- Nuėjau į **spektaklį** teatre.
- Johnas nori **žaisti** su savo draugais.

Aukščiau pateikti iš anksto išmokti įterpiniai abi šias žodžio „play“ reikšmes vaizduoja tuo pačiu įterpiniu. Norėdami įveikti šį trūkumą, turime kurti įterpinius, pagrįstus **kalbos modeliu**, , kuris išmokytas naudojant didelį tekstų rinkinį ir *žino* kaip žodžius galima jungti skirtinguose kontekstuose. Kontekstinių įterpinių aptarimas nepatenka į šios mokomosios medžiagos apimtį, tačiau prie jų grįšime vėliau kurse, nagrinėdami kalbos modelius.

## Išvados

Šioje pamokoje sužinojote, kaip kurti ir naudoti įterpinių sluoksnius TensorFlow ir PyTorch, kad geriau perteiktumėte semantines žodžių reikšmes.

## 🚀 Iššūkis

Word2Vec buvo naudojamas įdomioms užduotims, įskaitant dainų tekstų ir poezijos kūrimą. Peržiūrėkite [šį straipsnį](https://www.politetype.com/blog/word2vec-color-poems) , kuriame aprašoma, kaip autorius panaudojo Word2Vec poezijai kurti. Taip pat pažiūrėkite [šį Dan Shiffmann vaizdo įrašą](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) , kuriame pateikiamas kitoks šios technikos paaiškinimas. Tada pabandykite pritaikyti šias technikas savo tekstynui, galbūt gautam iš Kaggle.

## Papildoma užduotis: palyginkite įterpinius savo kompiuteryje

Jei norite greta paprasto žodžių krepšio išbandyti šiuolaikinį įterpinių modelį, atlikite papildomą [Įterpinių palyginimas naudojant vietinį modelį](../../X-Extras/X4-Embeddings/README.md) laboratorinį darbą. Jame jūsų kompiuteryje veikia nedidelis modelis su Foundry Local; nereikia paskyros ar rakto, o apie 495 MB duomenų atsisiunčiama tik jums sutikus. Nuo jo nepriklauso jokia kita kurso dalis.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Apžvalga ir savarankiškas mokymasis

Perskaitykite šį straipsnį apie Word2Vec: [Efektyvus žodžių reprezentacijų įvertinimas vektorinėje erdvėje](https://arxiv.org/pdf/1301.3781.pdf)

## [Užduotis: bloknotai](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->