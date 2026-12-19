# Daugiagentės sistemos

Vienas iš galimų būdų pasiekti intelektą yra vadinamasis **emergentinis** (arba **sinerginis**) metodas, pagrįstas tuo, kad daugelio palyginti paprastų agentų bendras elgesys gali lemti sudėtingesnį bendrą (arba intelektualų) visos sistemos elgesį. Teoriškai tai grindžiama [kolektyvinio intelekto](https://en.wikipedia.org/wiki/Collective_intelligence), [emergentizmo](https://en.wikipedia.org/wiki/Emergentism) ir [evoliucinės kibernetikos](https://en.wikipedia.org/wiki/Global_brain)principais, teigiančiais, kad tinkamai sujungtos žemesnio lygio sistemos suteikia aukštesnio lygio sistemoms tam tikrą papildomą vertę (vadinamuoju *metasistemos perėjimo principu*).

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Daugiagenčių sistemų **daugiagenčių sistemų** kryptis dirbtinio intelekto srityje susiformavo XX a. dešimtajame dešimtmetyje, reaguojant į interneto ir paskirstytųjų sistemų plėtrą. Viename iš klasikinių dirbtinio intelekto vadovėlių [Dirbtinis intelektas: šiuolaikinis požiūris](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach)klasikinis dirbtinis intelektas nagrinėjamas daugiagenčių sistemų požiūriu.

Daugiagenčių sistemų požiūrio pagrindas yra **agentas** – esybė, gyvenanti tam tikroje **aplinkoje**, kurią ji gali suvokti ir kurią gali veikti. Tai labai platus apibrėžimas, todėl agentai gali būti įvairių tipų ir klasifikuojami pagal daugelį požymių:

* Pagal gebėjimą samprotauti:
   - **Reaktyvieji** agentai paprastai pasižymi paprastu užklausos ir atsako tipo elgesiu
   - **Deliberatyvieji** agentai naudoja tam tikrą loginį samprotavimą ir/arba planavimo gebėjimus
* Pagal vietą, kurioje vykdomas agento kodas:
   - **Statiniai** agentai veikia tam skirtame tinklo mazge
   - **Mobilieji** agentai gali perkelti savo kodą iš vieno tinklo mazgo į kitą
* Pagal elgesį:
   - **Pasyvieji agentai** neturi konkrečių tikslų. Jie gali reaguoti į išorinius dirgiklius, bet patys nepradeda jokių veiksmų. 
   - **Aktyvieji agentai** turi tikslų, kurių siekia
   - **Kognityvieji agentai** naudoja sudėtingą planavimą ir samprotavimą

Šiais laikais daugiagentės sistemos naudojamos įvairiose srityse:

* Žaidimuose daugelis nežaidėjo valdomų veikėjų naudoja tam tikrą dirbtinį intelektą ir gali būti laikomi intelektiniais agentais
* Vaizdo įrašų gamyboje sudėtingos 3D scenos su miniomis paprastai kuriamos naudojant daugiagentį modeliavimą
* Sistemų modeliavime daugiagenčių sistemų metodas naudojamas sudėtingų modelių elgesiui imituoti. Pavyzdžiui, šis metodas sėkmingai taikytas prognozuojant COVID-19 ligos plitimą visame pasaulyje. Panašiai galima modeliuoti eismą mieste ir stebėti, kaip jis reaguoja į eismo taisyklių pakeitimus.
* Sudėtingose automatizavimo sistemose kiekvienas įrenginys gali veikti kaip nepriklausomas agentas, todėl visa sistema yra mažiau monolitinė ir patikimesnė.

Išsamiai daugiagenčių sistemų nenagrinėsime, tačiau aptarsime vieną **daugiagentio modeliavimo**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) yra daugiagentio modeliavimo aplinka, pagrįsta modifikuota [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) programavimo kalbos versija. Ši kalba buvo sukurta programavimo sąvokoms vaikams mokyti. Ji leidžia valdyti agentą, vadinamą **vėžliuku**, kuris gali judėti ir palikti pėdsaką. Taip galima kurti sudėtingas geometrines figūras – tai labai vaizdus būdas suprasti agento elgesį.

