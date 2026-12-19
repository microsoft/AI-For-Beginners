# Generatyviniai tinklai

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Pasikartojantys neuroniniai tinklai (RNN) ir jų variantai su vartais, pavyzdžiui, ilgalaikės trumpalaikės atminties ląstelės (LSTM) ir vartais valdomi pasikartojantys vienetai (GRU) suteikė kalbos modeliavimo galimybę, nes jie gali išmokti žodžių tvarką ir numatyti kitą sekos žodį. Todėl RNN galime naudoti **generatyvinėms užduotims**, pavyzdžiui, įprastam teksto generavimui, mašininiam vertimui ir net vaizdų aprašymų kūrimui.

> ✅ Pagalvokite, kiek kartų jums pravertė generatyvinės užduotys, pavyzdžiui, teksto užbaigimas rašant. Pasidomėkite mėgstamomis programomis ir išsiaiškinkite, ar jose naudojami RNN.

Ankstesniame skyriuje aptartoje RNN architektūroje kiekvienas RNN vienetas kaip išvestį pateikdavo kitą paslėptąją būseną. Tačiau kiekvienam pasikartojančiam vienetui galime pridėti ir dar vieną išvestį, kuri leistų pateikti **seką** (tokio pat ilgio kaip pradinė seka). Be to, galime naudoti RNN vienetus, kurie negauna įvesties kiekviename žingsnyje, o gauna tik pradinį būsenos vektorių ir tada pateikia išvesčių seką.

Taip gauname skirtingas neuroninių tinklų architektūras, parodytas toliau pateiktame paveikslėlyje:

![Paveikslėlyje parodyti įprasti pasikartojančių neuroninių tinklų šablonai.](../../../../../translated_images/lt/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Paveikslėlis iš tinklaraščio įrašo [Nepaprastas pasikartojančių neuroninių tinklų veiksmingumas](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) autorius [Andrej Karpaty](http://karpathy.github.io/)

* **Vienas su vienu** tai tradicinis neuroninis tinklas su viena įvestimi ir viena išvestimi
* **Vienas su daugeliu** tai generatyvinė architektūra, kuri priima vieną įvesties reikšmę ir sugeneruoja išvesties reikšmių seką. Pavyzdžiui, jei norime išmokyti **vaizdų aprašymo** tinklą, kuris pateiktų tekstinį paveikslėlio aprašymą, galime pateikti paveikslėlį kaip įvestį, perduoti jį per CNN ir gauti jo paslėptąją būseną, o tada pasikartojančia grandine generuoti aprašą po vieną žodį
* **Daugelis su vienu** atitinka ankstesniame skyriuje aprašytas RNN architektūras, pavyzdžiui, teksto klasifikavimą
* **Daugelis su daugeliu**, arba **seka į seką** atitinka tokias užduotis kaip **mašininis vertimas**, kai pirmasis RNN surenka visą įvesties sekos informaciją į paslėptąją būseną, o kita RNN grandinė šią būseną paverčia išvesties seka.

Šiame skyriuje daugiausia dėmesio skirsime paprastiems generatyviniams modeliams, padedantiems generuoti tekstą. Kad būtų paprasčiau, naudosime simbolių lygmens tokenizavimą.

Mokysime šį RNN generuoti tekstą žingsnis po žingsnio. Kiekviename žingsnyje imsime simbolių seką, kurios ilgis yra `nchars`, ir prašysime tinklo kiekvienam įvesties simboliui sugeneruoti kitą išvesties simbolį:

![Paveikslėlyje parodytas RNN sugeneruotas žodžio „HELLO“ pavyzdys.](../../../../../translated_images/lt/rnn-generate.56c54afb52f9781d.webp)

Generuodami tekstą (išvadų metu), pradedame nuo tam tikro **pradinio raginimo**, kuris perduodamas per RNN ląsteles, kad būtų sugeneruota tarpinė būsena; tada iš šios būsenos pradedamas generavimas. Generuojame po vieną simbolį ir perduodame būseną bei sugeneruotą simbolį kitai RNN ląstelei, kad ji sugeneruotų kitą simbolį. Taip tęsiame, kol sugeneruojama pakankamai simbolių.

<img src="../../../../../translated_images/lt/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Paveikslėlio autorius

## ✍️ Pratimai: generatyviniai tinklai

Tęskite mokymąsi naudodami šiuos bloknotus:

* [Generatyviniai tinklai su PyTorch](GenerativePyTorch.ipynb)
* [Generatyviniai tinklai su TensorFlow](GenerativeTF.ipynb)

## Švelnusis teksto generavimas ir temperatūra

Kiekvienos RNN ląstelės išvestis yra simbolių tikimybių skirstinys. Jei sugeneruojamame tekste kitu simboliu visada pasirenkame didžiausią tikimybę turintį simbolį, tekstas dažnai ima kartotis tomis pačiomis simbolių sekomis, kaip šiame pavyzdyje:

```
today of the second the company and a second the company ...
```

Tačiau pažvelgus į kito simbolio tikimybių skirstinį gali paaiškėti, kad kelių didžiausių tikimybių skirtumas nėra didelis, pavyzdžiui, vieno simbolio tikimybė gali būti 0,2, kito – 0,19 ir t. t. Pavyzdžiui, renkant kitą sekos simbolį '*play*', kitu simboliu vienodai gerai galėtų būti tarpas arba **e** (kaip žodyje *player*).

Todėl ne visada „teisinga“ rinktis didžiausią tikimybę turintį simbolį, nes pasirinkus antrą pagal dydį tikimybę turintį simbolį vis tiek galima gauti prasmingą tekstą. Geriau **atsitiktinai parinkti** simbolius iš tinklo išvesties tikimybių skirstinio. Taip pat galime naudoti parametrą, vadinamą **temperatūra**, kuris išlygina tikimybių skirstinį, jei norime įvesti daugiau atsitiktinumo, arba padaro jį statesnį, jei norime dažniau rinktis didžiausią tikimybę turinčius simbolius.

Panagrinėkite, kaip šis švelnusis teksto generavimas įgyvendintas anksčiau pateiktose nuorodose esančiuose bloknotuose.

## Išvada

Nors pats teksto generavimas gali būti naudingas, didžiausi privalumai atsiranda generuojant tekstą RNN pagal pradinį požymių vektorių. Pavyzdžiui, teksto generavimas naudojamas mašininiam vertimui ((sekos į seką atveju būsenos vektorius iš *koduotuvo* naudojamas išversti arba *dekoduoti* išverstą pranešimą), arba sugeneruoti vaizdo tekstinį aprašą (tokiu atveju požymių vektorius būtų gaunamas iš CNN požymių ištraukiklio).

## 🚀 Iššūkis

Išklausykite keletą „Microsoft Learn“ pamokų šia tema

* Teksto generavimas su [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Apžvalga ir savarankiškas mokymasis

Štai keletas straipsnių, kurie praplės jūsų žinias

* Įvairūs teksto generavimo metodai naudojant Markovo grandinę, LSTM ir GPT-2: [tinklaraščio įrašas](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Teksto generavimo pavyzdys [Keras dokumentacijoje](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Užduotis](lab/README.md)

Matėme, kaip generuoti tekstą po vieną simbolį. Laboratoriniame darbe nagrinėsite žodžių lygmens teksto generavimą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->