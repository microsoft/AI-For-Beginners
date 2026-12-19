# Mitmeagendisüsteemid

Üks võimalik viis intelligentsuse saavutamiseks on niinimetatud **emergentne** (ehk **sünergiline**) lähenemine, mis põhineb asjaolul, et paljude suhteliselt lihtsate agentide koondkäitumine võib anda tulemuseks tervikuna keerukama (või intelligentsema) süsteemi käitumise. Teoreetiliselt põhineb see [kollektiivse intelligentsuse](https://en.wikipedia.org/wiki/Collective_intelligence), [emergentismi](https://en.wikipedia.org/wiki/Emergentism) ja [evolutsioonilise küberneetika](https://en.wikipedia.org/wiki/Global_brain)põhimõtetel, mille kohaselt omandavad kõrgema taseme süsteemid teatava lisaväärtuse, kui need kombineeritakse sobivalt madalama taseme süsteemidest (niinimetatud *metasüsteemi ülemineku põhimõte*).

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Mitmeagendisüsteemide **suund** tekkis tehisintellekti valdkonnas 1990. aastatel vastusena interneti ja hajussüsteemide levikule. Üks klassikalisi tehisintellekti õpikuid, [Tehisintellekt: tänapäevane lähenemine](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), käsitleb klassikalist tehisintellekti mitmeagendisüsteemide vaatenurgast.

Mitmeagendilise lähenemise keskmes on mõiste **agent** — üksus, mis tegutseb mingis **keskkonnas**, ning suudab seda tajuda ja mõjutada. See on väga lai määratlus ning agente võib olla mitut eri tüüpi ja neid saab eri viisidel liigitada:

* Arutlusvõime järgi:
   - **Reaktiivsed** agendid käituvad tavaliselt lihtsa päringu-vastuse loogika järgi
   - **Arutlevad** agendid kasutavad mingit loogilist arutlust ja/või planeerimisvõimet
* Selle järgi, kus agent oma koodi käivitab:
   - **Staatilised** agendid töötavad selleks määratud võrgusõlmes
   - **Mobiilsed** agendid saavad oma koodi võrgusõlmede vahel liigutada
* Käitumise järgi:
   - **Passiivsetel agentidel** pole konkreetseid eesmärke. Sellised agendid võivad reageerida välistele stiimulitele, kuid ei algata ise ühtegi tegevust. 
   - **Aktiivsetel agentidel** on eesmärgid, mille poole nad püüdlevad
   - **Kognitiivsed agendid** kasutavad keerukat planeerimist ja arutlust

Mitmeagendisüsteeme kasutatakse tänapäeval paljudes rakendustes:

* Mängudes kasutavad paljud mängijavälised tegelased mingit tehisintellekti ja neid võib pidada intelligentseteks agentideks
* Videotöötluses luuakse rahvahulki sisaldavaid keerukaid 3D-stseene tavaliselt mitmeagendisimulatsiooni abil
* Süsteemide modelleerimisel kasutatakse keeruka mudeli käitumise simuleerimiseks mitmeagendilist lähenemist. Näiteks on seda edukalt kasutatud COVID-19 leviku prognoosimiseks kogu maailmas. Samamoodi saab modelleerida linnaliiklust ja vaadata, kuidas see liiklusreeglite muutustele reageerib.
* Keerukates automaatikasüsteemides võib iga seade toimida sõltumatu agendina, mis muudab kogu süsteemi vähem monoliitseks ja töökindlamaks.

Me ei süvene mitmeagendisüsteemidesse kuigi põhjalikult, kuid vaatleme üht **mitmeagendilise modelleerimise**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) on mitmeagendilise modelleerimise keskkond, mis põhineb muudetud versioonil [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) programmeerimiskeelest. See keel töötati välja programmeerimise põhimõtete õpetamiseks lastele ning selle abil saab juhtida agenti nimega **kilpkonn**, , kes saab liikuda ja endast jälje maha jätta. Nii saab luua keerukaid geomeetrilisi kujundeid, mis on väga visuaalne viis agendi käitumise mõistmiseks.

NetLogos saame luua palju kilpkonni, kasutades käsku `create-turtles` . Seejärel saame anda kõigile kilpkonnadele korralduse mõningaid tegevusi teha (alltoodud näites liigub iga kilpkonn 10 sammu edasi):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Loomulikult pole huvitav, kui kõik kilpkonnad teevad sama asja, seega saame `ask` moodustada kilpkonnadest rühmi, näiteks need, kes asuvad mõne kindla punkti läheduses. Samuti saame luua eri *tõugude* kilpkonni, kasutades käsku `breed [cats cat]` . Siin on `cat` tõu nimi; peame määrama nii ainsuse kui ka mitmuse vormi, sest eri käskudes kasutatakse selguse huvides eri vorme.

