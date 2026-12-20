# Generatyviniai priešiškieji tinklai

Ankstesniame skyriuje sužinojome apie **generatyvinius modelius**: modelius, galinčius generuoti naujus vaizdus, panašius į esančius mokymo duomenų rinkinyje. VAE buvo geras generatyvinio modelio pavyzdys.

## [Pasiruošimo pamokai testas](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Tačiau, jei su VAE bandysime sugeneruoti ką nors išties prasmingo, pavyzdžiui, tinkamos raiškos paveikslą, pamatysime, kad mokymas gerai nekonverguoja. Šiam atvejui turėtume aptarti kitą architektūrą, specialiai pritaikytą generatyviniams modeliams – **generatyviniai priešiškieji tinklai**, arba GAN.

Pagrindinė GAN idėja – turėti du neuroninius tinklus, kurie mokomi vienas prieš kitą:

<img src="../../../../../translated_images/lt/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Vaizdo autorius – [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Šiek tiek terminijos:
> * **Generatorius** yra tinklas, kuris gauna atsitiktinį vektorių ir pateikia vaizdą kaip rezultatą
> * **Diskriminatorius** yra tinklas, kuris gauna vaizdą ir turi nustatyti, ar tai tikras vaizdas (iš mokymo duomenų rinkinio), ar jį sugeneravo generatorius. Iš esmės tai vaizdų klasifikatorius.

### Diskriminatorius

Diskriminatoriaus architektūra nesiskiria nuo įprasto vaizdų klasifikavimo tinklo. Paprasčiausiu atveju tai gali būti visiškai sujungtas klasifikatorius, tačiau greičiausiai tai bus [konvoliucinis tinklas](../07-ConvNets/README.md).

