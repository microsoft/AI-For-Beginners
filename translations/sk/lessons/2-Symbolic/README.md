# Reprezentácia znalostí a expertné systémy

![Prehľad obsahu o symbolickej AI](../../../../translated_images/sk/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote od [Tomomi Imura](https://twitter.com/girlie_mac)

Snaha o umelú inteligenciu vychádza z hľadania znalostí, aby sme svetu porozumeli podobne ako ľudia. Ako sa to však dá dosiahnuť?

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/3)

V počiatkoch AI bol populárny prístup zhora nadol k vytváraniu inteligentných systémov (o ktorom sme hovorili v predchádzajúcej lekcii) Išlo o extrahovanie znalostí od ľudí do strojovo čitateľnej podoby a ich následné automatické použitie na riešenie problémov. Tento prístup vychádzal z dvoch hlavných myšlienok:

* Reprezentácia znalostí
* Usudzovanie

## Reprezentácia znalostí

Jedným z dôležitých pojmov symbolickej AI sú **znalosti**. Je dôležité odlišovať znalosti od *informácií* alebo *údajov*. Možno napríklad povedať, že knihy obsahujú znalosti, pretože ich možno študovať a stať sa odborníkom. To, čo knihy skutočne obsahujú, sa však nazýva *údaje*, a čítaním kníh a začleňovaním týchto údajov do nášho modelu sveta premieňame údaje na znalosti.

> ✅ **Znalosť** je niečo, čo máme v hlave a čo vyjadruje naše chápanie sveta. Získava sa aktívnym procesom **učenia** , ktorý začleňuje prijaté informácie do nášho aktívneho modelu sveta.

Zvyčajne nedefinujeme znalosti striktne, ale spájame ich s ďalšími súvisiacimi pojmami pomocou [pyramídy DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Obsahuje tieto pojmy:

* **Údaje** sú niečo zaznamenané na fyzickom nosiči, napríklad ako písaný text alebo hovorené slová. Údaje existujú nezávisle od ľudí a možno ich medzi ľuďmi prenášať.
* **Informácie** sú spôsob, akým si v mysli vykladáme údaje. Keď napríklad počujeme slovo *počítač*, , máme určitú predstavu o tom, čo to je.
* **Znalosti** sú informácie začlenené do nášho modelu sveta. Keď sa napríklad dozvieme, čo je počítač, začneme si vytvárať predstavy o tom, ako funguje, koľko stojí a na čo sa dá použiť. Táto sieť navzájom súvisiacich pojmov tvorí naše znalosti.
* **Múdrosť** je ďalšou úrovňou nášho chápania sveta a predstavuje *metaznalosti*, napríklad určitú predstavu o tom, ako a kedy treba znalosti použiť.

<img src="../../../../translated_images/sk/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Obrázok [z Wikipédie](https://commons.wikimedia.org/w/index.php?curid=37705247), Longlivetheux – vlastná práca, CC BY-SA 4.0*

Problémom **reprezentácie znalostí** je teda nájsť účinný spôsob, ako reprezentovať znalosti v počítači vo forme údajov, aby sa dali automaticky používať. Možno to znázorniť ako spektrum:

![Spektrum reprezentácie znalostí](../../../../translated_images/sk/knowledge-spectrum.b60df631852c0217.webp)

> Obrázok od [Dmitrija Soshnikova](http://soshnikov.com)

* Naľavo sú veľmi jednoduché typy reprezentácie znalostí, ktoré počítače dokážu účinne využívať. Najjednoduchšia je algoritmická reprezentácia, pri ktorej sú znalosti vyjadrené počítačovým programom. Nie je to však najlepší spôsob reprezentácie znalostí, pretože nie je flexibilný. Znalosti v našej hlave často nemajú algoritmickú podobu.
* Napravo sú reprezentácie, ako napríklad prirodzený text. Je to najvýkonnejšia forma, ale nedá sa použiť na automatické usudzovanie.

> ✅ Zamyslite sa na chvíľu nad tým, ako si v hlave reprezentujete znalosti a premieňate ich na poznámky. Existuje nejaký formát, ktorý vám pomáha dobre si ich zapamätať?

## Klasifikácia počítačových reprezentácií znalostí

Rôzne metódy počítačovej reprezentácie znalostí môžeme rozdeliť do týchto kategórií:

* **Sieťové reprezentácie** vychádzajú zo skutočnosti, že v hlave máme sieť navzájom súvisiacich pojmov. Môžeme sa pokúsiť vytvoriť rovnaké siete v podobe grafu v počítači – takzvanej **sémantickej siete**.

1. **Trojice objekt – atribút – hodnota** alebo **dvojice atribút – hodnota**. Keďže graf možno v počítači reprezentovať ako zoznam uzlov a hrán, sémantickú sieť môžeme vyjadriť zoznamom trojíc obsahujúcich objekty, atribúty a hodnoty. Zostavme napríklad nasledujúce trojice týkajúce sa programovacích jazykov:

Objekt | Atribút | Hodnota
-------|-----------|------
Python | je | Dynamicky typovaný jazyk
Python | vytvoril | Guido van Rossum
Python | syntaxa blokov | odsúvanie
Dynamicky typovaný jazyk | spája | typy s hodnotami za behu programu

> ✅ Zamyslite sa nad tým, ako možno pomocou trojíc reprezentovať iné typy znalostí.

2. **Hierarchické reprezentácie** zdôrazňujú, že si v mysli často vytvárame hierarchiu objektov. Vieme napríklad, že kanárik je vták a že všetky vtáky majú krídla. Vieme si tiež približne predstaviť, akej farby býva kanárik a akou rýchlosťou lieta.

   - **Rámcová reprezentácia** spočíva v reprezentovaní každého objektu alebo triedy objektov ako **rámca** obsahujúceho **sloty**. Sloty môžu mať predvolené hodnoty, obmedzenia hodnôt alebo uložené procedúry, ktoré možno zavolať na získanie hodnoty slotu. Všetky rámce tvoria hierarchiu podobnú hierarchii objektov v objektovo orientovaných programovacích jazykoch.
   - **Scenáre** sú osobitným druhom rámcov, ktoré reprezentujú zložité situácie, ktoré sa môžu v priebehu času rozvíjať.

**Python**

Slot | Hodnota | Predvolená hodnota | Rozsah |
-----|-------|---------------|----------|
Názov | Python | | |
Je druhom | Dynamicky typovaný jazyk | | |
Zápis názvov premenných | | CamelCase | |
Dĺžka programu | | | 5 – 5 000 riadkov |
Syntax blokov | Odsadenie | | |

3. **Procedurálne reprezentácie** spočívajú v reprezentovaní znalostí ako zoznamu akcií, ktoré možno vykonať pri výskyte určitej podmienky.
   - Produkčné pravidlá sú príkazy typu ak – potom, ktoré nám umožňujú vyvodzovať závery. Príklad jednoduchého pravidla môže znieť: **AK** má zviera perie **POTOM** klasifikuj ho ako vtáka. Pravidlá v reálnom svete zvyčajne obsahujú výnimky, preto by ich odborníci mali skontrolovať skôr, než sa na ne systém začne spoliehať.
   - Algoritmy možno považovať za ďalšiu formu procedurálnej reprezentácie, hoci sa v systémoch založených na znalostiach takmer nikdy nepoužívajú priamo.

4. **Logiku** pôvodne navrhol Aristoteles ako spôsob reprezentácie univerzálnych ľudských znalostí.
   - Predikátová logika je ako matematická teória príliš bohatá na to, aby sa dala vypočítavať, preto sa zvyčajne používa len jej podmnožina, napríklad Hornove klauzuly používané v jazyku Prolog.
   - Opisová logika je rodina logických systémov používaných na reprezentáciu a usudzovanie o hierarchiách objektov a distribuovaných reprezentáciách znalostí, ako je napríklad *sémantický web*.

## Expertné systémy

Jedným z prvých úspechov symbolickej AI boli takzvané **expertné systémy** – počítačové systémy navrhnuté tak, aby vystupovali ako odborník v určitej obmedzenej problémovej oblasti. Vychádzali zo **znalostnej bázy** vytvorenej z poznatkov jedného alebo viacerých ľudských odborníkov a obsahovali **inferenčný mechanizmus** ktorý nad týmito poznatkami vykonával usudzovanie.

![Architektúra človeka](../../../../translated_images/sk/arch-human.5d4d35f1bba3ab1c.webp) | ![Systém založený na znalostiach](../../../../translated_images/sk/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Zjednodušená štruktúra ľudskej nervovej sústavy | Architektúra systému založeného na znalostiach

Expertné systémy sú vytvorené podľa ľudského systému usudzovania, ktorý obsahuje **krátkodobú pamäť** a **dlhodobú pamäť**. Podobne v systémoch založených na znalostiach rozlišujeme tieto súčasti:

* **Pamäť problému**: obsahuje znalosti o práve riešenom probléme, napríklad teplotu alebo krvný tlak pacienta, či má alebo nemá zápal atď. Tieto znalosti sa nazývajú aj **statické znalosti**, pretože predstavujú aktuálny snímok toho, čo o probléme vieme – takzvaný *stav problému*.
* **Znalostná báza**: predstavuje dlhodobé znalosti o problémovej oblasti. Odborníci ich získavajú manuálne a nemenia sa pri jednotlivých konzultáciách. Keďže nám umožňuje prechádzať z jedného stavu problému do druhého, nazýva sa aj **dynamické znalosti**.
* **Inferenčný mechanizmus**: riadi celý proces prehľadávania stavového priestoru problému a v prípade potreby kladie používateľovi otázky. Zodpovedá aj za vyhľadanie správnych pravidiel, ktoré sa majú použiť v jednotlivých stavoch.

Uvažujme napríklad o nasledujúcom expertnom systéme, ktorý určuje druh zvieraťa na základe jeho fyzických vlastností:

![Strom AND-OR](../../../../translated_images/sk/AND-OR-Tree.5592d2c70187f283.webp)

> Obrázok od [Dmitrija Soshnikova](http://soshnikov.com)

Tento diagram sa nazýva **strom AND-OR**, a graficky znázorňuje súbor produkčných pravidiel. Kreslenie stromu je užitočné na začiatku získavania znalostí od odborníka. Na reprezentáciu znalostí v počítači je praktickejšie používať pravidlá:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Všimnite si, že každá podmienka na ľavej strane pravidla a akcia v podstate predstavujú trojice objekt – atribút – hodnota, teda (OAV) trojice. **Pracovná pamäť** obsahuje množinu trojíc OAV zodpovedajúcich práve riešenému problému. Modul **pravidiel** vyhľadáva pravidlá, ktorých podmienka je splnená, a uplatňuje ich, čím pridáva do pracovnej pamäte ďalšiu trojicu.

> ✅ Vytvorte si vlastný strom AND-OR na tému, ktorá vás zaujíma!

### Dopredné a spätné usudzovanie

Vyššie opísaný proces sa nazýva **dopredné usudzovanie**. Začína sa určitými počiatočnými údajmi o probléme, ktoré sú dostupné v pracovnej pamäti, a potom sa vykonáva tento cyklus usudzovania:

1. Ak sa cieľový atribút nachádza v pracovnej pamäti, zastavte sa a uveďte výsledok
2. Vyhľadajte všetky pravidlá, ktorých podmienka je momentálne splnená – vytvorte **konfliktnú množinu** pravidiel.
3. Vykonajte **riešenie konfliktu** – vyberte jedno pravidlo, ktoré sa vykoná v tomto kroku. Existujú rôzne stratégie riešenia konfliktov:
   - Vyberte prvé použiteľné pravidlo v znalostnej báze
   - Vyberte náhodné pravidlo
   - Vyberte *konkrétnejšie* pravidlo, teda také, ktoré spĺňa najviac podmienok na „ľavej strane“ (LHS)
4. Použite vybrané pravidlo a vložte nový poznatok do stavu problému
5. Opakujte postup od kroku 1.

V niektorých prípadoch však môžeme chcieť začať bez akýchkoľvek znalostí o probléme a klásť otázky, ktoré nám pomôžu dospieť k záveru. Napríklad pri lekárskej diagnostike zvyčajne nevykonávame všetky vyšetrenia ešte pred začatím diagnostikovania pacienta. Vyšetrenia radšej vykonávame vtedy, keď treba prijať rozhodnutie.

Tento proces možno modelovať pomocou **spätného usudzovania**. Je riadené **cieľom** – hodnotou atribútu, ktorú sa snažíme zistiť:

1. Vyberte všetky pravidlá, pomocou ktorých možno získať hodnotu cieľa (t. j. také, v ktorých sa cieľ nachádza na RHS („pravej strane“)) – vznikne konfliktná množina
1. Ak pre tento atribút neexistujú žiadne pravidlá alebo pravidlo hovorí, že sa máme na hodnotu opýtať používateľa, požiadajte o ňu; v opačnom prípade:
1. Pomocou stratégie riešenia konfliktov vyberte jedno pravidlo, ktoré použijeme ako *hypotézu* – pokúsime sa ju dokázať
1. Opakujte tento proces pre všetky atribúty na LHS pravidla a pokúste sa dokázať ich ako ciele
1. Ak proces v ktoromkoľvek bode zlyhá, v kroku 3 použite iné pravidlo.

> ✅ V ktorých situáciách je vhodnejšie dopredné usudzovanie? A kedy je vhodnejšie spätné usudzovanie?

### Implementácia expertných systémov

Expertné systémy možno implementovať pomocou rôznych nástrojov:

* Priamo ich naprogramovať v nejakom vyššom programovacom jazyku. Nie je to najlepší nápad, pretože hlavnou výhodou systému založeného na znalostiach je oddelenie znalostí od usudzovania a odborník na danú problémovú oblasť by mal mať možnosť písať pravidlá bez toho, aby rozumel podrobnostiam procesu usudzovania
* Použiť **škrupinu expertného systému**, teda systém špeciálne navrhnutý na dopĺňanie znalostí pomocou jazyka na reprezentáciu znalostí.

## ✍️ Cvičenie: Usudzovanie o zvieratách

Pozrite si [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) s príkladom implementácie expertného systému s dopredným a spätným usudzovaním.

> **Poznámka**: Tento príklad je pomerne jednoduchý a iba približuje, ako expertný systém vyzerá. Keď začnete taký systém vytvárať, jeho *inteligentné* správanie si všimnete až po dosiahnutí určitého počtu pravidiel, približne 200 alebo viac. V určitom bode sa pravidlá stanú príliš zložitými na to, aby ste si ich všetky udržali v pamäti, a začnete si klásť otázku, prečo systém prijíma určité rozhodnutia. Dôležitou vlastnosťou systémov založených na znalostiach však je, že vždy môžete *vysvetliť* presne, ako sa dospelo ku ktorémukoľvek rozhodnutiu.

## Ontológie a sémantický web

Koncom 20. storočia vznikla iniciatíva využívať reprezentáciu znalostí na anotovanie internetových zdrojov, aby bolo možné nájsť zdroje zodpovedajúce veľmi konkrétnym požiadavkám. Táto iniciatíva sa nazývala **sémantický web**, a opierala sa o niekoľko pojmov:

- Špeciálna reprezentácia znalostí založená na **[opisových logikách](https://en.wikipedia.org/wiki/Description_logic)** (DL). Podobá sa rámcovej reprezentácii znalostí, pretože vytvára hierarchiu objektov s vlastnosťami, má však formálnu logickú sémantiku a podporuje usudzovanie. Existuje celá rodina opisových logík, ktoré predstavujú kompromis medzi vyjadrovacou schopnosťou a algoritmickou zložitosťou usudzovania.
- Distribuovaná reprezentácia znalostí, v ktorej sú všetky pojmy reprezentované globálnym identifikátorom nazývaným IRI, čo umožňuje vytvárať hierarchie znalostí presahujúce hranice internetu.
- Rodina štandardov na opis znalostí: RDF (Resource Description Framework), RDFS (RDF Schema)a OWL (Web Ontology Language). RDF možno zapisovať v niekoľkých textových formátoch, napríklad Turtle a RDF/XML, takže sa neobmedzuje iba na XML.

Jedným zo základných pojmov sémantického webu je pojem **ontológie**. Ide o explicitnú špecifikáciu problémovej oblasti pomocou určitej formálnej reprezentácie znalostí. Najjednoduchšou ontológiou môže byť iba hierarchia objektov v problémovej oblasti, no zložitejšie ontológie obsahujú aj pravidlá, ktoré možno použiť na odvodzovanie.

RDF ukladá každý fakt ako **trojicu**: subjekt, predikát, objekt. Subjekty a predikáty sa zvyčajne identifikujú pomocou IRI, ktoré vyzerajú ako webové adresy. Objektom môže byť IRI alebo obyčajná hodnota, napríklad dátum. Tieto ilustračné trojice napríklad uvádzajú dátum vytvorenia a tvorcu:

<img src="../../../../translated_images/sk/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Identifikátor `example.com` je ilustračný, nejde o štandardizovaný výraz. Identifikátor tvorcu je výraz zo slovníka Dublin Core.

Trojice RDF pripomínajú trojice objekt – atribút – hodnota z predchádzajúcej časti tejto lekcie, len používajú iné názvy. Subjekt RDF zastáva úlohu predchádzajúceho objektu, predikát úlohu atribútu a objekt RDF úlohu hodnoty.

Ak chceme v zložitejšom prípade definovať zoznam tvorcov, môžeme použiť niektoré dátové štruktúry definované v RDF.

<img src="../../../../translated_images/sk/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Diagramy vyššie vytvoril [Dmitry Soshnikov](http://soshnikov.com)

Pokrok vo vývoji sémantického webu do istej miery spomalil úspech vyhľadávačov a techník spracovania prirodzeného jazyka, ktoré umožňujú získavať štruktúrované údaje z textu. V niektorých oblastiach sa však stále vynakladá značné úsilie na udržiavanie ontológií a znalostných báz. Za zmienku stojí niekoľko projektov:

* [WikiData](https://wikidata.org/) je zbierka strojovo čitateľných znalostných báz prepojených s Wikipédiou. Väčšina údajov sa získava z *infoboxov*, , čo sú štruktúrované časti obsahu na stránkach Wikipédie. Môžete [vyhľadávať v](https://query.wikidata.org/) Wikidata pomocou jazyka SPARQL, špeciálneho dopytovacieho jazyka pre sémantický web. Tu je príklad dopytu, ktorý zobrazí najobľúbenejšie farby očí u ľudí:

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

* [DBpedia](https://www.dbpedia.org/) je ďalší podobný projekt ako WikiData.

> ✅ Ak chcete experimentovať s tvorbou vlastných ontológií alebo otvárať existujúce, skvelým vizuálnym editorom ontológií je [Protégé](https://protege.stanford.edu/). Stiahnite si ho alebo ho používajte online.

<img src="../../../../translated_images/sk/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Editor Web Protégé s otvorenou ontológiou rodiny Romanovovcov. Snímka obrazovky: Dmitry Soshnikov*

## ✍️ Cvičenie: ontológia rodiny


Pozrite si [zošit s ontológiou rodiny](FamilyOntology.ipynb) s príkladom použitia techník sémantického webu na odvodzovanie rodinných vzťahov. Vezmeme rodokmeň zapísaný v bežnom formáte GEDCOM a ontológiu rodinných vzťahov a vytvoríme graf všetkých rodinných vzťahov pre danú skupinu jednotlivcov.

## Microsoft Concept Graph

Ontológie sa vo väčšine prípadov vytvárajú starostlivo a ručne. Je však možné aj **odvodzovať** ontológie z neštruktúrovaných údajov, napríklad z textov v prirodzenom jazyku.

Jeden z takýchto pokusov uskutočnila spoločnosť Microsoft Research a jeho výsledkom bol projekt [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (Probase).

Ide o rozsiahlu zbierku entít zoskupených pomocou vzťahu `is-a` dedenia. Umožňuje odpovedať na otázky typu „Čo je Microsoft?“ – odpoveď môže znieť napríklad „spoločnosť s pravdepodobnosťou 0,87 a značka s pravdepodobnosťou 0,75“.

Pôvodný projekt sprístupnil aj textový súbor dvojíc entít na stiahnutie. Nasledujúce cvičenie namiesto pôvodného rozhrania API Microsoft Concept Graph používa ConceptNet.

## ✍️ Cvičenie: graf pojmov

Vyskúšajte [zošit s grafom pojmov](MSConceptGraph.ipynb) a preskúmajte, ako môžu vzťahy v ConceptNete pomôcť rozdeliť spravodajské články do niekoľkých kategórií.

## Záver

V súčasnosti sa umelá inteligencia často považuje za synonymum *strojového učenia* alebo *neurónových sietí*. Človek však dokáže aj explicitne uvažovať, čo je niečo, s čím si neurónové siete v súčasnosti neporadia. V reálnych projektoch sa explicitné uvažovanie stále používa pri úlohách, ktoré si vyžadujú vysvetlenia alebo možnosť kontrolovane meniť správanie systému.

## 🚀 Výzva

V zošite s ontológiou rodiny, ktorý patrí k tejto lekcii, môžete experimentovať s ďalšími rodinnými vzťahmi. Skúste objaviť nové prepojenia medzi ľuďmi v rodokmeni.

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Opakovanie a samostatné štúdium

Preskúmajte na internete oblasti, v ktorých sa ľudia pokúšali kvantifikovať a kodifikovať znalosti. Pozrite si Bloomovu taxonómiu a vráťte sa do minulosti, aby ste zistili, ako sa ľudia snažili porozumieť svetu. Preskúmajte prácu Carla Linného na vytvorení taxonómie organizmov a všimnite si, ako Dmitrij Mendelejev vytvoril spôsob opisu a zoskupovania chemických prvkov. Aké ďalšie zaujímavé príklady nájdete?

**Zadanie**: [Vytvorte ontológiu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->