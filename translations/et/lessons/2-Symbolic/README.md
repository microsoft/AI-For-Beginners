# Teadmiste esitamine ja ekspertsüsteemid

![Sümboolse tehisintellekti sisu kokkuvõte](../../../../translated_images/et/ai-symbolic.715a30cb610411a6.webp)

> Sketšmärkme autor [Tomomi Imura](https://twitter.com/girlie_mac)

Tehisintellekti otsing põhineb teadmiste otsingul, et mõista maailma nii, nagu seda teevad inimesed. Aga kuidas seda teha?

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Tehisintellekti algusaegadel oli intelligentsete süsteemide loomisel populaarne ülalt-alla lähenemine (eelmises õppetunnis käsitletud) oli populaarne. Idee oli ammutada inimestelt teadmisi, viia need masinloetavale kujule ja seejärel kasutada neid probleemide automaatseks lahendamiseks. See lähenemine põhines kahel suurel ideel:

* Teadmiste esitamine
* Arutlemine

## Teadmiste esitamine

Üks sümboolse tehisintellekti olulisi mõisteid on **teadmised**. Oluline on eristada teadmisi *informatsioonist* või *andmetest*. Näiteks võib öelda, et raamatud sisaldavad teadmisi, sest raamatuid uurides võib saada eksperdiks. Tegelikult nimetatakse raamatutes sisalduvat aga *andmeteks*, ning raamatuid lugedes ja neid andmeid oma maailmamudelisse lõimides muudame need andmed teadmisteks.

> ✅ **Teadmised** on midagi, mis sisaldub meie peas ja väljendab meie arusaama maailmast. Need saadakse aktiivse **õppimise** käigus, mille käigus lõimitakse saadud infokillud meie aktiivsesse maailmamudelisse.

Enamasti me teadmisi rangelt ei defineeri, vaid seostame neid teiste seotud mõistetega, kasutades [DIKW-püramiidi](https://en.wikipedia.org/wiki/DIKW_pyramid). See hõlmab järgmisi mõisteid:

* **Andmed** on midagi, mis on esitatud füüsilisel kujul, näiteks kirjaliku teksti või öeldud sõnadena. Andmed eksisteerivad inimestest sõltumatult ja neid saab inimeste vahel edastada.
* **Informatsioon** on see, kuidas me oma peas andmeid tõlgendame. Näiteks kui kuuleme sõna *arvuti*, saame aru, millega on tegu.
* **Teadmised** on informatsioon, mis on lõimitud meie maailmamudelisse. Näiteks kui oleme teada saanud, mis on arvuti, tekib meil ettekujutus sellest, kuidas see töötab, kui palju maksab ja milleks seda kasutada saab. See omavahel seotud mõistete võrgustik moodustab meie teadmised.
* **Tarkus** on veel üks meie maailma mõistmise tasand ning väljendab *metateadmisi*, nt arusaama sellest, kuidas ja millal teadmisi kasutada.

<img src="../../../../translated_images/et/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Pilt [Wikipediast](https://commons.wikimedia.org/w/index.php?curid=37705247), Longlivetheuxi enda töö, CC BY-SA 4.0*

Seega on **teadmiste esitamise** probleemiks leida tõhus viis teadmiste esitamiseks arvutis andmete kujul, et neid saaks automaatselt kasutada. Seda võib vaadelda spektrina:

![Teadmiste esitamise spekter](../../../../translated_images/et/knowledge-spectrum.b60df631852c0217.webp)

> Pildi autor [Dmitry Soshnikov](http://soshnikov.com)

* Vasakul on väga lihtsad teadmiste esitamise viisid, mida arvutid saavad tõhusalt kasutada. Kõige lihtsam neist on algoritmiline esitus, kus teadmised esitatakse arvutiprogrammina. See pole aga parim viis teadmiste esitamiseks, sest see pole paindlik. Meie peas olevad teadmised pole sageli algoritmilised.
* Paremal on sellised esitused nagu loomulik tekst. See on kõige võimsam, kuid seda ei saa kasutada automaatseks arutlemiseks.

> ✅ Mõtle hetkeks, kuidas sa oma peas teadmisi esitad ja märkmeteks teisendad. Kas mõni kindel vorming aitab sul neid paremini meelde jätta?

## Arvutites teadmiste esitamise viiside liigitamine

Arvutites kasutatavad erinevad teadmiste esitamise meetodid võib liigitada järgmistesse kategooriatesse:

* **Võrguesitused** põhinevad asjaolul, et meie peas on omavahel seotud mõistete võrgustik. Võime proovida luua arvutis samasuguse võrgustiku graafina – nn **semantilise võrguna**.

1. **Objekt-atribuudi-väärtuse kolmikud** või **atribuudi-väärtuse paarid**. Kuna graafi saab arvutis esitada tippude ja servade loendina, saab semantilist võrku esitada objektidest, atribuutidest ja väärtustest koosnevate kolmikute loendina. Näiteks moodustame programmeerimiskeelte kohta järgmised kolmikud:

Objekt | Atribuut | Väärtus
-------|-----------|------
Python | on | Dünaamiliselt tüübistatud keel
Python | leiutas | Guido van Rossum
Python | plokisüntaks | taane
Dünaamiliselt tüübistatud keel | seostab | tüübid käitusajal väärtustega

> ✅ Mõtle, kuidas saab kolmikuid kasutada muud tüüpi teadmiste esitamiseks.

2. **Hierarhilised esitused** rõhutavad asjaolu, et loome oma peas sageli objektide hierarhiaid. Näiteks teame, et kanaarilind on lind ja kõigil lindudel on tiivad. Meil on ka mingi ettekujutus sellest, mis värvi kanaarilind tavaliselt on ja kui kiiresti ta lendab.

   - **Raamiesitus** põhineb iga objekti või objektide klassi esitamisel **raamina** mis sisaldab **pesasid**. Pesadel võivad olla vaikeväärtused ja väärtuspiirangud ning nendega võivad olla seotud salvestatud protseduurid, mida saab pesa väärtuse saamiseks käivitada. Kõik raamid moodustavad hierarhia, mis sarnaneb objektorienteeritud programmeerimiskeelte objektihierarhiaga.
   - **Stsenaariumid** on erilist tüüpi raamid, mis esitavad keerukaid olukordi, mis võivad aja jooksul lahti rulluda.

**Python**

Pesa | Väärtus | Vaikeväärtus | Vahemik |
-----|-------|---------------|----------|
Nimi | Python | | |
On-a | Dünaamiliselt tüübistatud keel | | |
Muutujate tähesuurus | | Suurtähtedega sõnade eraldamine | |
Programmi pikkus | | | 5–5000 rida |
Plokisüntaks | Taane | | |

3. **Protseduurilised esitused** põhinevad teadmiste esitamisel tegevuste loendina, mida saab teatud tingimuse ilmnemisel käivitada.
   - Produktsioonireeglid on kui-siis-laused, mis võimaldavad meil järeldusi teha. Näiteks võib üks lihtne reegel öelda: **KUI** loomal on suled **SIIS** liigita see linnuks. Pärismaailma reeglitel on tavaliselt erandeid, seega peavad eksperdid need üle vaatama, enne kui süsteem neile tugineb.
   - Algoritme võib pidada protseduurilise esituse üheks vormiks, kuigi teadmuspõhistes süsteemides kasutatakse neid peaaegu mitte kunagi otse.

4. **Loogika** pakkus Aristoteles algselt välja universaalsete inimteadmiste esitamise viisina.
   - Predikaatloogika on matemaatilise teooriana arvutustega tegelemiseks liiga väljendusvõimas, seetõttu kasutatakse tavaliselt selle mõnda alamhulka, näiteks Prologis kasutatavaid Horn'i klausleid.
   - Kirjeldusloogika on loogikasüsteemide perekond, mida kasutatakse objektide hierarhiate ja hajutatud teadmiste esituste (nt *semantiline veeb*.

## Ekspertsüsteemid

Üks sümboolse tehisintellekti varajasi edusamme olid niinimetatud **ekspertsüsteemid** – arvutisüsteemid, mis olid loodud toimima eksperdina mõnes piiratud probleemivaldkonnas. Need põhinesid **teadmistebaasil** , mis oli saadud ühelt või mitmelt inimeksperdilt, ning sisaldasid **järeldusmootorit** , mis tegi selle põhjal järeldusi.

![Inimese ülesehitus](../../../../translated_images/et/arch-human.5d4d35f1bba3ab1c.webp) | ![Teadmuspõhise süsteemi ülesehitus](../../../../translated_images/et/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Inimese närvisüsteemi lihtsustatud ülesehitus | Teadmuspõhise süsteemi ülesehitus

Ekspertsüsteemid on üles ehitatud nagu inimese arutlussüsteem, mis sisaldab **lühiajalist mälu** ja **pikaajalist mälu**. Samamoodi eristame teadmuspõhistes süsteemides järgmisi komponente:

* **Probleemimälu**: sisaldab teadmisi parasjagu lahendatava probleemi kohta, näiteks patsiendi temperatuuri või vererõhu, selle kohta, kas tal on põletik või mitte jne. Seda teadmist nimetatakse ka **staatiliseks teadmiseks**, , sest see sisaldab hetkeülesvõtet sellest, mida me probleemi kohta praegu teame – niinimetatud *probleemi olekut*.
* **Teadmistebaas**: esitab pikaajalisi teadmisi probleemivaldkonna kohta. Need saadakse käsitsi inimekspertidelt ega muutu ühelt konsultatsioonilt teisele. Kuna see võimaldab liikuda ühest probleemi olekust teise, nimetatakse seda ka **dünaamiliseks teadmiseks**.
* **Järeldusmootor**: juhib kogu probleemi olekuruumis otsimise protsessi, esitades vajaduse korral kasutajale küsimusi. Samuti vastutab see igas olekus rakendatavate õigete reeglite leidmise eest.

Vaatleme näiteks järgmist ekspertsüsteemi, mis määrab looma tema füüsiliste tunnuste põhjal:

![JA-VÕI-puu](../../../../translated_images/et/AND-OR-Tree.5592d2c70187f283.webp)

> Pildi autor: [Dmitri Soshnikov](http://soshnikov.com)

Seda diagrammi nimetatakse **JA-VÕI-puuks**, ning see on tootmisreeglite hulga graafiline esitus. Puu joonistamine on kasulik eksperdilt teadmiste kogumise alguses. Teadmiste arvutis esitamiseks on mugavam kasutada reegleid:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Märkad, et reegli vasakpoolse tingimuse ja tegevuse saab sisuliselt esitada objekti-atribuudi-väärtuse (OAV) kolmikutena. **Töömälu** sisaldab praegu lahendatavale probleemile vastavate OAV-kolmikute hulka. Üks **reeglimootor** otsib reegleid, mille tingimus on täidetud, ja rakendab neid, lisades töömällu veel ühe kolmiku.

> ✅ Koosta omal valikul teemal JA-VÕI-puu!

### Edasi- ja tagasisuunaline järeldamine

Eespool kirjeldatud protsessi nimetatakse **edasisuunaliseks järeldamiseks**. . See algab töömälus olevatest esialgsetest probleemiandmetest ning seejärel käivitab järgmise arutlusahela:

1. Kui sihtatribuut on töömälus olemas, peatu ja esita tulemus
2. Otsi üles kõik reeglid, mille tingimus on praegu täidetud, ja koosta **konfliktihulk** reeglite hulgast.
3. Vii läbi **konflikti lahendamine** – vali üks reegel, mida selles etapis rakendatakse. Konflikti lahendamiseks on mitu strateegiat:
   - Vali teadmistebaasist esimene rakendatav reegel
   - Vali juhuslik reegel
   - Vali *spetsiifilisem* reegel, st see, mis täidab kõige rohkem tingimusi „vasakul poolel” (LHS)
4. Rakenda valitud reeglit ja lisa probleemi olekusse uus teadmusüksus
5. Korda alates 1&#46; sammust&#46;

Mõnikord soovime aga alustada probleemist täiesti tühjade teadmistega ja esitada küsimusi, mis aitavad meil järelduseni jõuda&#46; Näiteks meditsiinilise diagnoosi panemisel ei tee me tavaliselt enne patsiendi diagnoosimise alustamist kõiki meditsiinilisi analüüse&#46; Selle asemel soovime analüüse teha siis, kui on vaja otsus langetada&#46;

Seda protsessi saab modelleerida, kasutades **tagasisuunalist järeldamist**. Seda juhib **eesmärk** &#45; atribuudi väärtus, mida soovime leida&#58;

1. Vali kõik reeglid, mis võivad anda eesmärgi väärtuse (st eesmärgiga RHS&#45;is („parempoolsel poolel”)) &#45; konfliktihulk
1. Kui selle atribuudi jaoks reegleid pole või on reegel, mis ütleb, et peaksime küsima väärtust kasutajalt, siis küsi seda; muul juhul&#58;
1. Kasuta konfliktide lahendamise strateegiat, et valida üks reegel, mida kasutame *hüpoteesina* &#45; püüame seda tõestada
1. Korda protsessi rekursiivselt kõigi reegli LHS&#45;is olevate atribuutide puhul, püüdes neid eesmärkidena tõestada
1. Kui protsess mingil hetkel ebaõnnestub, kasuta 3&#46; sammus teist reeglit&#46;

> ✅ Millistes olukordades on edasisuunaline järeldamine sobivam? Aga tagasisuunaline järeldamine?

### Ekspertsüsteemide rakendamine

Ekspertsüsteeme saab rakendada erinevate tööriistade abil&#58;

* Programmeerides need otse mõnes kõrgtaseme programmeerimiskeeles&#46; See pole parim mõte, sest teadmuspõhise süsteemi peamine eelis on see, et teadmised on järeldamisest lahutatud ning valdkonnaekspert peaks saama reegleid kirjutada, mõistmata järeldamisprotsessi üksikasju&#46;
* Kasutades **ekspertsüsteemi kesta**, st süsteemi, mis on spetsiaalselt loodud teadmistega täitmiseks mõne teadmiste esitamise keele abil&#46;

## ✍️ Harjutus&#58; loomade järeldamine

Vaata [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) näitena edasisuunalise ja tagasisuunalise järeldamisega ekspertsüsteemi rakendamisest&#46;

> **Märkus**: See näide on üsna lihtne ja annab vaid ettekujutuse sellest, milline ekspertsüsteem välja näeb&#46; Sellist süsteemi looma hakates märkate selles mingit *intelligentset* käitumist alles siis, kui jõuate teatud reeglite arvuni – umbes 200 või rohkem&#46; Mingil hetkel muutuvad reeglid liiga keerukaks, et neid kõiki meeles pidada, ja siis võite hakata mõtlema, miks süsteem teatud otsuseid teeb&#46; Teadmuspõhiste süsteemide oluline omadus on aga see, et saate alati *selgitada* täpselt, kuidas mõni otsus tehti&#46;

## Ontoloogiad ja semantiline veeb

20&#46; sajandi lõpus algatati ettevõtmine kasutada teadmiste esitust internetiressursside annoteerimiseks, et oleks võimalik leida väga spetsiifilistele päringutele vastavaid ressursse&#46; Seda ettevõtmist nimetati **semantiliseks veebiks**, ja see tugines mitmele mõistele&#58;

- Spetsiaalne teadmiste esituse viis, mis põhineb **[kirjeldusloogikatel](https://en.wikipedia.org/wiki/Description_logic)** (DL)&#46; See sarnaneb raamipõhise teadmiste esitusega, sest loob omadustega objektide hierarhia, kuid sellel on formaalne loogiline semantika ja järeldamine&#46; Olemas on terve DL&#45;ide perekond, mille liikmed tasakaalustavad väljendusvõimet ja järeldamise algoritmilist keerukust&#46;
- Hajutatud teadmiste esitus, kus kõiki mõisteid tähistatakse globaalse identifikaatoriga, mida nimetatakse IRI&#45;ks&#46; See võimaldab luua teadmiste hierarhiaid, mis ulatuvad üle interneti&#46;
- Teadmiste kirjeldamise standardite perekond: RDF (ressursikirjelduse raamistik), RDFS (RDF-skeem)ja OWL (veebi ontoloogia keel). RDF-i saab kirjutada mitmes tekstivormingus, näiteks Turtle’is ja RDF/XML-is, seega ei piirdu see XML-iga.

Semantilise veebi keskne mõiste on **ontoloogia**. See tähendab probleemvaldkonna selgesõnalist kirjeldamist mingi formaalse teadmiste esitamise meetodi abil. Lihtsaim ontoloogia võib olla lihtsalt probleemvaldkonna objektide hierarhia, kuid keerukamad ontoloogiad sisaldavad ka reegleid, mida saab kasutada järelduste tegemiseks.

RDF salvestab iga fakti **kolmikuna**: subjekt, predikaat, objekt. Subjektid ja predikaadid määratakse tavaliselt IRI-dega, mis näevad välja nagu veebiaadressid. Objekt võib olla IRI või lihtväärtus, näiteks kuupäev. Näiteks annavad need näitlikud kolmikud loomiskuupäeva ja looja:

<img src="../../../../translated_images/et/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Tähis `example.com` loomiskuupäeva jaoks on näitlik ega ole standardiseeritud termin. Looja tähis on termin Dublin Core’i sõnavarast.

RDF-i kolmikud sarnanevad selle õppetunni varasemas osas käsitletud objekti-atribuudi-väärtuse kolmikutele, kuid kasutavad teistsuguseid nimetusi. RDF-i subjekt vastab varasemale objektile, predikaat atribuudile ja objekt väärtusele.

Keerukamal juhul, kui tahame määratleda loojate loendi, saame kasutada mõningaid RDF-is määratletud andmestruktuure.

<img src="../../../../translated_images/et/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Ülaltoodud diagrammid: [Dmitri Soshnikov](http://soshnikov.com)

Semantilise veebi arendamine aeglustus mõnevõrra otsingumootorite ja loomuliku keele töötlemise tehnikate edu tõttu, sest need võimaldavad tekstist struktureeritud andmeid eraldada. Mõnes valdkonnas tehakse siiski endiselt märkimisväärseid jõupingutusi ontoloogiate ja teadmistebaaside haldamiseks. Siin on mõned projektid, mida tasub mainida:

* [Wikidata](https://wikidata.org/) on Wikipediaga seotud masinloetavate teadmistebaaside kogum. Suurem osa andmetest pärineb Wikipediast *infokastidest*, – struktureeritud sisu osadest Wikipedia lehtedel. Võite [päringuid teha](https://query.wikidata.org/) Wikidata kohta SPARQL-is, mis on semantilise veebi spetsiaalne päringukeel. Siin on näidispäring, mis näitab inimeste seas levinumaid silmavärve:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) on Wikidataga sarnane algatus.

> ✅ Kui soovite katsetada oma ontoloogiate loomist või olemasolevate avamist, on olemas suurepärane visuaalne ontoloogiate redaktor nimega [Protégé](https://protege.stanford.edu/). Laadige see alla või kasutage seda veebis.

<img src="../../../../translated_images/et/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web Protégé redaktor Romanovite perekonna ontoloogiaga. Ekraanipildi autor Dmitri Soshnikov*

## ✍️ Harjutus: perekonna ontoloogia


Vaadake [perekonna ontoloogia märkmikku](FamilyOntology.ipynb) näitena sellest, kuidas kasutada semantilise veebi tehnikaid peresuhete üle järelduste tegemiseks. Võtame levinud GEDCOM-vormingus esitatud sugupuu ja peresuhete ontoloogia ning koostame antud isikute kohta kõigi peresuhete graafi.

## Microsofti mõistegraaf

Enamasti luuakse ontoloogiad hoolikalt käsitsi. Siiski on võimalik ka **kaevandada** ontoloogiaid struktureerimata andmetest, näiteks loomulikus keeles tekstidest.

Ühe sellise katse tegi Microsoft Research ning selle tulemusena valmis [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (Probase’i uurimisprojekt).

See on suur kogum olemeid, mis on rühmitatud `is-a` pärilusseose abil. See võimaldab vastata näiteks küsimusele „Mis on Microsoft?“, mille vastus võiks olla „ettevõte tõenäosusega 0,87 ja bränd tõenäosusega 0,75“.

Algse projekti raames avaldati ka allalaaditav tekstifail olemi paaridega. Allolevas harjutuses kasutatakse algse Microsoft Concept Graphi API asemel ConceptNeti.

## ✍️ Harjutus: mõistegraaf

Proovige [mõistegraafi märkmikku](MSConceptGraph.ipynb) et uurida, kuidas ConceptNeti seosed aitavad uudisartikleid mitmesse kategooriasse rühmitada.

## Kokkuvõte

Tänapäeval peetakse tehisintellekti sageli sünonüümiks järgmisele: *masinõpe* või *närvivõrgud*. Inimene kasutab aga ka selgesõnalist arutlemist, millega närvivõrgud praegu toime ei tule. Päris projektides kasutatakse selgesõnalist arutlemist endiselt ülesannete täitmiseks, kui on vaja selgitusi või võimalust süsteemi käitumist kontrollitult muuta.

## 🚀 Väljakutse

Selle õppetunniga seotud perekonna ontoloogia märkmikus saab katsetada ka teisi peresuhteid. Proovige avastada sugupuus olevate inimeste vahel uusi seoseid.

## [Loengu lõpu viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Kordamine ja iseseisev õpe

Uurige internetist, millistes valdkondades on inimesed püüdnud teadmisi kvantifitseerida ja süstematiseerida. Tutvuge Bloomi taksonoomiaga ning minge ajaloos tagasi, et teada saada, kuidas inimesed on püüdnud maailma mõtestada. Uurige Linnaeuse tööd organismide taksonoomia loomisel ning vaadake, kuidas Dmitri Mendelejev lõi viisi keemiliste elementide kirjeldamiseks ja rühmitamiseks. Milliseid muid huvitavaid näiteid leiate?

**Ülesanne**: [Koostage ontoloogia](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->