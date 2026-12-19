# Konvoliuciniai neuroniniai tinklai

Kaip jau matėme, neuroniniai tinklai gana gerai apdoroja vaizdus, o net vieno sluoksnio perceptronas geba pakankamai tiksliai atpažinti ranka rašytus skaitmenis iš MNIST duomenų rinkinio. Tačiau MNIST duomenų rinkinys yra labai specifinis: visi skaitmenys vaizduose yra centre, todėl užduotis tampa paprastesnė.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Realiame gyvenime norime atpažinti objektus vaizde, neatsižvelgdami į tikslią jų vietą. Kompiuterinė rega skiriasi nuo bendrojo klasifikavimo tuo, kad ieškodami konkretaus objekto vaizde, skenuojame jį ieškodami tam tikrų **dėsningumų** ir jų derinių. Pavyzdžiui, ieškodami katės, iš pradžių galime ieškoti horizontalių linijų, kurios gali sudaryti ūsus, o tam tikras ūsų derinys gali parodyti, kad tai iš tiesų katės vaizdas. Svarbi santykinė dėsningumų padėtis ir jų buvimas, o ne tiksli vieta vaizde.

Dėsningumams išgauti pasitelksime **konvoliucinių filtrų**. Kaip žinote, vaizdas vaizduojamas 2D matrica arba 3D tensoriumi su spalvų gyliu. Filtrą pritaikyti reiškia paimti palyginti mažą **filtro branduolio** matricą ir kiekvienam pradinio vaizdo pikseliui apskaičiuoti svertinį vidurkį su gretimais taškais. Tai galime įsivaizduoti kaip mažą langą, slenkantį per visą vaizdą ir apskaičiuojantį visų pikselių vidurkį pagal filtro branduolio matricos svorius.

![Vertikalių kraštų filtras](../../../../../translated_images/lt/filter-vert.b7148390ca0bc356.webp) | ![Horizontalių kraštų filtras](../../../../../translated_images/lt/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Dmitry Soshnikov sukurtas vaizdas

Pavyzdžiui, MNIST skaitmenims pritaikę 3 × 3 vertikalių ir horizontalių kraštų filtrus, galime išryškinti sritis ((pvz., dideles reikšmes)) kuriose pradiniame vaizde yra vertikalių ir horizontalių kraštų. Taigi šiais dviem filtrais galima „ieškoti“ kraštų. Panašiai galime sukurti skirtingus filtrus ir kitiems žemo lygio dėsningumams aptikti:

<img src="../../../../../translated_images/lt/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Vaizdas iš [Leung–Malik filtrų banko](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Tačiau filtrus, skirtus tam tikriems dėsningumams išgauti, galime ne tik sukurti rankiniu būdu, bet ir suprojektuoti tinklą taip, kad jis išmoktų šiuos dėsningumus automatiškai. Tai viena pagrindinių CNN idėjų.

## Pagrindinės CNN idėjos

CNN veikimas pagrįstas šiomis svarbiomis idėjomis:

* Konvoliuciniai filtrai gali išgauti dėsningumus
* Galime suprojektuoti tinklą taip, kad filtrai būtų išmokomi automatiškai
* Tą patį metodą galime taikyti dėsningumams aukšto lygio požymiuose, o ne tik pradiniame vaizde, aptikti. Taigi CNN požymius išskiria pagal hierarchiją – nuo žemo lygio pikselių derinių iki aukštesnio lygio vaizdo dalių derinių.

![Hierarchinis požymių išskyrimas](../../../../../translated_images/lt/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Vaizdas iš [Hislop-Lynch straipsnio](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), pagrįstas [jų tyrimu](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Pratimai: konvoliuciniai neuroniniai tinklai

Toliau nagrinėkime, kaip veikia konvoliuciniai neuroniniai tinklai ir kaip sukurti išmokstamus filtrus, atlikdami atitinkamų užrašinių užduotis:

* [Konvoliuciniai neuroniniai tinklai – PyTorch](ConvNetsPyTorch.ipynb)
* [Konvoliuciniai neuroniniai tinklai – TensorFlow](ConvNetsTF.ipynb)

## Piramidės architektūra

Dauguma vaizdams apdoroti naudojamų CNN atitinka vadinamąją piramidės architektūrą. Pirmasis konvoliucinis sluoksnis, taikomas pradiniams vaizdams, paprastai turi palyginti nedaug filtrų (8-16), atitinkančių skirtingus pikselių derinius, pavyzdžiui, horizontalias/ir vertikalias brūkšnių linijas. Kitame lygmenyje sumažiname tinklo erdvinį matmenį ir padidiname filtrų skaičių, kad būtų galima sudaryti daugiau paprastųjų požymių derinių. Su kiekvienu sluoksniu artėjant prie galutinio klasifikatoriaus, vaizdo erdviniai matmenys mažėja, o filtrų skaičius didėja.

Pavyzdžiui, panagrinėkime VGG-16 architektūrą – 2014 m. šis tinklas pasiekė 92,7 % tikslumą pagal 5 geriausių rezultatų rodiklį „ImageNet“ klasifikacijoje:

![„ImageNet“ sluoksniai](../../../../../translated_images/lt/vgg-16-arch1.d901a5583b3a51ba.webp)

![„ImageNet“ piramidė](../../../../../translated_images/lt/vgg-16-arch.64ff2137f50dd49f.webp)

> Vaizdas iš [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Žinomiausios CNN architektūros

[Toliau nagrinėkite žinomiausias CNN architektūras](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->