> ✅ Me ei hakka NetLogo keelt ennast õppima — huvi korral võite tutvuda suurepärase ressursiga [NetLogo interaktiivne sõnastik algajatele](https://ccl.northwestern.edu/netlogo/bind/) , kust saate selle kohta rohkem teada.

Saate [NetLogo alla laadida](https://ccl.northwestern.edu/netlogo/download.shtml) ja selle proovimiseks installida.

### Mudelite kogu

NetLogo suurepärane omadus on see, et see sisaldab töötavate mudelite kogu, mida saate proovida. Avage **File &rightarrow; Models Library**, ning valida saab paljude mudelikategooriate seast.

<img alt="NetLogo Models Library" src="../../../../../translated_images/et/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Dmitri Sošnikovi kuvatõmmis mudelite kogust

Võite avada mõne mudeli, näiteks **Biology &rightarrow; Flocking**.

### Peamised põhimõtted

Pärast mudeli avamist jõuate NetLogo põhivaatesse. Siin on näidismudel, mis kirjeldab huntide ja lammaste populatsiooni piiratud ressursside korral (rohi).

![NetLogo põhivaade](../../../../../translated_images/et/NetLogo-Main.32653711ec1a01b3.webp)

> Kuvatõmmis: Dmitri Sošnikov

Sellel kuval näete järgmist:

* jaotis **Interface** , mis sisaldab järgmist:
  - põhiväli, kus asuvad kõik agendid
  - eri juhtelemendid: nupud, liugurid jne
  - graafikud, mille abil saab simulatsiooni parameetreid kuvada
* vahekaart **Code** , kus on redaktor NetLogo programmi kirjutamiseks

Enamasti on liideses nupp **Setup** , mis lähtestab simulatsiooni oleku, ja nupp **Go** , mis käivitab täitmise. Neid juhivad vastavad koodis olevad käsitlejad, mis näevad välja nii:

```netlogo
to go
...
end
```

NetLogo maailm koosneb järgmistest objektidest:

* **Agendid** (kilpkonnad) , kes saavad väljal liikuda ja midagi teha. Agentidele antakse käske süntaksiga `ask turtles [...]` ning sulgudes olevat koodi täidavad kõik agendid *kilpkonna režiimis*.
* **Lapid** on välja ruudukujulised alad, kus agendid elavad. Saate viidata kõigile samal lapil asuvatele agentidele või muuta lapi värvi ja muid omadusi. Samuti saate panna nad `ask patches` midagi tegema.
* **Vaatleja** on ainulaadne agent, mis juhib maailma. Kõik nupukäsitlejad käivitatakse *vaatleja režiimis*.

> **Märkus:** NetLogos annab käsk `ask` rühma igale agendile ((näiteks kõigile kilpkonnadele)) ükshaaval ja juhuslikus järjekorras, mitte kõigile korraga. Järjekord võib tulemusi mõjutada (vt [NetLogo programmeerimisjuhendit](https://docs.netlogo.org/programming.html#ask)). Sellest hoolimata piisab tervikuna keeruka simulatsioonikäitumise loomiseks sellest, kui kirjutada veidi koodi üksikute agentide jaoks.

### Parvelend

Mitmeagendilise käitumise näitena vaatleme **[parvelendu](https://en.wikipedia.org/wiki/Flocking_(behavior))**. . See on keerukas muster, mis sarnaneb väga lindude parvedena lendamisega. Lendamist jälgides võib arvata, et linnud järgivad mingit kollektiivset algoritmi või et neil on mingisugune *kollektiivne intelligentsus*. See keerukas käitumine tekib aga siis, kui iga üksik agent (antud juhul *lind*) jälgib vaid mõnda läheduses asuvat agenti ja järgib kolme lihtsat reeglit:

* **Joondumine** – agent pöörab end naaberagentide keskmise liikumissuuna poole
* **Ühtehoidmine** – agent püüab liikuda naabrite keskmise asukoha poole (*pikamaa külgetõmme*)
* **Eraldumine** – teistele lindudele liiga lähedale sattudes püüab agent neist eemale liikuda (*lühimaa tõukumine*)

Saate parvelennu näite käivitada ja käitumist jälgida. Samuti saate muuta parameetreid, näiteks *eraldumise määra*, või *vaateulatust*, , mis määrab, kui kaugele iga lind näeb. Kui vähendate vaateulatuse nullini, jäävad kõik linnud pimedaks ja parvelend lakkab. Kui vähendate eraldumise nullini, kogunevad kõik linnud sirgjooneliselt kokku.

> ✅ Avage vahekaart **Code** ja vaadake, kus on parvelennu kolm reeglit (joondumine, ühtehoidmine ja eraldumine) koodis rakendatud. Pange tähele, et viitame ainult agentidele, kes on vaateväljas.

### Veel mudeleid, mida vaadata

On veel mitu huvitavat mudelit, millega saate katsetada:

* **Art &rightarrow; Fireworks** näitab, kuidas ilutulestikku võib käsitleda üksikute tulejugade kollektiivse käitumisena
* **Social Science &rightarrow; Traffic Basic** ja **Social Science &rightarrow; Traffic Grid** kujutavad linnaliikluse mudelit ühe- ja kahemõõtmelisel ruudustikul, fooridega või ilma. Iga auto järgib simulatsioonis järgmisi reegleid:
   - Kui ees on vaba ruumi, kiirenda (kuni teatud maksimumkiiruseni)
   - Kui ees on takistus, pidurda (ning saate määrata, kui kaugele juht näeb)
* **Social Science &rightarrow; Party** näitab, kuidas inimesed kokteilipeol rühmadesse koonduvad. Võite leida parameetrite kombinatsiooni, mis paneb rühma õnnetunde kõige kiiremini kasvama.

Nagu näidetest näha, võivad mitmeagendisimulatsioonid olla väga kasulik viis mõista keeruka süsteemi käitumist, kui see koosneb üht või sarnast loogikat järgivatest indiviididest. Seda saab kasutada ka virtuaalsete agentide, näiteks [NPC-de](https://en.wikipedia.org/wiki/NPC) juhtimiseks arvutimängudes või 3D-animatsiooniga maailmades.

## Arutlevad agendid

Eespool kirjeldatud agendid on väga lihtsad: nad reageerivad keskkonna muutustele mingi algoritmi abil. Seetõttu on nad **reaktiivsed agendid**. . Mõnikord suudavad agendid aga oma tegevuse üle arutleda ja seda planeerida; sel juhul nimetatakse neid **arutlevateks**.

Hüpoteetiline näide on isiklik agent, kellel palutakse reis planeerida. Ta võiks võtta ühendust teiste agentidega, kellega tal on lubatud suhelda, näiteks lennufirmade ja hotellide agentidega, et leida sobivad lennud ja hotellihinnad ning püüda hea hinna üle läbi rääkida. Enne broneeringu tegemist või millegi eest tasumist peaks agent plaani omanikule näitama ja ootama selgesõnalist heakskiitu. Agendi juurdepääs ja tegevused peaksid piirduma ülesande täitmiseks vajalikuga.

Selleks peavad agendid **suhtlema**. . Edukaks suhtluseks on neil vaja järgmist:

* mõningaid **standardseid keeli teadmiste vahetamiseks**, näiteks [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) ja [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Need keeled põhinevad [kõneakti teoorial](https://en.wikipedia.org/wiki/Speech_act).
* Need keeled peaksid sisaldama ka mõningaid **läbirääkimisprotokolle**, , mis põhinevad eri **oksjonitüüpidel**.
* ühist **ontoloogiat** , et kõik kasutaksid samu mõisteid ja tunneksid nende tähendust
* viisi, kuidas **avastada** , mida eri agendid teha suudavad; ka see peaks põhinema mingil ontoloogial

Arutlevad agendid on reaktiivsetest palju keerukamad, sest nad ei reageeri üksnes keskkonna muutustele, vaid peavad suutma ka *ise algatada* tegevusi. Üks arutlevate agentide jaoks pakutud arhitektuur on niinimetatud uskumuse, soovi ja kavatsuse (BDI) agent:

* **Uskumused** moodustavad teadmiste kogumi agendi keskkonna kohta. See võib olla struktureeritud teadmistebaasina või reeglistikuna, mida agent saab keskkonnas konkreetse olukorra puhul rakendada.
* **Soovid** määravad, mida agent tahab teha ehk millised on tema eesmärgid. Näiteks on eespool kirjeldatud isikliku abistaja agendi eesmärk kavandada reis, mille omanik heaks kiidab, hotelliagendi eesmärk aga kasumit maksimeerida.
* **Kavatsused** on konkreetsed tegevused, mida agent kavatseb oma eesmärkide saavutamiseks teha. Tegevused muudavad tavaliselt keskkonda ja põhjustavad suhtlust teiste agentidega.

Mitmeagendisüsteemide loomiseks on saadaval mitu platvormi, näiteks [JADE](https://jade.tilab.com/). [See artikkel](https://arxiv.org/pdf/2007.08961) annab ülevaate mitmeagendiplatvormidest ning lühikese ülevaate mitmeagendisüsteemide ajaloost ja nende eri kasutusviisidest.

## Kokkuvõte

Mitmeagendisüsteemid võivad olla väga erinevad ning neid saab kasutada paljudes rakendustes. 
Kõigi puhul keskendutakse üksikagendi lihtsamale käitumisele ning terviksüsteemi keerukam käitumine saavutatakse **sünergilise mõju**.

## 🚀 Ülesanne

Rakenda selle õppetunni ideid päriselus ja mõtle välja mitmeagendisüsteem, mis suudaks mõne probleemi lahendada. Mida peaks näiteks mitmeagendisüsteem tegema, et koolibussi marsruuti optimeerida? Kuidas võiks see töötada pagaritöökojas?

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Kordamine ja iseseisev õppimine

Uuri, kuidas seda tüüpi süsteeme tööstuses kasutatakse. Vali valdkond, näiteks tootmine või videomängutööstus, ja selgita välja, kuidas mitmeagendisüsteemidega ainulaadseid probleeme lahendada.

## [NetLogo ülesanne](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->