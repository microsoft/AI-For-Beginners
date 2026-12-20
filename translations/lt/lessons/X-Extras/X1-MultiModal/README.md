# Daugiarūšiai tinklai

Sėkmingai pritaikius transformerių modelius NLP užduotims spręsti, panašios architektūros pradėtos taikyti kompiuterinėje regoje. Daugiarūšiai modeliai sujungia skirtingų rūšių duomenis, pavyzdžiui, vaizdus ir tekstą. Šioje pamokoje pristatomas CLIP, kuris susieja vaizdus su tekstu, o tada – generatoriai, kuriantys vaizdus pagal tekstą: DALL·E (nebeprieinamas modelis, paliktas kaip istorinis pavyzdys) ir jį pakeitę debesijos teksto į vaizdą modeliai.

## Kontrastinis kalbos ir vaizdo išankstinis mokymas (CLIP)

Pagrindinė CLIP idėja – palyginti tekstines užklausas su vaizdu ir nustatyti, kiek vaizdas atitinka užklausą.

![CLIP naudoja atskirus vaizdų ir teksto koduotuvus, kad palygintų susietas reprezentacijas](../../../../../translated_images/lt/clip-arch.b3dbf20b4e8ed8be.webp)

> *Paveikslėlis iš [OpenAI CLIP tinklaraščio įrašo](https://openai.com/index/clip/)*

Modelis mokomas naudojant internete rastus vaizdus ir jų antraštes. Kiekvienai partijai paimame N porų: (vaizdas, tekstas), ir paverčiame jas vektorinėmis reprezentacijomis I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Tada šios reprezentacijos susiejamos. Nuostolio funkcija apibrėžta taip, kad būtų maksimaliai padidintas kosinusinis panašumas tarp vektorių, atitinkančių vieną porą (pvz., I<sub>i</sub> ir T<sub>i</sub>), ir sumažintas kosinusinis panašumas tarp visų kitų porų. Todėl šis metodas vadinamas **kontrastiniu**.

CLIP modelį ir biblioteką galima rasti [OpenAI GitHub saugykloje](https://github.com/openai/CLIP). Metodas aprašytas [OpenAI CLIP tinklaraščio įraše](https://openai.com/index/clip/), o išsamiau – straipsnyje [Perkeliami vizualiniai modeliai, mokomi prižiūrint natūralia kalba](https://arxiv.org/pdf/2103.00020.pdf).

Iš anksto paruošę šį modelį, galime pateikti jam vaizdus ir tekstines užklausas, kad gautume panašumo balus. Pritaikius balams softmax, gaunamos santykinės pateiktų variantų reikšmės, o ne kalibruotos tikimybės, kad aprašymas yra teisingas. Balai ir prognozės priklauso nuo pasirinktų užklausų ir alternatyvų. CLIP galima naudoti kelioms užduotims:

**Vaizdų klasifikavimas**

Tarkime, reikia klasifikuoti vaizdus į, pavyzdžiui, kačių, šunų ir žmonių kategorijas. Tokiu atveju galime pateikti modeliui vaizdą ir kelias tekstines užklausas: "*katės nuotrauka*", "*šuns nuotrauka*", "*žmogaus nuotrauka*". Pasirinkite užklausą, kurios panašumo balas didžiausias, tačiau atminkite, kad teisingo aprašymo tarp pasirinkimų gali nebūti.

![Ta pati CLIP schema: kiekvienas vaizdas tinklelyje įvertinamas pagal kiekvieną tekstinę užklausą; klasifikuojant parenkamas didžiausias balas vieno vaizdo eilutėje](../../../../../translated_images/lt/clip-class.3af42ef0b2b19369.webp)

> *Paveikslėlis iš [OpenAI CLIP tinklaraščio įrašo](https://openai.com/index/clip/)*

**Tekstinė vaizdų paieška**

Galime atlikti ir atvirkštinį veiksmą. Jei turime vaizdų rinkinį, galime perduoti jį modeliui kartu su tekstine užklausa – taip gausime vaizdą, labiausiai atitinkantį pateiktą užklausą.

## ✍️ Pavyzdys: [CLIP naudojimas vaizdams klasifikuoti ir ieškoti](Clip.ipynb)

Atverkite [Clip.ipynb](Clip.ipynb) bloknotą, kad pamatytumėte CLIP veikimą.

## Vaizdų generavimas naudojant VQGAN+CLIP

CLIP taip pat galima naudoti **vaizdams generuoti** pagal tekstinę užklausą. Tam reikia **generatoriaus modelio** , galinčio generuoti vaizdus pagal įvesties vektorių. Vienas iš tokių modelių vadinamas [VQGAN](https://compvis.github.io/taming-transformers/) (vektorių kvantuojančiu GAN).

VQGAN metodas sujungia konvoliucinį vaizdų koduotuvą ir dekoderį su išmoktu **kodų sąrašu**, – pakartotinai naudojamų vaizdo dalių rinkiniu. Mokymo metu dekoderiui generuoti tikroviškas detales padeda **diskriminatorius, veikiantis su vaizdo fragmentais** . Diskriminatorius – tai tinklas, vertinantis, ar kiekvienas vaizdo fragmentas atrodo tikroviškas. Tuomet autoregresinis transformeris išmoksta prognozuoti kodų sąrašo įrašų sekas – taip naujus vaizdus generavo originalus darbas. Atskiras, CLIP valdomas optimizavimas gali naudoti dekoderį, neimdamas pavyzdžių iš šio transformerio.

Daugiau apie VQGAN sužinosite svetainėje [Taming Transformers](https://compvis.github.io/taming-transformers/) .

Nei VQGAN, nei įprastas GAN negarantuoja, kad kiekvienai įvesčiai bus sugeneruotas nuoseklus vaizdas. CLIP valdymas leidžia pakreipti generavimą tekstinio aprašymo link, bet negarantuoja, kad rezultatas jį atitiks.

![Generatorius sukuria vaizdą, kurį CLIP palygina su tekstine užklausa; palyginimas padeda optimizuoti](../../../../../translated_images/lt/vqgan.5027fe05051dfa31.webp)

Norėdami sugeneruoti tekstinę užklausą atitinkantį vaizdą, pradedame nuo atsitiktinio kodavimo vektoriaus, kuris perduodamas VQGAN ir paverčiamas vaizdu. Tada CLIP apskaičiuoja nuostolio funkciją, parodančią, kiek vaizdas atitinka tekstinę užklausą. Tikslas – sumažinti šį nuostolį, naudojant atgalinį sklidimą įvesties vektoriaus parametrams koreguoti.

Biblioteka, kurioje įgyvendintas VQGAN+CLIP, buvo [Pixray](https://github.com/pixray/pixray). Pagrindinė jos šaka nebuvo keičiama nuo 2022 m., todėl laikykite ją istoriniu pavyzdžiu, o ne įrankiu, nuo kurio reikėtų pradėti.

![Pixray sukurtas paveikslėlis](../../../../../translated_images/lt/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Pixray sukurtas paveikslėlis](../../../../../translated_images/lt/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Pixray sukurtas paveikslėlis](../../../../../translated_images/lt/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Paveikslėlis sugeneruotas pagal užklausą *iš arti nutapytas akvarelinis jauno literatūros mokytojo portretas su knyga* | Paveikslėlis sugeneruotas pagal užklausą *iš arti nutapytas aliejiniais dažais jaunos informatikos mokytojos portretas su kompiuteriu* | Paveikslėlis sugeneruotas pagal užklausą *iš arti nutapytas aliejiniais dažais pagyvenusio matematikos mokytojo portretas priešais lentą*

> Paveikslėliai iš rinkinio **Dirbtiniai mokytojai** kurį sudarė [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (nebeprieinamas) ir kas jį pakeitė

DALL·E buvo pirmoji plačiai žinoma OpenAI teksto į vaizdą modelių šeima. Ji yra **nebeprieinama**, todėl šiandien jos naudoti negalite. Vis dėlto verta apie ją žinoti kaip apie istoriją, nes abiejose versijose taikytos dvi skirtingos idėjos.

* **DALL·E 1** ([pranešimas apie išleidimą](https://openai.com/index/dall-e/)) buvo GPT-3 versija su 12 milijardų parametrų. Ji apdorodavo tekstą ir vaizdą kaip vieną žetonų seką, todėl galėdavo pratęsti tekstinę užklausą vaizdo žetonais.
* **DALL·E 2** ([pranešimas apie išleidimą](https://openai.com/index/dall-e-2/)) naudojo **sklaidos modelį** , valdomą CLIP vaizdų įterpiniais, o ne viena žetonų seka. Sklaidos modelis pradeda nuo atsitiktinio triukšmo ir jį palaipsniui šalina. Žr. [autorių tyrimo aprašą](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI [nebenaudojamų paslaugų puslapyje](https://developers.openai.com/api/docs/deprecations) (peržiūrėta 2026-12-11) nurodo `dall-e-2` ir `dall-e-3` , kurios išjungimo data – 2026 m. gegužės 12 d., bei kaip pakaitalą siūlo vaizdų generavimo vadovą. Microsoft Learn [modelių, kuriuos galima įsigyti tiesiogiai iš Azure, sąraše](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (peržiūrėta 2026-12-11) DALL·E modelių nebenurodo. Nepavyko patvirtinti, kada DALL·E 1 nebebuvo prieinamas.

### Šiandieniai teksto į vaizdą modeliai

Šiandien Microsoft Foundry teksto į vaizdą modeliai daugiausia priklauso dviem šeimoms: OpenAI **gpt-image** modeliams ir Microsoft **MAI-Image** modeliams. Pirmiau nurodytame Learn puslapyje išvardyti gpt-image modeliai, o pasirenkamoje [MAI vaizdų modelių laboratorijoje](../../4-ComputerVision/X1-MAIVision/README.md) naudojama MAI-Image API.

Kuo jie skiriasi nuo 2021 ir 2022 m. metodų? Sklaida, DALL·E 2 pagrindinė idėja, dabar yra įprastas vaizdų generatorių pagrindas, o Microsoft MAI-Image 2.7 apibūdina kaip sklaida pagrįstą modelį savo [modelio kortelėje](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (mūsų skaitytas PDF datuotas 2026 m. lapkričiu). Nepavyko rasti panašaus gpt-image modelių architektūros aprašo, todėl neteigiame, kokia ji. Lengviau patikrinti du praktinius skirtumus: dabartiniai modeliai taip pat gali **redaguoti** jūsų pateiktą vaizdą; be to, jais naudojatės kaip prieglobos paslauga su savo diegimu, o ne patys paleidžiate modelį.

Modelių pavadinimai ir datos greitai keičiasi, todėl ši lentelė tėra momentinė apžvalga, o ne rekomendacija. Prieš naudodami bet kurį modelį, patikrinkite [Foundry modelių naudojimo nutraukimo tvarkaraštį](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) .

**Vaizdų modeliai 2026 m. gruodžio mėn.** (Microsoft Learn, peržiūrėta 2026-12-11)

| Modelis | Būsena | Naudojimo nutraukimo data |
|---|---|---|
| gpt-image-1 | Peržiūros versija | 2026-10-28 (jau nebenaudojamas) |
| gpt-image-1-mini | Bendrasis prieinamumas | 2027-04-07 |
| gpt-image-1.5 | Bendrasis prieinamumas | 2027-06-16 |
| gpt-image-2 | Bendrasis prieinamumas | 2027-10-21 |
| gpt-image-2.5-flare | Bendrasis prieinamumas | 2027-09-09 |
| gpt-image-2.5-sunburst | Bendrasis prieinamumas | 2027-09-09 |
| MAI-Image-2.6 ir 2.6-Flash | naudojimo nutraukimo tvarkaraštyje – bendrasis prieinamumas, modelių puslapyje – peržiūros versija | 2027-05-01 |
| MAI-Image-2.7 ir 2.7-Flash | Peržiūros versija | nenurodytas |

OpenAI API datos gali skirtis nuo Azure datų. Pavyzdžiui, OpenAI nebenaudojamų paslaugų puslapyje nurodyta, kad `gpt-image-2` bus išjungtas 2027 m. vasario 10 d., t. y. anksčiau nei pirmiau nurodyta Azure data. Visada patikrinkite platformą, kurią naudosite. Taip pat nepavyko patvirtinti, ar visi modeliai prieinami naujiems naudotojams, ar reikia registruotis; Microsoft [ribotos prieigos puslapyje](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) nurodoma, kad registruotis reikia tik norint naudoti modelius, pažymėtus kaip ribotos prieigos.

### Teksto vertimas vaizdo įrašu

Modeliai taip pat gali generuoti trumpus vaizdo įrašus pagal tekstą. Geriausiai žinomas pavyzdys – OpenAI Sora. OpenAI [pagalbos straipsnyje](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (peržiūrėta 2026-12-11) nurodoma, kad Sora žiniatinklio ir programėlės versijos buvo nutrauktos 2026 m. balandžio 26 d., o Sora API – 2026 m. rugsėjo 24 d. Tame pačiame nebenaudojamų paslaugų puslapyje nurodyta, kad `sora-2` neturi tiesioginio pakaitalo. Tačiau tą pačią dieną Microsoft Learn modelių puslapyje vis dar buvo nurodyta, kad `sora-2` yra „peržiūros versija“, o Azure išjungimo datos nepavyko patikrinti. Kadangi šaltinių duomenys nesutampa, šioje pamokoje vaizdo įrašų modelių nenaudojame ir nerekomenduojame.

## 2023 m. sukurti paveikslėliai

Šie trys paveikslėliai sukurti 2023 m. birželį naudojant DALL·E 2, kuris dabar nebeprieinamas. Jie parodo, ką tuo metu galėjo vaizdų generatoriai; jei norite pakartoti eksperimentą, naudokite dabartinį modelį.

![Iš arti matomas akvarelinis jauno literatūros mokytojo, laikančio knygą, portretas](../../../../../translated_images/lt/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Iš arti matomas aliejiniais dažais nutapytas jaunos informatikos mokytojos su kompiuteriu portretas](../../../../../translated_images/lt/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Aliejiniais dažais nutapytas vyresnio matematikos mokytojo, stovinčio priešais lentą, portretas](../../../../../translated_images/lt/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
2023 m. birželis, DALL·E 2 (nebeprieinamas). Užklausa: *iš arti nutapytas akvarelinis jauno literatūros mokytojo portretas su knyga* | 2023 m. birželis, DALL·E 2 (nebeprieinamas). Užklausa: *iš arti nutapytas aliejiniais dažais jaunos informatikos mokytojos portretas su kompiuteriu* | 2023 m. birželis, DALL·E 2 (nebeprieinamas). Užklausa: *iš arti nutapytas aliejiniais dažais pagyvenusio matematikos mokytojo portretas priešais lentą*

Sugeneruotuose vaizduose gali atsispindėti mokymo duomenų šališkumas arba netiksliai pavaizduoti žmonės ir detalės. Įvertinkite, ar rezultatai tinkami numatytam naudojimui, informuokite žmones, kai vaizdas sukurtas dirbtiniu intelektu, ir nelaikykite sugeneruoto turinio įrodymu.

## Išbandykite debesijos teksto į vaizdą modelį

Jei norite generuoti ir redaguoti vaizdus naudodami dabartinį debesijos modelį, peržiūrėkite pasirenkamą [MAI vaizdų modelių laboratoriją](../../4-ComputerVision/X1-MAIVision/README.md). Jai reikia Azure paskyros, kiekvienas vaizdas kainuoja, o 2026-12-11 ji buvo išbandyta tiesiogiai naudojant vieną modelį.

## Šaltiniai

* VQGAN straipsnis: [Transformerių pritaikymas didelės raiškos vaizdams generuoti](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP straipsnis: [Perkeliami vizualiniai modeliai, mokomi prižiūrint natūralia kalba](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->