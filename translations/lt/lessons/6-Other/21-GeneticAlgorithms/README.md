# Genetiniai algoritmai

## [Pasiruošimo paskaitai testas](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetiniai algoritmai** (GA) grindžiami **evoliuciniu požiūriu** į dirbtinį intelektą, kai kandidatinių sprendinių populiacija evoliucionuoja ieškodama gero sprendinio. Genetiniai algoritmai negarantuoja optimalaus rezultato. Šį metodą 1975 m. pasiūlė [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Genetiniai algoritmai grindžiami šiomis idėjomis:

* Tinkamus problemos sprendinius galima užkoduoti kaip **genus**
* **Kryžminimas** leidžia sujungti du sprendinius ir gauti naują tinkamą sprendinį
* **Atranka** naudojama optimalesniems sprendiniams pasirinkti, taikant tam tikrą **tinkamumo funkciją**
* **Mutacijos** įvedamos siekiant išbalansuoti optimizavimą ir ištrūkti iš lokaliojo minimumo

Jei norite įgyvendinti genetinį algoritmą, jums reikės:

 * Rasti būdą, kaip užkoduoti mūsų problemos sprendinius naudojant **genus** g&in;&Gamma;
 * Genų aibėje &Gamma; turime apibrėžti **tinkamumo funkciją** fit: &Gamma;&rightarrow;**R**. Mažesnės funkcijos reikšmės atitinka geresnius sprendinius.
 * Apibrėžti **kryžminimo** mechanizmą, skirtą sujungti du genus ir gauti naują tinkamą sprendinį; kryžminimas: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Apibrėžti **mutacijos** mechanizmą; mutate: &Gamma;&rightarrow;&Gamma;.

Daugeliu atvejų kryžminimas ir mutacija yra gana paprasti algoritmai, kuriais genai apdorojami kaip skaitinės sekos arba bitų vektoriai.

Konkretus genetinio algoritmo įgyvendinimas gali skirtis priklausomai nuo atvejo, tačiau bendra jo struktūra yra tokia:

1. Pasirinkite pradinę populiaciją G&subset;&Gamma;
2. Atsitiktinai pasirinkite vieną iš šiame žingsnyje atliekamų operacijų: kryžminimą arba mutaciją
3. **Kryžminimas**:
  * Atsitiktinai pasirinkite du genus g<sub>1</sub>, g<sub>2</sub> &in; G
  * Apskaičiuokite kryžminimo rezultatą g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Jei fit(g)<fit(g<sub>1</sub>) arba fit(g)<fit(g<sub>2</sub>) – pakeiskite populiacijoje atitinkamą geną į g.
4. **Mutacija** – pasirinkite atsitiktinį geną g&in;G ir pakeiskite jį į mutate(g)
5. Kartokite nuo 2 žingsnio, kol gausime pakankamai mažą fit reikšmę arba bus pasiekta žingsnių skaičiaus riba.

## Tipinės užduotys

Genetiniais algoritmais paprastai sprendžiamos šios užduotys:

1. Tvarkaraščių optimizavimas
1. Optimalus pakavimas
1. Optimalus pjovimas
1. Išsamios paieškos spartinimas

## ✍️ Pratimai: genetiniai algoritmai

Tęskite mokymąsi šiuose užrašuose:

Eikite į [šiuos užrašus](Genetic.ipynb) ir pamatysite du genetinių algoritmų taikymo pavyzdžius:

1. Sąžiningas lobio padalijimas
1. Aštuonių karalienių problema

## Išvada

Genetiniai algoritmai naudojami daugeliui užduočių, įskaitant logistikos ir paieškos problemas, spręsti. Šią sritį įkvėpė tyrimai, sujungę psichologijos ir kompiuterių mokslo temas. 

## 🚀 Iššūkis

„Genetinius algoritmus paprasta įgyvendinti, tačiau sunku suprasti, kaip jie veikia.“ [šaltinis](https://wikipedia.org/wiki/Genetic_algorithm) Pasidomėkite ir raskite genetinio algoritmo įgyvendinimo pavyzdį, pavyzdžiui, sprendžiant Sudoku galvosūkį, ir paaiškinkite, kaip jis veikia, pateikdami eskizą arba schemą.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Apžvalga ir savarankiškas mokymasis

Žiūrėkite [šį puikų vaizdo įrašą](https://www.youtube.com/watch?v=qv6UVOQ0F44) apie tai, kaip kompiuteris gali išmokti žaisti Super Mario, naudojant genetiniais algoritmais apmokytus neuroninius tinklus. Daugiau apie tai, kaip kompiuteris mokosi žaisti tokius žaidimus, sužinosime [kitame skyriuje](../22-DeepRL/README.md).

## [Užduotis: Diofantinė lygtis](Diophantine.ipynb)

Jūsų tikslas – išspręsti vadinamąją **Diofantinę lygtį** – lygtį su sveikaisiais sprendiniais. Pavyzdžiui, panagrinėkite lygtį a+2b+3c+4d=30. Turite rasti šią lygtį tenkinančius sveikuosius sprendinius.

*Šią užduotį įkvėpė [šis įrašas](https://habr.com/post/128704/).*

Patarimai:

1. Sprendinių reikšmės gali priklausyti intervalui [0;30]
1. Kaip geną naudokite sprendinių reikšmių sąrašą

Naudokite [Diophantine.ipynb](Diophantine.ipynb) kaip atspirties tašką.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->