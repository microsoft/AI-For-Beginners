# Etiškas ir atsakingas DI

Jau beveik baigėte šį kursą. Tikiuosi, kad dabar aiškiai matote, jog DI pagrįstas įvairiais formaliais matematiniais metodais, leidžiančiais rasti duomenų sąsajas ir mokyti modelius atkartoti kai kuriuos žmogaus elgesio aspektus. Šiuo metu DI laikome itin galingu įrankiu, padedančiu iš duomenų išgauti dėsningumus ir pritaikyti juos naujoms problemoms spręsti.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Tačiau mokslinėje fantastikoje dažnai matome pasakojimų, kuriuose DI kelia pavojų žmonijai. Paprastai šiuose pasakojimuose vaizduojamas tam tikras DI maištas, kai DI nusprendžia pasipriešinti žmonėms. Tai suponuoja, kad DI turi tam tikrų emocijų arba gali priimti kūrėjams nenumatytus sprendimus.

Tikroji rizika yra kur kas kasdieniškesnė. Daugelis šiame kurse aptariamų modelių dėsningumų mokosi skaičiavimais, o kitos DI sistemos naudoja simbolines taisykles. Abiejų tipų sistemos gali padaryti žalos dėl netinkamo naudojimo, klaidų ar pasirinktų projektavimo sprendimų, net jei niekas neketina pakenkti.

## Atsakingo DI principai

Kad būtų išvengta atsitiktinio ar tyčinio netinkamo DI naudojimo, „Microsoft“ nurodo svarbius [atsakingo DI principus](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). Šeši principai:

* **Sąžiningumas**: DI sistemos turėtų sąžiningai elgtis su visais žmonėmis. Pagal ankstesnius įdarbinimo sprendimus išmokytas įdarbinimo modelis gali pakartoti ankstesnę diskriminaciją. Patikrinkite mokymo duomenis ir rezultatus, gautus skirtingoms žmonių grupėms, ir įtraukite žmones, kuriuos tai paveikia. Vien subalansavus duomenis sistema netampa sąžininga.
* **Patikimumas ir sauga**: DI sistemos turėtų veikti patikimai ir saugiai. Modeliai klysta ir gali veikti kitaip su duomenimis, kurie skiriasi nuo tų, su kuriais buvo išbandyti. Išbandykite modelį aplinkoje, kurioje jis bus naudojamas. Pagalvokite, kaip jis galėtų sugesti, ir įdiekite galimą žalą atitinkančias apsaugos priemones. Modelio įvertis ne visada reiškia tikrą tikimybę: modelis, nurodantis „90 % tikrumą“, gali būti teisus rečiau nei 90 % atvejų.
* **Privatumas ir saugumas**: DI sistemos turėtų būti saugios ir gerbti privatumą. Modelis gali įsiminti mokymo duomenų dalis ir vėliau jas atskleisti. Rinkite tik tuos jautrius duomenis, kurių reikia, kontroliuokite, kas gali juos pasiekti, ir įvertinkite rizikas per visą sistemos gyvavimo laikotarpį. Modelio mokymas naudojant duomenis nereiškia, kad tie duomenys tampa privatūs.
* **Įtrauktis**: DI sistemos turėtų suteikti galimybių visiems ir įtraukti visus žmones, nepaisant jų kilmės. Projektuodami ir bandydami sistemą įtraukite įvairių poreikių ir kilmės žmones, įskaitant žmones su negalia. Patikrinkite, ar sistema prieinama ir gerai veikia grupėms, kurios duomenyse pasitaiko retai.
* **Skaidrumas**: DI sistemos turėtų būti suprantamos. Informuokite žmones, kada naudojamas DI, kokiu tikslu ir kokie jo apribojimai. Interpretuojamas modelis yra toks, kurio sprendimus žmonės gali paaiškinti. Tai naudinga, bet savaime neįrodo, kad sistema yra saugi ar sąžininga.
* **Atskaitomybė**: Už DI sistemas turėtų būti atsakingi žmonės. Nuspręskite, kurie žmonės ir organizacijos atsako už sprendimus, stebėseną ir problemų sprendimą. Žmogaus priežiūra veiksminga tik tada, kai šie žmonės turi įgaliojimus ginčyti ar taisyti rezultatą. Vien įtraukti žmogų į darbo procesą nepakanka.

## Atsakingo DI įrankiai

„Microsoft“ sukūrė [atsakingo DI įrankių rinkinį](https://github.com/microsoft/responsible-ai-toolbox) , kuriame yra šie įrankiai:

* Interpretavimo skydelis (InterpretML)
* Sąžiningumo skydelis (FairLearn)
* Klaidų analizės skydelis
* Atsakingo DI skydelis, kuriame yra

   - EconML – priežastinės analizės įrankis, skirtas klausimams „kas būtų, jeigu“
   - DiCE – kontrafaktinės analizės įrankis, leidžiantis pamatyti, kurias ypatybes reikia pakeisti, kad pasikeistų modelio sprendimas

Daugiau informacijos apie DI etiką rasite [šioje pamokoje](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) iš mašininio mokymosi mokymo programos, kurioje pateikiamos užduotys.

## Apžvalga ir savarankiškas mokymasis

Atlikite šį [mokymosi modulį](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) ir sužinokite daugiau apie atsakingą DI.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->