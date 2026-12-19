# Teksto vaizdavimas kaip tenzorių

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Teksto klasifikavimas

Visą pirmąją šio skyriaus dalį daugiausia dėmesio skirsime **teksto klasifikavimo** užduočiai. Naudosime [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) duomenų rinkinį, kuriame yra tokių naujienų straipsnių:

* Kategorija: mokslas/technologijos
* Pavadinimas: Kentukio įmonė laimėjo stipendiją peptidų tyrimams (AP)
* Tekstas: AP – chemijos tyrėjo Luisvilio universitete įkurta įmonė laimėjo stipendiją, kad sukurtų...

Mūsų tikslas – pagal tekstą priskirti naujienų straipsnį vienai iš kategorijų.

## Teksto vaizdavimas

Jei norime spręsti natūraliosios kalbos apdorojimo (NLP) užduotis naudodami neuroninius tinklus, turime rasti būdą tekstui pavaizduoti kaip tenzorius. Kompiuteriai tekstinius simbolius jau vaizduoja kaip skaičius, kurie pagal tokias koduotes kaip ASCII ar UTF-8 susiejami su ekrane rodomais šriftais.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/lt/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Paveikslėlio šaltinis](https://www.seobility.net/en/wiki/ASCII)

Mes, žmonės, suprantame, ką kiekviena raidė **reiškia**, ir kaip visi simboliai susijungia į sakinio žodžius. Tačiau patys kompiuteriai tokio supratimo neturi, todėl neuroninis tinklas turi išmokti reikšmes mokymo metu.

Todėl tekstui vaizduoti galime naudoti skirtingus metodus:

* **Simbolių lygmens vaizdavimas**, kai tekstą vaizduojame kiekvieną simbolį laikydami skaičiumi. Tarkime, kad mūsų teksto korpuse yra *C* skirtingų simbolių; žodis *Hello* būtų vaizduojamas 5 ×*C* tenzoriu. Kiekviena raidė atitiktų tenzoriaus stulpelį, užkoduotą vienetiniu kodavimu.
* **Žodžių lygmens vaizdavimas**, kai sudarome **žodyną** iš visų teksto žodžių, o tada vaizduojame žodžius naudodami vienetinį kodavimą. Šis metodas tam tikra prasme geresnis, nes atskiros raidės pačios savaime neturi daug reikšmės, todėl naudojant aukštesnio lygio semantines sąvokas – žodžius – supaprastinama neuroninio tinklo užduotis. Tačiau dėl didelio žodyno dydžio tenka dirbti su didelės dimensijos retaisiais tenzoriais.

Nepriklausomai nuo pasirinkto vaizdavimo būdo, pirmiausia tekstą reikia paversti **žetonų seka,**, kurioje kiekvienas žetonas yra simbolis, žodis arba kartais net žodžio dalis. Tada žetoną paverčiame skaičiumi, paprastai naudodami **žodyną,**, ir šį skaičių galima pateikti neuroniniam tinklui naudojant vienetinį kodavimą.

## N-gramos

Natūraliojoje kalboje tikslią žodžių reikšmę galima nustatyti tik atsižvelgiant į kontekstą. Pavyzdžiui, reikšmės *neuroninis tinklas* ir *žvejybos tinklas* visiškai skiriasi. Vienas iš būdų į tai atsižvelgti – kurti modelį pagal žodžių poras ir laikyti jas atskirais žodyno žetonais. Taip sakinys *Man patinka eiti žvejoti* bus vaizduojamas tokia žetonų seka: *Man patinka*, *patinka eiti*, *eiti žvejoti*, *žvejoti*. Šio metodo problema ta, kad žodyno dydis labai išauga, o tokie junginiai kaip *eiti žvejoti* ir *eiti apsipirkti* žymimi skirtingais žetonais, kurie neturi jokio semantinio panašumo, nors veiksmažodis tas pats.  

Kai kuriais atvejais galima naudoti ir trigramas – trijų žodžių junginius. Todėl šis metodas dažnai vadinamas **n-gramomis**. Be to, prasminga naudoti n-gramas ir simbolių lygmens vaizdavimui; tokiu atveju n-gramos apytiksliai atitiks skiemenis.

## Žodžių maišas ir TF/IDF

Sprendžiant tokias užduotis kaip teksto klasifikavimas, tekstą reikia gebėti pavaizduoti vienu fiksuoto dydžio vektoriumi, kurį naudosime kaip įvestį galutiniam tankiajam klasifikatoriui. Vienas paprasčiausių būdų tai padaryti – sujungti atskirų žodžių vaizdinius, pavyzdžiui, juos sudedant. Sudėję kiekvieno žodžio vienetinius kodus, gausime dažnių vektorių, rodantį, kiek kartų kiekvienas žodis pasitaiko tekste. Toks teksto vaizdavimas vadinamas **žodžių maišu** (BoW).

<img src="../../../../../translated_images/lt/bow.3811869cff59368d.webp" width="90%"/>

> Paveikslėlio autorius

BoW iš esmės parodo, kurie žodžiai ir kokiu dažniu pasitaiko tekste, o tai iš tiesų gali gerai parodyti, apie ką tekstas. Pavyzdžiui, politiniame naujienų straipsnyje greičiausiai bus tokių žodžių kaip *prezidentas* ir *šalis*, o moksliniame straipsnyje gali būti, pavyzdžiui, *greitintuvas*, *atrastas*, ir kt. Taigi žodžių dažniai daugeliu atvejų gali būti geras teksto turinio rodiklis.

BoW problema ta, kad kai kurie dažni žodžiai, tokie kaip *ir*, *yra*, ir kt., pasitaiko daugumoje tekstų ir jų dažnis yra didžiausias, todėl jie užgožia iš tiesų svarbius žodžius. Šių žodžių svarbą galime sumažinti atsižvelgdami į tai, kaip dažnai jie pasitaiko visame dokumentų rinkinyje. Tai pagrindinė TF/IDF metodo idėja; jis išsamiau aptariamas prie šios pamokos pridėtuose užrašų sąsiuviniuose.

Tačiau nė vienas iš šių metodų negali visapusiškai atsižvelgti į **semantiką** teksto. Tam reikia galingesnių neuroninių tinklų modelių, kuriuos aptarsime vėliau šiame skyriuje.

## ✍️ Pratimai: Teksto vaizdavimas

Tęskite mokymąsi naudodami šiuos užrašų sąsiuvinius:

* [Teksto vaizdavimas naudojant PyTorch](TextRepresentationPyTorch.ipynb)
* [Teksto vaizdavimas naudojant TensorFlow](TextRepresentationTF.ipynb)

## Išvada

Iki šiol nagrinėjome metodus, galinčius suteikti skirtingiems žodžiams dažnio svorį. Tačiau jie negali atvaizduoti reikšmės ar tvarkos. Kaip 1935 m. pasakė garsus kalbininkas J. R. Firthas: „Visa žodžio reikšmė visada priklauso nuo konteksto, todėl jokio reikšmės tyrimo atskirai nuo konteksto negalima laikyti rimtu.“ Vėliau kurse sužinosime, kaip naudojant kalbos modeliavimą iš teksto išgauti kontekstinę informaciją.

## 🚀 Iššūkis

Išbandykite kitas užduotis, kuriose naudojami žodžių maišas ir skirtingi duomenų modeliai. Įkvėpimo galite semtis iš šio [Kaggle konkurso](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Apžvalga ir savarankiškas mokymasis

Praktikuokite teksto įterpinių ir žodžių maišo metodus naudodami [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Užduotis: užrašų sąsiuviniai](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->