NetLogo aplinkoje galime sukurti daug vėžliukų naudodami `create-turtles` komandą. Tada galime nurodyti visiems vėžliukams atlikti tam tikrus veiksmus (toliau pateiktame pavyzdyje kiekvienas vėžliukas pajuda 10 žingsnių į priekį):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Žinoma, neįdomu, kai visi vėžliukai daro tą patį, todėl galime sukurti `ask` vėžliukų grupes, pavyzdžiui, esančias netoli tam tikro taško. Taip pat galime sukurti skirtingų *veislių* vėžliukų naudodami `breed [cats cat]` komandą. Čia `cat` nurodomas veislės pavadinimas; turime pateikti ir vienaskaitos, ir daugiskaitos formą, nes skirtingose komandose aiškumo dėlei naudojamos skirtingos formos.

> ✅ Pačios NetLogo kalbos nesimokysime – jei norite sužinoti daugiau, apsilankykite puikiame šaltinyje [interaktyvusis NetLogo žodynas pradedantiesiems](https://ccl.northwestern.edu/netlogo/bind/) .

Galite [atsisiųsti](https://ccl.northwestern.edu/netlogo/download.shtml) ir įdiegti NetLogo, kad galėtumėte ją išbandyti.

### Modelių biblioteka

Puiku tai, kad NetLogo yra veikiančių modelių biblioteka, kuriuos galite išbandyti. Pasirinkite **File &rightarrow; Models Library**, ir galėsite rinktis iš daugybės modelių kategorijų.

<img alt="NetLogo Models Library" src="../../../../../translated_images/lt/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Dmitry Soshnikov modelių bibliotekos ekrano kopija

Galite atverti vieną iš modelių, pavyzdžiui, **Biologija &rightarrow; Būriais skrendantys paukščiai**.

### Pagrindiniai principai

Atvėrę modelį pateksite į pagrindinį NetLogo ekraną. Štai pavyzdinis modelis, aprašantis vilkų ir avių populiaciją, kai ištekliai yra riboti (žolė).

![Pagrindinis NetLogo ekranas](../../../../../translated_images/lt/NetLogo-Main.32653711ec1a01b3.webp)

> Ekrano kopija: Dmitry Soshnikov

Šiame ekrane matote:

* skiltį **Sąsaja** kurioje yra:
  - Pagrindinis laukas, kuriame gyvena visi agentai
  - Įvairūs valdikliai: mygtukai, slankikliai ir kt.
  - Grafikai, kuriuose galite vaizduoti modeliavimo parametrus
* kortelę **Kodas** su redaktoriumi, kuriame galite rašyti NetLogo programą

Daugeliu atvejų sąsajoje yra **Sąranka** mygtukas, inicijuojantis modeliavimo būseną, ir **Vykdyti** mygtukas, paleidžiantis vykdymą. Jų veikimą apibrėžia atitinkamos kodo apdorojimo funkcijos, atrodančios taip:

```netlogo
to go
...
end
```

NetLogo pasaulį sudaro šie objektai:

* **Agentai** (vėžliukai) gali judėti lauke ir ką nors daryti. Agentams nurodymai pateikiami naudojant `ask turtles [...]` sintaksę, o skliaustuose esantis kodas vykdomas visų agentų *vėžliukų režimu*.
* **Lopai** yra kvadratinės lauko sritys, kuriose gyvena agentai. Galite nurodyti visus tame pačiame lope esančius agentus arba keisti lopų spalvas ir kai kurias kitas savybes. Taip pat galite nurodyti jiems `ask patches` ką nors daryti.
* **Stebėtojas** yra unikalus agentas, valdantis pasaulį. Visi mygtukų apdorojimo veiksmai vykdomi *stebėtojo režimu*.

> **Pastaba:** NetLogo komanda `ask` nurodo veiksmus kiekvienam grupės agentui (pavyzdžiui, visiems vėžliukams) po vieną, atsitiktine tvarka, o ne visiems iš karto. Tvarka gali turėti įtakos rezultatams (žr. [NetLogo programavimo vadovą](https://docs.netlogo.org/programming.html#ask)). Vis dėlto pakanka parašyti šiek tiek kodo atskiriems agentams, kad visos simuliacijos elgesys taptų sudėtingas.

### Būrinis judėjimas

Kaip daugiagentio elgesio pavyzdį panagrinėkime **[būrinį judėjimą](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Būrinis judėjimas yra sudėtingas modelis, labai panašus į paukščių būrio skrydį. Stebint juos skrendančius gali atrodyti, kad jie vadovaujasi kokiu nors kolektyviniu algoritmu arba turi tam tikrą *kolektyvinį intelektą*. Tačiau toks sudėtingas elgesys atsiranda, kai kiekvienas atskiras agentas (šiuo atveju *paukštis*) stebi tik kelis netoliese esančius kitus agentus ir laikosi trijų paprastų taisyklių:

* **Krypties suderinimas** – keičia kryptį taip, kad ji sutaptų su kaimyninių agentų vidutine judėjimo kryptimi
* **Sanglauda** – stengiasi judėti kaimynų vidutinės padėties link (*tolimojo nuotolio trauka*)
* **Atsiskyrimas** – priartėjęs per arti kitų paukščių stengiasi nuo jų nutolti (*artimojo nuotolio stūma*)

Galite paleisti būrinio judėjimo pavyzdį ir stebėti elgesį. Taip pat galite keisti parametrus, pavyzdžiui, *atsiskyrimo laipsnį*, arba *matymo nuotolį*, kuris apibrėžia, kaip toli gali matyti kiekvienas paukštis. Atkreipkite dėmesį: jei matymo nuotolį sumažinsite iki 0, visi paukščiai apaks ir būrinis judėjimas sustos. Jei atsiskyrimą sumažinsite iki 0, visi paukščiai susitelks į tiesią liniją.

> ✅ Pereikite į kortelę **Kodas** ir pažiūrėkite, kur įgyvendintos trys būrinio judėjimo taisyklės – (krypties suderinimas, sanglauda ir atsiskyrimas) . Atkreipkite dėmesį, kad nurodome tik tuos agentus, kurie patenka į matymo lauką.

### Kiti modeliai, kuriuos verta peržiūrėti

Yra dar keletas įdomių modelių, kuriuos galite išbandyti:

* **Menas &rightarrow; Fejerverkai** parodo, kaip fejerverką galima laikyti atskirų ugnies srautų kolektyviniu elgesiu
* **Socialiniai mokslai &rightarrow; Eismas: pagrindai** ir **Socialiniai mokslai &rightarrow; Eismas: tinklelis** vaizduoja miesto eismą vienmačiame ir dvimačiame tinklelyje, su šviesoforais arba be jų. Kiekvienas simuliacijos automobilis laikosi šių taisyklių:
   - Jei priekyje laisva – greitėja (iki tam tikro didžiausio greičio)
   - Jei priekyje pamato kliūtį – stabdo (taip pat galite nustatyti, kokiu atstumu vairuotojas mato)
* **Socialiniai mokslai &rightarrow; Vakarėlis** parodo, kaip žmonės kokteilių vakarėlyje buriasi į grupes. Galite rasti parametrų derinį, kuris leidžia sparčiausiai didinti grupės laimės lygį.

Kaip matote iš šių pavyzdžių, daugiagentės simuliacijos gali būti naudingos norint suprasti sudėtingos sistemos, sudarytos iš tą pačią ar panašią logiką taikančių individų, elgesį. Jas taip pat galima naudoti virtualiems agentams valdyti, pavyzdžiui, [NPC](https://en.wikipedia.org/wiki/NPC) kompiuteriniuose žaidimuose arba agentams 3D animuotuose pasauliuose.

## Deliberatyvieji agentai

Pirmiau aprašyti agentai yra labai paprasti: į aplinkos pokyčius jie reaguoja pagal tam tikrą algoritmą. Todėl jie vadinami **reaktyviaisiais agentais**. Tačiau kartais agentai gali samprotauti ir planuoti savo veiksmus; tokie agentai vadinami **deliberatyviaisiais**.

Tarkime, asmeninio agento paprašoma suplanuoti kelionę. Jis galėtų susisiekti su kitais agentais, kuriuos jam leidžiama naudoti, pavyzdžiui, oro linijų ir viešbučių agentais, kad rastų galimus skrydžius ir viešbučių kainas bei pamėgintų susitarti dėl geros kainos. Prieš ką nors užsakydamas ar apmokėdamas, jis turėtų pateikti planą savininkui ir sulaukti aiškaus patvirtinimo. Jo prieiga ir veiksmai turėtų apsiriboti tuo, ko reikia užduočiai atlikti.

Kad galėtų tai daryti, agentai turi **bendrauti**. Kad bendravimas būtų sėkmingas, jiems reikia:

* tam tikrų **standartinių kalbų žinioms apsikeisti**, pavyzdžiui, [Žinių apsikeitimo formato](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) ir [Žinių užklausų ir manipuliavimo kalbos](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Šios kalbos sukurtos remiantis [kalbos aktų teorija](https://en.wikipedia.org/wiki/Speech_act).
* Šiose kalbose taip pat turėtų būti numatyti tam tikri **derybų protokolai**, pagrįsti skirtingais **aukcionų tipais**.
* bendra **ontologija** kuria remdamiesi agentai galėtų vartoti tas pačias sąvokas ir žinoti jų semantiką
* būdas **sužinoti** ką gali atlikti skirtingi agentai, taip pat pagrįstas tam tikra ontologija

Deliberatyvieji agentai yra daug sudėtingesni už reaktyviuosius, nes jie ne tik reaguoja į aplinkos pokyčius, bet ir turi gebėti *inicijuoti* veiksmus. Viena iš siūlomų deliberatyviųjų agentų architektūrų vadinama įsitikinimų, troškimų ir ketinimų (BDI) agento architektūra:

* **Įsitikinimai** sudaro agento žinių apie aplinką rinkinį. Jis gali būti struktūruotas kaip žinių bazė arba taisyklių rinkinys, kurį agentas gali taikyti konkrečioje aplinkos situacijoje.
* **Troškimai** apibrėžia, ką agentas nori daryti, t. y. jo tikslus. Pavyzdžiui, pirmiau aprašyto asmeninio asistento agento tikslas – suplanuoti kelionę, kuriai pritartų jo savininkas, o viešbučio agento tikslas – maksimaliai padidinti pelną.
* **Ketinimai** yra konkretūs veiksmai, kuriuos agentas planuoja atlikti siekdamas savo tikslų. Veiksmais paprastai keičiama aplinka ir bendraujama su kitais agentais.

Yra platformų, skirtų daugiagentėms sistemoms kurti, pavyzdžiui, [JADE](https://jade.tilab.com/). [Šiame straipsnyje](https://arxiv.org/pdf/2007.08961) apžvelgiamos daugiagenčių sistemų platformos, pateikiama trumpa daugiagenčių sistemų istorija ir aptariami įvairūs jų naudojimo scenarijai.

## Išvada

Daugiagentės sistemos gali būti labai įvairios ir naudojamos daugelyje sričių. 
Visų jų pagrindas – paprastesnis atskiro agento elgesys, o sudėtingesnis visos sistemos elgesys pasiekiamas dėl **sinerginio poveikio**.

## 🚀 Iššūkis

Pritaikykite šios pamokos idėjas realiame pasaulyje ir sugalvokite daugiagentę sistemą, kuri galėtų išspręsti kokią nors problemą. Pavyzdžiui, ką turėtų daryti daugiagentė sistema, kad optimizuotų mokyklinio autobuso maršrutą? Kaip ji galėtų veikti kepykloje?

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Apžvalga ir savarankiškas mokymasis

Išnagrinėkite, kaip tokio tipo sistemos naudojamos pramonėje. Pasirinkite tokią sritį kaip gamyba arba vaizdo žaidimų pramonė ir išsiaiškinkite, kaip daugiagentės sistemos gali padėti spręsti specifines problemas.

## [NetLogo užduotis](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->