> ✅ GAN, pagrįstas konvoliuciniais tinklais, vadinamas [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

CNN diskriminatorių sudaro šie sluoksniai: kelios konvoliucijos ir sutelkimo operacijos (mažėjant erdviniam dydžiui) ir vienas ar daugiau visiškai sujungtų sluoksnių „požymių vektoriui“ gauti bei galutinis dvejetainis klasifikatorius.

> ✅ „Sutelkimas“ šiame kontekste – tai vaizdo dydį mažinanti technika. „Sutelkimo sluoksniai sumažina duomenų matmenis, viename sluoksnyje esančių neuronų grupių išvestis sujungdami į vieną neuroną kitame sluoksnyje.“ – [šaltinis](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generatorius

Generatorius yra šiek tiek sudėtingesnis. Galite laikyti jį atvirkštiniu diskriminatoriumi. Pradedant nuo latentinio vektoriaus (vietoj požymių vektoriaus), jame yra visiškai sujungtas sluoksnis, kuris jį paverčia reikiamo dydžio/forma, po kurios eina dekonvoliucijos ir didinimas. Tai panašu į *dekoderio* dalį [autoenkoderio](../09-Autoencoders/README.md).

> ✅ Kadangi konvoliucijos sluoksnis įgyvendinamas kaip tiesinis filtras, slenkantis per vaizdą, dekonvoliucija iš esmės panaši į konvoliuciją ir gali būti įgyvendinta naudojant tą pačią sluoksnio logiką.

<img src="../../../../../translated_images/lt/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Vaizdo autorius – [Dmitry Soshnikov](http://soshnikov.com)

### GAN mokymas

GAN tinklai vadinami **priešiškais** nes tarp generatoriaus ir diskriminatoriaus nuolat vyksta konkurencija. Jos metu tobulėja ir generatorius, ir diskriminatorius, todėl tinklas išmoksta kurti vis geresnius vaizdus.

Mokymas vyksta dviem etapais:

* **Diskriminatoriaus mokymas**. Ši užduotis gana paprasta: generatoriumi sugeneruojame vaizdų paketą, pažymime juos 0, reiškiančiu netikrą vaizdą, ir paimame vaizdų paketą iš įvesties duomenų rinkinio (su žyma 1, reiškiančia tikrą vaizdą). Gauname tam tikrą *diskriminatoriaus nuostolį*, ir atliekame atgalinį sklidimą.
* **Generatoriaus mokymas**. Tai šiek tiek sudėtingiau, nes tiesiogiai nežinome, kokios išvesties tikimės iš generatoriaus. Paimame visą GAN tinklą, sudarytą iš generatoriaus ir po jo einančio diskriminatoriaus, pateikiame jam atsitiktinius vektorius ir tikimės gauti rezultatą 1 (atitinkantį tikrus vaizdus). Tada užfiksuojame diskriminatoriaus parametrus (nenorime, kad šiame etape jis būtų mokomas)ir atliekame atgalinį sklidimą.

Šio proceso metu nei generatoriaus, nei diskriminatoriaus nuostoliai reikšmingai nemažėja. Idealiu atveju jie turėtų svyruoti, rodydami, kad abu tinklai gerina savo veikimą.

## ✍️ Užduotys: GAN

* [GAN užrašinė su TensorFlow/Keras](GANTF.ipynb)
* [GAN užrašinė su PyTorch](GANPyTorch.ipynb)

### GAN mokymo problemos

Žinoma, kad GAN mokyti ypač sunku. Štai kelios problemos:

* **Režimų kolapsas**. Generatorius sukuria nedidelę įvairovę vaizdų, galinčių apgauti diskriminatorių, užuot perteikęs mokymo duomenų įvairovę.
* **Jautrumas hiperparametrams**. Dažnai galima pastebėti, kad GAN visiškai nekonverguoja, o staiga sumažinus mokymosi spartą jis ima konverguoti.
* Išlaikyti **pusiausvyrą** tarp generatoriaus ir diskriminatoriaus. Daugeliu atvejų diskriminatoriaus nuostolis gali gana greitai sumažėti iki nulio, todėl generatorius nebegali toliau mokytis. Norėdami to išvengti, galime nustatyti skirtingas generatoriaus ir diskriminatoriaus mokymosi spartas arba praleisti diskriminatoriaus mokymą, jei nuostolis jau per mažas.
* Mokymas **didelės raiškos vaizdais**. Kaip ir autoenkoderių atveju, ši problema kyla dėl to, kad rekonstruojant per daug konvoliucinio tinklo sluoksnių atsiranda artefaktų. Ši problema paprastai sprendžiama taikant vadinamąjį **progresyvų auginimą**, kai iš pradžių mokomi keli sluoksniai naudojant mažos raiškos vaizdus, o vėliau sluoksniai „atblokuojami“ arba pridedami. Kitas sprendimas – pridėti papildomų jungčių tarp sluoksnių ir vienu metu mokyti kelias raiškas. Daugiau informacijos rasite šiame straipsnyje: [Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) .

## Stiliaus perkėlimas

GAN yra puikus būdas kurti meninius vaizdus. Dar viena įdomi technika vadinama **stiliaus perkėlimu**, ir ji paima vieną **turinio vaizdą**, bei perpiešia jį kitu stiliumi, pritaikydama filtrus iš **stiliaus vaizdo**. 

Ji veikia taip:
* Pradedame nuo atsitiktinio triukšmo vaizdo (arba nuo turinio vaizdo, tačiau norint suprasti procesą lengviau pradėti nuo atsitiktinio triukšmo)
* Mūsų tikslas – sukurti vaizdą, kuris būtų panašus ir į turinio vaizdą, ir į stiliaus vaizdą. Tai nustatoma pagal dvi nuostolių funkcijas:
   - **Turinio nuostolis** apskaičiuojamas pagal požymius, kuriuos CNN išskiria iš esamo ir turinio vaizdų tam tikruose sluoksniuose
   - **Stiliaus nuostolis** sumaniu būdu apskaičiuojamas tarp esamo ir stiliaus vaizdų naudojant Gramo matricas (daugiau informacijos rasite [pavyzdinėje užrašinėje](StyleTransfer.ipynb))
* Kad vaizdas būtų glotnesnis ir pašalintume triukšmą, taip pat įvedame **variacijos nuostolį**, kuris apskaičiuoja vidutinį atstumą tarp gretimų pikselių
* Pagrindinis optimizavimo ciklas koreguoja esamą vaizdą taikydamas gradiento nusileidimą (arba kokį nors kitą optimizavimo algoritmą) kad sumažintų bendrą nuostolį, kuris yra svertinė visų trijų nuostolių suma. 

## ✍️ Pavyzdys: [Stiliaus perkėlimas](StyleTransfer.ipynb)

## Šiuolaikinė alternatyva: priglobti vaizdų modeliai

Šiandien daugelis vaizdų generatorių ir redaktorių kuriami naudojant difuzijos modelius, o ne GAN. Difuzijos modelis pradeda nuo atsitiktinio triukšmo ir palaipsniui jį pašalina, vadovaudamasis tekstine užklausa. Jei norite išbandyti tokio tipo priglobtą modelį, neprivalomoje [MAI vaizdų modelių laboratorijoje](../X1-MAIVision/README.md) parodoma, kaip generuoti ir redaguoti vaizdus. Tam reikia Azure paskyros, mokama už kiekvieną vaizdą, o 2026-12-11 tiesiogiai išbandytas vienas modelis. Tai nepakeičia šios pamokos: čia sužinosite, kaip generatorius ir diskriminatorius mokomi vienas prieš kitą.

## [Baigiamasis testas](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Išvada

Šioje pamokoje sužinojote apie GAN ir kaip juos mokyti. Taip pat sužinojote apie ypatingus iššūkius, su kuriais gali susidurti šio tipo neuroniniai tinklai, ir apie kelias strategijas, padedančias juos įveikti.

## 🚀 Iššūkis

Atlikite užduotis [stiliaus perkėlimo užrašinėje](StyleTransfer.ipynb) naudodami savo vaizdus.

## Apžvalga ir savarankiškas mokymasis

Daugiau informacijos apie GAN rasite šiuose šaltiniuose:

* Marco Pasini, [10 pamokų, kurias išmokau metus mokydamas GAN](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), *de facto* GAN architektūra, kurią verta apsvarstyti
* [Generatyvinio meno kūrimas naudojant GAN sistemoje Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Užduotis

Iš naujo peržiūrėkite vieną iš dviejų su šia pamoka susijusių užrašinių ir iš naujo išmokykite GAN naudodami savo vaizdus. Ką galite sukurti?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->