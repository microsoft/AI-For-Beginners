# „Mountain Car“ mokymas ištrūkti

Laboratorinė užduotis iš [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Užduotis

Jūsų tikslas – išmokyti RL agentą valdyti [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) aplinkoje „Gymnasium“.

<img alt="Mountain Car" src="../../../../../../translated_images/lt/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Aplinka

„Mountain Car“ aplinkoje automobilis įstrigęs slėnyje. Tikslas – pasiekti vėliavą dešiniajame kalvos šlaite. Galimi veiksmai: greitėti į kairę, greitėti į dešinę arba negreitėti. Stebėjimai – padėtis ir greitis. Už kiekvieną žingsnį skiriamas −1 atlygis; epizodas baigiamas pasiekus tikslą arba nutraukiamas pasibaigus laiko limitui.

## Pradinis bloknotas

Laboratorinį darbą pradėkite atidarę [MountainCar.ipynb](MountainCar.ipynb)

## Ką daryti

Pritaikykite pamokos „CartPole“ kodą aplinkai „Mountain Car“. „Gymnasium“ visoms aplinkoms suteikia tą pačią sąsają, tačiau jūsų algoritmas vis tiek turi tikti kiekvienos aplinkos stebėjimams, veiksmams, atlygiams ir epizodo pabaigos sąlygoms. „Mountain Car“ turi du stebėjimus ((padėtį ir greitį)) ir tris veiksmus, o jos atlygiai skiriasi nuo „CartPole“ atlygių.

Baigę išbandykite išmokytą strategiją daugelyje atskirų epizodų ir palyginkite ją su bloknote pateikta atsitiktine pradine strategija. Užsirašykite pradines reikšmes ir nustatymus, kad kiti galėtų pakartoti jūsų bandymą.

## Išvada

„Gymnasium“ visoms aplinkoms suteikia tą pačią sąsają, todėl RL algoritmo išbandymas naujoje aplinkoje dažnai yra paprastas. Vis dėlto turite patikrinti, ar algoritmas tinka aplinkos stebėjimams, veiksmams ir atlygiams.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->